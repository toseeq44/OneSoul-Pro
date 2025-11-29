"""Global configuration for OneSoul Pro."""

from pathlib import Path

APP_NAME = "OneSoul Pro"
APP_VERSION = "0.1.0"

ROOT_DIR = Path(__file__).resolve().parents[2]
ASSETS_DIR = ROOT_DIR / "onesoul" / "assets"
ICONS_DIR = ASSETS_DIR / "icons"
STYLES_DIR = ASSETS_DIR / "styles"
TEMPLATES_DIR = ASSETS_DIR / "templates"

# Default settings
DEFAULT_THEME = "dark"  # or "light"
USE_API_MODE = True      # True = external APIs, False = local models
