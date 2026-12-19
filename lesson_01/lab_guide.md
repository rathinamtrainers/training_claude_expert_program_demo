# Lesson 1 — lab guide

Do this yourself, start to finish. Everything you need is in this repository, there is
nothing to install, and no code is written at any point.

You will take one weak prompt and rebuild it, changing **one thing per run**, until a
pre-authorisation nurse can act on the output without asking you a single question.

What came back when we ran it, and what each run proves, is in `walkthrough.md`. Read a
step here, do it, then read that run there.

---

## Before you start

### Step 1 — Get the files

Clone this repository, or download it. Everything the lab needs is under `lesson_01`.

```
git clone https://github.com/rathinamtrainers/training_claude_expert_program_demo.git
```

### Step 2 — Point RTC_DEMO at your clone

Every command below uses `$env:RTC_DEMO`, so you set the path **once** and then paste the
rest without editing anything. Put your own clone path in the command.

```
[Environment]::SetEnvironmentVariable("RTC_DEMO","C:\training_claude_expert_program_demo","User"); $env:RTC_DEMO="C:\training_claude_expert_program_demo"
```

The first half saves it for every future terminal, the second half makes this terminal see
it now. **That is the only time you type a path.** Every command after this reads
`$env:RTC_DEMO`, and if a terminal has forgotten it there is a one-line recall above each
command that needs no path. Check it worked before you go on, and expect your clone path back:

```
$env:RTC_DEMO
```

### Step 2b — Put the three files you will attach on your desktop

You attach the bundle alone for the first two runs, and all three from v2 onwards. Having
them on the desktop makes each run a drag rather than a hunt.

**New terminal?** Run this first. It pulls the path you saved in Step 2 into this terminal,
and it needs no path typed:

```
$env:RTC_DEMO = [Environment]::GetEnvironmentVariable("RTC_DEMO","User")
```

```
Copy-Item "$env:RTC_DEMO\lesson_01\data\PA-0412_bundle.md","$env:RTC_DEMO\lesson_01\data\nilgiri_family_health_shield_extract.md","$env:RTC_DEMO\lesson_01\data\kaveri_document_schedule.md" "$env:USERPROFILE\Desktop"
```

### Step 3 — Read the nurse's check before you run anything

Open `data/nurse_check.md` and read its eight rows. This is what every run is judged
against, and you decide it **before** the first output, not after.

Those eight rows are referred to throughout as "line 1", "line 6" and so on. They are rows
of the check sheet, **not** lines of Claude's reply. In short, can the nurse see:

1. the procedure, hospital, member and admission date;
2. what it will cost, and what the policy will actually pay;
3. the clause behind each point of cover, with its number;
4. which documents are missing against Kaveri's schedule;
5. what she has to decide: forward, query the hospital, or refer to a doctor;
6. that the decision is left to **her**, with no wording leaning to approve or deny;
7. nothing stated that is not in the material;
8. all of it on one page, in the desk's own words.

Keep the sheet open beside the browser. Marking a run from memory is how a run gets marked
generously.

Judge each run against this sheet, never against the run before it. That rule is the whole
discipline of the lab: compared with the previous answer, almost anything looks like
progress.

---

## Every run, without exception

Each run is a **new chat**. Before your first message, check four things:

1. The model reads **Sonnet 5.5** and the effort reads **Medium**. Keep both for every run.
   A model change is a change too, and only one thing may change per run.
2. **No project is selected.** A project brings its own instructions and its own knowledge
   files, and then you are testing those instead of your prompt.
3. **Memory is off.** Open the **+** menu and look. No tick means off. **Do not click it**
   — clicking turns it on. With memory on, Claude carries facts from your earlier runs, and
   a later prompt looks better than it earned.
4. Leave everything else in that menu alone, **Research** included.

Then: attach the files the run names, paste the prompt file unchanged, send.

**Paste the prompt, never retype it.** A reworded prompt is a second change, and then you
cannot say which change did what.

**New terminal?** Run this first. It pulls the path you saved in Step 2 into this terminal,
and it needs no path typed:

```
$env:RTC_DEMO = [Environment]::GetEnvironmentVariable("RTC_DEMO","User")
```

```
Get-Content "$env:RTC_DEMO\lesson_01\prompts\prompt_v0_one_line.txt" -Raw | Set-Clipboard
```

After every run, do three things: mark the eight lines of the nurse's check, name each
shortfall in specific words ("never says which documents are missing", not "a bit weak"),
and write one line in the change log at the foot of `preauth_summary.md` saying what
happened and whether you keep the change.

---

## Run v0 — one line, nothing else

**Attach:** `data/PA-0412_bundle.md`
**Paste:** `prompts/prompt_v0_one_line.txt`

Before you press Enter, answer these two for yourself: will it be accurate, and could a
nurse act on it? Hold your answers, then test them against the sheet rather than against
your impression.

Read the whole reply before judging it. It will read well. That is the trap.

Then count the questions the nurse would still have to ask, and write the number down. You
use it again at the end.

## Run v1 — name the reader and her decision

**One change:** the prompt says who reads this, that she is clinically trained, and that she
decides one thing: forward it, query the hospital, or refer to a doctor.

**Attach:** the bundle only, exactly as in v0.
**Paste:** `prompts/prompt_v1_reader_and_decision.txt`

Look for two things in particular. The clinical explanation should shrink, because you told
it she knows the medicine. And there should still be **no policy clause number anywhere**,
because the policy is still not attached. That absence is the thing to notice: naming the
reader changed how it writes, and supplied not one fact.

Then look harder, at two lines of the check most people skip. Did it **decide for her**?
Did it state anything that is **not in the bundle**? Mark what you find honestly, even if
the run feels like an improvement.

