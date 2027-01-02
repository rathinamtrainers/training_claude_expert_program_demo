# Artefact 20: the capacity model

Draft 0.2. Written in round 2, arithmetic corrected in round 3. Rounds 1 and 2 both found capacity described as a list of
unknown inputs rather than modelled. This artefact is the model. It is parameterised, every
assumed range is marked, and it is run locally as the brief requires.

![Ranges, not a number](../images/a20.png)

*Ranges, not a number*

## What it computes

Three things, in order.

1. Whether a pre-auth can finish inside its deadline at a given arrival rate.
2. Which component fails first as the rate rises.
3. What has to be true for the 98th percentile to hold.

## The parameters

Measured means it comes from the brief. Assumed means a range this model supplies for
sensitivity, and the range is not a claim about Kaveri.

| Symbol | Meaning | Value | Source |
|---|---|---|---|
| `C` | Claims a day | 11,000 | Measured |
| `f_pa` | Share of claims that are pre-auth | 0.15 to 0.35 | **Assumed.** O-8 |
| `A` | Pre-auth requests a day | `C x f_pa` = 1,650 to 3,850 | Derived |
| `p` | Peak-hour share of a day's arrivals | 0.15 to 0.25 | **Assumed.** Admission hours |
| `A_peak` | Peak arrivals an hour | `A x p` = 247.5 to 962.5 | Derived |
| `T_sla` | End-to-end deadline | 120 minutes | Measured |
| `s_sahaya` | Sahaya's share of the deadline | **Unknown.** O-1 | Modelled at 0.1 to 0.5 |
| `t_model` | Sahaya's own time per request | 0.5 to 3 minutes | From lab runs, scaled for real bundle size |
| `t_nurse` | Nurse handling time after Sahaya | 5 to 15 minutes | **Assumed.** O-8 |
| `t_doc` | Doctor review time | 10 to 20 minutes | **Assumed** |
| `f_doc` | Share needing a doctor | 0.1 to 0.4 | **Assumed** |
| `N_n` | Nurses on shift | 23, being 46 over two shifts | **Derived, not measured.** The brief gives the team size and two shifts. It does not say the split is even, nor that all of them are on pre-auth at once |
| `N_d` | Doctors on shift | 4 or 5, being 9 over two shifts | **Derived, not measured.** Same caveat |
| `Q` | Provider concurrency available to Sahaya | **Unknown.** Must be established | Blocker |
| `B` | Per-insurer budget | **Unknown.** O-2 | Blocker |

## The service capacity, which is where an earlier draft went wrong

Headcount bounds service, not demand. The human service rate is:

```
  nurse capacity per hour   = 60 / t_nurse x N_n      = 92 to 276
  doctor capacity per hour  = 60 / t_doc  x N_d       = 12 to 30
  doctor demand per hour    = A_peak x f_doc          = 24.75 to 385
```

**A claim made in round 2 is withdrawn here.** That draft said the doctor step binds across most
of the parameter space. Round 3 checked it and it does not follow. The two steps were compared in
different units: doctor capacity is reviews an hour, and only `f_doc` of cases need one, so in
incoming cases it is `mu_d / f_doc`, which is 30 to 300 cases an hour. The honest comparison is:

```
  the doctor step binds when   f_doc > (N_d x t_nurse) / (N_n x t_doc)
```

And both orderings occur inside the allowed ranges. At `t_nurse` 15, `N_d` 5, `t_doc` 10,
`f_doc` 0.1 the nurse step binds. At `t_nurse` 5, `N_d` 4, `t_doc` 20, `f_doc` 0.4 the doctor
step binds. Worse, at even the **lowest** peak rate the nurse step is overloaded whenever
`t_nurse` exceeds 5.58 minutes, which is most of its assumed 5 to 15 minute range.

So what this model actually supports is narrower and is stated as such: **human capacity
plausibly dominates, and both the nurse step and the doctor step need measuring before anything
is claimed about which one binds.** Naming a winner would need a sampling grid over the
parameters, a weighting, and a dependence assumption, none of which exists.

