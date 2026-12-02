# Plain language and the tests a metaphor must survive

A reader from outside software meets every word of an explanation with no repository to check it against. This file gives the test that separates a plain word from a term, the substitutions for terms that cannot stay, the plain wording of boundary cases, the shapes that give a mistake away, and the pressure tests that decide whether a metaphor survives its plan.

## The jargon test

A word is jargon when an intelligent reader from outside software would have to ask about it, and the reader is the test: "table" is fine, "schema" is not; "copy" is fine, "cache" is not. Renaming a term in plainer words leaves it a term, so "schema is what a table looks like" still fails while "which columns this table has, and what goes in each" passes.

## Banned terms and their plain replacements

| Technical term | Plain language |
| --- | --- |
| API / endpoint / route | the window opened to the outside: who may send what in, from where, and get what back |
| schema / model / DTO | which columns this table has, what goes in each, which cannot be empty |
| database / table / row | ledger / one account book / one line of record |
| migration | moving house: old records turned into the new format, and nothing may drop on the way |
| cache | a copy left lying around; once it is out of date you have to fetch it again |
| queue / worker / job | the slips that queue up / who handles them / one thing done on a timer or on demand |
| idempotent | do the same thing twice and the result is what one time gave |
| race condition / lock | when two things happen at once they step on each other; only one may come in at a time |
| transaction / atomic | either the whole entry succeeds, or the whole entry does not count |
| timeout / retry | wait too long and it counts as not received / send it again |
| token / session / auth | pass / the credential for coming in this time / prove who you are |
| permission / role | who is allowed to do what / position |
| hash / signature / encrypt | fingerprint / signature / put a lock on it |
| deploy / rollback | go live / go back to the previous version |
| CI / test runner | the whole set of checks that re-runs automatically on every change |
| coverage | how many kinds of situation the drill covers |
| DAG / dependency / wave | the order chart of who must finish first / what comes before what / batches done at once |
| invariant | a rule that never changes, at any moment |
| latency / throughput | how long the slowest case waits / how much is handled within a given time |
| feature flag / canary | a switch given to some people first |
| landing / alignment / closed loop | delete the phrase, and say who does one more or one fewer thing, and where |

## Boundary cases in plain words

| The plan says | The explanation says |
| --- | --- |
| empty / absent | not a single one / the thing is not there |
| at the limit | filled to the limit; one more cannot get in |
| duplicate | the same thing sent twice |
| out of order | the one sent later arrives first |
| malformed | the data is incomplete, or the format is wrong |
| partial failure | it breaks off halfway: the front part happened, the back part did not |
| stale | what he is holding is an old version |

## Shapes that give the mistake away

| Do not write | Because | Write instead |
| --- | --- | --- |
| the system handles it automatically | nobody learns what a refusal looks like | who is refused, under what condition, and what he sees |
| under normal circumstances | the boundary is swept under the carpet | the abnormal condition itself |
| in theory / should / basically | the reader cannot check it | a number, or one observable event |
| greatly improved / more stable | no counterpart in the reader's world | how long the wait is, how often it breaks |
| leaving room for later expansion | the future is being traded for approval now | what is paid now, and what would have to be true to use it |

## What may stay in the original

Only strings the reader will personally meet stay in the original: a file name, a command he will type, an error line on screen, a field label on a form. Each appears once, in backticks, followed immediately by its plain meaning. Identifiers (`REQ-…`, `D1`, `T1`) are labels rather than jargon, and they stay unglossed.

## The metaphor tests

A picture is a claim about the plan, and each test below asks it a question the plan will ask. A picture that fails a test has reached its limit, and the plan's own words carry the claim past that point.

- **Reverse.** The reverse test asks whether the metaphor allows something the plan forbids, or the other way round, because a picture whose permissions differ from the plan's teaches the wrong rule.
- **Empty and full.** The empty-and-full test describes the picture with nothing to act on and with more than it can hold, because a picture with no empty and no full case teaches the reader that those cases do not exist.
- **Twice.** The twice test does the same thing twice in the picture, because if the second time visibly does more, the picture cannot carry a "twice is the same as once" promise.
- **Halfway.** The halfway test stops the process in the middle and asks what is left on the desk, because a picture with nothing left cannot explain a partial failure.
- **Cost.** The cost test names what the chosen road costs in the picture — one more pair of hands, half a day longer, a copy to keep — because a picture whose choice is free makes the decision read as free.
