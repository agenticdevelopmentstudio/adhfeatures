# AGENTS.md

Orientation for agents (and humans) working in this repo.

## Purpose

The features tier of the adh stack. It sits above adhsdk (the toolkit
underneath) and adhintegrations (the integrations tier). It holds the product
features that were `@adh-sdk/adh-billing`, `adh-products`, `adh-site-homes` and
`shipr`: they are now `@adh-features/billing`, `products`, `site-homes` and
`shipr`, each with the same public exports. See
adhintegrations'
[`docs/superpowers/specs/2026-12-03-three-repo-split-design.md`](https://github.com/agenticdevelopmentstudio/adhintegrations/blob/main/docs/superpowers/specs/2026-12-03-three-repo-split-design.md)
(also under `external/adhintegrations/docs/` once the submodule is checked out).
This repo has no `docs/`: the split's specs and plans live in adhintegrations.

adhsdk and adhintegrations are submodules at `external/adhsdk` and
`external/adhintegrations`, so this repo builds and tests on its own. Each
platform folder under `packages/` is the **root of its native build system**, and
its conventional manifest file lives there.

## Layout

| Platform | Folder | Manifest | Status |
|---|---|---|---|
| Apple | none yet | none | no Swift targets in v1 |
| Web (TS) | `packages/web/` | `package.json` (pnpm workspace) | active |
| Android | `android/` | none yet | slot reserved, no code |
| Windows | `windows/` | none yet | slot reserved, no code |

| Path | Holds |
|---|---|
| `packages/web/packages/{billing,products,site-homes,shipr}/` | the web feature packages; they peer on `@adh-sdk/*`, `@adh-integrations/hub-api` and `@adh-integrations/pane`, `link:`ed from the submodules (`site-homes` also peers on the other three features) |
| `packages/web/packages/{tsup,vitest}.preset.ts` | `featureTsup`, `featureVitest` and `assertFeaturePackageDir`, shared by every package config |
| `tools/` | `family_web.py` and its `family_web_test.py`; `cookbook_project_test.py` and `sharedbuilds_declaration_test.py`, which check `cookbook/cookbook.json` and `.sharedbuilds.json` |
| `.sharedbuilds.json` | tells `sharedbuilds` how to build the web workspace (`packages/web`) and which family repos it nests |
| `cookbook/` | the format 3 cookbook project (`rdid: adhfeatures`); depends on adhsdk's and adhintegrations' cookbooks |
| `external/adhsdk` | adhsdk submodule (read-only here) |
| `external/adhintegrations` | adhintegrations submodule (read-only here); its nested `external/adhsdk` stays uninitialized |

## Where to look first

- Design: adhintegrations' [`docs/superpowers/specs/`](https://github.com/agenticdevelopmentstudio/adhintegrations/tree/main/docs/superpowers/specs/)
- Implementation plans: adhintegrations' [`docs/superpowers/plans/`](https://github.com/agenticdevelopmentstudio/adhintegrations/tree/main/docs/superpowers/plans/)
- Versioning rules (versionr) →
  [`.claude/CLAUDE.md`](.claude/CLAUDE.md)
- The cookbook spec corpus (a format 3 cookbook project) → [`cookbook/`](cookbook/), indexed
  by [`cookbook/index.json`](cookbook/index.json)
- The tier map → [`.abstractr.json`](.abstractr.json) (`abstractr map`)

## Build entry points

- Submodules: `git submodule update --init external/adhsdk external/adhintegrations`.
  **Never `--recursive`.**
- Web: first `python3 tools/family_web.py`, which links adhintegrations' nested
  `external/adhsdk` to `../../adhsdk` (one copy of adhsdk), then installs and
  builds adhsdk's `@adh-sdk/*` packages and adhintegrations' `hub-api` and `pane`
  in place, and checks by realpath that the family builds against one adhsdk;
  then `cd packages/web && pnpm install && pnpm build`. Re-run
  `family_web.py` after a submodule pointer moves. Its stdout is one JSON object
  (`"ok"`, `"single_copy"`, `"fetch_recurse"`, the steps); it exits 2 when a
  submodule is missing or the nested path is a real checkout.
- Apple: none yet.

## Generated files

**Generated code is never committed.** `*.xcodeproj`, `node_modules/`, `dist/`
and `DerivedData/` are in `.gitignore`. The web output is rebuilt from the
package sources by `pnpm build`.

`family_web.py` writes only ignored `node_modules/` and `dist/` inside the
submodules, one symlink at `external/adhintegrations/external/adhsdk`, and
`fetch.recurseSubmodules = false` in adhintegrations' local git config (undo:
`git -C external/adhintegrations config --unset fetch.recurseSubmodules`; the
script undoes it itself when it finds a real checkout at the nested path again).
`ignore = dirty` on `external/adhintegrations` keeps that symlink out of this
repo's status.

## Conventions you should know

- The repo root has **no `package.json`** and no loose build configs. Tooling
  that needs one should `cd` into the relevant platform folder.
- Scripts are Python (stdlib only), never shell. Each script's tests are
  `tools/<name>_test.py` beside it.
- `external/adhsdk` and `external/adhintegrations` are read-only. Change them in
  their own repos, then bump the submodule pin.
- Recipes, `cookbook/cookbook.json` and `cookbook/index.json` change only
  through the `cookbook-project` CLI.
