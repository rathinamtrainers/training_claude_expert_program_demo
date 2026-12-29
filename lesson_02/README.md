# Lesson 2 — Is it right? Checking an output and catching invented content

Lesson 2 is taught against **use case 2, checking the summary before a nurse acts on it**.
Lesson 1 produced a prompt that works. Nobody checks what it produces, and this lesson is
that check.

Everything here works on the **same bundle as lesson 1**, `../lesson_01/data/PA-0412_bundle.md`,
and the same wording, `../lesson_01/data/nilgiri_family_health_shield_extract.md`. The data
is not copied: a second copy drifts from the first, and the whole point of this lesson is
that you verify against the source.

All the data is **invented**. No real member is described.

## The files

| File | What it is |
|---|---|
| `review_checklist.md` | What this use case delivers: the order to check in, how to verify each item, and the three outcomes. |
| `samples/summary_01_two_planted_faults.md` | A summary with one fabricated clause number and one wrong total. Grade it first. |
| `samples/summary_02_accurate_but_unusable.md` | Every fact correct, and a nurse still cannot act on it. |
| `samples/summary_03_ready.md` | What ready looks like, including a question it refuses to answer. |
| `samples/grading_key.md` | The answers. Do not open it until you have graded all three. |
| `check/room_rent_proportion.py` | The independent check: recomputes the payable amount from the bundle and the wording, step by step. |
| `lab_guide.md` | The steps, in order, with what you should see. |

## How the lesson runs

1. Grade sample A against the checklist and find both planted faults.
2. Ask Claude whether its own figure is right, and watch it agree. That is not a check.
3. Recompute the figure independently, with code execution, and get a different answer.
4. Grade sample B, which has no errors at all, and decide what to do with it.
5. Grade sample C and see that "ready" means every open question is named, not answered.

## What you can do afterwards

Classify any Claude output as ready, needs revision or needs a person, and verify a
citation rather than trust it.
