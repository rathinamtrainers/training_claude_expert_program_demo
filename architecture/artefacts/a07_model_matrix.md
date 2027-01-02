# Artefact 7: the model tier for each path

Draft 0.2, round 1 review applied. Reasoning in D-08. Tiers are named by role, not by product name, so a migration
changes this table in one place.

![The binding constraint chooses the tier](../images/a07.png)

*The binding constraint chooses the tier*

## The matrix

| Path | Tier | Binding constraint | Effort | Why not cheaper | Why not dearer |
|---|---|---|---|---|---|
| Pre-auth summary | Reasoning | Quality | Medium to high | It is money and an auditor reads it | Effort is the lever before tier |
| Pre-auth investigation | Reasoning | Quality | High | Multi-step judgement over a bundle | Already the top tier |
| Bill audit judgement | Reasoning | Quality | Medium | Clause judgement across four wordings | Arithmetic is in code, so less is needed |
| Claim extraction | Working | Cost at nightly volume | Low to medium | Accuracy bar is measurable. Whether it is met is **not established** | 600 a night makes the tier above expensive |
| Member desk | Working | Latency | Low to medium | A member is waiting | Quality bar **assumed** met. No measurement yet |
| Researchers | Working | Cost, three in parallel | Medium | Three calls per investigation | Synthesis carries the judgement |
| Policy question and answer | Working | Correctness of the citation | Medium | A wrong clause is the worst output in the system | Citation correctness is a code check, not a tier property |
| Tariff synthesis | Reasoning | Quality | High | The conclusion is the deliverable | Already the top tier |
| WhatsApp triage | Triage | Cost at 4,500 a day | Low | Eight-way sort is an easy task | Volume makes anything above it costly |

## The rule this table follows

Effort is tuned before the tier is raised. A lower tier at a higher effort often matches a
higher tier at a lower one, and it stays within one model's cache namespace rather than
splitting traffic across two. The tier is raised only when a measured run shows the effort lever
is exhausted.

One correction from round 2: changing effort is not automatically cache-free. A top-level effort
change mid-conversation invalidates the message cache on the models where that applies. Effort
set per path at the start, which is how it is set here, costs nothing; effort changed mid-flight
is a different thing and is not done.

## What a migration touches

Three pins, not eight. The tiers are named once in configuration, and every path refers to its
tier. A model deprecation is then one edit and one regression run, which is what makes it an
ordinary change.

## The existing pilot

The WhatsApp triage already runs and is pinned to an older model. It is the first migration
case the team will meet, and it is a useful one precisely because it is low risk.

## Open

O-2, the per-insurer spend ceiling. Without it this table is argued on quality and latency and
has no cost test. The volumes are known, so the moment a ceiling exists the cost half becomes
arithmetic rather than opinion.

## Corrections from round 1

**The legacy triage pilot does not take an effort setting.** It is pinned to an older model,
and the effort control belongs to the current generation. Artefact 9's effort table applies to
the current tiers only. The pilot's lever is the migration itself, which is why it is the first
migration case the team meets.

**A tier is not a model, and this table is not a selection record.** It names the role each path
needs. The actual selection owes exact candidate model IDs, measured quality on the golden sets,
measured latency, measured cost at the stated volume, and the reason each rejected candidate was
rejected. None of that exists yet. Until it does, this table is a design intention and says so.

**The India-confined path may force a different model on one path.** See D-13 and O-3. If the
reasoning tier is unavailable in a compliant configuration, Atlantic Crest members are served by
a different model, which is a different system and needs its own golden-set results.
