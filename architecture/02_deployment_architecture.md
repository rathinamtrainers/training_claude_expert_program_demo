# Sahaya: deployment architecture

Version 0.4. 2 January 2027. Rounds 1, 2 and 3 applied.
Status: draft. Reviewed three times by GPT-6 Astra. Not signed off.

![The build and the reference design](images/d06.png)

*The build and the reference design*

## 0. The two things this document describes, and the line between them

An earlier draft of this document blurred them, which was its worst fault. They are separated
here and they stay separated.

| | **The build** | **The reference design** |
|---|---|---|
| What it is | What is actually built and run | What Kaveri's platform team would stand up |
| Where it runs | A laptop, Docker Compose, GitHub Actions | Not built. Argued on paper |
| Claims system | Seeded stand-in, SQLite, API v2 and v3 | The real KaveriCore, **read-mostly** through the door: claim state is never written, and the only writes are Sahaya's own recommendation and escalation |
| Data | Synthetic throughout | Live member data |
| Capacity and SLA | Modelled and load-tested locally | The model's conclusions, applied |
| Status | Real | A design, with its assumptions named |

This is the client brief's own boundary: "Everything runs on a laptop, in Docker Compose and
in GitHub Actions. Scale, capacity and SLA figures are modelled and load-tested locally."
Nothing below claims a live data centre, and where a figure is modelled it says so.

**And one rule holds in both columns.** Sahaya never changes a claim's state. The permitted
writes are its own recommendation, an escalation, and the correction refund, which moves money
only inside the stand-in.

## 1. What this document is

Where Sahaya runs. The environments, what is deployed into each, which runtime the agents use,
how credentials are held, how capacity is established, what happens when something fails, and
how a change reaches production.

`01_application_architecture.md` says what Sahaya is. Reasoning is in `03_decision_register.md`
as `D-nn`.

## 2. What decides the deployment, before any product is named

1. **Atlantic Crest requires every model call on its members' data to stay inside India.** One
   of four insurers. So there must be an India-confined inference path, and a way to know a
   request carries that insurer's data before the call is made.
2. **Health data on 1.9 million people under the DPDP Act 2023.** Custody, logging and
   retention are design obligations, not features.
3. **No identifiable member data to an unassessed tool, and audit will want evidence.** Every
   egress needs a record and an allowlist.
4. **Hosted Managed Agents are not eligible for HIPAA, and two insurers write HIPAA-style
   terms.** This is the reason the agent runtime is self-hosted. See D-14.
5. **Kaveri has 14 engineers, one on call.** Joseph Thomas asked for something runnable at 3
   a.m. with a runbook.
6. **KaveriCore is a vendor system and is not modified.**

## 3. The inference paths, and the unresolved problem in the second one

Two paths, the second existing only because of the residency rule.

| Path | Used for | Status |
|---|---|---|
| Primary: Claude API | Nilgiri General, Vaigai, Lakeshore Mutual members, and work carrying no member data | Decided |
| India-confined: Amazon Bedrock, ap-south-1 | Any request carrying Atlantic Crest member data | **Decided in principle, not yet validated.** See below |

### The problem, stated rather than hidden

A Mumbai endpoint is not by itself proof of India-confined processing. Bedrock distinguishes
in-region interfaces, geographic routing and **global** routing, and a model may be available at
an endpoint only through a routing mode that does not confine processing to that geography. The
reasoning tier currently pinned for pre-auth is the case in point: its availability through
Mumbai may be by global routing, which would not satisfy the contract.

So this path is a **requirement to validate**, not an answer. What has to be recorded before it
can be signed off:

1. The exact model ID used on the India path, per capability.
2. The endpoint, interface and inference profile, with global and cross-region profiles
   explicitly disallowed.
3. The processing destinations that configuration actually permits.
4. Measured quality on the same golden sets as the primary path, because a different model is a
   different system.
5. What happens on the day no compliant model is available. The answer is a human path, and it
   is specified rather than named: the case goes to a designated pre-auth queue for that
   insurer, carrying what Sahaya did and did not read, with an acknowledgement required inside a
   stated time and a second escalation if it is not acknowledged. A silent fallback to a
   noncompliant route is never permitted, and neither is an alert with nobody assigned.

Carried as open item O-3, raised from a risk to a blocker.

### Routing is by data, not by request

The earlier draft said the gateway "falls back" to the India path for Atlantic Crest members.
That wording was wrong in two ways and both are corrected.

**It is not a fallback.** Fallback implies the primary was tried first, which would be the
breach itself. India-confined routing is the **initial and only** route for that data.

**It is not per member.** The rule covers every model call on that insurer's data, and plenty of
calls carry such data without one member ID to route on: a tariff brief drawing on claim
history, an evaluation judge reading stored outputs, a mixed-insurer batch, a resumed session.
So residency is a **label on the data**, attached where the data is read and carried through
retrieval, synthesis, evaluation, batch and session state. Mixed or unknown means model egress
stops until a compliant route is known. A request whose residency label cannot be established
is refused, not guessed.

