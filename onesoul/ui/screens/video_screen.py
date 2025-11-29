from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class VideoScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Video Composer Screen (to be implemented)"))
