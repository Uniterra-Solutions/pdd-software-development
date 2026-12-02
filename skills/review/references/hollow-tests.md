# The test a wrong implementation still passes

A hollow test stays green when the implementation is wrong, because its assertion reads something other than the production value its name claims. This file is useful when an existing test on the seam looks green and the question is whether it holds anything.

## The shapes

- **A declaration is asserted**: the assertion reads a declaration, a source string, a symbol count, or a table name, so it measures the wording of the claim rather than the claim.
- **Every path fills the value**: the asserted value is filled on every path, so "executed" and "not executed" look the same.
- **The instrument misses the claim**: the measuring instrument does not bracket the claimed behaviour, because the counter is reset before the event or the seam is the wrong one.
- **Two incomparable values are compared**: two locals that cannot possibly affect each other are compared against each other.
- **One fixture is a universal claim**: one fixture is treated as `every`, `never`, or `identical`.
- **The expectation is an echo**: the expected value is the test's own mock echo, a fixture constant, or a snapshot of the current output.
- **The claim is shrunk or moved**: the generator is shrunk until the claim becomes trivially true, or the observation is moved to a test-only twin.

## The repair

The repair points the assertion at the production value the claim names, restores the full domain, adds a negative control with a naive wrong implementation, and makes the minimal input actually red. The repair is made in place, because a second test added beside the hollow one leaves the hollow one behind and gives one behaviour two assertions that then drift apart.
