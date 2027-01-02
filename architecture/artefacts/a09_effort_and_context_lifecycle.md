# Artefact 9: reasoning effort and the context lifecycle

Draft 0.1.

![Effort first, then a bigger model](../images/a09.png)

*Effort first, then a bigger model*

## Effort, path by path

Effort is the first lever, before model tier. See artefact 7.

| Path | Effort | Why |
|---|---|---|
| Pre-auth investigation | High | Multi-step judgement. Worth the tokens |
| Pre-auth summary | Medium, raised where measurement justifies it | Predictable work |
| Bill audit judgement | Medium | Arithmetic is in code |
| Tariff synthesis | High | The conclusion is the deliverable |
| Researchers | Medium | Gathering, not concluding |
| Member desk | Low to medium | Someone is waiting |
| Extraction | Low to medium | Bounded task, measurable bar |
| Triage | Low | Eight-way sort |

The rule: raise effort on a measured sample before raising tier, and judge the cost per
completed task rather than per request. A cheaper request that needs a second pass is not
cheaper.

## The context lifecycle, per path

Four different problems, four answers.

| Path | Problem | Strategy |
|---|---|---|
| Pre-auth on a large bundle | Sixty documents dilute attention | Prune spent tool results, then compaction |
| Member desk, long conversation | The amount promised on turn three must hold at turn thirty | A case-facts block travelling with every request |
| Tariff investigation across days | Work resumes tomorrow | Named session, resumed, with changed files named |
| Codebase exploration | Exploration outgrows the window | A scratchpad file on disk, so the map survives a crash |

## The case-facts block

This is the member desk's whole answer to context loss. A small structured block holding the
member, the claim, the figures stated and the promises made, re-sent with every request. It is
not a summary of the conversation. It is the facts that must not drift.

The difference matters. A summary degrades each time it is rewritten. A facts block is
appended to and never paraphrased.

## Resume or start fresh

A resumed session is right when the prior context is mostly still true. Starting fresh with a
written summary is right when the tool results are stale, for example after the files have
changed. Resuming with stale results is the failure that looks like success: the agent reasons
confidently from what is no longer there.

So on resume, the changed files are named explicitly. That is cheaper than re-exploring and
safer than assuming.

## Open

O-5, the member desk latency bar, which would settle whether the desk sits at low or medium
effort.
