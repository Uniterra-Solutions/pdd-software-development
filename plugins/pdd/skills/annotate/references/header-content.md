# The four answers a header owes

A header earns its place by answering what the code cannot: why the file exists, what it guarantees, and which cheaper design was refused. This file is useful while a header is being written or reviewed, and while an answer is being judged good enough to stop.

## 1 · What the file does

- **One sentence names the responsibility and the entry points**, because "user utilities" names nothing a caller can use.
- **The sentence describes the outcome rather than the contents**: what a caller gets, not which functions are exported.
- **A file with two unrelated responsibilities cannot be answered in one sentence**, and that is a finding about the file rather than an obstacle to the header.

| Weak | Strong |
| --- | --- |
| "Helpers for the payment module." | "Turns a charge request into either a settled charge or a typed refusal, and reports the remaining headroom to the caller." |

## 2 · Why the file exists

- **The answer is what breaks if the file is deleted**, because a file whose removal changes nothing is a file with no reason.
- **The second half is why a neighbour could not absorb it**: a boundary another file may not cross, a dependency the neighbour must not take, a caller that must stay unaware.
- **A file kept for one caller names that caller**, because a module with one consumer is a detail of that consumer or it is homeless by accident.

## 3 · How it works

- **The mechanism in reading order**: the data the file carries, the steps a call goes through, the state it keeps between calls, and the invariant it enforces.
- **The surprising part is stated plainly**, because the reason a reader opens the header is the part of the file that the code does not make obvious.
- **The boundary is named**: what the file deliberately does not do, handle or know, because the absent responsibility is invisible in the code.
- **The header stops before the code repeats it**: a step-by-step narration of a five-line function is the function again.

## 4 · Why no other implementation was chosen

- **The alternative must be one a competent reader would have considered**, because a strawman rejected in advance explains nothing.
- **The constraint is named**: throughput, memory, a dependency that may not be taken, a platform, an error model, a convention the repository already follows.
- **The cost of the choice is admitted**, because a design with no cost is a design nobody compared.
- **The answer is evidence or `unknown`**, because a rationale invented at the keyboard is the one thing a reader cannot detect and will trust.

| Weak | Strong |
| --- | --- |
| "Chosen for simplicity." | "A sliding window was the obvious fit, but it needs a per-key ring buffer and a key flood then makes memory unbounded; the fixed bucket costs one entry per key and bounds the burst at the bucket size." |

## What makes a header weak

- **It restates the signature or the file name**, which the reader already has.
- **It describes the language or the framework** rather than this file's use of them.
- **It narrates the history**: who wrote it, when, which ticket, which refactor — git holds that.
- **It promises a behaviour the code does not guarantee**, because a header that over-claims is read as the contract.
- **It grows a second copy of the code's reasoning inline**, because the two then disagree and the older one is the one a reader finds.
