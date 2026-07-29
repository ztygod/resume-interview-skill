import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))

from install_skill import install  # noqa: E402


def test_installs_project_skill_payload(tmp_path: Path) -> None:
    source = tmp_path / "source"
    source.mkdir()
    (source / "SKILL.md").write_text("---\nname: resume-interview-skill\n---\n")
    (source / "references").mkdir()
    (source / "references" / "schema.md").write_text("# Schema")
    project = tmp_path / "consumer"

    destination = install(
        "claude",
        scope="project",
        project_dir=project,
        source_root=source,
    )

    assert destination == project / ".claude/skills/resume-interview-skill"
    assert (destination / "SKILL.md").is_file()
    assert (destination / "references/schema.md").is_file()


def test_does_not_overwrite_existing_skill(tmp_path: Path) -> None:
    source = tmp_path / "source"
    source.mkdir()
    (source / "SKILL.md").write_text("new")
    destination = tmp_path / ".codex/skills/resume-interview-skill"
    destination.mkdir(parents=True)
    (destination / "SKILL.md").write_text("existing")

    with pytest.raises(FileExistsError):
        install(
            "codex",
            scope="project",
            project_dir=tmp_path,
            source_root=source,
        )

    assert (destination / "SKILL.md").read_text() == "existing"
