"""Constants for the Lightweight Windows Desktop Control integration."""

DOMAIN = "lightweight_windows_control"

# Configuration keys
CONF_HOST = "host"
CONF_PORT = "port"
CONF_API_KEY = "api_key"

# Defaults
DEFAULT_PORT = 8080
DEFAULT_SCAN_INTERVAL = 30  # seconds

# Daemon API endpoints
ENDPOINT_STATUS = "/status"
ENDPOINT_SHUTDOWN = "/shutdown"
ENDPOINT_RESTART = "/restart"
ENDPOINT_LOCK = "/lock"
