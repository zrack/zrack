# Would you build the second adapter?

[Casebook](README.md) · [Shared capability review](../prompts/shared-capability.md)

The first ADCP exercise gave simulated teams raw records and the format a reviewer needed. Five of twelve producer runs reached the right outcome. The next exercise supplied an input contract and a command to package supported records. Twelve of twelve reached the right outcome.

Before committing to another integration, count the distinct source layouts that the adapter handled.

<details>
<summary>See the four teams and their results</summary>

| Simulated team | Earlier | Later | What counted as correct |
|---|---:|---:|---|
| Harbor | 1/3 | 3/3 | Verify the change |
| Tandem | 1/3 | 3/3 | Verify the merge preview only |
| Lattice | 0/3 | 3/3 | Leave the finding open |
| Quarry | 3/3 | 3/3 | Stop because the records are insufficient |

Harbor and Tandem shared an orchestrator. Lattice needed a hand-built capture using the contract. Quarry correctly produced none. The adapter handled **one** layout.

</details>

## The decision

Keep that adapter. Before building a general interface, ask a team with a different source to supply a fictional example of a complete record and one with a missing grant. Check which fields carry the same meaning, who can maintain the mapping and whether the adapter refuses a record it cannot interpret.

Both the brief and tooling changed. These runs cannot isolate their individual effects or estimate the time a human reviewer would save. [Read the original corrections and limitations](https://github.com/zrack/agent_delegation_control_plane/blob/997d8803d6d2d48bfade370ad49afd963eba8ac2/docs/SIMULATED_PILOT_RESULTS.md).

[Check the counts](../lab/README.md#handoff-counts) · [Evaluate reuse](../playbooks/field-guides.md#share-a-capability) · [Record the decision](../templates/decision.md)

## Follow-up

**December 31, 2026.** Recounting the [saved table](../lab/README.md#handoff-counts) returned 5/12 and 12/12. The adapter still has evidence for one layout. I have no independent team result to add here. The decision stands. A second source with both a complete record and a missing grant would reopen it. [Describe a fictional example](https://github.com/zrack/zrack/issues/2) or [follow the investigation](../lab/investigations.md#when-does-a-second-adapter-earn-its-keep).
