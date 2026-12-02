"""Initialize task records and bind observed evidence to selected code files."""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
from common import root_path, task_path, safe_path, digest, load_json, save_json, value_digest

KINDS = ('deterministic', 'mock', 'live', 'manual')
PHASES = ('DISCOVER', 'DESIGN', 'BUILD', 'EVALUATE', 'DELIVERED', 'WAITING_INPUT', 'BLOCKED')


def initialize(root: Path, task_id: str, mode: str) -> Path:
    root = root_path(root)
    if mode not in ('new', 'iterate'):
        raise ValueError('mode must be new or iterate')
    task = task_path(root, task_id)
    task.mkdir(parents=True, exist_ok=False)
    (task / 'evidence').mkdir()
    brief = task / 'brief.md'
    brief.write_text('# Task brief\n\nRecord goal, scope, constraints and numbered acceptance criteria before implementation.\n', encoding='utf-8')
    (task / 'journal.md').write_text('# Journal\n\nRecord decisions, sources, failures and next action.\n', encoding='utf-8')
    save_json(task / 'state.json', {
        'schema_version': 1, 'task_id': task_id, 'mode': mode,
        'phase': 'DISCOVER', 'revision': 1, 'target': '',
        'acceptance': [], 'open_issues': [], 'next_step': 'Inspect repository and complete brief',
        'snapshot': {}, 'baseline': {}, 'evidence': [],
    })
    return task


def read_state(root: Path, task_id: str):
    task = task_path(root, task_id)
    state = load_json(safe_path(root, (task / 'state.json').relative_to(root).as_posix()))
    if not isinstance(state, dict):
        raise ValueError('state must be an object')
    return task, state


def snapshot(root: Path, task_id: str, files: list[str], baseline: bool = False) -> dict:
    root = root_path(root)
    task, state = read_state(root, task_id)
    if not files:
        raise ValueError('include implementation, prompts, config and test files explicitly')
    hashes = {}
    for rel in files:
        f = safe_path(root, rel)
        if f.is_relative_to(task) or '.agent-builder' in Path(rel).parts:
            raise ValueError('snapshot must include business files, not task/kit records')
        hashes[rel] = digest(f)
    value = {'files': hashes, 'brief_sha256': digest(task / 'brief.md'), 'revision': state['revision'], 'acceptance_sha256': value_digest(state['acceptance'])}
    if baseline:
        state['baseline'] = value
    else:
        state['snapshot'] = value
    save_json(task / 'state.json', state)
    return value


def record(root: Path, task_id: str, command: str, output: str, exit_code: int,
           kind: str, criteria: list[str]) -> dict:
    root = root_path(root)
    task, state = read_state(root, task_id)
    if kind not in KINDS or not criteria or not command.strip():
        raise ValueError('command, known evidence kind and criteria required')
    if not state.get('snapshot', {}).get('files'):
        raise ValueError('capture current snapshot before running checks')
    # Ensure no code changed between snapshot and receipt registration.
    for rel, expected in state['snapshot']['files'].items():
        if digest(safe_path(root, rel)) != expected:
            raise ValueError(f'changed since snapshot: {rel}; rerun check on new snapshot')
    if state['snapshot'].get('revision') != state['revision'] or state['snapshot'].get('acceptance_sha256') != value_digest(state['acceptance']):
        raise ValueError('acceptance or revision changed since snapshot')
    if digest(task / 'brief.md') != state['snapshot']['brief_sha256']:
        raise ValueError('brief changed since snapshot')
    out = safe_path(root, output)
    if not out.is_relative_to(task / 'evidence'):
        raise ValueError('output must be inside this task evidence directory')
    item = {'command': command, 'output': output, 'output_sha256': digest(out),
            'exit_code': exit_code, 'kind': kind, 'criteria': criteria,
            'snapshot': state['snapshot'], 'created_at': datetime.now(timezone.utc).isoformat()}
    state.setdefault('evidence', []).append(item)
    save_json(task / 'state.json', state)
    return item


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='action', required=True)
    for action in ('init', 'snapshot', 'record'):
        a = sub.add_parser(action)
        a.add_argument('--root', type=Path, required=True)
        a.add_argument('--id', required=True)
        if action == 'init':
            a.add_argument('--mode', choices=('new', 'iterate'), required=True)
        elif action == 'snapshot':
            a.add_argument('--file', action='append', required=True)
            a.add_argument('--baseline', action='store_true')
        else:
            a.add_argument('--command', required=True)
            a.add_argument('--output', required=True)
            a.add_argument('--exit-code', type=int, required=True)
            a.add_argument('--kind', choices=KINDS, required=True)
            a.add_argument('--criterion', action='append', required=True)
    a = p.parse_args()
    try:
        if a.action == 'init':
            result = str(initialize(a.root, a.id, a.mode))
        elif a.action == 'snapshot':
            result = snapshot(a.root, a.id, a.file, a.baseline)
        else:
            result = record(a.root, a.id, a.command, a.output, a.exit_code, a.kind, a.criterion)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'ERROR: {exc}')
        return 1

if __name__ == '__main__':
    raise SystemExit(main())
