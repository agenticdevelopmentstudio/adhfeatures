import { readdirSync, readFileSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { describe, expect, it } from 'vitest'
import { FLEET_HOME_SITE_IDS } from '../index'

// The invariant tsup.config.ts states and nothing else checks: the site list is written down
// four times, and all four must name the same sites. A site added to one and missed in another
// either never builds (no tsup entry), cannot be imported (no subpath export), or is missing
// from the data consumers enumerate (FLEET_HOME_SITE_IDS).

const packageRoot = resolve(dirname(fileURLToPath(import.meta.url)), '../..')
const read = (rel: string) => readFileSync(resolve(packageRoot, rel), 'utf8')

/** Modules under src/sites that are shared by sites, not sites themselves. */
const HELPERS = ['feature-panels', 'ProfilePersonas', 'ProfileProjects']

const sorted = (ids: Iterable<string>) => [...ids].sort()

const fromConstant = sorted(FLEET_HOME_SITE_IDS)

const fromExports = sorted(
  Object.keys((JSON.parse(read('package.json')) as { exports: Record<string, unknown> }).exports)
    .filter((key) => key !== '.')
    .map((key) => key.replace(/^\.\//, '')),
)

const fromTsup = sorted(Array.from(read('tsup.config.ts').matchAll(/["']sites\/([^"']+)["']\s*:/g), (m) => m[1]))

const fromSources = sorted(
  readdirSync(resolve(packageRoot, 'src/sites'))
    .filter((file) => file.endsWith('.tsx'))
    .map((file) => file.slice(0, -'.tsx'.length))
    .filter((id) => !HELPERS.includes(id)),
)

describe('the site list', () => {
  it('FLEET_HOME_SITE_IDS names 49 sites, each once', () => {
    expect(fromConstant).toHaveLength(49)
    expect(new Set(fromConstant).size).toBe(49)
  })

  it("package.json's subpath exports name the same sites", () => {
    expect(fromExports).toEqual(fromConstant)
  })

  it("tsup.config.ts's sites/<id> entries name the same sites", () => {
    expect(fromTsup).toEqual(fromConstant)
  })

  it('src/sites/*.tsx, minus the helpers, names the same sites', () => {
    expect(fromSources).toEqual(fromConstant)
  })
})
