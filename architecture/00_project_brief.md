# The project — Sahaya, for Kaveri Health Assurance

One client. One system. It is built across the whole road, from the Associate paper to the
Developer Professional paper. Every use case adds to this one product. Nothing in the course
is a throwaway toy.

This client was first planned in November 2026 (`zz_old/project_kaveri_2026-11/`). It was never
shown to the class. The first two sittings used generic demos. So the name is kept, and
everything else is rewritten for the current 113-lesson curriculum.

## 1. The client

**Kaveri Health Assurance Private Limited** is a health-insurance third-party administrator
(TPA) in Coimbatore. It does not sell policies. Four insurers pay it to run the work behind
their policies. That work is member calls and messages, pre-authorisation for planned hospital
stays, cashless approvals at network hospitals, and claim settlement after discharge.

| Fact | Value |
|---|---|
| Members it serves | 1.9 million, across four insurers |
| The four insurers | Nilgiri General and Vaigai Insurance (Indian-owned); Atlantic Crest Health and Lakeshore Mutual (US-owned) |
| Network hospitals | 2,400, mostly in Tamil Nadu, Kerala and Karnataka |
| Claims received | About 11,000 a day. 70% arrive as scanned PDF bundles. |
| Member contacts | About 4,500 a day, by phone, email and WhatsApp |
| Claims operations staff | 310, in two shifts |
| Pre-auth team | 46 nurses and 9 doctors |
| Technology team | 14 engineers, one of them on call at a time |
| Pre-auth turnaround today | Median 4 hours. 92nd percentile 19 hours. |
| Insurer SLA | Pre-auth decision in 2 hours. Settlement in 10 working days. |

**The constraint.** Kaveri misses the 2-hour pre-auth SLA on about one request in five. Each
miss costs a penalty under its insurer contracts. It cannot hire its way out. The margin per
claim is thin, and the insurers are pushing prices down. It also works under hard rules:

- It holds health data on 1.9 million people. That is personal data under India's Digital
  Personal Data Protection Act, 2023.
- The two US-owned insurers write HIPAA-style terms into their contracts. Atlantic Crest also
  requires every model call on its members' data to stay inside India.
- The board has an approved AI policy. No identifiable member data may go to a tool that has
  not been assessed. Internal audit will ask for evidence.
- Two years ago a vendor built a small WhatsApp triage pilot for Kaveri. It sorts incoming
  messages into eight intents. It still runs, and it is pinned to `claude-haiku-4-5`.

**The people.**

| Person | Role | What they want |
|---|---|---|
| Latha Venkatesan | Chief Operating Officer, the sponsor | Pre-auth inside the 2-hour SLA for 98% of requests. Staff to stop retyping what the documents already say. |
| Prakash Iyer | Head of Technology | Do it without replacing KaveriCore, the vendor claims system. |
| Dr Fatima Sheikh | Chief Risk Officer | Every automated decision explainable to an auditor. No automated step approves a pre-auth or a claim. |
| Dr Meera Nair | Medical lead, pre-auth | Nurses trust the summaries, and see the clause behind each one. |
| Arul Selvam | Head of Member Services | Fewer repeat contacts. Members who ask for a person get one. |
| Revathi Krishnan | Data Protection Officer | Nothing identifiable leaves Kaveri unless it is assessed and logged. |
| Joseph Thomas | Platform lead, on-call owner | Something he can run at 3 a.m. with a runbook. |

**The ask.** Latha's brief to Prakash is three sentences. Get pre-auth decisions inside the
SLA. Stop the retyping. Do not touch KaveriCore, and do not let a machine approve money.

Dr Fatima has signed one narrow exception. The member desk may refund a **correction amount**
by itself. That is money Kaveri wrongly deducted, such as a co-payment taken twice. The limit is
₹20,000. The member's identity must be verified first. Every refund is logged. Above the
limit, a person decides.

## 2. The system

**Sahaya** ("help" in Tamil) is the assistant Kaveri's own people use. It gets a
pre-authorisation decided, a claim document read, and a member question answered correctly
the first time.

