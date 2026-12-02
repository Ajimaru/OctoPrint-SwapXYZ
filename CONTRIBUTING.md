# Contributing

## Development setup

```bash
python -m pip install "OctoPrint==1.11.8"
python -m pip install -r requirements-dev.txt
python -m pip install --no-build-isolation -e .
pre-commit install
```

The `--no-build-isolation` flag is required: the plugin builds with
`octoprint_setuptools`, which comes from OctoPrint and is therefore missing in
pip's isolated build environment.

## Tests

```bash
python -m pytest
```

The tests use a fake settings object, so no running OctoPrint instance is
required. OctoPrint itself only has to be importable.

## Code style

- The pre-commit hooks (isort, ruff, djlint, prettier, codespell) format and
  check the code on every commit; CI runs the same hooks. They also scan staged
  changes for secrets (gitleaks) and refuse commits made directly on `main`,
  `dev`, `master` or `testing`.
- Keep the gcode rewriting in `octoprint_swapxyz/__init__.py`.
- Support Python 3.9 to 3.15, the range OctoPrint 1.11 and 2.x run on; no new
  runtime dependencies without a good reason.

## Translations

```bash
pybabel extract -F babel.cfg -o translations/messages.pot .
pybabel compile -d octoprint_swapxyz/translations
```

## Pull requests

- One topic per pull request.
- Add an entry to `CHANGELOG.md`.
- CI (tests, lint, CodeQL) has to pass.
