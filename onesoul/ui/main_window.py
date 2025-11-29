"""Main application window with tabs for each major feature."""

from PySide6.QtWidgets import QMainWindow, QTabWidget

from .screens.story_screen import StoryScreen
from .screens.image_screen import ImageScreen
from .screens.audio_screen import AudioScreen
from .screens.video_screen import VideoScreen
from .screens.oneclick_screen import OneClickScreen
from .screens.clone_screen import CloneScreen


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("OneSoul Pro")

        tabs = QTabWidget()
        tabs.addTab(StoryScreen(), "Story")
        tabs.addTab(ImageScreen(), "Images")
        tabs.addTab(AudioScreen(), "Audio")
        tabs.addTab(VideoScreen(), "Video")
        tabs.addTab(OneClickScreen(), "One-Click")
        tabs.addTab(CloneScreen(), "Clone")

        self.setCentralWidget(tabs)
