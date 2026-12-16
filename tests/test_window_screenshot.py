import numpy as np
from qtpy.QtGui import QImage
from qtpy.QtWidgets import QFileDialog, QInputDialog

from napari_window_screenshot import _command, window_screenshot
from napari_window_screenshot._screenshot import (
    canvas_widget,
    image_array,
    main_window,
    scale_bar_overlay,
)

SCALE = 2


def make_viewer(make_napari_viewer, qtbot):
    viewer = make_napari_viewer(show=True)
    image = np.zeros((64, 64), np.uint8)
    image[16:48, 16:48] = 255
    viewer.add_image(image, name='square')
    scale_bar_overlay(viewer).visible = True
    window = main_window(viewer)
    assert window is viewer.window._qt_window
    assert canvas_widget(window) is viewer.window._qt_viewer.canvas.native
    window.resize(800, 600)
    qtbot.wait(200)
    return viewer


def test_window_screenshot(make_napari_viewer, qtbot, tmp_path):
    viewer = make_viewer(make_napari_viewer, qtbot)
    window = main_window(viewer)
    font_size = scale_bar_overlay(viewer).font_size
    path = tmp_path / 'window.png'

    pixels = window_screenshot(viewer, path, SCALE)

    # the whole window, at the scale asked, larger than on screen
    assert pixels.shape == (window.height() * SCALE, window.width() * SCALE, 4)
    saved = image_array(
        QImage(str(path)).convertToFormat(QImage.Format_RGBA8888)
    )
    assert np.array_equal(saved, pixels)
    # the panels are drawn, not left empty: more than a few colours
    panels = pixels[:, : pixels.shape[1] // 10, :3].reshape(-1, 3)
    assert len(np.unique(panels, axis=0)) > 10
    # the canvas is in its place: the white square in the middle of it
    canvas = canvas_widget(window)
    corner = canvas.mapTo(window, canvas.rect().topLeft())
    middle_y = (corner.y() + canvas.height() // 2) * SCALE
    middle_x = (corner.x() + canvas.width() // 2) * SCALE
    assert pixels[middle_y, middle_x, :3].min() == 255
    # the scale bar's font size is as it was
    assert scale_bar_overlay(viewer).font_size == font_size


def test_save_window_screenshot(
    make_napari_viewer, qtbot, tmp_path, monkeypatch
):
    viewer = make_viewer(make_napari_viewer, qtbot)
    window = main_window(viewer)
    answers = {'scale': (SCALE, True), 'path': str(tmp_path / 'window')}
    monkeypatch.setattr(
        QInputDialog, 'getDouble', lambda *args: answers['scale']
    )
    monkeypatch.setattr(
        QFileDialog,
        'getSaveFileName',
        lambda *args: (answers['path'], 'PNG image (*.png)'),
    )
    monkeypatch.setattr(_command, 'last_choice', dict(_command.last_choice))

    # from the File menu, as napari runs it
    from napari._app_model import get_app_model

    app = get_app_model()
    assert 'napari-window-screenshot.save' in [
        item.command.id
        for item in app.menus.get_menu('napari/file/io_utilities')
        if hasattr(item, 'command')
    ]
    app.commands.execute_command('napari-window-screenshot.save').result()

    path = tmp_path / 'window.png'
    image = QImage(str(path))
    assert (image.width(), image.height()) == (
        window.width() * SCALE,
        window.height() * SCALE,
    )
    assert str(path) in viewer.status
    # offered again next time
    assert _command.last_choice == {'scale': SCALE, 'path': str(path)}

    # cancelled: nothing saved
    answers['scale'] = (SCALE, False)
    assert _command.save_window_screenshot(viewer) is None
    answers['scale'] = (SCALE, True)
    answers['path'] = ''
    assert _command.save_window_screenshot(viewer) is None
    assert [file.name for file in tmp_path.iterdir()] == ['window.png']
