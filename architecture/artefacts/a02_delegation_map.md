# Artefact 2: what Claude does, what people keep, what is shared

Draft 0.2, round 1 review applied. The eleven pre-auth steps and the six settlement steps from artefact 1.

![Machine, person, shared](../images/a02.png)

*Machine, person, shared*

Three values only. **Claude** means Sahaya does it and nobody checks each one. **Shared**
means Sahaya does it and a person reads the result before it counts. **Person** means Sahaya
does not do it.

## Pre-authorisation

| # | Step | Who | Why |
|---|---|---|---|
| 1 | Hospital sends the request | Person | Outside Kaveri |
| 2 | Lands in KaveriCore | Person | System of record, untouched |
| 3 | Read the bundle, scanned pages included | Claude | Reading is not judgement |
| 4 | Look up member, policy, terms | Claude | This is the retyping |
| 5 | Check terms against the procedure | Shared | Judgement, but cited, so a nurse can check it fast |
| 6 | Identify missing documents | Claude | A list, checkable at a glance |
| 7 | Compute room rent and sub-limits | Shared | Arithmetic in code, figures shown with the clause |
| 8 | Check exclusions and waiting periods | Shared | Highest-consequence judgement in the flow |
| 9 | Draft the recommendation | Shared | Drafted by Sahaya, owned by the nurse |
| 10 | Doctor review where required | Person | Clinical judgement |
| 11 | Record the decision | Person | A named person presses the button |

## Claim settlement

| # | Step | Who | Why |
|---|---|---|---|
| 1 | Bill and summary arrive | Person | Outside Kaveri |
| 2 | Summary to claim record | Shared | Doubtful fields go to a clerk queue, not into the record |
| 3 | Bill checked against tariff and policy | Shared | Sahaya flags, a clerk confirms |
| 4 | Flag non-payables, duplicates, breaches | Claude | Each flag carries its clause |
| 5 | Compute the payable figure | Claude | Code arithmetic, reproducible to the paisa |
| 6 | Decide settlement | Person | Money |

## Member service

| Step | Who | Why |
|---|---|---|
| Sort an incoming message into an intent | Claude | 4,500 a day. Volume work |
| Answer a status question | Claude | Read from the record, stated with its source |
| Answer a policy question | Shared | Answered from the wording with the clause, or refused |
| Refund a correction up to Rs 20,000 | Claude, gated | The one signed exception. Identity first, logged, limit in code |
| Refund above the limit | Person | Outside the exception |
| Hand over to a person on request | Claude | The handover is automatic. What happens next is a person |

## The rule behind the column

Nothing is marked Claude if being wrong about it is irreversible. Everything irreversible is
Person or is a gated exception with a limit enforced in code. That single rule is the whole
risk position, and it comes from the Chief Risk Officer rather than from the architect.

## Counts

Of the eleven pre-auth steps: three Claude, four Shared, four Person. Of the six settlement
steps: two Claude, two Shared, two Person. Sahaya touches most of the flow and decides none
of it.

## Corrections from round 1

**The review boundary is stated once, here, and the other documents defer to it.** Round 1
found three different versions of it across the set.

| Step | Who decides | Who reviews | Reference |
|---|---|---|---|
| Pre-auth recommendation | The nurse, or a doctor where required | The nurse reads every recommendation | Brief section 1 |
| Recording the pre-auth decision | The nurse, in KaveriCore | Not Sahaya's write | Brief section 6 |
| Extraction field above the confidence threshold | Enters the record | Sampled, not case by case | Artefact 4 |
| Extraction field below it | A clerk | Case by case | Brief section 5 |
| Bill audit flag | Sahaya flags, a clerk confirms | Case by case | Brief section 5 |
| Settlement | A person | Case by case | Brief section 6 |
| Correction refund under the limit | Sahaya, gated | Logged and reconciled, not pre-approved | Signed exception |

**A note on the Shared rows.** "Shared" above means a person reads the result before it counts.
It does not mean a person re-does the work. Where a row says sampled rather than case by case,
the sampling rate is an output of the evaluation charter, not a number assumed here.
