# Changelog

All notable changes to the **Tesserae + paperlesspaper** Home Assistant app
and the widgets, plugin and device kind it ships from this repository.
Home Assistant shows this file on the app's Changelog tab when an update is
offered. Versions follow `version` in [`config.yaml`](config.yaml).

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
New entries go under **Unreleased** with every change; a release moves them
under its version number.

## [Unreleased]

## [0.9.0] - 2026-12-26

Built on Tesserae 0.480.0, from commit `f2bf608`.

### Changed
- Weather, today: the hours now roll along. The list starts at the current hour (outlined in
  black) and runs on into tomorrow, so hours gone by no longer leave a faded, empty stretch
  on e-paper. A black line with the date marks midnight and moves up during the day.

### Removed
- Weather, today: the *Hours from* option; the list always starts at the current hour.

## [0.8.1] - 2026-12-25

Built on Tesserae 0.480.0, from commit `b701f3f`.

### Changed
- Weather, today: easier to read on e-paper. Sunrise and sunset are larger; those times, the
  day's high, low and rain, and the hour numbers are now black and bold.

## [0.8.0] - 2026-12-25

Built on Tesserae 0.480.0, from commit `21fa220`.

### Added
- Weather, today: the times of sunrise and sunset, small and grey under the day's high, low
  and rain.

## [0.7.0] - 2026-12-01

Built on Tesserae 0.480.0, from commit `41ffdfd`.

### Added
- **TomTom traffic** plugin: drive times with the traffic of the moment from TomTom. Paste
  your own free API key once on the plugin's page (Settings › Widgets › TomTom traffic) and
  press save; the page tests it with a drive from Utrecht to Amsterdam. The key is kept as a
  secret and only sent to TomTom.
- Agenda, with travel time: *Drive time from* can be *TomTom*. In *auto* it now asks TomTom
  first when there is a key, then Waze, then OSRM. A drive further ahead is predicted for the
  time you would leave. Without a key nothing changes.
- Travel time: a person with a work address gets TomTom's drive with traffic when the sensor
  has no value (or always, with *TomTom first*), before the OSRM estimate.

### Fixed
- Electricity price chart: the car's charge-level line is no longer jagged. It stays flat
  while the car is parked and rises in one straight slope while it charges, with the
  thicker stretch following the line exactly.

## [0.6.2] - 2026-11-29

Built on Tesserae 0.480.0, from commit `cdc102f`.

### Changed
- Agenda, with travel time: *Waste collection* now also reads the waste events in
  your calendars (titles such as *GFT*, *🍏 GFTE*, *Restafval*, *PMD*, *Papier*,
  for instance the Mijn Afvalwijzer iCal subscription) and gives them the same bin
  icon, so a collection that is both in a calendar and in Mijn Afvalwijzer shows
  once. Either source is enough; a title that says anything else (*Restaurant*,
  *GFT en restafval*) stays an ordinary event.

## [0.6.1] - 2026-11-29

Built on Tesserae 0.480.0, from commit `281b802`.

### Fixed
- The car in the price chart shows its line also when the car has not changed
  since yesterday (a parked car): its last value runs from midnight.
- Travel time, with a car: a range in metres (as the Volkswagen reports it) is
  shown in km, and a charge level of 0% counts as a value.

## [0.6.0] - 2026-11-29

Built on Tesserae 0.480.0, from commit `b9676ad`.

### Added
- Energy, Dynamic Price can draw the car's charge level over the prices, like
  the home battery's: a black line from midnight to now, thick where the car was
  charging, with the percentage at its end and the car in the legend. Pick the
  car's state of charge (and, if you like, its charging sensor) in the cell; the
  title becomes *Stroomprijs & batterijen*.
- Travel time has a **strip** layout for a wide, low cell: the car's range in
  km (and whether it is plugged in or charging) and each person's drive side by
  side, the figures large. At the weekend the strip keeps the car and rests the
  commutes. Pick the car's range, plug and charging sensors in the cell.

## [0.5.2] - 2026-11-28

Built on Tesserae 0.480.0, from commit `3a9f308`.

### Fixed
- Waste: a paper container (`papiercont`, as some municipalities call it) gets
  the paper bin and its name, instead of a plain bin.

