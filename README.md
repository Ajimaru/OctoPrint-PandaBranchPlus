<!-- markdownlint-disable MD033 MD041 -->
<p align="center">
  <img src="assets/img/pandabranchplus.svg" alt="OctoPrint‑PandaBranchPlus icon" width="96" />
</p>
<h1 align="center">OctoPrint‑PandaBranchPlus</h1>
<!-- markdownlint-enable MD033 MD041 -->

[![License](https://img.shields.io/github/license/Ajimaru/OctoPrint-PandaBranchPlus?style=flat-square&logo=gnu&logoColor=white)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9--3.15-blue?style=flat-square&logo=python&logoColor=white)](https://www.python.org)
[![OctoPrint](https://img.shields.io/badge/OctoPrint-1.10.0%2B-blue?style=flat-square&logo=octoprint&logoColor=white)](https://octoprint.org)
[![Release](https://img.shields.io/github/v/release/Ajimaru/OctoPrint-PandaBranchPlus?sort=semver&style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/releases/latest)
[![Pre-release](https://img.shields.io/github/v/release/Ajimaru/OctoPrint-PandaBranchPlus?include_prereleases&sort=semver&label=pre-release&style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/releases)
[![Downloads](https://img.shields.io/github/downloads/Ajimaru/OctoPrint-PandaBranchPlus/total?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/releases)
[![Made with Love](https://img.shields.io/badge/made_with-%E2%9D%A4%EF%B8%8F-ff69b4?style=flat-square)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus)

**Automates the 10 power channels of the BIQU Panda Branch Plus from inside OctoPrint.**\
**Each channel follows the printer state, a temperature or your manual switch.**

<!-- markdownlint-disable MD033 -->
<p align="center">
  <img src="assets/img/channels.png" width="480" alt="Channel cards with type badge, live state and state matrix">
  <br>
  <em>Channel tab – name each output and decide what it does in every printer state</em>
</p>

<br>

<p align="center">
  <img src="assets/img/sidebar.png" width="300" alt="Sidebar panel with one chip per channel">
  <br>
  <em>Sidebar – red is on, green is off, yellow is unknown</em>
</p>

<!-- markdownlint-enable MD033 -->

## Highlights

- 🔌 **10 switchable channels** – five Type-C and five MX3.0 24V outputs in one tab
- 🤖 **State automation** – on, off or ignore for idle, preparing, printing, paused and error
- 🌡️ **Temperature rules** – switch above a bed, tool or chamber threshold, with hysteresis
- 🎛️ **Manual override** – switch any channel by hand; 24V channels ask first
- 🛟 **Fail-safe** – defined state per channel when OctoPrint shuts down
- ⚡ **Live state** – changes from any source show up instantly in tab and sidebar

## About this project

> [!NOTE]
> I built this plugin for my own printer setup with the help
> of AI, and if it helps others, even better. I have tested it to the best of my
> knowledge and ability; every change runs through an automated test suite, CI and security
> scanning (CodeQL, secret scanning). Disclosed here per the OctoPrint plugin
> guidelines. Issues and discussions are welcome.

## Installation

In OctoPrint, open **Settings → Plugin Manager → Get More…**, paste this URL
under **… from URL**, click **Install** and restart OctoPrint:

```text
https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/releases/latest/download/OctoPrint-PandaBranchPlus-latest.zip
```

The link always installs the newest stable release; updates then arrive through
OctoPrint's Software Update. Pre-releases and older versions are on the
[releases page](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/releases).

## Documentation

Configuration, usage and development notes live in the **[wiki](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/wiki)**:

- [Configuration](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/wiki/Configuration) – connection, automation, safety and per-channel settings
- [User Guide](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/wiki/User-Guide) – channel tab, rules, sidebar, fail-safe and troubleshooting
- [Development Guide](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/wiki/Development-Guide) – architecture, Panda protocol, HTTP API and code reference

## Code of Conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md).

## License

AGPL-3.0-or-later – see [LICENSE](LICENSE).

## Support

- 🐛 [Issues](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/issues) – bug reports and feature requests
- 💬 [Discussions](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/discussions) – questions, ideas and show-and-tell

## 100% Badge Coverage

Every status and quality badge of this project, grouped by topic.

<!-- markdownlint-disable MD033 -->
<details>
<summary>Show all badges</summary>

### 🏗️ Build & Test

[![CI](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-PandaBranchPlus/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/actions/workflows/ci.yml?query=branch%3Amain)
[![CodeQL](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-PandaBranchPlus/codeql.yml?branch=main&style=flat-square&label=CodeQL&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/actions/workflows/codeql.yml?query=branch%3Amain)
[![Release](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-PandaBranchPlus/release.yaml?style=flat-square&label=release&logo=githubactions&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/actions/workflows/release.yaml)
[![Wiki sync](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-PandaBranchPlus/wiki-sync.yml?branch=main&style=flat-square&label=wiki&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/actions/workflows/wiki-sync.yml?query=branch%3Amain)

### 🧪 Code Quality

[![Code style: Ruff](https://img.shields.io/badge/code%20style-ruff-261230?style=flat-square&logo=ruff&logoColor=D7FF64)](https://github.com/astral-sh/ruff)
[![Imports: isort](https://img.shields.io/badge/%20imports-isort-%231674b1?style=flat-square&labelColor=ef8336&logo=python&logoColor=white)](https://pycqa.github.io/isort/)
[![Code style: prettier](https://img.shields.io/badge/code_style-prettier-ff69b4?style=flat-square&logo=prettier&logoColor=white)](https://github.com/prettier/prettier)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?style=flat-square&logo=pre-commit&logoColor=white)](https://pre-commit.com/)
[![Codacy](https://img.shields.io/codacy/grade/2f5257fd53b041588822c32d49aee3a9/main?style=flat-square&logo=codacy&logoColor=white)](https://app.codacy.com/gh/Ajimaru/OctoPrint-PandaBranchPlus/dashboard?branch=main)
[![Coverage](https://img.shields.io/codecov/c/github/Ajimaru/OctoPrint-PandaBranchPlus/main?style=flat-square&logo=codecov&logoColor=white)](https://app.codecov.io/gh/Ajimaru/OctoPrint-PandaBranchPlus/tree/main)

### 🔄 Release

[![Versioning: PEP 440](https://img.shields.io/badge/versioning-PEP%20440-blue?style=flat-square&logo=python&logoColor=white)](https://peps.python.org/pep-0440/)
[![Release date](https://img.shields.io/github/release-date/Ajimaru/OctoPrint-PandaBranchPlus?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/releases)
[![Maintenance](https://img.shields.io/maintenance/yes/2026?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/graphs/commit-activity)

### 📊 Activity

[![Open issues](https://img.shields.io/github/issues/Ajimaru/OctoPrint-PandaBranchPlus?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/issues?q=is%3Aissue%20state%3Aopen)
[![Closed issues](https://img.shields.io/github/issues-closed-raw/Ajimaru/OctoPrint-PandaBranchPlus?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/issues?q=is%3Aissue%20state%3Aclosed)
[![Open PRs](https://img.shields.io/github/issues-pr/Ajimaru/OctoPrint-PandaBranchPlus?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/pulls?q=is%3Apr%20is%3Aopen)
[![Closed PRs](https://img.shields.io/github/issues-pr-closed/Ajimaru/OctoPrint-PandaBranchPlus?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/pulls?q=is%3Apr%20is%3Aclosed)
[![Last commit](https://img.shields.io/github/last-commit/Ajimaru/OctoPrint-PandaBranchPlus/main?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/commits/main)
[![Commit activity](https://img.shields.io/github/commit-activity/y/Ajimaru/OctoPrint-PandaBranchPlus?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/graphs/commit-activity)
[![Contributors](https://img.shields.io/github/contributors/Ajimaru/OctoPrint-PandaBranchPlus?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/graphs/contributors)

### 🧾 Metadata

![Code size](https://img.shields.io/github/languages/code-size/Ajimaru/OctoPrint-PandaBranchPlus?style=flat-square&logo=github&logoColor=white)
[![Security policy](https://img.shields.io/badge/security-policy-blue?style=flat-square&logo=github&logoColor=white)](SECURITY.md)
![Languages](https://img.shields.io/github/languages/count/Ajimaru/OctoPrint-PandaBranchPlus?style=flat-square&logo=github&logoColor=white)
![Top language](https://img.shields.io/github/languages/top/Ajimaru/OctoPrint-PandaBranchPlus?style=flat-square&logo=github&logoColor=white)

</details>
<!-- markdownlint-enable MD033 -->

---

![Stars](https://img.shields.io/github/stars/Ajimaru/OctoPrint-PandaBranchPlus?style=social&logo=github)
![Forks](https://img.shields.io/github/forks/Ajimaru/OctoPrint-PandaBranchPlus?style=social&logo=github)
![Watchers](https://img.shields.io/github/watchers/Ajimaru/OctoPrint-PandaBranchPlus?style=social&logo=github)

**Like this plugin?** ⭐ Star the repo and share it with the OctoPrint community!
