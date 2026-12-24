from datetime import datetime
from pathlib import PurePosixPath

from pydantic import BaseModel, ConfigDict, Field, field_validator


class SourceConfig(BaseModel):
    model_config = ConfigDict(frozen=True)

    name: str = Field(min_length=1)
    repo_url: str
    ref: str = "main"
    paths: list[str] = Field(min_length=1)
    content_root: str
    site_url: str
    license: str
    doc_type: str
    exclude: list[str] = Field(default_factory=list[str])

    @field_validator("paths")
    @classmethod
    def _paths_are_safe(cls, paths: list[str]) -> list[str]:
        for p in paths:
            pure = PurePosixPath(p)
            if pure.is_absolute() or ".." in pure.parts:
                raise ValueError(f"unsafe path in source config: {p}")
        return paths


class Document(BaseModel):
    model_config = ConfigDict(frozen=True)

    source: str
    path: str  # repo-relative path
    url: str  # citation URL
    title: str
    text: str
    content_hash: str  # sha256 of text


class Chunk(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str  # deterministic, derived from source + path + content_hash
    source: str
    source_url: str
    title: str
    section: str
    doc_type: str
    license: str
    text: str
    content_hash: str
    chunk_index: int
    ingested_at: datetime


class ManifestEntry(BaseModel):
    model_config = ConfigDict(frozen=True)

    name: str
    repo_url: str
    ref: str
    commit_sha: str
    license: str
    paths: list[str]
    file_count: int
    fetched_at: datetime


class Manifest(BaseModel):
    generated_at: datetime
    sources: list[ManifestEntry]