## [0.5.1] - 2026-11-28

Built on Tesserae 0.480.0, from commit `6471250`.

### Added
- Mijn Afvalwijzer has a page of its own in Tesserae's sidebar (Admin pages):
  fill in your postcode, house number and addition there and see the next
  collections at once, to check that your address is known.

### Fixed
- Mijn Afvalwijzer: the address is read the way Tesserae stores secret settings,
  and a blank service key falls back to the default.

## [0.5.0] - 2026-11-28

Built on Tesserae 0.480.0, from commit `2cb7b85`.

### Added
- A new widget, **Waste, next collection**, from Mijn Afvalwijzer: which bin
  goes out next and on what day, with an icon. Show it as a round tile in the
  style of the Deye and car rings (the ring fills as the day comes closer, two
  bins on one day side by side) or as a list of the next collections, and limit
  it to some types if you like. Enter your postcode and house number once under
  Settings › Widgets › Mijn Afvalwijzer.
- **Agenda, with travel time** can show the waste collections on their days,
  with the same icon: switch on *Waste collection* in the cell.

## [0.4.4] - 2026-11-21

Built on Tesserae 0.480.0, from commit `0fba937`.

### Changed
- Agenda, with travel time: the type is measured against the cell, so the list
  fills the cell exactly, whether the week holds a few events or many. It used
  to leave empty space under a quiet week.

## [0.4.3] - 2026-11-21

Built on Tesserae 0.480.0, from commit `b8474bc`.

### Added
- paperlesspaper plugin: each frame on the page now says when it last loaded
  its paper, which tells whether the frame has picked up the newest upload.
  `events.json` shows that time and the frame's own data too.

## [0.4.2] - 2026-11-21

Built on Tesserae 0.480.0, from commit `56cd15b`.

### Added
- paperlesspaper plugin: `…/plugins/paperlesspaper_core/events.json` shows what
  the paperlesspaper cloud reports about each frame (its status, its paper and
  its newest events), to find out when a frame last woke up and why it still
  shows an older image.

## [0.4.1] - 2026-11-20

Built on Tesserae 0.480.0, from commit `838fff1`.

### Changed
- Agenda, with travel time: in a tall cell the type grows with the room (up to
  24 px, it stopped at 18), so the list fills the cell.

## [0.4.0] - 2026-11-20

Built on Tesserae 0.480.0, from commit `2db98ad`.

### Added
- Travel time works while Waze is down: give each person a *work address* in
  the cell and, when their sensor has no value, the drive is worked out with the
  free OSRM routing service (no account). It has no live traffic, so 15% is
  added (a cell option), the minutes show with a ≈, no delay against normal is
  given and a note at the bottom says so. A person with only a work address
  (no sensor) is shown too. Your home position and the work address are sent to
  OSRM and OpenStreetMap, and nothing else.

## [0.3.6] - 2026-11-19

Built on Tesserae 0.480.0, from commit `3452f5a`.

### Fixed
- Agenda, with travel time: more addresses are found. A venue name in front of
  an address is dropped, a house number like *11H* is also tried as *11*, and a
  Dutch postcode alone is the last resort.

## [0.3.5] - 2026-11-19

Built on Tesserae 0.480.0, from commit `4c09a33`.

### Fixed
- Agenda, with travel time: the drive times now work on Home Assistant. The
  lookups ran in a thread that could not read the Home Assistant Core
  settings ("Working outside of application context"), so neither Waze nor
  the home position (`zone.home`) could be asked. A location with a venue
  name in front of an address is also tried again as the address alone.

## [0.3.4] - 2026-11-19

Built on Tesserae 0.480.0, from commit `82bbb60`.

### Changed
- Agenda, with travel time: when no drive time can be found, the note at the
  bottom names the reason for each step (Waze, the home position, a place that
  was not found, OSRM) instead of a general message.

## [0.3.3] - 2026-11-19

Built on Tesserae 0.480.0, from commit `95e8285`.

### Fixed
- Agenda, with travel time: the OSRM and OpenStreetMap requests now go through
  Tesserae's own guarded fetch, like its other widgets, instead of a plain
  request that did not get an answer on Home Assistant. When no drive time can
  be found, the note at the bottom now says why. A location of several lines
  (a name, then an address) is read as one address.

