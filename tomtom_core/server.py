"""tomtom_core: drive times with live traffic from TomTom's Routing API.

The widgets that show a drive ask ``minutes()`` for a pair of coordinates and,
for a drive in the future, the time of departure (TomTom then predicts the
traffic for that moment). The key is the user's own, set once under
Settings › Widgets or on this plugin's page; it is stored as a secret and only
sent to api.tomtom.com. Answers are kept ten minutes (a drive far ahead, an
hour) so a dashboard that redraws every few minutes stays far inside the free
allowance. ``minutes()`` returns None when there is no key or no answer, and
the caller falls back to Waze or OSRM.
"""

from __future__ import annotations

import contextlib
import json
import threading
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROUTE_URL = "https://api.tomtom.com/routing/1/calculateRoute/{a}:{b}/json"
USER_AGENT = "tesserae-tomtom/0.1"  # generic: nothing about the user
TIMEOUT_S = 12
TTL_NEAR_S = 10 * 60
TTL_FAR_S = 60 * 60
TTL_MISS_S = 5 * 60
DEPART_AFTER_S = 10 * 60  # a start further away than this is asked as a prediction

_HERE = Path(__file__).resolve().parent
PLUGIN_ID = "tomtom_core"
_lock = threading.Lock()
_cache: dict[tuple[Any, ...], tuple[float, float | None]] = {}
_last_error = [""]


# ----------------------------------------------------------------------
# Settings
# ----------------------------------------------------------------------
def _manifest_settings() -> list[dict[str, Any]]:
    with contextlib.suppress(OSError, ValueError):
        got = json.loads((_HERE / "plugin.json").read_text(encoding="utf-8")).get("settings")
        return got if isinstance(got, list) else []
    return []


def _settings() -> dict[str, Any]:
    """The plugin's settings, the secret decrypted, as Tesserae's settings form stores them."""
    with contextlib.suppress(Exception):
        from flask import current_app

        store = current_app.config["SETTINGS_STORE"]
        with contextlib.suppress(Exception):
            got = store.get_for_runtime("plugins", PLUGIN_ID, _manifest_settings())
            if isinstance(got, dict) and got:
                return got
        return (store.get_section("plugins") or {}).get(PLUGIN_ID) or {}
    return {}


def api_key(settings: dict[str, Any] | None = None) -> str:
    s = _settings() if settings is None else settings
    return str(s.get("api_key_secret") or s.get("api_key") or "").strip()


def configured(settings: dict[str, Any] | None = None) -> bool:
    return bool(api_key(settings))


def last_error() -> str:
    return _last_error[0]


# ----------------------------------------------------------------------
# The service
# ----------------------------------------------------------------------
def _clean(text: str, key: str) -> str:
    """An error text without the key (the key is part of the URL)."""
    return text.replace(key, "***") if key else text


def _get_json(url: str) -> Any:
    """GET a URL, parsed JSON. Tesserae's guarded fetch when it is there. Raises on a failure."""
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    try:
        from app.net_guard import fetch_json  # Tesserae's SSRF-guarded fetch
    except ImportError:
        fetch_json = None
    if fetch_json is not None:
        return fetch_json(url, headers=headers, timeout=TIMEOUT_S)
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:  # noqa: S310 - fixed https host
        return json.loads(resp.read().decode("utf-8"))


def route_url(a: tuple[float, float], b: tuple[float, float], key: str, depart: datetime | None, now: float) -> str:
    query = {"key": key, "traffic": "true", "travelMode": "car", "routeType": "fastest"}
    if depart is not None and depart.timestamp() > now + DEPART_AFTER_S:
        query["departAt"] = depart.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    path = ROUTE_URL.format(a=f"{a[0]:.5f},{a[1]:.5f}", b=f"{b[0]:.5f},{b[1]:.5f}")
    return f"{path}?{urllib.parse.urlencode(query)}"


