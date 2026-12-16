"""The menu command: asks the scale and where to save, then saves the whole
window."""

from pathlib import Path

from napari.viewer import Viewer
from qtpy.QtWidgets import QApplication, QFileDialog, QInputDialog

from ._screenshot import DEFAULT_SCALE, main_window, window_screenshot

TITLE = 'Save window screenshot'
MAX_SCALE = 8
# what was asked last, to offer it again
last_choice = {'scale': DEFAULT_SCALE, 'path': 'screenshot.png'}


def save_window_screenshot(viewer: Viewer):
    """Ask the scale and the file, then save the whole window of *viewer*,
    its panels included, at that scale. Returns the path saved to, or None
    when cancelled."""
    window = main_window(viewer)
    scale, ok = QInputDialog.getDouble(
        window,
        TITLE,
        'Scale (times the size on screen):',
        last_choice['scale'],
        1,
        MAX_SCALE,
        1,
    )
    if not ok:
        return None
    path = QFileDialog.getSaveFileName(
        window, TITLE, last_choice['path'], 'PNG image (*.png)'
    )[0]
    if not path:
        return None
    if not Path(path).suffix:
        path += '.png'
    # let the dialogs close and the window repaint, so neither is pictured
    QApplication.processEvents()
    pixels = window_screenshot(viewer, path, scale)
    last_choice.update(scale=scale, path=path)
    viewer.status = (
        f'Saved {path} ({pixels.shape[1]} x {pixels.shape[0]} pixels)'
    )
    return path