## [0.3.2] - 2026-11-19

Built on Tesserae 0.480.0, from commit `0f2545f`.

### Added
- Agenda, with travel time works without Waze: when Waze does not answer (or
  when you choose *OSRM only* in the cell), the drive comes from the free OSRM
  routing service, with the places found by OpenStreetMap. It has no live
  traffic, so 15% is added (a cell option) and the drive shows with a ≈ and a
  note at the bottom. Your home position and the event locations are sent to
  those two services, and nothing else.

## [0.3.1] - 2026-11-19

Built on Tesserae 0.480.0, from commit `766faec`.

### Fixed
- Agenda, with travel time: the Waze region is sent to Home Assistant in lower
  case (`eu`), as the Waze service requires. With *EU* it refused the request,
  so no drive times showed even when Waze was working.

## [0.3.0] - 2026-11-19

Built on Tesserae 0.480.0, from commit `49fd53e`.

### Added
- A new widget, **Agenda, with travel time**: the next days as a list, one row
  per day with the weekday and date in fixed columns, all-day events as chips
  (a multi-day one once, with *through Sat*), and timed events with their time,
  title, end time and location. For events with a location it shows the drive
  from home by car and when to leave (start minus the drive minus a margin of
  5 minutes), worked out by Waze through Home Assistant. It needs the Waze
  Travel Time integration in Home Assistant.

## [0.2.9] - 2026-11-19

Built on Tesserae 0.480.0, from commit `22b3d7c`.

### Changed
- Energy, Dynamic Price with a home battery is simpler: the stretches that
  charge from the grid are pale blue bands behind the prices (labelled
  *netladen*), and the battery's charge level is one solid blue line with the
  current percentage at its end. The dashed target line, the pylons, the
  outlined current slot, the 0–100% axis and the slot line under the chart are
  gone, and the legend is one row: the average, and what the line and the
  bands are. The battery colour is now the theme's blue (it was moss green).
  A cell without a battery looks exactly as before.

## [0.2.8] - 2026-11-18

Built on Tesserae 0.480.0, from commit `847add3`.

### Fixed
- paperlesspaper: **Link** and **Upload now** no longer freeze the page when
  paperlesspaper is slow or down. They answer at once and upload in the
  background; the page shows *Uploading…* and updates itself with the result.
  Tapping again while an upload runs no longer piles up more of them (one
  follow-up at most), and a button is off once tapped.
- paperlesspaper: a timed-out upload is tried up to three times, and one that
  was slow to answer but did arrive counts as sent.

## [0.2.7] - 2026-11-18

Built on Tesserae 0.480.0, from commit `5f2f91c`.

### Fixed
- paperlesspaper: on a phone (and in the Home Assistant app) the page's tables
  stack each row, so the device picker, **Link**, **Show** and **Upload now**
  are on screen instead of past the right edge.

## [0.2.6] - 2026-11-03

Built on Tesserae 0.480.0, from commit `a5465b4`.

### Fixed
- The **Frame** and **Last render** images in Home Assistant show the page
  again, on a dashboard card too. Home Assistant was sent to fetch them at
  your Home Assistant host's LAN address on port 8765, which is closed
  unless you open it on the Network tab; while it is closed, it now fetches
  them from the app directly. Opening the port still uses the LAN address.

## [0.2.5] - 2026-11-02

Built on Tesserae 0.480.0, from commit `0d99c94`.

### Fixed
- Overhead: the Overhead widgets show in Tesserae's previews and editor when
  you open Tesserae from Home Assistant, instead of "Importing a module
  script failed". They loaded their code from Tesserae's root, which is not
  where Home Assistant serves the app.
- Weather, Today: when Open-Meteo does not answer for a moment, the column
  keeps today's last forecast (up to three hours old) instead of saying
  "Weather unavailable right now".

## [0.2.4] - 2026-11-02

Built on Tesserae 0.480.0, from commit `2824e7c`.

### Fixed
- Energy, Dynamic Price: the home battery over the prices now shows.
  Tesserae refused the widget's call to Home Assistant, as only the price
  services were declared as hosts it may reach; it may now reach the app's
  own Home Assistant proxy (`supervisor`) too.

