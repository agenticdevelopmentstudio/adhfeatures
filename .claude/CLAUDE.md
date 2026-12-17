# adhfeatures

Project-specific Claude instructions.

## Development types

- python
- typescript

## Layout, build and conventions

[AGENTS.md](../AGENTS.md) owns them: the layout, the build entry points
(`tools/family_web.py`, then `pnpm install && pnpm build` in `packages/web/`),
what is generated and the conventions. Never run
`git submodule update --recursive`. Tiers are declared in `.abstractr.json`
(`abstractr map`).

<!-- versionr:begin -->
## Versioning (versionr) — MANDATORY

This repo is versioned by **versionr** (`/versionr`). Versions are `major.minor.revision`.

- **A branch bumps once, as its last commit, when it merges.** `proj wt merge` runs
  `versionr bump --branch --commit` for you; never bump a version by hand while you work,
  and never bump per commit. A branch that already bumped a product is left alone.
- **A release bumps the minor** (zeroing revision): `versionr release --product NAME`.
- **Major bumps only when the user explicitly asks** (zeroing minor and revision):
  `versionr bump major --product NAME --user-requested-major`.
- **Every CLI answers `--version`** with its product's version; `versionr check` verifies.
- Products and where each keeps its version: `.versionr.json` (`versionr show`).
<!-- versionr:end -->
