"""Constants for the SmartHub integration."""

DOMAIN = "smarthub"

# Configuration keys
CONF_EMAIL = "email"
CONF_PASSWORD = "password"
CONF_ACCOUNT_ID = "account_id"
CONF_LOCATION_ID = "location_id"
CONF_HOST = "host"
CONF_POLL_INTERVAL = "poll_interval"
CONF_TIMEZONE = "timezone"
CONF_MFA_TOTP = "mfa_totp"

# Default values
DEFAULT_POLL_INTERVAL = 360  # 6 hour in minutes
MIN_POLL_INTERVAL = 15  # Minimum 15 minutes
MAX_POLL_INTERVAL = 1440  # Maximum 24 hours

# API constants
DEFAULT_TIMEOUT = 30  # seconds
MAX_RETRIES = 3
RETRY_DELAY = 5  # seconds
SESSION_TIMEOUT = 300  # 5 minutes - force session refresh
HISTORICAL_IMPORT_DAYS = 90 # number of days for initial import

# Sensor constants
ENERGY_SENSOR_KEY = "current_energy_usage"
ATTR_LAST_READING_TIME = "last_reading_time"
ATTR_ACCOUNT_ID = "account_id"
ATTR_LOCATION_ID = "location_id"
LOCATION_KEY = "location"
METER_NAME   = "meter_name"

# List of supported services provided by the smarthub endpoint
ELECTRIC_SERVICE = "electric"
GAS_SERVICE = "gas"
SUPPORTED_SERVICES = [ELECTRIC_SERVICE, GAS_SERVICE]
# Industry key SmartHub uses in user-data / utility-usage/poll
ELECTRIC_INDUSTRY = "ELECTRIC"
GAS_INDUSTRY = "GAS"
GAS_FALLBACK_SERVICES = ["GAS", "NGAS", "1GAS"]
ATTR_RESPONSE_INFO = "response_info"
FALLBACK_SERVICES = ["ELEC", "1ELEC", "VELEC", "GELEC"]
