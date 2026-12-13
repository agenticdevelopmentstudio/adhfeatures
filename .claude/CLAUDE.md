# adhfeatures

Project-specific Claude instructions.

## Development types

- python
- typescript

## Layout

See [AGENTS.md](../AGENTS.md) for the full orientation.

| Path | Holds |
|---|---|
| `packages/web/` | pnpm workspace: `packages/web/packages/` holds `billing` (`@adh-features/billing`), `products`, `site-homes` and `shipr`; each peers on `@adh-sdk/*` and `@adh-integrations/pane`, which the workspace `link:`s from the two submodules |
| `tools/` | `family_web.py`, with its `*_test.py` beside it |
| `cookbook/` | format-3 cookbook project (`cookbook/cookbook.json`), `rdid: adhfeatures`; depends on adhsdk's and adhintegrations' cookbooks |
| `external/adhsdk`, `external/adhintegrations` | submodules, read-only here |
| `android/`, `windows/` | platform slots, no code yet |

The repo root has no `package.json`. Each platform folder is its own build root.
Tiers are declared in `.abstractr.json` (`abstractr map`).

## Build / run

```bash
git submodule update --init external/adhsdk external/adhintegrations   # never --recursive
python3 tools/family_web.py                           # one adhsdk copy, builds both submodules' web workspaces
cd packages/web && pnpm install && pnpm build         # web workspace (after family_web.py)
```

Never run `git submodule update --recursive`: adhintegrations pins its own
`external/adhsdk`, and `family_web.py` replaces that empty nested directory with
a symlink to `../../adhsdk`, so the whole family builds against the one adhsdk
at `external/adhsdk`. `family_web.py` then installs and builds adhsdk's
`@adh-sdk/*` web packages and adhintegrations' `hub-api` and `pane` (their
`dist/` is what the feature packages' `link:` devDependencies resolve to), and
checks the single copy by realpath. It writes only the git-ignored
`node_modules/` and `dist/` inside the submodules, that one symlink, and
`fetch.recurseSubmodules = false` in adhintegrations' local git config (so a
plain `git fetch` there does not fail on the symlink; undo it with
`git -C external/adhintegrations config --unset fetch.recurseSubmodules`, and the
script puts back what it replaced when it finds a real checkout at the nested
path again). Its stdout is one JSON object (`"ok"`, `"single_copy"`,
`"fetch_recurse"`, the steps) and it exits 2 when a submodule is missing or the
nested path is a real checkout. Re-run it
after either submodule pointer moves. Scripts are Python, never shell. Recipes,
`cookbook/cookbook.json` and `cookbook/index.json` change only through the
`cookbook-project` CLI.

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
