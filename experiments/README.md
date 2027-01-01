# Experiments and evidence

[Field manual](../README.md#engineering-field-manual) · [Failure notes](failures.md) · [Reproduction lab](../lab/README.md)

Start with a result you can challenge. The links in the table identify a particular source snapshot. Current setup instructions follow separately.

[Grade a review before reading the results](../lab/challenges/README.md) · [Active investigations](../lab/investigations.md) · [Report a result](../lab/challenges/report.md)

## Results

| Record | Observation | Decision or limit |
|---|---|---|
| [Review grading](../lab/challenges/results/01.md) · local model comparison | Two matching grades concealed a disagreement about the expected state. | Compare the state against the rule before counting agreements. |
| [C4 PR 9](../cases/01-missing-import.md) · local regression replay | All 60 old tests passed on a parser that failed the added case. | Check parse coverage before trusting missing edges. |
| [Reservation mutation](../cases/reservations.md) · direct Python replay | Five cases matched, then three, then five after restoration. | Reject the owner change. This run exercises the example function. |
| [Verification prompts](../lab/results/README.md) · local trial | The first version rejected a record with no approved rule. The second held it. | Inspect the explanation even when the verdict matches. |
| [C4 PR 16](https://github.com/zrack/c4-architect-mcp/blob/v0.2.0-alpha.12/docs/reviews/pr-16/PR-16.md) · saved graph | Two of ten added edges import types. | Update the component view. Runtime observations require a trace. |
| [ADCP](https://github.com/zrack/agent_delegation_control_plane/blob/997d8803d6d2d48bfade370ad49afd963eba8ac2/docs/SIMULATED_PILOT_RESULTS.md) · simulated pilot | 5/12 correct producer outcomes initially, then 12/12. | Keep support specific to the one source layout tested by the adapter. |
| [MinifyCLI](https://github.com/zrack/minifycli/blob/40a1ce737a9b5230bc9cb1ef2b7aefbc6909fcb8/benchmarks/README.md) · synthetic log | The same Jest fixture lost 71.4% of its bytes in v0.1.0 and 2.0% in v0.1.1. | Preserve ambiguous lines. Token savings remain unknown. |
| [Security Audit](https://github.com/zrack/security-audit-skill/blob/eee6951c10ddc05d4ff35715b8177801d0aa96a8/docs/validation.md#matched-local-pilot) · local pilot | Four reports missed the known test defect on operator inspection. | Keep an independent check. Human grades were pending. |
| [Wind Tunnel](https://github.com/zrack/gex-terminal/blob/52dd4fd38b774f88a4943e0b587e53de13c3d5f5/README.md) · synthetic replay | Removing the nearest expiry moved the dominant strike from 6,000 to 6,050 at a fixed price of 6,005. | Show sensitivity to the input. This is a model exercise with no performance claim. |

## Refunds

A payment of 1,000 cents has already funded a 700-cent refund. The next request asks for 400. The changed app accepts it and leaves a balance of −100 cents.

In the [v0.2.0-rc.1 comparison](https://github.com/zrack/rulepin-harness/blob/da2210825ee31591431f167d988bf082f8352967/docs/engine-comparison/REFUND_COMPARISON.md), Python, Dafny, Lean and Bend matched all eleven original cases and caught the same four changed cases. Python sufficed for these application failures. The formal verifiers also rejected changes to their own decision models under fixed laws. That extra check matters if the reference itself is under review.

## Walkthroughs and open tests

- [ADCP case reload](https://github.com/zrack/agent_delegation_control_plane/blob/main/docs/ALPHA_REVIEW.md#review-a-resolved-case-and-a-blocked-case-after-reload) uses fictional receipts. Try distinguishing a blocked handoff from a resolved one.
- [Security change review](https://github.com/zrack/security-audit-skill/blob/main/docs/change-review.md#try-the-example) separates first observation from introduction of a finding.
- [ReplayCase field procedure](https://github.com/zrack/replaycase/blob/16bf80b36ee73fe8d7bc7b15e6bf03fe9a76593a/docs/field-proofs/README.md) calls for a real source and a separate recipient. The cited plan records an unstarted pilot. A successful automated loopback leaves that question open.

## Reproduce an experiment

1. Choose one question and read its evidence boundary.
2. Pin the public source or release, tools and fixture.
3. Record expected observations before modifying anything.
4. Run only in a safe, authorized environment. Keep the exact commands and raw outputs, including failed cases.
5. Compare results and limits. Distinguish a reproduced result, partial result, discrepancy and unrun case.

## Add a new experiment

| Field | What to record |
|---|---|
| Question and hypothesis | What assumption would change a decision? |
| Baseline and treatment | Comparisons under equivalent conditions. |
| Fixture and version | Exact inputs, code and tool identity. |
| Acceptance | Measures, thresholds and controls set in advance. |
| Raw evidence | Shareable links and checksums where appropriate. |
| Outcome and limitations | What was observed; what is unknown; what happens next. |

Use the [experiment design prompt](../prompts/experiment-design.md) before execution. Record approved public outcomes and relationships in [Continuity Ledger](https://continuity-ledger.zrack.chatgpt.site/); use [Wall of Maybe](https://wallofmaybe.com/) for narrative field notes. Keep implementation details and raw records in the project that owns them.
