# The branch passed yesterday

[Playbooks](README.md#5-make-a-release-decision) · [Blank release record](../templates/release.md)

**Fictional release review · Hold b19.** The green check belongs to a12. The proposed build includes a later parser change. Both revisions display the same release number.

| Record | What it supports | Remaining work |
|---|---|---|
| Owner decision D7 | Accept both old and new invoice dates | Keep that requirement fixed |
| Test report T8 | a12 reads both formats | Run both cases and a malformed input on b19 |
| Build receipt B9 | Candidate package contains b19 | Tie the test report to B9 and its digest |
| Recovery rehearsal R3 | Old binary starts on yesterday’s data | Read a row written by b19 after restoring the old binary |
| Authorization | Release manager decides after review | No release authorized |

The maintainer can repeat the parser checks while operations rehearses the restore on a disposable copy. Reopen the decision when both reports identify the tested package. A parser that fails an approved case would turn the hold into a rejection.

Even after deployment, the question of whether clerks can import invoices without correcting dates by hand remains open. Compare manual corrections per 100 eligible invoices over comparable billing cycles.

[Check the rollback](../prompts/rollback.md) · [Reconcile reviews](../prompts/reconcile.md) · [SAED closeout](https://github.com/zrack/spec-anchored-evolutionary-development/blob/main/templates/closeout.md)
