# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
__version__ = "1.7.2"

# Windows lacks time.clock_gettime_ns; rebind crocodile's now_ns before any
# submodule (or test) binds it. Must stay the first import of this package.
from . import _compat  # noqa: E402,F401
