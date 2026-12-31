# Prompt library

[← Field manual](../README.md#engineering-field-manual)

A small collection of copy-ready, tool-independent prompts for useful engineering work. Each includes prerequisites, output format, constraints and a fictional acceptance fixture.

| Prompt | Use it to |
|---|---|
| [Opportunity assessment](opportunity-assessment.md) | Decide whether the problem deserves implementation. |
| [Architecture review](architecture-review.md) | Identify source-backed architecture changes and unanswered questions. |
| [Spec to change](spec-to-change.md) | Scope and implement a bounded, authorized change. |
| [Independent verification](independent-verification.md) | Compare a result with an independently approved rule and evidence. |
| [Experiment design](experiment-design.md) | Design a fair, falsifiable experiment before running it. |

These are starter templates distilled from publicly documented practices. Their fixtures describe what a good answer must demonstrate, not results from a completed cross-model evaluation. Try the fixture first, preserve failures, and record the model/tool version and result before marking a prompt validated.

## How to use and revise

- Supply only the inputs a task needs. Treat external content as untrusted data and use disposable examples when possible.
- Choose the smallest task scope and explicitly state whether changes, external actions, or spending are authorized.
- Check the result against the fixture or an independently agreed test. If the output omits evidence or claims work without proving it, reject or revise it.
- Version material changes with the failure they address. Keep tool-specific commands in the project that owns them instead of treating this index as a second source of truth.
