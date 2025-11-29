from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class OneClickScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("One-Click Full Pipeline Screen (to be implemented)"))
