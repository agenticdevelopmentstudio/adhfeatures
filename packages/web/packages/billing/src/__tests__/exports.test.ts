import { existsSync, readFileSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { describe, expect, it } from 'vitest'
import { claimPurchase } from '../claim'
import { BILLING_MEMBER_IDS, parseBillingPath } from '../parse-path'
import { loadBillingContext, useBillingContext, warmBilling } from '../useBillingContext'

const packageRoot = resolve(dirname(fileURLToPath(import.meta.url)), '../..')
const manifest = JSON.parse(readFileSync(resolve(packageRoot, 'package.json'), 'utf8')) as {
  exports: Record<string, string | { development?: string }>
}

/** The on-disk file a subpath export resolves to under `next dev`: its `development` target, or the plain string. */
function sourceTarget(subpath: string): string {
  const entry = manifest.exports[subpath]
  const target = typeof entry === 'string' ? entry : entry?.development
  if (!target) throw new Error(`export ${subpath} has no development or plain target`)
  return resolve(packageRoot, target)
}

describe('package exports', () => {
  it.each(['./parse', './context', './claim', './sources.css'])('%s points at a file that exists', (subpath) => {
    expect(existsSync(sourceTarget(subpath))).toBe(true)
  })

  it('./claim exposes claimPurchase', () => {
    expect(claimPurchase).toBeTypeOf('function')
  })

  it('./parse exposes the server-safe URL grammar', () => {
    expect(parseBillingPath).toBeTypeOf('function')
    expect(BILLING_MEMBER_IDS.length).toBeGreaterThan(0)
  })

  it('./context exposes the billing context hook and its loaders', () => {
    expect(useBillingContext).toBeTypeOf('function')
    expect(loadBillingContext).toBeTypeOf('function')
    expect(warmBilling).toBeTypeOf('function')
  })
})
