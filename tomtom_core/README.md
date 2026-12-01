# TomTom traffic (`tomtom_core`)

Drive times with the traffic of the moment, from [TomTom's Routing API](https://developer.tomtom.com/routing-api/documentation/routing/calculate-route).
A data plugin: no cell of its own. **Agenda, with travel time** and **Travel time** use it
when it has a key.

## Set up

1. Create a free account and an API key at [developer.tomtom.com](https://developer.tomtom.com)
   (the Routing API is included in the free allowance).
2. Open the plugin's page in Tesserae (Settings › Widgets › TomTom traffic) and paste the key.
   It is stored as a secret and only sent to `api.tomtom.com`. The page drives Utrecht to
   Amsterdam as a test, so you see at once whether the key works.
3. In the widgets, *Drive time from* is *TomTom (with a key), then Waze, then OSRM*
   (Agenda) or *The sensor; TomTom then OSRM when it has no value* (Travel time).

Without a key, or when TomTom does not answer, nothing changes: Waze and OSRM are used as before.

## What it asks

One route per drive: `calculateRoute/{from}:{to}` with `traffic=true`, and `departAt` for a
drive that starts more than ten minutes ahead, so TomTom predicts the traffic for that moment.
Answers are kept ten minutes (an hour for a drive far ahead), so a dashboard that redraws every
few minutes stays far inside the free daily allowance. Places are still found with
OpenStreetMap, like the OSRM fallback does.

## For other widgets

`minutes((lat, lon), (lat, lon), depart=None)` returns minutes with traffic, or `None`.
`configured()` says whether a key is set. Reach the module through the plugin registry:
`getattr(registry.get("tomtom_core"), "server_module", None)`.
