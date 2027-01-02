# Artefact 16: instrumentation, monitoring and reliability controls

Draft 0.2, round 1 review applied.

![Quiet degradation](../images/a16.png)

*Quiet degradation*

## The rule

Every claim this architecture makes about its own behaviour must be measurable, or it is an
intention. The failure table in the deployment document is only true if each row is observed.

## What is instrumented

| Signal | Granularity | Why it exists |
|---|---|---|
| Distributed trace | Per request, across Console, gateway, capability, door | A multi-step failure is not findable in logs |
| Tokens and cost | Per call, tagged by insurer, capability, path and model | The budget is per insurer, so the measure must be |
| Cache hit rate | Per stable prefix | A broken cache looks like nothing, and costs money |
| Pre-auth turnaround | End to end, by percentile | It is the number the project is judged on |
| Clerk queue depth | Per document type and field | Tells whether review shrank or merely moved |
| Confidence distribution | Per field | Calibration drift is invisible otherwise |
| Error class counts | 429, 529, 400, timeout, broken stream, refusal | The failure table, made real |
| Tool selection per agent | Per call | Catches an agent working around a missing tool |
| Member data egress | Every crossing | Internal audit will ask for evidence. C-9 |
| Refund gate activations | Every block and every pass | The signed exception needs a record |

## The reliability controls

| Condition | Control |
|---|---|
| Rate limited | Backoff and retry, inside the gateway |
| Overloaded | Retry, then fail honestly |
| Invalid request | Alert. It is a defect |
| Broken stream | Restart the call |
| Refusal | Its own class, with a fallback where configured |
| Policy source unreachable | **Do not answer.** Report that the wording could not be read. A citation is whole or it is absent |
| A research source unreachable | A brief may arrive with that section marked thin, naming what was tried |
| Budget exhausted | Refuse new work for that insurer and alert |
| Turnaround drifting toward the SLA | Alert before the breach, not after |

## The monitoring gap this plan exists to prevent

The characteristic failure of a system like this is not an outage. It is a quiet degradation:
the cache stops being hit, or confidence drifts, or one researcher has been failing for three
weeks and every brief has been quietly thin. None of those page anybody. All of them are
visible in the signals above, and only if somebody looks.

So two of these signals get a threshold and an alert rather than a dashboard: cache hit rate,
and per-capability error class counts. A dashboard nobody opens is not monitoring.

## What the on-call person needs

Joseph Thomas asked for something he can run at 3 a.m. with a runbook. That means, for each
alert above, one page saying what it means, what to check, and what to do. The runbook is a
deliverable of the build stage, not this one, but the alert list here is what it is written
against.

## Open

O-4, retention for traces holding member identifiers. The trace is the most useful debugging
artefact and the one most likely to contain a member's name.

## Added in round 1: thresholds, SLOs and the handoff

Naming a signal is not monitoring. The first draft named signals and set two alerts, which is
not an operational design.

| Signal | SLO or threshold | Action on breach |
|---|---|---|
| Pre-auth turnaround, 98th percentile | The SLA, minus Sahaya's share. Blocked on O-1 | Alert before the breach, escalate the case to a person with time left |
| Cache hit rate per prefix | A floor set from the first month's measurement | Diagnose among: content moving in the prefix, entries expiring between requests, a prefix below the minimum cacheable length, and parallel requests racing before the first write lands. Only the first is a defect |
| Error rate per class, per capability | A ceiling per class | Breaker, then the human path |
| Judge agreement with human labels | A floor, stated with its sample | Stop trusting the judge. Re-label |
| Confidence calibration drift | A drift bound per field | Diagnose first: a changed document mix, a changed prompt, or a changed model are three different causes with three different answers. Retuning the threshold is right only for the first |
| Clerk queue depth | A ceiling, from staffing | Add reviewers, or narrow what is queued by improving calibration. **Never shed to batch:** the queue is fields below the confidence threshold, and batching them adds latency to exactly the work a human is waiting to clear |
| Budget and quota consumption | Per insurer, blocked on O-2 | Refuse new work, alert |
| Egress outside the allowlist | Zero | Block and page |
| Refund gate passes versus ledger entries | They reconcile exactly | Page. A mismatch is money |

**Cohort analysis, which the brief requires and the first draft omitted.** Accuracy is reported
by cohort, not only in aggregate: by insurer, by hospital, by document type, by whether the
bundle was scanned. An aggregate figure hides a cohort the system is bad at, and a cohort the
system is bad at is a group of real members.

**The operational handoff.** One page per alert above: what it means, what to check, what to do,
what to roll back, and who to wake. Plus recovery objectives per path, and evidence that a
restore was tested. The handover pack owes this. It is the difference between a system Joseph
Thomas can run and a system he inherits.
