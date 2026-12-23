import json
import logging

from k8s_copilot.logging import JsonFormatter


def test_json_formatter_includes_fields() -> None:
    record = logging.LogRecord("t", logging.INFO, "f", 1, "hello", None, None)
    record.fields = {"source": "helm-docs"}  # pyright: ignore[reportAttributeAccessIssue]
    out = json.loads(JsonFormatter().format(record))
    assert out["message"] == "hello"
    assert out["source"] == "helm-docs"
    assert out["level"] == "INFO"
