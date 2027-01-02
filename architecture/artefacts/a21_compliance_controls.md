# Artefact 21: the compliance control set

Draft 0.1, written in round 2. The brief requires a compliance control set for DPDP and the
HIPAA-style terms. Rounds 1 and 2 both found it missing, and round 2 correctly refused to let it
be deferred as owed work, because it is an architecture obligation.

![Obligation, control, evidence](../images/a21.png)

*Obligation, control, evidence*

In the build everything is synthetic, so these are demonstrated controls and documented
evidence, not a live compliance posture. That is the brief's boundary, and it does not reduce
what has to be designed.

## Obligation to control to evidence

| # | Obligation | Source | Control | Evidence |
|---|---|---|---|---|
| 1 | Personal data processed lawfully and for a stated purpose | DPDP 2023 | Purpose recorded per capability; no capability reads data outside its purpose | Purpose register, door logs scoped per capability |
| 2 | Data minimisation at the model boundary | DPDP 2023 | Redaction before egress; the request carries the case, not the corpus | Egress log with field-level record of what crossed |
| 3 | No identifiable data to an unassessed tool | Board AI policy | Assessment inventory, below. Egress allowlist | The inventory, and a refused-egress log |
| 4 | Retention limits | DPDP 2023 | Per-store retention, below | Deletion job records |
| 5 | Access control and accountability | DPDP 2023 | The access contract, artefact 19 | Per-request door logs naming a real person |
| 6 | Atlantic Crest: model calls stay inside India | Contract | Residency label on the data; India-confined route is initial and only | Route recorded per call, with the profile used |
| 7 | HIPAA-style terms, the rest of them | Contract | **Unknown.** O-6 | None yet. The compliance claim is blocked on this |
| 8 | Hosted Managed Agents not used for this data | Eligibility | Self-hosted runtime, D-14 | The architecture itself |
| 9 | Auditable automated decisions | CRO | Every answer carries its clause or its source; every call is traced | Trace plus citation, per recommendation |
| 10 | No automated approval | CRO | The authority does not exist, artefact 19 | Absence is the evidence. Tested in the red-team suite |
| 11 | Breach and incident handling | DPDP 2023 | Incident path in the runbook, with the DPO named | Incident records |

Row 7 is the honest hole. Until the DPO states what the HIPAA-style terms require, this set
cannot claim compliance with them, and saying it does would be the worst kind of overclaim.

## The data custody inventory

Every store holding member data, not only traces. Round 2 was right that the earlier draft
reduced this to traces.

| Store | Holds | Identifiable? | Retention | Deletion |
|---|---|---|---|---|
| KaveriCore | Claims, members, policies | Yes | Kaveri's existing policy. Not Sahaya's to set | Not Sahaya's |
| Pre-auth bundles, including scans | Clinical documents, images | Yes, and inside images | Until the claim closes plus the stated period | With the claim |
| Extracted claim records | Structured clinical data | Yes | With the claim | With the claim |
| Member desk case files | Conversation facts, amounts promised | Yes | Short. Days, not months | Scheduled job |
| Named investigation sessions | Tariff work, may cite claim history | Sometimes | Short | Scheduled job |
| Batch inputs and outputs | Summaries and records in bulk | Yes | The run, plus a short grace | On completion plus grace |
| Traces | Request detail, possibly identifiers | Yes | **Unknown.** O-4 | Blocked on O-4 |
| Cost and token metrics | No member content | No | Long. It is operational history | Not required |
| Evaluation golden sets | Synthetic only, by rule | No | Indefinite | Not required |
| Clerk queue | Doubtful fields awaiting review | Yes | Until reviewed plus a short grace | On review |
| Correction ledger | Member, claim, amount, requester | Yes | Long. It is a financial record | Not deleted. Financial retention wins |
| Provider-side cache and retention | Whatever was sent | Yes | **The provider's configuration, which must be set and recorded** | Configured, not assumed |
| Backups of any of the above | As above | Yes | Must match the source store | The gap most compliance designs miss |

Two rows carry the lesson. The provider's own retention is a custody decision and it is
configured rather than hoped about. And a backup that outlives its source store makes the
retention policy untrue.

## The assessment inventory

The board policy says no identifiable data to an unassessed tool. That needs a register, not a
sentence.

| Tool or provider | Data category permitted | Approved configuration | Assessed by | Status |
|---|---|---|---|---|
| Primary model provider | Member data, redacted, non-Atlantic-Crest | Named retention setting, no training use | DPO | Required before first real use |
| India-confined provider | Atlantic Crest member data, redacted | India-confined profile, global routing disallowed | DPO | Blocked on O-3 |
| claude.ai Projects | **Synthetic only** | Assessed surface, no member data | DPO | Separate boundary |
| Community GitHub MCP server | Repository content, no member data | Pinned version | Engineering, then DPO | Open. Round 1 raised it |
| The local index | Policy and tariff text, no member data | Local | Engineering | Fine |

A tool not in this register may not receive identifiable data. That is the control; the register
is the evidence.

## Multimodal redaction, and its failure mode

Seventy per cent of claims arrive as scans. Redaction on text does nothing for a name printed in
an image.

| Step | Rule |
|---|---|
| Detect | Identifiers located in the image before it reaches a model |
| Act | Masked in the image, not merely omitted from the extracted text |
| Fail | Detection failure is **detected**, by a check on the output, and the document is held |
| Fail safe | A document that cannot be redacted with confidence goes to a person. It does not go to a model |

The last row is the one that matters. An undetected redaction failure is an egress of
identifiable data that nobody knows happened, which is exactly what rows 2 and 3 of the
obligation table exist to prevent.

## What is not claimed

No compliance claim is made for the HIPAA-style terms, because O-6 is unanswered. No anonymity
claim is made for redacted data: removing identifiers reduces exposure and does not make health
data anonymous, and treating it as anonymous would be the single most dangerous sentence this
set could contain.
