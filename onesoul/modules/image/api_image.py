"""Image generation via external APIs (e.g. Stability, OpenAI)."""


def build_image_prompt(scene: dict, style: str = "cartoon") -> dict:
    """Return a prompt structure for an image model."""
    return {
        "scene_number": scene.get("scene_number", 1),
        "prompt": f"{style} style illustration of: {scene.get('text', '')}",
        "negative_prompt": "blurry, low quality, extra limbs",
        "style": style,
        "aspect_ratio": "9:16",
        "camera": "medium",
        "lighting": "soft",
    }
