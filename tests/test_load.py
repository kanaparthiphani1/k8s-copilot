from pathlib import Path

from k8s_copilot.ingestion.load import load_documents
from k8s_copilot.ingestion.models import SourceConfig
from k8s_copilot.ingestion.report import RunReport


def test_exclude_patterns_are_skipped(tmp_path: Path) -> None:
    repo = tmp_path / "demo" / "docs"
    repo.mkdir(parents=True)
    body = "# T\n\n" + "text " * 60
    (repo / "keep.md").write_text(body, encoding="utf-8")
    (repo / "changelog.md").write_text(body, encoding="utf-8")
    source = SourceConfig(
        name="demo",
        repo_url="u",
        paths=["docs"],
        content_root="",
        site_url="https://x",
        license="l",
        doc_type="d",
        exclude=["docs/changelog.md"],
    )
    docs = load_documents(source, tmp_path, RunReport())
    assert [d.path for d in docs] == ["docs/keep.md"]
