/**
 * PDD skill provider for DeepSeek Harness (dsh).
 *
 * `dsh-skills/` beside this directory is a generated mirror of the repo's `skills/` tree
 * (scripts/build-agent-plugin.py): the same thirteen skills, registered as `pdd-<name>` and
 * written for the tools dsh actually ships. Read `dsh-skills/` never by hand — edit `skills/`
 * and run the sync script.
 *
 * The provider registers at `BUNDLED_SKILL_RANK`, so a skill of the same name that the user
 * dropped into `<DSH_HOME>/skills` (rank 400) wins over this package: an override stays possible
 * without uninstalling anything.
 */

import { readdir, readFile } from 'node:fs/promises'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'

const SKILLS_DIR = fileURLToPath(new URL('../dsh-skills/', import.meta.url))
const PREFIX = 'pdd-'
const PROVIDER = 'pdd'
/** `BUNDLED_SKILL_RANK` from `@deepseek-ai/dsh-skill`; lower ranks win a duplicate name. */
const RANK = 600
const INVOCATION = { modelInvocable: true, userInvocable: true }

/** Cordis plugin name. */
export const name = 'pdd-skills'
/** The skill registry the provider registers against. */
export const inject = ['skills']

/**
 * Split a SKILL.md into its routing description and its body.
 * @param text - the whole file
 * @returns the `description:` frontmatter value and the markdown after the frontmatter
 */
function split(text) {
  if (!text.startsWith('---')) return { description: '', body: text }
  const close = text.indexOf('\n---', 3)
  if (close === -1) return { description: '', body: text }
  const head = text.slice(3, close)
  const next = text.indexOf('\n', close + 1)
  const body = next === -1 ? '' : text.slice(next + 1)
  let description = ''
  for (const line of head.split('\n')) {
    const colon = line.indexOf(':')
    if (colon === -1 || line.slice(0, colon).trim().toLowerCase() !== 'description') continue
    description = line
      .slice(colon + 1)
      .trim()
      .replace(/^["']/, '')
      .replace(/["']$/, '')
    break
  }
  return { description, body }
}

/**
 * Mirror a generated skill directory into a provider candidate.
 * @param directory - one directory bundle under `dsh-skills/`
 * @param file - its SKILL.md
 * @param description - the frontmatter description
 * @returns the candidate the registry merges and hands back to `get()`
 */
function candidate(directory, file, description) {
  return {
    name: PREFIX + directory,
    description,
    invocation: INVOCATION,
    provider: PROVIDER,
    source: 'bundled',
    resourceBase: { kind: 'directory', path: join(SKILLS_DIR, directory) },
    rank: RANK,
    locator: file,
    path: file,
  }
}

/** Discover one candidate per directory bundle; an unreadable root is an empty catalog, not an error. */
async function catalogue() {
  let entries
  try {
    entries = await readdir(SKILLS_DIR, { withFileTypes: true })
  } catch {
    return []
  }
  const found = []
  for (const entry of entries.sort((a, b) => a.name.localeCompare(b.name))) {
    if (!entry.isDirectory()) continue
    const file = join(SKILLS_DIR, entry.name, 'SKILL.md')
    let text
    try {
      text = await readFile(file, 'utf8')
    } catch {
      continue
    }
    found.push(candidate(entry.name, file, split(text).description))
  }
  return found
}

const provider = {
  name: PROVIDER,
  list: () => catalogue(),
  /**
   * Load one skill body, frontmatter removed.
   * @param candidate - a candidate this provider listed
   * @returns the complete definition, or undefined when the bundle disappeared
   */
  async get(listed) {
    let text
    try {
      text = await readFile(listed.locator, 'utf8')
    } catch {
      return undefined
    }
    return {
      name: listed.name,
      description: listed.description,
      invocation: INVOCATION,
      provider: PROVIDER,
      source: 'bundled',
      resourceBase: listed.resourceBase,
      content: split(text).body,
      path: listed.locator,
    }
  },
}

/**
 * Register the provider on the host skill registry.
 * @param ctx - the cordis context carrying `ctx.skills`
 */
export function apply(ctx) {
  ctx.skills.registerProvider(() => provider)
}
