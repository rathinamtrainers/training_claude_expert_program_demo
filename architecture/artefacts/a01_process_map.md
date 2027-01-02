# Artefact 1: the claims process as it runs today

Draft 0.2, round 1 review applied. Source: `../../project/project_brief.md`. Volumes are Kaveri's, not invented.

![Eleven steps, four of them copying](../images/a01.png)

*Eleven steps, four of them copying*

## The two processes

Kaveri runs two flows that meet at settlement.

**Pre-authorisation**, for a planned hospital stay, decided before admission.
**Claim settlement**, after discharge, on the bill and the discharge summary.

## Pre-authorisation, step by step

| # | Step | Who does it today | Where the hours go |
|---|---|---|---|
| 1 | Hospital sends the request and its bundle | Hospital | |
| 2 | Request lands in KaveriCore | System | |
| 3 | Bundle is opened and read | Nurse | 70% are scanned PDFs. This is slow |
| 4 | Member and policy are looked up | Nurse | Retyping from one screen to another |
| 5 | Policy terms checked against the procedure | Nurse | Four insurers, each with several policy products, so more wordings than four. O-9 |
| 6 | Missing documents identified and chased | Nurse | Round trips to the hospital |
| 7 | Room rent and sub-limits computed | Nurse | Arithmetic by hand |
| 8 | Exclusions and waiting periods checked | Nurse | Where mistakes happen |
| 9 | Recommendation written | Nurse | Retyping what the documents said |
| 10 | Doctor review, where required | Doctor | 9 doctors is the bottleneck |
| 11 | Decision recorded and returned | Nurse | |

Median turnaround 4 hours. The 92nd percentile is 19 hours. The SLA is 2 hours. Kaveri misses
it on about one request in five.

**These three figures do not reconcile, and that is carried as a question rather than smoothed
over.** A median of 4 hours against a 2-hour SLA implies at least half of requests miss it, not
one in five. Round 1 raised it and round 2 insisted on it. Three readings are possible: the
one-in-five counts only penalty-bearing misses under some contractual carve-out, the figures
cover different populations or periods, or one of them is wrong. The brief does not say. Open
item O-11, and it matters because the baseline is what improvement is measured against.

## Claim settlement, step by step

| # | Step | Who does it today |
|---|---|---|
| 1 | Bill and discharge summary arrive | Hospital |
| 2 | Discharge summary is read and retyped into a claim record | Clerk |
| 3 | Bill is checked line by line against the tariff and the policy | Clerk |
| 4 | Non-payables, duplicates and room-rent breaches are flagged | Clerk |
| 5 | Payable figure is computed | Clerk |
| 6 | Settlement decided | A person |

SLA is 10 working days.

## Volumes

| Flow | Volume |
|---|---|
| Claims received | About 11,000 a day, 70% as scanned PDF bundles |
| Member contacts | About 4,500 a day, by phone, email and WhatsApp |
| Members served | 1.9 million, across four insurers |
| Network hospitals | 2,400 |
| Operations staff | 310, in two shifts |
| Pre-auth team | 46 nurses, 9 doctors |
| Engineers | 14, one on call at a time |

## Where the time actually goes

Steps 3, 4, 7 and 9 of pre-auth are reading, retyping and arithmetic. None of them is
judgement. They are also where most of the four hours sit. Steps 5, 8 and 10 are judgement and
they are short.

That split is the whole case for Sahaya, and it is why the brief from the Chief Operating
Officer is two things and not one: get inside the SLA, and stop the retyping.

## What this artefact does not claim

The per-step timings are not measured. The brief gives a median, a 92nd percentile and an SLA,
and describes where staff spend their time. The attribution of hours to individual steps above
is reasoned from that description, not from a time study. A real engagement would measure it.

## Corrections from round 1

- The 4,500 daily member contacts are **all channels**: phone, email and WhatsApp. The share
  reaching the Sahaya desk agent is not stated anywhere and is carried as open item O-7.
- The number of pre-auth requests a day is **not stated** in the brief. It is a share of the
  11,000 claims, and both the share and the arrival distribution are open item O-8.
- Admission hours being bursty is a reasonable expectation, not a measured fact. It is written
  here as an assumption to test in the capacity model, not as a property of Kaveri.
