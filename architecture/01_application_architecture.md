# Sahaya: application architecture

Version 0.4. 2 January 2027. Rounds 1, 2 and 3 applied.
Status: draft. Reviewed three times by GPT-6 Astra. **Not signed off**, and the reviewer's
disposition is that it is ready for a human design review with its blockers attached, not for
approval.

![The five layers](images/d03.png)

*The five layers*

**One specification.** Round 2 found corrections sitting beside the statements they corrected.
Round 3 found thirteen questions still answered two ways, mostly where the round 2 artefacts
added detail that the older tables then contradicted. Those thirteen are now reconciled. The
claim that every correction had been made in place was itself premature, and is not repeated:
where this set still disagrees with itself, a reviewer should treat the **artefact** as the
specification and the headline table as a summary of it.

**Scope of this document.** Sahaya is built and run entirely on a laptop, in Docker Compose
and in GitHub Actions, against a seeded stand-in for the claims system, on synthetic data.
That is the client brief's own boundary (`../project/project_brief.md` section 6). Where this document
describes a production arrangement it is a **reference design**, argued from data and marked
as such, never a live environment. Sahaya never changes a claim's state anywhere.

## 1. What this document is

This document says what Sahaya is. It names the layers, what sits in each, where the trust
boundaries fall, and how one claim travels from a hospital bundle to a settled payment.

It does not say where Sahaya runs. That is `02_deployment_architecture.md`. It does not say
why each choice was made. That is `03_decision_register.md`, and every numbered decision
below is cited as `D-nn` so a reader can go and find the reasoning.

## 2. The problem in one paragraph

Kaveri Health Assurance administers health policies for four insurers. It serves 1.9 million
members through 2,400 network hospitals. It receives about 11,000 claims a day, 70 per cent of
them as scanned PDF bundles, and about 4,500 member contacts a day. Its insurers require a
pre-authorisation decision within two hours. Kaveri misses that on about one request in five,
and each miss carries a contractual penalty. It has 46 nurses and 9 doctors on pre-auth and
cannot hire its way out. Sahaya exists to get the decision inside the SLA and to stop staff
retyping what the documents already say.

## 3. The constraints the architecture is built to

These are not preferences. Each one removed an option.

| Constraint | Source | What it rules out |
|---|---|---|
| Pre-auth decision inside 2 hours, for 98% of requests | Insurer contracts, Latha's brief | Any design whose slowest path is unbounded |
| No automated step approves a pre-auth or a claim | Dr Fatima Sheikh, Chief Risk Officer | Autonomous approval. Claude recommends; a named person decides |
| KaveriCore is not modified | Prakash Iyer, Head of Technology | Writing to the claims system directly. Everything goes through a door |
| Every automated decision explainable to an auditor | Chief Risk Officer, internal audit | Any answer without a citation or a trace |
| Health data on 1.9 million people under the DPDP Act 2023 | Indian law | Identifiable member data leaving Kaveri unassessed |
| Atlantic Crest members: model calls stay inside India | Insurer contract | A single global inference path |
| Correction refunds to Rs 20,000 only, identity verified first | Signed exception, Chief Risk Officer | A refund path that trusts the prompt |
| 14 engineers, one on call | Kaveri's own capacity | An architecture nobody can run at 3 a.m. |

## 4. The layers

Sahaya has five layers. The rule that decides which layer a thing belongs to is simple: a
layer is defined by what it is allowed to hold.

```
  Layer 1  SURFACES        what a Kaveri person touches
  Layer 2  CAPABILITIES    the seven things Sahaya does
  Layer 3  CONTROL         hooks, budgets, routing, redaction
  Layer 4  ACCESS          the doors to data and to models
  Layer 5  SYSTEMS OF RECORD   KaveriCore, the policy library, the insurer portal
```

### Layer 1, surfaces

| Surface | Who uses it | Holds |
|---|---|---|
| claude.ai Team Projects | Risk, DPO, ops reporting, pre-auth desk | No code. Prompts, knowledge files, one Skill |
| Sahaya Console (FastAPI) | Nurses, doctors, claims clerks | No credentials. Calls the capability layer |
| Member channel | Members, through the desk | No member data of its own |
| Claude Code | Kaveri's 14 engineers | Repository access only |
| GitHub Actions | The pipeline | Tests, evals, pull request review |

A surface holds no model or record credential and no business rule. It holds its own session
keys, which authenticate a person to the Console and reach neither a model nor a record. This is
why a Console bug cannot leak a model key and cannot cause an approval. It is **not** why a
Console bug cannot cause a refund: that is the door's authorisation and the refund gate, which
sit behind the surface and do not trust it.

