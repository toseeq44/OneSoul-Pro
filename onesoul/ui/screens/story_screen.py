"""Story generation screen with structured prompting and scene output."""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QGroupBox, QProgressBar
)
from PySide6.QtCore import Qt

from onesoul.ui.components.layout import (
    ThreePaneLayout, ScrollablePanel, SceneCard, PanelHeader
)
from onesoul.ui.components.buttons import PrimaryButton, SecondaryButton, ErrorButton
from onesoul.ui.components.inputs import TextInput, MultiLineInput, Dropdown, NumberInput

from onesoul.modules.story.generator import generate_story
from onesoul.modules.story.scene_splitter import split_into_scenes


class StoryScreen(QWidget):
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
        self.current_story = None
        self.current_scenes = []

    def _setup_left_panel(self) -> None:
        """Left panel: Prompt history and templates."""
        container = QWidget()
        layout = QVBoxLayout(container)

        # Header
        header = PanelHeader("History & Templates")
        layout.addWidget(header)

        # Prompt history
        history_group = QGroupBox("Recent Stories")
        history_layout = QVBoxLayout(history_group)

        history_label = QLabel("No stories generated yet")
        history_label.setAlignment(Qt.AlignCenter)
        history_label.setStyleSheet("color: #666666; padding: 20px;")
        history_layout.addWidget(history_label)

        layout.addWidget(history_group)

        # Templates
        templates_group = QGroupBox("Story Templates")
        templates_layout = QVBoxLayout(templates_group)

        template_btn1 = SecondaryButton("Adventure Story")
        template_btn2 = SecondaryButton("Educational Content")
        template_btn3 = SecondaryButton("Product Review")

        templates_layout.addWidget(template_btn1)
        templates_layout.addWidget(template_btn2)
        templates_layout.addWidget(template_btn3)

        layout.addWidget(templates_group)

        layout.addStretch()

        self.layout_container.set_left_content(container)

    def _setup_center_panel(self) -> None:
        """Center panel: Story output as structured scene cards."""
        container = QWidget()
        layout = QVBoxLayout(container)

        # Header
        header = PanelHeader("Story Output")
        layout.addWidget(header)

        # Scrollable scene list
        self.scene_scroll = ScrollablePanel()

        # Placeholder
        placeholder = QLabel("Generate a story to see scenes here")
        placeholder.setAlignment(Qt.AlignCenter)
        placeholder.setStyleSheet("color: #666666; font-size: 14px; padding: 40px;")
        self.scene_scroll.add_widget(placeholder)

        layout.addWidget(self.scene_scroll)

        self.layout_container.set_center_content(container)

    def _setup_right_panel(self) -> None:
        """Right panel: Story generation controls."""
        container = QWidget()
        layout = QVBoxLayout(container)

        # Header
        header = PanelHeader("Story Controls")
        layout.addWidget(header)

        # Scrollable controls
        scroll = ScrollablePanel()

        # Structured input form
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)

        # Basic inputs
        basic_group = QGroupBox("Basic Information")
        basic_layout = QVBoxLayout(basic_group)

        basic_layout.addWidget(QLabel("Story Title"))
        self.title_input = TextInput("Enter story title...")
        basic_layout.addWidget(self.title_input)

        basic_layout.addWidget(QLabel("Niche/Category"))
        self.niche_dropdown = Dropdown([
            "Adventure",
            "Educational",
            "Product Review",
            "Motivation",
            "Entertainment",
            "News/Facts",
            "Tutorial"
        ])
        basic_layout.addWidget(self.niche_dropdown)

        basic_layout.addWidget(QLabel("Language"))
        self.language_dropdown = Dropdown([
            "English",
            "Urdu",
            "Hindi",
            "Arabic",
            "Spanish"
        ])
        basic_layout.addWidget(self.language_dropdown)

        form_layout.addWidget(basic_group)

        # Advanced options
        advanced_group = QGroupBox("Story Parameters")
        advanced_layout = QVBoxLayout(advanced_group)

        advanced_layout.addWidget(QLabel("Number of Scenes"))
        self.scene_count = NumberInput(min_val=3, max_val=10, default=5)
        advanced_layout.addWidget(self.scene_count)

        advanced_layout.addWidget(QLabel("Target Duration (seconds)"))
        self.duration_input = NumberInput(min_val=10, max_val=300, default=60)
        advanced_layout.addWidget(self.duration_input)

        advanced_layout.addWidget(QLabel("Visual Style"))
        self.style_dropdown = Dropdown([
            "Realistic",
            "Cartoon",
            "Anime",
            "3D Rendered",
            "Cinematic"
        ])
        advanced_layout.addWidget(self.style_dropdown)

        form_layout.addWidget(advanced_group)

        # Custom prompt (optional)
        custom_group = QGroupBox("Custom Instructions (Optional)")
        custom_layout = QVBoxLayout(custom_group)

        self.custom_prompt = MultiLineInput("Add specific instructions for the story...")
        self.custom_prompt.setMaximumHeight(100)
        custom_layout.addWidget(self.custom_prompt)

        form_layout.addWidget(custom_group)

        # Progress indicator
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        form_layout.addWidget(self.progress_bar)

        # Action buttons
        button_layout = QHBoxLayout()

        self.generate_btn = PrimaryButton("Generate Story")
        self.generate_btn.clicked.connect(self._generate_story)

        self.stop_btn = ErrorButton("Stop")
        self.stop_btn.setVisible(False)

        button_layout.addWidget(self.generate_btn)
        button_layout.addWidget(self.stop_btn)

        form_layout.addLayout(button_layout)

        scroll.add_widget(form_widget)
        layout.addWidget(scroll)

        self.layout_container.set_right_content(container)

    def _generate_story(self) -> None:
        """Generate story and display as scene cards."""
        # Get inputs
        title = self.title_input.text() or "Untitled Story"
        niche = self.niche_dropdown.currentText()
        language = self.language_dropdown.currentText()
        scene_count = self.scene_count.value()

        # Show progress
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.generate_btn.setEnabled(False)
        self.stop_btn.setVisible(True)

        # Generate story (placeholder)
        self.progress_bar.setValue(50)
        self.current_story = generate_story(title, niche, language)

        # Split into scenes
        self.progress_bar.setValue(75)
        self.current_scenes = split_into_scenes(self.current_story, scene_count)

        # Display scenes
        self._display_scenes()

        # Hide progress
        self.progress_bar.setValue(100)
        self.progress_bar.setVisible(False)
        self.generate_btn.setEnabled(True)
        self.stop_btn.setVisible(False)

    def _display_scenes(self) -> None:
        """Display scenes as cards in center panel."""
        # Clear existing
        self.scene_scroll.clear()

        # Add scene cards
        for scene in self.current_scenes:
            scene_card = SceneCard(scene["scene_number"])
            scene_card.set_content(scene["text"])

            # Add metadata
            meta_label = QLabel(
                f"Duration: {scene['duration_seconds']}s | "
                f"Visual: {scene.get('visual_description', 'Auto')}"
            )
            meta_label.setStyleSheet("color: #B0B0B0; font-size: 11px;")
            scene_card.add_widget(meta_label)

            # Add action button
            send_btn = SecondaryButton("Send to Video Composer")
            send_btn.clicked.connect(lambda: self._send_to_video())
            scene_card.add_widget(send_btn)

            self.scene_scroll.add_widget(scene_card)

    def _send_to_video(self) -> None:
        """Send scene to video composer."""
        # TODO: Implement cross-module communication
        pass
