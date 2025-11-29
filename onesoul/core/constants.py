"""Constants and enums used across the app."""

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