---

## Run v2 — attach the facts

**One change:** the policy wording and Kaveri's document schedule go in, labelled.

**Attach:** all three files from your desktop.
**Paste:** `prompts/prompt_v2_context_attached.txt`

Before you judge anything else, do this: pick one clause number the reply quotes, open
`data/nilgiri_family_health_shield_extract.md`, and check the words are really there. Do
not take a clause on trust just because the file is attached now. That habit is the whole
of line 7 of the nurse's check, and it is the only way you catch a confident sentence that
is wrong.

Then check the arithmetic yourself. If it applies a proportion to the room rent, work out
one of the reduced lines by hand and see whether it agrees.

Four lines of the check should move in this run. Mark them, and mark the two that do not,
because those two are what v4 and v5 are for.

Look for one thing in particular: in v1 it quoted an implant price ceiling it had not
verified. Has that sentence gone? If it has, ask yourself why, because the answer is not
"a rule stopped it".

---

## Run v3 — four numbered tasks instead of "summarise"

**One change:** "summarise" becomes four numbered tasks, each needing an answer.

**Attach:** the same three files.
**Paste:** `prompts/prompt_v3_numbered_task.txt`

**The mistake almost everybody makes here.** You have a chat open with v2's answer in it,
and the files are already attached to that message. Pasting v3 into it feels efficient.
Do not. Claude would answer the four tasks with its own previous reply in front of it, and
you would be measuring v2 and v3 together with no way to separate them. **New chat, attach
the three files again, every time.** Check that three chips appear above the message box
before you send.

Read the answer under each of the four numbers rather than reading it as a whole, and ask
which one is thinnest.

Then do one comparison by hand: find the consultation notes row in v2's answer and in v3's.
If one of them says "present" and the other says present but incomplete, work out why, and
which is right. The material did not change between the runs.

---

## Run v4 — four rules, each with its reason

**One change:** four rules go in, each with the reason it exists: use only what is attached,
quote the clause, never recommend approval or denial, say when the material is silent.

**Attach:** the same three files.
**Paste:** `prompts/prompt_v4_constraints_with_reasons.txt`

Test two rows in particular.

**Row 6.** Does it stop opening with what you should do, and instead set out what each route
turns on? If it still tells you the answer, the rule did not take, and that is worth
knowing rather than glossing over.

**Row 7.** Count how many times it says the material is silent. Then find the X-ray row. In
every earlier run it was flagged because the hospital's own letter mentioned it. Under the
rule it should be missing because the schedule requires JR-a and the bundle does not hold
it. Same answer, stronger reason, and the reason is what you are teaching.

Then look at the length, and notice it has got worse again. Nothing has said one page yet.
That is run v5, and it is last on purpose.

---

## Run v4b — the change that sounds like an improvement

**One change:** v4 plus "be as comprehensive and thorough as you can".

**Attach:** the same three files.
**Paste:** `prompts/prompt_v4b_the_change_that_hurts.txt`

Before you send it, write down your prediction: better or worse, and on which rows. Then
run it and find out whether you were right. Being wrong here is the useful outcome.

Judge it against the nurse's check, **not against how impressive it looks**. Longer is not
better. The test that matters: find the one fact that actually decides this case, the
question of whether the knee falls inside clause 4.2's window. In v4, how prominent was it?
In v4b, how far do you have to read to reach it, and what is sitting beside it?

Then decide, and write the decision in the change log: do you keep this line or drop it?

**Then decide where v5 starts.** Read your log, go back to the run that came closest to the
nurse's check, and build on that one. Do not patch the run in front of you, and do not
start from nothing. Write that run on the "closest earlier run" line of the log.

---

## Run v5 — the format, last

**One change:** fixed headings in a fixed order, one page, the desk's vocabulary. Built on
**v4**, not on v4b.

**Attach:** the same three files.
**Paste:** `prompts/prompt_v5_format_and_vocabulary.txt`

Check three things, in this order.

**Is the decision the first line?** Your eye should land on what you have to choose before
it lands on anything else.

**Is the waiting-period question back near the top**, where v4b demoted it?

**Did the admissions survive?** This is the one that matters. A one-page rule is exactly
the instruction that could quietly delete "not in the material", and losing those lines
would be a real loss wearing the clothes of tidiness. Count them.

Then count the nurse's follow-up questions and write the number beside the one you wrote at
v0. That comparison is the whole lesson in two numbers.

Finally, finish `preauth_summary.md`: the working prompt, the change log with what each run
really did, the closest earlier run before v5, and both question counts. That file is what
this use case delivers.

---

## Demo 3 — retry before rewriting

**No change at all.** Run the v5 prompt four times, in four new chats, with the same three
files, the same model and the same effort.

**Attach:** the same three files, every time.
**Paste:** `prompts/prompt_v5_format_and_vocabulary.txt`, unchanged.

Run all four before you judge any of them. Judging run two on its own is the exact habit
this demo exists to break.

Then lay the four side by side and ask three questions.

**What never moved?** Note the figures, the missing documents and the coverage questions
that are identical in all four. That is the answer you can rely on.

**What moved but does not matter?** Wording, ordering, length. Every run differs. Do not
let anyone compare two runs word by word.

**What moved and does matter?** Look for a point of substance that is in some runs and not
others, and count how many. One absence in four is noise: **press Retry**. A weakness in
two or more is a cause in the prompt: **stop and fix the prompt**, because Retry will only
buy you another coin toss.

Write what you find in the change log. When we ran it, one real gap turned up this way, and
only this way: a document that is *present but incomplete* has no place in a prompt that
asks for everything *missing*, so whether it was reported at all came down to luck.

---

*Demo 4, the second bundle, is added here when it is run.*
