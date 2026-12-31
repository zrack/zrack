# Architecture patterns

[← Field manual](../README.md#engineering-field-manual)

These are architectural patterns drawn from publicly documented examples. They describe a problem, the mechanism and its evidence boundary, not a claim that all projects form one deployed platform.

## P01 · Spec anchoring

**Problem:** Design can evolve faster than the team can reconcile the approved business outcome. An implementation and its tests may drift together.

**Pattern:** Establish one authoritative change packet with intent, scope, invariants and acceptance evidence. Allow routine work within the packet; record material amendments distinctly. Feed verified changes back into architectural views and documentation.

**Trade-off:** Too much rigor for reversible changes slows learning; too little for consequential changes obscures authority. Apply risk-proportional rigor. A specification alone does not establish an implemented or deployed outcome.

**Reference:** [Spec-Anchored Evolutionary Development](https://github.com/zrack/spec-anchored-evolutionary-development/blob/main/DEVELOPMENT_METHODOLOGY.md). [Spec-to-change prompt](../prompts/spec-to-change.md).

## P02 · Independent business-rule oracle

**Problem:** An application and its edited tests agree on the wrong result.

**Pattern:** Maintain separately reviewed expected observations or invariants outside the change's authority. Run the changed app against those cases; preserve the first mismatch and inputs. Treat an intended rule change as a separate decision. Formal verification of a reference model can complement but does not automatically establish application correctness.

**Trade-off:** The oracle can be wrong, incomplete, or stale. Review who can change it and test the assumptions. A passing finite case set is not a universal proof.

**Reference:** [RulePin reservation example](https://github.com/zrack/rulepin-harness/tree/main/examples/reservations); [four-engine refund comparison](https://github.com/zrack/rulepin-harness/blob/main/docs/engine-comparison/REFUND_COMPARISON.md).

## P03 · Bounded autonomy and delegated authority

**Problem:** A successful task result alone does not show who authorized each consequential action.

**Pattern:** Bind a work package to a named authority, permitted scope, revision or version, and expiry or completion conditions. Give agents discretion within the approved scope; record actual effects and evidence. Escalate material expansions; review missing or inconsistent grants before accepting completion. Do not treat a receipt as perpetual authority.

**Trade-off:** More gates can reduce autonomy without improving safety. Missing evidence should produce a hold, not an invented pass. The referenced ADCP tools review completed records; they do not establish runtime enforcement or cryptographic attribution for every action.

**Reference:** [Agent Delegation Control Plane alpha review](https://github.com/zrack/agent_delegation_control_plane/blob/main/docs/ALPHA_REVIEW.md).

## P04 · Source-backed architecture and review

**Problem:** A diagram can look authoritative even when it omits dependencies or confuses inferred relationships with observed ones.

**Pattern:** Associate edges and boundaries with source evidence and revision identity. Compare before/after snapshots and put impact information where a reviewer can inspect the relevant changes. Distinguish static references, inferred relationships and demonstrated runtime behavior.

**Trade-off:** Static analysis has coverage and language limits. A source import does not establish a live network call, performance characteristic or runtime authorization. Record unresolved relationships.

**Reference:** [C4 Architect source-linked PR review](https://github.com/zrack/c4-architect-mcp/blob/v0.2.0-alpha.12/docs/reviews/pr-16/PR-16.md).

## P05 · Reproducible evidence handoff

**Problem:** A reviewer receives a conclusion or screenshot, but cannot recover the original observation and conditions.

**Pattern:** Preserve a bounded evidence package with versioned inputs, provenance, relevant runtime and scope, verification checks and limits. Let a recipient independently examine the same case. Store sensitive material privately; publish only authorized, appropriately redacted evidence.

**Trade-off:** Byte consistency does not establish truth, independence or publisher authenticity. An automated demo is not an independent real-world success.

**Reference:** [ReplayCase field-proof procedure](https://github.com/zrack/replaycase/blob/main/docs/field-proofs/README.md); [Security Audit change review](https://github.com/zrack/security-audit-skill/blob/main/docs/change-review.md).

## P06 · Evidence-led portfolio learning

**Problem:** A growing portfolio creates more decisions, but their context, dependencies and outcomes become hard to recover.

**Pattern:** Connect an idea, versioned decisions, implemented changes, observed evidence and subsequent outcomes. Keep explicit distinctions between possibilities, experiments, released software and demonstrated outcomes. Use the map to ask better next questions rather than automatically treating correlations as opportunities.

**Trade-off:** A catalog can get ahead of its evidence. Missing or unmeasured outcomes must remain visible. A connection is not proof of reuse or realized value.

**Reference:** [Public Continuity Ledger](https://continuity-ledger.zrack.chatgpt.site/?atlas=flywheel).

## Pattern contribution format

When adding a pattern, capture the context and forces, mechanism, decision or authority boundary, failure modes, example, evidence and limitations. Keep the normative implementation contract in its own repository.
