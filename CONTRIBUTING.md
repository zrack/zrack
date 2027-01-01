# Try a case independently

[Field manual](README.md#engineering-field-manual) · [Lab](lab/README.md) · [Report a result](https://github.com/zrack/zrack/issues/new?template=reproduction.yml)

[Join the open reproduction request](https://github.com/zrack/zrack/issues/2) or use the form above. I’d like to hear where your result first differs from mine. A matching run helps too. Pick a case you have not seen before, write down what you expect and try it without reading the answer.

- **Engineer:** run the [reservation example](lab/README.md#reservation-replay) and check who holds the seat.
- **Architect:** trace two arrows in [PR 16](cases/imports.md) to the source.
- **Researcher** · [Grade an unseen response](lab/challenges/README.md) and [compare judgments](lab/challenges/report.md).
- **Reviewer:** try the [prompt trial](lab/README.md#prompt-trial) in a fresh session. Keep the key separate.

Include the revision, environment, public or fictional input, command, expected and actual observations, and the first discrepancy. Distinguish a replay from reading a saved report. Say whether you needed help. Keep private records, real names of participants, secrets and sensitive logs out of public issues. Report security problems through the affected project’s private reporting channel.

## First visit test

Start on [the signed-out profile](https://github.com/zrack). Find a prompt you could use, explain one experiment and name a conclusion it cannot support. Now start at a project README and find the related method. Report the first wrong turn, where you gave up or the path that worked. No identifying information is needed.

## Suggest a change

Use a small pull request with one example, the problem it solves and a counterexample. Link the source revision for observed results. Mark simulations and unrun plans. Keep project instructions in their owning repository. Review the [reuse terms](RIGHTS.md) before contributing.

Run `python3 scripts/check.py` at the root. It checks Markdown destinations, heading anchors, example coverage and the current evaluation inputs. The scheduled workflow adds `--external` for public URLs. It treats rate limits and blocked automated access as warnings. Check those pages manually before calling them broken.

## Publish a follow-up

Add a numbered case in [the series](cases/README.md) for a change with a public source. Show the original problem, what passed, what the old checks missed, the smallest failing example, the repair, the decision and the next observation. Distinguish a fresh run from a source report. For an outside submission, preserve disagreements in [the results register](lab/challenges/report.md). Update [the investigation](lab/investigations.md) when the decision changes.

Prepend a dated entry to [UPDATES.md](UPDATES.md), using a root-relative file path without a leading slash. Run `python3 scripts/updates.py` to refresh the three profile entries and `python3 scripts/check.py` to check the result. Keep prior entries intact. The scheduled workflow also runs the three replays and compares their output to [the recorded output](lab/results/replay.txt).