The hosted claude.ai Projects are a separate boundary and not inside this rule: they are
assessed surfaces used on synthetic material only, and they do not pass through the gateway.
Saying the gateway handles every model call was too broad, and that sentence is corrected in the
application document too.

## 4. The environments

| | Development | Test | Production reference |
|---|---|---|---|
| Who uses it | The 14 engineers | CI and the eval suite | Kaveri's operations staff |
| Where | Laptop, Docker Compose | GitHub Actions | Not built |
| Claims system | Seeded stand-in | Seeded stand-in | Real KaveriCore, through the door |
| Data | Synthetic | Synthetic | Live |
| Model paths | Primary, and the India path exercised against the stand-in | **Both**, including the India path and its failure behaviour | Both, routed by data label |
| Fault injection | Available | On by default | Refused |
| Who may deploy | Any engineer | CI | CI, after a named approval |

The India path is exercised in test, not only in the reference design. An earlier draft tested
the primary path alone, which left the only residency-sensitive path untested. A control never
exercised is a control nobody should believe.

## 5. What runs where

| Component | In the build | In the reference design |
|---|---|---|
| Sahaya Console | Container, one instance | Two instances behind a load balancer |
| Capability services | Containers | Scaled per capability, live and batch pools separate |
| sahaya-gateway | Container. The only model credential holder | Replicated, same rule |
| kavericore-mcp | Container, Streamable HTTP | Same, against real KaveriCore, read-mostly |
| Policy library and local index | Volume plus index | Same. The index is local by design |
| Agent runtime | Self-hosted harness | Self-hosted harness. D-14 |
| Batch extraction | Scheduled job against the stand-in | Scheduled nightly job |
| Observability | Collector, traces, metrics, dashboards | Same, with retention controls |
| Claude Code | Engineer machines and CI | Never in the request path |

## 6. Capacity, and how it is established

This is modelled and load-tested locally, which is what the brief asks for. What an earlier
draft called capacity was a headcount, and a headcount bounds service, not demand.

### The inputs the model needs

| Input | Known? |
|---|---|
| Claims received per day | Yes, about 11,000 |
| Member contacts per day, all channels | Yes, about 4,500. The share reaching the desk agent is **not** known |
| Pre-auth requests per day | **Not stated.** A share of claims, to be modelled |
| Arrival distribution and peak hour | **Not stated.** Admission hours are bursty |
| Bundle size distribution | Partly. 70 per cent are scanned |
| Human handling time per step | **Not measured** |
| Provider concurrency and quota | **Not established.** O-12. Artefact 20 shows this is the single most important unknown |
| Nightly extraction volume | 600 in the synthetic set |

Six of those are unknown. **Artefact 20 is the model**, with every parameter given a range, the
arithmetic worked, the binding constraint identified and the load test specified. Its headline
conclusion is uncomfortable and is offered for argument: across most of the parameter space the
doctor review step binds, not Sahaya, so reducing the share of cases needing a doctor is worth
more than reducing Sahaya's own latency.

### The SLA clock

The two-hour SLA is end to end and includes human queues. Artefact 20 carries the whole clock,
stage by stage, and shows that across the assumed ranges Sahaya's own time is never the problem:
between 94 and 111 minutes of the two hours remain available for queueing after every step is
paid for. The deadline is lost in queues, which is what a 19-hour 92nd percentile already says.

### Separation and admission control

The live path and the batch path have separate pools, so a nurse never queues behind the
night's backlog. Separation of containers does not by itself reserve shared gateway or provider
capacity, so the gateway reserves a live-work share and applies admission control: when the
reservation is exhausted, batch work is shed before live work, and new work is refused rather
than queued past the deadline.

## 7. Credentials and identity

**The gateway is the only holder of a model credential.** Surfaces hold their own session keys,
which authenticate a person and reach neither a model nor a record.

| Secret | Held by | Readable by | Rotation |
|---|---|---|---|
| Model credential, primary path | Secret store | Gateway process | Scheduled, and on compromise |
| Model credential, India path | Secret store | Gateway process | Scheduled, and on compromise |
| KaveriCore credentials | Secret store | kavericore-mcp | Vendor's cycle |
| Insurer portal credentials | Secret store | That caller | Scheduled |
| Console session keys | Secret store | The Console | Scheduled |

No credential in a repository, in a log or in a trace. No production credential on a developer
machine: they are issued only to deployed services, from the store, and never to a person. The
absence of production data on that machine removes the motive, not the capability.

