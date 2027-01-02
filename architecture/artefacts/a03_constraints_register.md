# Artefact 3: the constraints

Draft 0.2, round 1 review applied. Every row is from the client brief. Where a figure is absent it says so rather
than holding an estimate.

![Constraints remove options](../images/a03.png)

*Constraints remove options*

## Hard constraints

| # | Constraint | Figure | Source | Consequence |
|---|---|---|---|---|
| C-1 | Pre-auth decision inside the SLA | 2 hours | Insurer contracts | The slowest path must be bounded |
| C-2 | Target compliance rate | 98% of requests | Latha Venkatesan, COO | Tail latency matters more than median |
| C-3 | Settlement SLA | 10 working days | Insurer contracts | Batch work is allowed here |
| C-4 | No automated approval of a pre-auth or claim | Absolute | Dr Fatima Sheikh, CRO | Claude recommends only |
| C-5 | Every automated decision explainable to an auditor | Absolute | CRO, internal audit | No uncited answer, no untraced call |
| C-6 | KaveriCore is not modified | Absolute | Prakash Iyer, Head of Technology | All access through one door |
| C-7 | Health data on 1.9m people under DPDP Act 2023 | Legal | Indian law | Logged egress, controlled retention |
| C-8 | Atlantic Crest model calls stay inside India | Contractual | Insurer contract | A second inference path |
| C-9 | No identifiable member data to an unassessed tool | Board AI policy | The board | Assessment before integration |
| C-10 | Correction refund limit | Rs 20,000 | Signed exception, CRO | Limit enforced in code, identity first |
| C-11 | On-call capacity | 1 engineer at a time, 14 total | Kaveri | Must be runnable at 3 a.m. with a runbook |

## Soft constraints

| # | Constraint | Source |
|---|---|---|
| S-1 | Nurses must trust the summaries and see the clause behind each | Dr Meera Nair |
| S-2 | Fewer repeat member contacts | Arul Selvam |
| S-3 | A member who asks for a person gets one | Arul Selvam |
| S-4 | Staff stop retyping what documents already say | Latha Venkatesan |
| S-5 | Thin margin per claim, and insurers pushing prices down | The brief |

## What binds what

| Path | Binding constraint |
|---|---|
| Pre-auth summary and investigation | Quality, then the 2-hour SLA |
| Member desk | Latency. A member is waiting |
| WhatsApp triage | Cost at 4,500 messages a day |
| Nightly extraction | Cost. Nothing is waiting |
| Bill audit | Reproducibility. It is money |
| Tariff review | Completeness. A missed source is a wrong conclusion |

Naming the binding constraint per path is what makes the model tier decision arguable instead
of a preference. See D-08.

## The figures nobody has given

| # | Missing figure | What it blocks |
|---|---|---|
| O-1 | Sahaya's share of the 2-hour SLA | Any latency budget per step |
| O-2 | Per-insurer spend ceiling, in rupees | The cost half of every model choice |
| O-5 | Member desk latency bar | Desk tier selection |
| O-4 | Retention periods for **every store** holding identifiers, traces among them. The full inventory is artefact 21 | The compliance control set |

An architecture signed off without O-1 and O-2 is signed off on quality grounds alone.

## Constraints missed in the first draft, added in round 1

Each of these is named in the client brief and the first draft did not carry it. That is the
first draft's fault, not the brief's.

| # | Constraint | Source | Where it now lives |
|---|---|---|---|
| C-12 | Refunds must be idempotent | Brief section 5, item 9 | D-17 |
| C-13 | A circuit breaker in the gateway | Brief section 5, item 9 | Deployment section 8 |
| C-14 | Per-insurer budgets **and quotas** | Brief section 5, item 9 | Deployment section 6 |
| C-15 | An exfiltration allowlist | Brief section 5, item 12 | Artefact 15 |
| C-16 | Scoped agent identities, secrets from a store, an audit log | Brief section 5, item 12 | D-18, artefact 14 |
| C-17 | A red-team suite that runs in CI | Brief section 5, item 12 | Artefact 15 |
| C-18 | A compliance control set for DPDP **and** the HIPAA-style terms | Brief section 5, item 14 | Artefact 14, open on O-6 |
| C-19 | SLOs, drift alerts and a cohort analysis | Brief section 5, item 11 | Artefact 16 |
| C-20 | A second identifier when several members match | Brief section 5, item 3 | D-18 |
| C-21 | Errors carry category and retry guidance | Brief section 5, item 7 | New artefact needed. See a17 |
| C-22 | Everything runs locally. No production hosting | Brief section 6 | D-19 |
| C-23 | Sahaya never changes a claim's state | Brief section 6 | D-19, application section 6 |

## One inconsistency inherited from the brief

The brief says Sahaya's member desk may refund a correction, and it also says Sahaya never
moves real money, the refund path moving money only inside the stand-in. Both are true at once
because the build is local and the money is synthetic. This artefact records that the
**production** version of that exception would need its own approval, and nothing in this set
establishes one.
