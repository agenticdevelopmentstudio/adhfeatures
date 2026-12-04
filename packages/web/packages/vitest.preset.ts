import { existsSync, readFileSync } from 'node:fs'
import { join } from 'node:path'
import { defineConfig } from 'vitest/config'

// Single source of the feature-package vitest config (DRY), mirrored from
// adhintegrations' packages/web/packages/vitest.preset.ts. Self-contained so
// `pnpm --filter @adh-features/<pkg> run test` (cwd = the package) discovers
// src/**/*.test.ts(x). Reuses the workspace-root setup file (packages/web/
// vitest.setup.ts) for its ResizeObserver / localStorage / matchMedia shims (jsdom
// doesn't provide them).
//
// A per-package vitest.config.ts is one line: the default export of
// `featureVitest()`. Packages that ship no unit tests yet pass
// `{ passWithNoTests: true }` so an empty suite doesn't fail the per-package lane.
//
// `setupFiles` adds a package's OWN setup after the shared one. The root file can
// only reach dependency-free shims: it lives at the workspace root, which has no
// `@adh-*` package in scope, so anything that must reset a package's module-scope
// state has to be imported from inside the package that depends on it.

/** A module resolved into the adhsdk or adhintegrations submodule (sources or node_modules). */
export const FAMILY_SUBMODULE_PATH = /[\\/]external[\\/](adhsdk|adhintegrations)[\\/]/

/**
 * The directory `featureVitest()` runs from, checked.
 *
 * Exported so the check can be called with a directory that is NOT this
 * process's cwd (a vitest worker cannot `process.chdir()`).
 *
 * Every path below — `dir: 'src'`, the `../../vitest.setup.ts` setup file — is
 * relative to the cwd, so a run started anywhere but a feature package resolves them
 * against the wrong directory and finds no tests or the wrong setup. Fail here,
 * naming the command that starts in the right place.
 */
export function assertFeaturePackageDir(packageDir: string): string {
  if (!existsSync(join(packageDir, 'package.json'))) {
    throw new Error(
      `featureVitest: expected the cwd to be the package being tested, but ` +
        `${packageDir} has no package.json. Run this through the package's own ` +
        `\`test\` script (pnpm --filter <pkg> run test).`,
    )
  }
  return packageDir
}

/**
 * Every third-party package the feature package declares and has installed.
 *
 * Deduping `react` alone is not enough. A linked family package's own imports
 * (`@adh-sdk/ui` -> `lucide-react`, `@base-ui/react`; `@adh-sdk/resource` ->
 * `next/navigation`) resolve into the submodule's node_modules, and that copy's
 * `import 'react'` / `require('react')` finds the submodule's React even with the
 * submodule inlined below; the hooks then fail with "Cannot read properties of null
 * (reading 'useContext')". Deduping the library itself loads the package's own copy,
 * which sits beside the package's own React.
 *
 * A feature package already declares, as devDependencies, the libraries its linked
 * peers need, so its manifest is the list. `link:` / `workspace:` specs are the
 * family packages themselves, which must keep resolving to their own source. Vite
 * dedupes by resolving from the package root, so a name that is not installed there
 * is left out.
 */
export function defaultDedupe(packageDir: string): string[] {
  const manifest = JSON.parse(readFileSync(join(packageDir, 'package.json'), 'utf8')) as Record<
    string,
    Record<string, string> | undefined
  >
  const specs = {
    ...manifest.peerDependencies,
    ...manifest.devDependencies,
    ...manifest.dependencies,
  }
  const thirdParty = Object.entries(specs)
    .filter(([, spec]) => !spec.startsWith('link:') && !spec.startsWith('workspace:'))
    .map(([name]) => name)
    .filter((name) => existsSync(join(packageDir, 'node_modules', name)))
  return [...new Set(['react', 'react-dom', ...thirdParty])].sort()
}

export function featureVitest(
  opts: { passWithNoTests?: boolean; setupFiles?: string[]; dedupe?: string[] } = {},
) {
  // A per-package config is only ever loaded by that package's own `test` script, so
  // cwd IS the package; assert it rather than let a wrong cwd scan the wrong `src`.
  const packageDir = assertFeaturePackageDir(process.cwd())

  return defineConfig({
    // A `link:`ed `@adh-sdk` / `@adh-integrations` package resolves by real path into
    // a submodule, so without this it loads that submodule's own React next to the
    // package's React.
    resolve: { dedupe: opts.dedupe ?? defaultDedupe(packageDir) },
    test: {
      // `dedupe` only reaches imports Vite transforms. A dependency of a `link:`ed
      // family package (`@tanstack/react-query`, `@base-ui/react`, ...) resolves into
      // the submodule's own node_modules, which vitest would externalize and load with
      // Node, so its `import 'react'` would get the submodule's React. Inlining
      // everything under external/adhsdk and external/adhintegrations puts those
      // imports through the dedupe too.
      server: { deps: { inline: [FAMILY_SUBMODULE_PATH] } },
      environment: 'jsdom',
      globals: true,
      setupFiles: ['../../vitest.setup.ts', ...(opts.setupFiles ?? [])],
      dir: 'src',
      passWithNoTests: opts.passWithNoTests ?? false,
    },
  })
}