A nurse opens a pre-auth request. Sahaya has already read the hospital's bundle. It has
pulled the member's policy terms and listed what is missing. It has drafted a recommendation
with the clause it rests on. A claims clerk drops in a discharge summary and gets clean claim
data back, not twenty minutes of retyping. A member messages on WhatsApp and gets a correct
answer, or a person, fast. The network team asks whether a hospital's package price is out of
line, and gets a cited brief. Kaveri's engineers build and change all of this with Claude Code,
and every pull request is reviewed before a person merges it.

No pre-auth or claim is approved without a named person pressing the button. Every answer
says where it came from.

## 3. The architecture

```
 KAVERI PEOPLE                  SURFACES
 nurses, doctors,     +-------------------------------------------------------+
 clerks, member desk, | claude.ai Team: Pre-auth Desk, Ops Reporting and      |
 risk, DPO, network   |   Risk & Policy Projects (no code)                    |
 team, engineers      | Sahaya Console (FastAPI): pre-auth, claims, desk      |
                      | Member channel simulator (stands in for WhatsApp)     |
                      | Claude Code on the sahaya and kcbridge repositories   |
                      | GitHub Actions: tests, evals, Claude PR review        |
                      +---------------------------+---------------------------+
                                                  |
                      +---------------------------v---------------------------+
                      | SAHAYA SERVICES (Python)                              |
                      |  pre-auth agent (Agent SDK) ... hooks: refund gate,   |
                      |  member desk agent (own loop)    PII redaction,       |
                      |  claim extraction (batch + live) normalisation,       |
                      |  bill audit (+ independent       injection quarantine |
                      |    reviewer)                                          |
                      |  tariff review: coordinator + researcher subagents    |
                      |  policy Q&A (grounded, cited)                         |
                      |  evals/ (golden sets, judge, experiments, CI gate)    |
                      +----+--------------+---------------+---------------+---+
                           |              |               |               |
              +------------v---+  +-------v------+  +-----v--------+  +---v-----------------+
              | kavericore-mcp |  | policy       |  | insurer      |  | sahaya-gateway      |
              | MCP server     |  | library +    |  | portal API   |  | the only holder of  |
              | (HTTP, spec    |  | sqlite-vec   |  | (direct HTTP |  | API credentials;    |
              | 2026-07-28)    |  | index        |  |  call)       |  | routing, retries,   |
              +-------+--------+  +--------------+  +--------------+  | fallback, budgets,  |
                      |                                               | fault injection     |
              +-------v-----------------+                             +----+-----------+----+
              | KaveriCore stand-in     |                                  |           |
              | (REST, SQLite, seeded;  |                       +----------v--+  +-----v-------------+
              |  API v2 and v3)         |                       | Claude API  |  | Amazon Bedrock    |
              +-------------------------+                       | (primary)   |  | (ap-south-1,      |
                                                                +-------------+  |  India-only path) |
              Observability: OpenTelemetry -> Jaeger,                            +-------------------+
              Prometheus, Grafana (Docker Compose)
```

**What talks to what.**

- **Surfaces** are where a Kaveri person meets Sahaya. Associate-level work lives in claude.ai
  Projects and needs no code. From the Developer level on, work lives in the `sahaya` git
  repository. People reach it through the Console, the member channel simulator, or Claude Code.
- **sahaya-gateway** is the one service that holds API credentials. Every model call goes
  through it. It picks the model, retries by error class, falls back to Bedrock for the
  India-only path, enforces each insurer's budget, and records tokens and cost. In test it can
  inject faults: 429, 529, a broken stream, a refusal.
- **kavericore-mcp** is the only door to KaveriCore. It is read-mostly on purpose. Its tools
  include `get_member`, `get_policy`, `lookup_claim`, `lookup_preauth`,
  `list_missing_documents`, `record_recommendation`, `escalate_to_human` and
  `issue_correction_refund`. The refund tool is the only one that moves money, and a hook gates
  it.
- **The policy library** holds the four insurers' policy wordings, their exclusion tables, the
  hospital tariff agreements and regulator-style circulars. All are synthetic. It is why an
  answer can cite a clause.
- **The insurer portal API** is a plain HTTP stand-in. It is the course's example of a call that
  needs no MCP server.
- **Hooks** are where Kaveri's hard rules live. A rule written only in a prompt has a failure
  rate.
