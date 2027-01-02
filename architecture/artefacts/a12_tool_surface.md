# Artefact 12: the tool surface, agent by agent

Draft 0.2, round 1 review applied. Reasoning in D-12 and D-18. Two principles at once: selection reliability, and least
privilege.

![A tool list is not a lock](../images/a12.png)

*A tool list is not a lock*

## The available tools

From the door: member record, member claims, policy terms, policy wording, pre-auth request,
pre-auth bundle, claim progress, hospital tariff, correction refund. Plus recommendation
recording and escalation.

## Who gets what

| Agent | Tools | Count | Notably absent |
|---|---|---|---|
| Pre-auth summary | pre-auth request, pre-auth bundle, member record, policy terms, policy wording | 5 | Refund, claim progress |
| Pre-auth investigation | the five above, plus member claims and recommendation recording | 7 | Refund |
| Member desk | member record, member claims, claim progress, policy terms, correction refund, escalation | 6 | Policy wording, bundles, tariffs |
| Bill audit | policy terms, hospital tariff, member claims | 3 | Refund, wording, bundles. `member_claims` is scoped to the member on the bill and is what makes a cross-episode duplicate findable. See the resolution below |
| Extraction | none. It is given the document | 0 | All |
| Claims-history researcher | member claims, claim progress | 2 | Tariffs, refund |
| Tariff-agreement researcher | hospital tariff, hospitals | 2 | Claims, refund |
| Published-rates researcher | published rates | 1 | Everything internal |
| Tariff coordinator | delegation and verification only | 2 | All data tools |
| Triage | none | 0 | All |

## The two reasons, separated

**Selection reliability.** No agent holds more than seven tools. An agent with eighteen picks
worse than one with five, because every extra tool is another wrong option. The pre-auth
investigation at seven is the widest surface in the system and is the one to watch.

**Least privilege.** The refund tool reaches exactly one agent, the member desk, and a gate
sits in front of it there. No researcher, no auditor and no summariser can move money, whatever
a document embedded in a bundle asks them to do.

## The coordinator holds no data tools

It delegates and it verifies. That is not a restriction for tidiness: a coordinator that can
fetch data will fetch data, and then the researchers' partition stops meaning anything and the
brief's attribution becomes unreliable.

## The risk this creates

An agent missing a tool it needs does not produce an error. It produces a confident answer
without the fact it could not look up. The pre-auth agent already demonstrated this in the
lab: it reported, correctly, that it had no tool to read the bundle. That it said so is the
good case. The bad case is silence.

So the measurement includes tool-selection accuracy per agent, and a standing check for answers
that assert something no available tool could have established.

## Open

None. The table is decided and is the cheapest artefact to re-test.

## Correction from round 1: this table is not authorisation

The first draft used the tool surface for two jobs and it can only do one.

**What it does.** It improves tool selection, by keeping each agent's choice set small. That is a
reliability control and this table is a good one.

**What it does not do.** It does not authorise anything. A compromised client can call the MCP
service directly, whatever an agent's tool list says. Nor does an agent holding the refund tool
mean the **requester** is entitled to a refund.

So authorisation is enforced at the door, per request, independent of the caller's prompt: which
member, which insurer, which operation. See D-18.

## Evidence paths the table blocked, found in round 1

Two agents cannot do their stated job with the tools listed.

| Agent | Stated job | Missing |
|---|---|---|
| Bill audit | Flag duplicates against history | It has policy terms and tariff only. A duplicate across episodes needs claim history |
| Extraction | Validate a total against line items | It has no tools at all, which is right, but the validation then has to be in code, and that is not stated anywhere |

Both are now resolved rather than merely recorded, because round 2 was right that leaving them
open made the matrix unusable.

| Agent | Resolution |
|---|---|
| Bill audit | Gains `member_claims`, scoped to the member on the bill. A duplicate across episodes cannot be found without it. Three tools, still the narrowest surface that does the job |
| Extraction | Keeps no tools. Total-against-line-items validation is in code, in the extractor, not a tool call. That is now stated rather than implied |
| Member desk | Policy questions are **dispatched** to the policy capability, not answered from the desk's own tools. The desk holds no policy wording, which is why it cannot cite a clause and must not try |
| Tariff coordinator | Its `verify_fact` authority is specified in artefact 22, not left as a word |

The rule behind all four: a capability's evidence requirements are established first, then the
surface is drawn to fit them. A surface drawn first and widened later stops meaning anything.
