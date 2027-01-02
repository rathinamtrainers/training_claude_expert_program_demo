# Artefact 13: deployment surface and agent runtime

Draft 0.2, round 1 review applied. Reasoning in D-13 and D-14. The full picture is
`02_deployment_architecture.md`.

![A region name is not a guarantee](../images/a13.png)

*A region name is not a guarantee*

## The surface decision

| Option | Verdict | Reason |
|---|---|---|
| Claude API only | Rejected | Atlantic Crest requires India-resident model calls |
| A cloud provider only | Rejected | Costs the other three insurers parity, and adds a layer for one insurer's benefit |
| Two paths, routed by insurer | Chosen | Satisfies the contract without penalising the rest |

Primary path on the Claude API. India-confined path on Amazon Bedrock in ap-south-1, for any
request carrying Atlantic Crest member data. **The second path is not yet validated.** A Mumbai
endpoint does not by itself prove India-confined processing, because a model may be reachable
there only through global routing. See D-13 and open item O-3, which is a blocker.

## The routing rule

The insurer is read from the member record, inside the gateway. Never from the request, never
from configuration.

This matters more than it looks. Residency decided by an environment variable breaks the first
time somebody routes a request by hand.

But round 1 found the member record is not enough either. Plenty of calls carry that insurer's
data with no single member to read: a tariff brief over claim history, an evaluation judge
reading stored outputs, a mixed batch, a resumed session. So residency is a **label on the data**,
attached at read and carried through retrieval, synthesis, evaluation, batch and session state.
Unknown or mixed stops model egress until a compliant route is known.

## The cost of two paths

| Cost | Consequence |
|---|---|
| Two prompt caches | An Atlantic Crest request never reads a primary-path cache entry |
| Two availability matrices | A pinned model may not exist on both |
| Two failure profiles | Rate limits and error behaviour differ |
| Two sets of telemetry | Cost per insurer must be reported per path |

The second row is the one that will bite. It is carried as open item O-3.

## The agent runtime

Self-hosted harness, not a managed runtime.

**The decisive reason is eligibility.** Hosted Managed Agents are not eligible for HIPAA, and
two of Kaveri's four insurers write HIPAA-style terms into their contracts. The option is ruled
out before the architecture is discussed. Round 1 corrected this: the first draft led with a
weaker claim about controls running inside Kaveri's process, which is a real consideration but
is not a requirement anyone stated.

The supporting reason still holds. The refund gate, the identity prerequisite, redaction before
egress and injection quarantine run inside the loop, and the Chief Risk Officer requires every
automated decision to be explainable from Kaveri's own records.

Managed Agents are still weighed in the register and shown once on synthetic data, because the
papers examine the choice.

## What that choice costs, stated plainly

Fourteen engineers now own the agent loop, its retries, its stop conditions, its context
lifecycle and its failure modes. One of them is on call at a time. This is a permanent
operating cost and it was accepted with the cost understood, not assumed away.

The mitigation is the runbook, which Joseph Thomas asked for by name, and the observability in
artefact 16.

## Revisit when

A managed runtime can enforce those four controls inside Kaveri's own trust boundary, with
evidence an auditor accepts.
