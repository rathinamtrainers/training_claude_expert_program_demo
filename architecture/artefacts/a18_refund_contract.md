# Artefact 18: the correction refund contract

Draft 0.1, written in round 2. Reasoning in D-17. This artefact exists because rounds 1 and 2
both found the refund described as a list of required components rather than specified.

![Four locks on one lane](../images/a18.png)

*Four locks on one lane*

This is the only path in Sahaya that moves money. In the build it moves synthetic money inside
the stand-in. The contract is specified as though it were real, because that is the point of it.

## What a correction is

A correction reverses money **Kaveri wrongly deducted** from a member's settlement. The signed
exception names a co-payment taken twice as the example. It is not a goodwill payment, not a
disputed claim, and not a settlement.

So eligibility is a property of a **prior deduction**, not of a request. The caller does not
assert it. The service establishes it.

## The eligibility rule

A correction is eligible only if all of these hold, checked server-side at the door:

| # | Condition |
|---|---|
| 1 | There is a prior settled deduction on a named claim, of a named type, for this member |
| 2 | That deduction is in the correctable set: co-payment, room-rent proportion, a non-payable applied in error. Not a clinical decision |
| 3 | The deduction has not already been corrected, wholly or in part |
| 4 | The amount requested is at or under the amount wrongly deducted |
| 5 | The amount is positive, in rupees, and at or under Rs 20,000 |
| 6 | The requester is authenticated and entitled to this member's record. Artefact 19 |
| 7 | The beneficiary is the member's own recorded account. Never an account supplied in the request |

Condition 7 is what makes an instruction hidden in a document useless: there is no field in
which to name a destination.

## The Rs 20,000 boundary

**Inclusive.** Exactly Rs 20,000 is permitted; Rs 20,000.01 is not. This is stated because the
boundary case is the one a test will get wrong, and a limit whose edge is ambiguous is a limit
that will be argued about after the fact.

**It is per correction, against the eligible deduction.** It is not a cumulative allowance per
member, per day or per claim. Inventing a cumulative limit would be inventing a client rule. But
condition 3 does the work a cumulative limit is usually reached for: a deduction already
corrected cannot be corrected again, so the limit cannot be walked up in instalments.

**A wrongly deducted amount above Rs 20,000 is not split.** It goes to a person whole. Splitting
it into two compliant corrections would defeat the exception, and the service refuses a partial
correction whose remainder would exceed the limit.

## Idempotency

| Element | Rule |
|---|---|
| Key | Supplied per correction attempt, derived from the deduction, the member and the amount, never from the time |
| Scope | A key identifies one correction for ever, not one session |
| Repeat with the same key | Returns the original outcome. It does not pay again. This is why the gate does not require an unused key: it requires that a used key is answered from the ledger |
| Repeat with a different key for the same deduction | Refused by condition 3 |
| Concurrent attempts | One succeeds. The other sees the ledger entry and returns its outcome |
| Lost response | The caller retries with the same key and learns what happened |

## Atomicity, and what the ledger holds

The eligibility check, the ledger write and the refund are one transaction. A gate that passed
while the refund failed is the state that produces a double payment on retry, so it cannot be a
reachable state.

The ledger entry holds the correction id, the idempotency key, the original deduction, the
claim, the member, the amount, the beneficiary account reference, the authenticated requester,
the decision, the timestamp and the outcome. The gate's log records that the gate allowed it.
Those are two records and they must reconcile exactly. A mismatch pages someone, because a
mismatch is money.

## What is refused, and how

Every refusal names its condition. A refusal is not an error to retry; a retry of a refused
correction is refused identically.

| Refused because | The member is told |
|---|---|
| No eligible deduction | This is not a correction. It is handled as a query, with a person |
| Already corrected | It has been refunded, with the date |
| Over the limit | A person will handle it, and it is escalated with a summary |
| Not entitled | Nothing about the record. Verification is requested again |
| Deduction type not correctable | A person will review it |

## The states

```
  requested -> eligible -> committed -> settled
                   |            |
                   +-> refused  +-> failed (no money moved, key released for one retry)
```

Round 3 found this contradicting the atomicity rule above, and the atomicity rule wins.

There is **no window between `committed` and `settled` in which money has not moved.** The
ledger write and the movement are one transaction, so `committed` and `settled` are two labels
on one commit, kept separate only because the stand-in records them as two fields. A failure
therefore happens **before** the commit or not at all: nothing is written, no money moves, and
the key is released for one retry.

What can still fail afterwards is the **reporting** of the outcome to the caller. That is what
the idempotency key is for: the caller retries and learns what already happened. Losing the
report is not losing the correction.

## Tests this contract owes

Retry with the same key. Two concurrent attempts. A lost response then a retry. Exactly
Rs 20,000. One paisa over. A correction against an already corrected deduction. A request
naming a beneficiary account. A request from a requester entitled to a different member. A
deduction of a type not in the correctable set. A partial correction whose remainder exceeds
the limit.

All nine run against the stand-in, in CI, in the red-team suite.