def parse(body: Any) -> float | None:
    """Minutes, with traffic, of the first route in an answer."""
    try:
        seconds = float(body["routes"][0]["summary"]["travelTimeInSeconds"])
    except (TypeError, KeyError, IndexError, ValueError):
        return None
    return seconds / 60.0 if seconds >= 0 else None


def minutes(
    a: tuple[float, float],
    b: tuple[float, float],
    depart: datetime | None = None,
    *,
    settings: dict[str, Any] | None = None,
    now: float | None = None,
) -> float | None:
    """Minutes by car from a to b (lat, lon), traffic included; None without a key or an answer."""
    key = api_key(settings)
    if not key:
        return None
    now = time.time() if now is None else now
    far = depart is not None and depart.timestamp() > now + DEPART_AFTER_S
    ck = (round(a[0], 4), round(a[1], 4), round(b[0], 4), round(b[1], 4), int(depart.timestamp() // 900) if far and depart else 0)
    with _lock:
        hit = _cache.get(ck)
    if hit and hit[0] > now:
        return hit[1]
    result: float | None = None
    try:
        result = parse(_get_json(route_url(a, b, key, depart, now)))
        if result is None:
            _last_error[0] = "TomTom found no route"
    except Exception as err:  # noqa: BLE001 - a wrong key, a limit, offline: the caller falls back
        _last_error[0] = _clean(f"{type(err).__name__}: {err}", key)[:160]
    ttl = (TTL_FAR_S if far else TTL_NEAR_S) if result is not None else TTL_MISS_S
    with _lock:
        _cache[ck] = (now + ttl, result)
    return result


# ----------------------------------------------------------------------
# The plugin page: the key, and a test drive
# ----------------------------------------------------------------------
def save_key(store: Any, values: dict[str, Any]) -> None:
    """Store the key the way Tesserae's settings form does (secret, encrypted). A blank value is ignored,
    so an empty form never wipes it; use ``clear`` to remove it."""
    if str(values.get("clear") or "").lower() in ("1", "true", "on", "yes"):
        value = ""
    else:
        value = str(values.get("api_key") or "").strip()
        if not value:
            return
    fields = [f for f in _manifest_settings() if f["name"] == "api_key"]
    store.update_for_namespace("plugins", PLUGIN_ID, {"api_key": value}, fields)


# Utrecht Centraal to Amsterdam Centraal: a drive everyone has, to see that the key works
TEST_FROM = (52.0894, 5.1100)
TEST_TO = (52.3791, 4.9003)


def blueprint() -> Any:
    from flask import Blueprint, current_app, flash, jsonify, redirect, render_template, request, url_for

    bp = Blueprint("tomtom_core_admin", __name__, template_folder="templates", root_path=str(_HERE))

    def test() -> dict[str, Any]:
        out: dict[str, Any] = {"configured": configured(), "minutes": None, "error": ""}
        if out["configured"]:
            with _lock:
                _cache.clear()
            got = minutes(TEST_FROM, TEST_TO)
            out["minutes"] = round(got) if got is not None else None
            out["error"] = "" if got is not None else (_last_error[0] or "no answer")
        return out

    @bp.get("/")
    def index() -> Any:
        return render_template("tomtom_core/index.html", **test())

    @bp.post("/key")
    def set_key() -> Any:
        """Save the key. A form from the page, or the same field as JSON."""
        body = request.get_json(silent=True)
        values = body if isinstance(body, dict) else request.form.to_dict()
        store = current_app.config.get("SETTINGS_STORE")
        if store is None or not hasattr(store, "update_for_namespace"):
            return jsonify({"ok": False, "error": "settings unavailable"}), 503
        save_key(store, values)
        with _lock:
            _cache.clear()
        if isinstance(body, dict):
            return jsonify({"ok": True, "configured": configured()})
        flash("Key saved.", "success")
        return redirect(url_for("tomtom_core_admin.index"))

    return bp
