"""Validate skill discovery metadata and local resources without network access."""
import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

import yaml

NAME = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
LINK = re.compile(r'(?<!!)\[[^\]]+\]\((<[^>]+>|[^\s)]+)(?:\s+"[^"]*")?\)')

def read_yaml(text, label, errors):
    try:
        result = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        errors.append(f'{label}: invalid YAML: {exc}')
        return {}
    if not isinstance(result, dict):
        errors.append(f'{label}: YAML must be a mapping')
        return {}
    return result

def contained(path, parent):
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False

def validate_pack(root):
    root = Path(root).resolve()
    errors = []
    entries = sorted((root / 'skills').glob('*/SKILL.md'))
    if not entries:
        return ['No skills/*/SKILL.md found']
    for entry in entries:
        folder = entry.parent
        label = str(entry.relative_to(root))
        text = entry.read_text(encoding='utf-8')
        match = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)', text, re.S)
        if not match:
            errors.append(f'{label}: missing YAML frontmatter')
            continue
        data = read_yaml(match.group(1), label, errors)
        name = data.get('name')
        if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name) or name != folder.name:
            errors.append(f'{label}: name must match folder and use lowercase kebab-case, max 64 characters')
        description = data.get('description')
        if not isinstance(description, str) or not description.strip() or len(description) > 1024:
            errors.append(f'{label}: description must contain 1–1024 characters')
        metadata = data.get('metadata', {})
        if not isinstance(metadata, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in metadata.items()):
            errors.append(f'{label}: metadata keys and values must be strings')
        ui_path = folder / 'agents' / 'openai.yaml'
        if not ui_path.is_file():
            errors.append(f'{label}: missing agents/openai.yaml')
        else:
            ui = read_yaml(ui_path.read_text(encoding='utf-8'), str(ui_path.relative_to(root)), errors)
            interface = ui.get('interface', {})
            if not isinstance(interface, dict):
                interface = {}
            prompt = interface.get('default_prompt', '')
            if not isinstance(prompt, str) or not re.search(r'\$' + re.escape(folder.name) + r'(?![a-z0-9-])', prompt):
                errors.append(f'{label}: default_prompt must invoke ${folder.name}')
            short = interface.get('short_description', '')
            if not isinstance(short, str) or not 25 <= len(short) <= 64:
                errors.append(f'{label}: short_description must contain 25–64 characters')
        vendored_bundle = folder / '.bundle' if folder.name == 'claude-seo' else None
        for doc in folder.rglob('*.md'):
            # The bundled upstream sources have their own documentation conventions.
            if vendored_bundle in doc.parents:
                continue
            # Ignore fenced examples: their sample destinations are not package resources.
            prose = re.sub(r'^```[^\n]*\n.*?^```\s*$', '', doc.read_text(encoding='utf-8'), flags=re.M | re.S)
            for raw in LINK.findall(prose):
                destination = raw.strip('<>')
                parts = urlsplit(destination)
                if parts.scheme or parts.netloc or not parts.path:
                    continue
                target = (doc.parent / unquote(parts.path)).resolve()
                if not contained(target, folder.resolve()):
                    errors.append(f'{doc.relative_to(root)}: reference must be self-contained: {destination}')
                elif not target.exists():
                    errors.append(f'{doc.relative_to(root)}: missing reference: {destination}')
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', nargs='?', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate_pack(args.root)
    for error in errors:
        print('FAIL:', error, file=sys.stderr)
    if errors:
        return 1
    count = len(list((args.root / 'skills').glob('*/SKILL.md')))
    print(f'PASS: {count} skills; frontmatter, UI metadata and local resource links validated.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
