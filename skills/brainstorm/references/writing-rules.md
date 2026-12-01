# Writing rules for the record

The record is a description of a conversation about a thought. It is read weeks later, by someone
who has forgotten the session, and it is read as fact. Everything below follows from that.

## 1. Declarative only

Every sentence states what is. The voice is descriptive and nominal.

| Not allowed | Why | Written as |
| --- | --- | --- |
| "You should confirm the requirement first." | advice; the record holds no agent opinion | "The requirement was not confirmed; it was raised at Q9." |
| "Let's look at where the boundary is." | imperative, and it narrates the process | "The boundary was asked about at Q11; the answer stopped at 'it depends'." |
| "Is doing it this way right?" | rhetorical question inside a document | "The approach was challenged at Q14, on the grounds that its cost was not counted." |
| "Obviously this direction will not work." | verdict with no warrant | "The premise of this direction failed at Q18, for the following reason." |

Rules of the sentence itself:

- **Nominal phrasing** carries the subject. "The maintenance cost of the push channel exceeds that of
  active polling" beats "maintaining the push channel is expensive".
- **Passive where the actor is unknown or irrelevant.** "This assumption has never been tested" rather
  than "we did not test this assumption", which invents an actor.
- **Rotate the shape.** Four consecutive sentences of the form "A is B" read as a list of slogans.
  A definition, a consequence, a contrast and a condition, in some order, keep the page readable.
- **No sentence ends on a hook.** A closing clause that invites agreement ("isn't it", "as one would
  expect") imports argument into a document that is supposed to hold description.
- **Every negative sentence names its object.** "It will not work" is not a sentence; "it will not
  work without a first cohort of users" is.

## 2. Negation pays a debt first

A negative claim is cheap to write and expensive to trust. It is written in three moves, in order,
and skipping the first move invalidates the other two.

**Move 1 — construct the strongest version.** State the claim being negated at its best: its
premises, its warrant, the evidence its smartest defender would bring, and what it would explain if
true. Declarative sentences only. This is not a courtesy to the opposition; it is the only way to
know what is being refuted.

**Move 2 — break the warrant.** Name the specific observation, condition or measurement that the
strongest version cannot absorb.

**Move 3 — state what follows.** The conclusion, scoped to exactly what move 2 broke. A negation
that generalises past its own evidence is a new unsupported claim.

### Case 1 — a direction

> **Not this:** This direction will not work.

> **This:**
> This direction rests on demand arriving within six months. The case for that premise is that
> comparable products show the same adoption-curve shape in three markets, and that willingness to
> pay in all three is higher than here (strongest version).
> The first users you described come from an organisation that does not exist yet, so the curve's
> starting point has no matching population; a comparable product's curve cannot be carried over to
> a situation with no starting point (warrant broken).
> Until the first users exist, the premise of this direction does not hold. Whether the demand
> itself exists has not been tested.

### Case 2 — a method

> **Not this:** Building it beats buying it.

> **This:**
> The case for building is that cost spreads with scale, control is complete, and the long-run unit
> price sits below any supplier's quote (strongest version).
> That case holds on one condition: usage does not fall across the spread period. The scenario you
> described carries a reassessment of demand in the third month, and the reassessment could halve it.
> If usage may halve, the spreading assumption fails, and "lower long-run unit price" has no
> corresponding figure in this scenario.

### Case 3 — a person's position

> **Not this:** He disagrees because he is conservative.

> **This:**
> His position can be stated in full: cash flow has to fund itself before any expansion, because the
> lesson of the last expansion was that receivables ran fourteen months (strongest version).
> The plan you proposed needs outside money in its first year, which conflicts directly with his
> premise, and has nothing to do with whether he is conservative.
> The disagreement is about the timing of cash flow, not about appetite for risk.

## 3. What never enters the record

- **The agent's recommendation**, however good. It belongs in the conversation, addressed to the
  user, and only if he asks.
- **Any claim not traceable to a `[Qn]`.** A line in `summary.md` without provenance is a claim the
  reader cannot check.
- **A paraphrase presented as the user's words.** Quotation marks mean the sentence was said;
  paraphrase is marked as paraphrase.
- **Process narration.** "Next I will ask you three questions" describes the session, not the
  thought.

## 4. Lint before closing

Run these five over `summary.md` and `README.md`; each is a mechanical read, not a judgement.

1. Any sentence containing "should", "must" or "recommend" — advice entered.
2. Any negative sentence whose object is unnamed — the debt is unpaid.
3. Any paragraph of more than three sentences sharing one shape — rotate.
4. Any `[Qn]` that does not exist in `qa.md` — invented provenance.
5. Any term in the text that a non-specialist would have to look up — apply the noun test from the
   skill body.
