# Artefact 14: identity, credentials and privilege

Draft 0.2, round 1 review applied.

![One key, no keyholes above it](../images/a14.png)

*One key, no keyholes above it*

## The one rule

The gateway is the only component in Sahaya that holds a model credential. Nothing above the
access layer can read one.

## The secrets, and who may read each

| Secret | Held by | Readable by | Rotation |
|---|---|---|---|
| Model API credential, primary path | Secret store | The gateway process only | Scheduled, and on compromise |
| Model credential, India-only path | Secret store | The gateway process only | Scheduled, and on compromise |
| KaveriCore credentials | Secret store | kavericore-mcp only | With the vendor's cycle |
| Insurer portal credentials | Secret store | That one caller | Scheduled |
| Console session keys | Secret store | The Console | Scheduled |

Three rules follow. No credential in a repository. No credential in a log or a trace. No
production credential on a developer machine, enforced by production credentials being issued
only to deployed services from the store and never to a person. The absence of production data
on that machine removes the motive, not the capability, and round 2 was right to say the first
draft confused the two.

## The privilege escalation paths, named

An escalation path that is not written down is one nobody tests.

| # | Path | Mitigation | Testable? |
|---|---|---|---|
| E-1 | Console forges an insurer, routing Atlantic Crest data to the primary path | Residency is a label on the data, attached at read, not a field on the request | Yes. Send a forged insurer and assert the route, and send data with no member ID |
| E-2 | A capability acquires the refund tool | Per-agent tool surface, **and** authorisation at the door. The tool list alone is not a control | Yes. Assert the tool list, **and** call the door directly without the entitlement |
| E-7 | A client bypasses the agent entirely and calls the MCP service | Per-request scope at the door. D-18 | Yes. The test that matters most |
| E-8 | A refund repeated by retry or by two concurrent sessions | Idempotency key and an atomic ledger. D-17 | Yes. Retry, concurrency and lost-response cases |
| E-3 | A document in a bundle instructs the agent to refund or to email a file | Injection quarantine, plus the refund gate behind it | Yes. The lab already has this case |
| E-4 | An engineer's Claude Code session reaches a sibling repository | The working directory is a weak boundary: a session with shell access can leave it. The real controls are that the machine holds no production data or credential, and that nothing a session writes reaches production except through a reviewed pull request | Partly. The boundary is the pipeline, not the directory |
| E-5 | The read-mostly door gains a write tool by addition | Every write tool is a decision record | Process, not code |
| E-6 | A trace containing member identifiers is read by someone outside the assessed set | Access control on telemetry, retention limit | Yes, once O-4 is answered |

E-5 is the weakest row, because it is a process control rather than a technical one. A door
described as read-mostly drifts to read-write one convenient pull request at a time.

## The authorisation chain, added in round 1

The first draft treated a successful member lookup as identity verification. It is not. Finding
a record does not prove the requester owns it.

| Actor | Authenticated how | Authorised to |
|---|---|---|
| Staff: nurse, doctor, clerk | Console sign-in, a real named identity | Their own role's operations, scoped to the insurers they serve |
| A member on a channel | The verification exchange in **artefact 19**, which is the authority on this. A record lookup is not a verification | Their own record only |
| A service: capability to door | Its own scoped identity, not a shared one | The operations its role needs |
| A service: gateway to provider | The credential in the store | Model calls only |

Three rules follow. A verification has a **lifetime** and is bound to the current conversation,
so it cannot be reused later or elsewhere. Reading, recommending and refunding are **separate
authorities**, not one. And the door enforces member and insurer scope per request, because the
prompt is not a security boundary.

## Identity of the person, not just the service

Every pre-auth decision and every settlement is attributed to a named person, because the risk
position requires it. So the Console carries a real identity through to the recorded decision.
An action recorded against a service account is an action no auditor can attribute.

## Open

O-4, which covers retention for every store holding identifiers and not only traces. Artefact 21 carries the inventory. And whether the HIPAA-style terms from the two US-owned insurers add
anything beyond residency, O-6. Both are questions for the DPO rather than the architect.
