# Artefact 8: token economics and the cache plan

Draft 0.2, round 1 review applied. Reasoning in D-09. Measured figures come from `src/SAHAYA_RUN_LOG.md`.

![Where the cache boundary goes](../images/a08.png)

*Where the cache boundary goes*

## What a request is made of

A pre-auth request, by size:

| Part | Size | Changes per request? |
|---|---|---|
| System prompt and tool definitions | Small | No |
| The policy wording | Large | No, per **policy product and version** |
| Exclusion tables for that policy | Medium | No, per policy product and version |
| The member record and policy terms | Small | Yes |
| The bundle, scanned pages included | Large | Yes |
| The question or task | Small | Yes |

The first three are identical for every request against **one policy product and version**. The
last three are this case only. An earlier draft said per insurer, which is wrong: one insurer
sells several products and each has its own wording.

## The cache plan

Order the request so the stable part comes first and put the breakpoint after it.

The request renders in the order **tools, then system, then messages**. The first draft of
this artefact drew it the other way round, which would put a breakpoint in the wrong place.

```
  [ tools ] [ system prompt ] [ policy wording ] [ exclusions ]  <-- breakpoint
  [ member record ] [ bundle ] [ task ]
```

One stable prefix **per policy wording**, not per insurer. An insurer sells several policy
products and Kaveri administers four insurers, so the number of prefixes is the number of
distinct wordings in play. Nobody has counted them. Open item O-9.

## What breaks it, silently

Any byte that moves in the prefix invalidates everything after it. The known offenders are a
timestamp in the system prompt, an unsorted map rendered into the prompt, a tool list whose
order varies, and a policy wording regenerated rather than read. None of these produce an
error. They produce a bill.

So the cache hit rate is a monitored signal, not a thing checked once. A hit rate that falls
to zero is the only symptom.

## Measured figures so far

From the lab runs against the real interface:

| Run | Cost |
|---|---|
| Policy desk, one question | $0.01 |
| Pre-auth summary | $0.10 per run |
| Bill audit | $0.06 per run |
| Extraction, one document | $0.01 |
| Member desk turn | $0.01 |
| Pre-auth agent investigation | $0.13 per run |
| Tariff investigation, 10 calls | $0.15 |

One pre-auth summary run recorded 4,422 input tokens, 4,986 output and 2,351 read from cache,
which is the cache working. That is one run on one synthetic bundle and it is an observation,
not a baseline.

## What that implies at Kaveri's volume

Nothing yet, and round 1 was right to object to the earlier wording. Calling these figures a
floor implies a real bundle could only cost more, which is not established either: a real bundle
is larger, and the cache absorbs a larger share of a larger stable prefix. They are
**observations from a handful of synthetic runs**, and they are not a workload cost model.

Two sentences from the first draft are withdrawn rather than hedged. "A real bundle is larger,
so these are a floor" does not follow, because a larger stable prefix caches better. And "the two
paths that dominate spend will be pre-auth and triage" is a prediction with no measurement
behind it; which paths dominate is an output of the instrumentation, not an input to it.

What a cost model owes, and does not yet have: a per-component token budget, a validated call
volume per capability (blocked on O-7 and O-8), the cache hit rate actually achieved rather than
assumed, and the cost per **completed task** rather than per request, because a request that
needs a second pass is not cheaper.

The two paths that dominate spend will be pre-auth, because of the reasoning tier, and
triage, because of volume. Those are the two to instrument first.

## Open

O-2. No ceiling means no budget. The per-insurer budget enforcement is designed and has no
number to enforce.
