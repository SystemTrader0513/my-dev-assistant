"""Real CLI lifecycle against a disposable partial business implementation."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

KIT = Path(__file__).resolve().parents[1]

class LifecycleTests(unittest.TestCase):
    def test_install_takeover_fix_record_and_invalidation(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name).resolve()
            def run(*args, expected=0):
                result = subprocess.run([sys.executable, '-B', *map(str, args)], cwd=root,
                                        capture_output=True, text=True)
                self.assertEqual(expected, result.returncode, result.stdout + result.stderr)
                return result
            run(KIT / 'scripts/install.py', '--target', root, '--apply')
            scripts = root / '.agent-builder/scripts'
            run(scripts / 'validate.py', '--root', root)
            run(scripts / 'tasks.py', 'init', '--root', root, '--id', 'takeover', '--mode', 'iterate')
            task = root / '.agent-builder/tasks/takeover'
            state_path = task / 'state.json'
            state = json.loads(state_path.read_text())
            state['target'] = 'agent.py'
            state['acceptance'] = [{'id': 'AC1', 'description': 'reject negative tool budget', 'required_kind': 'deterministic'}]
            state_path.write_text(json.dumps(state))
            (task / 'brief.md').write_text('Preserve function signature; reject negative tool budget.')
            (root / 'agent.py').write_text('def valid_budget(n):\n    return True\n')
            (root / 'test_business.py').write_text('from agent import valid_budget\nassert not valid_budget(-1)\nprint("boundary passed")\n')
            baseline = run('test_business.py', expected=1)
            (task / 'evidence/baseline.txt').write_text(baseline.stdout + baseline.stderr)
            run(scripts / 'tasks.py', 'snapshot', '--root', root, '--id', 'takeover', '--baseline', '--file', 'agent.py', '--file', 'test_business.py')
            (root / 'agent.py').write_text('def valid_budget(n):\n    return n >= 0\n')
            run(scripts / 'tasks.py', 'snapshot', '--root', root, '--id', 'takeover', '--file', 'agent.py', '--file', 'test_business.py')
            passing = run('test_business.py')
            (task / 'evidence/fixed.txt').write_text(passing.stdout + passing.stderr)
            run(scripts / 'tasks.py', 'record', '--root', root, '--id', 'takeover', '--command', 'python test_business.py', '--output', '.agent-builder/tasks/takeover/evidence/fixed.txt', '--exit-code', 0, '--kind', 'deterministic', '--criterion', 'AC1')
            for f in ['takeover.md', 'change-plan.md', 'delivery.md']:
                (task / f).write_text('Original failure reproduced; boundary fixed, same public signature; offline only.')
            state = json.loads(state_path.read_text())
            state['phase'] = 'DELIVERED'
            state['next_step'] = 'No live model evaluation in this offline task scope'
            state_path.write_text(json.dumps(state))
            run(scripts / 'validate.py', '--root', root, '--task', 'takeover')
            (root / 'agent.py').write_text('def valid_budget(n):\n    return True\n')
            result = run(scripts / 'validate.py', '--root', root, '--task', 'takeover', expected=1)
            self.assertIn('code changed', result.stdout)

if __name__ == '__main__':
    unittest.main()
