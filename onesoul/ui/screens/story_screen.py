from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class StoryScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Story Generator Screen (to be implemented)"))