## [0.2.3] - 2026-11-02

Built on Tesserae 0.480.0, from commit `8832e6b`.

### Changed
- Every hint, error and help text now names the place as Tesserae's menu
  does: a widget's page under **Widgets** (Widgets › paperlesspaper,
  Widgets › Overhead Core), its settings under **Settings › Widgets**, and
  the AI painting key and ceilings under **Settings › Generative AI**. They
  said "Settings › Plugins", "Open admin", "the Overhead Core settings" and
  "paperlesspaper Core" before. The Overhead paintings page says
  Settings › Widgets too.
- Documentation tab: a table of where things are in Tesserae, and how to
  set up AI paintings for Overhead.

## [0.2.2] - 2026-11-02

Built on Tesserae 0.480.0, from commit `8b2f7aa`.

### Fixed
- paperlesspaper: setting up the frame's device from the setup endpoint
  stored its orientation on Tesserae 0.480 too (it stopped with an error
  after creating the device).
- Energy, Dynamic Price: when the home battery cannot be drawn, the widget
  data now says why instead of leaving it out silently.

## [0.2.1] - 2026-11-01

Built on Tesserae 0.480.0, from commit `b82a2b4`.

### Added
- The app connects Home Assistant Core to your Home Assistant by itself,
  through Supervisor: no URL or long-lived token to paste before the Home
  Assistant widgets work. A Home Assistant URL you set yourself is kept.
- paperlesspaper: the frame's device can be added (and its paper and
  orientation set) from the paperlesspaper page's setup endpoint, so a
  dashboard can be set up for you in one go.

## [0.2.0] - 2026-11-01

Built on Tesserae 0.480.0, from commit `37edbac`.

### Changed
- One typeface across the new widgets: Overhead: Map now defaults to the
  dashboard's own font, like Travel time, Weather, Today, Energy, Dynamic
  Price and Home batteries; text varies only in size and weight, with
  nothing thin at small sizes, for e-paper.
- Travel time: the people's names and sensors are kept as secrets: never
  in the page's markup, and left out of an exported template.

### Added
- **Overhead: Map**: the aircraft near your place on an OpenStreetMap map,
  quietened for e-paper. Each one's track over the last 10, 30 or 60
  minutes is coloured by its height or its speed (your choice), in the
  same green, ochre and red as the energy price chart; a numbered badge in
  a colour of its own marks where it is now and points the way it flies.
  Under the map a line for each: picture, registration, type, height,
  distance. Up to six (fewer when fewer are within reach), and the rest are
  counted. Home, the radius ring and a legend on the map.
