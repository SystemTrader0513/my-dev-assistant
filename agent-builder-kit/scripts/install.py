"""Preflight and install the kit without replacing existing files."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from common import root_path, safe_path

RESOURCES = ('knowledge', 'templates', 'examples', 'scripts')


def payload(source: Path):
    source = root_path(source)
    for folder in ('.github', '.agent-builder', *RESOURCES):
        base = safe_path(source, folder)
        if not base.exists():
            continue
        for f in sorted(base.rglob('*')):
            safe_path(source, f.relative_to(source).as_posix())
            if f.is_file() and '__pycache__' not in f.parts and f.suffix != '.pyc':
                rel = f.relative_to(source).as_posix()
                yield rel if folder in ('.github', '.agent-builder') else '.agent-builder/' + rel, f.read_bytes()
    for name in ('README.md', 'LICENSE', 'THIRD_PARTY_NOTICES.md'):
        f = safe_path(source, name)
        if f.is_file():
            yield '.agent-builder/' + name, f.read_bytes()


def write_new(path: Path, content: bytes) -> None:
    stream = path.open('xb')
    try:
        with stream:
            stream.write(content)
    except BaseException:
        path.unlink(missing_ok=True)
        raise


def install(source: Path, target: Path, apply: bool = False) -> dict:
    target = root_path(target)
    result = {'added': [], 'skipped': [], 'conflicts': [], 'applied': False}
    writes = []
    for rel, content in payload(source):
        try:
            dest = safe_path(target, rel)
            if dest.exists():
                if dest.is_file() and dest.read_bytes() == content:
                    result['skipped'].append(rel)
                else:
                    result['conflicts'].append(rel)
            else:
                writes.append((rel, content))
                result['added'].append(rel)
        except (ValueError, OSError) as exc:
            result['conflicts'].append(f'{rel}: {exc}')
    if not apply or result['conflicts']:
        return result
    made_files, made_dirs = [], []
    try:
        for rel, content in writes:
            dest = safe_path(target, rel)
            missing = []
            parent = dest.parent
            while not parent.exists():
                missing.append(parent)
                parent = parent.parent
            for directory in reversed(missing):
                directory.mkdir()
                made_dirs.append(directory)
            # Exclusive creation prevents accidental overwrite after preflight.
            write_new(dest, content)
            made_files.append(dest)
        result['applied'] = True
        return result
    except BaseException:
        for f in reversed(made_files):
            f.unlink()
        for directory in reversed(made_dirs):
            directory.rmdir()
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target', required=True, type=Path)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        result = install(Path(__file__).resolve().parents[1], args.target, args.apply)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if result['conflicts'] else 0
    except (ValueError, OSError) as exc:
        print(f'ERROR: {exc}')
        return 1

if __name__ == '__main__':
    raise SystemExit(main())
