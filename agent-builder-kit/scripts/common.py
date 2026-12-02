"""Local paths, JSON and content identities; never executes project commands."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re


def root_path(value: Path) -> Path:
    value = Path(value).absolute()
    for part in [value, *value.parents]:
        if part.is_symlink():
            raise ValueError(f'symlink root/ancestor: {part}')
    if not value.is_dir():
        raise ValueError(f'root must be an existing directory: {value}')
    return value


def safe_path(root: Path, relative: str) -> Path:
    rel = Path(relative)
    if not relative or rel.is_absolute() or '..' in rel.parts or '\\' in relative:
        raise ValueError(f'unsafe relative path: {relative}')
    dest = root / rel
    for part in [dest, *dest.parents]:
        if part == root:
            break
        if part.is_symlink():
            raise ValueError(f'symlink path: {part}')
        if part != dest and part.exists() and not part.is_dir():
            raise ValueError(f'file ancestor: {part}')
    return dest


def task_path(root: Path, task_id: str) -> Path:
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,63}', task_id):
        raise ValueError('task id: 1-64 lowercase letters, digits or hyphens')
    return safe_path(root, f'.agent-builder/tasks/{task_id}')


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path: Path):
    return json.loads(path.read_text(encoding='utf-8'))


def save_json(path: Path, value) -> None:
    # Same-directory replacement protects readers from partial JSON.
    import os
    import tempfile
    fd, name = tempfile.mkstemp(prefix='.state-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write('\n')
        Path(name).replace(path)
    finally:
        Path(name).unlink(missing_ok=True)


def value_digest(value) -> str:
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
