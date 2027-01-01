# Prompt library

[Field manual](../README.md#engineering-field-manual) · [Evaluation lab](../lab/README.md) · [Reuse terms](../RIGHTS.md)

Choose the decision you face. Copy the text block and supply the bracketed material. For a dry run, use the fictional input before opening the answer. Keep the output and compare the reason as well as the conclusion.

**Use these prompts as review aids.** One local model recommended publishing a repair when the reviewer could only inspect and test it. Another response passed a change that released someone else’s seat. Keep the authority to act and the expected answers outside the model.

[Read the short trials for all 21 prompts](../lab/results/practice.md) · [Compare two verification prompts](../lab/results/README.md) · [Try an independent reproduction](https://github.com/zrack/zrack/issues/2)

The example answers are written grading guides. Each trial used one local model. Read its actual output alongside the example.

## Five starting points

- [Challenge a proposed build](opportunity-assessment.md)
- [Review an architecture change](architecture-review.md)
- [Turn a specification into a change](spec-to-change.md)
- [Verify the rule independently](independent-verification.md)
- [Plan a fair experiment](experiment-design.md)

## Discovery

- [Find an existing capability](reuse-inventory.md)
- [Test willingness to pay](willingness-to-pay.md)

## Architecture

- [Locate architecture drift](architecture-drift.md)
- [Review an architecture decision record](decision-review.md)
- [Decide what two teams can share](shared-capability.md)
- [Challenge unnecessary complexity](simplify.md)

## Agent work

- [Set limits for an agent](delegation.md)
- [Resolve conflicting reviews](reconcile.md)

## Delivery and testing

- [Amend an approved rule](amendment.md)
- [Diagnose a failed implementation](repair.md)
- [Assess technical debt](technical-debt.md)
- [Challenge a passing test](mutation.md)

## Release and outcomes

- [Decide whether to release](release.md)
- [Check whether rollback will work](rollback.md)
- [Separate release from adoption](adoption.md)

## Research

[Design a fair experiment](experiment-design.md) before collecting results. Use the independent review when a finding would change a decision.

- [Reproduce a surprising benchmark](reproduce.md)

## Project examples

Take the [C4 project prompt](https://github.com/zrack/c4-architect-mcp#what-changed-in-this-pr) to the [saved report](https://github.com/zrack/c4-architect-mcp/blob/v0.2.0-alpha.12/docs/reviews/pr-16/PR-16.md). Compare the response with the [ten arrows](../cases/imports.md). For a change in authority, follow the [SAED amendment form](https://github.com/zrack/spec-anchored-evolutionary-development/blob/main/templates/amendment.md).

## Run a check

Start with public or fictional inputs. Keep the grading key outside the session. Include one case where the correct response is to stop. Save the prompt revision, model, tool, input, output, grade and failure using the [experiment sheet](../templates/experiment.md). Retest a revision on an unseen case before drawing a broader conclusion.
