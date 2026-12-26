"""weather_today: offline, from a canned Open-Meteo answer."""

from __future__ import annotations

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("weather_today_server", HERE / "server.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)  # type: ignore[union-attr]


def raw(now_h: int = 14) -> dict:
    times = [f"2026-11-{d:02d}T{h:02d}:00" for d in (2, 3) for h in range(24)]
    return {
        "current": {"time": f"2026-11-02T{now_h:02d}:30", "temperature_2m": 12.6, "weather_code": 2, "is_day": 1},
        "hourly": {
            "time": times,
            "temperature_2m": [7 + (h % 7) for _ in "ab" for h in range(24)],
            "precipitation": [0.8 if 15 <= h <= 16 else 0 for _ in "ab" for _ in "ab" for h in range(24)],
            "precipitation_probability": [80 if 15 <= h <= 16 else 10 for _ in "ab" for h in range(24)],
            "weather_code": [80 if 15 <= h <= 16 else 3 for _ in "ab" for h in range(24)],
            "is_day": [1 if 8 <= h < 17 else 0 for _ in "ab" for h in range(24)],
        },
        "daily": {
            "time": ["2026-11-02", "2026-11-03"], "temperature_2m_max": [13.4, 9.0], "temperature_2m_min": [6.6, 2.0],
            "precipitation_sum": [1.6], "precipitation_probability_max": [80], "weather_code": [80],
            "sunrise": ["2026-11-02T07:32"], "sunset": ["2026-11-02T17:08"],
        },
    }


def test_view() -> None:
    v = S.build_view(raw(), "metric")
    assert v["date"] == "2026-11-02"
    assert v["now"] == {"t": 13, "cond": "showers", "icon": "showers"}  # a showery day leads with the showers
    assert (v["max"], v["min"], v["mm"]) == (13, 7, 1.6)
    hs = v["hours"]
    assert len(hs) == S.HOURS_AHEAD
    assert (hs[0]["day"], hs[0]["h"], hs[0]["now"]) == ("2026-11-02", 14, True)  # from the current hour
    assert (hs[10]["day"], hs[10]["h"]) == ("2026-11-03", 0)  # and on past midnight
    assert not any(h["now"] for h in hs[1:])
    assert next(h for h in hs if h["h"] == 15)["mm"] == 0.8
    assert next(h for h in hs if h["h"] == 20)["icon"] == "cloud"


def test_a_cached_forecast_follows_the_clock() -> None:
    v = S.build_view(raw(), "metric", "2026-11-02T16:05")
    assert v["hours"][0]["h"] == 16 and v["hours"][0]["now"]
    v = S.build_view(raw(), "metric", "2026-11-03T00:05")  # midnight went by since
    assert (v["date"], v["max"], v["min"]) == ("2026-11-03", 9, 2)
    assert (v["hours"][0]["day"], v["hours"][0]["h"]) == ("2026-11-03", 0)


def test_dry_day_leads_with_now() -> None:
    r = raw()
    r["daily"]["weather_code"] = [2]
    assert S.build_view(r, "metric")["now"]["cond"] == "partly_cloudy"


def test_sunrise_and_sunset() -> None:
    v = S.build_view(raw(), "metric")
    assert (v["sunrise"], v["sunset"]) == ("07:32", "17:08")
    r = raw()
    del r["daily"]["sunrise"]  # a forecast cached before the update
    r["daily"]["sunset"] = ["2026-11-02T00:00"]  # no sunset that day
    v = S.build_view(r, "metric")
    assert (v["sunrise"], v["sunset"]) == ("", "")


def test_icons() -> None:
    assert S.icon("clear", True) == "sun" and S.icon("clear", False) == "moon"
    assert S.icon("partly_cloudy", False) == "moon_cloud"
    assert S.condition(None) == "cloudy" and S.condition(95) == "storm"


def test_needs_a_place() -> None:
    assert "error" in S.fetch({}, {}, ctx={"data_dir": "."})


def test_old_forecast_when_open_meteo_fails(tmp_path, monkeypatch) -> None:
    import json, os, time
    p = tmp_path / "hours_52.267_4.970_metric.json"
    p.write_text(json.dumps(raw()), encoding="utf-8")
    old = time.time() - 3600
    os.utime(p, (old, old))

    def boom(url):
        raise OSError("down")

    monkeypatch.setattr(S, "_get_json", boom)
    v = S.fetch({"latitude": 52.2674, "longitude": 4.9704}, {}, ctx={"data_dir": str(tmp_path)})
    assert "error" not in v and v["max"] == 13
    os.utime(p, (old - 3 * 3600, old - 3 * 3600))
    assert "error" in S.fetch({"latitude": 52.2674, "longitude": 4.9704}, {}, ctx={"data_dir": str(tmp_path)})
