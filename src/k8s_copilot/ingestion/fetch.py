import logging
import os
import re
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

from k8s_copilot.config import get_settings
from k8s_copilot.ingestion.models import Manifest, ManifestEntry, SourceConfig
from k8s_copilot.ingestion.report import RunReport
from k8s_copilot.ingestion.sources import load_sources
from k8s_copilot.logging import configure_logging

log = logging.getLogger(__name__)

_SAFE_REF = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._/-]*$")
_GIT = ["git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false"]
_NETWORK_RETRIES = 3
_TIMEOUT_SECONDS = 600


def _git(args: list[str], cwd: Path | None = None, retries: int = 1) -> str:
    error = ""
    for attempt in range(1, retries + 1):
        try:
            result = subprocess.run(
                [*_GIT, *args],
                cwd=cwd,
                check=True,
                capture_output=True,
                text=True,
                timeout=_TIMEOUT_SECONDS,
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError as exc:
            error = f"git {args[0]} failed: {exc.stderr.strip()}"
        except subprocess.TimeoutExpired:
            error = f"git {args[0]} timed out"
        if attempt < retries:
            log.warning(
                "git failed, retrying", extra={"fields": {"cmd": args[0], "attempt": attempt}}
            )
            time.sleep(2**attempt)
    raise RuntimeError(error)


def fetch_source(source: SourceConfig, raw_dir: Path) -> ManifestEntry:
    if not _SAFE_REF.match(source.ref):
        raise ValueError(f"{source.name}: unsafe ref: {source.ref!r}")

    dest = raw_dir / source.name
    if not (dest / ".git").exists():
        raw_dir.mkdir(parents=True, exist_ok=True)
        _git(
            [
                "clone",
                "--filter=blob:none",
                "--no-checkout",
                "--depth",
                "1",
                "--",
                source.repo_url,
                str(dest),
            ],
            retries=_NETWORK_RETRIES,
        )
    _git(["sparse-checkout", "set", "--cone", *source.paths], cwd=dest)
    _git(["fetch", "--depth", "1", "origin", source.ref], cwd=dest, retries=_NETWORK_RETRIES)
    _git(["checkout", "--detach", "FETCH_HEAD"], cwd=dest)
    commit_sha = _git(["rev-parse", "HEAD"], cwd=dest)

    file_count = 0
    for path in source.paths:
        root = dest / path
        if not root.is_dir():
            raise FileNotFoundError(f"{source.name}: path not found after checkout: {path}")
        file_count += sum(1 for p in root.rglob("*") if p.suffix in {".md", ".mdx"})
    if file_count == 0:
        raise ValueError(f"{source.name}: no markdown files found")

    return ManifestEntry(
        name=source.name,
        repo_url=source.repo_url,
        ref=source.ref,
        commit_sha=commit_sha,
        license=source.license,
        paths=source.paths,
        file_count=file_count,
        fetched_at=datetime.now(UTC),
    )


def _write_manifest(manifest: Manifest, raw_dir: Path) -> None:
    raw_dir.mkdir(parents=True, exist_ok=True)
    target = raw_dir / "manifest.json"
    tmp = target.with_suffix(".tmp")
    tmp.write_text(manifest.model_dump_json(indent=2), encoding="utf-8")
    os.replace(tmp, target)


def main() -> int:
    settings = get_settings()
    configure_logging(settings.log_level)
    report = RunReport()
    entries: list[ManifestEntry] = []

    for source in load_sources(settings.sources_file):
        stats = report.stats(source.name)
        try:
            entry = fetch_source(source, settings.raw_data_dir)
        except (RuntimeError, ValueError, OSError) as exc:
            stats.failed += 1
            report.errors.append(f"{source.name}: {exc}")
            log.error("fetch failed", extra={"fields": {"source": source.name, "error": str(exc)}})
            continue
        stats.docs = entry.file_count
        entries.append(entry)
        log.info(
            "source fetched",
            extra={
                "fields": {
                    "source": source.name,
                    "commit": entry.commit_sha,
                    "files": entry.file_count,
                }
            },
        )

    _write_manifest(
        Manifest(generated_at=datetime.now(UTC), sources=entries), settings.raw_data_dir
    )
    report.finish()
    log.info("run report", extra={"fields": {"path": str(report.write(settings.runs_dir))}})
    return 1 if report.total_failed else 0


if __name__ == "__main__":
    sys.exit(main())
