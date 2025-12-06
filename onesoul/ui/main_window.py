"""Main application window with vertical sidebar navigation."""

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QListWidget, QStackedWidget, QStatusBar, QLabel, QFrame
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon

from onesoul.core.config import APP_NAME, APP_VERSION
from onesoul.core.theme_manager import apply_theme
from onesoul.modules.licensing.license_checker import get_current_plan

from .screens.story_screen import StoryScreen
from .screens.image_screen import ImageScreen
from .screens.audio_screen import AudioScreen
from .screens.video_screen import VideoScreen
from .screens.oneclick_screen import OneClickScreen
from .screens.clone_screen import CloneScreen


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(f"{APP_NAME} v{APP_VERSION}")
        self.setMinimumSize(1280, 720)

        # Apply dark theme
        apply_theme(self.app_instance if hasattr(self, 'app_instance') else None)

        # Create central widget and main layout
        central_widget = QWidget()
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Create vertical navigation sidebar
        self.sidebar = self._create_sidebar()
        main_layout.addWidget(self.sidebar)

        # Create stacked widget for screens
        self.stacked_widget = QStackedWidget()

        # Add all screens
        self.screens = {
            "Story": StoryScreen(),
            "Image": ImageScreen(),
            "Audio": AudioScreen(),
            "Video": VideoScreen(),
            "One-Click": OneClickScreen(),
            "Clone": CloneScreen(),
        }

        for screen in self.screens.values():
            self.stacked_widget.addWidget(screen)

        main_layout.addWidget(self.stacked_widget, 1)  # Stretch factor 1

        self.setCentralWidget(central_widget)

        # Create status bar
        self._create_status_bar()

        # Set initial screen
        self.sidebar.setCurrentRow(0)

    def _create_sidebar(self) -> QListWidget:
        """Create vertical navigation sidebar with module icons."""
        sidebar = QListWidget()
        sidebar.setObjectName("navigationSidebar")
        sidebar.setFixedWidth(200)

        # Add navigation items
        nav_items = [
            "📝 Story",
            "🖼️ Image",
            "🎵 Audio",
            "🎬 Video",
            "⚡ One-Click",
            "👤 Clone",
        ]

        for item_text in nav_items:
            sidebar.addItem(item_text)

        # Connect selection change
        sidebar.currentRowChanged.connect(self._on_navigation_changed)

        return sidebar

    def _on_navigation_changed(self, index: int) -> None:
        """Handle navigation selection change."""
        if 0 <= index < self.stacked_widget.count():
            self.stacked_widget.setCurrentIndex(index)

    def _create_status_bar(self) -> None:
        """Create status bar with license and system info."""
        status_bar = QStatusBar()
        status_bar.setStyleSheet("QStatusBar { background-color: #1F1F1F; }")

        # License status
        plan = get_current_plan()
        license_label = QLabel(f"License: {plan.value}")

        # Style based on plan
        if plan.value == "BASIC":
            license_label.setStyleSheet("color: #E0E0E0;")
        elif plan.value == "PRO":
            license_label.setStyleSheet("color: #DAA520; font-weight: bold;")
        else:  # BUSINESS
            license_label.setStyleSheet("color: #00AEEF; font-weight: bold;")

        status_bar.addWidget(license_label)

        # Separator
        separator = QFrame()
        separator.setFrameShape(QFrame.VLine)
        separator.setStyleSheet("color: #2A2A2A;")
        status_bar.addWidget(separator)

        # Mode indicator
        mode_label = QLabel("Mode: Local")
        mode_label.setStyleSheet("color: #52C41A;")
        status_bar.addWidget(mode_label)

        # Separator
        separator2 = QFrame()
        separator2.setFrameShape(QFrame.VLine)
        separator2.setStyleSheet("color: #2A2A2A;")
        status_bar.addWidget(separator2)

        # System status
        system_label = QLabel("System: Ready")
        system_label.setStyleSheet("color: #E0E0E0;")
        status_bar.addWidget(system_label)

        # Add permanent widget for right side
        status_bar.addPermanentWidget(QLabel(f"v{APP_VERSION}"))

        self.setStatusBar(status_bar)

    def set_app_instance(self, app):
        """Set QApplication instance for theme management."""
        self.app_instance = app
        apply_theme(app)
