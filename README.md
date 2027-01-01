# Scott Zeitner

**Enterprise architect · AI systems builder · Independent researcher**

This is my working engineering research lab. I build tools to check what changes when an AI agent works on software. **If the agent can change both the application and the test, who keeps the original business rule?**

## What’s new

<!-- latest:start -->
- 2026-12-31 · [Grade a review before seeing the key](lab/challenges/README.md). A reservation changes hands twice.
- 2026-12-31 · [Sixty tests passed. Where was the import?](cases/01-missing-import.md) Replay the failure from C4 Architect PR 9.
- 2026-12-31 · [A zero and a deletion look alike](cases/02-deletion.md). Follow an outside report through the fix and its limits.
<!-- latest:end -->

[All updates](UPDATES.md) · [Active investigations](lab/investigations.md) · [Engineering field manual](https://github.com/zrack/zrack#engineering-field-manual)

## Start here

| Five minutes | Try it | Compare notes |
|---|---|---|
| Engineer | [Run a change against five fixed answers](lab/README.md#reservation-replay) | [Where did your run differ?](https://github.com/zrack/zrack/issues/new?template=reproduction.yml) |
| Architect | [Trace two arrows in a real pull request](cases/imports.md) | [Would you change the service boundary?](https://github.com/zrack/zrack/issues/2) |
| Researcher | [Grade a response without seeing the key](lab/challenges/README.md) | [Submit your grades](https://github.com/zrack/zrack/issues/new?template=grade.yml) |

**Open question.** Twelve simulated runs reached the right outcome with help from a contract and tooling. The adapter handled one source layout. [Would you build a second adapter?](cases/handoff.md) [Share a different example](https://github.com/zrack/zrack/issues/2).

## Engineering field manual

[Playbooks](playbooks/README.md) · [Prompt library](prompts/README.md) · [Architecture patterns](patterns/README.md) · [Reading shelf](reading/README.md) · [Experiments](experiments/README.md)

[Copy a template](templates/README.md) · [Browse the casebook](cases/README.md) · [Run the lab](lab/README.md) · [See what failed](experiments/failures.md)

## Selected engineering projects

| Project | The question it addresses | Start here |
|---|---|---|
| [SAED](https://github.com/zrack/spec-anchored-evolutionary-development) | How can software evolve without quietly changing the approved intent? | [1.4 candidate quickstart](https://github.com/zrack/spec-anchored-evolutionary-development/blob/main/docs/QUICKSTART.md) |
| [C4 Architect](https://github.com/zrack/c4-architect-mcp) | How can architects and agents inspect a system without feeding an entire codebase into a prompt? | [Kafka and Oracle replay example](https://github.com/zrack/c4-architect-mcp#try-the-example) |
| [RulePin Harness](https://github.com/zrack/rulepin-harness) | What if an agent changes both the application and the test, and the test still passes? | [Standalone Python and JSON example](https://github.com/zrack/rulepin-harness/tree/main/examples/reservations) |
| [Agent Delegation Control Plane](https://github.com/zrack/agent_delegation_control_plane) | Can a reviewer establish who authorized an agent action and whether its evidence supports closure? | [Technical alpha walkthrough](https://github.com/zrack/agent_delegation_control_plane#review-two-cases-after-reload) |
| [Security Audit Skill](https://github.com/zrack/security-audit-skill) | Can security findings and their verification remain portable across coding tools and versions? | [Change review example](https://github.com/zrack/security-audit-skill/blob/main/docs/change-review.md) |
| [GEX Terminal](https://github.com/zrack/gex-terminal) | How sensitive are market-structure conclusions to the assumptions behind them? | [Offline Market Wind Tunnel demo](https://github.com/zrack/gex-terminal#try-the-demo) |

## Results worth a closer look

[Compare independent reports](lab/challenges/report.md) · [Try to reproduce a finding](CONTRIBUTING.md)

In a local trial, a model told a reviewer to publish a repair. The reviewer had permission to inspect the patch and run tests. [See what happened across 21 prompts](lab/results/practice.md).

- **MinifyCLI** went from removing 71.4% of the bytes in a test log to removing 2.0%. [What was worth keeping?](experiments/failures.md#the-smaller-saving)
- **Security Audit** produced four complete reports in a local pilot. [The operator found the same omission in all four.](experiments/failures.md#four-reviews)
- **RulePin** compared four ways to check a refund. [What did the extra work buy?](experiments/README.md#refunds)

## How the projects fit together

I use this map to follow an idea from the decision to build through implementation, review and release. A result can change which question I want to investigate next. The arrows show how I organize the work. Individual projects are at different stages.

[![Research-to-delivery architecture: Good Ideas feeds scoped decisions; Project Foundry and SAED guide delivery; verification informs releases. C4 Architect, RulePin, Agent Delegation Control Plane and Security Audit provide cross-cutting assurance. Continuity Ledger preserves decisions, evidence and learning, feeding context back into discovery.](assets/operating-model.svg)](https://continuity-ledger.zrack.chatgpt.site/?atlas=flywheel)

[Explore the interactive map](https://continuity-ledger.zrack.chatgpt.site/?atlas=flywheel) · [Follow the decisions in Continuity Ledger](https://continuity-ledger.zrack.chatgpt.site/)

## Writing and participation

[Wall of Maybe](https://wallofmaybe.com/) collects my field notes, books and projects. On [Medium](https://medium.com/@scottzeitner) I write about architecture and what I learn while building these tools.

**[Try a case on your own.](https://github.com/zrack/zrack/issues/2)** [Report a reproduction or a disagreement](CONTRIBUTING.md), including the first place our results differ. [Reuse terms](RIGHTS.md)
