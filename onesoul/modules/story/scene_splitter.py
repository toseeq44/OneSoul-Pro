"""Split a full script into scenes."""


def split_into_scenes(script: str, target_scene_count: int = 5) -> list[dict]:
    """Very naive placeholder: split by lines."""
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
