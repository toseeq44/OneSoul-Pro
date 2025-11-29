"""High level license checker that uses core.license_manager."""


from onesoul.core.license_manager import LicenseManager


_license_manager = LicenseManager()


def get_current_plan():
    return _license_manager.plan
