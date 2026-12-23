import uuid
from datetime import UTC, datetime
from pathlib import Path

from pydantic import BaseModel, Field


class SourceStats(BaseModel):
    docs: int = 0
    chunks: int = 0
    embedded: int = 0
    skipped: int = 0
    deleted: int = 0
    failed: int = 0


class RunReport(BaseModel):
    run_id: str = Field(default_factory=lambda: uuid.uuid4().hex)
    started_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    finished_at: datetime | None = None
    sources: dict[str, SourceStats] = Field(default_factory=dict[str, SourceStats])
    errors: list[str] = Field(default_factory=list[str])

    def stats(self, source: str) -> SourceStats:
        return self.sources.setdefault(source, SourceStats())

    @property
    def total_failed(self) -> int:
        return sum(s.failed for s in self.sources.values())

    def finish(self) -> None:
        self.finished_at = datetime.now(UTC)

    def write(self, directory: Path) -> Path:
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{self.run_id}.json"
        path.write_text(self.model_dump_json(indent=2), encoding="utf-8")
        return path
