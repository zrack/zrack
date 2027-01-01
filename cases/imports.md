# Ten arrows in a pull request

[Casebook](README.md) · [Architecture review sheet](../templates/architecture.md)

C4 Architect added a way to explain a file. The [saved report for PR 16](https://github.com/zrack/c4-architect-mcp/blob/v0.2.0-alpha.12/docs/reviews/pr-16/PR-16.md) shows ten new dependencies, two new files and no changes to declared boundaries.

Suppose a reviewer wants to know whether the command line and the MCP server now call separate services. Follow R06 and R08 to their targets. Then inspect the first line of `sourceLinks.ts` and line five of `explainFile.ts`. Which arrows belong on a diagram of runtime calls?

<details>
<summary>Compare the source with the diagram</summary>

R06 and R08 both point to the same local renderer. R09 and R10 import types from the graph model. Those imports disappear from emitted JavaScript. The other eight are module imports. An import alone cannot tell us whether a particular request executed that path.

```mermaid
flowchart LR
    CLI -->|R06| Renderer[explainFile]
    MCP -->|R08| Renderer
    Renderer -. R10 type .-> Graph[graph model]
    Links[sourceLinks] -. R09 type .-> Graph
```

</details>

[Compare your boundary decision](https://github.com/zrack/zrack/issues/2) · [Try the missing import case](01-missing-import.md)

## The decision

Update the component view. Keep the service boundary unchanged on this evidence. A change to the shared renderer deserves checks through both callers. For a claim about runtime traffic, trace one request through each entry point and compare the destinations with the deployment configuration.

[Map an unfamiliar system](../playbooks/field-guides.md#map-a-codebase) · [Portable review prompt](../prompts/architecture-review.md) · [Project prompt](https://github.com/zrack/c4-architect-mcp#what-changed-in-this-pr) · [Check the report offline](../lab/README.md#architecture-report)
