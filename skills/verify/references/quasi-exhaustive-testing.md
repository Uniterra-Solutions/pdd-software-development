# Quasi-exhaustive testing

Exhaustive testing over a real input domain is impossible, so the domain is replaced by a finite abstraction of it and the testing is made exhaustive over that abstraction. This file is useful once a requirement is stated as a checkable claim and the question is which cases would show it false.

## The space a requirement quantifies over

- **A requirement that holds for all X claims a constant outcome across a domain**, and the first act is to write the domain down: its range, its states, its actors and its environment.
- **A class holds the inputs the requirement claims the same outcome for**, and the classes come from the requirement's own conditions rather than from the code's branches.
- **The boundaries carry the risk**, so each range is exercised at its empty, its single, its maximum and one past the maximum, because implementations branch at the edge while the requirement speaks about the whole.
- **An outcome can depend on order**, so the cases include the legal transitions, the illegal ones, the repeat, the interruption and the out-of-order arrival.
- **Two conditions that each pass alone can fail together**, so the interacting pairs are exercised, and a covering array replaces the full product when the product exceeds the budget.
- **The abstraction is stated with what it leaves out**, because a partition that does not name its omission reads as complete.

## Choosing the size

- **The budget follows the requirement's importance and the cost of a case**, not a target count.
- **The full product runs when the product is small**, a pairwise array runs when the conditions are independent, and a named set of triples runs when they are not.
- **The stopping rule is named before the first case**, as the classes covered, the combinations dropped and the risk that remains.

## What makes the testing exhaustive in the useful sense

- **Every class carries a case and every boundary carries two**, because a class with no case is a claim nobody exercised.
- **A requirement tested at one representative is tested at a point**, and a point says nothing about the class it represents.
- **Coverage of code is not coverage of requirements**: a line executed is not a claim exercised, and a suite at full line coverage can miss every refusal.

## Anti-patterns

- **Cases derived from the code's branches**, because the suite then reproduces the implementation instead of the requirement.
- **A happy path per requirement**, because the refusal and the boundary are where a requirement is usually wrong.
- **A count of cases as a result**, because a hundred cases of one class cover nothing the first one did not.
- **A suite frozen at the version that first passed**, because the space changes when the business rule changes.
