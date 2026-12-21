"""The Home Assistant test helpers, from whichever package provides them.

Home Assistant has published pytest-homeassistant itself since 2026.12, and
each of its releases pins the Home Assistant release of the same version. The
community package pytest-homeassistant-custom-component stopped at 2026.10 but
still reaches the older releases this integration supports, and ships the same
modules under its own name, so the minimum test job imports them from there.
"""

from __future__ import annotations

from importlib import import_module
from importlib.util import find_spec

PACKAGE = (
    "pytest_homeassistant"
    if find_spec("pytest_homeassistant")
    else "pytest_homeassistant_custom_component"
)

_common = import_module(f"{PACKAGE}.common")
MockConfigEntry = _common.MockConfigEntry
async_fire_time_changed = _common.async_fire_time_changed

get_diagnostics_for_config_entry = import_module(
    f"{PACKAGE}.components.diagnostics"
).get_diagnostics_for_config_entry

_aiohttp = import_module(f"{PACKAGE}.test_util.aiohttp")
AiohttpClientMocker = _aiohttp.AiohttpClientMocker
mock_aiohttp_client = _aiohttp.mock_aiohttp_client
