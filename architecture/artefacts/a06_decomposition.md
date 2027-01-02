# Artefact 6: decomposition, and who owns what

Draft 0.2, round 1 review applied. Reasoning in D-07.

![The coordinator and its researchers](../images/a06.png)

*The coordinator and its researchers*

## Where the work splits

Two capabilities decompose. The rest do not.

**The tariff review** splits into a coordinator and three researchers.
**The bill audit** splits into per-bill passes and one cross-bill pass.

Everything else is a single path, deliberately. Decomposition is a cost and it is paid only
where the work genuinely divides.

## The tariff review coordinator

| Role | Owns | Tools | Context it receives |
|---|---|---|---|
| Coordinator | Splitting the question, choosing researchers, routing, synthesis | Delegation and verification only | The question and the organisation's context |
| Claims-history researcher | What Kaveri has actually paid for this procedure | Claim history, member claims | Its own task and the findings it needs |
| Tariff-agreement researcher | What the hospital agreed to charge | Hospital tariff, hospitals | Its own task and the findings it needs |
| Published-rates researcher | What comparable rates look like | Published rates source | Its own task and the findings it needs |

Four rules hold this together, and each one was a failure mode first.

1. **Every message goes through the coordinator.** Researchers do not talk to each other. This
   is for observability and consistent error handling, not for tidiness.
2. **A subagent inherits nothing.** Its context is what the coordinator put in its prompt. A
   researcher that needs another's finding is given that finding, in full.
3. **Researchers are spawned in one turn, not in sequence.** Three sequential researchers is
   three times the wait for no gain.
4. **The coordinator re-delegates when the synthesis has a gap.** Synthesis that notices its
   own hole and asks again is the difference between a brief and a guess.

## The known weakness of this pattern

A coordinator can decompose too narrowly and answer a broad question with a narrow brief. The
question "is this hospital's knee package out of line" can be answered completely and still be
wrong if the coordinator never asked what "out of line" means for this procedure in this state.

Mitigation, such as it is: the coordinator's prompt states goals and quality criteria rather
than a procedure, so it can widen the question. That is a mitigation, not a fix, and it belongs
in the measurement.

## Source attribution through the split

Findings cross between agents as structured data, with the source, the date and the excerpt
kept apart from the content. If attribution travels as prose it is lost at the first
synthesis, and then every figure in the brief is unattributable. See artefact 16 and D-07.

## Open

Whether a fourth researcher is needed for regulator circulars. Not decided, because no
question has yet needed one.

## Added in round 1

**Residency travels with the findings.** A tariff brief can draw on Atlantic Crest claim history
without carrying one member ID. So each finding carries its residency label, and the coordinator
cannot send a synthesis request on a compliant route unless every finding in it permits that
route. Mixed means stop. See the deployment document, section 3.

**Result and recovery contracts, which the first draft left out.**

| Concern | Contract |
|---|---|
| A researcher fails transiently | It recovers locally. The coordinator is told only what it could not resolve |
| A researcher fails permanently | It returns partial results, what was attempted, and why it stopped |
| Researchers are independent | Spawned in one turn, in parallel |
| A researcher depends on another's finding | It is given that finding in full. There is no shared memory |
| A researcher never returns | The coordinator's deadline fires and the section is marked thin |
| Two researchers disagree on a figure | Both figures appear in the brief, with their sources. Neither is averaged |

**A brief may be thin. A policy answer may not.** The distinction is in the deployment document,
section 8. A brief assembles evidence, so partial evidence is honest. A cited clause is a
citation, so a partial one is not.
