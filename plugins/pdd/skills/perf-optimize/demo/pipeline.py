#!/usr/bin/env python3
"""The demo pipeline the loop's own references learn from: two removable bottlenecks and a mutant.

Reads ``PATH_MODE`` (``slow`` or ``fast``), ``N`` and ``MUTANT``, prints one JSON object
with the row count and a total. Stage 1 builds the rows identically on both paths —
that shared stage is the point, because a bug there must still be caught by a test that
never compares the two paths against each other.

Why it exists: ``perf-optimize`` has to show a speedup that is graded by invariant
tests rather than by a comparison of two implementations, and that requires a fixture
with a closed-form answer. ``test_invariants.py`` beside it derives that answer from
the parameters, not from this file.

How it works: the slow path regex-parses each row and dedupes with an O(n^2) list
membership; the fast path splits the string and dedupes with a set. ``MUTANT=1`` adds
one to the total, which is a deliberate regression the negative control must turn red.
It computes nothing worth keeping — it exists to be measured.

Why not the obvious alternative: a pipeline that only differs in one obvious line makes
the speedup too easy to find and the mutations too easy to catch, so both bottlenecks
(the parse and the dedupe) are present and the shared stage stays fixed.
"""

import os, re, json

PATH = os.environ.get("PATH_MODE", "slow")
N = int(os.environ.get("N", "100000"))
MUTANT = os.environ.get("MUTANT") == "1"

# stage 1: build rows  (shared by both paths, costs the same either way)
rows = ["ord-%d-%d-%d" % (i, i % 4000, i % 13) for i in range(N)]

# stage 2: parse
if PATH == "slow":
    pat = re.compile(r"^ord-(\d+)-(\d+)-(\d+)$")
    ids = []
    for r in rows:
        m = pat.match(r)
        if m:
            ids.append((int(m.group(1)), int(m.group(2))))
else:
    ids = []
    for r in rows:
        _, a, b, _c = r.split("-")
        ids.append((int(a), int(b)))

# stage 3: dedupe on second field, keep first occurrence
if PATH == "slow":
    seen, out = [], []                  # O(n^2) membership
    for k, v in ids:
        if v not in seen:
            seen.append(v)
            out.append((k, v))
else:
    seen, out = set(), []               # O(n)
    for k, v in ids:
        if v not in seen:
            seen.add(v)
            out.append((k, v))

total = sum(k for k, _ in out)
if MUTANT:
    total += 1                          # deliberate regression

print(json.dumps({"n": len(out), "total": total}))
