#!/usr/bin/env python3
"""The invariant suite for demo/pipeline.py: four checks, two of which no implementation can satisfy by accident.

Asserts, in order: every distinct residue survives dedupe exactly once; the total equals
a closed-form sum derived from ``N`` and ``MOD`` alone; neither count is trivially zero;
and the fast path agrees with the slow path.

Why it exists: the loop's gate needs a suite that can go red, and a suite that only
compares two implementations passes a mutation applied to code both of them share.
INV-2 and INV-3 are therefore closed-form and independent of this repository's code, so
they still catch a defect in the shared stage; INV-4 is the cross-implementation check
and is the only one that would be satisfied by two equally broken paths.

How it works: it runs ``pipeline.py`` twice as a subprocess with ``PATH_MODE`` set, and
inherits ``MUTANT`` from the parent environment rather than clearing it — which is how
the negative control reaches this suite. Any assertion failure exits non-zero, which is
the signal ``loop.py gate`` reads. It knows nothing about timing.

Why not the obvious alternative: asserting against values read from the pipeline itself
would make every check a comparison of the code with itself, which is exactly the
failure ``references/oracles.md`` in ``pdd-verify`` describes.
"""

import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
N, MOD = int(os.environ.get("N", "100000")), 4000

def run(extra):
    env = dict(os.environ); env.update(extra)
    p = subprocess.run([sys.executable, os.path.join(HERE, "pipeline.py")],
                       capture_output=True, env=env)
    if p.returncode != 0:
        print(p.stderr.decode()); sys.exit(1)
    return json.loads(p.stdout)

slow = run({"PATH_MODE": "slow"})   # MUTANT inherited from parent env
fast = run({"PATH_MODE": "fast"})

# INV-1: every distinct residue must survive dedupe exactly once
assert slow["n"] == min(N, MOD), f"n={slow['n']} expected {min(N, MOD)}"
# INV-2: closed-form total. first occurrence of residue v is row i=v, so
#        total == sum(range(min(N, MOD)))
expect = sum(range(min(N, MOD)))
assert slow["total"] == expect, f"total={slow['total']} expected {expect}"
# INV-3: not trivially satisfied by skipping work
assert slow["total"] > 0 and slow["n"] > 0
# INV-4: the fast path must agree with the slow path
assert fast == slow, f"paths disagree: {slow} vs {fast}"
print(json.dumps({"ok": True, "n": slow["n"], "total": slow["total"]}))