### Layer 2, capabilities

Seven capabilities. Each is a separate module with its own entry point, its own schema and
its own evaluation target.

| Capability | Pattern | Model tier | Why that pattern (D-nn) |
|---|---|---|---|
| Pre-auth summary | Fixed workflow | Reasoning | Predictable steps, every run the same shape. D-02 |
| Pre-auth investigation | Agent | Reasoning | What to look at depends on what the bundle holds. D-02 |
| Bill audit | Chain, per bill then cross-bill | Reasoning | Arithmetic in code, judgement from Claude. D-03 |
| Claim extraction | Workflow, batch and live | Working | One document in, one record out. D-04 |
| Member desk | Agent with its own loop | Working | A conversation cannot be a fixed chain. D-05 |
| Policy question and answer | Workflow, grounded | Working | One question, one cited answer. D-06 |
| Tariff review | Coordinator with subagents | Reasoning for synthesis, working for researchers | The question decides which sources matter. D-07 |

Two more things run beside the seven. The WhatsApp triage sorts 4,500 messages a day into
eight intents on the triage tier. The evaluation suite is not a capability but it is a
first-class module, because without it nobody knows a change made Sahaya better rather than
different.

### Layer 3, control

This layer is where Kaveri's hard rules live, and it is the layer that exists because a rule
written only in a prompt has a failure rate that is not zero.

| Control | What it does | Which constraint it serves |
|---|---|---|
| Refund gate | Refuses a refund unless it matches an eligible prior deduction, the requester is entitled to it, and the amount is at or under Rs 20,000. A repeat carrying a key already used returns that correction's original outcome and pays nothing | The signed exception, D-17, artefact 18 |
| Identity prerequisite | Blocks the refund tool until the requester has been **authenticated and bound to that member** for the current conversation. A record lookup is not a verification | The signed exception, D-18, artefact 19 |
| Redaction | Strips identifiers before member data crosses to a model | DPDP Act, the DPO |
| Normalisation | Turns Unix times, ISO dates and numeric status codes into one format before the model sees them | Correctness, not policy |
| Injection quarantine | Treats document text as data, never as instruction | Hospital bundles arrive from outside |
| Budget | Enforces a per-insurer spend ceiling | Thin margin per claim |
| Recommendation guard | Blocks any recorded recommendation that claims approval | No machine approves money |

Every row above is enforced in code, not asked for in a prompt. But the table is doing two
different jobs and round 2 was right that calling them all deterministic was too strong.

| Kind | Rows | What it guarantees |
|---|---|---|
| A gate on an operation | Refund gate, identity prerequisite, recommendation guard, budget | Deterministic. The operation cannot happen |
| A transform on data | Redaction, normalisation | Deterministic in mechanism, **not** in coverage. Redaction can miss an identifier, above all in a scanned image |
| A containment | Injection quarantine | Reduces. It marks text as data; it cannot stop text being persuasive |

So the gates are guarantees and the other two are controls with residual risk, which is why
artefact 15 grades them as reduced rather than closed, and why redaction failure has to be
detected rather than assumed.

### Layer 4, access

Two doors and one gateway. Nothing in Layer 2 reaches past Layer 4.

**sahaya-gateway** is the only holder of a model credential in the Sahaya services. Every model
call made by those services goes through it. The assessed claude.ai Projects are a separate
surface on synthetic material and do not pass through it.

It routes by the **residency label carried on the data**, not by a field on the request and not
by configuration. For data labelled India-confined, that route is the initial and only route;
there is no attempt on the primary path first. Unknown or mixed labels stop model egress. It
retries by error class inside a deadline, opens a circuit breaker on repeated dependency
failure, enforces the per-insurer budget and quota, holds the idempotency keys, and records
tokens and cost per insurer and capability. In test it injects faults on purpose: 429, 529, a
broken stream, a refusal.

**kavericore-mcp** is the only door to KaveriCore. It is read-mostly by design. It exposes
member records, policies, policy wording, pre-auth requests and their bundles, claims, claim
progress, hospitals and tariffs. One tool moves money, the correction refund, and the refund
gate sits in front of it.

**The policy library** holds the four insurers' wordings, exclusion tables, tariff
agreements and circulars, with an index over them. It is why an answer can cite a clause.

**The insurer portal** is reached by plain HTTP. It needs no MCP server, and saying so is
itself a decision. D-11.

### Layer 5, systems of record

KaveriCore is Kaveri's own vendor claims system, not an insurer's, and it is never modified. Kaveri is a third-party administrator: it administers four insurers' policies and runs KaveriCore itself, which is why Prakash Iyer's condition is that Sahaya does not replace it. Sahaya owns no claims
data. Every figure Sahaya states about a claim is read through the door and is attributable to
a record in KaveriCore.