Two things also conflated in the round 2 text: making a recommendation a doctor accepts quickly
lowers `t_doc`. It does not lower `f_doc`, which is how many cases need a doctor at all, and
that is set by clinical policy rather than by Sahaya.

## The deadline arithmetic

```
  budget_sahaya = T_sla x s_sahaya            = 12 to 60 minutes
  t_model must be < budget_sahaya             satisfied across the whole assumed range
  queue_wait   = T_sla - t_model - t_nurse - (f_doc x t_doc)
```

Two corrections from round 3. The optimistic endpoint is **113.5** minutes, not 111. And
averaging `f_doc x t_doc` describes no actual case: a case either needs a doctor or it does not,
so the two paths are reported separately.

| Case | Optimistic headroom | Pessimistic headroom |
|---|---|---|
| Needs a doctor | `120 - 0.5 - 5 - 10` = 104.5 min | `120 - 3 - 15 - 20` = 82 min |
| Does not | `120 - 0.5 - 5` = 114.5 min | `120 - 3 - 15` = 102 min |

These are **mean service times**, not a 98th percentile bound, and they exclude Sahaya's own
queueing and retries. They show that Sahaya's service time is not what consumes the deadline.
They do not show that the deadline is met, which is a percentile question the load test answers.

**So the architecture's contribution to the SLA is mostly not its own latency.** It is reducing
how much work reaches the human queues and how long each human step takes. Which of those two
matters more is unresolved, per the section above.

## Where Sahaya itself fails first

In rising order of rate:

| Rate | First constraint |
|---|---|
| Low | None. Lab runs complete in seconds |
| Moderate | `Q`, provider concurrency, on the live path at peak |
| Moderate | The India-confined path separately, with its own concurrency and a possibly different model |
| Higher | Budget `B`, which refuses work rather than slowing it |
| Higher | Batch and live contention, absent the reservation in the deployment document |

`Q` being unknown is the most important gap in this model. Every figure above assumes Sahaya's
own service time is concurrency-limited, not compute-limited, and nothing has established the
limit.

## Admission control and reservation

| Rule | Value |
|---|---|
| Live work reservation of `Q` | 70 per cent, reviewed after the load test |
| Batch shed before live | Always |
| Refuse rather than queue past the deadline | Always |
| Escalate when remaining time is less than the **pessimistic** handling time for that case's own path: 82 minutes if a doctor is needed, 102 if not | Always. Round 3 was right that the averaged trigger, 23 minutes, was unsafe: it fires after the deadline is already lost for a case needing a doctor |

The last row is the operational answer to the deadline, and it is assignable: the case goes to a
named queue, with an acknowledgement requirement, and is escalated again if not acknowledged.

## Recovery objectives

| Path | Objective |
|---|---|
| Live pre-auth | No in-flight request lost. A restart re-drives from the stand-in |
| Correction refund | No double payment, no silent loss. Artefact 18 |
| Nightly batch | Resumable. No double submission. A night missed is caught the next night |
| Eval suite | Resumable. Results are reproducible from the record |

## The load test

Run locally, against the stand-in, with the provider calls faulted and rate-limited
deliberately. It sweeps `f_pa` and `p` across their ranges, reports the first failing
component, the achieved percentile against the modelled deadline, and the cache hit rate under
load. The test fails if the first failing component is anything other than provider concurrency,
because that would mean something in Sahaya's own design binds before the external limit.

## What this model does not establish

It does not establish Kaveri's real arrival pattern, human service times, staffing split, or
provider concurrency. Six of fourteen parameters are assumed and two more are derived from the
brief rather than measured.

It establishes three things only. Sahaya's own service time fits inside the deadline across every
assumed range. Human capacity plausibly dominates, in a way that needs measuring at both the
nurse and the doctor step. And provider concurrency, `Q`, is the most important single unknown,
because every figure here assumes Sahaya is concurrency-limited rather than compute-limited and
nothing has established the limit.

A reviewer should treat the ranges as a worksheet, not a forecast.
