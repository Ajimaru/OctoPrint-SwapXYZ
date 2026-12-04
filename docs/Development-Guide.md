# Development Guide

How SwapXYZ is built and how to work on it. Function-level documentation generated from
the docstrings is on the [Code Reference][code-reference] page.

## Setup

```bash
git clone https://github.com/Ajimaru/OctoPrint-SwapXYZ.git
cd OctoPrint-SwapXYZ
python -m venv .venv && source .venv/bin/activate
python -m pip install "OctoPrint==1.11.8"
python -m pip install -r requirements-dev.txt
python -m pip install --no-build-isolation -e .   # setup.py needs OctoPrint's setuptools
pre-commit install

python -m pytest
pre-commit run --all-files
```

CI runs the tests on OctoPrint 1.x and 2.x with every supported Python version (3.9–3.15).

## Project layout

| Path                                            | Responsibility                                                     |
| ----------------------------------------------- | ------------------------------------------------------------------ |
| `octoprint_swapxyz/__init__.py`                 | The whole plugin: settings, the jog rewrite hook, version check.   |
| `octoprint_swapxyz/templates/swapxyz_settings.jinja2` | Settings dialog, bound to the core settings view model.      |
| `octoprint_swapxyz/static/img/swapxyz.svg`      | Icon shown in the settings dialog.                                 |
| `tests/`                                        | pytest suite: rewrite logic, version check, templates.            |
| `translations/`                                 | Babel template (see `translations/README.txt`).                    |

## Architecture

```mermaid
sequenceDiagram
    participant UI as Control tab
    participant OP as OctoPrint
    participant P as SwapXYZ (queuing hook)
    participant PR as Printer
    UI->>OP: jog y=10
    OP->>P: G91 / G1 Y10 (tags: trigger:printer.jog)
    P->>P: swap axis, flip sign if reversed
    P-->>OP: (G1 X10,)
    OP->>PR: G1 X10
```

- `rewrite_jog` is registered for `octoprint.comm.protocol.gcode.queuing`. It returns early
  for every command without the `trigger:printer.jog` tag, so only jog buttons are changed.
- `reverse_axis` flips the sign of one axis when `reverse.<axis>` is set.
- The class implements `AssetPlugin` although it ships no JS or CSS: OctoPrint only
  registers the static route the settings icon needs for asset plugins.
- `__plugin_check__` refuses to load on OctoPrint older than 1.11.8. The minimum is checked
  there instead of as a pip requirement, which could upgrade the host's OctoPrint.

## Translations

The settings template uses `_()` for its strings. `translations/README.txt` has the pybabel
commands to extract the template and create or update catalogs.

## Releases

The version lives in `setup.py`. Pushing a tag that matches it runs `release.yaml`, which
builds wheel, sdist and the plugin zip and creates a draft release; publish it by hand. Tags
with `a`, `b`, `rc` or `dev` become pre-releases.

## Documentation and wiki sync

`docs/` is the source of this wiki: every `docs/*.md` file is a wiki page and the filename is
the page name. The `wiki-sync` workflow copies them to the wiki on every push to the release
or the development branch that touches the docs, the screenshots or the code, and regenerates
the [Code Reference][code-reference] from the docstrings. Edits made directly in the wiki are
overwritten by the next sync; change the file under `docs/` instead, and link another page as
`Page.md`: the sync turns that into a wiki link. `Home`, `_Sidebar` and `_Footer` live only
in the wiki. Preview the generated pages locally with:

```bash
python .github/scripts/build_wiki.py /tmp/wiki-preview
```

[code-reference]: https://github.com/Ajimaru/OctoPrint-SwapXYZ/wiki/Code-Reference
