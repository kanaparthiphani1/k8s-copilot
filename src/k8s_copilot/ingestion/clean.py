import re
from collections.abc import Callable
from pathlib import PurePosixPath
from typing import cast

import yaml

from k8s_copilot.ingestion.models import SourceConfig

_FRONT_MATTER = re.compile(r"\A---[ \t]*\n(.*?)\n---[ \t]*\n", re.DOTALL)
_FENCE = re.compile(r"(^[ \t]*(?:```|~~~).*?^[ \t]*(?:```|~~~)[ \t]*$)", re.DOTALL | re.MULTILINE)
_HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
_HEADING_SHORTCODE = re.compile(r'\{\{%\s*heading\s+"(\w+)"\s*%\}\}')
_HUGO_SHORTCODE = re.compile(r"\{\{[<%].*?[>%]\}\}", re.DOTALL)
_MDX_IMPORT = re.compile(
    r"^(?:import\s.+\sfrom\s.+|export\s+(?:const|default|function)\b.*)$", re.MULTILINE
)
_ADMONITION = re.compile(r"^:::.*$", re.MULTILINE)
_BLANK_RUNS = re.compile(r"\n{3,}")

_HEADING_TITLES = {
    "prerequisites": "Before you begin",
    "objectives": "Objectives",
    "cleanup": "Cleaning up",
    "whatsnext": "What's next",
    "synopsis": "Synopsis",
    "discussion": "Discussion",
}


def split_front_matter(text: str) -> tuple[dict[str, object], str]:
    match = _FRONT_MATTER.match(text)
    if not match:
        return {}, text
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError:
        data = None
    meta = cast(dict[str, object], data) if isinstance(data, dict) else {}
    return meta, text[match.end() :]


def _outside_fences(text: str, transform: Callable[[str], str]) -> str:
    parts = _FENCE.split(text)
    return "".join(part if i % 2 else transform(part) for i, part in enumerate(parts))


def _heading(match: re.Match[str]) -> str:
    title = _HEADING_TITLES.get(match.group(1))
    return f"## {title}" if title else ""


def clean_markdown(body: str, *, mdx: bool = False) -> str:
    def strip_noise(text: str) -> str:
        text = _HTML_COMMENT.sub("", text)
        text = _HEADING_SHORTCODE.sub(_heading, text)
        text = _HUGO_SHORTCODE.sub("", text)
        if mdx:
            text = _MDX_IMPORT.sub("", text)
        return _ADMONITION.sub("", text)

    cleaned = _outside_fences(body, strip_noise)
    return _BLANK_RUNS.sub("\n\n", cleaned).strip()


def build_url(source: SourceConfig, path: str) -> str:
    rel = PurePosixPath(path)
    root = source.content_root.strip("/")
    if root:
        rel = rel.relative_to(root)
    parts = list(rel.with_suffix("").parts)
    if parts and parts[-1] in {"_index", "index"}:
        parts.pop()
    base = source.site_url.rstrip("/")
    return base + "/" + "/".join(parts) + ("/" if parts else "")
