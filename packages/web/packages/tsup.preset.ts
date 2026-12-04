import { defineConfig, type Options } from 'tsup'
import { preserveDirectivesPlugin } from 'esbuild-plugin-preserve-directives'

// Single source of the feature-package build knowledge (DRY), copied from adhsdk's
// packages/web/packages/features/tsup.preset.ts. Every @adh-features/* package
// builds the same way: ESM, browser, code splitting, directives preserved, and
// react + the family packages + next + lucide-react kept external. They differ ONLY
// in which entry points they expose. A per-package tsup.config.ts is therefore one
// line: the default export of `featureTsup(entries)`.
//
// The `parse-path` / `tables` entries a caller lists are deliberately their OWN
// chunks: the barrel dist hoists 'use client' (whole-file client module), which
// would make those helpers uncallable from an RSC host page. A separate
// directive-free chunk keeps the URL grammar / table metadata server-safe (the
// ./parse, ./tables subpaths).
export function featureTsup(entry: Options['entry']) {
  return defineConfig({
    entry,
    outDir: 'dist',
    format: ['esm'],
    target: 'es2022',
    platform: 'browser',
    sourcemap: true,
    clean: true,
    dts: false,
    bundle: true,
    splitting: true,
    outExtension: () => ({ js: '.js' }),
    // Peer/shared libs stay external so dist imports them (single version, resolved
    // from the consumer) rather than bundling copies: react, the three family scopes
    // (@adh-sdk, @adh-integrations, @adh-features), next (the host app owns it), and
    // lucide-react.
    external: [
      /^react/,
      /^@adh-sdk\//,
      /^@adh-integrations\//,
      /^@adh-features\//,
      /^next\//,
      'lucide-react',
    ],
    esbuildPlugins: [
      preserveDirectivesPlugin({
        directives: ['use client', 'use server'],
        include: /\.(js|ts|jsx|tsx)$/,
        exclude: /node_modules/,
      }),
    ],
  })
}
