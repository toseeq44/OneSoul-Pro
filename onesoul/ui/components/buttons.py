from PySide6.QtWidgets import QPushButton


class PrimaryButton(QPushButton):
    """A styled primary button placeholder."""

    def __init__(self, text: str) -> None:
        super().__init__(text)
