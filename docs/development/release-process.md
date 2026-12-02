# Release process

## Versioning

The single version source is `version` in `pyproject.toml`; bump it there by
hand. The plugin's `__plugin_version__` is read back from the installed
package metadata (`0.0.0+unknown` when the package is not installed).

Dev builds carry a `devN` suffix.

## Flow

1. Develop on `dev` (PRs land there).
2. Bump the version, update `CHANGELOG.md`.
3. Fast-forward `main` to the release state (rebase-only repo — no merge
   commits).
4. Tag the release; the `release.yaml` workflow builds wheel, sdist and the
   plugin zip (`OctoPrint-PandaBranchPlus-<version>.zip` and
   `OctoPrint-PandaBranchPlus-latest.zip`) and attaches them to a **draft**
   release, with notes grouped by the categories in `.github/release.yml`.
5. Review the draft and publish it by hand.

## Update channel for users

Installed plugins update through OctoPrint's Software Update plugin — the
plugin registers a `github_release` check against
`Ajimaru/OctoPrint-PandaBranchPlus`, installing
`https://github.com/Ajimaru/OctoPrint-PandaBranchPlus/archive/{target_version}.zip`.
