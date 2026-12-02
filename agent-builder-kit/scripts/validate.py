"""Structural validation only: not proof of Copilot behavior or business quality."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
from common import root_path, safe_path, task_path, load_json, digest, value_digest
from tasks import PHASES, KINDS


def check_task(root: Path, task_id: str) -> list[str]:
    errors = []
    try:
        root = root_path(root)
        task = task_path(root, task_id)
        state = load_json(safe_path(root, (task / 'state.json').relative_to(root).as_posix()))
        if not isinstance(state, dict):
            return ['state must be an object']
        if state.get('schema_version') != 1 or state.get('task_id') != task_id:
            errors.append('schema_version or task_id invalid')
        if state.get('mode') not in ('new', 'iterate') or state.get('phase') not in PHASES:
            errors.append('mode or phase invalid')
        if type(state.get('revision')) is not int or state['revision'] < 1:
            errors.append('revision must be positive integer')
        for key in ('acceptance', 'open_issues', 'evidence'):
            if not isinstance(state.get(key), list):
                return errors + [f'{key} must be a list']
        if not isinstance(state.get('next_step'), str) or not state['next_step'].strip():
            errors.append('next_step required')
        if state.get('phase') != 'DELIVERED':
            return errors
        if state['open_issues']:
            errors.append('unresolved issues: use EVALUATE/WAITING_INPUT/BLOCKED rather than DELIVERED')
        snap = state.get('snapshot', {})
        if not isinstance(snap, dict) or not isinstance(snap.get('files'), dict) or not snap['files']:
            return errors + ['delivery requires nonempty code snapshot']
        if (snap.get('revision') != state['revision'] or snap.get('brief_sha256') != digest(task / 'brief.md')
                or snap.get('acceptance_sha256') != value_digest(state['acceptance'])):
            errors.append('requirements changed since snapshot')
        for rel, expected in snap['files'].items():
            if digest(safe_path(root, rel)) != expected:
                errors.append(f'code changed: {rel}')
        for rel in ('delivery.md', * (('takeover.md', 'change-plan.md') if state['mode'] == 'iterate' else ())):
            f = safe_path(root, (task / rel).relative_to(root).as_posix())
            if not f.is_file() or not f.read_text(encoding='utf-8').strip():
                errors.append(f'missing delivery artifact: {rel}')
        if state['mode'] == 'iterate':
            baseline = state.get('baseline')
            if not isinstance(baseline, dict) or not (
                isinstance(baseline.get('files'), dict) and bool(baseline['files'])
                or isinstance(baseline.get('unavailable_reason'), str) and bool(baseline['unavailable_reason'].strip())
            ):
                errors.append('iteration needs baseline files or explicit unavailable_reason')
        acceptance = state['acceptance']
        ids = [c['id'] for c in acceptance]
        if not ids or len(ids) != len(set(ids)):
            errors.append('nonempty unique acceptance ids required')
        passing = []
        for item in state['evidence']:
            out = safe_path(root, item['output'])
            if not out.is_relative_to(task / 'evidence'):
                errors.append('evidence must belong to task')
            elif digest(out) != item['output_sha256']:
                errors.append(f'evidence changed: {item["output"]}')
            elif item.get('snapshot') == snap and item.get('exit_code') == 0 and item.get('kind') in KINDS:
                passing.append(item)
        for criterion in acceptance:
            kind = criterion.get('required_kind')
            if kind not in KINDS or not criterion.get('description', '').strip():
                errors.append(f'invalid acceptance criterion: {criterion.get("id")}')
            elif not any(criterion['id'] in e.get('criteria', []) and e['kind'] == kind for e in passing):
                errors.append(f'no current {kind} passing evidence for {criterion["id"]}')
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        errors.append(f'invalid task: {exc}')
    return errors


def check_package(root: Path) -> list[str]:
    """Check native discovery paths and Markdown references in source or installed tree."""
    root = root_path(root)
    errors = []
    resources = root / '.agent-builder' if (root / '.agent-builder/knowledge').is_dir() else root
    agent = root / '.github/agents/agent-builder.agent.md'
    skills = root / '.github/skills'
    names = ['requirements', 'iteration', 'architecture', 'implementation', 'evaluation', 'debugging', 'delivery']
    customizations = [agent, *(skills / f'agent-{n}/SKILL.md' for n in names)]
    for file in customizations:
        if not file.is_file():
            errors.append(f'missing customization: {file.relative_to(root)}')
            continue
        content = file.read_text(encoding='utf-8')
        match = re.match(r'\A---\n(.*?)\n---\n', content, re.S)
        if not match or not all(re.search(rf'^{key}:\s*\S', match[1], re.M) for key in ('name', 'description')):
            errors.append(f'frontmatter missing required fields: {file.relative_to(root)}')
    reference_files = [f for f in customizations if f.is_file()]
    for base in (resources / 'knowledge', resources / 'templates', resources / 'examples'):
        reference_files.extend(base.rglob('*.md'))
    for file in reference_files:
        for ref in re.findall(r'\[[^\]]*\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
            if '://' in ref or ref.startswith('#'):
                continue
            dest = (file.parent / ref.split('#')[0]).resolve()
            if not dest.is_relative_to(root) or not dest.exists():
                errors.append(f'broken local reference: {file.relative_to(root)} -> {ref}')
    manifest = resources / 'knowledge/source-map.json'
    if not manifest.is_file():
        errors.append('missing source map')
    else:
        try:
            entries = load_json(manifest)
            if len([e for e in entries if e['core']]) != 27:
                errors.append('expected 27 core patterns in source map')
            for e in entries:
                if not (resources / e['reference']).is_file() or not e['source']:
                    errors.append(f'missing pattern reference: {e["id"]}')
        except (OSError, ValueError, TypeError, KeyError) as exc:
            errors.append(f'invalid source map: {exc}')
    return errors


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, required=True)
    p.add_argument('--task')
    args = p.parse_args()
    try:
        errors = check_task(args.root, args.task) if args.task else check_package(args.root)
    except (ValueError, OSError) as exc:
        errors = [str(exc)]
    print(json.dumps({'scope': 'task' if args.task else 'package', 'structural_errors': errors,
                      'notice': 'Does not establish command authenticity, snapshot completeness, business correctness or live Copilot behavior.'}, ensure_ascii=False, indent=2))
    return bool(errors)

if __name__ == '__main__':
    raise SystemExit(main())
