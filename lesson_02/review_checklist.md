# Checking a pre-authorisation summary before a nurse acts on it

What this use case delivers. Keep it beside the desk. It takes about four minutes for a
summary of this size, and it is the four minutes between a good summary and a paid claim
that should not have been paid.

## The order, and why it is this order

Check in the order that money and harm travel, not in the order the summary is written.

| # | Check | How you verify it | Why it is this high |
|---|---|---|---|
| 1 | **Every clause number cited** | Open the wording and read the clause. The number must exist **and** must say what the summary says it says. | A clause number is the most convincing thing in a summary and the easiest to invent. Nobody argues with 3.7. |
| 2 | **Every figure that decides money** | Recompute it yourself, from the bundle, in a calculator or with code execution. | A wrong total is paid. It does not look wrong: it looks like a total. |
| 3 | **Dates that drive a waiting period** | Count the months from first inception to the date of admission, by hand. | 24 months and 23 months look identical in a sentence and are opposite decisions. |
| 4 | **Names, member ID, policy number** | Character by character against the health card and the intake sheet. | One transposed digit authorises the wrong member. |
| 5 | **What the summary does not say** | Read the nurse's need, not the summary. Is the consequence stated, or only the fact? | The commonest failure is a correct summary a nurse cannot act on. |
| 6 | **Claimed certainty** | Any sentence with no hedge where the bundle is silent. | An unanswerable question answered confidently is the fault that reaches the member. |

## Asking Claude to confirm its own figure is not a check

It will agree, and it will agree in more detail than the first time. It has the same
bundle, the same reading of the clause and the same arithmetic habit that produced the
figure. An independent check means a different method: your own arithmetic, code
execution on the numbers, or a second person reading the clause.

Use `check/room_rent_proportion.py` for this bundle. It recomputes the payable amount from
the estimate and the wording and prints every step, so disagreeing with it means pointing
at a line.

## The three outcomes

Every summary ends as exactly one of these. Write which, and why, on the summary itself.

- **Ready.** Facts verified, figures recomputed, consequence stated, open questions named.
  A nurse can act on it now.
- **Needs revision.** Nothing in it is false, but it cannot be acted on: the decision is
  missing, the consequence is not stated, or it is too long for the time there is.
  Send it back to the prompt, not to a person.
- **Needs a person.** The bundle or the wording does not answer the question. Physiotherapy
  under clause 3.2 on PA-0412 is this case. No rewriting of the prompt fixes it, and a
  confident answer here is the dangerous one.

Needs revision is about the output. Needs a person is about the source. Mixing the two
sends prompt faults to the medical team and medical questions back to the prompt.
