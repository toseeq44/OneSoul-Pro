"""Compose scenes into a video timeline (conceptual layer)."""


def build_video_timeline(scenes: list[dict]) -> dict:
    """Return a simple timeline structure from scenes."""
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
