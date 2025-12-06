"""Image generation screen with prompt controls and preview grid."""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QGroupBox, QGridLayout, QProgressBar, QCheckBox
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
    LabeledSlider, LabeledDecimalSlider, NumberInput
)


class ImageScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()

        # Create three-pane layout
        self.layout_container = ThreePaneLayout(self)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(self.layout_container)

        # Setup panels
        self._setup_left_panel()
        self._setup_center_panel()
        self._setup_right_panel()

        # State
        self.generated_images = []

    def _setup_left_panel(self) -> None:
        """Left panel: Image history and presets."""
        container = QWidget()
        layout = QVBoxLayout(container)

        # Header
        header = PanelHeader("Gallery & Presets")
        layout.addWidget(header)

        # Recent images
        history_group = QGroupBox("Recent Generations")
        history_layout = QVBoxLayout(history_group)

        history_label = QLabel("No images generated yet")
        history_label.setAlignment(Qt.AlignCenter)
        history_label.setStyleSheet("color: #666666; padding: 20px;")
        history_layout.addWidget(history_label)

        layout.addWidget(history_group)

        # Style presets
        presets_group = QGroupBox("Style Presets")
        presets_layout = QVBoxLayout(presets_group)

        preset_btn1 = SecondaryButton("Cinematic")
        preset_btn2 = SecondaryButton("Anime")
        preset_btn3 = SecondaryButton("Cartoon")
        preset_btn4 = SecondaryButton("3D Render")
        preset_btn5 = SecondaryButton("Realistic Photo")

        for btn in [preset_btn1, preset_btn2, preset_btn3, preset_btn4, preset_btn5]:
            presets_layout.addWidget(btn)

        layout.addWidget(presets_group)

        layout.addStretch()

        self.layout_container.set_left_content(container)

    def _setup_center_panel(self) -> None:
        """Center panel: Image preview grid."""
        container = QWidget()
        layout = QVBoxLayout(container)

        # Header
        header = PanelHeader("Generated Images")
        layout.addWidget(header)

        # Image grid (placeholder)
        self.image_grid = QWidget()
        grid_layout = QGridLayout(self.image_grid)

        # Placeholder
        placeholder = QLabel("Generate images to see them here")
        placeholder.setAlignment(Qt.AlignCenter)
        placeholder.setStyleSheet(
            "color: #666666; font-size: 14px; padding: 40px; "
            "border: 2px dashed #3A3A3A; border-radius: 8px;"
        )
        grid_layout.addWidget(placeholder, 0, 0)

        layout.addWidget(self.image_grid)

        self.layout_container.set_center_content(container)

    def _setup_right_panel(self) -> None:
        """Right panel: Image generation controls and parameters."""
        container = QWidget()
        layout = QVBoxLayout(container)

        # Header
        header = PanelHeader("Generation Controls")
        layout.addWidget(header)

        # Scrollable controls
        scroll = ScrollablePanel()

        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)

        # Prompt input
        prompt_group = QGroupBox("Prompt")
        prompt_layout = QVBoxLayout(prompt_group)

        prompt_layout.addWidget(QLabel("Image Description"))
        self.prompt_input = MultiLineInput(
            "Describe the image you want to generate..."
        )
        self.prompt_input.setMaximumHeight(100)
        prompt_layout.addWidget(self.prompt_input)

        prompt_layout.addWidget(QLabel("Negative Prompt"))
        self.negative_prompt = MultiLineInput(
            "What to avoid in the image..."
        )
        self.negative_prompt.setMaximumHeight(80)
        prompt_layout.addWidget(self.negative_prompt)

        form_layout.addWidget(prompt_group)

        # Style parameters
        style_group = QGroupBox("Style & Composition")
        style_layout = QVBoxLayout(style_group)

        style_layout.addWidget(QLabel("Art Style"))
        self.style_dropdown = Dropdown([
            "Realistic",
            "Cartoon",
            "Anime",
            "3D Render",
            "Oil Painting",
            "Watercolor",
            "Sketch",
            "Cinematic"
        ])
        style_layout.addWidget(self.style_dropdown)

        style_layout.addWidget(QLabel("Aspect Ratio"))
        self.aspect_dropdown = Dropdown([
            "1:1 (Square)",
            "16:9 (Landscape)",
            "9:16 (Portrait)",
            "4:3 (Standard)",
            "21:9 (Ultra Wide)"
        ])
        style_layout.addWidget(self.aspect_dropdown)

        style_layout.addWidget(QLabel("Camera Angle"))
        self.camera_dropdown = Dropdown([
            "Eye Level",
            "Low Angle",
            "High Angle",
            "Bird's Eye",
            "Close-up",
            "Medium Shot",
            "Wide Shot"
        ])
        style_layout.addWidget(self.camera_dropdown)

        style_layout.addWidget(QLabel("Lighting"))
        self.lighting_dropdown = Dropdown([
            "Natural",
            "Studio",
            "Dramatic",
            "Soft",
            "Backlit",
            "Golden Hour",
            "Neon"
        ])
        style_layout.addWidget(self.lighting_dropdown)

        form_layout.addWidget(style_group)

        # Advanced parameters
        advanced_group = QGroupBox("Advanced Parameters")
        advanced_layout = QVBoxLayout(advanced_group)

        # CFG Scale
        self.cfg_slider = LabeledDecimalSlider(
            "CFG Scale (Prompt Strength)",
            min_val=1.0, max_val=20.0, default=7.5, step=0.5
        )
        advanced_layout.addWidget(self.cfg_slider)

        # Steps
        self.steps_slider = LabeledSlider(
            "Sampling Steps",
            min_val=10, max_val=150, default=50
        )
        advanced_layout.addWidget(self.steps_slider)

        # Seed
        advanced_layout.addWidget(QLabel("Seed (0 = Random)"))
        self.seed_input = NumberInput(min_val=0, max_val=999999999, default=0)
        advanced_layout.addWidget(self.seed_input)

        # Batch
        advanced_layout.addWidget(QLabel("Number of Images"))
        self.batch_input = NumberInput(min_val=1, max_val=8, default=1)
        advanced_layout.addWidget(self.batch_input)

        form_layout.addWidget(advanced_group)

        # Filters (PRO feature)
        filters_group = QGroupBox("Filters & Effects")
        filters_layout = QVBoxLayout(filters_group)

        self.filter_cartoon = QCheckBox("Cartoon Face Filter")
        self.filter_enhance = QCheckBox("Auto Enhance")
        self.filter_upscale = QCheckBox("Upscale 2x")

        filters_layout.addWidget(self.filter_cartoon)
        filters_layout.addWidget(self.filter_enhance)
        filters_layout.addWidget(self.filter_upscale)

        # PRO label
        pro_label = QLabel("PRO")
        pro_label.setProperty("lockedTag", "true")
        filters_layout.addWidget(pro_label)

        form_layout.addWidget(filters_group)

        # Progress
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        form_layout.addWidget(self.progress_bar)

        # Action buttons
        button_layout = QHBoxLayout()

        self.generate_btn = PrimaryButton("Generate Images")
        self.generate_btn.clicked.connect(self._generate_images)

        self.stop_btn = ErrorButton("Stop")
        self.stop_btn.setVisible(False)

        button_layout.addWidget(self.generate_btn)
        button_layout.addWidget(self.stop_btn)

        form_layout.addLayout(button_layout)

        scroll.add_widget(form_widget)
        layout.addWidget(scroll)

        self.layout_container.set_right_content(container)

    def _generate_images(self) -> None:
        """Generate images based on parameters."""
        # Get inputs
        prompt = self.prompt_input.toPlainText()
        if not prompt:
            return

        # Show progress
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.generate_btn.setEnabled(False)
        self.stop_btn.setVisible(True)

        # Simulate generation
        for i in range(101):
            self.progress_bar.setValue(i)

        # Hide progress
        self.progress_bar.setVisible(False)
        self.generate_btn.setEnabled(True)
        self.stop_btn.setVisible(False)

        # TODO: Actual image generation logic
