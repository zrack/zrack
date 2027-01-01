# Eight field guides

[Five core playbooks](README.md) · [Templates](../templates/README.md)

[Review code](#review-an-ai-change) · [Introduce an agent](#introduce-an-agent) · [Recover intent](#recover-intent) · [Map a codebase](#map-a-codebase) · [Share](#share-a-capability) · [Reproduce](#reproduce-an-experiment) · [Fund](#fund-a-prototype) · [Check adoption](#check-adoption)

## Review an AI change

When the same agent edited the test and the application, retrieve the rule from outside the diff. Write down one allowed action and a similar action the system must refuse. Check the resulting state as well as the response. Repeat on the exact revision under review.

In [Ben’s retry](../cases/reservations.md), an answer about the response code alone misses the lost reservation. Finish with the [first differing state](../templates/verification.md), or hold if the approved rule is missing.

## Introduce an agent

Start with a task a person already performs. Observe one normal case and one escalation. Give the agent a [bounded assignment](../prompts/delegation.md) in a disposable environment. Let a reviewer see the original grant, the actual actions and the evidence independently.

For a patch review, allow reading a diff while withholding publication. Compare the review with the ordinary process. Widen access only when the owner can explain the additional action, how to revoke it and what will detect misuse.

## Recover intent

When code, tests and documentation disagree, find the last decision the owner accepted. Replay one old case against the current implementation. Sort the differences into authorized changes, defects and unresolved questions.

A ticket asking for refunds against the original payment conflicts with a remaining-balance rule. Preserve both records. Resolve each difference through a repair or an [explicit amendment](../prompts/amendment.md). Close when the owner can trace each new expectation to a decision.

## Map a codebase

Start with one request, such as generating a diagram. Find its entry point, the code that owns the state and the next external effect. Trace back through the failure path. Mark imports, runtime observations and guesses separately.

[Two callers can share a renderer](../cases/imports.md). Stop when the [map](../templates/architecture.md) answers which callers to test and identifies what still needs a trace.

## Share a capability

When two teams ask for the same service, exchange one typical input and one refusal case. Compare field meaning, recovery, changes of ownership and service hours. Price local duplication against the support and migration costs of sharing.

In the [adapter case](../cases/handoff.md), two teams send one layout. Record the narrowest useful shared part, its owner and the [evidence that would change the boundary](../prompts/shared-capability.md).

## Reproduce an experiment

Before reading the outcome, write a prediction, units and a discrepancy threshold. Pin the fixture and revision. Repeat the baseline, change one condition and restore the baseline. Keep failed runs.

The [lab](../lab/README.md) checks five seat cases before and after a mutation. Record the first disagreement, including setup failures. If only a report was available, label the result a report check.

## Fund a prototype

When a demo works, identify the person with the problem, the budget owner and the existing workaround. Measure one costly step. Offer a bounded trial only with authorization. Decide in advance what participation or commitment warrants another investment.

A positive demo comment leaves demand open. Use the [buyer test](../prompts/willingness-to-pay.md) to distinguish trial interest from a purchasing decision. Finish with an owner, a spending limit and a stop date.

## Check adoption

After release, define an eligible user and a completed task. Exclude test accounts, rehearsals and forced retries. Measure the same task over comparable intervals, then look for a second voluntary use.

An enabled account may never import an invoice. Report [eligible, active and repeat counts](../prompts/adoption.md) alongside the outcome, such as corrections per 100 imports. Name the result that would lead to a change or retirement.
