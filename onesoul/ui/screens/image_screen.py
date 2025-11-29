from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class ImageScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Image Generator Screen (to be implemented)"))
