#!/usr/bin/env python3
"""Build a portable ZIP containing only Agent Skill runtime files."""

from __future__ import annotations

import argparse
import shutil
import tempfile
from pathlib import Path

from install_skill import PAYLOAD, SKILL_NAME, repository_root


def build_archive(output: Path) -> Path:
    root = repository_root()
    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="resume-interview-skill-") as temp:
        skill_dir = Path(temp) / SKILL_NAME
        skill_dir.mkdir()
        for relative_name in PAYLOAD:
            source = root / relative_name
            if not source.exists():
                continue
            target = skill_dir / relative_name
            if source.is_dir():
                shutil.copytree(source, target)
            else:
                shutil.copy2(source, target)
        created = Path(
            shutil.make_archive(str(output.with_suffix("")), "zip", temp)
        )
        if created != output:
            created.replace(output)
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=repository_root() / "dist" / f"{SKILL_NAME}.zip",
    )
    args = parser.parse_args()
    print(build_archive(args.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
