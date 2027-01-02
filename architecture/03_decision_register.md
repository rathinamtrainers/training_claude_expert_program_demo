# Sahaya: architecture decision register

Version 0.4. 2 January 2027. Rounds 1, 2 and 3 applied.
Status: draft. Reviewed three times by GPT-6 Astra. Not signed off.

![Anatomy of a decision record](images/d02.png)

*Anatomy of a decision record*

## How to read this

One record per decision. Each names the options that were really available, the constraint
that settled it, what the choice costs, and what would make us revisit it. A record with no
rejected option is not a decision. It is a description.

The two architecture documents cite these as `D-nn`.

Status values: **decided** means the reasoning is complete and a reviewer can argue with it.
**Open** means the decision cannot be made without a number nobody has supplied.

---

## D-01 Which steps are Claude's, which stay with people

**Status:** decided.

**Options.** (a) Claude decides pre-auth and a person audits a sample. (b) Claude recommends
and a named person decides every case. (c) Claude only reads documents and people do all
judgement.

**Decision.** (b).

**What settled it.** The Chief Risk Officer's requirement, stated as a condition not a
preference: no automated step approves a pre-auth or a claim. Option (a) is ruled out by it.
Option (c) does not reach the SLA, because the retyping is where the hours go.

**Cost.** The nurse and the doctor stay in every loop, so the ceiling on throughput is still
46 nurses and 9 doctors. Sahaya shortens each decision; it does not remove it.

**Revisit when.** The risk position changes, or a measured sample shows the recommendation is
accurate enough that the board wants to discuss a narrower human step. Not before.

---

## D-02 Pre-auth: workflow, agent, or both

**Status:** decided.

**Options.** (a) One agent for the whole pre-auth. (b) One fixed workflow. (c) A workflow for
the summary and an agent for the investigation.

**Decision.** (c).

**What settled it.** The two jobs have different shapes. Summarising a bundle is the same
steps every time, so a workflow is cheaper, more predictable and easier to evaluate. Deciding
what else to look at depends on what the bundle turned out to hold, which a fixed chain cannot
express.

**Cost.** Two code paths and two evaluation targets instead of one.

**Revisit when.** Measurement shows the summary workflow is being bypassed in practice, or the
investigation agent never strays from one sequence.

---

## D-03 Bill audit: where the arithmetic lives

**Status:** decided.

**Options.** (a) Claude computes the payable figure. (b) Arithmetic in code, judgement from
Claude. (c) Arithmetic in code, judgement also in code, as rules.

**Decision.** (b).

**What settled it.** A payable figure is money, and it must be reproducible to the paisa and
explainable to an auditor. A model is the wrong tool for arithmetic that must not vary. But
whether a consumable is payable under a clause is judgement, and a rule table for that is a
table nobody can maintain across four insurers' wordings.

**Cost.** The split has to be maintained. A rule that drifts into the prompt is a silent
regression.

**Revisit when.** Never for the arithmetic. For the judgement, if a measured set shows a rule
table matches the model on the cases that occur.

---

## D-04 Claim extraction: one path or two

**Status:** decided.

**Options.** (a) One live path used for everything. (b) A live path and a nightly batch path.

**Decision.** (b).

**What settled it.** Capacity shape. A clerk dropping in a discharge summary wants an answer
now. The night's 600 documents want the cheapest route. One path would make the clerk queue
behind the backlog, or make the backlog cost live-path prices.

**Cost.** Two entry points over one extractor. They must stay in step.

**Revisit when.** The nightly volume falls far enough that one path serves both, or the live
volume rises until batching no longer saves enough to justify a second path.

---

## D-05 Member desk: agent with its own loop

**Status:** decided.

**Options.** (a) A fixed question-and-answer workflow. (b) An agent with its own loop. (c) A
managed agent runtime.

**Decision.** (b). The runtime part is D-14.

**What settled it.** A member brings three issues in one message, changes subject, and asks
for a person. None of that is a chain. The loop also has to carry a case-facts block so the
amount promised on turn three is still right on turn thirty.

**Cost.** Kaveri's engineers own the loop, its stop conditions and its context lifecycle.

**Revisit when.** Conversation logs show the desk never needs more than one turn of tools.

---

## D-06 Policy answers are grounded and cited, or refused

**Status:** decided.

**Options.** (a) Answer from the model's knowledge of insurance. (b) Answer only from the
insurer's own wording, with the clause. (c) Answer from the wording, and fall back to general
knowledge when the wording is silent.

