import os
from pathlib import Path

ROOT = Path(__file__).parent

FILES = {
    # Root level
    "README.md": """# OneSoul Pro

AI-powered desktop suite for story, image, audio, video generation and video cloning.

This repo currently contains the project structure skeleton. Implementation will be added module by module.
""",
    "requirements.txt": """PySide6
moviepy
ffmpeg-python
requests
""",
    ".gitignore": """.venv/
.env
__pycache__/
*.pyc
*.pyo
*.pyd
*.log
*.tmp
.DS_Store
dist/
build/
*.spec
""",

    # Package root
    "onesoul/__init__.py": "",
    "onesoul/main.py": """\"\"\"Entry point for OneSoul Pro desktop application.\"\"\"

import sys
from PySide6.QtWidgets import QApplication
from onesoul.ui.main_window import MainWindow


def main() -> None:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
""",

    # core
    "onesoul/core/__init__.py": "",
    "onesoul/core/config.py": """\"\"\"Global configuration for OneSoul Pro.\"\"\"

from pathlib import Path

APP_NAME = "OneSoul Pro"
APP_VERSION = "0.1.0"

ROOT_DIR = Path(__file__).resolve().parents[2]
ASSETS_DIR = ROOT_DIR / "onesoul" / "assets"
ICONS_DIR = ASSETS_DIR / "icons"
STYLES_DIR = ASSETS_DIR / "styles"
TEMPLATES_DIR = ASSETS_DIR / "templates"

# Default settings
DEFAULT_THEME = "dark"  # or "light"
USE_API_MODE = True      # True = external APIs, False = local models
""",
    "onesoul/core/constants.py": """\"\"\"Constants and enums used across the app.\"\"\"

from enum import Enum


class Plan(str, Enum):
    BASIC = "BASIC"
    PRO = "PRO"
    BUSINESS = "BUSINESS"


class Feature(str, Enum):
    STORY = "story"
    IMAGE = "image"
    AUDIO = "audio"
    VIDEO = "video"
    VIDEO_CLONE = "video_clone"
    AUDIO_CLONE = "audio_clone"
""",
    "onesoul/core/logger.py": """\"\"\"Logging configuration.\"\"\"

import logging
from pathlib import Path

LOG_FILE = Path("onesoul.log")


def setup_logger() -> logging.Logger:
    logger = logging.getLogger("onesoul")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        fh = logging.FileHandler(LOG_FILE, encoding="utf-8")
        fh.setLevel(logging.INFO)

        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)

        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)

        logger.addHandler(fh)
        logger.addHandler(ch)

    return logger


logger = setup_logger()
""",
    "onesoul/core/theme_manager.py": """\"\"\"Light/Dark theme helper using Qt stylesheets (QSS).\"\"\"

from pathlib import Path
from PySide6.QtWidgets import QApplication
from .config import STYLES_DIR, DEFAULT_THEME


def load_stylesheet(theme: str | None = None) -> str:
    theme = theme or DEFAULT_THEME
    file_name = "dark.qss" if theme == "dark" else "light.qss"
    path = STYLES_DIR / file_name
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


def apply_theme(app: QApplication, theme: str | None = None) -> None:
    qss = load_stylesheet(theme)
    app.setStyleSheet(qss)
""",
    "onesoul/core/model_manager.py": """\"\"\"Central place to manage AI model / API clients.\"\"\"

from dataclasses import dataclass


@dataclass
class AIConfig:
    use_api_mode: bool = True
    text_model_name: str | None = None
    image_model_name: str | None = None
    audio_model_name: str | None = None
    video_model_name: str | None = None


class ModelManager:
    \"\"\"Placeholder for managing API clients and local models.\"\"\"

    def __init__(self, config: AIConfig | None = None) -> None:
        self.config = config or AIConfig()

    # TODO: implement model / client loading here
""",
    "onesoul/core/license_manager.py": """\"\"\"Simple license manager placeholder.

Later this will call your backend to verify license keys and
determine the user's plan (BASIC / PRO / BUSINESS).
\"\"\"

from .constants import Plan


class LicenseManager:
    def __init__(self) -> None:
        self._plan: Plan = Plan.BASIC
        self._license_key: str | None = None

    @property
    def plan(self) -> Plan:
        return self._plan

    def set_license(self, key: str) -> None:
        # TODO: call server to verify license and set plan
        self._license_key = key
        # temporary demo: upgrade to PRO if any non-empty key
        self._plan = Plan.PRO if key else Plan.BASIC
""",

    # modules root
    "onesoul/modules/__init__.py": "",

    # story module
    "onesoul/modules/story/__init__.py": "",
    "onesoul/modules/story/generator.py": """\"\"\"Story generator module.

Here you will call your LLM (API or local) using the master prompt.
\"\"\"


def generate_story(title: str, niche: str, language: str = "en") -> str:
    \"\"\"Return a placeholder story for now.\"\"\"
    # TODO: integrate with LLM
    return f\"Story for '{title}' in niche '{niche}' ({language}).\"
""",
    "onesoul/modules/story/scene_splitter.py": """\"\"\"Split a full script into scenes.\"\"\"


def split_into_scenes(script: str, target_scene_count: int = 5) -> list[dict]:
    \"\"\"Very naive placeholder: split by lines.\"\"\"
    lines = [l.strip() for l in script.splitlines() if l.strip()]
    scenes = []
    for i, line in enumerate(lines[:target_scene_count], start=1):
        scenes.append(
            {
                "scene_number": i,
                "text": line,
                "duration_seconds": 5,
                "visual_description": "",
            }
        )
    return scenes
""",

    # image module
    "onesoul/modules/image/__init__.py": "",
    "onesoul/modules/image/api_image.py": """\"\"\"Image generation via external APIs (e.g. Stability, OpenAI).\"\"\"


def build_image_prompt(scene: dict, style: str = "cartoon") -> dict:
    \"\"\"Return a prompt structure for an image model.\"\"\"
    return {
        "scene_number": scene.get("scene_number", 1),
        "prompt": f"{style} style illustration of: {scene.get('text', '')}",
        "negative_prompt": "blurry, low quality, extra limbs",
        "style": style,
        "aspect_ratio": "9:16",
        "camera": "medium",
        "lighting": "soft",
    }
""",
    "onesoul/modules/image/local_sd.py": """\"\"\"Placeholder for local Stable Diffusion integration.\"\"\"


def generate_local_sd_image(prompt: str) -> str:
    \"\"\"Generate an image locally and return the file path.

    TODO: implement later using diffusers / SDXL.
    \"\"\"
    return "path/to/generated_image.png"
""",
    "onesoul/modules/image/filters.py": """\"\"\"Filters like Snapchat-style effects (cartoon face, big eyes, etc.).

This is conceptual; actual image/video processing will be implemented later.
\"\"\"


def describe_face_filter(filter_type: str) -> str:
    return f"Apply '{filter_type}' style filter to the face."
""",

    # audio module
    "onesoul/modules/audio/__init__.py": "",
    "onesoul/modules/audio/tts_api.py": """\"\"\"Text-to-speech via API (TTS).\"\"\"


def build_tts_request(text: str, voice_style: str = "neutral", language: str = "en") -> dict:
    return {
        "text": text,
        "voice_style": voice_style,
        "language": language,
        "speed": 1.0,
        "pitch": 1.0,
    }
""",
    "onesoul/modules/audio/voice_clone.py": """\"\"\"Placeholder for voice cloning pipeline.\"\"\"


def describe_voice_clone(style: str = "cartoon") -> str:
    return f"Clone original voice but transform it into '{style}' style."
""",
    "onesoul/modules/audio/effects.py": """\"\"\"Audio effects such as cartoon/robot voices, pitch changes, etc.\"\"\"


def describe_audio_effect(effect: str) -> str:
    return f"Apply '{effect}' audio effect."
""",

    # video module
    "onesoul/modules/video/__init__.py": "",
    "onesoul/modules/video/composer.py": """\"\"\"Compose scenes into a video timeline (conceptual layer).\"\"\"


def build_video_timeline(scenes: list[dict]) -> dict:
    \"\"\"Return a simple timeline structure from scenes.\"\"\"
    timeline_scenes = []
    current_time = 0.0
    for scene in scenes:
        duration = float(scene.get("duration_seconds", 5))
        timeline_scenes.append(
            {
                "scene_number": scene.get("scene_number", 1),
                "image_file_placeholder": f"scene_{scene.get('scene_number', 1)}.png",
                "audio_file_placeholder": f"scene_{scene.get('scene_number', 1)}.wav",
                "start_time": current_time,
                "duration": duration,
                "transition_in": "none",
                "transition_out": "fade",
            }
        )
        current_time += duration

    return {
        "resolution": "1080x1920",
        "aspect_ratio": "9:16",
        "fps": 30,
        "scenes": timeline_scenes,
    }
""",
    "onesoul/modules/video/transitions.py": """\"\"\"Video transition helpers (fade, slide, etc.).\"\"\"


AVAILABLE_TRANSITIONS = ["none", "cut", "fade", "slide"]
""",
    "onesoul/modules/video/effects.py": """\"\"\"Extra video effects description placeholders.\"\"\"


def describe_video_effect(effect: str) -> str:
    return f"Apply '{effect}' effect on this scene."
""",
    "onesoul/modules/video/cloning.py": """\"\"\"Conceptual video cloning pipeline (people, objects, filters).\"\"\"


def describe_video_cloning_request() -> dict:
    \"\"\"Return a placeholder structure that matches your master prompt logic.\"\"\"
    return {
        "enabled": True,
        "notes": "Video cloning logic will go here. It will detect people, apply styles, and re-render frames.",
    }
""",
    "onesoul/modules/video/pose_tracking.py": """\"\"\"Placeholder for pose/landmark tracking helpers.\"\"\"


def describe_pose_tracking() -> str:
    return "Detect human pose and face landmarks for consistent cloning."
""",

    # licensing module
    "onesoul/modules/licensing/__init__.py": "",
    "onesoul/modules/licensing/license_checker.py": """\"\"\"High level license checker that uses core.license_manager.\"\"\"


from onesoul.core.license_manager import LicenseManager


_license_manager = LicenseManager()


def get_current_plan():
    return _license_manager.plan
""",
    "onesoul/modules/licensing/plan_manager.py": """\"\"\"Plan-based feature toggles (Basic / Pro / Business).\"\"\"


from onesoul.core.constants import Plan, Feature
from onesoul.modules.licensing.license_checker import get_current_plan


def is_feature_allowed(feature: Feature) -> bool:
    plan = get_current_plan()
    if plan == Plan.BASIC:
        if feature in (Feature.VIDEO_CLONE, Feature.AUDIO_CLONE):
            return False
    if plan == Plan.PRO:
        if feature == Feature.VIDEO_CLONE:
            return False
    return True
""",

    # ui layer
    "onesoul/ui/__init__.py": "",
    "onesoul/ui/main_window.py": """\"\"\"Main application window with tabs for each major feature.\"\"\"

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
""",

    # ui components
    "onesoul/ui/components/__init__.py": "",
    "onesoul/ui/components/buttons.py": """from PySide6.QtWidgets import QPushButton


class PrimaryButton(QPushButton):
    \"\"\"A styled primary button placeholder.\"\"\"

    def __init__(self, text: str) -> None:
        super().__init__(text)
""",
    "onesoul/ui/components/inputs.py": """from PySide6.QtWidgets import QLineEdit


class TextInput(QLineEdit):
    \"\"\"Basic styled text input placeholder.\"\"\"

    pass
""",
    "onesoul/ui/components/layout.py": """\"\"\"Helpers for layouts (future).\"\"\"""",

    # ui screens
    "onesoul/ui/screens/__init__.py": "",
    "onesoul/ui/screens/story_screen.py": """from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class StoryScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Story Generator Screen (to be implemented)"))
""",
    "onesoul/ui/screens/image_screen.py": """from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class ImageScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Image Generator Screen (to be implemented)"))
""",
    "onesoul/ui/screens/audio_screen.py": """from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class AudioScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Audio Generator Screen (to be implemented)"))
""",
    "onesoul/ui/screens/video_screen.py": """from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class VideoScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Video Composer Screen (to be implemented)"))
""",
    "onesoul/ui/screens/oneclick_screen.py": """from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class OneClickScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("One-Click Full Pipeline Screen (to be implemented)"))
""",
    "onesoul/ui/screens/clone_screen.py": """from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class CloneScreen(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Video Cloning Screen (to be implemented)"))
""",

    # ui dialogs
    "onesoul/ui/dialogs/__init__.py": "",
    "onesoul/ui/dialogs/settings_dialog.py": """\"\"\"App settings dialog (theme, API keys, etc.).\"\"\"""",
    "onesoul/ui/dialogs/license_dialog.py": """\"\"\"License activation dialog (key input).\"\"\"""",

    # assets
    "onesoul/assets/icons/.gitkeep": "",
    "onesoul/assets/styles/base.qss": """/* Base styles shared between light/dark themes */""",
    "onesoul/assets/styles/light.qss": """/* Light theme styles will go here */""",
    "onesoul/assets/styles/dark.qss": """/* Dark theme styles will go here */""",
    "onesoul/assets/templates/.gitkeep": "",
    "onesoul/assets/templates/prompts/master_prompt.txt": """Master prompt for pipeline orchestration will go here."""
}


def main() -> None:
    for rel_path, content in FILES.items():
        path = ROOT / rel_path
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            print(f"Creating {path}")
            path.write_text(content, encoding="utf-8")
        else:
            print(f"Skipping existing {path}")


if __name__ == "__main__":
    main()
