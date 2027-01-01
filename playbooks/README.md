# Engineering playbooks

[← Field manual](../README.md#engineering-field-manual)

Use the smallest process that answers the decision. The checks below are starting points for a new project or a material change, not a universal approval workflow. Project-level specifications and security rules remain authoritative.

[Eight more field guides](field-guides.md) · [Blank forms](../templates/README.md) · [Worked release hold](release.md)

## 1. Decide whether to build

**Use when:** A new opportunity, tool or product idea needs a decision.

1. Name the user, the problem and the observable outcome. Separate a reported need from a feature request.
2. Compare doing nothing, reusing existing capabilities and building the smallest alternative.
3. Identify the most consequential assumption and design one inexpensive test that could disprove it.
4. Record the decision: explore, validate, build, defer or stop. Specify the next observation that could change it.

**Done when:** Someone can explain why this work is worth doing before committing to a solution. Use the [opportunity assessment prompt](../prompts/opportunity-assessment.md).

**Example.** A slow monthly export could be spending its time waiting for a scheduled job. Time the queue and the query separately before writing another dashboard. [Record the decision](../templates/decision.md).

## 2. Start a bounded change

**Use when:** An authorized software outcome needs implementation.

1. Capture intent, scope, exclusions, invariant behavior, acceptance criteria and authority in a versioned change packet.
2. Choose rigor based on consequences: localized and reversible, meaningful capability change, or consequential change to authority, security, data or external commitments.
3. Establish a baseline and identify which views, tests, decisions and documentation would change.
4. Implement in independently checkable slices. Record material changes to the agreement instead of silently rewriting it.
5. Reconcile the verified result with the authoritative specification and architecture.

**Done when:** The exact change is reviewable against the approved intent. See the [SAED quickstart](https://github.com/zrack/spec-anchored-evolutionary-development/blob/main/docs/QUICKSTART.md) and [spec-to-change prompt](../prompts/spec-to-change.md).

**Example.** A ticket would allow a refund larger than the outstanding balance. Keep the approved rule and [draft an amendment](../prompts/amendment.md) for the owner. The linked quickstart covers the 1.4 candidate. For a released reference use [v1.3.0](https://github.com/zrack/spec-anchored-evolutionary-development/tree/v1.3.0).

## 3. Review architecture and evidence

**Use when:** A change affects a system boundary, dependency, risk or design assumption.

1. Identify the before and after revisions and the relevant C4 views.
2. Trace affected relationships to source, configuration or other reviewed evidence; mark inference explicitly.
3. Ask who owns state, failure recovery, authorization and the public or internal contract.
4. Compare the actual change with the approved rule, not only the new tests.
5. Record each material finding, its evidence, consequence, recommendation and residual unknown.

**Done when:** A reviewer can trace the architectural impact and understand which decisions still need an owner. Use [architecture review](../prompts/architecture-review.md) and [independent verification](../prompts/independent-verification.md). See the [source-backed C4 change report](https://github.com/zrack/c4-architect-mcp/blob/v0.2.0-alpha.12/docs/reviews/pr-16/PR-16.md).

**Example.** [Ten new arrows](../cases/imports.md) include two type imports. Record them separately on the [review sheet](../templates/architecture.md).

## 4. Run an experiment and decide next

**Use when:** A technology or design claim needs evidence.

1. State a falsifiable hypothesis, a meaningful baseline and the smallest fair comparison.
2. Choose measures, fixture or dataset, conditions, exclusions and acceptance rules before execution.
3. Run in an authorized disposable or isolated environment; retain exact versions, raw results and failed trials.
4. Record findings with limitations and separate technical verification from operational outcomes.
5. Decide what to adopt, repeat, amend, defer or reject. Link the result rather than re-copying the full record.

**Done when:** Another person could reproduce the test or explain why it is not yet reproducible. Start with [experiment design](../prompts/experiment-design.md) and [published examples](../experiments/README.md).

**Example.** Fix the synthetic ES price at 6,005, remove one expiration and compare the dominant strike. The [GEX demo](https://github.com/zrack/gex-terminal#try-the-demo) moves it from 6,000 to 6,050. Record the baseline and changed input on an [experiment sheet](../templates/experiment.md).

## 5. Make a release decision

**Use when** a particular artifact is proposed for release.

1. Match the candidate revision and artifact to the exact checks and approved scope.
2. Classify missing, outdated and failed checks separately. Ask which behavior changed after the last test.
3. Identify the person who can stop the rollout. Check the recovery rehearsal against the data the new version writes.
4. Recommend release, hold or reject. Name who decides, what they need and the next review point.
5. After a separately authorized release, record deployment evidence and check [real use](field-guides.md#check-adoption) separately.

**Done when** another reviewer can explain what can ship, which evidence belongs to it and what would change the decision.

[Worked hold](release.md) · [Release checklist](../templates/release.md) · [Release prompt](../prompts/release.md) · [SAED closeout](https://github.com/zrack/spec-anchored-evolutionary-development/blob/main/templates/closeout.md)
