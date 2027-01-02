# Artefact 4: what success means, and how it is measured

Draft 0.2, round 1 review applied. Written before the build, on purpose. See D-16.

![The target hung before the work](../images/a04.png)

*The target hung before the work*

## The one number the project is judged on

Pre-auth decisions inside 2 hours, for 98 per cent of requests. Today the median is 4 hours
and the 92nd percentile is 19 hours.

That is a business measure, not a model measure, and it moves for reasons Sahaya does not
control, such as a hospital being slow to send a missing document. So it is measured, and it
is never the only thing measured.

## What each capability is measured by

| Capability | Primary measure | Failure that matters most |
|---|---|---|
| Pre-auth summary | Missing-documents recall; clause accuracy | A missing document not listed. The nurse chases nothing and the clock runs |
| Pre-auth investigation | Agreement with the nurse's own finding | A confident recommendation resting on a clause that is not in the wording |
| Bill audit | False positives per flag category, against the auditors' bar | Over-flagging. It destroys trust faster than under-flagging |
| Claim extraction | Field accuracy by document type and field | A wrong figure entered with high confidence |
| Member desk | Correct-first-time rate; escalation on the right triggers | Answering instead of escalating |
| Policy Q and A | Clause correctness; honest refusal rate | Inventing a clause |
| Tariff review | Source coverage; every figure attributable | A section silently thin because a source was down |
| WhatsApp triage | Intent accuracy at 4,500 a day | Cost per message quietly rising |

## How each is graded

| Method | Used where | Why |
|---|---|---|
| Code check | Arithmetic, schema conformance, clause existence | Deterministic facts should never be graded by a model |
| Golden set with human labels | Summary, extraction, audit | Nurses and clerks already know the right answer |
| Model as judge | Summary quality, desk answers | Must agree with human labels on at least 85 per cent of cases before it is trusted |
| Business measure | Turnaround, repeat contacts, clerk queue depth | What the sponsor actually asked for |

A clause that does not exist in the wording is a code check, never a judgement. That is the
cheapest and strongest check in the whole suite.

## The gates

1. A golden-set regression blocks a merge.
2. A new capability ships with its evaluation target or it does not ship.
3. A judge is re-checked against human labels whenever its prompt changes.
4. A model pin moves only with a regression run attached.

## What a passing suite does not prove

A suite that passes everything is evidence that the suite is narrow at least as often as it is
evidence that the system is good. So the charter includes a standing task: when the suite
passes completely, the next work is to find what it is not testing, not to celebrate.

## Open

O-1 and O-2 again. Without Sahaya's share of the SLA there is no latency threshold to test
against, and without the spend ceiling there is no cost threshold.

## Acceptance criteria, added in round 1

The first draft named measures and gates and gave no thresholds, which makes a gate
unenforceable. Thresholds are of three kinds and only one of them is the architect's to set.

| Kind | Who sets it | Status |
|---|---|---|
| Statistical adequacy: sample size, trials per case, variance, what counts as a real difference | The architect, from the experiment design | Owed. Named below |
| Clinical and business acceptance: what accuracy a nurse will act on, what false-positive rate an auditor tolerates | Dr Meera Nair and the audit team | **Must be asked for.** Not invented here |
| Cost and latency thresholds | Derived from O-1 and O-2 | Blocked on those |

**The experiment design this charter owes.** Paired comparison of candidate against incumbent on
the same cases, several trials per case because the same input does not give the same output,
a stated sample and cost budget, and a reported uncertainty rather than a single score. A
comparison of two configurations on one run each is not evidence, and a gate built on it will
pass noise.

**Judge bias, which the first draft did not address.** A model judge carries known biases:
position, verbosity, self-preference, and drift as prompts change. So the judge is checked for
agreement with human labels, checked again on every prompt change, and its rubric states what
counts as wrong rather than asking whether an answer is good. Agreement is reported as a figure
with its sample, not as a claim.

**Escaped-failure analysis.** When a failure reaches a user, the question asked is which metric
dimension the suite was not measuring. That question is asked in writing, and the answer adds a
case to a golden set. A suite that passes everything is a suite to go and break.
