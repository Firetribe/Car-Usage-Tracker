# Car Usage Tracker

A Home Assistant custom integration that automatically records driving
trips from an odometer entity (and optional battery / SoC entity) and
breaks them down by driver.

This README covers version **1.3.2**.

## Installation

### Via HACS (recommended)

1. Open **HACS** in Home Assistant.
2. Open the menu (⋮) in the top right and choose **Custom repositories**.
3. Add `https://github.com/Firetribe/Car-Usage-Tracker` with the category
   **Integration**.
4. Search for **Car Usage Tracker** in HACS and download it.
5. Restart Home Assistant.

### Manual

1. Copy the folder `custom_components/car_usage_tracker` into the
   `custom_components` folder of your Home Assistant configuration.
2. Restart Home Assistant.

## Configuration

1. Go to **Settings → Devices & services → Add integration**.
2. Search for **Car Usage Tracker** and follow the setup dialog.

The following options are available (one config entry per car):

| Option | Description |
| --- | --- |
| Name | Display name of the car |
| Odometer entity | Sensor reporting the odometer reading (km) |
| Battery entity | Optional sensor reporting the battery state of charge (%) |
| Battery capacity | Optional usable battery capacity (kWh), used to calculate energy and consumption |
| Idle minutes | Minutes without odometer change before a trip is closed automatically (default: 10) |
| Drivers | List of drivers that trips can be assigned to |
| Summarize trips per month | *Off – keep every single trip* (default) or *Monthly – summarize the previous month*: merge the trips of each completed month per driver, see below |

After setup, a **Car Usage** panel appears in the sidebar.

## Summarizing old trips

Summarizing is **off by default**. Set **Summarize trips per month** to
*Monthly – summarize the previous month* in the car's options to save storage, keep the
trip list short and protect the drivers' privacy:

- At the start of each month, the trips of the **previous month** (and of
  any older month that still has single trips) are summarized. The
  **current month always keeps its single trips.**
- Trips are grouped by **calendar month** (local time, by start) and by
  the **exact set of assigned drivers**. Each group becomes one entry per
  month, e.g. *November 2026 – 32 trips, summarized* for Nathalie, and a
  separate one for trips Andreas and Nathalie drove together.
- A summary keeps only the month, the drivers, the total distance, the
  number of trips and the energy used. Start and end times, odometer and
  battery readings of the single trips are **deleted for good**; this
  cannot be undone.
- Totals and per-driver kilometres, energy and consumption stay exactly
  the same, so the sensors do not change.
- The check runs on startup, once per hour (so a new month is picked up
  within an hour) and right after a driver is assigned to a trip of a
  completed month.
- In the panel a summary is listed under the first day of its month. It
  can be deleted and its drivers can be changed, but it cannot be merged
  with other trips. The *Month* filter works as before; a *custom range*
  only matches a summary if it includes the first day of its month.

**Unassigned trips are not summarized.** If trips of a completed month
have no driver, Home Assistant shows a repair issue under
**Settings → System → Repairs** (*"N unassigned trips cannot be
summarized"*) and the panel shows a warning above the trip list. Assign a
driver or delete those trips: they are summarized immediately and the
notice disappears.

Switching back to *Off* stops further summarizing; existing
summaries stay as they are.

## What's new in 1.4.0

- **Configurable default view of the trip list:** in the panel, *Last trips*
  now has a *Count* selector (5, 10, 20, 50 or 100; default 10). Choose a
  timeframe and click **Save as default view** to open the panel with it
  next time. *Month* then always opens on the current month, a *custom
  range* keeps its dates. The default is stored per Home Assistant user, so
  it follows you to every device; nothing changes in the integration's
  settings.

## What's new in 1.3.2

- **Clearer option labels:** the option is now called *Summarize trips per
  month* (German: *Fahrten monatlich zusammenfassen*), with the choices
  *Off – keep every single trip* and *Monthly – summarize the previous month*.
  The setting is stored under a new key; a value saved with 1.3.0/1.3.1 is
  still used until the options are saved again.

## What's new in 1.3.1

- **New icon:** a car surrounded by a ring split into driver shares. The
  previous icon files were broken and only showed two lines.

## What's new in 1.3.0

- **Summarizing is now monthly and off by default.** Instead of
  summarizing trips older than a number of days, the option *Summarize
  trips* either leaves all trips alone (default) or summarizes each
  completed month at the start of the next one. The 1.2.0 option
  *Summarize trips older than (days)* is gone: after updating, cars do
  not summarize until *Monthly* is selected. Summaries
  created by 1.2.0 are kept.

## What's new in 1.2.0

- **Old trips are summarized** per month and driver after a configurable
  number of days (default: 3), see [Summarizing old trips](#summarizing-old-trips).
  Old trips without a driver are reported as a repair issue and in the
  panel.

## What's new in 1.1.1

- **Energy estimate fixed:** after a trip, the next trip started from the
  battery level before the previous trip, so its energy was counted again
  until the next charge. Stored trips are corrected once on the first
  start of 1.1.1 (the number of corrected trips is logged as a warning).
- **Total Kilometer** now uses the state class `total`, so deleting a trip
  no longer looks like a meter reset in the long-term statistics.
- Panel: *Select all* and merging only act on the trips the current
  timeframe shows; non-admin users see the trips read-only; failed actions
  show an error.
- Saving the options reloads the car once instead of twice.
- `assign_drivers`: the `drivers` field is optional; leaving it empty
  clears the assignment.

## What's new in 1.1.0

### End the current trip from the panel

If a trip is still flagged "in progress" (the odometer hasn't been idle
long enough to auto-close) you can now force it to close from the
Car Usage panel — useful right after you park the car.

The blue "Trip in progress" banner shows the running distance and an
**End trip now** button. Pressing it calls the new
`car_usage_tracker/end_trip` websocket command, which records the
trip with the current SoC and odometer values, then refreshes the
panel via the existing `car_usage_tracker/subscribe` push channel.

The same action is also exposed as a Home Assistant service:

```yaml
service: car_usage_tracker.end_trip
data:
  entry_id: <your config entry id>
```

### Merge two or more trips

Occasionally the integration will split a single real trip into two
records (for example because the idle threshold fired during a short
stop). The panel now lets you select multiple trips with checkboxes
and merge them into one. The merged trip:

- takes the earliest `start` and `start_km` / latest `end` and `end_km`
  from the selected trips,
- sums `distance`,
- preserves the union of `drivers` (order of first appearance),
- takes `soc_start` from the first trip with a value and `soc_end`
  from the last.

The action is exposed both in the panel (select rows → **Merge trips**)
and as a service:

```yaml
service: car_usage_tracker.merge_trips
data:
  entry_id: <your config entry id>
  trip_ids:
    - abc123
    - def456
```

Under the hood the panel calls `car_usage_tracker/merge_trips` over
the websocket, which delegates to `CarTracker.merge_trips()` in
`coordinator.py`. The merge is idempotent against duplicate IDs and
rejects requests with fewer than two distinct trips.

### Mobile-friendly layout

The Car Usage panel was tuned for phones:

- The start column shows **date on one line, time on a second line**,
  so it stays readable on narrow screens.
- Below **600 px** width the layout switches to a single responsive
  grid and the trip table no longer triggers a horizontal scrollbar
  — chips and energy cells wrap, and the cards collapse to a
  two-column grid instead of one wide row.
