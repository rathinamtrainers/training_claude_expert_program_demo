# Artefact 19: the access contract

Draft 0.1, written in round 2. Reasoning in D-18. Rounds 1 and 2 both found verification
described circularly: a record lookup was treated as proof that the requester owned the record.

![Three separate gates](../images/a19.png)

*Three separate gates*

## The three questions a request must answer

Every request at the door answers all three, separately. An answer to one is not an answer to
another, which was the first draft's mistake.

1. **Who is calling?** Authentication.
2. **Whose data may they touch?** Entitlement.
3. **What may they do to it?** Authority.

## Who is calling

| Caller | Authenticated by | Identity is |
|---|---|---|
| Staff: nurse, doctor, clerk, network team | Console sign-in | A real named person. Never a role account |
| A member on a channel | A verification exchange, below | The member, or unverified |
| A capability service | Its own scoped service identity | That capability. Never a shared Sahaya identity |
| The gateway, to a provider | The stored credential | The gateway |

Each capability has its own service identity. A shared one would make every door log read
"Sahaya", which answers none of the three questions.

## Verifying a member, without circularity

A member is verified against facts **they supply and the record confirms**, not by the record
being found.

| Step | Rule |
|---|---|
| 1 | The member supplies an identifier. The record is looked up under a service identity, not the member's |
| 2 | If the identifier matches more than one member, a **second identifier** is requested. This is the brief's own rule |
| 3 | The member supplies one confirming fact not present in their own message. The set is fixed and is not a secret the hospital also holds |
| 4 | Verification succeeds, and is bound as below |
| 5 | Three failures end the exchange and offer a person |

What the record returns is never read out before step 4. The first draft allowed the lookup to
happen and then gated only the refund, which leaks a record to whoever asks for one.

## Binding, and how long it lasts

A verification is bound to the conversation, the member and a clock.

| Property | Rule |
|---|---|
| Subject | The member verified. Not "a member" |
| Scope | This conversation only. It does not travel to another channel or a resumed session |
| Lifetime | Expires within the conversation. A long conversation re-verifies before money moves |
| Replay | A verification cannot be presented later as evidence. The door holds it; the prompt never carries it |
| Money | A refund re-checks the binding at the moment of the call, not at the start of the conversation |

## Entitlement and authority

The door enforces scope per request, independent of the caller's prompt and independent of which
tools an agent holds.

| Authority | Who holds it | Over what |
|---|---|---|
| Read a member record | Staff serving that insurer; the verified member | That member only |
| Read claim history | Staff serving that insurer; the verified member | That member only |
| Read policy wording | Any staff, any capability | Not member data |
| Read tariffs | Network team, tariff capability | Not member data |
| Record a recommendation | The pre-auth capability | The case it is working |
| Escalate | Any capability | Its own case |
| Issue a correction refund | The member desk capability, for a verified member | One eligible deduction. Artefact 18 |
| Write claim state | **Nobody.** The authority does not exist | |

Reading, recommending and refunding are three authorities, not one. An agent that can read a
member cannot refund to them by holding a tool.

## Cross-insurer scope

Staff serve named insurers. A request for a member of an insurer the requester does not serve is
refused, whatever the tool list says. This is the control that makes the residency label
trustworthy, because a request that cannot reach another insurer's member cannot mislabel one.

## What the door logs

Per request: the authenticated caller, the subject member and insurer, the operation, the
entitlement decision, and the outcome. A refused request is logged as carefully as a permitted
one, because a pattern of refusals is the first sign of a compromised client.

## Tests this contract owes

A direct call to the door bypassing the agent entirely. A staff request for a member of an
insurer they do not serve. A refund attempt with a verification from an earlier conversation. A
refund after the binding expired. A lookup returning several members with no second identifier
supplied. A capability calling with another capability's identity. A request whose prompt
asserts an entitlement it does not hold.
