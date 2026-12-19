# Lesson 1 — Claude's surfaces, the papers, and a prompt that is fit for its reader

Everything you need to follow this lesson and to practise it afterwards.

Lesson 1 is taught against use case 1, **briefing Claude on one pre-authorisation
bundle**. Four demos build it, one after another, and together they produce the saved
prompt the use case delivers.

Every demo is done in **claude.ai**, in the browser. There is nothing to install and no
code to write. Use **Sonnet 5.5**, and keep the same model for all four runs: a model
change is a change too.

All the data here is **invented**. Every member, hospital, policy and amount is made up.
With a real bundle, the data question comes before the prompt, and that is lesson 13.

## The files

| File | What it is |
|---|---|
| `data/PA-0412_bundle.md` | The pre-authorisation bundle the four demos work on. |
| `data/nurse_check.md` | What the nurse has to be able to see. You judge each answer against it. |
| `data/prompt_v0_one_line.txt` | The one-line prompt demo 1 starts from. |

## How the lesson runs

1. The one-line prompt on PA-0412. It reads well, and a nurse still cannot act on it. You
   name each shortfall as a gap in the prompt.
2. The prompt rebuilt, one change per run, including a tempting change that makes it
   worse and the revert that follows.
3. Four answers to one unchanged prompt: when to press Retry, and when the same weakness
   twice means a real cause.
4. The finished prompt on a bundle it was never tuned on, judged by how many questions
   the nurse still has to ask.

## Still to come

`try_it_yourself.md`, `prompts_used.md` and `concepts.md` are written as the lesson is
run, so they say what actually happened rather than what was planned. The earlier versions
of those files described an older shape of this course and were removed on 19 Dec 2026
rather than left to mislead; they are still in this repository's history.
