# Artefact 11: what connects to what, and how

Draft 0.2, round 1 review applied. Reasoning in D-11.

![When a server earns its cost](../images/a11.png)

*When a server earns its cost*

## The map

| From | To | Mechanism | Why this mechanism |
|---|---|---|---|
| Every capability | Claude | sahaya-gateway | One credential holder, one place for routing, retries and budget |
| Every capability | KaveriCore | kavericore-mcp | Several consumers, one tool surface, a gated write |
| Claude Code | KaveriCore | kavericore-mcp | Same door. Engineers see the same tools |
| Claude Code | GitHub issues | Community MCP server | Standard tool surface, nothing to build |
| Capabilities | Policy library | Direct read with an index | Local, read-only, no tool surface needed |
| Capabilities | Insurer portal | Direct HTTP | One caller, one call |
| Console | Capabilities | Internal call | Inside the trust boundary |
| Everything | Observability | OpenTelemetry | One collector, traces and metrics together |

## The rule applied

An MCP server is worth its cost when the thing behind it has several consumers, needs one
consistent tool surface, or is a boundary where a write must be gated. KaveriCore is all
three. The insurer portal is none of them.

Wrapping the insurer portal would be ceremony: a server, its deployment, its versioning and
its failure modes, for one caller making one call. Saying this out loud matters, because the
reflex in a system that has an MCP server is to put everything behind one.

## Why there is no agent-to-agent handoff

Every multi-agent path here routes through its coordinator, by design. A handoff between two
agents without a coordinator removes the one place that can observe the whole exchange and
handle errors consistently. Kaveri has one person on call. An unobservable exchange is not
something that person can debug at 3 a.m.

## Statefulness

KaveriCore holds the state. The door is read-mostly. The table below is the authority on state. The gateway holds budget counters, idempotency keys
and the correction ledger; the capabilities are stateless between requests except the member
desk and the tariff investigation, both of which keep explicit durable state rather than holding
it in a conversation.

That is deliberate: state held in a conversation is state that disappears when the
conversation does.

## Open

Whether the community GitHub MCP server is assessed under the board AI policy, C-9. It sees
repository content rather than member data, so the answer is probably yes, and probably is not
an answer the DPO accepts.

## Corrections from round 1

**The handoff rejection was argued badly.** An agent-to-agent handoff is not unobservable in
principle; it is unobservable if nobody instruments it. The honest reason to route through a
coordinator here is different: a coordinator is the one place that can apply a deadline, hold
the residency label, and decide what to do with a partial result. Observability follows from
that, rather than being the reason for it.

**State has an owner, which the first draft left vague.**

| State | Owner | Durability |
|---|---|---|
| Claim and pre-auth state | KaveriCore. Sahaya never writes it | The system of record |
| A member desk case file | Sahaya, explicit and durable | Survives the conversation |
| An investigation session | Sahaya, named and resumable | Survives a day |
| Budget and quota counters | The gateway | Durable. A reset is a free pass |
| Idempotency keys and the correction ledger | The gateway and the stand-in | Durable. See D-17 |
| Residency labels | Attached to the data at read | Travels with it |
| Everything else | Nothing. Stateless between requests | None |

The earlier draft said Sahaya is stateless apart from the desk. That was wrong: budget counters,
idempotency keys and residency labels are all state, and two of them are money.

**Interface contracts are owed and are not here.** Round 1 was right. The door's tools need
stated inputs, outputs, error categories and retry guidance before anything in this set can
claim the guarantees it claims. That is artefact 17's first entry.
