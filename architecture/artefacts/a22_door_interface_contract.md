# Artefact 22: the door's interface contract

Draft 0.1, written in round 2. Round 1 raised it as I-21, round 2 as R2-I05, and artefact 17
listed it as owed. It is an architecture obligation, not build detail, because every reliability
claim in this set rests on it. It is also CCAR-F objective 2.2.

![Two silences that mean opposites](../images/a22.png)

*Two silences that mean opposites*

## Why an error needs a category

An agent that receives "Operation failed" cannot decide anything. It does not know whether to
retry, to ask the member for something, to escalate, or to report that there is nothing to find.
So every error carries a category, a retry flag and a human-readable reason.

| Category | Means | Retryable | What the agent does |
|---|---|---|---|
| `transient` | Timeout, dependency unavailable | Yes, inside the deadline | Retry, then degrade honestly |
| `validation` | The input is malformed | No | Fix the call. It is a defect |
| `not_found` | The identifier does not exist | No | Say so. Do not guess |
| `empty` | The query succeeded and matched nothing | No | **This is a result, not a failure** |
| `permission` | The requester is not entitled | No | Request verification, or escalate |
| `business` | A policy rule refuses it, such as the refund limit | No | Explain it to the member in its own words |
| `conflict` | Idempotency or concurrency | No | Read the outcome. Never repeat the operation |

The distinction between `empty` and `not_found` and `transient` is the one that changes answers.
"No claims found" and "the claims service did not answer" produce the same silence and mean
opposite things, and an agent that conflates them will tell a member they have no claims.

## The shape of every tool

| Element | Rule |
|---|---|
| Name | Says what it does and what it does not. `member_claims` is not `claim_progress` |
| Input | Typed, with the format stated. A policy number carries slashes, which is a real bug this lab already hit |
| Output | A closed schema. No free-form mapping, because the structured-output path refuses one |
| Truncation | If a result is trimmed, the result **says so** and says how many rows exist |
| Refusal | Carries a category from the table above |
| Version | Pinned. A tool's shape changing under an agent is a silent behaviour change |

## Descriptions, and why they are part of the architecture

A tool description is the mechanism the model uses to choose. Two tools whose descriptions
overlap get confused, and this lab has already measured that: a misrouting between claim and
pre-auth lookups ran at one in five until the tools were renamed, split and re-described.

So each description states its purpose, its input format, an example query, its edge cases, and
when to use it **rather than** the nearest similar tool. That last clause is the one usually
missing and the one that does the work.

## The recommendation contract

The pre-auth recommendation is the most consequential object in the system and it needs its own
shape.

| Field | Rule |
|---|---|
| Verdict | From a closed set. Never free text |
| Payable figure | Computed in code, to the paisa, never by the model |
| Each deduction | Carries its clause, and the clause must exist in that policy's wording |
| Clause reference | Policy, product, version and effective date. A clause number alone is ambiguous across four insurers |
| Missing documents | A list, possibly empty. Empty means checked, not unchecked |
| Could not check | An explicit list. The absence of a concern is not the same as not having looked |
| Confidence | Per field where a clerk queue depends on it |
| Version | The recommendation's own version, so the human decision can be tied back to what it saw |
| Approval | No field exists. The object cannot express one |

The last two rows are round 2's findings. The version is what links the nurse's recorded
decision in KaveriCore back to the recommendation she actually read. Without it, nobody can
later say which recommendation a decision rested on, and every audit and every measurement of
agreement is guesswork.

## Reading the decision back

Sahaya does not write the decision. It still has to **know** it, to measure turnaround and
agreement. So the door exposes a read: for a pre-auth, the recorded decision, the deciding
person, the decision time, and which recommendation version was current when it was made.

That read is the measurement path for the project's one number. An earlier draft moved the
decision out of Sahaya and did not put this back, which left the SLA unmeasurable.

## Tests this contract owes

Each category returned and handled correctly. An empty result distinguished from a missing one
and from an unavailable service. A truncated list that declares its truncation. A policy number
containing slashes. A clause cited against the wrong product version. A recommendation that
attempts to express approval. A decision read back and matched to its recommendation version.
