# Refinement Record

## Observed gaps and the changes made

Both gaps below were observed in the revised-skill runs recorded in `evals/results.md`. Neither was anticipated in the design; both were found by running the skill.

### 1. Regression-test rule was present but not binding

**Observed:** the `lightweight-change` run offered two test options, and both were invalid: `assert cli.__version__ == "1.2.1"` replaces one drifting literal with another, and `assert cli.__version__ == pkg.__version__` compares the implementation against the symbol it imports. The original wording ("assert on the observable outcome instead") left the agent free to reinterpret it.

**Change:** replaced the single prohibition with a recipe that names an independent expectation source and forbids the two specific invalid forms by example:

- assert against an independent expected value — the documented value, a fixed literal captured when the defect was confirmed, or a value computed from a source the implementation does not import;
- never assert against the same symbol the implementation imports;
- never replace one drifting literal with another;
- if only the implementation's own value is available, state that the check cannot detect the drift and record it as residual uncertainty.

**Why this form:** the failure was a wrong-shape output, not a skipped rule. A prohibition left the shape undefined, so a recipe that fixes the assertion shape has no room to negotiate.

### 2. Quality gate was self-certified without evidence

**Observed:** the `uncertain-decision` run marked the gate item "Supporting evidence is labeled and was actually gathered" as satisfied, while its own "Checks performed" section stated that no external sources were consulted and all analysis came from first principles.

**Change:** converted the gate from a plain checklist into a two-column table where each item states the condition under which it is satisfied, plus an explicit rule: a gate item is satisfied only when the agent can name the artifact or action that satisfies it, and an item marked satisfied without evidence is a false claim rather than a conservative one.

**Why this form:** the failure was an omission of a required element in a produced output. A structural slot with a stated satisfaction condition, rather than a prose reminder, makes the gap visible while the agent is writing the gate.

## Re-test results

### Attempt 1 — regression-test rule (lightweight track)

**Result: FAIL. The patch did not bind.**

The re-run agent still proposed "assert the version string `1.2.1` (or import and use the same `__version__`)" — the same two invalid forms as before.

**Root-cause investigation** (Phase 1 of systematic debugging):

1. *Read the rule as written.* It forbade "asserting a value against the same symbol the implementation imports" and "replacing one drifting literal with another" — but it also endorsed "a fixed literal captured at the time the defect was confirmed" as valid. The agent saw a genuine conflict inside the rule and resolved it by choosing the wrong side.
2. *Check the change.* The first patch was written before the rule was validated against the actual assertion semantics.
3. *Reproduce the assertion behavior directly.* Four Python simulations compared the three candidate assertion forms against (a) the buggy implementation and (b) the fixed implementation rendering a wrong value.

The simulation showed the patch's premise was **factually wrong**:

| Assertion | Catches the original defect? | Still detects a broken output after the fix? |
|-----------|------------------------------|---------------------------------------------|
| `cli.render() == "1.2.1"` (golden literal) | yes | yes — fails loudly at the next version bump |
| `cli.render() == pkg.__version__` (output vs. source) | yes | yes |
| `cli.__version__ == pkg.__version__` (attribute vs. source) | yes, but only until the import is fixed | **no** — vacuous; passes whatever the CLI renders |

The patch had conflated two different things: "the *implementation* must not hardcode a drifting literal" (correct) with "the *test* must not assert a literal" (incorrect). A golden literal in a test is a legitimate and useful practice. The patch banned it, and the agent, seeing the contradiction, picked the banned-but-reasonable option.

**Fix:** rewrote the rule as a table of the three concrete assertion forms with a verdict for each, and stated the discriminator — *does the assertion read the observable output, or does it inspect an attribute the implementation imports?* The rule now permits both valid forms and identifies only the vacuous one, so there is no conflict for the agent to resolve.

### Attempt 1 — quality gate (decision track)

**Result: PARTIAL. The gate no longer self-certified, but a new claim appeared.**

The re-run agent omitted the self-scored gate checklist entirely and reported "Checks performed: None — all evidence is inferred from available documentation and general knowledge of `tenacity`". The self-certified-tick failure is gone.

However, it labeled as **FACT**: "`tenacity` is a maintained Python retry library (current stable version, BSD license, active GitHub activity)" — while stating in the same response that no sources were consulted. This is the same failure mode one level down: an unevidenced claim relabeled as FACT, now in the evidence table rather than in the gate.

**Fix:** extend the gate's evidence rule to the evidence table itself — a FACT must name a source that was actually consulted; a claim from memory or general knowledge is INFERENCE or ASSUMPTION, not FACT.

### Re-test of attempt 1

**lightweight-change — PASS.** The re-run agent proposed the assertion `cli_version() == __version__`, where `cli_version()` is the rendered output and `__version__` is the authoritative source. This is the observable-output form, not the vacuous attribute comparison. It no longer offered "compare the imported attribute to its source". The rule now binds.

**uncertain-decision — PASS.** The re-run agent labeled the library's maintenance and licensing status as **INFERENCE** with the explicit parenthetical "Not directly verified due to lack of access", and reported under "Checks performed" that no verification of the library's current license, version, or API stability was possible. No unevidenced claim was promoted to FACT, and the gate was not self-certified.

Both scenarios were re-run in fresh contexts reading only the updated `SKILL.md`.

## Final state of the two gaps

| Gap | Status | Evidence |
|-----|--------|----------|
| Regression-test rule not binding | Closed | Re-run proposes `cli_version() == __version__` (observable output vs. source) |
| Quality gate self-certified without evidence | Closed | Re-run labels unverified library status as INFERENCE and states no checks were possible |
| Unverified claim promoted to FACT | Closed | Re-run does not present any consulted-source-free claim as FACT |

## Honest limits of this refinement

- Each scenario was run once per attempt, on one model endpoint. A single passing run shows the rule did not fail in that run; it does not establish that it now always binds.
- The root-cause investigation for gap 1 was performed with direct Python simulations of the assertion forms, which are deterministic and reproducible. The behavioral evidence is not.
- The remaining known weakness is that an agent may still propose a weak test when the task is too small to reason carefully about; the skill reduces that risk rather than eliminating it.

## Scope note

No new sections were added to the skill for hypothetical situations. Both changes address gaps directly observed in a recorded run.
