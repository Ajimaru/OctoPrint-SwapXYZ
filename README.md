<!-- markdownlint-disable MD033 MD041 -->
<p align="center">
  <img src="assets/img/swapxyz.svg" alt="OctoPrint‑SwapXYZ icon" width="96" />
</p>
<h1 align="center">OctoPrint‑SwapXYZ</h1>
<!-- markdownlint-enable MD033 MD041 -->

[![License](https://img.shields.io/github/license/Ajimaru/OctoPrint-SwapXYZ?style=flat-square&logo=gnu&logoColor=white)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9--3.15-blue?style=flat-square&logo=python&logoColor=white)](https://www.python.org)
[![OctoPrint](https://img.shields.io/badge/OctoPrint-1.11.8%2B-blue?style=flat-square&logo=octoprint&logoColor=white)](https://octoprint.org)
[![Release](https://img.shields.io/github/v/release/Ajimaru/OctoPrint-SwapXYZ?sort=semver&style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/releases/latest)
[![Pre-release](https://img.shields.io/github/v/release/Ajimaru/OctoPrint-SwapXYZ?include_prereleases&sort=semver&label=pre-release&style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/releases)
[![Downloads](https://img.shields.io/github/downloads/Ajimaru/OctoPrint-SwapXYZ/total?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/releases)
[![Made with Love](https://img.shields.io/badge/made_with-%E2%9D%A4%EF%B8%8F-ff69b4?style=flat-square)](https://github.com/Ajimaru/OctoPrint-SwapXYZ)

**Swaps the X and Y jog buttons and reverses the direction of any axis in OctoPrint.**\
**Only jog commands are changed; prints and terminal commands stay untouched.**

<!-- markdownlint-disable MD033 -->
<p align="center">
  <img src="assets/img/settings.png" width="640" alt="Swap-XYZ settings">
  <br>
  <em>Settings – swap X and Y, reverse X, Y or Z</em>
</p>

<!-- markdownlint-enable MD033 -->

## Highlights

- 🔀 **Swap X and Y** – the X jog buttons drive Y and the other way round
- ↕️ **Reverse any axis** – flip X, Y or Z, e.g. for printers whose bed moves on Z
- 🎯 **Jog buttons only** – print files, terminal and other plugins are never changed
- 🧩 **No setup** – four checkboxes, effective on the next jog after saving

## Compatibility

Swap and reverse act on the jog itself, before the connection builds its G-code, so they work
with every connection type:

| Connection | OctoPrint 1.11.8+ | OctoPrint 2.x |
| --- | :---: | :---: |
| Serial / USB: Marlin (Prusa included), RepRapFirmware, … | ✅ | ✅ |
| Klipper through its virtual serial port (`/tmp/printer`) | ✅ | ✅ |
| Klipper through the Moonraker Connector | – | ✅ |
| Bambu Lab through the Bambu Connector | – | ✅ |
| Any other OctoPrint 2.0 connector | – | ✅ |

Details in the [User Guide](https://github.com/Ajimaru/OctoPrint-SwapXYZ/wiki/User-Guide#where-it-works).

## About this fork

Forked from [SwapXY](https://gitlab.com/wolframmfg/octoprint-swapxy) by **Wolfram Manufacturing**.

> [!NOTE]
> I maintain this fork for my own printer setup with the help of
> AI, and if it helps others, even better. I have tested my changes to the best of my
> knowledge and ability; every change runs through an automated test suite, CI and security scanning
> (CodeQL, secret scanning). Disclosed here per the OctoPrint plugin guidelines. Issues
> and discussions are welcome.

## Installation

In OctoPrint, open **Settings → Plugin Manager → Get More…**, paste this URL
under **… from URL**, click **Install** and restart OctoPrint:

```text
https://github.com/Ajimaru/OctoPrint-SwapXYZ/releases/latest/download/OctoPrint-SwapXYZ-latest.zip
```

The link always installs the newest stable release; updates then arrive through
OctoPrint's Software Update. Pre-releases and older versions are on the
[releases page](https://github.com/Ajimaru/OctoPrint-SwapXYZ/releases).

## Documentation

Configuration, usage and development notes live in the **[wiki](https://github.com/Ajimaru/OctoPrint-SwapXYZ/wiki)**:

- [Configuration](https://github.com/Ajimaru/OctoPrint-SwapXYZ/wiki/Configuration) – the swap and reverse options
- [User Guide](https://github.com/Ajimaru/OctoPrint-SwapXYZ/wiki/User-Guide) – what happens to a jog command and which connections are supported
- [Development Guide](https://github.com/Ajimaru/OctoPrint-SwapXYZ/wiki/Development-Guide) – setup, architecture and code reference

## Code of Conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md).

## License

GPL-3.0, like the original project – see [LICENSE](LICENSE).

## Support

- 🐛 [Issues](https://github.com/Ajimaru/OctoPrint-SwapXYZ/issues) – bug reports and feature requests
- 💬 [Discussions](https://github.com/Ajimaru/OctoPrint-SwapXYZ/discussions) – questions, ideas and show-and-tell

## 100% Badge Coverage

Every status and quality badge of this project, grouped by topic.

<!-- markdownlint-disable MD033 -->
<details>
<summary>Show all badges</summary>

### 🏗️ Build & Test

[![CI](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-SwapXYZ/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/actions/workflows/ci.yml?query=branch%3Amain)
[![CodeQL](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-SwapXYZ/codeql.yml?branch=main&style=flat-square&label=CodeQL&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/actions/workflows/codeql.yml?query=branch%3Amain)
[![Release](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-SwapXYZ/release.yaml?style=flat-square&label=release&logo=githubactions&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/actions/workflows/release.yaml)
[![Wiki sync](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-SwapXYZ/wiki-sync.yml?branch=main&style=flat-square&label=wiki&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/actions/workflows/wiki-sync.yml?query=branch%3Amain)

### 🧪 Code Quality

[![Code style: Ruff](https://img.shields.io/badge/code%20style-ruff-261230?style=flat-square&logo=ruff&logoColor=D7FF64)](https://github.com/astral-sh/ruff)
[![Imports: isort](https://img.shields.io/badge/%20imports-isort-%231674b1?style=flat-square&labelColor=ef8336&logo=python&logoColor=white)](https://pycqa.github.io/isort/)
[![Code style: prettier](https://img.shields.io/badge/code_style-prettier-ff69b4?style=flat-square&logo=prettier&logoColor=white)](https://github.com/prettier/prettier)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?style=flat-square&logo=pre-commit&logoColor=white)](https://pre-commit.com/)
[![Codacy](https://img.shields.io/codacy/grade/604e8ba0d03749cf9b1a44fbe13233c6/main?style=flat-square&logo=codacy&logoColor=white)](https://app.codacy.com/gh/Ajimaru/OctoPrint-SwapXYZ/dashboard?branch=main)
[![Coverage](https://img.shields.io/codecov/c/github/Ajimaru/OctoPrint-SwapXYZ/main?style=flat-square&logo=codecov&logoColor=white)](https://app.codecov.io/gh/Ajimaru/OctoPrint-SwapXYZ/tree/main)

### 🔄 Release

[![Versioning: PEP 440](https://img.shields.io/badge/versioning-PEP%20440-blue?style=flat-square&logo=python&logoColor=white)](https://peps.python.org/pep-0440/)
[![Release date](https://img.shields.io/github/release-date/Ajimaru/OctoPrint-SwapXYZ?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/releases)
[![Maintenance](https://img.shields.io/maintenance/yes/2026?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/graphs/commit-activity)

### 📊 Activity

[![Open issues](https://img.shields.io/github/issues/Ajimaru/OctoPrint-SwapXYZ?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/issues?q=is%3Aissue%20state%3Aopen)
[![Closed issues](https://img.shields.io/github/issues-closed-raw/Ajimaru/OctoPrint-SwapXYZ?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/issues?q=is%3Aissue%20state%3Aclosed)
[![Open PRs](https://img.shields.io/github/issues-pr/Ajimaru/OctoPrint-SwapXYZ?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/pulls?q=is%3Apr%20is%3Aopen)
[![Closed PRs](https://img.shields.io/github/issues-pr-closed/Ajimaru/OctoPrint-SwapXYZ?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/pulls?q=is%3Apr%20is%3Aclosed)
[![Last commit](https://img.shields.io/github/last-commit/Ajimaru/OctoPrint-SwapXYZ/main?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/commits/main)
[![Commit activity](https://img.shields.io/github/commit-activity/y/Ajimaru/OctoPrint-SwapXYZ?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/graphs/commit-activity)
[![Contributors](https://img.shields.io/github/contributors/Ajimaru/OctoPrint-SwapXYZ?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-SwapXYZ/graphs/contributors)

### 🧾 Metadata

![Code size](https://img.shields.io/github/languages/code-size/Ajimaru/OctoPrint-SwapXYZ?style=flat-square&logo=github&logoColor=white)
[![Security policy](https://img.shields.io/badge/security-policy-blue?style=flat-square&logo=github&logoColor=white)](SECURITY.md)
![Languages](https://img.shields.io/github/languages/count/Ajimaru/OctoPrint-SwapXYZ?style=flat-square&logo=github&logoColor=white)
![Top language](https://img.shields.io/github/languages/top/Ajimaru/OctoPrint-SwapXYZ?style=flat-square&logo=github&logoColor=white)

</details>
<!-- markdownlint-enable MD033 -->

---

![Stars](https://img.shields.io/github/stars/Ajimaru/OctoPrint-SwapXYZ?style=social&logo=github)
![Forks](https://img.shields.io/github/forks/Ajimaru/OctoPrint-SwapXYZ?style=social&logo=github)
![Watchers](https://img.shields.io/github/watchers/Ajimaru/OctoPrint-SwapXYZ?style=social&logo=github)

**Like this plugin?** ⭐ Star the repo and share it with the OctoPrint community!