**Decision.** (b), and where the wording is silent the answer says so.

**What settled it.** Two constraints at once. The auditor requirement means an answer without
its clause is worthless. And four insurers' wordings differ, so a generally true answer about
health insurance can be specifically wrong for this member's policy.

**Cost.** Sahaya will often say the wording does not cover the question. That reads as a
weaker product and is the honest answer.

**Revisit when.** Never. This one is load-bearing.

---

## D-07 Tariff review: a coordinator with subagents

**Status:** decided.

**Options.** (a) One agent with every tariff tool. (b) A fixed chain over each source in turn.
(c) A coordinator that picks its researchers and routes everything through itself.

**Decision.** (c).

**What settled it.** The question, "is this hospital's knee package out of line", does not
state which sources matter. Some questions need claim history, some need the tariff agreement,
some need published rates. A fixed chain queries all three every time. One agent with every
tool selects badly, because tool selection degrades as the tool count rises.

**Cost.** A coordinator is the most complex pattern in the system, and it is the one most
likely to decompose a question too narrowly and miss part of it.

**Revisit when.** Measurement shows the coordinator always invokes the same researchers, which
would mean the chain was right after all.

---

## D-08 Model tier per path

**Status:** decided, with one open figure.

**Options.** (a) One model everywhere. (b) The largest model everywhere. (c) A tier per path,
chosen by the constraint that binds it.

**Decision.** (c). Reasoning tier for pre-auth, bill audit and tariff synthesis. Working tier
for the member desk, extraction and researchers. Triage tier for WhatsApp intent sorting at
4,500 messages a day.

**What settled it.** The binding constraint is different per path. Pre-auth is bound by
quality, because it is money and an auditor reads it. The desk is bound by latency, because a
member is waiting. Triage is bound by cost at volume.

**Cost.** Three tiers means three caches, three regression baselines, and a migration that
touches three pins.

**Open.** The per-insurer spend ceiling has no figure, so the cost half of this decision is
argued rather than calculated.

**Revisit when.** A tier is deprecated, or a measured run shows a cheaper tier at a higher
effort matches the one above it.

---

## D-09 Context: what is cached, and where the breakpoints go

**Status:** decided.

**Options.** (a) No caching. (b) Cache the system prompt only. (c) Cache the stable prefix,
including the policy wording, with the volatile case material after the last breakpoint.

**Decision.** (c).

**What settled it.** The policy wording is the largest stable block in a pre-auth request and
it is identical across every request against that policy. Putting it behind a breakpoint is the
single biggest saving available. The case material changes every request and must sit after it.

**The order is tools, then system, then messages.** That is the order the request is rendered
in, and an earlier draft of artefact 8 drew it the other way round. It matters: a breakpoint
placed as though the system prompt came first will not cache what the author thinks it caches.

**Cost.** Any byte that changes in the prefix invalidates everything after it, so the prefix
has to be built deterministically. A timestamp or an unsorted map in there is a silent cost
regression that looks like nothing at all.

**Correction applied in round 1.** The prefix is per **policy wording**, not per insurer. One
insurer sells several policy products, and Kaveri administers four insurers, not four
wordings. So the number of stable prefixes is the number of distinct wordings in play, which
nobody has counted yet. The cache plan is sound; the arithmetic under it was wrong.

**Revisit when.** Cache hit rate is measured and found low, which means something in the
prefix is moving.

---

## D-10 Retrieval: do not index yet

**Status:** decided, deliberately provisional.

**Options.** (a) Build a retrieval pipeline over the policy corpus now. (b) Agentic search
with tools. (c) Load the relevant wording into context whole.

**Decision.** (c) for the policy wording, where the question names the policy. The local index
is built regardless, because the brief requires chunking, hybrid search, reranking and fallback
to be built, and because the 2,400 hospital tariff agreements are a genuine retrieval problem
even when the four wordings are not. An earlier draft said the index was deferred while other
documents deployed it, which was an internal contradiction.

**What settled it.** The corpus is four insurers' wordings, their exclusion tables and tariff
agreements. That is small, it changes rarely, and the question usually names the policy, so the
right wording is selectable without search. Indexing adds a component, a rebuild and a class of
silent failure where the wrong clause is retrieved and cited confidently.

**Cost.** The request is larger than it needs to be. Caching absorbs most of that, which is
why D-09 comes first.

**Revisit when.** The corpus grows past what fits comfortably, or a measured run shows context
size rather than model time is the latency driver.

