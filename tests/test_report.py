from pathlib import Path

from k8s_copilot.ingestion.report import RunReport


def test_report_counts_and_writes(tmp_path: Path) -> None:
    r = RunReport()
    r.stats("helm-docs").docs += 3
    r.stats("helm-docs").failed += 1
    r.finish()
    assert r.total_failed == 1
    path = r.write(tmp_path)
    assert path.read_text(encoding="utf-8").count("helm-docs") == 1
