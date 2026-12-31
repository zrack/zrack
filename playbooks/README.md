# Engineering playbooks

[← Field manual](../README.md#engineering-field-manual)

Use the smallest process that answers the decision. The checks below are starting points for a new project or a material change, not a universal approval workflow. Project-level specifications and security rules remain authoritative.

## 1. Decide whether to build

**Use when:** A new opportunity, tool or product idea needs a decision.

1. Name the user, the problem and the observable outcome. Separate a reported need from a feature request.
2. Compare doing nothing, reusing existing capabilities and building the smallest alternative.
3. Identify the most consequential assumption and design one inexpensive test that could disprove it.
4. Record the decision: explore, validate, build, defer or stop. Specify the next observation that could change it.

**Done when:** Someone can explain why this work is worth doing before committing to a solution. Use the [opportunity assessment prompt](../prompts/opportunity-assessment.md).

## 2. Start a bounded change

**Use when:** An authorized software outcome needs implementation.

1. Capture intent, scope, exclusions, invariant behavior, acceptance criteria and authority in a versioned change packet.
2. Choose rigor based on consequences: localized and reversible, meaningful capability change, or consequential change to authority, security, data or external commitments.
3. Establish a baseline and identify which views, tests, decisions and documentation would change.
4. Implement in independently checkable slices. Record material changes to the agreement instead of silently rewriting it.
5. Reconcile the verified result with the authoritative specification and architecture.

**Done when:** The exact change is reviewable against the approved intent. See the [SAED quickstart](https://github.com/zrack/spec-anchored-evolutionary-development/blob/main/docs/QUICKSTART.md) and [spec-to-change prompt](../prompts/spec-to-change.md).

## 3. Review architecture and evidence

**Use when:** A change affects a system boundary, dependency, risk or design assumption.

1. Identify the before and after revisions and the relevant C4 views.
2. Trace affected relationships to source, configuration or other reviewed evidence; mark inference explicitly.
3. Ask who owns state, failure recovery, authorization and the public or internal contract.
4. Compare the actual change with the approved rule, not only the new tests.
5. Record each material finding, its evidence, consequence, recommendation and residual unknown.

**Done when:** A reviewer can trace the architectural impact and understand which decisions still need an owner. Use [architecture review](../prompts/architecture-review.md) and [independent verification](../prompts/independent-verification.md). See the [source-backed C4 change report](https://github.com/zrack/c4-architect-mcp/blob/v0.2.0-alpha.12/docs/reviews/pr-16/PR-16.md).

## 4. Run an experiment and decide next

**Use when:** A technology or design claim needs evidence.

1. State a falsifiable hypothesis, a meaningful baseline and the smallest fair comparison.
2. Choose measures, fixture or dataset, conditions, exclusions and acceptance rules before execution.
3. Run in an authorized disposable or isolated environment; retain exact versions, raw results and failed trials.
4. Record findings with limitations and separate technical verification from operational outcomes.
5. Decide what to adopt, repeat, amend, defer or reject. Link the result rather than re-copying the full record.

**Done when:** Another person could reproduce the test or explain why it is not yet reproducible. Start with [experiment design](../prompts/experiment-design.md) and [published examples](../experiments/README.md).

## 5. Make a release decision

Compare the accepted change packet, exact revision, verification results, risk and recovery plan. Check whether a separate release authorization is required. Record build/test success, release evidence and real-use outcome as three distinct claims. Hold the release if the evidence or authority is missing; do not represent planning or a preview as a deployment.

See [SAED's methodology](https://github.com/zrack/spec-anchored-evolutionary-development/blob/main/DEVELOPMENT_METHODOLOGY.md) and the [architecture patterns](../patterns/README.md).
