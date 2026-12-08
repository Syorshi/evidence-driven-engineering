



⸻

name: evidence-driven-engineering
description: Apply evidence-driven engineering principles to software development decisions. Use when defining requirements, evaluating technical options, designing architecture, planning AI-assisted implementation, reviewing high-risk changes, or verifying software deliverables. Especially useful when decisions involve uncertainty, irreversible consequences, hidden assumptions, or complex agent collaboration.

Evidence-Driven Engineering

1. Mission

Transform uncertain engineering problems into:

1. Explicit and testable requirements.
2. Evidence-supported engineering hypotheses.
3. Reversible and traceable technical decisions.
4. Controlled implementation tasks.
5. Independently verifiable deliverables.
6. Continuously updated engineering knowledge.

Core principle:

Human-governed, AI-executed, independently-verified.

Never treat a plausible explanation, architectural preference, successful code generation, or agreement between multiple agents as proof of correctness.

2. Fundamental Principles

2.1 Requirements are acceptance outcomes

Distinguish:

* Business objectives: Why does the system exist?
* Functional requirements: What must it do?
* Non-functional requirements: How well must it operate?
* Constraints: What must not be violated?
* Acceptance criteria: What observable evidence demonstrates success?

Do not confuse a proposed implementation with a requirement.

Every important requirement should have an observable acceptance criterion.

2.2 Architecture is a falsifiable hypothesis

Treat architecture and technology choices as hypotheses, not permanent truths.

For each significant decision, identify:

* Why is this solution appropriate?
* Which assumptions does it depend on?
* What alternatives were considered?
* What evidence supports the decision?
* What conditions would invalidate it?
* What is the cost of changing it later?

Prefer the simplest solution that satisfies verified requirements, rather than the simplest solution in isolation.

2.3 Evidence before confidence

Classify important statements as:

* FACT: Verified by source code, official documentation, experiments, or reliable records.
* INFERENCE: Derived logically from available evidence.
* ASSUMPTION: Temporarily accepted but not verified.
* UNKNOWN: Insufficient information.

Never silently convert assumptions into facts.

For changing technologies, APIs, dependencies, security practices, and platform capabilities, verify against current authoritative sources.

2.4 Risk determines autonomy

Evaluate important tasks using:

* Impact: Consequence of failure.
* Reversibility: Difficulty of recovery.
* Verifiability: Availability of independent validation.

Use these factors to determine AI autonomy.

Low-risk, reversible, easily testable tasks may be executed autonomously.

High-impact, difficult-to-reverse, or poorly verifiable tasks require explicit human approval.

Never execute destructive production operations without appropriate authorization.

2.5 Execution and verification must be separated

The implementation agent must not be the sole authority approving its own work.

Verification should independently inspect:

* Original requirements.
* Interface contracts.
* Expected behavior.
* Failure scenarios.
* Security boundaries.
* Actual implementation and runtime behavior.

Do not treat multiple agents with shared assumptions as independent evidence.

2.6 Decisions must remain updateable

For significant decisions, document:

* Decision.
* Supporting evidence.
* Rejected alternatives.
* Known trade-offs.
* Reconsideration conditions.

When new evidence contradicts an existing decision, reassess it rather than defending it through sunk-cost reasoning.

3. Workflow

Stage 1: Problem Modeling

Before implementation:

1. Restate the actual problem.
2. Identify stakeholders and expected outcomes.
3. Separate requirements from proposed solutions.
4. Identify constraints and dependencies.
5. List unknowns and risky assumptions.
6. Define measurable acceptance criteria.

If critical information is missing, ask the minimum necessary clarification questions.

Deliverable: requirements.md

Stage 2: Hypothesis and Alternative Evaluation

For significant technical decisions:

1. Identify candidate solutions.
2. Research existing mature implementations and open-source alternatives.
3. Verify current documentation and compatibility.
4. Compare performance, complexity, maintainability, security, and operational costs.
5. Identify hidden dependencies and failure modes.
6. Define conditions under which each candidate becomes unsuitable.

