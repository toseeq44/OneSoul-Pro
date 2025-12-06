"""Video cloning screen with split-screen comparison."""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QGroupBox, QProgressBar, QFrame, QCheckBox
)
from PySide6.QtCore import Qt

from onesoul.ui.components.layout import (
    ThreePaneLayout, ScrollablePanel, PanelHeader
)
from onesoul.ui.components.buttons import (
    PrimaryButton, SecondaryButton, ErrorButton, PremiumButton
)
from onesoul.ui.components.inputs import Dropdown, LabeledDecimalSlider


class CloneScreen(QWidget):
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
        """Left panel: Source media selector."""
        container = QWidget()
        layout = QVBoxLayout(container)

        header = PanelHeader("Source Media")
        layout.addWidget(header)

        upload_group = QGroupBox("Upload Video")
        upload_layout = QVBoxLayout(upload_group)

        upload_btn = PrimaryButton("📁 Select Video File")
        upload_layout.addWidget(upload_btn)

        self.source_label = QLabel("No video selected")
        self.source_label.setAlignment(Qt.AlignCenter)
        self.source_label.setStyleSheet("color: #666666; padding: 20px;")
        upload_layout.addWidget(self.source_label)

        layout.addWidget(upload_group)

        # Filters
        filters_group = QGroupBox("Clone Filters")
        filters_layout = QVBoxLayout(filters_group)

        filter_btn1 = SecondaryButton("Cartoon Face")
        filter_btn2 = SecondaryButton("Anime Style")
        filter_btn3 = SecondaryButton("Big Eyes")
        filter_btn4 = SecondaryButton("Smooth Skin")

        for btn in [filter_btn1, filter_btn2, filter_btn3, filter_btn4]:
            filters_layout.addWidget(btn)

        layout.addWidget(filters_group)
        layout.addStretch()

        self.layout_container.set_left_content(container)

    def _setup_center_panel(self) -> None:
        """Center panel: Split-screen comparison."""
        container = QWidget()
        layout = QVBoxLayout(container)

        header = PanelHeader("Preview Comparison")
        layout.addWidget(header)

        # Split-screen container
        split_layout = QHBoxLayout()

        # Original video
        original_frame = self._create_preview_frame("Original Video")
        split_layout.addWidget(original_frame)

        # Cloned video
        cloned_frame = self._create_preview_frame("Cloned Output")
        split_layout.addWidget(cloned_frame)

        layout.addLayout(split_layout)

        # Playback controls
        controls_layout = QHBoxLayout()
        controls_layout.addStretch()

        from onesoul.ui.components.buttons import IconButton
        play_btn = IconButton("▶")
        pause_btn = IconButton("⏸")
        stop_btn = IconButton("⏹")

        controls_layout.addWidget(play_btn)
        controls_layout.addWidget(pause_btn)
        controls_layout.addWidget(stop_btn)
        controls_layout.addStretch()

        layout.addLayout(controls_layout)

        self.layout_container.set_center_content(container)

    def _create_preview_frame(self, title: str) -> QFrame:
        """Create a preview frame for video."""
        frame = QFrame()
        frame.setStyleSheet(
            "background-color: #1F1F1F; border: 1px solid #3A3A3A; border-radius: 4px;"
        )
        layout = QVBoxLayout(frame)

        title_label = QLabel(title)
        title_label.setProperty("subheading", "true")
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)

        preview_area = QLabel("No preview")
        preview_area.setAlignment(Qt.AlignCenter)
        preview_area.setStyleSheet(
            "background-color: #000000; color: #666666; "
            "min-height: 300px; border-radius: 4px;"
        )
        layout.addWidget(preview_area)

        return frame

    def _setup_right_panel(self) -> None:
        """Right panel: Cloning controls."""
        container = QWidget()
        layout = QVBoxLayout(container)

        header = PanelHeader("Cloning Controls")
        layout.addWidget(header)

        scroll = ScrollablePanel()
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)

        # Clone type
        type_group = QGroupBox("Clone Type")
        type_layout = QVBoxLayout(type_group)

        type_layout.addWidget(QLabel("Effect Style"))
        self.style_dropdown = Dropdown([
            "Cartoon Face",
            "Anime Character",
            "Big Eyes Filter",
            "Smooth Skin",
            "Age Transform",
            "Gender Swap",
            "Custom Style"
        ])
        type_layout.addWidget(self.style_dropdown)

        form_layout.addWidget(type_group)

        # Intensity controls
        intensity_group = QGroupBox("Effect Intensity")
        intensity_layout = QVBoxLayout(intensity_group)

        self.effect_strength = LabeledDecimalSlider(
            "Effect Strength",
            min_val=0.0, max_val=1.0, default=0.7, step=0.1
        )
        intensity_layout.addWidget(self.effect_strength)

        self.face_detection = LabeledDecimalSlider(
            "Face Detection Sensitivity",
            min_val=0.0, max_val=1.0, default=0.5, step=0.1
        )
        intensity_layout.addWidget(self.face_detection)

        form_layout.addWidget(intensity_group)

        # Advanced options (BUSINESS)
        advanced_group = QGroupBox("Advanced Options (BUSINESS)")
        advanced_layout = QVBoxLayout(advanced_group)

        advanced_layout.addWidget(QCheckBox("Full Body Tracking"))
        advanced_layout.addWidget(QCheckBox("Pose Estimation"))
        advanced_layout.addWidget(QCheckBox("Real-time Preview"))
        advanced_layout.addWidget(QCheckBox("4K Output"))

        # BUSINESS label
        biz_label = QLabel("BUSINESS")
        biz_label.setProperty("lockedTag", "true")
        biz_label.setStyleSheet("background-color: #00AEEF; color: #FFFFFF;")
        advanced_layout.addWidget(biz_label)

        form_layout.addWidget(advanced_group)

        # Progress
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        form_layout.addWidget(self.progress_bar)

        # Action buttons
        button_layout = QVBoxLayout()

        self.process_btn = PrimaryButton("Process Video")
        self.export_btn = SecondaryButton("Export Cloned Video")
        self.cancel_btn = ErrorButton("Cancel")
        self.cancel_btn.setVisible(False)

        button_layout.addWidget(self.process_btn)
        button_layout.addWidget(self.export_btn)
        button_layout.addWidget(self.cancel_btn)

        form_layout.addLayout(button_layout)

        scroll.add_widget(form_widget)
        layout.addWidget(scroll)

        self.layout_container.set_right_content(container)