## 5. The trust boundaries

There are four, and they are not the same as the layer lines.

| Boundary | What crosses it | What must happen at the crossing |
|---|---|---|
| Member data leaving Kaveri | Bundles, records, conversations | Redaction, logging, insurer residency check |
| Untrusted text entering the model context | Hospital bundles, member messages, discharge summaries | Quarantine as data, never instruction |
| A tool call that moves money | The correction refund | Identity verified, amount under the limit, logged |
| A recommendation becoming a decision | The recorded recommendation | A named person presses the button, in KaveriCore, not in Sahaya |
| Any write at all | Recommendation, escalation, correction refund. Nothing else | Claim state is never written. The permitted write list is closed and every addition to it is a decision record |

The third and fourth are the two a reviewer should check first. Both are places where a
probabilistic system touches an irreversible outcome.

## 6. One claim, end to end

A cashless claim at a network hospital. This is the path a reviewer should trace.

1. The hospital sends a pre-auth request. It lands in KaveriCore.
2. A nurse opens it in the Console. The Console calls the pre-auth capability.
3. The capability reads the bundle through kavericore-mcp. Much of the time part of it is a
   scanned page, read by vision. The brief's 70 per cent figure is for claims overall; the share
   for pre-auth bundles specifically is not stated, and the synthetic set mirrors the overall
   figure deliberately. Open item O-10.
4. It pulls the member record, the policy and the policy wording through the same door.
5. Redaction runs before anything crosses to a model.
6. The gateway picks the reasoning tier, applies the insurer's residency rule, and sends the
   request with the stable prefix cached.
7. Claude returns a structured recommendation against a strict schema: the verdict, the
   payable figure, the clause each deduction rests on, the documents still missing, and every
   thing it could not check.
8. The recommendation guard refuses anything that claims approval.
9. The nurse reads it, sees the clause behind each line, and either presses the button or
   sends it to a doctor.
10. The nurse records the decision **in KaveriCore directly, as they do today**. Sahaya does
    not write it. Sahaya writes only its own recommendation and its escalation, through the
    door, and never a claim state. This is the client's rule and it is absolute: the one
    Sahaya write that moves anything is the correction refund, and that moves money only
    inside the stand-in. The trace, the tokens and the cost are recorded on Sahaya's side.
11. After discharge, the bill and the discharge summary arrive. Extraction turns the summary
    into a claim record. Fields below the confidence threshold go to a clerk queue rather than
    into the record.
12. The bill audit runs: arithmetic in code, judgement from Claude, every flag carrying its
    clause.
13. Settlement is a person, on the audited figures.

Step 10 is the step a reviewer should check hardest, because it is where an earlier draft of
this document was wrong. It said the decision was written to KaveriCore by Sahaya. It is not.
A recommendation and a decision are different objects with different authors, and conflating
them would have put a claim-state write inside a system that is forbidden one.

Steps 5, 8 and 13 are the three an auditor will ask about. That is why they are numbered
separately rather than folded into their neighbours.

## 7. What the architecture deliberately does not do

- It does not replace KaveriCore, and it does not write to it except through the door.
- It does not approve anything.
- It does not hold claims data of its own. It does hold state of its own: case files, named sessions, budget counters, idempotency keys and the correction ledger. Artefact 11 names the owner of each.
- It does not put a model or record credential anywhere above Layer 4. Surfaces hold only their own session keys.
- It does not use one model for everything, and it does not use the largest model everywhere.
- It does not put the four policy wordings behind retrieval, because the question names the policy. The index itself is built, and the tariff agreements go through it. D-10.

## 8. Open questions in this draft

These are named rather than answered, because answering them needs a number nobody has yet.

1. The 2-hour SLA is a turnaround for the whole pre-auth, of which Sahaya is one part. What
   share of that budget is Sahaya allowed? Not stated anywhere.
2. The per-insurer budget ceiling has no figure. The margin per claim is described as thin and
   never quantified.
3. Whether the member desk's answer latency has a stated bar, or only a human expectation.
4. Whether the two US-owned insurers' HIPAA-style terms impose anything beyond the Atlantic
   Crest residency rule.
5. The share of pre-auth bundles, as opposed to claims overall, that arrive scanned.

Each of these is carried into the decision register as an open item, not smoothed over.


## The diagrams

![The four trust boundaries](images/d04.png)

*The four trust boundaries*

![One claim, end to end](images/d05.png)

*One claim, end to end*
