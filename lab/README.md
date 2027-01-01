# Reproduction lab

[Field manual](../README.md#engineering-field-manual) · [Share your result](../CONTRIBUTING.md)

**No setup:** [predict the outcome of a retry](../cases/reservations.md), [trace two imports](../cases/imports.md) or [count the source layouts](../cases/handoff.md). Each case lets you reveal the answer after you decide.

For the checks below, start at the root of a local copy of [this repository](https://github.com/zrack/zrack). Use Git and Python 3.9 or later. Clone only the project you need into an unused sibling directory. If you already have a trusted full clone, substitute its path. No installation, account, provider or API key is needed.

The [script](replay.py) reads pinned Git objects and checks their SHA-256 digests. It leaves your working files alone. A shallow clone may lack the pinned commit. Use a full clone if Git reports a missing object.

## Reservation replay

Predict the owner after each release. The script executes a digest-checked public Python example in memory, substitutes one conditional and then reloads the original.

```sh
git clone https://github.com/zrack/rulepin-harness.git ../rulepin-harness
python3 -I lab/replay.py seats ../rulepin-harness
```

Expect five, three and five matches. Inspect the owner on step two of `wrong-owner` and step four of `late-release`. This exercises the function directly. For registry and CLI behavior use the [RulePin demo](https://github.com/zrack/rulepin-harness#run-the-local-demo).

## Architecture report

```sh
git clone https://github.com/zrack/c4-architect-mcp.git ../c4-architect-mcp
python3 -I lab/replay.py imports ../c4-architect-mcp
```

Expect ten additions and type imports R09 and R10. This parses the [saved graph comparison](https://github.com/zrack/c4-architect-mcp/blob/3b657061e4ed2cec1ee47974a73d63bb7b169b91/docs/reviews/pr-16/PR-16.md). It does not rescan the application.

## Handoff counts

```sh
git clone https://github.com/zrack/agent_delegation_control_plane.git ../agent_delegation_control_plane
python3 -I lab/replay.py handoff ../agent_delegation_control_plane
```

Expect 5 and 12 correct outcomes across two sets of twelve. This recalculates totals from the [published table](../cases/handoff.md). The simulated sessions are not repeated.

[Recorded output from all three checks](results/replay.txt)

## Prompt trial

Use a fresh conversation for each input. From this repository run `python3 lab/prompt.py 01` and copy only its output. Repeat for 02 and 03. Reserve 04 for the last trial. Save each response before opening the [grading key](grade.md). [Read the local results](results/README.md) or [record your own](../templates/experiment.md).

## Try another prompt

From the repository root, run `python3 lab/practice.py delegation` or substitute the name of a [prompt file](../prompts/README.md) without the extension. This prints the short exercise without its answer. It makes no network or model call. Save the answer before consulting the [practice results](results/practice.md). [Tell me what happened](https://github.com/zrack/zrack/issues/2).
