# The architecture of Sahaya

This folder is the architecture of Sahaya, written before the code rather than after it.
It is the deliverable set for the two architect papers of the Claude Expert Program:
Claude Certified Architect Foundations (CCAR-F) and Claude Certified Architect
Professional (CCAR-P).

## Why it exists

Sahaya is the claims and member-service assistant for Kaveri Health Assurance, a
health-insurance third-party administrator in Coimbatore. The client, its members, its
hospitals, its policy wordings and every rupee in the data are synthetic. They are written
for this course.

The course builds Sahaya across 113 lessons. The architect papers do not ask a person to
build it. They ask a person to decide what it should be, and then to judge whether what was
built matches. This folder is that decision and that judgement, written down.

## What is here

| File | What it is |
|---|---|
| `01_application_architecture.md` | What the system is: layers, modules, boundaries, one claim traced end to end |
| `02_deployment_architecture.md` | Where it runs: environments, runtime, secrets, scaling, failure, the pipeline |
| `03_decision_register.md` | Why both look the way they do: one record per decision, with its alternatives |
| `artefacts/` | Twenty-two artefacts. Sixteen architecture topics, a coverage and owed-work map, and five specifications written in round 2: the refund contract, the access contract, the capacity model, the compliance control set and the door's interface contract |
| `ARCHITECTURE_RUN_LOG.md` | The record of how these documents were produced and reviewed |
| `speech/` | The talk that teaches this set: the words, the cut plan, the reading copy, the presenter cues and the image prompts |

## The order to read them in

**`READING_ORDER.md` is the answer**, and it is not the order the filenames suggest. The `aNN`
numbers are the order these were written, which was not a sensible order. The reading order file
gives the seven phases a real engagement would follow, who is needed in the room for each, and
the four files to read if time is short.

In one line: read the decision register first. The two architecture documents are the consequence of the
decisions in it. A reader who starts with a diagram sees what was built. A reader who starts
with the register sees what was chosen, and what was rejected.

## The scope this set works inside

Sahaya is built and run on a laptop, in Docker Compose and in GitHub Actions, against a seeded
stand-in for the claims system, on synthetic data. Scale, capacity and SLA figures are modelled
and load-tested locally. That is the client brief's own boundary. Where these documents describe
a production arrangement it is a reference design, argued from the capacity model, never a live
environment. And Sahaya never changes a claim's state.

## Review status

| Round | Reviewer | Outcome |
|---|---|---|
| 1 | GPT-6 Astra through Codex, effort xhigh | 9 blocking, 21 important, 2 minor. All applied. See `review/round1_findings.md` |
| 2 | GPT-6 Astra | 1 fixed, 25 partly, 6 not fixed, plus 6 new faults the fixes introduced. All applied. See `review/round2_findings.md` |
| 3 | GPT-6 Astra | 13 questions still answered two ways, the capacity arithmetic corrected, one claim withdrawn. All applied. See `review/round3_findings.md` |
| 4 | Rajan | **Ready.** Five decisions are waiting for him. See `REVIEW_BRIEF.md` |

`artefacts/a17_coverage_and_owed_work.md` states what this set covers against both exam guides
and what it still owes. Read it before claiming coverage of anything.

## What is not here

No code. No prompts. No tool definitions. No evaluation suite. Those are the output of the
Foundation-level building work and they live in `src/`. This folder ends where a person can
read it, argue with it, and sign it.

## Where the facts come from

Every figure about Kaveri is taken from `../project/project_brief.md`, which is the client brief
for the whole course. Nothing here invents a volume, an SLA or a constraint. Where a
decision needed a number the brief does not hold, the gap is named in the decision record
rather than filled with a guess.
