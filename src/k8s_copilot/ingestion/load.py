import hashlib
import logging
import re
from fnmatch import fnmatch
from pathlib import Path

from k8s_copilot.ingestion.clean import build_url, clean_markdown, split_front_matter
from k8s_copilot.ingestion.models import Document, SourceConfig
from k8s_copilot.ingestion.report import RunReport

log = logging.getLogger(__name__)

_SUFFIXES = {".md", ".mdx"}
_MIN_CHARS = 100
_H1 = re.compile(r"^#\s+(.+)$", re.MULTILINE)


def _is_partial(file: Path) -> bool:
    return file.name.startswith("_") and file.name != "_index.md"


def _title(meta: dict[str, object], text: str, file: Path) -> str:
    raw = meta.get("title")
    if isinstance(raw, str) and raw.strip():
        return raw.strip()
    match = _H1.search(text)
    return match.group(1).strip() if match else file.stem


def load_documents(source: SourceConfig, raw_dir: Path, report: RunReport) -> list[Document]:
    repo = raw_dir / source.name
    stats = report.stats(source.name)
    documents: list[Document] = []
    skipped = 0

    for sub in source.paths:
        for file in sorted((repo / sub).rglob("*")):
            if file.suffix not in _SUFFIXES or _is_partial(file):
                continue
            rel = file.relative_to(repo).as_posix()
            if any(fnmatch(rel, pattern) for pattern in source.exclude):
                continue
            try:
                raw = file.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                stats.failed += 1
                report.errors.append(f"{source.name}: {file}: {exc}")
                continue
            meta, body = split_front_matter(raw)
            text = clean_markdown(body, mdx=file.suffix == ".mdx")
            if len(text) < _MIN_CHARS:
                skipped += 1
                continue
            documents.append(
                Document(
                    source=source.name,
                    path=rel,
                    url=build_url(source, rel),
                    title=_title(meta, text, file),
                    text=text,
                    content_hash=hashlib.sha256(text.encode("utf-8")).hexdigest(),
                )
            )

    stats.docs = len(documents)
    log.info(
        "documents loaded",
        extra={
            "fields": {"source": source.name, "documents": len(documents), "skipped_short": skipped}
        },
    )
    return documents
