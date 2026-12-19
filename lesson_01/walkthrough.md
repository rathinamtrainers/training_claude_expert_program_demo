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
