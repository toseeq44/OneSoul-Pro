"""Central place to manage AI model / API clients."""

from dataclasses import dataclass


@dataclass
class AIConfig:
    use_api_mode: bool = True
    text_model_name: str | None = None
    image_model_name: str | None = None
    audio_model_name: str | None = None
    video_model_name: str | None = None


class ModelManager:
    """Placeholder for managing API clients and local models."""

    def __init__(self, config: AIConfig | None = None) -> None:
        self.config = config or AIConfig()

    # TODO: implement model / client loading here