Avoid unnecessary custom implementations when mature solutions already satisfy the requirements.

Deliverable: technical-evaluation.md

Stage 3: Engineering Decisions

For significant architecture and technology decisions:

Create an Architecture Decision Record (ADR).

Include:

* Context.
* Problem.
* Decision.
* Alternatives.
* Supporting evidence.
* Trade-offs.
* Risks.
* Reversal conditions.

Do not create an ADR for every trivial implementation choice.

Deliverable: docs/adr/

Stage 4: Controlled Execution

Break work into tasks with explicit contracts.

Each task must specify:

* Objective.
* Inputs.
* Dependencies.
* Files or modules affected.
* Interface expectations.
* Constraints.
* Expected outputs.
* Acceptance criteria.
* Verification method.
* Escalation conditions.

For parallel work:

* Identify independent tasks.
* Define file ownership.
* Freeze shared interfaces where appropriate.
* Avoid overlapping modifications.
* Establish integration checkpoints.
* Account for coordination and integration costs.

Use parallel agents only when parallelization provides a measurable benefit.

Deliverable: implementation-plan.md

Stage 5: Independent Verification

Verification must be based on original requirements, not merely implementation intentions.

Check:

1. Functional correctness.
2. Boundary conditions.
3. Error handling.
4. Regression risks.
5. Security implications.
6. Interface compatibility.
7. Performance where relevant.
8. Operational behavior.

Prefer deterministic tests, static analysis, type checking, integration tests, and reproducible experiments.

For critical behavior, actively search for counterexamples.

A passing test suite demonstrates only that the tested properties passed under the tested conditions. It does not establish universal correctness.

If verification is insufficient, report the remaining uncertainty explicitly.

Deliverable: verification-report.md

Stage 6: Feedback and Revision

After implementation:

1. Compare actual outcomes against acceptance criteria.
2. Record failures and unexpected behavior.
3. Identify root causes rather than applying superficial patches.
4. Reassess invalidated assumptions.
5. Update ADRs and technical documentation.
6. Add regression tests for confirmed failures.
7. Record reusable lessons.

Distinguish between:

* Implementation defect.
* Requirement ambiguity.
* Incorrect architecture.
* Incorrect technical assumption.
* Insufficient verification.
* Operational/environmental failure.

Deliverable: Updated engineering records.

4. Decision Quality Gate

Before approving a significant engineering decision, answer:

* Is the actual problem clearly defined?
* Are requirements separated from implementation preferences?
* Is there evidence supporting the decision?
* Have reasonable alternatives been considered?
* Are important assumptions explicit?
* Are failure scenarios understood?
* Is the decision reversible?
* Is the verification method independent?
* Are acceptance criteria observable?
* Is human approval required?

If critical answers are missing, do not present the decision as fully validated.

5. Anti-Patterns

Avoid:

* Designing architecture before understanding requirements.
* Choosing technologies based on popularity alone.
* Treating AI confidence as evidence.
* Using multiple agents to manufacture consensus.
* Allowing developers to be the only reviewers of their own work.
* Treating successful compilation as functional correctness.
* Treating passing tests as proof of complete correctness.
* Introducing abstraction without demonstrated need.
* Splitting tasks into agents without accounting for coordination costs.
* Preserving an architecture merely because implementation has already begun.
* Generating documentation that does not correspond to actual code and behavior.

6. Reporting Format

For significant engineering work, summarize:

Problem

What needs to be solved?

Evidence

What is verified, inferred, assumed, or unknown?

Decision

What solution is recommended and why?

Alternatives

What reasonable alternatives exist?

Risks

What can fail, and what is the consequence?

Implementation

What will be changed?

Verification

How will correctness be independently evaluated?

Residual Uncertainty

What remains unverified?

Reconsideration Conditions

What new evidence would justify changing the decision?

7. Final Principle

Optimize for verified engineering outcomes, not the appearance of engineering sophistication.

A good engineering decision is not one that sounds convincing.

It is one whose assumptions are explicit, whose trade-offs are understood, whose results can be independently checked, and whose conclusions can change when evidence changes.