---

## D-11 How each thing connects: MCP, direct HTTP, or handoff

**Status:** decided.

**Options.** For each integration: an MCP server, a direct API call, or an agent-to-agent
handoff.

**Decision.** KaveriCore goes behind an MCP server. The insurer portal is a direct HTTP call.
No agent-to-agent handoff anywhere.

**What settled it.** KaveriCore is reached by several consumers, Claude Code included, needs
one consistent tool surface, and is the boundary where a write must be gated. That is what an
MCP server is for. The insurer portal is one caller and one call, so a server around it would
be ceremony. Saying that out loud matters, because the reflex is to wrap everything.

**Cost.** Two integration styles in one system, so a reader must know which is which.

**Revisit when.** A second consumer needs the insurer portal, or a third system arrives.

---

## D-12 Tool surface per agent

**Status:** decided.

**Options.** (a) Every agent gets every tool. (b) Each agent gets the tools for its role.

**Decision.** (b). The detail is artefact 12.

**What settled it.** Two separate reasons that point the same way. Selection reliability
degrades as tool count rises, so an agent with eighteen tools picks worse than one with five.
And least privilege: the synthesis agent has no business holding the refund tool, whatever its
prompt says.

**Cost.** More definitions to maintain, and a real risk of an agent lacking a tool it needs,
which shows up as a confident wrong answer rather than an error.

**Revisit when.** A measured test shows an agent working around a missing tool.

---

## D-13 Deployment surface: two inference paths

**Status:** decided.

**Options.** (a) One path, the Claude API. (b) One path, a cloud provider. (c) Two paths, by
insurer.

**Decision.** (c) in principle. Primary on the Claude API. India-confined path on Amazon
Bedrock in ap-south-1, **subject to validation that is not yet done**.

**What settled it.** Atlantic Crest requires every model call on its members' data to stay
inside India. That rules out (a). Putting all four insurers on a provider path to satisfy one
of them costs the other three feature parity and adds a layer for no gain, which rules out (b).

**The gap found in round 1.** A Mumbai endpoint is not proof of India-confined processing.
Bedrock distinguishes in-region interfaces, geographic routing and global routing, and a model
reachable at that endpoint only through global routing does not satisfy the contract. The
reasoning tier currently pinned for pre-auth may be exactly that case. So this record names a
path to validate, and the validation is O-3, now a blocker rather than a risk.

**Cost.** Two caches, two availability matrices, two failure profiles, and a routing rule that
must be derived from the data rather than from configuration. This is the most expensive
decision in the register, and it is the one most likely to force a different model on one path.

**Routing correction.** It is not a fallback and it is not per member. India-confined routing is
the initial and only route for that data, and residency is a label carried by the data through
retrieval, synthesis, evaluation, batch and session state. Unknown or mixed stops egress.

**Revisit when.** The validation in O-3 completes either way, the contract changes, or the
primary path offers an India-resident option the insurer's lawyers accept.

---

## D-14 Agent runtime: self-hosted

**Status:** decided.

**Options.** (a) A managed agent runtime. (b) A self-hosted harness.

**Decision.** (b).

**What settled it.** The refund gate, the identity prerequisite, redaction before egress and
injection quarantine all run inside the loop, and all four exist to satisfy a signed risk
exception or a data protection law. The Chief Risk Officer's requirement is that every
automated decision is explainable from Kaveri's own records. A runtime that executes the loop
elsewhere moves those controls out of Kaveri's process.

**Cost.** Fourteen engineers now own the loop, the retries, the context lifecycle and the
failure modes. This is a real and permanent cost and it is accepted knowingly.

**Revisit when.** A managed runtime can enforce those four controls inside Kaveri's own trust
boundary with auditable evidence.

---

## D-15 Controls are code, never prompts

**Status:** decided.

**Options.** (a) State the rules clearly in the system prompt. (b) Enforce them in hooks. (c)
Both.

**Decision.** (c) in presentation, (b) in enforcement. The prompt explains the rule so the
model behaves well. The hook is what makes it true.

**What settled it.** A rule in a prompt has a failure rate that is not zero, and the rules
here are a refund limit, an identity check and a data protection boundary. Non-zero is the
wrong number for all three.

**Cost.** A hook can block something legitimate, and that failure is visible and annoying
rather than invisible and dangerous. That trade is the point.

**Revisit when.** Never for these four controls.

---

## D-16 Evaluation before build

