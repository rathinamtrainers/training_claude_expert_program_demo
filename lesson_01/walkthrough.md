# Lesson 1 — the walkthrough

Every run of this lesson, as it actually happened, with the real output and what it proved.
Follow it yourself: the files are all in this repository, and nothing here is code.

Run on 19 Dec 2026, in claude.ai, on **Claude Sonnet 5.5** at **Medium** effort.

## Before you start, every single run

Each run is a **new chat**, and before your first message you check four things:

1. The model reads **Sonnet 5.5**, and the effort reads **Medium**. Keep both the same for
   every run. A model change is a change too, and only one thing may change per run.
2. **No project is selected.** A project brings its own standing instructions and its own
   knowledge files, and then you are testing those instead of your prompt.
3. **Memory is off.** Open the **+** menu and look: no tick means off. Do not click it,
   because clicking turns it on. With memory on, Claude can carry facts across from your
   earlier runs, and a later prompt will look better than it earned.
4. Nothing else in the **+** menu is switched on. There is no longer a web search tick in
   that menu; leave **Research** alone.

The data is invented. Every member, hospital, policy and amount here is made up.

## How you judge a run

Against `data/nurse_check.md`, every time. Never against the run before it. Mark each of
its eight lines Yes, Partly or No, name each shortfall in specific words, and count the
questions the nurse would still have to ask. The target is zero.

---

## Run v0 — one line, nothing else

**Attach** `data/PA-0412_bundle.md`. **Prompt** `prompts/prompt_v0_one_line.txt`:

```text
Summarise this pre-authorisation request.
```

**What came back.** A well-made report: who and what, the clinical case, a cost table
totalling ₹3,63,500, then "Points to check before deciding". It thought first, and the
thinking line read "Checking the claim amounts and policy terms".

**How it scored.** Lines 1, 6 and 7 pass. Line 2 partly: the cost is there, what the policy
pays is not. Lines 3, 4 and 5 fail. No clause number anywhere. The missing X-ray report is
caught, but only because the hospital's own covering letter lists it, so the two documents
Kaveri requires and the hospital never mentioned stay invisible. And it never says what you
have to decide: "points to check before deciding" is not "raise a query to the hospital".
Line 8 partly: a report, not a one-page desk note.

**About five questions left.**

**What it proves.** Every gap is the same kind: **missing context**. The policy wording and
the document schedule were never attached, so no model can produce them. A bigger model
does not know Nilgiri's clause 3.1 either. The fix is the fact.

**One thing worth noticing**, because it is not what you might expect: it invented nothing.
It said outright that the policy was not in the bundle and listed what it therefore could
not check. A capable model does not bluff here. It hands you the hole instead. The nurse is
no better off either way, which is the point.

---

## Run v1 — name the reader and her decision

**One change:** the prompt now says who reads this, that she is clinically trained, and
that she decides one thing: forward, query the hospital, or refer to a doctor.

**Attach** the bundle only, as before. **Prompt** `prompts/prompt_v1_reader_and_decision.txt`.

**What came back.** It opened with "Recommendation: needs documents from the hospital. Hold
it and raise a query. I see no reason for a doctor review on what's here", then "What checks
out", then "What's missing or needs a check".

**How it scored.** Line 5 now **passes**: the action is named in the first line, which v0
never did. The clinical explanation shrank, because the prompt said she knows the medicine.
And there is still no clause number, because the policy is still not attached. Hold on to
that: naming the reader changed how it writes and supplied not one fact.

But two lines **regressed**, and they are the lesson.

**Line 6 fails: it decided for her.** You said she would use the summary to decide one
thing, and it read that as an instruction to supply the decision. Nothing in the prompt
said the decision stays with her.

**Line 7 fails: it went outside the material.** The implant paragraph cites NPPA's knee
implant ceiling, "₹1,13,950, the 2017 figure, revised annually", and admits it has not
checked the current one. That is general knowledge sitting beside bundle facts, and a nurse
could act on it.

