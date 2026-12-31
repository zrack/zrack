# Research shelf

[← Field manual](../README.md#engineering-field-manual)

A curated reading list organized around questions rather than tools. These are candidate references for further study, not claims that the authors endorse this portfolio or influenced work already completed. Each item includes a possible connection and a testable next question.

| Source | Why it matters | Connection / next test |
|---|---|---|
| [Simon Willison's weblog](https://simonwillison.net/) | Practical AI engineering experiments, tool use and security. | **ADCP / security review:** Which failures are prevented by scoped tool authority, and which are only visible afterward? |
| [Structured-Prompt-Driven Development](https://martinfowler.com/articles/structured-prompt-driven/) by Wei Zhang and Jessie Jie Xia | A structured approach to repeatable AI-assisted software delivery. | **SAED:** Compare one change using both methods; measure decision fidelity, review effort and evidence retained. |
| [Patterns for Reducing Friction in AI-Assisted Development](https://martinfowler.com/articles/reduce-friction-ai/) by Rahul Garg | Engineering context and collaboration patterns for coding assistants. | **Foundry / SAED:** Test whether providing a constrained design context reduces rework on an identical scoped task. |
| [What are AI Evals?](https://hamel.dev/blog/posts/evals-faq/what-are-llm-evals.html) by Hamel Husain | Behavior-specific evaluation, rather than generic model rankings. | **RulePin / agent workflows:** Define one failure mode and check each evaluator against known passing and failing cases. |
| [Agents](https://huyenchip.com/2025/01/07/agents.html) by Chip Huyen | Agent architecture, tool use, planning and evaluation. | **Agent Delegation Control Plane:** Separate agent capability from authority and test whether a completed workflow supports its claimed outcome. |

## Related public projects worth comparing

| Repository | Question |
|---|---|
| [GitHub Spec Kit](https://github.com/github/spec-kit) | Where does specification-driven development stop, and what is needed to keep a requirement authoritative during later evolution? |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | How much change documentation is enough to preserve intent without unnecessary process? |
| [C4 model](https://c4model.com/) | Which architectural zoom level helps a reviewer answer the actual decision? |

These are research leads. No external code is imported, no comparative test results are asserted, and no endorsement or affiliation is implied.

## Save a research note

For each new source, record:
- Title, author, exact URL, date read, and whether it is a primary source.
- The claim or idea in your own words, and its evidence or limitations.
- Which existing project or pattern it may inform.
- One experiment or decision the source might change.
- Disposition: read, compare, test, adopt, reject or revisit.

Keep personal reading queues and unpublished hypotheses private. Link public experiments when complete; don't make a second copy of portfolio history.