**Status:** decided.

**Options.** (a) Build, then write evaluations against what was built. (b) Decide what success
means first, then build to it.

**Decision.** (b).

**What settled it.** An evaluation written after the fact measures what the system does rather
than what it was supposed to do. The project is judged on one number, pre-auth turnaround
inside two hours for 98 per cent of requests, and that number has to be in the measurement from
the start.

**Cost.** Work before anything runs, which always feels like delay.

**Revisit when.** Never.

---

## D-17 Refunds are idempotent, and eligibility is established server-side

**Status:** decided. Added in round 1. It should have been in the first draft: the brief names
idempotent refunds explicitly and the draft omitted them.

**Options.** (a) Identity plus an amount ceiling. (b) (a) plus an idempotency key. (c) (b) plus
server-side eligibility tied to the original deduction, and an atomic correction ledger.

**Decision.** (c).

**What settled it.** Identity and a ceiling do not establish that a refund is a **correction**.
The signed exception covers money Kaveri wrongly deducted, such as a co-payment taken twice. A
request for Rs 19,000 from a verified member is within the ceiling and may be no correction at
all. And a lost response followed by a retry, or two concurrent sessions, repeats a correction
that was already made.

**What it requires.** Eligibility checked against the original deduction, not asserted by the
caller. An idempotency key per correction. An atomic ledger entry, so the gate's log records the
financial outcome and not merely that the gate let something through. Reconciliation between the
gate log and the ledger. And the boundary cases tested against the stand-in: retry, concurrency,
lost response, and exactly Rs 20,000.

**Cost.** A real ledger and a real key, rather than a check in front of a tool.

**Revisit when.** Never. This one is money.

---

## D-18 Authorisation is enforced at the door, not by the tool list

**Status:** decided. Added in round 1.

**Options.** (a) Scope access by which tools each agent holds. (b) Enforce scope in the MCP
service, per request, independent of the caller.

**Decision.** (b), with (a) kept as well, for a different purpose.

**What settled it.** Round 1 found the two being conflated. A tool list shapes what a **model**
will choose, which is a reliability control. It does nothing against a compromised client
calling the service directly. And finding a member's record does not prove the requester is
entitled to it: a lookup is not a verification.

**What it requires.** An authentication and authorisation chain for staff, members and services.
A stated verification method for a member, with a trusted proof bound to the current
conversation, and the brief's rule that a second identifier is requested when several members
match. Per-request member and insurer scope enforced by the door. Separate authority for
reading, for recommending and for refunding. Tests for unauthorised direct calls and for
cross-member and cross-insurer reads, not only for the advertised tool list.

**Cost.** Real authorisation in the stand-in, which is more work than a tool table.

**Revisit when.** Never.

---

## D-19 The production arrangement is a reference design, not a deployment

**Status:** decided. Added in round 1 to close a contradiction the draft created.

**Options.** (a) Describe a production deployment as the target state. (b) Build locally and
describe production as a reference design argued from the capacity model.

**Decision.** (b).

**What settled it.** The brief is explicit. Everything runs on a laptop, in Docker Compose and
in GitHub Actions, and scale, capacity and SLA figures are modelled and load-tested locally.
The earlier draft described live member data and production containers as the environment,
which silently changed the agreed scope.

**Cost.** Every production claim now has to carry its assumptions, because none of it is
observed.

**Revisit when.** Kaveri asks for a real deployment, which is a different engagement.

---

## Open items carried forward

These block sign-off, and they are questions for the client rather than for the architect.

| # | Question | Blocks |
|---|---|---|
| O-1 | What share of the 2-hour SLA belongs to Sahaya? | Capacity, D-08 |
| O-2 | What is the per-insurer spend ceiling, in rupees? | D-08, budgets, D-10 |
| O-3 | **Blocker.** Is there an India-confined, supported configuration for each pinned model, with global routing disallowed? | D-13, the whole residency claim |
| O-4 | Retention period for traces holding member identifiers? | Observability |
| O-5 | Does the member desk have a stated latency bar? | D-05, D-08 |
| O-6 | Do the HIPAA-style terms add anything beyond residency? | D-13, redaction, the compliance claim |
| O-7 | What share of the 4,500 daily contacts reaches the desk agent? | Capacity |
| O-8 | Pre-auth requests a day, and their arrival distribution | Capacity, the SLA clock |
| O-9 | How many distinct policy wordings are in play, not insurers? | D-09, the cache plan |
