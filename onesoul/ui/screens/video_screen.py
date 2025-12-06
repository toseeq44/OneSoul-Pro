"""Video composition screen with professional timeline."""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QGroupBox, QProgressBar, QFrame
)
from PySide6.QtCore import Qt

from onesoul.ui.components.layout import (
    ThreePaneLayout, ScrollablePanel, Card, PanelHeader
)
from onesoul.ui.components.buttons import (
    PrimaryButton, SecondaryButton, ErrorButton, IconButton
)
from onesoul.ui.components.inputs import Dropdown, NumberInput


class VideoScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()

        self.layout_container = ThreePaneLayout(self)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(self.layout_container)

        self._setup_left_panel()
        self._setup_center_panel()
        self._setup_right_panel()

    def _setup_left_panel(self) -> None:
        """Left panel: Media library and assets."""
        container = QWidget()
        layout = QVBoxLayout(container)

        header = PanelHeader("Media Library")
        layout.addWidget(header)

        assets_group = QGroupBox("Project Assets")
        assets_layout = QVBoxLayout(assets_group)

        # Asset categories
        for category in ["📝 Scenes (0)", "🖼️ Images (0)", "🎵 Audio (0)", "🎬 Videos (0)"]:
            label = QLabel(category)
            label.setStyleSheet("padding: 8px; background-color: #2A2A2A; border-radius: 4px; margin: 2px;")
            assets_layout.addWidget(label)

        layout.addWidget(assets_group)

        transitions_group = QGroupBox("Transitions")
        transitions_layout = QVBoxLayout(transitions_group)
        for trans in ["None", "Fade", "Slide", "Dissolve", "Wipe"]:
            transitions_layout.addWidget(SecondaryButton(trans))

        layout.addWidget(transitions_group)
        layout.addStretch()

        self.layout_container.set_left_content(container)

    def _setup_center_panel(self) -> None:
        """Center panel: Video preview and timeline."""
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setSpacing(0)

        # Video preview
        preview_header = PanelHeader("Video Preview")
        layout.addWidget(preview_header)

        preview_frame = QFrame()
        preview_frame.setStyleSheet(
            "background-color: #000000; border: 1px solid #3A3A3A; border-radius: 4px;"
        )
        preview_frame.setMinimumHeight(300)
        preview_layout = QVBoxLayout(preview_frame)

        preview_label = QLabel("No preview available")
        preview_label.setAlignment(Qt.AlignCenter)
        preview_label.setStyleSheet("color: #666666; font-size: 14px;")
        preview_layout.addWidget(preview_label)

        layout.addWidget(preview_frame)

        # Playback controls
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(4)

        play_btn = IconButton("▶")
        pause_btn = IconButton("⏸")
        stop_btn = IconButton("⏹")

        controls_layout.addWidget(play_btn)
        controls_layout.addWidget(pause_btn)
        controls_layout.addWidget(stop_btn)
        controls_layout.addStretch()

        # Time display
        time_label = QLabel("00:00 / 00:00")
        controls_layout.addWidget(time_label)

        layout.addLayout(controls_layout)

        # Timeline
        timeline_header = QLabel("Timeline")
        timeline_header.setProperty("subheading", "true")
        timeline_header.setStyleSheet("margin-top: 12px; margin-bottom: 4px;")
        layout.addWidget(timeline_header)

        timeline_frame = QFrame()
        timeline_frame.setStyleSheet(
            "background-color: #1F1F1F; border: 1px solid #3A3A3A; border-radius: 4px;"
        )
        timeline_frame.setMinimumHeight(150)
        timeline_layout = QVBoxLayout(timeline_frame)

        # Timeline tracks placeholder
        tracks = ["V1 - Video", "V2 - Overlay", "A1 - Audio", "A2 - Music"]
        for track in tracks:
            track_label = QLabel(track)
            track_label.setStyleSheet(
                "background-color: #2A2A2A; padding: 8px; border-radius: 3px; margin: 2px;"
            )
            timeline_layout.addWidget(track_label)

        layout.addWidget(timeline_frame)

        self.layout_container.set_center_content(container)

    def _setup_right_panel(self) -> None:
        """Right panel: Video export settings."""
        container = QWidget()
        layout = QVBoxLayout(container)

        header = PanelHeader("Export Settings")
        layout.addWidget(header)

        scroll = ScrollablePanel()
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)

        # Composition settings
        comp_group = QGroupBox("Composition")
        comp_layout = QVBoxLayout(comp_group)

        comp_layout.addWidget(QLabel("Resolution"))
        self.resolution_dropdown = Dropdown([
            "1920x1080 (Full HD)",
            "1280x720 (HD)",
            "3840x2160 (4K)",
            "1080x1920 (Portrait)"
        ])
        comp_layout.addWidget(self.resolution_dropdown)

        comp_layout.addWidget(QLabel("Frame Rate"))
        self.fps_dropdown = Dropdown(["24 FPS", "30 FPS", "60 FPS"])
        comp_layout.addWidget(self.fps_dropdown)

        comp_layout.addWidget(QLabel("Aspect Ratio"))
        self.aspect_dropdown = Dropdown(["16:9", "9:16", "1:1", "4:3"])
        comp_layout.addWidget(self.aspect_dropdown)

        form_layout.addWidget(comp_group)

        # Export settings
        export_group = QGroupBox("Export Options")
        export_layout = QVBoxLayout(export_group)

        export_layout.addWidget(QLabel("Format"))
        self.format_dropdown = Dropdown(["MP4", "MOV", "AVI", "WebM"])
        export_layout.addWidget(self.format_dropdown)

        export_layout.addWidget(QLabel("Quality"))
        self.quality_dropdown = Dropdown(["High", "Medium", "Low", "4K (BUSINESS)"])
        export_layout.addWidget(self.quality_dropdown)

        form_layout.addWidget(export_group)

        # Effects
        effects_group = QGroupBox("Video Effects")
        effects_layout = QVBoxLayout(effects_group)

        effects_layout.addWidget(QLabel("Background Music"))
        self.music_dropdown = Dropdown(["None", "Upbeat", "Calm", "Epic", "Custom"])
        effects_layout.addWidget(self.music_dropdown)

        effects_layout.addWidget(QLabel("Color Grading"))
        self.grading_dropdown = Dropdown(["None", "Warm", "Cool", "Vintage", "Cinematic"])
        effects_layout.addWidget(self.grading_dropdown)

        form_layout.addWidget(effects_group)

        # Progress
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        form_layout.addWidget(self.progress_bar)

        # Export buttons
        button_layout = QVBoxLayout()

        self.render_btn = PrimaryButton("Render Video")
        self.export_btn = SuccessButton("Export")
        self.cancel_btn = ErrorButton("Cancel")
        self.cancel_btn.setVisible(False)

        button_layout.addWidget(self.render_btn)
        button_layout.addWidget(self.export_btn)
        button_layout.addWidget(self.cancel_btn)

        form_layout.addLayout(button_layout)

        scroll.add_widget(form_widget)
        layout.addWidget(scroll)

        self.layout_container.set_right_content(container)


# Import SuccessButton for export button
from onesoul.ui.components.buttons import SuccessButton
