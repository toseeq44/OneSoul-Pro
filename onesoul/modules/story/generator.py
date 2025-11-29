"""Story generator module.

Here you will call your LLM (API or local) using the master prompt.
"""


def generate_story(title: str, niche: str, language: str = "en") -> str:
    """Return a placeholder story for now."""
    # TODO: integrate with LLM
    return f"Story for '{title}' in niche '{niche}' ({language})."
