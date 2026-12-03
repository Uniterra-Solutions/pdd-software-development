/**
 * PDD skill provider for DeepSeek Harness (dsh).
 *
 * `dsh-skills/` is a generated mirror of the repo's `skills/` tree; never edit it by
 * hand — edit `skills/` and run scripts/build-agent-plugin.py. The discovery and
 * frontmatter logic is shared with the other hosts in `core/dsh_provider.mjs`.
 */

import { fileURLToPath } from 'node:url'
import { createProvider } from '../core/dsh_provider.mjs'

const provider = createProvider({
  skillsDir: fileURLToPath(new URL('../dsh-skills/', import.meta.url)),
  prefix: 'pdd-',
  providerName: 'pdd',
  rank: 600,
})

/** Cordis plugin name. */
export const name = 'pdd-skills'
/** The skill registry the provider registers against. */
export const inject = ['skills']

/**
 * Register the provider on the host skill registry.
 * @param ctx - the cordis context carrying `ctx.skills`
 */
export function apply(ctx) {
  ctx.skills.registerProvider(() => provider)
}
