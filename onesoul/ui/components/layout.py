"""Layout helpers for OneSoul Pro."""

from PySide6.QtWidgets import (
    QWidget, QFrame, QVBoxLayout, QHBoxLayout,
    QSplitter, QScrollArea, QLabel
)
from PySide6.QtCore import Qt


class ThreePaneLayout(QWidget):
    """Three-pane layout: Left panel (assets), Center panel (canvas), Right panel (controls)."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)

        # Main layout
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Create splitter for resizable panels
        self.splitter = QSplitter(Qt.Horizontal)

        # Left Panel (Assets/History) - Surface 2
        self.left_panel = self._create_panel("Surface 2")
        self.left_panel.setMinimumWidth(200)

        # Center Panel (Canvas/Preview) - Surface 1
        self.center_panel = self._create_panel("Surface 1")
        self.center_panel.setMinimumWidth(400)

        # Right Panel (Controls/Parameters) - Surface 2
        self.right_panel = self._create_panel("Surface 2")
        self.right_panel.setMinimumWidth(250)

        # Add panels to splitter
        self.splitter.addWidget(self.left_panel)
        self.splitter.addWidget(self.center_panel)
        self.splitter.addWidget(self.right_panel)

        # Set initial sizes (20%, 50%, 30%)
        self.splitter.setSizes([250, 650, 350])

        main_layout.addWidget(self.splitter)

    def _create_panel(self, surface: str) -> QFrame:
        """Create a panel frame with the specified surface level."""
        panel = QFrame()
        panel.setProperty("surface", surface[surface.index(" ") + 1])  # Extract number
        panel.setFrameShape(QFrame.StyledPanel)

        # Create layout for content
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        return panel

    def set_left_content(self, widget: QWidget) -> None:
        """Set content for left panel."""
        layout = self.left_panel.layout()
        self._clear_layout(layout)
        layout.addWidget(widget)

    def set_center_content(self, widget: QWidget) -> None:
        """Set content for center panel."""
        layout = self.center_panel.layout()
        self._clear_layout(layout)
        layout.addWidget(widget)

    def set_right_content(self, widget: QWidget) -> None:
        """Set content for right panel."""
        layout = self.right_panel.layout()
        self._clear_layout(layout)
        layout.addWidget(widget)

    def _clear_layout(self, layout: QVBoxLayout) -> None:
        """Clear all widgets from layout."""
        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()


class ScrollablePanel(QScrollArea):
    """Scrollable panel for long content."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setWidgetResizable(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        # Content widget
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.content_layout.setSpacing(8)

        self.setWidget(self.content_widget)

    def add_widget(self, widget: QWidget) -> None:
        """Add widget to scrollable content."""
        self.content_layout.addWidget(widget)

    def clear(self) -> None:
        """Clear all widgets from panel."""
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()


class Card(QFrame):
    """Card container with rounded corners and padding."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setProperty("cardStyle", "true")

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(12, 12, 12, 12)
        self.layout.setSpacing(8)

    def add_widget(self, widget: QWidget) -> None:
        """Add widget to card."""
        self.layout.addWidget(widget)

    def set_title(self, title: str) -> None:
        """Set card title."""
        title_label = QLabel(title)
        title_label.setProperty("subheading", "true")
        self.layout.insertWidget(0, title_label)


class SceneCard(QFrame):
    """Scene card with blue left border for story scenes."""

    def __init__(self, scene_number: int, parent=None) -> None:
        super().__init__(parent)
        self.setProperty("sceneCard", "true")

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(12, 12, 12, 12)
        self.layout.setSpacing(8)

        # Scene header
        header = QLabel(f"Scene {scene_number}")
        header.setProperty("subheading", "true")
        self.layout.addWidget(header)

    def add_widget(self, widget: QWidget) -> None:
        """Add widget to scene card."""
        self.layout.addWidget(widget)

    def set_content(self, text: str) -> None:
        """Set scene content text."""
        content_label = QLabel(text)
        content_label.setWordWrap(True)
        self.layout.addWidget(content_label)


class PanelHeader(QWidget):
    """Panel header with title and optional actions."""

    def __init__(self, title: str, parent=None) -> None:
        super().__init__(parent)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 8)

        # Title
        title_label = QLabel(title)
        title_label.setProperty("heading", "true")
        layout.addWidget(title_label)

        layout.addStretch()

        # Action buttons can be added here
        self.action_layout = QHBoxLayout()
        layout.addLayout(self.action_layout)

    def add_action(self, widget: QWidget) -> None:
        """Add action button to header."""
        self.action_layout.addWidget(widget)
