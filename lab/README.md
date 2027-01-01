# Reproduction lab

[Active investigations](investigations.md) · [Field manual](../README.md#engineering-field-manual) · [Share a result](challenges/report.md)

**No setup needed.** [Grade a review](challenges/README.md), [predict the outcome of a retry](../cases/reservations.md), [trace two imports](../cases/imports.md) or [count the source layouts](../cases/handoff.md). Save your answer before revealing the result.

Each replay below stands alone. The [script](replay.py) fetches a fixed public Git revision in a temporary directory and verifies the file digests. No project install, account, provider or API key is needed.

## Reservation replay

Only the current holder can release a seat. Ben gives up B, Ana takes it, then Ben’s release arrives again. Predict who holds B. This check runs a verified public Python example in memory, changes one comparison, then restores the original. Run only code you trust.

Start in an empty directory on macOS or Linux with Git, Python 3.9+ and internet access. Run both lines.

```sh
git clone --depth 1 https://github.com/zrack/zrack.git manual
python3 -I manual/lab/replay.py seats --fetch
```

Look for five, three and five matches. Check step two of `wrong-owner` and step four of `late-release`. [Why does the retry matter?](../cases/reservations.md)

**Trying your own app?** RulePin’s external runner takes one trusted, standalone Python file using only the standard library. It reads JSON from standard input and writes one JSON object to standard output. The [first app guide](https://github.com/zrack/rulepin-harness/blob/main/docs/onboarding/FIRST_APP.md) uses Python 3.12 on macOS or Linux. The replay above calls the example function directly. The [full demo](https://github.com/zrack/rulepin-harness#run-the-local-demo) covers registration and the CLI.

[Compare the saved output](results/replay.txt) · [Report a match, difference or blocked setup](https://github.com/zrack/zrack/issues/new?template=reproduction.yml)

## Architecture report

Which of ten additions are type imports? This check reads the [saved graph comparison](https://github.com/zrack/c4-architect-mcp/blob/3b657061e4ed2cec1ee47974a73d63bb7b169b91/docs/reviews/pr-16/PR-16.md). It does not rescan the application.

Start in an empty directory on macOS or Linux with Git, Python 3.9+ and internet access. Run both lines.

```sh
git clone --depth 1 https://github.com/zrack/zrack.git manual
python3 -I manual/lab/replay.py imports --fetch
```

Look for ten additions and type imports R09 and R10. [Decide which arrows belong on the diagram](../cases/imports.md).

[Compare the saved output](results/replay.txt) · [Report a match, difference or blocked setup](https://github.com/zrack/zrack/issues/new?template=reproduction.yml)

## Handoff counts

Count the correct outcomes in two sets of simulated producer sessions. This recalculates the published totals. It cannot repeat the original sessions.

Start in an empty directory on macOS or Linux with Git, Python 3.9+ and internet access. Run both lines.

```sh
git clone --depth 1 https://github.com/zrack/zrack.git manual
python3 -I manual/lab/replay.py handoff --fetch
```

Look for 5 and 12 out of 12. [Should a second team get its own adapter?](../cases/handoff.md)

[Compare the saved output](results/replay.txt) · [Report a match, difference or blocked setup](https://github.com/zrack/zrack/issues/new?template=reproduction.yml)

## Local checkouts

Already have the sources? From the manual root substitute a trusted project checkout for `--fetch`, as in `python3 -I lab/replay.py seats ../rulepin-harness`. The checkout must include the recorded commit. The script reads Git objects and leaves the project’s working files alone.

## Prompt trial

For a new response to grade, [start with Round 01](challenges/README.md).

Use a fresh conversation for each input. From this repository run `python3 lab/prompt.py 01` and copy only its output. Repeat for 02 and 03. Reserve 04 for the last trial. Save each response before opening the [grading key](grade.md). [Read the local results](results/README.md) or [record your own](../templates/experiment.md).

## Try another prompt

From the repository root, run `python3 lab/practice.py delegation` or substitute the name of a [prompt file](../prompts/README.md) without the extension. This prints the short exercise without its answer. It makes no network or model call. Save the answer before consulting the [practice results](results/practice.md). [Tell me what happened](https://github.com/zrack/zrack/issues/2).
