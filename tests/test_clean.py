from k8s_copilot.ingestion.clean import build_url, clean_markdown, split_front_matter
from k8s_copilot.ingestion.models import SourceConfig


def _source(root: str, site: str) -> SourceConfig:
    return SourceConfig(
        name="x",
        repo_url="u",
        paths=["p"],
        content_root=root,
        site_url=site,
        license="l",
        doc_type="d",
    )


def test_front_matter_split() -> None:
    meta, body = split_front_matter("---\ntitle: Debug Pods\n---\nHello\n")
    assert meta["title"] == "Debug Pods"
    assert body == "Hello\n"


def test_bad_front_matter_is_ignored() -> None:
    meta, _ = split_front_matter("---\n: : bad: [\n---\nbody\n")
    assert meta == {}


def test_strips_noise_but_keeps_code_untouched() -> None:
    text = (
        "<!-- overview -->\n{{< note >}}Careful{{< /note >}}\n"
        '{{% heading "prerequisites" %}}\n\n'
        "```yaml\n# <!-- keep -->\nvalue: {{< keep >}}\n```\n"
    )
    out = clean_markdown(text)
    assert "overview" not in out
    assert "## Before you begin" in out
    assert "Careful" in out
    assert "<!-- keep -->" in out
    assert "{{< keep >}}" in out


def test_mdx_imports_removed_only_for_mdx() -> None:
    text = "import Foo from '@site/Foo'\n\n:::note\nText\n:::\n"
    assert "import" not in clean_markdown(text, mdx=True)
    assert "import" in clean_markdown(text, mdx=False)


def test_build_url() -> None:
    k8s = _source("content/en", "https://kubernetes.io")
    assert (
        build_url(k8s, "content/en/docs/tasks/debug/debug-pods.md")
        == "https://kubernetes.io/docs/tasks/debug/debug-pods/"
    )
    assert build_url(k8s, "content/en/docs/tasks/_index.md") == "https://kubernetes.io/docs/tasks/"
    prom = _source("", "https://prometheus.io")
    assert (
        build_url(prom, "docs/introduction/faq.md")
        == "https://prometheus.io/docs/introduction/faq/"
    )
