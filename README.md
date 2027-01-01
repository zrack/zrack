# Scott Zeitner

**Enterprise architect · AI systems builder · Independent researcher**

I build tools to help engineers check what changed when they put an AI agent to work. One question keeps turning up in my projects. If the agent can change both the application and the test, who keeps the original business rule?

## Start here

- **Review a change.** Ben gave up his seat. Ana reserved it. [What happens when Ben retries?](cases/reservations.md)
- **Read an architecture diagram.** A pull request added ten arrows. [Which two represent only types?](cases/imports.md)
- **Decide what to fund next.** Twelve simulated runs produced twelve correct answers. [Would you build a second adapter?](cases/handoff.md)

## Engineering field manual

[Playbooks](playbooks/README.md) · [Prompt library](prompts/README.md) · [Architecture patterns](patterns/README.md) · [Reading shelf](reading/README.md) · [Experiments](experiments/README.md)

[Copy a template](templates/README.md) · [Browse the casebook](cases/README.md) · [Run the lab](lab/README.md) · [See what failed](experiments/failures.md)

## Selected engineering projects

| Project | The question it addresses | Start here |
|---|---|---|
| [SAED](https://github.com/zrack/spec-anchored-evolutionary-development) | How can software evolve without quietly changing the approved intent? | [1.4 candidate quickstart](https://github.com/zrack/spec-anchored-evolutionary-development/blob/main/docs/QUICKSTART.md) |
| [C4 Architect](https://github.com/zrack/c4-architect-mcp) | How can architects and agents inspect a system without feeding an entire codebase into a prompt? | [Kafka and Oracle replay example](https://github.com/zrack/c4-architect-mcp#try-the-example) |
| [RulePin Harness](https://github.com/zrack/rulepin-harness) | What if an agent changes both the application and the test, and the test still passes? | [Reservation-rule example](https://github.com/zrack/rulepin-harness/tree/main/examples/reservations) |
| [Agent Delegation Control Plane](https://github.com/zrack/agent_delegation_control_plane) | Can a reviewer establish who authorized an agent action and whether its evidence supports closure? | [Technical alpha walkthrough](https://github.com/zrack/agent_delegation_control_plane#review-two-cases-after-reload) |
| [Security Audit Skill](https://github.com/zrack/security-audit-skill) | Can security findings and their verification remain portable across coding tools and versions? | [Change review example](https://github.com/zrack/security-audit-skill/blob/main/docs/change-review.md) |
| [GEX Terminal](https://github.com/zrack/gex-terminal) | How sensitive are market-structure conclusions to the assumptions behind them? | [Offline Market Wind Tunnel demo](https://github.com/zrack/gex-terminal#try-the-demo) |

## Results worth a closer look

In a local trial, a model told a reviewer to publish a repair. The reviewer had permission to inspect the patch and run tests. [See what happened across 21 prompts](lab/results/practice.md).

- **MinifyCLI** went from removing 71.4% of the bytes in a test log to removing 2.0%. [What was worth keeping?](experiments/failures.md#the-smaller-saving)
- **Security Audit** produced four complete reports in a local pilot. [The operator found the same omission in all four.](experiments/failures.md#four-reviews)
- **RulePin** compared four ways to check a refund. [What did the extra work buy?](experiments/README.md#refunds)

## How the projects fit together

I use this map to follow an idea from the decision to build through implementation, review and release. A result can change which question I want to investigate next. The arrows show how I organize the work. Individual projects are at different stages.

[![Research-to-delivery architecture: Good Ideas feeds scoped decisions; Project Foundry and SAED guide delivery; verification informs releases. C4 Architect, RulePin, Agent Delegation Control Plane and Security Audit provide cross-cutting assurance. Continuity Ledger preserves decisions, evidence and learning, feeding context back into discovery.](assets/operating-model.svg)](https://continuity-ledger.zrack.chatgpt.site/?atlas=flywheel)

[Explore the interactive map](https://continuity-ledger.zrack.chatgpt.site/?atlas=flywheel) · [Follow the decisions in Continuity Ledger](https://continuity-ledger.zrack.chatgpt.site/)

## What I’m investigating

How much authority does an agent need to finish a task? When does a second team need its own integration? Which checks deserve to run on every change? What would convince someone outside the project that they could [reproduce an incident from a saved recording](https://github.com/zrack/replaycase)?

## Writing and participation

[Wall of Maybe](https://wallofmaybe.com/) collects my field notes, books and projects. On [Medium](https://medium.com/@scottzeitner) I write about architecture and what I learn while building these tools.

**[Try a case on your own.](https://github.com/zrack/zrack/issues/2)** [Report a reproduction or a disagreement](CONTRIBUTING.md), including the first place our results differ. [Reuse terms](RIGHTS.md)
