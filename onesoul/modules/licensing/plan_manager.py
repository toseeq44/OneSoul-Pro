"""Plan-based feature toggles (Basic / Pro / Business)."""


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
