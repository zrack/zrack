# What failed and what changed

[Experiments](README.md) · [Design a repeat](../prompts/reproduce.md)

## The smaller saving

A line beginning with a checkmark looks like a passing test. An application can also print a line beginning with a checkmark. Once the filter has removed it, how would the person investigating a failure know which one it was?

The [MinifyCLI benchmark](https://github.com/zrack/minifycli/blob/40a1ce737a9b5230bc9cb1ef2b7aefbc6909fcb8/benchmarks/README.md) holds the Jest input fixed. Version 0.1.0 removed 71.4% of its bytes. Version 0.1.1 kept the ambiguous lines, leaving 2,570 of 2,622 bytes. The 52-byte saving rounds to 2.0%.

Keep the lines. To challenge that choice, supply two similar lines with different origins and a way to distinguish them reliably. Measure whether a reader can still locate the failure before counting bytes saved.

## Four reviews

In the [matched local pilot](https://github.com/zrack/security-audit-skill/blob/eee6951c10ddc05d4ff35715b8177801d0aa96a8/docs/validation.md#matched-local-pilot), an ordinary review and an assisted review ran in each of two clients. Both used the same local Qwen model. The operator found that all four reports missed a test that could fail on its own description.

Four completed reports gave the operator four documents to grade. There were still no independent score sheets. Keep the review advisory. A useful follow-up would pair the original example with a corrected one, mask the conditions and score unsupported claims alongside missed defects.

## A missing rule

[Input 03](../lab/inputs/03.txt) gives a reviewer a passing test and no approved business rule. The first local response treated the missing record as proof that the edit exceeded scope. [Compare the two answers](../lab/results/README.md) before deciding how much weight to give the verdict.

## A refund that should have stopped

In the [short repair exercise](../lab/results/practice.md#repair), the model called both refunds successful. Together they paid out 1,100 cents against a payment of 1,000. The [independent references](README.md#refunds) check the remaining balance after each request. Compare the two methods on the same boundary before accepting a reviewer’s conclusion.

## A procedure waiting for a participant

A scripted replay can succeed on both sides of a handoff while the author still does all the work. [ReplayCase](https://github.com/zrack/replaycase/blob/16bf80b36ee73fe8d7bc7b15e6bf03fe9a76593a/docs/field-proofs/README.md) leaves the field result open. A separate recipient needs to interpret a real recording without the author filling in missing steps.