**Authorisation is not the tool list.** An agent's tool list shapes what a model will choose. It
does not stop a compromised client calling the MCP service directly. So the door enforces its own
scope per request: which member, which insurer, which operation, independent of the caller's
prompt. Details in artefact 14.

## 8. What happens when something fails

| Failure | Response | Never |
|---|---|---|
| Rate limited, 429 | Bounded backoff inside a deadline | Retry past the request's deadline |
| Overloaded, 529 | Bounded retry, then fail honestly | Degrade the model silently |
| Invalid request, 400 | Alert. It is a defect | Retry |
| Broken stream | Restart, inside the deadline | Return a partial answer as whole |
| Refusal | Its own class, with a configured fallback | Present it as content |
| Repeated dependency failure | Circuit breaker opens, work sheds to the human path | Keep hammering a dead dependency |
| KaveriCore unreachable | Say the record could not be read | Guess the figure |
| Policy source unreachable | See the next section | Answer anyway |
| A researcher fails | Brief arrives, that section marked thin | Drop it silently |
| Budget exhausted | Refuse new work for that insurer, alert | Keep spending |
| Deadline approaching with no answer | Hand the case to a named queue before the remaining time falls below the human handling time, with an acknowledgement requirement and a second escalation if unacknowledged. Artefact 20 | Alert and wait |

The last row is the one that matters most and it was missing from the earlier draft. An alert
does not get a patient a decision. Every retry and every breaker sits inside a deadline, and
when the deadline is at risk the work goes to a human with time left to act.

### Source outage and the grounded-answer rule, reconciled

An earlier draft said a policy answer arrives with its section "marked thin" when a source is
down. That contradicted the grounded-answer rule, and the contradiction is resolved in favour of
the rule.

- **A policy question** whose wording cannot be read is **not answered**. It reports that the
  wording could not be read. There is no thin policy answer, because a clause is either cited or
  it is not.
- **A tariff brief**, which is a synthesis over several sources, may arrive with a section
  marked thin, naming what was tried and what is missing.

The difference is that a brief is an assembly of evidence and a policy answer is a citation.
Partial evidence is honest. A partial citation is not.

## 9. Recovery

| Concern | Position |
|---|---|
| In-flight work when a service restarts | Durable queue for batch, deadline-bounded retry for live, no silent loss |
| Refund in flight when a response is lost | Idempotency key. See D-17 |
| Eval or batch interrupted | Resumable from its record, no double submission |
| Recovery objectives | Stated per path in the capacity model, tested in the load test |
| Restore and replay | Exercised against the stand-in, because production is not built |

## 10. The pipeline

1. An engineer works in Claude Code on the `sahaya` repository.
2. A pull request runs tests, then the evaluation suite, then headless Claude review on the
   diff, in shadow mode first and gating afterwards.
3. A second, independent instance reviews without the author's reasoning.
4. The eval gate must pass. A golden-set regression blocks the merge.
5. A named person merges. Never automatic.
6. Deploy to test. There is nothing beyond test to deploy to: the production arrangement is a
   reference design and is not built. Round 2 caught this step contradicting its own definition.
7. Model pins, prompt versions and plugin versions move as part of the change, under review.

## 11. Observability

Artefact 16 carries the signals, the thresholds and the alerts. Two rules belong here. Every
claim in section 8 is measured, or it is an intention. And the handover pack owes a runbook per
alert, with triage, escalation and rollback, because one person is on call.

## 12. Open questions

| # | Question | Raised to |
|---|---|---|
| O-1 | Sahaya's share of the 2-hour SLA | Blocks capacity sign-off |
| O-2 | Per-insurer spend ceiling in rupees | Blocks budget enforcement |
| O-3 | An India-confined, supported model configuration | **Blocker.** See section 3 |
| O-4 | Retention for every store holding identifiers, not only traces | Blocks the compliance control set |
| O-5 | Member desk latency bar | Blocks desk tier choice |
| O-6 | What the HIPAA-style terms require beyond residency | Blocks the compliance claim |
| O-7 | Share of the 4,500 daily contacts that reaches the desk agent | Blocks capacity |
| O-8 | Pre-auth requests per day, and their arrival distribution | Blocks capacity |
| O-9 | How many distinct policy wordings, not insurers | The cache plan |
| O-10 | Share of **pre-auth bundles** that arrive scanned, as against claims overall | Extraction and redaction load |
| O-11 | The baseline does not reconcile: a 4-hour median against a 2-hour SLA implies far more than one miss in five | Every improvement claim |
| O-12 | Provider concurrency available to Sahaya, on each path | **Blocker for capacity.** Artefact 20 |
| O-13 | Whether the Batch API is eligible for the HIPAA-style terms, as hosted Managed Agents are not | The nightly extraction path. Raised in round 3 |


## The diagrams

![Two inference paths](images/d07.png)

*Two inference paths*

![What happens when it fails](images/d08.png)

*What happens when it fails*
