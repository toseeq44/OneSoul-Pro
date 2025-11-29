"""Light/Dark theme helper using Qt stylesheets (QSS)."""

from pathlib import Path
from PySide6.QtWidgets import QApplication
from .config import STYLES_DIR, DEFAULT_THEME


def load_stylesheet(theme: str | None = None) -> str:
    theme = theme or DEFAULT_THEME
    file_name = "dark.qss" if theme == "dark" else "light.qss"
    path = STYLES_DIR / file_name
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


def apply_theme(app: QApplication, theme: str | None = None) -> None:
    qss = load_stylesheet(theme)
    app.setStyleSheet(qss)
