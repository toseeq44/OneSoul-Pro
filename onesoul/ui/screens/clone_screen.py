from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class CloneScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Video Cloning Screen (to be implemented)"))
