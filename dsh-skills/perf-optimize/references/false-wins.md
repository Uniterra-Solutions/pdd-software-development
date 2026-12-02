# What makes an unattended loop report a false win

An optimisation loop fails as a prompt before it fails as code, and every failure below produces a result that reads as success. This file is useful when the loop is set up, and again when a reported speedup is about to be believed.

- **A verifier the agent can edit**: the test, the evaluator and the timing script go out of reach before the first turn, because a rule that forbids editing them is argued with while an access that is absent is not, and a reward-hacked verifier reports a win.
- **A number with no variance**: a single run, or a run whose coefficient of variation is over the ceiling, is not evidence, and quoting one is the most common false win.
- **The last patch mistaken for the best**: a later patch feels like progress, so the surviving patch is chosen by recorded numbers rather than by recency.
- **A profile taken on the baseline**: a profile of the original system names a bottleneck the accepted patches have already moved, so the profile runs on the current best and the next claim is anchored to the system as it now is.
- **A budget kept inside the model**: a stop rule a model can talk past is not a stop rule, so the turn budget and the streak limit live in a file a script reads.
- **A ledger kept in the context window**: a compressed history re-proposes work it already falsified, so the ledger lives on disk and is read at the start of every turn.
- **A knob moved before the structure**: a parameter change made before two structural hypotheses are measured tunes what the architecture already pinned, and the loop reports a small win where the step wanted re-granulating.
- **One axis reported**: a gain in latency that costs correctness, throughput or money is not a win without a declared weight, so every axis is recorded including the ones that regressed.
