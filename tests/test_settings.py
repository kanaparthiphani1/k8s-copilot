import pytest
from pydantic import ValidationError

from k8s_copilot.config import Settings


def test_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("QDRANT_API_KEY", "test-key")
    s = Settings(_env_file=None)  # pyright: ignore[reportCallIssue]
    assert s.qdrant_url.startswith("http")
    assert "test-key" not in repr(s)


def test_missing_api_key_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("QDRANT_API_KEY", raising=False)
    with pytest.raises(ValidationError):
        Settings(_env_file=None)  # pyright: ignore[reportCallIssue]