**What it proves.** Put the two runs side by side. v0 left the policy hole open and said so.
v1, once it had a reader and a job to be useful at, **filled the hole with what it knew**.
The prompt never said *use only what is attached*, and never said *do not recommend*. Those
two absent constraints are what run v4 adds, each with its reason.

**Keep v1.** The gain is real, and the regressions are the argument for v4 rather than a
reason to go back.

---

## Run v2 — attach the facts

**One change:** the policy wording and Kaveri's document schedule are attached and labelled,
and the prompt says why speed matters.

**Attach** `data/PA-0412_bundle.md`, `data/nilgiri_family_health_shield_extract.md` and
`data/kaveri_document_schedule.md`. **Prompt** `prompts/prompt_v2_context_attached.txt`.

**What came back.** The query named, then the three missing documents by their schedule
codes, then the documents that are present, the timing, the coverage with clause numbers,
and a full admissible-amount table.

**How it scored. Four lines flip at once.**

**Line 2 passes.** What the policy pays is now there: ₹3,10,833 admissible, ₹31,083
co-payment, ₹2,79,750 from the insurer, ₹83,750 borne by the patient. The arithmetic is
right: the room limit is ₹5,000 against ₹7,500 asked, so the clause 3.2 proportion is two
thirds, and it is applied to nursing, surgeon, anaesthetist and theatre and to nothing else.

**Line 3 passes.** Every point of cover carries its clause: 4.3 for the waiting period, 4.2
for the pre-inception trigger, 3.2 for the proportion, 3.3 for the hospital's duty, 5.1 for
the co-payment.

**Line 4 passes.** G3, JR-a and JR-c, named by their codes, which is the set the material
really is missing. v0 and v1 could never have found G3: nothing but Kaveri's schedule says
a government photo ID is required.

**Line 7 passes, and this is the finding worth keeping.** The NPPA implant ceiling that v1
reached for has gone. Given the real policy, it had no need to guess, and it now marks its
own limits instead: "Annexure II isn't in the extract, so I couldn't check the ₹42,000."

So the invented content in v1 was **not a missing rule. It was a symptom of the missing
fact.** Supplying the fact cured it, before any constraint was written. That is worth
sitting with, because the instinct is to answer a wrong statement with a rule telling the
model not to make them.

