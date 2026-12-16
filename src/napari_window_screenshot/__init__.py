try:
    from ._version import version as __version__
except ImportError:
    __version__ = 'unknown'

from ._command import save_window_screenshot
from ._screenshot import window_screenshot

__all__ = ('save_window_screenshot', 'window_screenshot')
