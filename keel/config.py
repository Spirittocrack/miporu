# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Compatibility shim: `keel.config` now lives in `keel_core.config`."""

from keel_core.config import *  # noqa: F403
from keel_core.config import __all__  # noqa: F401
