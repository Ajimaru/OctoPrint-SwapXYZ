# Development Guide

How Swap-XYZ is built and how to work on it. Function-level documentation generated from
the docstrings is on the [Code Reference][code-reference] page.

## Setup

```bash
git clone https://github.com/Ajimaru/OctoPrint-SwapXYZ.git
cd OctoPrint-SwapXYZ
python -m venv .venv && source .venv/bin/activate
python -m pip install "OctoPrint>=1.11"
python -m pip install -r requirements-dev.txt
python -m pip install --no-build-isolation -e .   # setup.py needs OctoPrint's setuptools
pre-commit install

python -m pytest
pre-commit run --all-files
```

`pre-commit run --all-files` reports `don't commit to branch` as **Failed** while `main`,
`master`, `dev` or `testing` is checked out: the `no-commit-to-branch` hook blocks direct
commits to those branches on purpose. Work on a feature branch, or skip that hook for a
one-off check: `SKIP=no-commit-to-branch pre-commit run --all-files`.

Python lines are limited to 90 characters, comments, docstrings and strings included
(`ruff.toml`, `.flake8` and `.editorconfig` agree). The `ruff-check` hook and CI reject
longer lines, and `ruff format` does not wrap comments or strings, so break those by hand:
long strings by implicit concatenation, long dict values in parentheses. `# noqa: E501` is
only for what cannot be broken, such as URLs, long regexes or hex test data.

Every module, public class, function and method needs a docstring, and every named
JavaScript function, class and method a JSDoc block: they are what the
[Code Reference][code-reference] shows. The `check-code-docs` hook and CI reject code
without them; anonymous callbacks passed as object properties (`success:`, `read:`, ...)
are exempt. Check the whole plugin with `python .github/scripts/check_code_docs.py`.

CI runs the tests on OctoPrint 1.x and 2.x with every supported Python version (3.9–3.15).

## Project layout

| Path                                            | Responsibility                                                     |
| ----------------------------------------------- | ------------------------------------------------------------------ |
| `octoprint_swapxyz/__init__.py`                 | The whole plugin: settings, the jog wrapper, version check.        |
| `octoprint_swapxyz/templates/swapxyz_settings.jinja2` | Settings dialog, bound to the core settings view model.      |
| `octoprint_swapxyz/static/img/swapxyz.svg`      | Icon shown in the settings dialog.                                 |
| `tests/`                                        | pytest suite: jog transform and wrapper, version check, templates. |
| `translations/`                                 | Babel template (see `translations/README.txt`).                    |

## Architecture

```mermaid
sequenceDiagram
    participant UI as Control tab / API
    participant P as Swap-XYZ (wrapped printer.jog)
    participant OP as OctoPrint printer
    participant C as Connection (serial, Moonraker, Bambu, ...)
    UI->>P: jog {y: 10}
    P->>P: swap axis, flip sign if reversed
    P->>OP: jog {x: 10}
    OP->>C: jog {x: 10}
    C->>C: builds its own G-code, e.g. G91 / G0 X10
```

- `on_startup` calls `wrap_printer_jog`, which replaces `jog` on the injected printer
  instance with a wrapper (once). Every caller of `printer.jog` goes through it: the jog
  buttons via the REST API, API clients and other plugins.
- `transform_jog` maps the `{axis: distance}` dict: X and Y are swapped when `swap` is on,
  and the distance of a reversed axis (`reverse.<axis>`, after swapping) is negated for
  relative jogs. It reads the settings on every call, so changes apply to the next jog.
- The connection builds the G-code afterwards. This is why the plugin works with the OctoPrint
  2.0 connectors as well: they send their G-code straight to the printer and never run
  OctoPrint's G-code hooks, which earlier versions of the plugin relied on.
- The class implements `AssetPlugin` although it ships no JS or CSS: OctoPrint only
  registers the static route the settings icon needs for asset plugins.
- `__plugin_check__` refuses to load on OctoPrint older than 1.11.8. The minimum is checked
  there instead of as a pip requirement, which could upgrade the host's OctoPrint.

## Translations

English and German are included; the interface follows OctoPrint's language setting.

- Templates mark text with `{{ _("…") }}`, the JavaScript with `gettext()`. Sentences with
  values use placeholders, `_.sprintf(gettext("… %(name)s …"), {name: …})`, never concatenated
  pieces. In templates a literal `%` is written `%%`.
- `gettext` only exists once OctoPrint has started: call it inside functions or getters, never
  while a script loads.
- Strings OctoPrint itself translates (Save, Cancel, …) take OctoPrint's German wording. All
  catalogs are merged at runtime, so a different translation would also change OctoPrint's own
  interface.
- The catalogs are `translations/messages.pot` and
  `translations/<locale>/LC_MESSAGES/messages.po` with its compiled `.mo`. Both files are copied
  to `octoprint_swapxyz/translations/`: templates read the `.mo`, the JavaScript strings come
  from the `.po`. `translations/README.txt` has the pybabel commands.
- The Translations job of the CI workflow fails when `messages.pot` or a catalog no longer
  matches the sources.

## Releases

The version lives in `setup.py`. Pushing a tag that matches it runs `release.yaml`, which
builds wheel, sdist and the plugin zip and creates a draft release; publish it by hand. Tags
with `a`, `b`, `rc` or `dev` become pre-releases.

## Documentation and wiki sync

`docs/` is the source of this wiki: every `docs/*.md` file is a wiki page and the filename is
the page name. The `wiki-sync` workflow copies them to the wiki on every push to the release
or the development branch that touches the docs, the screenshots or the code, and regenerates
the [Code Reference][code-reference] from the docstrings and JSDoc comments,
leaving out the `test/` and `tests/` folders. Edits made directly in the wiki are
overwritten by the next sync; change the file under `docs/` instead, and link another page as
`Page.md`: the sync turns that into a wiki link. `Home`, `_Sidebar` and `_Footer` live only
in the wiki. Preview the generated pages locally with:

```bash
python .github/scripts/build_wiki.py /tmp/wiki-preview
```

[code-reference]: https://github.com/Ajimaru/OctoPrint-SwapXYZ/wiki/Code-Reference