- **Travel time**: travel time to work until 14:00 (or the hour you pick)
  and home after it, for up to three people, from travel-time sensors in
  Home Assistant (Waze Travel Time, Google Maps Travel Time). The sensors
  are picked from a list in the cell's options, so none of them is in the
  widget. When it takes longer than is normal for that weekday and time
  (the median of the sensor's own history), the page says **+x min**.
  Hidden at the weekend unless you want it.
- **Weather, Today**: today's weather as a column for a narrow portrait
  cell: the weather now, the day's high, low and rain, and below it every
  hour with its icon, temperature and a rain bar. Open-Meteo, no key.
- **Home batteries**: small rings for the home battery (a Deye inverter
  through the Solarman integration: state of charge, charging,
  discharging or resting, work mode, the target of the current
  time-of-use slot) and the car (state of charge, charge limit, range in
  km, charging or plugged in), with small icons drawn for e-paper.
- Energy, Dynamic Price: **the home battery over the prices**. Pick a Deye
  inverter and the chart shows its time-of-use targets as a dashed blue
  line on a 0–100% axis of its own, slots that charge from the grid drawn
  heavy with a pylon, the current slot outlined, and the battery's state
  of charge today as a pale blue line. The legend names the current and
  the next slot.
- Overhead: Map, **one row without the map**: the three nearest aircraft
  side by side, each with its registration over its picture, type and
  operator, height, speed in km/h, distance and a compass arrow pointing
  where it is from the place.
- A **Language** switch on Travel time, Weather, Today, Energy, Dynamic
  Price, Home batteries and Overhead: Map (Nederlands, English, Deutsch,
  or the dashboard's own), so a page can be one language throughout.
- Overhead: a **Paper** choice "The page's own", so a widget has no paper of
  its own and sits on the dashboard's background (the default for the map).

## [0.1.2] - 2026-11-01

Built on Tesserae 0.480.0, from commit `e786d19`.

### Fixed
- Overhead: the five Overhead widgets load again and are back in the widget
  picker. Tesserae refused their version `0.11.3.1` and skipped them with
  "manifest schema [version] does not match"; it is now `0.11.3+fork.1`.

## [0.1.1] - 2026-11-01

Built on Tesserae 0.480.0, from commit `6c5e271`.

### Added
- paperlesspaper: paste the API key on the paperlesspaper page itself
  (Settings › Widgets › paperlesspaper › Open admin), with a **Replace key**
  form once one is set. The key is stored encrypted, as before.
- Energy, Dynamic Price: a portrait layout for the paperlesspaper OpenPaper 7
  and OpenPaper L. Text follows the widget type scale, and day captions no
  longer clip.
- A logo and icon for the app in the Home Assistant store.

### Fixed
- paperlesspaper: the "add your API key" link led to the widget list, whose
  **Open admin** button led straight back: there was no way to the key
  field. It now links to the plugin's card under Settings › Widgets.
- Menu paths in messages and docs now read Settings › Widgets › … instead of
  Plugins › ….

## [0.1.0] - 2026-11-01

Built on Tesserae 0.480.0, from commit `ad7e2ba`.

### Added
- The Home Assistant app: the official Tesserae image with this repository's
  plugins and device kind added at build time.
- paperlesspaper Core: uploads every new frame of a paperlesspaper device to
  its paper in the paperlesspaper cloud, and manages your frames (which paper
  is shown, battery, last wake-up, Upload now).
- Device kind *paperlesspaper frame (stock firmware)*: 1600 × 1200, Spectra 6.
- Overhead (fork of `dmellok/tesserae-widget-overhead` 0.11.3) with a height
  ceiling beside the radius, and more helicopters recognised.
- Energy, Dynamic Price: EPEX and Tibber electricity prices for today and
  tomorrow.

[Unreleased]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/f2bf608...master
[0.9.0]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/b701f3f...f2bf608
[0.8.1]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/21fa220...b701f3f
[0.8.0]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/41ffdfd...21fa220
[0.7.0]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/cdc102f...41ffdfd
[0.6.2]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/281b802...cdc102f
[0.6.1]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/b9676ad...281b802
[0.6.0]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/3a9f308...b9676ad
[0.5.2]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/6471250...3a9f308
[0.5.1]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/2cb7b85...6471250
[0.5.0]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/0fba937...2cb7b85
[0.4.4]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/b8474bc...0fba937
[0.4.3]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/56cd15b...b8474bc
[0.4.2]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/838fff1...56cd15b
[0.4.1]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/2db98ad...838fff1
[0.4.0]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/3452f5a...2db98ad
[0.3.6]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/4c09a33...3452f5a
[0.3.5]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/82bbb60...4c09a33
[0.3.4]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/95e8285...82bbb60
[0.3.3]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/0f2545f...95e8285
[0.3.2]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/766faec...0f2545f
[0.3.1]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/49fd53e...766faec
[0.3.0]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/22b3d7c...49fd53e
[0.2.9]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/847add3...22b3d7c
[0.2.8]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/5f2f91c...847add3
[0.2.7]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/a5465b4...5f2f91c
[0.2.6]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/0d99c94...a5465b4
[0.2.5]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/2824e7c...0d99c94
[0.2.4]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/8832e6b...2824e7c
[0.2.3]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/8b2f7aa...8832e6b
[0.2.2]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/b82a2b4...8b2f7aa
[0.2.1]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/37edbac...b82a2b4
[0.2.0]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/e786d19...37edbac
[0.1.2]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/6c5e271...e786d19
[0.1.1]: https://github.com/Emacee/Tesserae-Paperlesspaper/compare/ad7e2ba...6c5e271
[0.1.0]: https://github.com/Emacee/Tesserae-Paperlesspaper/tree/ad7e2ba26e101fa9fbb8248146d5efc8d31c096e
