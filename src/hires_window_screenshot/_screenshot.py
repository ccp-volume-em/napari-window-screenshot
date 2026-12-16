"""A screenshot of the whole napari window, its panels included, at a higher
resolution than the screen's.

napari's own screenshot scales only the canvas; with the panels it grabs the
window as it is on screen, and an operating system keeps a window within the
desktop. So Qt draws the panels at a higher pixel ratio, which needs no larger
window, and napari renders the canvas at the same scale into its place.

The window and its canvas are found through Qt, not napari's private
attributes, which napari keeps from plugins.
"""

import numpy as np
from qtpy.QtCore import QPoint
from qtpy.QtGui import QImage, QPainter
from qtpy.QtOpenGLWidgets import QOpenGLWidget
from qtpy.QtWidgets import QApplication, QMainWindow

DEFAULT_SCALE = 3
# the scale bar's font size when napari chooses it (font_size None)
DEFAULT_SCALE_BAR_FONT_SIZE = 10


def window_screenshot(viewer, path=None, scale=DEFAULT_SCALE):
    """Return the whole window of *viewer*, its panels included, at *scale*
    times its size on screen, as an RGBA array; save it to *path* if given.
    """
    window = main_window(viewer)
    canvas = canvas_widget(window)
    image = QImage(
        round(window.width() * scale),
        round(window.height() * scale),
        QImage.Format_RGBA8888,
    )
    image.setDevicePixelRatio(scale)
    image.fill(0)
    window.render(image)

    canvas_scale = scale / canvas.devicePixelRatioF()
    pixels = canvas_pixels(viewer, canvas_scale)
    canvas_image = QImage(
        pixels.data,
        pixels.shape[1],
        pixels.shape[0],
        pixels.shape[1] * 4,
        QImage.Format_RGBA8888,
    )
    canvas_image.setDevicePixelRatio(scale)
    painter = QPainter(image)
    painter.drawImage(canvas.mapTo(window, QPoint(0, 0)), canvas_image)
    painter.end()
    if path is not None and not image.save(str(path)):
        raise OSError(f'Could not save the screenshot to {path}')
    return image_array(image)


def main_window(viewer):
    """The Qt window of *viewer*: the application's main window titled as
    the viewer is, the active one when there are several."""
    windows = [
        widget
        for widget in QApplication.topLevelWidgets()
        if isinstance(widget, QMainWindow)
        and widget.windowTitle() == viewer.title
    ]
    if not windows:
        raise RuntimeError(f'No napari window titled {viewer.title!r}')
    active = QApplication.activeWindow()
    return active if active in windows else windows[0]


def canvas_widget(window):
    """The canvas of a napari *window*: its largest visible OpenGL widget."""
    canvases = [
        widget
        for widget in window.findChildren(QOpenGLWidget)
        if widget.isVisible()
    ]
    if not canvases:
        raise RuntimeError('No canvas in the napari window')
    return max(canvases, key=lambda widget: widget.width() * widget.height())


def canvas_pixels(viewer, canvas_scale):
    """Render the canvas at *canvas_scale*, its scale bar's text enlarged to
    match: napari scales the canvas, but not that text."""
    scale_bar = scale_bar_overlay(viewer)
    font_size = scale_bar.font_size
    scale_bar.font_size = (
        font_size or DEFAULT_SCALE_BAR_FONT_SIZE
    ) * canvas_scale
    try:
        pixels = viewer.screenshot(canvas_only=True, scale=canvas_scale)
    finally:
        scale_bar.font_size = font_size
    return np.ascontiguousarray(pixels)


def scale_bar_overlay(viewer):
    """The viewer's scale bar: in the canvas's overlays in newer napari, the
    viewer's own attribute in older napari."""
    overlays = getattr(getattr(viewer, 'canvas', None), 'overlays', None)
    return getattr(overlays, 'scale_bar', None) or viewer.scale_bar


def image_array(image):
    """The pixels of a Qt RGBA *image*, as an array of height x width x 4."""
    pointer = image.constBits()
    if hasattr(pointer, 'setsize'):  # PyQt hands a sip pointer, of no size
        pointer.setsize(image.sizeInBytes())
    pixels = np.frombuffer(pointer, np.uint8).reshape(
        image.height(), image.bytesPerLine() // 4, 4
    )
    return pixels[:, : image.width()].copy()
