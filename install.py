#!/usr/bin/env python3
"""Link this checkout into the current user's Codex skills directory."""
import os
from pathlib import Path
import sys


def install():
    root = Path(__file__).resolve().parent / "skills"
    home = Path(os.environ.get("CODEX_HOME") or "~/.codex").expanduser()
    dest = home / "skills"
    sources = sorted(root.glob("nutrition-*/SKILL.md"))
    if not sources:
        raise ValueError("No matching skills in this checkout.")
    pending = {}
    for file in sources:
        src = file.parent
        target = dest / src.name
        if file.is_symlink() or src.is_symlink():
            raise ValueError(f"Expected a local skill directory at {src}")
        if target.is_symlink() and target.resolve() == src:
            continue
        if os.path.lexists(target):
            raise ValueError(f"Existing skill conflicts with this install at {target}")
        pending[target] = src
    dest.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for target, src in pending.items():
            target.symlink_to(src, target_is_directory=True)
            created.append(target)
    except OSError:
        for target in reversed(created):
            if target.is_symlink() and target.resolve() == pending[target]:
                target.unlink()
        raise
    print(f"{len(sources)} skills available, {len(created)} new links in {dest}")


if __name__ == "__main__":
    try:
        install()
    except (OSError, ValueError, RuntimeError) as exc:
        sys.exit(str(exc))
