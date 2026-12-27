"""Everything that changes between a laptop, staging and production comes from environment variables.

The code stays the same everywhere. Only these values change.
"""
import os


def flag(name: str, default: str = "off") -> bool:
    return os.getenv(name, default).strip().lower() in {"on", "1", "true", "yes"}


APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "laptop")            # laptop, staging or production
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///orders.db")
WEB_DIR = os.getenv("WEB_DIR", "")                          # set it to let the API serve the web pages too

# Feature flags: switch a feature on or off without a new release
RESULT20_ENABLED = flag("RESULT20_ENABLED")
FLASH_SALE_ENABLED = flag("FLASH_SALE_ENABLED")

# Only for drills: make the app slow or make some orders fail on purpose
DRILL_SLOW_MS = int(os.getenv("DRILL_SLOW_MS", "0"))
DRILL_FAIL_PERCENT = int(os.getenv("DRILL_FAIL_PERCENT", "0"))
