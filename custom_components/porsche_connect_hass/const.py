"""Constants for the Porsche Connect integration."""

DOMAIN = "porsche_connect_hass"
DEFAULT_SCAN_INTERVAL = 1920

NAME = "porsche_connect_hass"
DOMAIN_DATA = f"{DOMAIN}_data"
VERSION = "0.1.10"
ISSUE_URL = "https://github.com/Qwertypot/HA-PorscheConnectFixed/issues"

PLATFORMS = [
    "sensor",
    "binary_sensor",
    "device_tracker",
    "number",
    "switch",
    "button",
    "lock",
    "image",
]

STARTUP_MESSAGE = f"""
-------------------------------------------------------------------
{NAME}
Version: {VERSION}
This is a custom integration!
If you have any issues with this you need to open an issue here:
{ISSUE_URL}
-------------------------------------------------------------------
"""
