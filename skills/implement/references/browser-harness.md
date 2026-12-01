# Browser harness over a built bundle

The file is depth for any task whose verification drives a real browser against a production
build: visual regression baselines, computed-style sweeps, font readiness, accessible-name
snapshots. Load the file when a property's observation is a `getComputedStyle` read, a
screenshot, a `document.fonts` query, or a role/name pair.

## Config that binds where it claims to

```ts
webServer: {
  command: 'npm run build:web && npm run preview:web -- --port 4399 --strictPort --host 127.0.0.1',
  url: 'http://127.0.0.1:4399',
  reuseExistingServer: false,
  timeout: 120000,
},
use: { baseURL: 'http://127.0.0.1:4399' },
```

- **`--host 127.0.0.1` decides whether the readiness check ever answers.** On macOS
  `vite preview` binds `[::1]` alone without the flag, so a `url` of `http://127.0.0.1:<port>`
  stays silent and the run dies at the readiness timeout with a message blaming the server start
  rather than the host mismatch; check the listener (`lsof -nP -iTCP:<port> -sTCP:LISTEN`)
  before diagnosing the application.
- **`--strictPort` plus `reuseExistingServer: false`.** Without both flags an occupied port is
  either silently reused — every capture describes a foreign application — or silently shifted,
  leaving `baseURL` pointing at nothing.
- **One builder at a time.** `vite build` empties its out-dir, so two tasks building into the
  out-dir concurrently leave a tree missing the other's assets and both report success.
- **Single browser project, `maxDiffPixels: 0`, explicit `snapshotPathTemplate`.** A second
  engine brings uncontrolled UA drawing (scrollbar shape, form controls) into every diff, and
  the baseline becomes unfixable rather than wrong.

## Fonts

`document.fonts.check('<weight> <size> "<family>"')` is **false until that face has loaded**,
and nothing loads a face that no element uses yet, so force the load and then check:

```ts
await page.evaluate(() => document.fonts.load('400 13px "Inter"'));
expect(await page.evaluate(() => document.fonts.check('400 13px "Inter"'))).toBe(true);
```

A rejected `load()` means the file is missing or corrupt — exactly the failure the check wants —
while a bare `check()` before any element uses the family proves nothing and fails for the wrong
reason.

**A subset webfont carries exactly the glyphs its sources can render.** Subset from the UI
source plus the seeded data, commit the `.woff2` artefacts, and guard the set with a test that
recomputes the set. Python font tooling lives in a maintainer command, because the container
build usually ships no Python.

**A reproducible rebuild is what makes the committed artefact trustworthy.** Pass the
`--no-recalc-timestamp` flag, pin the upstream font version, and hash the output
(`shasum -a 256`) across two runs of the maintainer command before committing, because a
subsetter that rewrites bytes on every run leaves "is the shipped font current?" unanswerable
and turns a no-op rebuild into a diff.

## Accessible names in jsdom

`@testing-library/dom` v10 does **not** export `computeAccessibleName`. Use the package
`@testing-library/dom` already depends on:

```ts
import { computeAccessibleName, getRole } from 'dom-accessibility-api';
```

Declare `dom-accessibility-api` in devDependencies: the package is in the tree as a transitive
dependency, so the declaration adds nothing.

Freeze the `role|name` pairs as a literal array in the test, never `toMatchSnapshot()`, because
a snapshot file writes itself on first run and can never be wrong. Expect `''` names
legitimately — name-from-author roles (`alert`, an unnamed `form`, an unnamed `search`) freeze
as `alert|`.

## Chromium control quirks that decide a sweep

A control sweep fails on UA behaviour, not on the stylesheet, until these quirks are normalised,
because each one looks like a styling preference and is actually a precondition for the
measurement:

- **`select` reports `line-height: normal` while natively rendered.** No author declaration
  changes that value — `!important`, percentages, `calc` and unitless numbers all lose to the UA
  menulist — so any "line-height matches the tier ratio" sweep fails on every `select` and its
  `option` children until `appearance: none`, and normalising appearance is a prerequisite for
  the measurement, not decoration.
- **Form controls do not inherit text.** `input`, `textarea`, `select` and `button` carry a UA
  font-size of 13.3333px, which is on nobody's scale, so `font: inherit` (or an explicit size)
  belongs in the base layer or the all-element font-size sweep rejects every control on the
  page.
- **`min-height` alone does not pin a height.** Under `box-sizing: border-box` a control with a
  UA 2px border computes 24.14px for `min-height: 24px`, so assert `height`, or set the border,
  before claiming the density number.
- **`:focus-visible` is keyboard-only.** `element.focus()` on a button does not match
  `:focus-visible` (text inputs are the exception), so a sweep that calls `focus()` reports the
  UA ring or nothing and the sweep's witness never fires; drive real
  `page.keyboard.press('Tab')` presses and read `document.activeElement` instead.
- **`input[type=datetime-local]` emits several tab stops while `activeElement` stays the same
  input.** A loop that stops on a repeated `activeElement` covers one element and passes
  vacuously, so dedupe by DOM path, stop when focus returns to `<body>`, cap the presses, and
  assert the unique count is non-zero.

## Determinism

- `await page.evaluate(() => document.fonts.ready)` before any capture.
- Stub **every** `/api/**` call with `page.route`; the harness must run with no backend, no
  database.
- Fixed timestamps in fixtures. Never `Date.now()` in a rendered field.
- `vite preview` also applies `server.proxy` from the Vite config, so an un-stubbed API call
  logs `ECONNREFUSED` to the dev backend, which is noise rather than a failure — but treat any
  un-stubbed request as a fixture gap.

## What a sweep proves, and where another primitive is needed

A computed-style sweep proves the properties the sweep reads and nothing else, so where the
stylesheet never reached the document an empty page passes an "every element" claim vacuously;
assert the loading seam first — `document.styleSheets.length >= 1`, or one token resolving on
`:root` — then sweep.

Some claims need a different primitive than `getComputedStyle` on elements:

- **"nothing animates"** — an unused `@keyframes` block changes no element's computed style, so
  no element sweep can see the block: walk `document.styleSheets`, read `sheet.cssRules`, and
  count rules whose `type === CSSRule.KEYFRAMES_RULE`, assert zero, and read only same-origin
  sheets, because cross-origin sheets throw on `cssRules`.
- **"no pseudo-element is rounded / shadowed / over-bordered"** — `getComputedStyle(el)` reports
  the element's own box and style and never `el::before` or `el::after`, so an element sweep
  cannot see a pseudo-element's border, radius or shadow, and "every border is 1px" silently
  exempts the pseudo-element. Read the pseudo explicitly (`getComputedStyle(el, '::before')`)
  when the claim concerns the pseudo-element, and decide on purpose whether the invariant covers
  drawn decoration: a check glyph needs 2px strokes to stay legible at 12px, a layout divider
  never does.
- **"the guard would reject a violation"** — a sweep that has never failed is indistinguishable
  from one that cannot, so inject the violation at runtime (`page.addStyleTag`) or via a
  temporary stylesheet edit, assert the sweep goes red with the offending selector in the
  message, then restore the stylesheet and re-run green. Without the mutation the green is
  hearsay.
