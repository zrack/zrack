# A zero and a deletion look alike

Engineering case 02 · December 31, 2026 · [Series](README.md) · [Compare a run](https://github.com/zrack/zrack/issues/new?template=reproduction.yml)

Suppose a data feed publishes a count of zero for Tuesday. Now suppose it withdraws Tuesday’s count. Either way the display can show zero. In which case do you have a valid observation? What happens if a correction for Monday arrives next?

## What an outside reader found

In [GEX Terminal issue 35](https://github.com/zrack/gex-terminal/issues/35), a reader reported an offline reproduction while reviewing revision `c7f0c0b`. The report covered a multiplier, the products included in a subscription and the handling of open interest. The reader offered a small example for the multiplier. The evidence here for deletion comes from the project’s own tests.

The adapter kept a quantity and a publication time. It discarded the action and the session the quantity described. A late publication could outrank newer information. An ordinary quantity test would never ask what a withdrawal meant.

## The check that changed the implementation

The [verification record](https://github.com/zrack/gex-terminal/blob/52dd4fd38b774f88a4943e0b587e53de13c3d5f5/docs/work-packets/GEX-DATABENTO-035.md) describes 15 tests run on the old code. Across all three problems they produced 31 failed subcases and four errors. [PR 36](https://github.com/zrack/gex-terminal/pull/36) preserved the reference session and the action. The merged suite passed 603 tests.

| Input | State to preserve |
|---|---|
| Tuesday reports zero | A valid observation of zero |
| Tuesday withdraws the observation | An invalidated value with the withdrawal recorded |
| Monday’s correction arrives later | Tuesday’s withdrawal still governs the current state |

**Decision.** Order these records by reference session first and publication time within the session. Keep the withdrawal so an older record cannot bring the deleted observation back. Check that independent trade volume survives the change.

## What remains open

The project ran offline fixtures. The issue reporter’s original environment and a credentialed provider session were outside this replay. There is no claim here about live behavior or another team adopting the software.

[Compare the evidence](../lab/challenges/report.md) · [Design a sequence test](../prompts/experiment-design.md)