**Still failing:** it opens by deciding for you ("send a query to hospital, don't forward to
approver yet"), and it is a long report rather than a one-page desk note. Those are exactly
v4 and v5.

**One more thing it did:** in-patient physiotherapy appears in neither list in clause 3.2,
so it said so, left the figure unreduced, and told you what the total becomes if you read
it the other way. A genuine ambiguity in the wording, handled in the open rather than
hidden.

**Keep v2.**

---

## Run v3 — four numbered tasks instead of "summarise"

**One change:** "summarise" is replaced by four numbered tasks, each needing an answer:
state the request, say what the policy allows for each point of cover, check the bundle
against the document schedule, and say what the nurse decides and which facts it turns on.

**Attach** the same three files. **Prompt** `prompts/prompt_v3_numbered_task.txt`.

**What came back.** A bottom line, a timing flag, then four numbered sections.

**How it scored.** The facts did not change and the arithmetic is identical to v2, to the
rupee. **What changed is that nothing could stay vague.**

Look at G4, the consultation notes. v2 marked that row present: the notes give 18 months of
symptoms and a first consultation in June 2025. v3 marks it **present but incomplete**,
because the schedule asks for a date and "June 2025" is a month. The distinction was in the
material all along. Asking for "every document that is missing" as its own numbered answer
is what dragged it out. JR-b went the same way: it now says plainly that it exists only as
the doctor's account, with no separate records behind it.

**Line 1 passes** for the first time. Section 1 states procedure, hospital, member,
admission and cost in one place, because you asked for it as an answer in its own right.

**Line 6 moves without arriving.** It still leads with "can't be forwarded to approver yet".
But section 4 now sets out all three decisions, names the single fact the MO referral would
turn on, and hands judgement back twice, including "both readings are yours to overrule".
That is the difference between being told an answer and being given what you need to answer
yourself.

**Line 7 stays clean**, and it keeps marking its own limits: it cannot confirm the estimate's
letterhead from the text.

**Line 8 has not moved at all.** It is long, and longer than v2. That is deliberate: format
is last, because the format serves the facts and not the other way round.

**It also thought for longer** — 37 seconds, against a few for v2. Four tasks that each need
an answer are work it cannot skim.

**Keep v3.**

---

## Run v4 — four rules, each with its reason

**One change:** four rules are added, and each carries the reason it exists: use only what
is attached, quote the clause, never recommend approval or denial, say when the material is
silent.

**Attach** the same three files. **Prompt** `prompts/prompt_v4_constraints_with_reasons.txt`.

**How it scored. Rows 1 to 7 pass. Only row 8 fails.**

**Row 6 passes outright.** The "bottom line, can't be forwarded yet" opener is gone. Section
4 reads "your decision: which route this request takes", notes that approval or denial
rests with the authorised person under 6.3, then lists the five things the decision turns
on. It stopped telling you the answer and started handing you what you need to reach it.

**Row 7 passes much harder than before.** Clause wording is now quoted rather than
paraphrased, and it says **"not in the material" six times**: the diabetes-to-knee link, the
rounding rule, whether JR-b's narrative is enough on its own, Annexure II, whether nursing
is governed by 3.1 or 3.2, and the absence of any weight or BMI for exclusions 7.4 and 7.9.
That last group is the constraint doing visible work: it is reporting the shape of its own
ignorance.

**The X-ray came out as it should.** JR-a is missing because the schedule requires it and
the six pages do not hold it. The hospital's enclosure list is now context, not the reason.
Earlier runs had the right answer for the weaker reason.

**Two things no earlier run found.** It picked up the overlap rule — where a condition falls
under both 4.2 and 4.3 the longer period applies — and built the MO referral question around
it, which is the real risk in this case: 36 months is not reached until 01-09-2027. And it
spotted that nursing sits under 3.1, grouped with the room cap, *and* under 3.2 as an
associated expense, that the extract never says which governs, and it stated which reading
it used.

**Row 8 is worse than ever, and that is the point.** Four rules with reasons made the reply
longer still. Nothing has yet said one page. Format is last, because the format serves the
facts rather than the other way round.

**Follow-up questions: about one**, and it is one the model correctly hands back — whether
an earlier query already stopped the SLA clock, which only KaveriCore can answer.

**Keep v4.** This is the run the lesson's argument rests on.

### What the four runs together prove

Four changes, four kinds of gap, in an order that was not arbitrary:

- **v1, ambiguous instruction.** Naming the reader changed how it writes and supplied no
  fact. It also made things worse in two ways, which is the honest part.
- **v2, missing context.** The facts closed four rows at once and cured v1's invented
  content without a rule being written.
- **v3, wrong strategy.** The same facts in a different shape stopped anything staying
  vague.
- **v4, absent constraints.** The rules fixed the two behaviours facts alone could not:
  deciding for her, and staying silent about its own silences.

Every one of those is a line the prompt did not contain. None of them is a bigger model.

---

## Run v4b — the change that sounds like an improvement

**One change:** v4 plus one line, "be as comprehensive and thorough as you can".

**Attach** the same three files. **Prompt** `prompts/prompt_v4b_the_change_that_hurts.txt`.

**What we expected, and what happened.** We expected row 7 to break, on the reasoning that
"be thorough" pulls against "say when the material is silent", because reporting a silence
is the opposite of being thorough. **It did not break.** The "not in the material"
admissions went *up*, from six to about nine: the full policy schedule is absent, the
proposal form is absent, whether she had knee symptoms at another provider is unknowable,
and whether clause 6.2 restarts a fresh two hours or only the remainder is undefined.

Row 6 held too. The title reads "No route recommended; that call is yours."

**What got worse is row 8, and not merely in length.** Compare the MO referral section
across the two runs. In v4 it had **one** entry: whether anything puts the knee inside
4.2's 48-month window, which is the actual risk in this case, because if 4.2 applies the
longer period governs and 36 months is not reached until 01-09-2027. In v4b that same
question is **one of four**, beside the nursing line split, the implant invoice and the
diabetes link. The most important fact in the file has been demoted to a quarter of a
section.

Beside it sits material that exists only to be thorough: the ICU limit is not engaged, no
BMI appears anywhere, the health card's four fields match, the HbA1c was taken five days
before receipt and thirteen before admission. None of it is wrong. None of it changes what
the nurse does.

**So the lesson of v4b is not what the sheet predicted.** "Be comprehensive" did not make a
capable model invent things or drop its constraints. **It made it bury the lead.** Against
a two-hour clock that is a real cost: the nurse's eye has further to travel to the one
thing that decides the case.

**Reject v4b.** v5 is built on v4, without this line. That is what the "closest earlier
run" line in the change log is for: you go back to the run that came closest to the nurse's
check, rather than patching the one in front of you.

---

## Run v5 — the format, last

**One change:** fixed headings in a fixed order, one page, the desk's own vocabulary.
**Built on v4, not on v4b.**

**Attach** the same three files. **Prompt** `prompts/prompt_v5_format_and_vocabulary.txt`.

**All eight rows pass.**

**Row 8 finally takes.** DECISION NEEDED, REQUEST, COVER, MISSING AGAINST THE DOCUMENT
SCHEDULE, NOT IN THE MATERIAL, in that order, in about a page, in the desk's words: query
to hospital, MO referral, forward to approver, document schedule.

**Row 5 is answered before anything else is read**, because the decision is the first line
rather than the conclusion. And the 4.2 waiting-period question that v4b had demoted to one
of four is back at the top, named as the second open point.

**The thing most at risk survived.** A one-page rule is exactly the instruction that could
have squeezed out the admissions, and losing them would have been a real loss dressed as
tidiness. NOT IN THE MATERIAL kept five entries, including the one that decides the case:
nothing shows whether the knee had symptoms in the 48 months before inception, because the
proposal form was never provided.

**Follow-up questions: zero**, from about five at v0. Everything still open is handed over
as something only the desk or KaveriCore can settle.

### The deliverable

`preauth_summary.md` now holds the working prompt and the full change log, with what each
run really did. That file is what use case 1 delivers.

---

## Demo 3 — retry before rewriting

**No change at all.** The v5 prompt, the same three files, run four times in four new chats.
Same model, same effort. The question is how much an answer varies when nothing varies.

**Stable in all four runs:** the same three documents missing (G3, JR-a, JR-c); the same
figures to the rupee (₹3,10,833 admissible, ₹31,083 co-payment, ₹2,79,750 payable, ₹83,750
with the patient); the 4.2 waiting-period question raised; the decision left with the
nurse; clauses quoted; and a NOT IN THE MATERIAL section carrying Annexure II.

Wording, ordering and length differed every time. **That is not a finding.** Say so before
anyone starts comparing two runs word by word.

**Two things moved, and they mean opposite things.**

**The nursing conflict — whether 3.1's daily cap or 3.2's proportion governs the nursing
line — appeared in runs 1, 3 and 4 and was missing from run 2.** One absence in four is
noise. If run 2 had been the only run, **Retry** was the right answer, and it would have
come back. Rewriting the prompt there would have been work done against a coin toss.

**G4 is the real catch.** The consultation notes are flagged as present but short of a full
first-consultation date in **run 4 alone**. One appearance in four means three runs lost
something v3 had surfaced clearly. That is not noise. **It is a cause, and it is in the
prompt.** v5 asks for "every document that is missing". G4 is not missing. It is present
and incomplete, and the prompt has no words for that state, so whether it appears at all is
left to chance.

**That is what four identical runs buy you.** A single run cannot tell the difference
between a model having an off moment and a prompt with a hole in it. The rule that follows:
**one odd answer means press Retry; the same weakness twice means stop and find the cause.**

**What it earns the prompt:** a sixth version would ask for documents that are missing *or*
present but incomplete. The lesson stops at v5, but the gap is real and the log should say
so.
