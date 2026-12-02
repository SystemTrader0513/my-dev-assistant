import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from tasks import initialize, snapshot, record
from validate import check_task

class TaskTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.task = initialize(self.root, 'sample', 'iterate')
        self.code = self.root / 'app.py'
        self.code.write_text('print(1)')
        self.output = self.task / 'evidence/run.txt'
        self.output.write_text('1 test passed')
        self.state_path = self.task / 'state.json'
        self.state = json.loads(self.state_path.read_text())
        self.state['acceptance'] = [{'id': 'AC1', 'description': 'runs', 'required_kind': 'deterministic'}]
        self.save()

    def save(self):
        self.state_path.write_text(json.dumps(self.state))

    def deliver(self):
        snapshot(self.root, 'sample', ['app.py'])
        record(self.root, 'sample', 'python -m unittest', self.output.relative_to(self.root).as_posix(), 0, 'deterministic', ['AC1'])
        state = json.loads(self.state_path.read_text())
        state['phase'] = 'DELIVERED'
        for name in ['delivery.md', 'takeover.md', 'change-plan.md']:
            (self.task / name).write_text('Documented decisions and findings')
        state['baseline'] = {'unavailable_reason': 'original tests require missing external credentials'}
        self.state = state
        self.save()

    def test_no_duplicate_and_traversal(self):
        with self.assertRaises(FileExistsError):
            initialize(self.root, 'sample', 'new')
        with self.assertRaises(ValueError):
            initialize(self.root, '../escape', 'new')

    def test_missing_evidence_rejects_delivery(self):
        self.state['phase'] = 'DELIVERED'
        self.save()
        self.assertTrue(check_task(self.root, 'sample'))

    def test_valid_delivery_then_changed_code(self):
        self.deliver()
        self.assertEqual([], check_task(self.root, 'sample'))
        self.code.write_text('print(2)')
        self.assertTrue(any('changed' in x for x in check_task(self.root, 'sample')))

    def test_changed_evidence_detected(self):
        self.deliver()
        self.output.write_text('different output')
        self.assertTrue(any('evidence' in x for x in check_task(self.root, 'sample')))

    def test_new_snapshot_cannot_reuse_old_evidence(self):
        self.deliver()
        self.code.write_text('new')
        snapshot(self.root, 'sample', ['app.py'])
        self.assertTrue(check_task(self.root, 'sample'))

    def test_changed_requirement_detected(self):
        self.deliver()
        (self.task / 'brief.md').write_text('new requirement')
        self.assertTrue(check_task(self.root, 'sample'))

    def test_simulation_cannot_satisfy_live_requirement(self):
        self.deliver()
        self.state['acceptance'][0]['required_kind'] = 'live'
        self.save()
        self.assertTrue(check_task(self.root, 'sample'))

    def test_acceptance_change_invalidates_old_receipts(self):
        self.deliver()
        self.state['acceptance'][0]['description'] = 'different behavior'
        self.save()
        self.assertTrue(check_task(self.root, 'sample'))

    def test_empty_baseline_object_rejected(self):
        self.deliver()
        self.state['baseline'] = {'something': 'not a baseline'}
        self.save()
        self.assertTrue(check_task(self.root, 'sample'))

    def test_bad_json_returns_diagnostic(self):
        self.state_path.write_text('[]')
        self.assertTrue(check_task(self.root, 'sample'))
        self.state_path.write_text('{')
        self.assertTrue(check_task(self.root, 'sample'))

    def test_no_snapshot_no_record(self):
        with self.assertRaises(ValueError):
            record(self.root, 'sample', 'test', self.output.relative_to(self.root).as_posix(), 0, 'mock', ['AC1'])

if __name__ == '__main__':
    unittest.main()
