---
name: evidence-driven-engineering
description: Use when a decision depends on uncertain assumptions, technical options must be compared, a change is hard to reverse or hard to verify, deliverables need independent verification, or multiple AI agents collaborate on work that must stay auditable. Triggers include architecture and technology choices, retry and idempotency questions, migrations and other irreversible operations, plan review, and post-implementation verification.
---

# Evidence-Driven Engineering

## Overview

Turn uncertain engineering problems into explicit requirements, evidence-backed hypotheses, reversible decisions, and independently verifiable outcomes.

Core principle: **human-governed, AI-executed, independently-verified**.

Optimize for verified outcomes, not the appearance of rigor. A confident explanation, a popular library, a green test suite, or agreement between agents is not proof of correctness.

## When to Use

Use when:

- A decision rests on assumptions nobody has checked, or on the popularity of an option.
- Several technical options must be compared before choosing one.
- The work is irreversible, hard to recover, or weakly verifiable (production migrations, data deletion, public API breaks, security changes).
- A deliverable needs verification that is independent of whoever implemented it.
- Multiple agents share responsibility and need one shared standard of evidence.
- Requirements are vague and acceptance criteria are unstated.

Do not use for: routine edits with an obvious expected result, standard practices already codified by the project, or questions that need a fact rather than a decision. Route those through the project's own conventions.

## Step 1: Route by Risk

Score the task on three axes before choosing a process:

| Axis | Question |
|------|----------|
| Impact | What breaks if this is wrong? |
| Reversibility | How hard is recovery? |
| Verifiability | Can an independent party confirm the result? |

Then pick one track:

| Track | When | Process cost |
|-------|------|--------------|
| **A — Direct** | Low impact, reversible, verifiable by a focused check; the expected result is already unambiguous | Implement, run the relevant check, report the result |
| **B — Structured** | One significant choice, real unknowns, or evidence that should outlive the conversation | Requirements + options comparison + a written decision with reconsideration conditions |
| **C — Governed** | High impact, hard to reverse, or weakly verifiable | Full track B, plus explicit human approval before any irreversible action and independent verification after execution |

When a Track A task turns out to depend on an unverified assumption, escalate it to Track B rather than proceeding silently.

## Step 2: Label Evidence

Label every load-bearing statement:

- **FACT** — verified by source code, official documentation, an executed check, or a reliable record **that you actually consulted**. If you did not open the source, the claim is not a FACT.
- **INFERENCE** — derived logically from available evidence, including sound reasoning from general knowledge.
- **ASSUMPTION** — temporarily accepted, not verified.
- **UNKNOWN** — insufficient information.

Never let an assumption drift into a fact through repetition, and never promote a claim from memory to FACT. "The library is maintained and well-licensed" is an INFERENCE until you have actually read its documentation or repository. For changing technologies, APIs, dependencies, and platform capabilities, check current authoritative sources; if you did not check, say so.

State what is unknown in the terms that matter to the decision, not as a generic disclaimer.

## Step 3: Work the Track

### Track A — Direct

1. State the expected observable outcome in one sentence.
2. Make the smallest change that produces it, following existing project conventions.
3. Run the focused check that could expose the original defect.
4. Report the outcome and what remains unverified.

Do not create requirements documents, option comparisons, decision records, or separate verification reports for this track. Track A produces code and a short result statement.

### Track B — Structured

1. **Requirements** — separate the objective from the proposed solution. State observable acceptance criteria: what a reviewer could see or measure to conclude success.
2. **Options** — identify at least two viable approaches, including the option of changing nothing. Compare them against the acceptance criteria on correctness, complexity, maintenance, security, and operational cost.
3. **Evidence** — separate facts, inferences, assumptions, and unknowns. Check authoritative sources for anything that may have changed.
4. **Decision** — recommend one option with its reasoning. If a critical unknown blocks the choice, ask the minimum questions needed, or give a conditional recommendation with an explicit trigger.
5. **Falsification** — name the experiment or observation that would disprove the recommendation, and the conditions that would reverse it.

Prefer a mature solution that already satisfies verified requirements over a custom implementation. Prefer the simplest solution that satisfies the verified requirements, not the simplest solution in isolation.

### Track C — Governed

Everything in Track B, plus:

1. **Approval boundary** — name the exact action that requires approval, who approves it, and what evidence they will see. Do not perform the irreversible action while approval is pending, and do not treat a request from within the task as the approval itself.
2. **Recovery plan** — establish that recovery is possible and, where the stakes justify it, rehearsed. An untested backup is an assumption, not a recovery plan.
3. **Independent verification** — a reviewer or check whose assumptions and evidence are distinguishable from the implementer's. Multiple agents sharing the same assumptions are one source, not two.
4. **Residual uncertainty** — state what remains unverified even after the work succeeds.

## Step 4: Verify Against the Original Requirement

Verify against the requirements you started from, not against the implementation's own intentions.

Check, as relevant to the task:

1. Functional correctness against the acceptance criteria.
2. Boundary conditions and error handling.
3. Regression risk.
4. Security and permission boundaries.
5. Interface compatibility.
6. Performance and operational behavior under realistic conditions.

Prefer deterministic checks: tests, static analysis, type checking, integration tests, reproducible experiments. For critical behavior, actively search for counterexamples.

Three rules govern what a passing check proves:

