# Engineering casebook

[Field manual](../README.md#engineering-field-manual) · [Lab](../lab/README.md)

## Engineering cases from the projects

| Published | What the first checks missed | Follow the change |
|---|---|---|
| 2026-12-31 | [01 · Sixty tests passed. Where was the import?](01-missing-import.md) | Reproduce a parser failure and follow the restored dependency. |
| 2026-12-31 | [02 · A zero and a deletion look alike](02-deletion.md) | Trace a reader’s report to a change in how the application orders events. |

[Follow the series](../UPDATES.md) · [See what is still open](../lab/investigations.md) · [Report a different result](../lab/challenges/report.md)

## Short decisions

Each case starts with a choice. Make it before opening the result. Follow the source if you disagree.

| Case | Decision | Take it to work |
|---|---|---|
| [The old reservation](reservations.md) | Would you accept the repair? | [Independent verification](../prompts/independent-verification.md) |
| [Ten arrows](imports.md) | Which dependencies change the deployment review? | [Architecture review](../templates/architecture.md) |
| [A second adapter](handoff.md) | How far should a successful trial travel? | [Shared capability](../prompts/shared-capability.md) |

Two shorter cases cover [the metric that got worse and four reviews that missed a defect](../experiments/failures.md).
