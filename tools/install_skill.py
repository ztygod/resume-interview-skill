#!/usr/bin/env python3
"""Install this repository's Agent Skill into supported coding agents."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

SKILL_NAME = "resume-interview-skill"
PAYLOAD = ("SKILL.md", "references", "agents")
USER_DESTINATIONS = {
    "claude": Path(".claude/skills"),
    "codex": Path(".codex/skills"),
    "cursor": Path(".cursor/skills"),
    "gemini": Path(".gemini/skills"),
    "copilot": Path(".copilot/skills"),
    "windsurf": Path(".codeium/windsurf/skills"),
    "opencode": Path(".config/opencode/skills"),
}
PROJECT_DESTINATIONS = {
    "claude": Path(".claude/skills"),
    "codex": Path(".codex/skills"),
    "cursor": Path(".cursor/skills"),
    "gemini": Path(".gemini/skills"),
    "copilot": Path(".github/skills"),
    "windsurf": Path(".windsurf/skills"),
    "opencode": Path(".opencode/skills"),
}


def repository_root() -> Path:
    return Path(__file__).resolve().parent.parent


def install(
    agent: str,
    *,
    scope: str,
    project_dir: Path | None = None,
    force: bool = False,
    source_root: Path | None = None,
    home_dir: Path | None = None,
) -> Path:
    source = source_root or repository_root()
    home = home_dir or Path.home()
    destinations = USER_DESTINATIONS if scope == "user" else PROJECT_DESTINATIONS
    base = home if scope == "user" else (project_dir or Path.cwd())
    destination = base / destinations[agent] / SKILL_NAME

    if destination.exists():
        if not force:
            raise FileExistsError(
                f"{destination} already exists; use --force to replace it"
            )
        shutil.rmtree(destination)

    destination.mkdir(parents=True)
    for relative_name in PAYLOAD:
        item = source / relative_name
        if not item.exists():
            continue
        target = destination / relative_name
        if item.is_dir():
            shutil.copytree(item, target)
        else:
            shutil.copy2(item, target)
    return destination


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--agent",
        choices=(*USER_DESTINATIONS, "all"),
        required=True,
        help="Target coding agent, or all supported agents",
    )
    parser.add_argument("--scope", choices=("user", "project"), default="user")
    parser.add_argument(
        "--project-dir",
        type=Path,
        help="Project root for project-scoped installation (default: current directory)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace an existing installation",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    agents = tuple(USER_DESTINATIONS) if args.agent == "all" else (args.agent,)
    try:
        for agent in agents:
            destination = install(
                agent,
                scope=args.scope,
                project_dir=args.project_dir,
                force=args.force,
            )
            print(f"installed {agent}: {destination}")
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