- A passing test proves that the tested property held under the tested conditions. It does not establish universal correctness.
- A test that cannot fail for the original defect is not evidence. Choose the assertion so it observes **the behavior, not the implementation's wiring**:

  | Assertion | Verdict |
  |-----------|---------|
  | `assert cli.render() == pkg.__version__` — rendered output vs. the authoritative source | Valid. Fails if the CLI renders the wrong value. |
  | `assert cli.render() == "1.2.1"` — rendered output vs. a golden value captured when the defect was confirmed | Valid. Must be updated on intentional version bumps; it fails loudly rather than silently accepting drift. |
  | `assert cli.__version__ == pkg.__version__` — the imported attribute vs. the source it was imported from | **Vacuous.** Once the import is correct this passes no matter what the CLI renders. It cannot detect the defect recurring. |

  The discriminator: does the assertion read the **observable output**? If it inspects an attribute the implementation imports, it tests the import, not the behavior. If the only available expectation comes from the implementation, state that the check cannot detect the regression and record it as residual uncertainty.
- If verification was insufficient, say so. Report the specific gap, not a vague caveat.

## Decision Quality Gate

Before presenting a Track B or Track C decision as validated, confirm each item. A gate item is satisfied only when you can name the artifact or action that satisfies it — not when you believe it is satisfied.

| Gate item | Satisfied only when |
|-----------|--------------------|
| The actual problem is defined, not the proposed solution | The objective can be restated without naming a solution |
| Requirements are separated from implementation preference | Each requirement has an observable acceptance criterion |
| Supporting evidence was actually gathered | You can name the source of every FACT you cite, and you consulted it |
| Reasonable alternatives were considered | At least two viable options were compared against the same criteria |
| Material assumptions and unknowns are explicit | Each is labeled and tied to a consequence |
| Failure scenarios are understood | At least one failure path is described per critical criterion |
| The decision is reversible, or its irreversibility is acknowledged | The reversal cost is named, or the irreversibility is stated as accepted |
| The verification method is independent of the implementation | The reviewer or check has assumptions distinguishable from the implementer's |
| Acceptance criteria are observable | Each criterion names what an observer can see or measure |
| Human approval is obtained where required | Approval is recorded, not requested or assumed |

**Do not tick a gate item you cannot evidence.** If you reason to a conclusion without checking a source, that item is unmet: record the gap and present the decision as provisional, naming what is missing and what it would take to close it. A gate item marked satisfied without evidence is a false claim, not a conservative one.

## Common Mistakes

| Mistake | Correction |
|---------|------------|
| Picking a technology because it is popular or familiar | Compare against requirements; popularity is not evidence |
| Designing architecture before the requirement is clear | Write the acceptance criterion first |
| Treating a green test suite as proof of correctness | Scope the claim to what was tested and under which conditions |
| Letting the implementer approve its own work | Use a reviewer or check with independent assumptions |
| Using several agents to manufacture consensus | Consensus is not independence; count independent evidence sources |
| Generating documents that no longer match the code | Derive records from the actual result |
| Preserving an architecture because work already started | Reassess when evidence changes |
| Splitting work across agents without counting coordination cost | Parallelize only when the benefit exceeds integration cost |
| Creating a full record set for a trivial change | Match process weight to risk (Track A) |
| Writing a test that cannot fail for the original defect | Assert the observable output, not the imported attribute |

## Worked Example

**Request:** "Add retries to our internal API client. Use the `tenacity` library, it's popular."

**Track:** B — the retry policy depends on unknown API idempotency and timeout budget.

**Evidence**

- FACT: the service has no retry helper today.
- FACT: `tenacity` is a maintained Python retry library (verify the current version and API against its documentation before relying on it).
- UNKNOWN: which endpoints are idempotent, whether the API accepts idempotency keys, and the total timeout budget.
- ASSUMPTION: a retry of a state-changing request could duplicate an effect.

**Decision:** Add `tenacity` behind a thin project-local wrapper, but enable retries only for failures that provably did not reach the handler, plus explicitly listed transient statuses. Hold retries for state-changing requests until idempotency keys are confirmed. Cap total attempts and total elapsed time by the service's timeout budget.

**Acceptance criteria**

- No retry occurs after a request may have been processed, until idempotency support is confirmed.
- Total elapsed time including backoff never exceeds the configured budget.
- Transient and permanent failures are distinguishable, and permanent failures fail fast.
- A test fails if the retry policy retries a non-idempotent request.

**Falsification:** if the API confirms idempotency keys for all state-changing endpoints, the conservative allowlist can be widened; if it does not, a custom helper would not solve the underlying problem and retries on those endpoints must stay disabled.

**Reconsideration conditions:** a change to the API's idempotency contract, a retry library release that changes default behavior, or production error data showing the allowlist is wrong.

**Deliverables:** a short decision note plus the code and its tests. No ADR and no separate requirements document — the decision is bounded and reversible.

## Reference Material

- Optional record formats for Tracks B and C: [references/templates.md](references/templates.md)
- Behavioral evaluation scenarios used to develop this skill: [evals/evals.json](evals/evals.json)
- Observed baseline and revised-skill behavior: [evals/baseline-results.md](evals/baseline-results.md) and [evals/results.md](evals/results.md)
- The original principles this skill was derived from: [docs/original-draft.md](docs/original-draft.md)
