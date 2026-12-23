from pathlib import Path

import pytest
from pydantic import ValidationError

from k8s_copilot.ingestion.sources import load_sources

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_real_sources_file_loads() -> None:
    sources = load_sources(REPO_ROOT / "config" / "sources.yaml")
    assert [s.name for s in sources] == ["kubernetes-docs", "helm-docs", "prometheus-docs"]


def test_rejects_path_traversal(tmp_path: Path) -> None:
    f = tmp_path / "s.yaml"
    f.write_text(
        "sources:\n"
        "  - {name: x, repo_url: u, paths: ['../etc'], content_root: c,"
        " site_url: s, license: l, doc_type: d}\n"
    )
    with pytest.raises(ValidationError):
        load_sources(f)
