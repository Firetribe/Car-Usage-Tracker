"""Constants for Car Usage Tracker."""

DOMAIN = "car_usage_tracker"
# Keep in sync with manifest.json. Also used as cache buster for the panel JS.
VERSION = "1.4.0"

CONF_NAME = "name"
CONF_ODOMETER = "odometer_entity"
CONF_BATTERY = "battery_entity"
CONF_CAPACITY = "battery_capacity"
CONF_IDLE_MINUTES = "idle_minutes"
CONF_DRIVERS = "drivers"
CONF_LEGACY_STORAGE = "legacy_storage"
CONF_TRIP_IDS = "trip_ids"
CONF_SUMMARIZE = "summarize_trips"
# Key used by 1.3.0/1.3.1; still read until the options are saved again.
CONF_SUMMARIZE_LEGACY = "summarize"

DEFAULT_IDLE_MINUTES = 10
# Summarizing trips per month and driver set: off, or monthly, which
# summarizes every completed month (the current month stays as single trips).
SUMMARIZE_OFF = "off"
SUMMARIZE_MONTHLY = "monthly"
DEFAULT_SUMMARIZE = SUMMARIZE_OFF
FALLBACK_NAME = "Car"

# Storage schema version. 0.4.1 keeps trips even when new fields are missing
# (e.g. "drivers" missing or "start_odometer" instead of "start_km") so that
# previously-recorded trips are never silently dropped during a load.
STORAGE_VERSION = 1
STORAGE_KEY_PREFIX = f"{DOMAIN}.car."
LEGACY_STORAGE_KEY = f"{DOMAIN}.data"

SIGNAL_UPDATED = f"{DOMAIN}_updated"
SIGNAL_ANY = f"{DOMAIN}_any_updated"

PANEL_URL = "car-usage"
PANEL_TITLE = "Car Usage"
PANEL_ICON = "mdi:car-electric"
PANEL_COMPONENT = "car-usage-tracker-panel"
PANEL_FILE = "car-usage-tracker-panel.js"
STATIC_URL = f"/{DOMAIN}_static"
