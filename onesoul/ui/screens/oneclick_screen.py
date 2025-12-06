"""One-click full pipeline screen for automated video generation."""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QGroupBox, QProgressBar, QTextEdit
)
from PySide6.QtCore import Qt

from onesoul.ui.components.buttons import PrimaryButton, ErrorButton
from onesoul.ui.components.inputs import TextInput, MultiLineInput, Dropdown, NumberInput


class OneClickScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        # Title
        title = QLabel("One-Click Video Generation")
        title.setProperty("heading", "true")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; margin-bottom: 20px;")
        layout.addWidget(title)

        # Description
        desc = QLabel(
            "Describe your video idea and let AI handle everything - from story to final render."
        )
        desc.setAlignment(Qt.AlignCenter)
        desc.setWordWrap(True)
        desc.setStyleSheet("color: #B0B0B0; font-size: 14px; margin-bottom: 20px;")
        layout.addWidget(desc)

        # Central input area
        input_group = QGroupBox("Video Idea")
        input_layout = QVBoxLayout(input_group)

        input_layout.addWidget(QLabel("What video do you want to create?"))
        self.prompt_input = MultiLineInput(
            "Example: Create a 60-second motivational video about achieving goals, "
            "with cinematic visuals and uplifting music..."
        )
        self.prompt_input.setMinimumHeight(150)
        input_layout.addWidget(self.prompt_input)

        layout.addWidget(input_group)

        # Quick settings
        settings_group = QGroupBox("Quick Settings")
        settings_layout = QHBoxLayout(settings_group)

        # Duration
        dur_layout = QVBoxLayout()
        dur_layout.addWidget(QLabel("Duration"))
        self.duration_input = NumberInput(min_val=15, max_val=300, default=60)
        dur_layout.addWidget(self.duration_input)
        settings_layout.addLayout(dur_layout)

        # Style
        style_layout = QVBoxLayout()
        style_layout.addWidget(QLabel("Style"))
        self.style_dropdown = Dropdown([
            "Cinematic",
            "Cartoon",
            "Realistic",
            "Anime",
            "3D"
        ])
        style_layout.addWidget(self.style_dropdown)
        settings_layout.addLayout(style_layout)

        # Language
        lang_layout = QVBoxLayout()
        lang_layout.addWidget(QLabel("Language"))
        self.lang_dropdown = Dropdown([
            "English",
            "Urdu",
            "Hindi",
            "Arabic"
        ])
        lang_layout.addWidget(self.lang_dropdown)
        settings_layout.addLayout(lang_layout)

        layout.addWidget(settings_group)

        # Progress section
        progress_group = QGroupBox("Generation Progress")
        progress_layout = QVBoxLayout(progress_group)

        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        progress_layout.addWidget(self.progress_bar)

        self.status_label = QLabel("Ready to generate")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("color: #B0B0B0; padding: 10px;")
        progress_layout.addWidget(self.status_label)

        # Log output
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        self.log_output.setMaximumHeight(150)
        self.log_output.setVisible(False)
        self.log_output.setStyleSheet("background-color: #1F1F1F; font-family: monospace; font-size: 11px;")
        progress_layout.addWidget(self.log_output)

        layout.addWidget(progress_group)

        # Action buttons
        button_layout = QHBoxLayout()

        self.generate_btn = PrimaryButton("🚀 Generate Complete Video")
        self.generate_btn.setMinimumHeight(50)
        self.generate_btn.setStyleSheet("font-size: 16px; font-weight: bold;")
        self.generate_btn.clicked.connect(self._generate_video)

        self.stop_btn = ErrorButton("Stop Generation")
        self.stop_btn.setVisible(False)
        self.stop_btn.setMinimumHeight(50)

        button_layout.addWidget(self.generate_btn)
        button_layout.addWidget(self.stop_btn)

        layout.addLayout(button_layout)

        layout.addStretch()

    def _generate_video(self) -> None:
        """Start full pipeline generation."""
        prompt = self.prompt_input.toPlainText()
        if not prompt:
            return

        # Show progress
        self.progress_bar.setVisible(True)
        self.log_output.setVisible(True)
        self.generate_btn.setEnabled(False)
        self.stop_btn.setVisible(True)

        # Simulate pipeline steps
        steps = [
            "Generating story...",
            "Splitting into scenes...",
            "Generating images for scenes...",
            "Generating voiceover audio...",
            "Composing video timeline...",
            "Rendering final video...",
            "Complete!"
        ]

        for i, step in enumerate(steps):
            progress = int((i + 1) / len(steps) * 100)
            self.progress_bar.setValue(progress)
            self.status_label.setText(step)
            self.log_output.append(f"[{i+1}/{len(steps)}] {step}")

        # Reset
        self.generate_btn.setEnabled(True)
        self.stop_btn.setVisible(False)
