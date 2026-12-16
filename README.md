# napari-window-screenshot

[![License MIT](https://img.shields.io/pypi/l/napari-window-screenshot.svg?color=green)](https://github.com/NL-BioImaging/napari-window-screenshot/raw/main/LICENSE)
[![PyPI](https://img.shields.io/pypi/v/napari-window-screenshot.svg?color=green)](https://pypi.org/project/napari-window-screenshot)
[![Python Version](https://img.shields.io/pypi/pyversions/napari-window-screenshot.svg?color=green)](https://python.org)
[![tests](https://github.com/NL-BioImaging/napari-window-screenshot/workflows/tests/badge.svg)](https://github.com/NL-BioImaging/napari-window-screenshot/actions)
[![codecov](https://codecov.io/gh/NL-BioImaging/napari-window-screenshot/branch/main/graph/badge.svg)](https://codecov.io/gh/NL-BioImaging/napari-window-screenshot)
[![napari hub](https://img.shields.io/endpoint?url=https://api.napari-hub.org/shields/napari-window-screenshot)](https://napari-hub.org/plugins/napari-window-screenshot)
[![npe2](https://img.shields.io/badge/plugin-npe2-blue?link=https://napari.org/stable/plugins/index.html)](https://napari.org/stable/plugins/index.html)
[![Copier](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-purple.json)](https://github.com/copier-org/copier)

Save the whole napari window, its panels included, at a higher resolution than the screen's: for slides, posters
and figures that show napari as it is used.

napari's own screenshot renders only the canvas at a higher resolution; with the panels it grabs the window at its
size on screen, and the operating system keeps a window within the desktop. This plugin has Qt draw the panels at a
higher pixel ratio, which needs no larger window, and napari render the canvas at the same scale into its place. A
1920 x 1032 window at scale 3 gives a 5760 x 3096 image, with sharp text, icons and scale bar.

----------------------------------

This [napari] plugin was generated with [copier] using the [napari-plugin-template] (v2.3.0).

<!--
Don't miss the full getting started guide to set up your new package:
https://github.com/napari/napari-plugin-template#getting-started

and review the napari docs for plugin developers:
https://napari.org/stable/plugins/index.html
-->

## Installation

You can install `napari-window-screenshot` via [pip]:

```bash
pip install napari-window-screenshot
```

If napari is not already installed, you can install `napari-window-screenshot` with napari and Qt via:

```bash
pip install "napari-window-screenshot[all]"
```


To install latest development version:

```bash
pip install git+https://github.com/NL-BioImaging/napari-window-screenshot.git
```



## Usage

Choose *File > IO Utilities > Save window screenshot...*, give the scale (3 by default: three times the size on
screen, in each direction) and the PNG file to save to. The dialogs close before the window is captured, so neither
is in the picture. Where it was saved, and its size, are shown in the status bar.

The canvas shows the resolution level napari has loaded for the current view, so zoom in to where you want detail
first. napari's canvas renders at most about 16384 pixels per side.

From Python, or napari's console:

```python
from napari_window_screenshot import window_screenshot

pixels = window_screenshot(viewer, 'window.png', scale=3)  # also returns the RGBA pixels
```

## Contributing

Contributions are very welcome. Tests can be run with [tox], please ensure
the coverage at least stays the same before you submit a pull request.

## License

Distributed under the terms of the [MIT] license,
"napari-window-screenshot" is free and open source software

## Issues

If you encounter any problems, please [file an issue] along with a detailed description.

[napari]: https://github.com/napari/napari
[copier]: https://copier.readthedocs.io/en/stable/
[MIT]: http://opensource.org/licenses/MIT
[BSD-3]: http://opensource.org/licenses/BSD-3-Clause
[GNU GPL v3.0]: http://www.gnu.org/licenses/gpl-3.0.txt
[GNU LGPL v3.0]: http://www.gnu.org/licenses/lgpl-3.0.txt
[Apache Software License 2.0]: http://www.apache.org/licenses/LICENSE-2.0
[Mozilla Public License 2.0]: https://www.mozilla.org/media/MPL/2.0/index.txt
[napari-plugin-template]: https://github.com/napari/napari-plugin-template

[file an issue]: https://github.com/NL-BioImaging/napari-window-screenshot/issues

[tox]: https://tox.readthedocs.io/en/latest/
[pip]: https://pypi.org/project/pip/
[PyPI]: https://pypi.org/
