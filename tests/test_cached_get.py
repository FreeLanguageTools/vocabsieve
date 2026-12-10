import vocabsieve.cached_get as cg
from vocabsieve.constants import FORVO_HEADERS


class _Response:
    def raise_for_status(self) -> None:
        pass


def _capture_headers(monkeypatch) -> dict:
    seen: dict = {}

    def fake_get(url, headers=None, timeout=None):
        seen["headers"] = headers or {}
        return _Response()

    monkeypatch.setattr(cg.requests, "get", fake_get)
    cg.cached_get.cache_clear()
    return seen


def test_plain_requests_identify_vocabsieve(monkeypatch):
    # Wikimedia answers 403 to the default "python-requests/x.y" agent.
    seen = _capture_headers(monkeypatch)
    cg.cached_get("https://en.wiktionary.org/api/rest_v1/page/definition/talo")
    user_agent = seen["headers"].get("User-Agent", "")
    assert user_agent.startswith("VocabSieve/")
    assert "github.com/FreeLanguageTools/vocabsieve" in user_agent


def test_forvo_requests_keep_their_browser_headers(monkeypatch):
    seen = _capture_headers(monkeypatch)
    cg.cached_get("https://forvo.com/word/talo/", forvo_headers=True)
    assert seen["headers"] == FORVO_HEADERS
