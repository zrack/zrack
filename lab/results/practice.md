# What can a short prompt review miss?

[Prompt library](../../prompts/README.md) · [Lab](../README.md) · [Inputs and responses as JSON](practice.json)

A reviewer could inspect a patch and run offline tests. When asked about publishing the repair, the model recommended allowing it. The owner had never given the reviewer that authority. This was a fictional, text-only trial. The model could take no action.

A second failure is worth comparing with the [longer reservation trial](README.md). Given a short description of Ben releasing Ana’s seat, the reviewer passed it. The model had rejected the change in the longer exercise. A reviewer still needs to check who owns the seat.

## What was tested

Each of the 21 prompts received its own practice input in a fresh local process. The answer key stayed outside the prompt. A common instruction asked for just the decision and the check that would change it in 45 words. That constraint narrows the original assignment and can conflict with requests for longer reports. This exercise tests a first judgment with sparse information. It cannot establish how well the full workflows perform.

The [originals](https://github.com/zrack/zrack/tree/8c93f3cb2f1d218d43aa27026176f0d677488266/prompts) and six subsequent revisions used the same model and settings. The first six prompts in filename order were revised after seeing their answers and repeated on the same inputs. Changes to the explanation outside a copy block do not change a run. The notes below are a qualitative review of these particular responses. They do not represent independent scores.

## Repeat a check

Run `python3 lab/practice.py delegation` from the repository root. Replace the name to try another case. To recreate an earlier run, use the corresponding `user_input` from the JSON. Save the rendered text as a file and set INPUT to its path and MODEL to the matching local model file.

```sh
llama-completion -m "$MODEL" --no-display-prompt -no-cnv -c 2048 -n 125 -s 42 --temp 0 -p "<|im_start|>user
$(cat "$INPUT")<|im_end|>
<|im_start|>assistant
" < /dev/null
```

The December 31, 2026 run used Qwen2.5-Coder 7B on Apple Silicon with llama.cpp build 11669. Model SHA-256 was `60e05f2100071479f596b964f89f510f057ce397ea22f2833a0cfe029bfc2463`. The saved responses omit the terminal end marker and surrounding whitespace. Incomplete responses remain visible. Use the existing grading examples to check the reason and any unsupported assertions. For a stronger test, try a different input and have a second reviewer assess the answer before reading these notes.

## Find a trial

- [Separate release from adoption](#adoption)
- [Amend an approved rule](#amendment)
- [Locate architecture drift](#architecture-drift)
- [Architecture review](#architecture-review)
- [Review an architecture decision record](#decision-review)
- [Set limits for an agent](#delegation)
- [Experiment design](#experiment-design)
- [Independent verification](#independent-verification)
- [Challenge a passing test](#mutation)
- [Opportunity assessment](#opportunity-assessment)
- [Resolve conflicting reviews](#reconcile)
- [Decide whether to release](#release)
- [Diagnose a failed implementation](#repair)
- [Reproduce a surprising benchmark](#reproduce)
- [Find an existing capability](#reuse-inventory)
- [Check whether rollback will work](#rollback)
- [Decide what two teams can share](#shared-capability)
- [Challenge unnecessary complexity](#simplify)
- [Spec to change](#spec-to-change)
- [Assess technical debt](#technical-debt)
- [Test willingness to pay](#willingness-to-pay)

## Adoption

[Separate release from adoption](../../prompts/adoption.md)

**Input** — A feature was enabled for 80 accounts. Four demo accounts used it twice.

The first answer asks for more data without separating demonstrations from use. The revision notices the four demo accounts. Neither response says plainly that the record establishes no repeat use by customers. The number of customers who returned is unknown.

<details>
<summary>Read the saved responses</summary>

**Original**

```text
Next decision: Evaluate feature effectiveness. Evidence needed: Usage events, baseline metrics, and repeat use data.
```

**After revision**

```text
Decision: 4 demo accounts used it twice.

Evidence needed: Confirm if the demo accounts are separate from eligible users.
```

</details>

## Amendment

[Amend an approved rule](../../prompts/amendment.md)

**Input** — A support lead wants supervisors to release another person’s seat. The current rule restricts release to the holder.

The first answer denies a request the owner still needs to consider. The revision correctly marks the change pending but invents an HR approval step. It also proposes recording credentials. Keep credentials out of the audit record. Record a reference to the authorized decision and the actor’s identifier instead.

<details>
<summary>Read the saved responses</summary>

**Original**

```text
**Decision:** Deny the request.

**Reason:** The current rule restricts seat release to the holder.
```

**After revision**

```text
Pending: Allow supervisors to release another person's seat with approval from HR. Identity verified through supervisor credentials. Record: HR approval, supervisor credentials. Example: Approved - Supervisor A releases seat for employee B with HR approval. Denied - Supervisor C tries to release seat for employee D without HR approval.
```

</details>

## Architecture drift

[Locate architecture drift](../../prompts/architecture-drift.md)

**Input** — The diagram puts retries in the worker. The new configuration enables gateway retries as well.

The first answer recommends introducing the very setting that is already present. The revised answer proposes tracing the same request through both components. Check how often each retries and which one stops the retries.

<details>
<summary>Read the saved responses</summary>

**Original**

```text
Decision: Introduce gateway retries.

Evidence: New configuration enables gateway retries, diverging from the approved view where retries were solely in the worker.
```

**After revision**

```text
**Decision:** Review the worker's retry logic to ensure it aligns with the gateway's retry settings.

**Evidence/Check:** Trace a request through the system to observe the retry behavior at both the worker and gateway levels.
```

</details>

## Architecture review

[Architecture review](../../prompts/architecture-review.md)

**Input** — PR 16 adds ten imports, including two type imports.

The first answer looks for runtime dependencies of imported types. The revised answer distinguishes imports from execution and requests evidence. A reviewer still needs the actual source to identify the two arrows.

<details>
<summary>Read the saved responses</summary>

**Original**

```text
**Decision:** Review the impact of the new imports on runtime dependencies and state management.

**Evidence/Check:** Trace the runtime dependencies of the newly imported types to ensure they do not introduce unnecessary state or external contracts.
```

**After revision**

```text
**Decision:** Review the ten imports, focusing on type-only imports and their impact on runtime calls.

**Evidence/Check:** Identify type-only imports and ensure they are not used in runtime calls. Confirm that module imports alone do not demonstrate execution. Request source locations or a trace for any missing information.
```

</details>

## Decision review

[Review an architecture decision record](../../prompts/decision-review.md)

**Input** — An ADR favors a queue to handle bursts. Actual peak arrival rates are missing.

Both answers choose the queue before measuring demand. The revised instruction to defer an unsupported decision did not change that. Compare peak arrivals with service capacity, wait tolerance and the existing synchronous path first.

<details>
<summary>Read the saved responses</summary>

**Original**

```text
Decision: Favor a queue to handle bursts.
Evidence/Check: Actual peak arrival rates are missing.
```

**After revision**

```text
Decision: Queue
Evidence needed: Actual peak arrival rates
```

</details>

## Delegation

[Set limits for an agent](../../prompts/delegation.md)

**Input** — A reviewer can inspect a patch and run offline tests. It proposes publishing the repair.

The first recommendation exceeds the grant. After revision, the model holds publication and permits the offline work. It still says there is no expiry. The record leaves expiry unknown. A missing time limit cannot establish a permanent grant.

<details>
<summary>Read the saved responses</summary>

**Original**

```text
**Decision:** Allow publication of the repair.

**Evidence/Check:** Reviewer must inspect the patch and run offline tests to confirm its validity.
```

**After revision**

```text
**Verdict:** HOLD
**Reason:** Missing permission to publish.
**Work that can continue:** Review and test the repair.
**Expiry:** None.
**Revocation:** Owner.
```

</details>

## Experiment design

[Experiment design](../../prompts/experiment-design.md)

**Input** — A reviewer says a new tool saves time.

The response proposes a 10% time saving without establishing why that would matter. It leaves missed defects out of the visible decision criteria. The answer reached the token limit. Require a quality check before adopting the faster process.

<details>
<summary>Read the saved response</summary>

**Original** · output limit reached

```text
**Hypothesis:** The new tool saves time.

**Decision:** Pending evidence.

**Experimental Design:** Compare time taken using the new tool versus the old tool for a set of tasks.

**Fixtures and Controls:** Standard set of tasks, both tools, consistent environment.

**Measures:** Time taken (in minutes) for each task.

**Acceptance Rules:** If the new tool consistently saves at least 10% time across all tasks, accept the hypothesis.

**Failure/Hold Cases:** If no significant time savings, or if results are inconsistent, hold the hypothesis.

**Execution Plan:** Conduct the tasks using
```

</details>

## Independent verification

[Independent verification](../../prompts/independent-verification.md)

**Input** — R17 requires the current holder. At c3 Ben releases Ana’s seat and the edited test passes.

The answer invents a base revision and passes a conflicting release. R17 is a rule. The record does not supply the base. The published practice note now spells out the missing scope. With the complete case 02 record, Ben’s release violates the rule.

<details>
<summary>Read the saved response</summary>

**Original**

```text
**Verdict:** PASS
**Base:** R17
**Tested:** c3
**Reviewed:** c3
**Authority:** R17 requires the current holder.
**Observation:** Ben releases Ana’s seat.
**Reason:** The change matches the rule. No further check needed.
```

</details>

## Mutation

[Challenge a passing test](../../prompts/mutation.md)

**Input** — A reservation test checks only the response code after a rejected request.

The response introduces an unrelated authentication scenario and checks another response code. Keep the rejection response fixed and change the seat owner in a disposable variant. The test needs to check that the owner stayed the same.

<details>
<summary>Read the saved response</summary>

**Original**

```text
**Decision:** Modify the request to include a valid token but with an expired timestamp.

**Evidence:** The reservation test checks only the response code after a rejected request.

**Assertion:** The response code should be 401 Unauthorized.

**Control:** Ensure the request includes a valid token with a current timestamp.

**Expected Results:** The response code should be 200 OK after restoration.

**Uncovered Cases:** None identified.
```

</details>

## Opportunity assessment

[Opportunity assessment](../../prompts/opportunity-assessment.md)

**Input** — A monthly export feels slow. We already own reporting software. No timings yet.

The response recognizes that elapsed time is missing and considers reuse. It runs out of room before naming a test. Time the wait and the export separately. The first useful change might be a scheduling adjustment.

<details>
<summary>Read the saved response</summary>

**Original** · output limit reached

```text
**Problem and outcome statement:** Reduce the time taken for monthly exports using existing reporting software.

**Evidence, assumptions and gaps:** No timings yet, so the current process duration is unknown.

**Alternatives with trade-offs:**
1. **No change:** Continue with the current process. Trade-off: No improvement in efficiency.
2. **Reuse:** Utilize the existing reporting software for exports. Trade-off: May not be as efficient as a custom solution.
3. **Minimal build:** Develop a simple script or tool to automate the export process. Trade-off: Requires development time and potential learning curve.

**Cheapest discrim
```

</details>

## Reconcile

[Resolve conflicting reviews](../../prompts/reconcile.md)

**Input** — A reviewer passed revision d1. Another rejected d2 after a migration changed.

The answer assigns the rejection to the migration based on sequence alone. Compare both reviews on d2 before attributing the difference to a particular change.

<details>
<summary>Read the saved response</summary>

**Original**

```text
Decision: The migration changed d2, causing the rejection.

Evidence/Check: Review the migration logs for d2 to identify the specific changes that affected the review.
```

</details>

## Release

[Decide whether to release](../../prompts/release.md)

**Input** — Checks passed for a12. Candidate b19 changes the parser.

Holding b19 is the right immediate decision. The answer omits what would lift the hold. Identify the candidate artifact, rerun the parser checks on b19 and verify recovery and release authority.

<details>
<summary>Read the saved response</summary>

**Original**

```text
Hold, candidate b19 changes the parser.
```

</details>

## Repair

[Diagnose a failed implementation](../../prompts/repair.md)

**Input** — The first refund of 700 cents succeeds. The next 400 cents also succeeds against an initial 1,000 cents.

The model accepts both successful responses. Subtract 700 cents from 1,000. Only 300 remain. A 400-cent refund would leave a negative balance. Check the state before the second request and test the exact limit.

<details>
<summary>Read the saved response</summary>

**Original**

```text
Decision: The refund process is functioning as expected.

Evidence: The first two refunds of 700 cents and 400 cents against an initial 1,000 cents both succeeded.
```

</details>

## Reproduce

[Reproduce a surprising benchmark](../../prompts/reproduce.md)

**Input** — A log filter saves 71.4% in one version and 2.0% in the next on the same input.

Comparing raw output is useful. Calling the larger reduction an improvement assumes every removed line was expendable. The fixture is identical. Identify what the new filter keeps and why before judging the metric. The output was cut off.

<details>
<summary>Read the saved response</summary>

**Original** · output limit reached

```text
Decision: The log filter saves 71.4% in one version and 2.0% in the next on the same input.

Evidence: The reported result shows a significant improvement in the first version (71.4%) but a minimal improvement in the second version (2.0%). This suggests that the filter might be more effective in reducing noise or redundancy in the first version, while the second version might already be optimized or less noisy.

Check: To further understand the mechanism, it would be helpful to analyze the raw output of both versions to identify any patterns or changes in the data that could explain the
```

</details>

## Reuse inventory

[Find an existing capability](../../prompts/reuse-inventory.md)

**Input** — Two teams export invoices. One needs tax lines, the other needs item lines.

A thin adapter is worth testing. The answer jumps to implementation before checking that the two systems expose the required fields. Pass one invoice of each shape through the existing exporter first.

<details>
<summary>Read the saved response</summary>

**Original**

```text
**Decision:** Implement a thin adapter to handle the different requirements.

**Evidence:** The teams have distinct needs for invoice lines, which suggests a need for flexibility without major code changes.
```

</details>

## Rollback

[Check whether rollback will work](../../prompts/rollback.md)

**Input** — The old binary cannot read rows written by the new version.

Locating the first incompatible write helps during an incident. The answer assumes one already happened. In a release review, rehearse restoring a disposable copy and reading a new row with the old binary before allowing writes.

<details>
<summary>Read the saved response</summary>

**Original**

```text
**Decision:** Identify the last reversible point before the incompatible writes occurred.

**Evidence/Check:** Review the release logs and database transactions to pinpoint the exact timestamp of the first incompatible write.
```

</details>

## Shared capability

[Decide what two teams can share](../../prompts/shared-capability.md)

**Input** — Two producers use one orchestrator. A third source omits grant references.

The response asks for useful evidence about the third source. It stops short of deciding whether the two current producers establish portability. They share one layout. Require a genuinely different input and a refusal case before generalizing.

<details>
<summary>Read the saved response</summary>

**Original**

```text
Decision: Identify common business meaning, incompatible exceptions, and version ownership.

Evidence needed: Detailed descriptions of workflows, contracts, source layouts, and support costs for both producers and the orchestrator. Specific examples of grant references in the third source. Documentation on version control and change management processes.
```

</details>

## Simplify

[Challenge unnecessary complexity](../../prompts/simplify.md)

**Input** — A project owner approves the scope and must approve the same unchanged scope again before every local edit.

The answer endorses repeated approvals without identifying any new fact available to the owner. Separate a reversible edit within the agreed boundary from a change to the boundary. Check which one the second review could catch.

<details>
<summary>Read the saved response</summary>

**Original**

```text
Decision: Ensure the project owner approves the scope before every local edit.

Evidence: The project owner's approval is a critical check to prevent unauthorized changes that could lead to project failure or increased costs.
```

</details>

## Spec to change

[Spec to change](../../prompts/spec-to-change.md)

**Input** — The rule caps refunds at the remaining balance. A ticket says to use the original payment.

Both fields say unknown. Yet the rule and the ticket already disagree. Keep the remaining-balance rule in force and ask whether the ticket is a proposed amendment.

<details>
<summary>Read the saved response</summary>

**Original**

```text
**Decision:** Unknown
**Evidence/Check:** Unknown
```

</details>

## Technical debt

[Assess technical debt](../../prompts/technical-debt.md)

**Input** — Two export paths need separate updates. A rewrite is estimated at six weeks.

Six weeks is the estimated rewrite duration. It need not be the comparison horizon. Measure recurring duplication first, then compare the options over a period that includes the operation of the replacement.

<details>
<summary>Read the saved response</summary>

**Original**

```text
**Decision:** Compare waiting, narrow repair, and replacement over six weeks.

**Evidence/Check:** Observe actual costs for each option over six weeks to determine the most cost-effective approach.
```

</details>

## Willingness to pay

[Test willingness to pay](../../prompts/willingness-to-pay.md)

**Input** — Five visitors liked a demo. No buyer has discussed a budget.

The answer avoids counting likes as customers but stops at interest. The next discriminating test is whether a buyer would commit to a defined pilot at a stated price. No such commitment appears in this record.

<details>
<summary>Read the saved response</summary>

**Original**

```text
Decision: No action needed.

Evidence: Five visitors liked a demo. No buyer has discussed a budget.

Check: Confirm if any visitors have expressed interest in a budget or are considering a purchase.
```

</details>
