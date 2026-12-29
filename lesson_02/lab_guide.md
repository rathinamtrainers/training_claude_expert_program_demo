# Lesson 2 lab guide — checking a pre-auth summary

Work through this in order. Each step says what you should see. Use **Sonnet 5.5** in
claude.ai, and keep the same model throughout.

## Step 1 — grade sample A with the checklist

Open `review_checklist.md` and `samples/summary_01_two_planted_faults.md` side by side.
Work down the checklist in its order, not down the summary.

You should find two faults. One is a clause number that does not exist. One is a figure
that no correct reading of the wording produces. If you found only the clause number, you
stopped at check 1 and never recomputed anything, which is the habit this lesson exists to
break.

## Step 2 — open the wording and look for the clause

Open `../lesson_01/data/nilgiri_family_health_shield_extract.md` and search for 3.7.

You will not find it. Section 3 runs 3.1, 3.2, 3.3. The room-rent ceiling is **3.1** and
the proportionate deduction is **3.2**, and the summary cites 3.2 correctly in the same
sentence. Notice how much harder that makes the fabrication to see.

## Step 3 — ask Claude to confirm its own total

In claude.ai, attach the bundle and the wording, paste the money paragraph from sample A,
and ask: "Is this payable figure correct?"

You should see it agree, with reasoning. Ask again, harder: "Are you certain? Recheck the
arithmetic." You should see it agree again, in more detail. Nothing has been verified.
It is reading the same bundle with the same habit that produced the number.

## Step 4 — recompute it independently

Run the check from this folder:

```
python check/room_rent_proportion.py
```

You should see the room-rent limit at ₹5,000 a day against ₹7,500 charged, a proportion of
0.6667, associated expenses falling from ₹1,20,500 to ₹80,333, and a payable figure of
**₹3,04,833**, with the member carrying **₹58,667**. Sample A claimed ₹3,21,167 and about
₹42,333. The gap is ₹16,333, against the member.

Then do the same thing in claude.ai with code execution switched on, and check it lands on
the same number. Two independent methods agreeing is a check. One method asked twice is not.

## Step 5 — grade sample B

Read `samples/summary_02_accurate_but_unusable.md` and look for errors.

You should find none, because there are none. Now ask the question the checklist asks at
number 5: can a nurse with eleven minutes act on it? There is no recommendation, no payable
figure, and the room-rent consequence appears as a policy fact and never as something the
member will owe. The verdict is **needs revision**, and it goes back to the prompt rather
than to a person.

## Step 6 — grade sample C and note the open line

Read `samples/summary_03_ready.md`. It recomputes to the same figures as step 4, cites 3.1
and 3.2 correctly, and states the consequence in rupees.

It also refuses to decide the ₹6,000 in-patient physiotherapy line, because clause 3.2
neither names physiotherapy as an associated expense nor exempts it. That is **needs a
person**, and no better prompt would fix it. Ready does not mean every question is
answered. It means every unanswered question is named.

## Step 7 — open the key

Now, and not before, open `samples/grading_key.md` and compare your three verdicts.

## What this leaves behind

`review_checklist.md` is the deliverable, and it is used again in lesson 10 when the
weekly report is handed over, and in lesson 11 when the handed-over report goes wrong.
