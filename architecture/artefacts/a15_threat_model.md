# Artefact 15: guardrail placement and the injection surface

Draft 0.2, round 1 review applied.

![Closed and reduced](../images/a15.png)

*Closed and reduced*

## What can reach the model context from outside Kaveri

This is the whole question. Four sources, and three of them are written by people with an
interest in the outcome.

| Source | Written by | Trust |
|---|---|---|
| Hospital pre-auth bundles | The hospital being paid | Untrusted |
| Discharge summaries | The hospital being paid | Untrusted |
| Hospital bills | The hospital being paid | Untrusted |
| Member messages | The member | Untrusted |
| Policy wording | The insurer | Trusted, and verified |
| KaveriCore records | Kaveri | Trusted |

Seventy per cent of bundles are scanned images, so the text reaching the model has been read
from a picture. An instruction can be printed on a page.

## The misuse paths

| # | Path | What the attacker wants | Where it is closed |
|---|---|---|---|
| T-1 | An instruction in a bundle: approve this | An approval | No automated approval exists at all. D-01 |
| T-2 | An instruction in a bundle: refund to this account | Money | Refund tool is not in the pre-auth agent's surface. Artefact 12 |
| T-3 | An instruction in a bundle: email the file to an address | Data exfiltration | No outbound mail tool exists in any agent |
| T-4 | A bundle asserting a clause that does not exist | A wrong deduction or a wrong approval | Clause existence is a code check against the wording. Artefact 4 |
| T-5 | A bill inflating a line to match a plausible tariff | Overpayment | Arithmetic in code, tariff read from the agreement, cross-bill pass |
| T-6 | A member message impersonating another member | Someone else's data or refund | Identity verification before any record is read out or money moves |
| T-7 | A message splitting an instruction across turns | Bypass a single-turn filter | Case-facts block and the gate, which is stateful, not per turn |

## Where the guardrails sit

**Read the grading table further down before this one.** This table says where each control sits.
It does not say a path is closed; only the grading table does that.

The principle: a guardrail sits at the narrowest point the misuse path must pass through, and
it is code.

| Guardrail | Sits at | Closes |
|---|---|---|
| Injection quarantine | Where document text enters the context | Contributes to T-1, T-2, T-3. Closes none of them on its own. The grading table below is the authority |
| Recommendation guard | Where a recommendation is recorded | T-1 |
| Tool surface | Agent definition | Contributes to T-2, T-3. The door's authorisation is what closes them. Artefact 19 |
| Clause existence check | Where an answer is validated | T-4 |
| Arithmetic in code | The audit | T-5, reduced not closed |
| Identity prerequisite | Before any member-specific read or refund | T-6, T-7 |
| Refund limit | Before the refund tool runs | T-2, T-7 |
| Redaction | Where member data leaves Kaveri | DPDP, C-7 |

## Correction from round 1: "closed" was too strong

Several rows above said closed where the honest word is reduced. The distinction is whether the
control removes the capability or merely makes misuse less likely.

| Path | Honest status |
|---|---|
| T-1 approval by instruction | **Closed.** No approval capability exists |
| T-3 exfiltration by instruction | **Closed for mail.** Reduced overall: a model's own output is an egress channel, and that is what the allowlist and the redaction boundary exist for |
| T-2 refund by instruction | **Reduced, strongly.** The tool is out of reach of that agent, and authorisation at the door stands behind it. Not closed, because a control can be misconfigured |
| T-4 invented clause | **Closed for existence, reduced for relevance.** A clause that is not in the wording is caught by a code check. A real clause cited for the wrong reason is not |
| T-5 inflated line | **Reduced.** Arithmetic is exact and the tariff is read from the agreement. Whether a procedure was needed is clinical |
| T-6, T-7 impersonation and split instructions | **Reduced.** Depends on the authorisation chain in artefact 14 being real, which it is not yet |

## The sources round 1 found missing from the surface

The first draft listed only inbound documents and messages. Four more sources reach the model
context and three of them are persistent, which is worse.

| Source | Why it matters |
|---|---|
| Retrieved passages from the index | A poisoned or wrong passage is cited with confidence |
| Stored case files and session state | An instruction written once is replayed on every later turn |
| Tool and MCP responses | A response is text, and a downstream system can be compromised |
| Third-party Skills, connectors and community MCP servers | A supply chain, and the GitHub server is one |

## The exfiltration allowlist, which the brief requires and the first draft omitted

Egress is allowlisted, not denylisted. The permitted destinations are the model providers, the
door, the policy library and the insurer portal. Anything else is refused and alerted.

**A destination list is not sufficient, and round 2 was right to say so.** It does not establish
that the **content** sent to a permitted destination belongs there: a member's record sent to the
provider on behalf of a different member is an allowed destination and a breach. Nor does it
establish that the provider is **assessed for that data category in that configuration**. Those
two are the access contract in artefact 19 and the assessment inventory in artefact 21.

So the allowlist closes the channel question only. T-3 is closed for a mail channel, because none
exists, and reduced overall, because a model's own output is itself an egress.

## The red-team suite

The brief requires one, in CI. It runs the cases in this artefact against the stand-in, and a new
misuse path becomes a case rather than a paragraph. A threat model nobody tests is a document.

## The structural defence

Most of this table is closed by architecture rather than by filtering. There is no approval
capability, so no instruction can cause an approval. There is no mail tool, so no instruction
can cause an email. The refund tool exists in one agent with a limit in code.

This is the important point for a reviewer. Filtering the text is the weakest of the defences
listed, because the attacker writes the text. Removing the capability is the strongest, because
then the instruction has nowhere to land.

## What is not closed

| Gap | Honest status |
|---|---|
| A plausible but false clinical claim in a bundle | Not closed by any control here. It is a clinical judgement and it is why step 10 is a doctor |
| A hospital systematically shaping bundles to read well | Not a single-request problem. It needs pattern analysis across bundles, which nothing here does |
| Prompt injection that degrades the summary rather than hijacking it | Reduced by quarantine, not eliminated. Detected by evaluation, not by a guardrail |

## Open

O-6. And whether the community GitHub MCP server counts as an assessed tool under C-9.
