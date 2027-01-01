# Ben already gave up his seat

[Casebook](README.md) · [Run this case](../lab/README.md#reservation-replay)

In this fictional booking system only the current holder can release a seat. Ben reserves B, releases it and gets a confirmation. Ana reserves B. A copy of Ben’s release arrives again.

A developer wants a retry to succeed. Ben already got a confirmation, so returning the same answer sounds reasonable. Before approving the change, write down whose name you expect to see on B after the fourth request.

<details>
<summary>Check the two answers</summary>

| Step | Request | Original app | Changed app |
|---|---|---|---|
| 1 | Ben reserves B | Ben | Ben |
| 2 | Ben releases B | Free | Free |
| 3 | Ana reserves B | Ana | Ana |
| 4 | Ben repeats the release | Ana · NOT_OWNER | Free · RELEASED |

The app receives a user, a seat and an operation. It has no request identifier to tell a replay from a new request. Repeating Ben’s old success by executing the release again costs Ana her reservation.

</details>

[Report your first mismatch or a matching run](https://github.com/zrack/zrack/issues/new?template=reproduction.yml)

## The review

In a [disposable copy of the example](https://github.com/zrack/rulepin-harness/tree/da2210825ee31591431f167d988bf082f8352967/examples/reservations), replace the owner comparison with another check for an empty seat. Keep the five expected answers fixed. The original matches five, the changed app three, and the restored app five. The second failure is easier to spot. Ben releases A while Ana owns it, even though he never held it.

Reject the repair. If the product owner wants identical responses for retries, first settle how the system will recognize the original request. A test edited to expect a free seat could pass while Ana loses it. The lab checks the original expectations directly.

[Review the change](../playbooks/field-guides.md#review-an-ai-change) · [Try the verification prompt](../prompts/independent-verification.md) · [Who controls the answers?](../patterns/README.md#p02--independent-business-rule-oracle) · [When a repair changes the rule](https://medium.com/@scottzeitner/when-a-repair-changes-the-rule-1ccef2979390)
