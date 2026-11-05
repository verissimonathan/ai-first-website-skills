import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'validate_pack.py'

class PackValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.skill = self.root / 'skills' / 'example-skill'
        (self.skill / 'agents').mkdir(parents=True)
        self.write_skill()
        (self.skill / 'agents' / 'openai.yaml').write_text('interface:\n  display_name: "Example"\n  short_description: "Example skill for pack validation"\n  default_prompt: "Use $example-skill to inspect a page."\n')

    def write_skill(self, name='example-skill', body='Instructions.'):
        (self.skill / 'SKILL.md').write_text(f'---\nname: {name}\ndescription: Use when a website needs inspection.\nmetadata:\n  version: "1.0.0"\n---\n\n{body}\n')

    def validate(self):
        self.assertTrue(SCRIPT.is_file(), 'Pack validator is not implemented')
        spec = importlib.util.spec_from_file_location('validate_pack', SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.validate_pack(self.root)

    def test_valid_installable_skill_passes(self):
        self.assertEqual(self.validate(), [])

    def test_missing_local_reference_fails(self):
        self.write_skill(body='Read [guide](references/missing.md).')
        self.assertTrue(any('missing.md' in e for e in self.validate()))

    def test_name_must_match_discovery_folder(self):
        self.write_skill(name='different-name')
        self.assertTrue(any('name' in e for e in self.validate()))

    def test_prompt_must_invoke_its_skill(self):
        (self.skill / 'agents' / 'openai.yaml').write_text('interface:\n  default_prompt: "Use $other-skill."\n')
        self.assertTrue(any('default_prompt' in e for e in self.validate()))

    def test_skill_reference_cannot_depend_on_repository_outside_install(self):
        (self.root / 'guide.md').write_text('Only present in the repository.')
        self.write_skill(body='Read [guide](../../guide.md).')
        self.assertTrue(any('self-contained' in e for e in self.validate()))

if __name__ == '__main__':
    unittest.main()
