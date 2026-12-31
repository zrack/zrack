# Experiments and evidence

[← Field manual](../README.md#engineering-field-manual)

A selective index of public demonstrations, published comparison records, and procedures. Follow the links for versions, fixtures, reproducibility steps and limitations. These records have different evidence scopes; the index does not imply a new run or production validation.

| Question | Evidence to inspect | Evidence boundary |
|---|---|---|
| Can edited application code and tests both pass while violating a business rule? | [RulePin reservation exercise](https://github.com/zrack/rulepin-harness/tree/main/examples/reservations) | Synthetic mutation and replay instructions; the approved owner rule stays fixed. |
| Can four independent references identify an over-refund? | [RulePin refund comparison](https://github.com/zrack/rulepin-harness/blob/main/docs/engine-comparison/REFUND_COMPARISON.md) | Published comparison: Python, Dafny, Lean and Bend; results tied to the documented cases and versions, not a universal proof. |
| Can architecture impact be traced to changed source? | [C4 Architect PR #16 report](https://github.com/zrack/c4-architect-mcp/blob/v0.2.0-alpha.12/docs/reviews/pr-16/PR-16.md) | Saved graph comparison of specific revisions; source links and relationship classifications, not runtime observation. |
| Can a recipient independently distinguish closure from a blocked handoff? | [ADCP alpha results walkthrough](https://github.com/zrack/agent_delegation_control_plane/blob/main/docs/ALPHA_REVIEW.md#review-a-resolved-case-and-a-blocked-case-after-reload) | Fictional review packages with matching versus altered prior receipts, not live enforcement. |
| Can a newly observed security finding be distinguished from a newly introduced defect? | [Security Audit advisory change review](https://github.com/zrack/security-audit-skill/blob/main/docs/change-review.md#try-the-example) | Self-contained fictional evidence packet; checks the comparison logic, not a full security audit. |
| How sensitive is a market-structure conclusion to positioning assumptions? | [GEX Terminal Market Wind Tunnel](https://github.com/zrack/gex-terminal/blob/main/docs/wind-tunnel.md) | Synthetic replay and conditional scenarios; not trading performance or profitability evidence. |
| What would qualify as a real, independent telemetry handoff? | [ReplayCase field-proof procedure](https://github.com/zrack/replaycase/blob/main/docs/field-proofs/README.md) | Pilot criteria and current evidence boundary; procedure is not a passing field outcome. |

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
