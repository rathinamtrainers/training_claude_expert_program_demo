# Pre-auth summary prompt

Sahaya · Kaveri Health Assurance · use case 1, "Brief Claude on one pre-auth bundle"

This is the file use case 1 delivers. In the `sahaya` repository it lives at
`docs/claude_ai/prompts/preauth_summary.md`. Lesson 6 puts the working prompt into the
Pre-auth Desk Project.

It holds three things: the working prompt, the one-line version it replaced, and the log
of every change with the gap each one closed.

Surface: claude.ai, plain chat, memory off for the chat, no project selected. (There is no
longer a web search switch in the + menu; leave Research alone.)
Model: Sonnet 5.5 at Medium effort, the same for every run in the log.
Run on 19 Dec 2026.
Built on: bundle PA-0412. Tested untuned on: bundle PA-0419.

---

## The working prompt

Attach three files: the bundle, the member's policy wording extract, and Kaveri's document
schedule. Then paste this text.

```text
You are assisting a pre-authorisation nurse at Kaveri Health Assurance, a third-party administrator that handles cashless hospital requests for four insurers.

Three files are attached:
- The bundle: the hospital's pre-authorisation request, with Kaveri's intake sheet on top. The intake sheet holds the member's policy facts.
- The policy wording extract for the member's policy (Nilgiri General, Family Health Shield).
- Kaveri's document schedule: the documents Kaveri requires for each type of planned procedure, and the words the desk uses.

The insurer expects a decision within 2 hours of the request arriving. Anything the nurse has to look up for herself costs time against that promise, and a missed promise costs Kaveri a penalty.

The nurse is clinically trained and knows insurance terms well, so do not explain the medicine or the insurance basics. She will use your work to decide one thing: whether the request can go forward, needs documents from the hospital, or needs a doctor to look at it.

Do these four things, and give an answer for each one:
1. State the procedure, the hospital, the member, the admission date and the estimated cost.
2. For each point of cover that applies to this request (waiting periods, room rent, co-payment, any limit), say what the policy allows.
3. Check the bundle against the document schedule for this procedure, and list every document that is missing.
4. Say what the nurse has to decide, and which facts that decision turns on.

Follow these rules. Each one has its reason.
- Use only the three attached files. If something the nurse needs is not in them, write "not in the material". A plausible fact from general knowledge reads exactly like a correct one, and the nurse cannot tell them apart.
- For every point of cover, give the clause number and quote its words. The nurse must be able to check the clause herself in seconds.
- Do not take the hospital's list of enclosures on trust. Count a document as present only if it is actually in the bundle. Hospitals often list a document they forgot to attach.
- Never recommend approval or denial, and avoid wording that leans either way, such as "this should be approved". At Kaveri a named person makes every decision, and the summary must leave that decision visibly to her.

Write the summary as short labelled sections, in this order, and keep it to one page:

DECISION NEEDED — one line: the decision in front of the nurse, and the single fact that drives it.
REQUEST — pre-auth reference, procedure, hospital, member and member ID, admission date, room asked for, estimated cost.
COVER — one line for each point of cover: the clause number, its quoted words, and what it means for this request.
MISSING AGAINST THE DOCUMENT SCHEDULE — each missing document with its schedule code, or "None missing".
NOT IN THE MATERIAL — anything the nurse would need that the three files do not answer, or "Nothing".

Use the desk's own words, as the glossary at the end of the document schedule defines them: document schedule, intake sheet, query to hospital, MO referral, forward to approver, admissible. Write amounts in rupees with Indian digit grouping, such as ₹3,63,500.
```

---

## The one-line version it replaced

Attach the bundle only. Then paste this text.

```text
Summarise this pre-authorisation request.
```

---

## The change log

One change per run. Every run in a new chat. Each run is judged against the nurse's
check (`nurse_check.md`), never against the run before it.

The first three columns were decided before the runs. The last two are written during the
lesson, from what the real output did. A run that made things worse stays in the log.

| Run | The one change | The gap it was meant to close | What actually happened | Kept? |
|---|---|---|---|---|
| v0 | The one-line prompt, bundle only | Baseline | Reads well, unusable. No clause, no document schedule check, never says what she decides. **Invented nothing**: said the policy was absent and listed what it could not check. ~5 questions left. | Baseline |
| v1 | Named the reader, her expertise and the decision she makes; a one-sentence role | Ambiguous instruction: "summarise" for whom, for what | Row 5 closed: the action is in the first line. Clinical detail shrank. **Two rows regressed**: it decided for her, and it quoted an NPPA implant ceiling it had not verified. Still no clause, as expected. | Kept |
| v2 | Attached the policy extract and the document schedule, labelled each file, said why speed matters | Missing context: Claude cannot know the policy or Kaveri's required documents | **Four rows closed at once**: clause numbers, the admissible table, G3/JR-a/JR-c by code, and the invented NPPA line vanished with no rule written. Arithmetic correct. | Kept |
| v3 | Replaced "summarise" with four numbered tasks, each needing an answer | Wrong strategy: the job is extraction and checking, not a prose summary | Same facts, same arithmetic. Nothing could stay vague: G4 went from "present" to present but incomplete, because the schedule asks for a date and the notes give a month. Thought for 37s. Longer again. | Kept |
| v4 | Added four rules, each with its reason: source only, quote the clause, do not trust the enclosure list, never recommend | Absent constraints | **Rows 1-7 all pass.** Stopped recommending; said "not in the material" six times; JR-a now missing because the schedule requires it, not because the hospital listed it. Found the 4.2/4.3 overlap rule and the nursing 3.1-vs-3.2 conflict. Longer still. | Kept |
| v4b | Added "be as comprehensive and thorough as you can" | None. A change that sounds helpful, tried to see what it does | Did **not** invent or drop constraints: the silences went up from six to nine. It **buried the lead**. The 4.2 question, the one fact that decides the case, went from the only MO item to one of four, beside padding that changes nothing. | **Rejected** |
| v5 | Built from the best earlier run, not from v4b. Fixed headings in a fixed order, one page, the desk's vocabulary | Format and vocabulary left open | **All eight rows pass.** DECISION NEEDED first, five headings in order, about a page, the desk's words. The 4.2 question is back at the top. The one-page rule did **not** squeeze out NOT IN THE MATERIAL, which kept five entries. | Kept |
| PA-0419 | v5 unchanged, on a bundle it was not tuned on | Is it describing the job, or memorising one case? | | |

**Closest earlier run before v5:** **v4** (read from this log: v4 passed rows 1-7; v4b passed the same rows but buried what mattered, so it was rejected rather than patched)

**Follow-up questions the nurse still has after v5, on PA-0412:** **0.** Everything still open is listed under NOT IN THE MATERIAL as something only the desk or KaveriCore can settle, which is a handover rather than a gap. v0 left about five.

**Follow-up questions the nurse still has after v5, on PA-0419:** ____
