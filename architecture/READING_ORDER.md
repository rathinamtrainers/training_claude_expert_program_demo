# The order to build these, and the order to read them

The numbers in the filenames are the order these were **written**, which was not a sensible
order. This file is the order a real engagement would create them in, and therefore the best
order to read them in. Ignore the `aNN` numbers and follow this.

![The seven phases](images/d01.png)

*The seven phases*

Relative paths are from this folder, `015_project/architecture/`.

## Keep this one open throughout

`03_decision_register.md`

It is not read at a point in the sequence. Every artefact below refers back to it, and in a real
engagement it is opened on day one and written as each decision is made, while the rejected
option is still fresh. Written at the end it stops being a record and becomes a justification.

## Phase 1: discovery. Nothing is decided yet

| # | File | Who you need in the room |
|---|---|---|
| 1 | `artefacts/a01_process_map.md` | Ops lead, a nurse, a clerk. Watch the work, do not ask about it |
| 2 | `artefacts/a03_constraints_register.md` | The sponsor, the risk officer, the DPO, the technology head |
| 3 | `artefacts/a02_delegation_map.md` | The risk officer decides this, not the architect |

Constraints come before any design, because a constraint removes options and options should be
removed before anyone has grown fond of one. The delegation map is third rather than first: you
cannot decide what Claude does until you know what may never be automated.

## Phase 2: the measure. Before any design

| # | File | Who |
|---|---|---|
| 4 | `artefacts/a04_evaluation_charter.md` | Medical lead and audit, for the thresholds |

The step most often skipped and the one that pays most. Thresholds come from the people who will
act on the output, and they are far easier to get on record before a system exists than after one
exists that fails them.

## Phase 3: the shape. Now you design

| # | File |
|---|---|
| 5 | `artefacts/a05_pattern_decisions.md` |
| 6 | `artefacts/a06_decomposition.md` |
| 7 | `artefacts/a07_model_matrix.md` |
| 8 | `artefacts/a10_retrieval_decision.md` |
| 9 | `artefacts/a11_integration_map.md` |
| 10 | `artefacts/a13_runtime_and_surface.md` |

Where it runs is last in this group, because it depends on everything above it. In this
engagement that ordering is what surfaces the India residency problem early, which is where you
want it.

## Phase 4: the contracts. The load-bearing detail

| # | File | Why here |
|---|---|---|
| 11 | `artefacts/a19_access_contract.md` | Unblocks everything below it |
| 12 | `artefacts/a22_door_interface_contract.md` | Every reliability claim in the set rests on it |
| 13 | `artefacts/a12_tool_surface.md` | Drawn after 11 and 12, never before |
| 14 | `artefacts/a18_refund_contract.md` | Needs the access contract to exist first |
| 15 | `artefacts/a14_identity_and_secrets.md` | |
| 16 | `artefacts/a15_threat_model.md` | Needs 11 to 15 to be real before it can grade anything |

**The tool surface is deliberately late.** It was drawn early in the first draft and the review
caught it being used as authorisation, which it is not. A tool surface cannot be drawn correctly
until you know what each capability needs as evidence and who is entitled to ask for it.

## Phase 5: the numbers and the obligations

| # | File |
|---|---|
| 17 | `artefacts/a20_capacity_model.md` |
| 18 | `artefacts/a08_token_and_cost_model.md` |
| 19 | `artefacts/a09_effort_and_context_lifecycle.md` |
| 20 | `artefacts/a21_compliance_controls.md` |
| 21 | `artefacts/a16_observability_plan.md` |

## Phase 6: write it up

| # | File |
|---|---|
| 22 | `01_application_architecture.md` |
| 23 | `02_deployment_architecture.md` |

Both are written **from** the artefacts, not ahead of them. The first draft of this set did the
opposite, and the result was confident prose sitting on work that had not been done. Writing the
narrative first makes you write it well, and writing it well is not the same as writing it true.

## Phase 7: the handover

| # | File |
|---|---|
| 24 | `artefacts/a17_coverage_and_owed_work.md` |
| 25 | `REVIEW_BRIEF.md` |
| 26 | `README.md` |
| 27 | `ARCHITECTURE_RUN_LOG.md` |

## If time is short

Four files carry nearly everything that needs a decision:

1. `artefacts/a03_constraints_register.md`
2. `artefacts/a04_evaluation_charter.md`
3. `artefacts/a19_access_contract.md`
4. `REVIEW_BRIEF.md`

## What is not written

The briefing for a non-technical reader, which belongs in phase 7 and was listed as a
deliverable, does not exist. `REVIEW_BRIEF.md` is a handover to the architect's own reviewer, not
a briefing for the client's leadership team.

## The review trail

`review/round1_findings.md`, `review/round2_findings.md` and `review/round3_findings.md` hold
what the reviewer objected to at each stage, with the prompts and console logs beside them.
`ARCHITECTURE_RUN_LOG.md` summarises all three and says what was applied.
