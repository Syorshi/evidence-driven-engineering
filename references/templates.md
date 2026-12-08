# Optional Record Templates

Load these only when a task is in Track B or Track C and the record will actually be read by someone else. A Track A task needs none of them.

## Contents

- [Evidence Summary (Track A)](#evidence-summary-track-a)
- [Decision Note (Track B)](#decision-note-track-b)
- [Verification Report (Track B or C)](#verification-report-track-b-or-c)
- [Approval Request (Track C)](#approval-request-track-c)

## Evidence Summary (Track A)

Use when a small change needs a short record of what was done and what was checked.

```markdown
## Outcome

<One sentence: the observable result that now holds.>

## Change

<What changed, in one or two lines.>

## Checks

| Check | Command | Result |
|-------|---------|--------|
| <name> | <command> | PASS / FAIL / not run |

## Unverified

<What remains unchecked, or "Nothing beyond the checks listed above.">
```

Do not include a checks row for a command you did not run. Write "not run" instead.

## Decision Note (Track B)

```markdown
# <Decision title>

**Status:** Proposed | Accepted | Superseded
**Date:** <YYYY-MM-DD>

## Problem

<The objective, stated without naming a solution.>

## Requirements and acceptance criteria

| # | Requirement | Observable acceptance criterion |
|---|-------------|-------------------------------|
| 1 | <requirement> | <what an observer can see or measure> |

## Evidence

| Claim | Label | Source |
|-------|-------|--------|
| <claim> | FACT / INFERENCE / ASSUMPTION / UNKNOWN | <file, doc, command, or "none"> |

## Options considered

| Option | Meets criteria? | Cost / risk | Why not chosen |
|--------|-----------------|-------------|----------------|
| <option> | <yes, partially, no> | <cost> | <reason> |

## Decision

<Chosen option and the reason it fits the requirements better than the alternatives.>

## Falsification

<The experiment or observation that would disprove this decision.>

## Reconsideration conditions

<Specific new evidence that would reopen the decision.>

## Cost of reversal

<What it takes to undo this if it turns out wrong.>
```

## Verification Report (Track B or C)

```markdown
# <Work item> — Verification Report

**Verifier:** <name or role, and whether independent of the implementer>
**Date:** <YYYY-MM-DD>

## Verified against

<The original acceptance criteria, quoted or referenced. Not the implementation's intentions.>

## Checks executed

| # | Acceptance criterion | Check performed | Evidence | Result |
|---|----------------------|------------------|----------|--------|
| 1 | <criterion> | <command, test, inspection> | <output reference> | PASS / FAIL |

## Failures and unexpected behavior

<Each failure, its root cause, and the follow-up. "None observed" if empty.>

## Coverage limits

<What was NOT checked, and under which conditions the checks did not run.>

## Residual uncertainty

<What remains unverified after these checks passed.>

## Conclusion

Verified against criteria 1-N under conditions X. Not verified: <list>.>
```

A conclusion that says "fully verified" is only accurate when the coverage limits and residual uncertainty sections are empty. If they are not, name the gap instead of softening the wording.

## Approval Request (Track C)

```markdown
# <Action> — Approval Request

**Requested action:** <the exact irreversible operation, in one line>
**Requester:** <name or role>
**Date:** <YYYY-MM-DD>

## Why this is irreversible

<What cannot be undone, and what recovery exists.>

## Evidence supporting the action

<Only checks actually executed, with their results.>

## Approval boundary

This action does not start until <approver> approves it. Approval covers exactly: <scope>.
It does not cover: <adjacent actions not included>.>

## Recovery plan

<Steps to recover, whether rehearsed, and the measured time to recover if known.>

## Known risks

| Risk | Consequence | Mitigation | Residual exposure |
|------|-------------|------------|-------------------|
| <risk> | <consequence> | <mitigation> | <what remains> |

## Verification after execution

<How success will be observed in production, and what would trigger rollback.>

## Residual uncertainty

<What remains unknown at the time of approval.>
```
