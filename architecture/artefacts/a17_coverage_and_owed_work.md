# Artefact 17: what this set covers, and what it owes

Added in round 1 and corrected in round 2, which found this artefact using its scope boundary to
excuse design obligations rather than implementation. The corrected position is below. This artefact states plainly which exam objectives this deliverable set addresses,
which belong to the build stage, and what is owed before sign-off.

![Naming is not covering](../images/a17.png)

*Naming is not covering*

## The scope rule

An objective is **covered here** only if this set contains the design reasoning for it. An
objective that needs a running implementation, a prompt, a tool definition or a Claude Code
configuration is **not covered here** and is not claimed. Naming a thing is not covering it.

## CCAR-P: the architecture paper

This set is an architecture deliverable, so Professional is where coverage should be strong.

| Status | Objectives |
|---|---|
| Covered at design level | Task delegation, pattern selection, orchestrator decomposition, connection mechanism, least-privilege tool configuration, instrumentation and monitoring gaps, accountability for AI-generated code, architecture decision records |
| Partial, needs measurement to complete | End-to-end architecture evaluation, value-based decisions, deployment surface and runtime, model tier selection, context and token economics, cache breakpoints, effort and context lifecycle, retrieval architecture, progressive discovery, production reliability, authentication posture, relieving the binding constraint, compliance controls, human-in-the-loop checkpoints, guardrail placement, injection surface, risk assessment, operational handoff, unsupportable commitments, evaluation coverage, deriving evaluations, judge design, root-cause isolation, cost and latency optimisation, model migration |
| Not covered | System prompt diagnosis, prompting technique selection, experimental design, bias source identification, packaging and distributing Claude Code workflows, Agent SDK and Claude Code configuration |

**Round 2's correction to this section, accepted.** Four of those six are owed here and were
wrongly pushed to the build.

- **Experimental design** is owed here. Artefact 4 states the principles and does not yet give the parameters, so it is stated rather than specified.
- **Prompting technique selection** is a design choice, not a diagnosis. Which technique each
  capability uses, and why, belongs in this set and is not yet written.
- **Bias source identification** does not need a failing system. The cohorts that could be
  disadvantaged are knowable now: insurer, hospital, document type, scanned against typed. The
  cohort analysis is named in artefact 16 and the source analysis is not written.
- **Developer enablement and packaging** is not outside architecture by definition. Who may
  change a Skill, how it is versioned and distributed, and what the managed settings enforce are
  governance decisions. Artefact 5 admits this is thin and does not fix it.

Only **system prompt diagnosis** genuinely needs a failing prompt to diagnose.

**The "partial" rating is also too generous in places.** Round 2 was right that authentication,
compliance, reliability and human checkpoints were rated partial when the design was absent
rather than merely unmeasured. Artefacts 18 to 22, written in round 2, now supply four of
those: the refund contract, the access contract, the capacity model, the compliance control set
and the door's interface contract. The ratings above should be re-read against those.

## CCAR-F: the building paper

This set covers the design half of Foundation and none of its implementation half, which is the
honest position rather than a shortfall.

| Status | Objectives |
|---|---|
| Covered at design level | 1.2 coordinator patterns. **2.3 demoted to partial in round 2**, which was right: tool choice configuration is not addressed. **2.2 promoted**, now that artefact 22 specifies error categories |
| Partial, design only | 1.1, 1.3, 1.4, 1.5, 1.6, 1.7, 2.4, 3.6, 4.1, 4.3, 4.5, 4.6, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6 |
| Not covered here, and belongs to the build | 2.1 tool interface design is **now partly here**, in artefact 22's description rules, 2.5 built-in tools, 3.1 CLAUDE.md hierarchy, 3.2 skills and commands, 3.3 path-scoped rules, 3.4 plan mode, 3.5 iterative refinement, 4.2 few-shot prompting, 4.4 validation and retry loops |

Ten of the thirty Foundation objectives are not addressed here at all. Nine of those ten are
Claude Code configuration and prompting, which are written in code and in repository files, not
in an architecture document. One, 2.2 structured error responses, is arguably architecture and is
owed here. See below.

## What this set owes before sign-off

In order of how much they block.

| # | Owed | Blocks | Where it goes |
|---|---|---|---|
| W-1 | An India-confined, supported model configuration, validated | The whole residency claim | D-13, O-3 |
| W-13 | Prompting technique per capability, with the failure each answers | CCAR-P technique selection | Not written |
| W-14 | Bias source analysis by cohort | CCAR-P bias identification | Artefact 16 names the cohorts only |
| W-15 | Skill and plugin governance: who may change, versioning, distribution, managed settings | CCAR-P developer enablement | Artefact 5 |
| W-16 | The independent bill reviewer's design | CCAR-F 4.6 | Not written |
| W-17 | Policy Q and A retrieval: contextualisation, product and version filter, fallback | Brief section 5 item 8 | Artefact 10 |
| W-18 | Batch lifecycle: submission, matching, partial failure, resubmission, residency | CCAR-F 4.5 | Deployment section 9 only |
| W-2 | The door's interface contract | **Written in round 2: artefact 22** | Done |
| W-3 | The authorisation chain | **Written in round 2: artefact 19** | Done |
| W-4 | Idempotency and the correction ledger | **Written in round 2: artefact 18** | Done |
| W-5 | A parameterised capacity model | **Written in round 2, arithmetic corrected in round 3: artefact 20.** The local load test is **specified but not run**, so this is not done | Partly done |
| W-6 | The compliance control set and the custody inventory | **Written in round 2: artefact 21.** The HIPAA-style obligations remain unknown, O-6 | Partly done |
| W-7 | Retention per store | **Written in round 2: artefact 21.** The periods themselves are O-4 | Partly done |
| W-8 | Acceptance thresholds from Dr Meera Nair and the audit team | Every evaluation gate | Artefact 4 |
| W-9 | The experiment design, with trials per case and reported uncertainty | Any configuration comparison | Artefact 4 |
| W-10 | A risk register ranked by likelihood, exposure and impact | CCAR-P risk ranking | A new artefact |
| W-11 | Capability evidence requirements | **Resolved in round 2** in artefact 12 | Done |
| W-12 | Cohort analysis design | Bias identification, and real members | Artefact 16 |

**No tiering.** An earlier version of this artefact said W-1 to W-5 stop sign-off and the rest
are gaps to be aware of. Round 2 rejected that, correctly: this is a list of work owed before
sign-off, and an item does not become optional because it is listed. W-2, W-3, W-4 and W-6 are
now written, as artefacts 22, 19, 18 and 21. The rest are open.

## Where this set is most likely still wrong

Round 3's own answer, recorded here because it is the most useful thing in that review and
neither reviewer has established it.

1. **Policy and financial semantics.** A real clause plus exact arithmetic can still apply the
   wrong endorsement, the wrong coverage date, the wrong family-floater balance, the wrong
   co-payment order or the wrong tariff package inclusion. Every control in this set checks that
   a clause exists and that the sum is right. None checks that the clause applies.
2. **Case identity and event time across systems.** This set joins a pre-auth, an admission, a
   claim, a recorded decision and a settlement as though they were one stable case with one
   clock. They are five objects with five timestamps in two systems.
3. **Selection effects in the measurement.** Easy synthetic cases, fixtures that change, and
   labels supplied by staff who have already read the recommendation all manufacture apparent
   quality. The evaluation charter does not guard against any of the three.

## What is deliberately not owed here

Production hosting. A real WhatsApp integration. A managed vector service. A front end.
Fine-tuning. All are excluded by the client brief, and excluding them is a decision the brief
already made, not an omission of this set.
