import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from install import install
from validate import check_package

KIT = Path(__file__).resolve().parents[1]

class PackageTests(unittest.TestCase):
    def test_source_package(self):
        self.assertEqual([], check_package(KIT))

    def test_unrelated_customizations_are_not_validated(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name).resolve()
            install(KIT, root, True)
            (root / '.github/other.md').write_text('[private reference](not-present.md)')
            self.assertEqual([], check_package(root))

    def test_installed_package_and_broken_link(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name).resolve()
            result = install(KIT, root, True)
            self.assertFalse(result['conflicts'])
            self.assertEqual([], check_package(root))
            (root / '.agent-builder/templates/brief.md').unlink()
            self.assertTrue(any('broken local reference' in e for e in check_package(root)))

if __name__ == '__main__':
    unittest.main()
