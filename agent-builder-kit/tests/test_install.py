import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from install import install

class InstallTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name).resolve()
        self.src = self.base / 'kit'
        self.target = self.base / 'repo'
        self.target.mkdir()
        for rel in ['.github/agents/builder.agent.md', 'knowledge/index.md', 'scripts/common.py']:
            f = self.src / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(rel)

    def test_dry_run_and_idempotency(self):
        self.assertEqual(3, len(install(self.src, self.target)['added']))
        self.assertFalse((self.target / '.github').exists())
        install(self.src, self.target, True)
        self.assertTrue((self.target / '.agent-builder/knowledge/index.md').exists())
        self.assertEqual(3, len(install(self.src, self.target, True)['skipped']))

    def test_conflict_prevents_all_writes(self):
        f = self.target / '.agent-builder/knowledge/index.md'
        f.parent.mkdir(parents=True)
        f.write_text('mine')
        result = install(self.src, self.target, True)
        self.assertTrue(result['conflicts'])
        self.assertEqual('mine', f.read_text())
        self.assertFalse((self.target / '.github').exists())

    def test_symlink_destination_rejected(self):
        outside = self.base / 'outside'
        outside.mkdir()
        (self.target / '.github').symlink_to(outside, target_is_directory=True)
        self.assertTrue(install(self.src, self.target, True)['conflicts'])
        self.assertEqual([], list(outside.iterdir()))

    def test_file_ancestor_rejected(self):
        (self.target / '.github').write_text('file')
        self.assertTrue(install(self.src, self.target, True)['conflicts'])
        self.assertFalse((self.target / '.agent-builder').exists())

    def test_source_symlink_rejected(self):
        (self.src / 'knowledge/index.md').unlink()
        (self.src / 'knowledge/index.md').symlink_to(self.src / 'scripts/common.py')
        with self.assertRaises(ValueError):
            install(self.src, self.target, True)
        self.assertEqual([], list(self.target.iterdir()))

    def test_failed_write_rolls_back(self):
        from install import write_new
        calls = 0
        def failing(path, content):
            nonlocal calls
            calls += 1
            if calls == 2:
                raise OSError('disk full')
            return write_new(path, content)
        with patch('install.write_new', side_effect=failing):
            with self.assertRaises(OSError):
                install(self.src, self.target, True)
        self.assertEqual([], list(self.target.rglob('*')))

    def test_symlink_root_rejected(self):
        link = self.base / 'linked'
        link.symlink_to(self.target, target_is_directory=True)
        with self.assertRaises(ValueError):
            install(self.src, link, True)

if __name__ == '__main__':
    unittest.main()
