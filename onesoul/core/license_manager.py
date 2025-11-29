"""Simple license manager placeholder.

Later this will call your backend to verify license keys and
determine the user's plan (BASIC / PRO / BUSINESS).
"""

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
