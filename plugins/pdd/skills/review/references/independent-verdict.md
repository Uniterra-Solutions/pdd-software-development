# What preserves or destroys an independent verdict

An independent verdict comes from a reader who meets the source text without the author's reading, so the knowledge below is about what protects that freshness and what spends it. This file is useful when a review is being commissioned and when a report is being read for whether it stands on its own.

## The fresh reading

- **A hypothesis in the brief turns the review into confirmation**, because a reader who is told what to find stops searching and starts confirming.
- **The author's own reading relayed to the reader does the same**, because the reader's value is precisely that the source text was read again rather than inherited.
- **A question that is not decidable yields nothing** — "review this module" asks for an opinion — while a decidable question names the state or the requirement it asks about, such as whether the rejection classification of `REQ-F-deposit-2` holds in the frozen state.

## The contract the reader works from

- **A contract pasted into the brief is a second edition**, and the two editions drift until the reader follows whichever was read last.
- **A contract pointed at is the one that changes when the standard changes**, so the older copy never survives as the operative one and the two reports stay comparable.
- **The core rules are few enough to restate in place** — only the target under test compiled, only the related tests run, raw output pasted — while the normative standard is pointed at rather than copied, because the two differ in how fast they change.
- **A reader who compiles the whole workspace or runs the full suite spends the reading budget on failures the review did not cause**, so the scope of execution is part of what makes the verdict attributable.

## One class, one acceptance object

- **The unit's class selects the standard**: `construction` and `verification` are settled by a counterexample, while `migration` and `removal` are settled by a clause and a preserved list.
- **A standard chosen by the reader is a preference**, because the class determines which standard applies and a class that matches none of them is a defect in the partition rather than a reason to pick a convenient one.
- **A unit holding classes from both groups has two acceptance objects**, and one brief covers both only by making each side shallow.
- **A unit is one flow or one module**, because a finding must be attributable to a change and the boundary is in the code rather than in a count.
- **A unit of four or more changes shreds attribution**, because the finding can no longer name what it is about.
- **Uncertainty degrades toward the structural standard**, because "looks reasonable" is available without an oracle, and a behaviour unit that drifts there loses its counterexample.

## What the reader cannot do alone

- **A reader who also repairs stops being independent of the code**, because the repair is the author's judgement arriving inside the verdict, and the next reader cannot tell within the diff which part is evidence and which is implementation.
- **A reader who meets two scopes over one file sees a half-finished product as a finished one**, so a write and a read over the same file are ordered rather than concurrent.
- **A reader who works from the diff alone misses the dependency graph**, because a violation usually arrives as a new import in a file the change did not touch.

## What a report establishes

- **A red leg and a green leg are evidence only when they are re-run**, because a reported leg that nobody re-ran is a claim about a report rather than an observation of the code.
- **A judgement without an input, a command or a clause is opinion** and does not enter the report, however confident its phrasing.
- **A structural finding names the line and the clause**, and a behavioural finding names the input and the command, because otherwise the next reader cannot separate a measurement from a preference.
- **A scope that could not be read is reported with its reason**, because a silent gap reads as coverage that was never established.
