# The boundaries where a behaviour breaks

The cases below are grouped by the kind of boundary they sit on, and each group is a place where an implementation passes the obvious case and fails the next one. This file is useful once a claim's happy path is covered and the question is what to try next.

## Value boundaries

A value boundary is empty, missing, minimum, maximum, zero, negative where the domain allows it, duplicate, non-ASCII, malformed, overlong, wrong unit, or wrong sign.

## Sequence boundaries

A sequence boundary is out-of-order arrival, duplicate delivery, a retry after success, a replay, a lost message, a partial batch, a restart midway, or broken idempotence.

## State-machine boundaries

A state-machine boundary is every legal transition, every illegal transition, a transition out of a terminal state, a concurrent transition of the same entity, and a teardown during an operation.

## Cross-module boundaries

A cross-module boundary is a contract mismatch, version skew, a missing field, an extra field, a stale cache, write-read order, a partial commit, a timeout, a cancellation, backpressure, or an error translated into success.

## Concurrency

A concurrency case is two writers on the same entity, reentrancy, a lost wakeup, a reversed lock order, a read between commit and cache refresh, or an operation still in flight after a hold.

## Failure injection

A failure injection makes every external call fail, fails after commit, returns malformed data, hangs, or succeeds twice, and the defined safe result is what each point of injection asserts.

## Resource lifecycle

A resource lifecycle case runs init → use → teardown → restart, and the defects it exposes are a leak, a double release, a stale handle, an orphan task, and an unreleased hold.

## The pair across the boundary

A boundary claim answers a fixed set of questions about the caller and the callee: who owns each field and state and who may change it; what the caller assumes has been committed when the callee returns; the ordering and atomicity across the boundary; the visibility of lifecycle and teardown; timeout, rejection, stale data, retry, cancellation and partial failure; data format, unit and version compatibility; concurrent interleavings and duplicate delivery; and the production call chain from entry point to the modified surface with `file:line`.

A claim on the boundary quantifies the states of both sides and is observed at the seam, because an observation that falls only inside one of the sides has not modelled the boundary.
