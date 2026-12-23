from pathlib import Path

import yaml
from pydantic import BaseModel

from k8s_copilot.ingestion.models import SourceConfig


class _SourcesFile(BaseModel):
    sources: list[SourceConfig]


def load_sources(path: Path) -> list[SourceConfig]:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    sources = _SourcesFile.model_validate(raw).sources
    names = [s.name for s in sources]
    if len(names) != len(set(names)):
        raise ValueError("duplicate source names in sources config")
    return sources
