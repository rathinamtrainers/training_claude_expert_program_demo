# Artefact 10: retrieval

Draft 0.2, round 1 review applied. Reasoning in D-10.

![Which failure do you prefer](../images/a10.png)

*Which failure do you prefer*

## The corpus

| Body of text | Size | Changes |
|---|---|---|
| Policy wordings | Four insurers | Rarely, on renewal |
| Exclusion tables | Four | With the wording |
| Hospital tariff agreements | 40 hospitals in the synthetic set, 2,400 in reality | Annually, per hospital |
| Regulator-style circulars | A small set | Occasionally |
| Claim history | Two years | Daily, but it is data, not text |

## The three options

| Option | Fits when | Risk |
|---|---|---|
| Pre-built retrieval pipeline | Corpus is large and the right passage is not selectable | Retrieves the wrong clause and cites it confidently |
| Agentic search with tools | Corpus is explorable and the query is open-ended | Slower, more calls |
| Full relevant text in context | Corpus is small, the right document is selectable | Larger requests |

## The decision

Full text in context for the policy wording, because the question almost always names the
policy, so the right wording is selectable without searching for it. Caching absorbs the size.

Tariff agreements at 2,400 hospitals are a different problem, and that is where the index earns
its keep. The index is built, not deferred. The tariff researcher currently selects by
hospital, which works because the question names the hospital.

## Why not index now

The failure mode of a retrieval pipeline on this corpus is the worst available. A wrong clause
retrieved and then cited is an answer that looks exactly like a correct one, carries a clause
number, and is wrong about somebody's money. Against that, the cost of not indexing is a larger
request, which caching mostly pays for.

This is a decision about which failure we prefer, and it is reversible.

## What would change it

1. The corpus grows past what fits comfortably, which the 2,400 tariff agreements may do first.
2. Measurement shows context size rather than model time drives latency.
3. A question arrives that does not name its policy or its hospital.

Any one of those, and the next step is a pipeline with the retrieved clause verified against
the source before it is cited.

## Open

None. The decision is provisional by design, and the trigger conditions are written down.

## Correction from round 1

**The index is built. Only the policy-wording path defers it.** The first draft read as though
retrieval was deferred altogether, while other documents deployed a local index. Both the brief
and this set require the index: chunking, hybrid search, reranking and fallback are built, and
the 2,400 tariff agreements are a real retrieval problem.

So the decision is narrower than it looked. Policy wording is loaded whole, because the question
names the policy. Tariff agreements go through the index. A retrieved clause is verified against
its source before it is cited, which is the control that makes retrieval safe enough to use.

**What is unmeasured, and is written here as unmeasured:** the corpus size in tokens, the query
distribution, and whether a question ever arrives without naming its policy. The decision rests
on the expectation that it does not. That expectation is testable and has not been tested.