- **evals/** is how anyone knows a change made Sahaya better, not just different.
- **kcbridge** is a second, legacy repository: a 2016 Python service of about 180 files. It
  copies hospital bills into KaveriCore. It is where Claude Code learns to explore code it did
  not write, and where the KaveriCore v2 to v3 migration happens.
- **KaveriCore itself is never changed.** In the repository it is a seeded stand-in with the
  same API shape, so every learner can run it offline.

**Where the data comes from.** All data is synthetic and lives in `data/` in the repository.
It holds about 1,200 members, 200 pre-auth bundles, 600 discharge summaries and bills, policy
wordings for the four insurers, tariff agreements for 40 hospitals, two years of claim history,
and a set of member conversations. It also holds a pre-auth turnaround export as a CSV. Some
bundles are scanned images, because 70% of Kaveri's real ones are.

## 4. The stack

| Layer | Choice | Version |
|---|---|---|
| No-code surface | claude.ai, Team plan, classic Projects (new Projects named beside them) | as of 16 Dec 2026 |
| Language | Python | 3.13.x |
| Package and environment tool | `uv` | current release, pinned by `uv.lock` |
| Claude API | Messages API | API version `2026-10-21` |
| Claude models | Haiku 5.5 (`claude-haiku-5-5`), Sonnet 5.5 (`claude-sonnet-5-5`), Opus 5.5 (`claude-opus-5-5`); Fable 5.2 (`claude-fable-5-2`) only where a comparison needs it; `claude-haiku-4-5` only in the inherited triage pilot | dateless IDs; each is a pinned snapshot |
| Claude API SDK | `anthropic` (Python), the major version released for `2026-10-21` | exact version pinned in `uv.lock` and written in `CLAUDE.md` |
| Agents | Claude Agent SDK for Python (`claude-agent-sdk`) | pinned the same way |
| Claude Code | native installer | `2.1.348`, the newest in the changelog on 16 Dec 2026. The repo records the version each demo ran on. |
| MCP | MCP Python SDK that speaks spec revision **2026-07-28**; Streamable HTTP transport, stdio for local tools | spec revision pinned |
| Service API | FastAPI, Uvicorn, Pydantic v2 | current releases, pinned |
| Data | SQLite for the KaveriCore stand-in; `sqlite-vec` for the policy index | current releases |
| Tests and evals | `pytest`, plus the course's own runner in `evals/` | current releases |
| Observability | OpenTelemetry Python SDK; Jaeger, Prometheus and Grafana in Docker Compose | current releases |
| CI | GitHub Actions, with Claude Code run headless (`claude -p`) | — |
| Second surface | Amazon Bedrock, region ap-south-1 (Mumbai) | needs an AWS account with Claude model access |
| Node | Node 24 LTS, only for one TypeScript MCP comparison | 24.x |
| Git | Git for Windows on native Windows, so Claude Code has a POSIX shell | current |

**What a participant installs.**

- Associate level (use cases 1 to 15): a browser and a paid Claude plan. Pro works. Team shows
  the governance settings.
- Developer level onward (use case 16 on): a terminal, Python 3.13, `uv`, Git, Claude Code, a
  GitHub account, and an Anthropic Console key with a spend limit. Use a separate teaching
  workspace and key.
- Production use cases (96 on): Docker Desktop, for the observability stack.

Teaching spend stays on Haiku 5.5 and Sonnet 5.5. Opus 5.5 and Fable 5.2 are called only
where the comparison is the point.

**Facts the stack depends on, said out loud because older material gets them wrong.** Every
current model has a 1M-token context. `temperature`, `top_p` and `top_k` return a 400 on API
version `2026-10-21`. Thinking is adaptive and steered by `effort`. The subagent tool the
CCAR-F guide calls `Task` is now `Agent`. Custom slash commands are now skills. Model IDs have
no date. The exam guides still describe some older facts. So the room is told which answer
belongs to the paper and which belongs to the product.

## 5. The end state

When the last use case is done, the `sahaya` repository holds the following. Each item can be
checked by opening the repository or running one command.

1. **The no-code layer, written down.** `docs/claude_ai/` holds the setup of three Projects
   (instructions, knowledge list, Skills), a review checklist, a delegation map of the
   pre-auth process, a capability briefing for leadership, a use-case appropriateness register,
   member-data handling rules, and a usage audit with its actions.
2. **The pre-auth agent.** Given a bundle ID, it returns a structured recommendation. The
   recommendation carries the clause it rests on, the missing documents, and a confidence that
   is calibrated against nurse decisions. It never approves anything.
3. **The member desk agent.** It runs on a loop written by hand. It verifies identity before any
   refund. A hook blocks refunds over ₹20,000 and hands them to a person with a structured
   summary. It asks for a second identifier when a lookup returns several members.
4. **The claim extraction pipeline.** It turns discharge summaries and bills into validated
   claim records, with retries that feed the error back. It routes low-confidence fields to a
   clerk. It runs the nightly backlog through the Batch API.
5. **The bill audit.** It flags billing discrepancies against explicit criteria and examples.
   An independent reviewer pass checks the findings.
6. **The tariff review research system.** A coordinator and scoped subagents produce a cited
   brief. Every figure keeps its source and date. Failures are reported, not swallowed. The
   session can be resumed and forked.
7. **kavericore-mcp.** An MCP server on spec revision 2026-07-28. Its errors carry category and
   retry metadata. Its tools and schemas are versioned.
8. **Policy Q&A.** Grounded in the policy library. It cites the clause, says "not found" when the
   wording is silent, and uses contextual retrieval with a fallback.
9. **sahaya-gateway.** Retries by error class, a circuit breaker, a Bedrock fallback for the
   India-only path, idempotent refunds, per-insurer budgets and quotas, and fault injection for
   tests.
10. **evals/.** Golden sets for each component, a judge calibrated against human labels, an
    experiment design with trials per case, online sampling, and a CI gate that blocks a
    release that regresses.
11. **Observability.** Traces for every agent turn and tool call, token and cost metrics, SLOs,
    dashboards, drift alerts, and a cohort analysis notebook.
12. **Guardrails and security.** PII redaction before the boundary, injection quarantine, an
    exfiltration allowlist, scoped agent identities, secrets from a store, an audit log, and a
    red-team suite that runs in CI.
13. **Claude Code for the team.** A `CLAUDE.md` hierarchy, path-scoped rules, skills, a GitHub
    MCP configuration, hooks, and a Kaveri plugin with managed settings. A headless PR review
    runs in GitHub Actions, first in shadow mode and then gating. kcbridge is migrated to the
    KaveriCore v3 API.
14. **The handover pack.** `docs/handover/` holds ADRs, the SLA Sahaya can keep, the risk
    register, the compliance control set for DPDP and the HIPAA-style terms, runbooks with
    alerts, triage, escalation and rollback, stated limitations, a model migration record, and
    an incident postmortem. Kaveri's platform team could run Sahaya from it.

## 6. What is deliberately left out

- **Real money and real records.** Sahaya never approves a pre-auth or a claim, and never
  changes a claim's state. The one refund path moves money only inside the stand-in. This is
  the client's own rule. It is also what makes human gates teachable, not hypothetical.
- **Real member data.** Everything is synthetic. Handling real data is taught as policy,
  redaction and assessment, which is what the papers examine.
- **Production hosting.** Everything runs on a laptop, in Docker Compose and in GitHub Actions.
  Scale, capacity and SLA figures are modelled and load-tested locally. That is how the
  Professional papers ask about them: from data and design, not from a live data centre.
- **A real WhatsApp integration.** A simulator stands in for the channel. Meta's business API
  teaches nothing on any paper.
- **Claude Managed Agents in the build.** They are weighed in two decision records, and shown
  once on synthetic data. Sahaya does not depend on them, because hosted Managed Agents are not
  eligible for HIPAA, and Kaveri's US-owned insurers write HIPAA-style terms.
- **A managed vector database and embedding operations at scale.** The index is local.
  Chunking, hybrid search, reranking and fallback are built; running a vector service is not.
- **A full front end.** The Console is a thin FastAPI app with plain HTML. UI work would use
  the room's time and teaches no objective.
- **Fine-tuning and training models.** No paper examines them.
- **Exam seats.** Sitting an exam needs a work email at a Claude Partner Network organisation.
  The course builds the skill. It cannot grant the badge, and it says so.

None of these makes the teaching false. Each one is replaced by what the papers actually test:
a decision, written down, with its trade-off named.
