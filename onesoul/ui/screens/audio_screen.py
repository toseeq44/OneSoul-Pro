"""Audio/TTS generation screen with voice controls."""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QGroupBox, QProgressBar, QCheckBox
)
from PySide6.QtCore import Qt

from onesoul.ui.components.layout import (
    ThreePaneLayout, ScrollablePanel, Card, PanelHeader
)
from onesoul.ui.components.buttons import (
    PrimaryButton, SecondaryButton, ErrorButton, PremiumButton
)
from onesoul.ui.components.inputs import (
    TextInput, MultiLineInput, Dropdown,
    LabeledSlider, LabeledDecimalSlider
)


class AudioScreen(QWidget):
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
        """Left panel: Audio history and voice presets."""
        container = QWidget()
        layout = QVBoxLayout(container)

        header = PanelHeader("Audio Library")
        layout.addWidget(header)

        history_group = QGroupBox("Recent Generations")
        history_layout = QVBoxLayout(history_group)
        history_label = QLabel("No audio generated yet")
        history_label.setAlignment(Qt.AlignCenter)
        history_label.setStyleSheet("color: #666666; padding: 20px;")
        history_layout.addWidget(history_label)
        layout.addWidget(history_group)

        voices_group = QGroupBox("Voice Presets")
        voices_layout = QVBoxLayout(voices_group)

        for voice in ["Male - Deep", "Female - Soft", "Child - Bright", "Robot", "Narrator"]:
            voices_layout.addWidget(SecondaryButton(voice))

        layout.addWidget(voices_group)
        layout.addStretch()

        self.layout_container.set_left_content(container)

    def _setup_center_panel(self) -> None:
        """Center panel: Waveform preview."""
        container = QWidget()
        layout = QVBoxLayout(container)

        header = PanelHeader("Audio Preview")
        layout.addWidget(header)

        placeholder = QLabel("Generate audio to see waveform here")
        placeholder.setAlignment(Qt.AlignCenter)
        placeholder.setStyleSheet(
            "color: #666666; font-size: 14px; padding: 40px; "
            "border: 2px dashed #3A3A3A; border-radius: 8px;"
        )
        layout.addWidget(placeholder)

        self.layout_container.set_center_content(container)

    def _setup_right_panel(self) -> None:
        """Right panel: TTS controls."""
        container = QWidget()
        layout = QVBoxLayout(container)

        header = PanelHeader("Audio Controls")
        layout.addWidget(header)

        scroll = ScrollablePanel()
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)

        input_group = QGroupBox("Text Input")
        input_layout = QVBoxLayout(input_group)
        self.text_input = MultiLineInput("Enter text to convert to speech...")
        self.text_input.setMinimumHeight(150)
        input_layout.addWidget(self.text_input)
        form_layout.addWidget(input_group)

        voice_group = QGroupBox("Voice Settings")
        voice_layout = QVBoxLayout(voice_group)

        voice_layout.addWidget(QLabel("Voice Type"))
        self.voice_dropdown = Dropdown(["Male", "Female", "Child", "Custom Clone"])
        voice_layout.addWidget(self.voice_dropdown)

        voice_layout.addWidget(QLabel("Language"))
        self.lang_dropdown = Dropdown(["English", "Urdu", "Hindi", "Arabic"])
        voice_layout.addWidget(self.lang_dropdown)

        self.speed_slider = LabeledDecimalSlider("Speed", 0.5, 2.0, 1.0, 0.1)
        voice_layout.addWidget(self.speed_slider)

        self.pitch_slider = LabeledDecimalSlider("Pitch", 0.5, 2.0, 1.0, 0.1)
        voice_layout.addWidget(self.pitch_slider)

        form_layout.addWidget(voice_group)

        effects_group = QGroupBox("Voice Effects (PRO)")
        effects_layout = QVBoxLayout(effects_group)
        effects_layout.addWidget(QCheckBox("Cartoon Voice"))
        effects_layout.addWidget(QCheckBox("Robot Voice"))
        effects_layout.addWidget(QCheckBox("Echo Effect"))

        pro_label = QLabel("PRO")
        pro_label.setProperty("lockedTag", "true")
        effects_layout.addWidget(pro_label)

        form_layout.addWidget(effects_group)

        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        form_layout.addWidget(self.progress_bar)

        button_layout = QHBoxLayout()
        self.generate_btn = PrimaryButton("Generate Audio")
        self.stop_btn = ErrorButton("Stop")
        self.stop_btn.setVisible(False)
        button_layout.addWidget(self.generate_btn)
        button_layout.addWidget(self.stop_btn)
        form_layout.addLayout(button_layout)

        scroll.add_widget(form_widget)
        layout.addWidget(scroll)

        self.layout_container.set_right_content(container)
