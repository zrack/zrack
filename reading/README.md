# Reading shelf

[Field manual](../README.md#engineering-field-manual) · [Experiments](../experiments/README.md)

Start with the decision in front of you. The notes pair a source with a proposed application and a reason to be cautious. The comparisons below concern published material. A proposed test still needs a run.

## Enterprise architecture and operating models

[Martin Fowler on bounded contexts](https://martinfowler.com/bliki/BoundedContext.html) describes how one term can have different meanings in different models. In the [handoff pilot](../cases/handoff.md), a verified change and a verified merge preview call for different decisions. Before sharing a status field across teams, give both owners the same example and ask what they would allow next. A common label is weak evidence of a common operating model.

## Software architecture and change

[Simon Brown’s C4 model](https://c4model.com/) offers several levels of detail. For [the ten new imports](../cases/imports.md), begin at the component level. Move up when you can name a new responsibility or deployment boundary. A reviewer interested in one import should still be able to get back to its source.

[Architecture Decision Record](https://martinfowler.com/bliki/ArchitectureDecisionRecord.html) is a useful companion when a diagram outlives the reason for a choice. Keep the old decision and the conditions that would reopen it. Try [reviewing a record](../prompts/decision-review.md) after hiding the chosen option. Can another engineer recover the tradeoff?

## AI-assisted development

[Structured-Prompt-Driven Development](https://martinfowler.com/articles/structured-prompt-driven/) makes the instructions behind a change easier to inspect. [Patterns for Reducing Friction in AI-Assisted Development](https://martinfowler.com/articles/reduce-friction-ai/) considers what slows collaboration. A longer brief costs time to maintain. Give two reviewers the same changed requirement and compare which assumptions survive, how much rework they need and what each misses.

[Simon Willison’s coding workflow](https://simonwillison.net/2025/mar/11/using-llms-for-code/) is a practitioner account. Try one small task with a narrow context and one with the full project. Keep the requirement and tests fixed. A faster answer is useful only if the review still finds the deliberate error.

### Spec Kit and OpenSpec

[GitHub Spec Kit](https://github.com/github/spec-kit) and [OpenSpec](https://github.com/Fission-AI/OpenSpec) both appear in the [SAED comparison brief](https://github.com/zrack/spec-anchored-evolutionary-development/blob/8ca59f7e28809e91b77a17c591589e376b92b883/docs/COMPARISON_BRIEF.md). The brief records which versions it examined. It credits existing work on retaining a specification after implementation.

The interesting test comes on the second change. Ask a reviewer to recover the original decision after a rule has been amended. Count unanswered questions and measure review time. The documentation comparison cannot rank the methods on that task.

## Agent autonomy

[Chip Huyen on agents](https://huyenchip.com/2025/01/07/agents.html) separates planning and tool use, including actions that write to the world. Take one [delegation](../prompts/delegation.md) and remove the write tool. Which part of the assignment still works? A record that helps an auditor later may leave the original action unconstrained.

## Verification and formal methods

[The four refund references](https://github.com/zrack/rulepin-harness/blob/da2210825ee31591431f167d988bf082f8352967/docs/engine-comparison/REFUND_COMPARISON.md) are worth reading alongside [the laws they check](https://github.com/zrack/rulepin-harness/blob/da2210825ee31591431f167d988bf082f8352967/contracts/refunds/README.md). Distinguish a defect in the app from one in the reference. Change each separately. Agreement across eleven examples leaves other inputs open.

## Decision science and measurement

[Randy Au on setting metrics](https://www.counting-stuff.com/the-art-part-of-setting-metrics/) gives useful context for the judgment behind a measure. The [compression example](../experiments/failures.md#the-smaller-saving) suggests a companion measure. Count missing diagnostic lines before comparing byte reductions. A small fixture still says little about someone’s daily workload.

## Systems thinking and organizational learning

[Donella Meadows on leverage points](https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/) draws attention to who receives information and when. Pair it with [Google SRE on postmortems](https://sre.google/sre-book/postmortem-culture/). Trace one finding from detection to a changed default. If the next project inherits the old default, a completed report has left the feedback path unfinished. Check the next project’s setup.

## Experimental methods

[Hamel Husain on AI evaluations](https://hamel.dev/blog/posts/evals-faq/what-are-llm-evals.html) distinguishes general benchmarks from tasks a product’s users actually face. In the [prompt lab](../lab/README.md), try a plausible wrong answer and an absent rule. Passing these synthetic cases would still leave performance on unfamiliar reviews unknown.

## Add a note

Record author, source, edition or revision, review date and the claim. Name the strongest limitation and a decision the reading might change. Mark the next step as compare, test, adopt, reject or revisit. Link an actual result once it exists.
