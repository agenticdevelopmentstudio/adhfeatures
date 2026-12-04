import { existsSync, readFileSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { describe, expect, it } from 'vitest'
import { PRODUCT_TOPICS, visibleProductTopics } from '../topics'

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
  it('./topics maps to src/topics.ts', () => {
    expect(sourceTarget('./topics')).toBe(resolve(packageRoot, 'src/topics.ts'))
    expect(existsSync(sourceTarget('./topics'))).toBe(true)
  })

  it('./topics exposes the product topic rail', () => {
    expect(PRODUCT_TOPICS.length).toBeGreaterThan(0)
    expect(visibleProductTopics).toBeTypeOf('function')
  })
})
