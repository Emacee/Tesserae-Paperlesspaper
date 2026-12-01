"""tomtom_core: offline. The answers and the key here are made up."""

from __future__ import annotations

import importlib.util
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("tomtom_core_server", HERE / "server.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)  # type: ignore[union-attr]

KEY = {"api_key_secret": "SECRETKEY"}
A, B = (52.09, 5.11), (52.37, 4.90)
ANSWER = {"routes": [{"summary": {"travelTimeInSeconds": 2400, "trafficDelayInSeconds": 300}}]}


@pytest.fixture(autouse=True)
def clean(monkeypatch):
    S._cache.clear()
    S._last_error[0] = ""
    asked: list[str] = []

    def get_json(url):
        asked.append(url)
        return ANSWER

    monkeypatch.setattr(S, "_get_json", get_json)
    return asked


def test_no_key_asks_nothing(clean) -> None:
    assert not S.configured({}) and S.minutes(A, B, settings={}) is None and clean == []


def test_the_key_is_read_from_the_secret_or_the_plain_setting() -> None:
    assert S.api_key({"api_key_secret": " K "}) == "K" and S.api_key({"api_key": "P"}) == "P"


def test_minutes_with_traffic_and_one_ask_for_ten_minutes(clean) -> None:
    assert S.minutes(A, B, settings=KEY, now=1000.0) == 40.0
    assert S.minutes(A, B, settings=KEY, now=1500.0) == 40.0 and len(clean) == 1
    S.minutes(A, B, settings=KEY, now=1000.0 + S.TTL_NEAR_S + 1)
    assert len(clean) == 2
    url = clean[0]
    assert url.startswith("https://api.tomtom.com/routing/1/calculateRoute/52.09000,5.11000:52.37000,4.90000/json?")
    assert "traffic=true" in url and "key=SECRETKEY" in url and "departAt" not in url


def test_a_later_start_is_a_prediction(clean) -> None:
    now = datetime(2026, 12, 2, 8, 0, tzinfo=timezone.utc)
    S.minutes(A, B, now + timedelta(hours=5), settings=KEY, now=now.timestamp())
    assert "departAt=2026-12-02T13%3A00%3A00Z" in clean[0]


def test_a_failure_gives_none_and_never_shows_the_key(monkeypatch) -> None:
    def boom(url):
        raise RuntimeError(f"403 for {url}")

    monkeypatch.setattr(S, "_get_json", boom)
    assert S.minutes(A, B, settings=KEY) is None
    assert "SECRETKEY" not in S.last_error() and "***" in S.last_error()


def test_a_missed_answer_is_remembered_briefly(monkeypatch, clean) -> None:
    monkeypatch.setattr(S, "_get_json", lambda url: clean.append(url) or {"routes": []})
    assert S.minutes(A, B, settings=KEY, now=0.0) is None and S.last_error() == "TomTom found no route"
    S.minutes(A, B, settings=KEY, now=10.0)
    assert len(clean) == 1


class Store:
    def __init__(self):
        self.saved = []

    def update_for_namespace(self, section, plugin, values, fields):
        self.saved.append((section, plugin, values, [f["name"] for f in fields]))


def test_saving_a_key_keeps_it_secret_and_a_blank_form_does_nothing() -> None:
    st = Store()
    S.save_key(st, {"api_key": "  NEW "})
    assert st.saved == [("plugins", "tomtom_core", {"api_key": "NEW"}, ["api_key"])]
    S.save_key(st, {"api_key": ""})
    S.save_key(st, {})
    assert len(st.saved) == 1
    S.save_key(st, {"clear": "1"})
    assert st.saved[-1][2] == {"api_key": ""}
