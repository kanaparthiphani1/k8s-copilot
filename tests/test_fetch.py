import subprocess
from pathlib import Path

import pytest

from k8s_copilot.ingestion.fetch import fetch_source
from k8s_copilot.ingestion.models import SourceConfig


def _make_repo(tmp_path: Path) -> Path:
    repo = tmp_path / "upstream"
    (repo / "docs").mkdir(parents=True)
    (repo / "docs" / "a.md").write_text("# A\n", encoding="utf-8")
    for cmd in (
        ["init", "-b", "main"],
        ["add", "."],
        ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-m", "init"],
    ):
        subprocess.run(["git", *cmd], cwd=repo, check=True, capture_output=True)
    return repo


def _source(repo: Path, **overrides: object) -> SourceConfig:
    data: dict[str, object] = {
        "name": "demo",
        "repo_url": repo.as_uri(),
        "ref": "main",
        "paths": ["docs"],
        "content_root": "",
        "site_url": "https://x",
        "license": "MIT",
        "doc_type": "docs",
    }
    data.update(overrides)
    return SourceConfig.model_validate(data)


def test_fetch_pins_sha_and_is_rerunnable(tmp_path: Path) -> None:
    source = _source(_make_repo(tmp_path))
    first = fetch_source(source, tmp_path / "raw")
    second = fetch_source(source, tmp_path / "raw")
    assert len(first.commit_sha) == 40
    assert first.file_count == 1
    assert second.commit_sha == first.commit_sha


def test_rejects_unsafe_ref(tmp_path: Path) -> None:
    source = _source(_make_repo(tmp_path), ref="--upload-pack=evil")
    with pytest.raises(ValueError):
        fetch_source(source, tmp_path / "raw")


def test_missing_path_fails(tmp_path: Path) -> None:
    source = _source(_make_repo(tmp_path), paths=["nope"])
    with pytest.raises(FileNotFoundError):
        fetch_source(source, tmp_path / "raw")
