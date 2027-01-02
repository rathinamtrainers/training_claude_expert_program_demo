# Artefact 5: the pattern chosen for each capability

Draft 0.2, round 1 review applied. The four patterns available are workflow, agentic, augmented single call, and
Skills-based packaging. Reasoning is in D-02 to D-07.

![Can you write the next step in advance](../images/a05.png)

*Can you write the next step in advance*

## The test applied to each capability

Three questions, in order.

1. Are the steps the same every time? If yes, it is a workflow.
2. Does what to do next depend on what was just found? If yes, it is agentic.
3. Is it one question with one answer? If yes, it is an augmented single call.

A pattern chosen for any other reason is a preference.

## The answers

| Capability | Pattern | Steps fixed? | Next step depends on findings? | Record |
|---|---|---|---|---|
| Pre-auth summary | Workflow | Yes | No | D-02 |
| Pre-auth investigation | Agentic | No | Yes | D-02 |
| Bill audit | Workflow, per bill then cross-bill | Yes | No | D-03 |
| Claim extraction | Workflow, live and batch | Yes | No | D-04 |
| Member desk | Agentic | No | Yes | D-05 |
| Policy Q and A | Augmented single call | Yes | No | D-06 |
| Tariff review | Agentic, coordinator and subagents | No | Yes | D-07 |
| WhatsApp triage | Augmented single call | Yes | No | Existing pilot |

## Why the bill audit is two passes and not one

Per bill, then across bills. A duplicate charge is only visible when more than one bill is in
view, and attention dilutes when everything is in one pass. So the local analysis runs per bill
and a separate pass looks across them. This is the same reasoning a large code review uses.

## Where Skills are the right packaging

Three things are repeated know-how rather than capabilities: the pre-auth review checklist,
the redaction step, and the new-case command. Those are packaged as a Skill, a hook and a
command respectively, not as services. The rule is that a Skill packages judgement a person
would otherwise carry in their head, while a service does work.

## The pattern that was rejected everywhere

One agent for everything. The reason is in the correction section below and it is narrower than
this draft first claimed: two of the three grounds given do not hold against the strong form of
that option.

## Open

None. This artefact is fully decided. It is also the artefact most likely to be wrong in a way
measurement will reveal, since D-02 and D-07 both say what would change our minds.

## Corrections from round 1

**Two rejected options were weakened versions of themselves.** Stating a rejected option at its
strongest is the whole point of an options list, and these two were not.

- *One agent with every tool* was rejected partly on tool-count. The strong form of that option
  is one agent with **scoped tool subsets selected per task**, which does not have the tool-count
  problem. Round 2 was right that the two grounds given did not hold against it: capability-specific
  cases can evaluate a shared agent, and the scoped subsets just conceded could withhold the
  refund tool on other tasks. Round 3 was right that an agent definition does not force one shared conversation either: the
  same definition can be instantiated per case. So the ground narrows once more, to the thing
  that is actually per capability: **each capability has its own evaluation target, its own
  residency exposure and its own authority set**, and those are properties of the work, not of
  the runtime. Separate definitions make each of the three visible in the configuration rather
  than dependent on every call site getting the instantiation right. That is the reason, and it
  is a maintainability and auditability argument, not a capability one.
- *A fixed chain for the tariff review* was rejected for querying all three sources every time.
  The strong form is a chain with conditional branches. It is still rejected, because the branch
  conditions would have to anticipate every question shape, which is the thing that is not known.

**Skills-based packaging is thin here and is marked so.** Naming three things as a Skill, a hook
and a command is an allocation, not a design. Reuse across teams, governance of who may change a
Skill, versioning, and distribution are unaddressed in this set.
