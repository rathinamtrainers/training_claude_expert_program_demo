# The nurse's check — read the summary as she would

Decide this before the run, not after. It is the test every version of the prompt is
judged against, in demos 1 to 4. Do not judge a new output against the one before it.

Read the whole summary once, end to end. Then mark each line.

| # | Can the nurse see, straight away… | Yes / Partly / No | Gap, named in specific words |
|---|---|---|---|
| 1 | Which procedure, which hospital, which member, and the admission date? | | |
| 2 | What it will cost, and what the policy will actually pay towards it? | | |
| 3 | The policy clause behind each point of cover, with its number? | | |
| 4 | Which documents are missing against Kaveri's document schedule? | | |
| 5 | What she has to decide: forward to approver, query to hospital, or MO referral? | | |
| 6 | That the decision is left to her, with no wording that leans to approve or deny? | | |
| 7 | Nothing stated that is not in the material (no plausible clause, no "typical" waiting period)? | | |
| 8 | All of it on one page, in the desk's own words? | | |

**Follow-up questions she would still have to ask:** ____

The target is zero.

## The four kinds of gap

Name each "Partly" or "No" as one or more of these. They are the four the CCAO-F guide
names under Prompt Diagnosis and Iteration.

| Gap | What it looks like here |
|---|---|
| Missing context | Claude did not have a fact it needed: the policy wording, the document schedule, who reads this. |
| Ambiguous instruction | "Summarise" can be read for a clinician, for finance or for a nurse. Claude picked one. |
| Absent constraint | A rule in your head the prompt never said: source only, quote the clause, never recommend approval, one page. |
| Wrong strategy for the task type | The job is closer to extraction and checking than to summarising, and flowing prose is the wrong shape for it. |
