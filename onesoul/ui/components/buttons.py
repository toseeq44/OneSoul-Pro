"""Custom styled buttons for OneSoul Pro."""

from PySide6.QtWidgets import QPushButton
from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon


class PrimaryButton(QPushButton):
    """Primary action button with Sapphire Blue accent."""

    def __init__(self, text: str, parent=None) -> None:
        super().__init__(text, parent)
        # Primary style is default in QSS


class SecondaryButton(QPushButton):
    """Secondary button with subtle gray styling."""

    def __init__(self, text: str, parent=None) -> None:
        super().__init__(text, parent)
        self.setProperty("buttonStyle", "secondary")


class SuccessButton(QPushButton):
    """Success/confirmation button with green accent."""

    def __init__(self, text: str, parent=None) -> None:
        super().__init__(text, parent)
        self.setProperty("buttonStyle", "success")


class ErrorButton(QPushButton):
    """Error/cancel/stop button with red accent."""

    def __init__(self, text: str, parent=None) -> None:
        super().__init__(text, parent)
        self.setProperty("buttonStyle", "error")


class PremiumButton(QPushButton):
    """Premium/PRO feature button with golden accent."""

    def __init__(self, text: str, parent=None) -> None:
        super().__init__(text, parent)
        self.setProperty("buttonStyle", "premium")


class IconButton(QPushButton):
    """Icon-only button for toolbars."""

    def __init__(self, icon: str | QIcon = "", parent=None) -> None:
        super().__init__(parent)
        if isinstance(icon, str):
            self.setText(icon)
        else:
            self.setIcon(icon)
        self.setProperty("iconOnly", "true")
        self.setFixedSize(QSize(36, 36))
