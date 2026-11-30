import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / 'skills' / 'claude-seo'


@unittest.skipUnless(shutil.which('bash'), 'Bash is required by the Codex launcher')
class ClaudeSeoInstallationTests(unittest.TestCase):
    def test_complete_skill_runs_from_outside_the_checkout(self):
        with tempfile.TemporaryDirectory(prefix='ai-first-claude-seo-') as tmp:
            root = Path(tmp)
            installed = root / 'codex skills' / 'claude-seo'
            shutil.copytree(SKILL, installed)
            data = root / 'isolated runtime'
            project = root / 'audited project'
            project.mkdir()
            result = subprocess.run(
                ['bash', str(installed / 'scripts' / 'claude-seo'), 'doctor', '--json'],
                cwd=project,
                env={
                    **os.environ,
                    'CLAUDE_SEO_DATA_DIR': str(data),
                    'CLAUDE_SEO_PYTHON': sys.executable,
                },
                capture_output=True,
                text=True,
                timeout=15,
            )
            self.assertEqual(result.returncode, 3, result.stderr)
            state = json.loads(result.stdout)
            self.assertEqual(state['plugin_version'], '2.6.2')
            self.assertEqual(state['mode'], 'override')
            self.assertFalse(state['ready'])
            self.assertIn('managed environment is missing', state['reasons'])
            self.assertFalse(data.exists())
            self.assertEqual(list(project.iterdir()), [])
