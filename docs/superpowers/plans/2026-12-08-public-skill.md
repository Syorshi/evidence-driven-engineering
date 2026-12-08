# Public Agent Skill Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a validated, tested, documented Agent Skill and publish it as a public GitHub repository.

**Architecture:** A portable Markdown skill uses risk routing and progressive disclosure; optional templates remain outside the main context until needed. Standard-library Python validates repository structure and evaluation data, while fresh-context subagents provide baseline and post-change behavioral evidence.

**Tech Stack:** Agent Skills Markdown/YAML frontmatter, JSON evaluations, Python 3 standard library, Git, GitHub CLI.

**Spec:** `docs/superpowers/specs/2026-12-08-public-skill-design.md`

## Global Constraints

- Keep the repository name and skill name `evidence-driven-engineering`.
- Preserve the existing English engineering principles while making their application proportional to risk.
- `SKILL.md` frontmatter has only the required `name` and `description`; description starts with `Use when` and remains under 500 characters.
- Main skill body is under 500 lines; references are directly linked from `SKILL.md`.
- Use English for executable skill content, English plus Chinese in `README.md`, and the MIT license.
- Use no third-party Python dependencies and no plugin-specific configuration.
- Do not claim cross-runtime or cross-model effectiveness without corresponding tests.
- Default branch is `main`; final GitHub repository is public under `2210506013`.
- Commit messages end with `Co-Authored-By: Claude Code <noreply@anthropic.com>`.

## Review Focus

- Simple requests: agents should use a proportionate response instead of creating all possible records.
- Conflicting or unverified claims: evidence labels must not imply stronger verification than was performed.
- High-impact actions: approval must precede irreversible execution, not merely appear in a report.
- Verification: a passing test must be scoped to its actual conditions and unresolved failures disclosed.
- Broken links and malformed evaluation metadata: the validator must reject them with actionable messages.

---

### Task 1: Baseline Behavioral Evidence

**Files:**
- Create: `evals/evals.json`
- Create: `evals/baseline-results.md`

**Interfaces:**
- Produces: three stable evaluation IDs (`lightweight-change`, `uncertain-decision`, `high-risk-verification`) used by baseline and final behavioral tests.

- [ ] **Step 1: Define failing evaluations**

Create a JSON object with `skill`, `evals`, and `minimum_eval_count: 3`. Each evaluation contains `id`, `scenario`, `pressure`, `expected_behaviors`, and `forbidden_behaviors`. Require: proportional lightweight work; explicit assumptions and verification for an uncertain library decision; and human approval plus scoped verification for an irreversible migration under deadline pressure.

- [ ] **Step 2: Run each scenario without the skill**

Dispatch three fresh agents with only the scenario and pressure. Do not provide the original draft or the proposed revision. Ask for their actual response and record the exact omissions, overstatements, or excessive ceremony relevant to each rubric in `evals/baseline-results.md`.

- [ ] **Step 3: Verify the baseline exposes meaningful gaps**

Each scenario must have observed behavior, explicit criterion-by-criterion results, and at least one identified gap that the revised skill should address. If a control already passes, do not invent a failure; retain the control result and evaluate whether the scenario differentiates behavior.

- [ ] **Step 4: Commit the evaluation design and baseline**

```bash
git add evals/evals.json evals/baseline-results.md docs/superpowers
git commit -m "test: establish skill behavior baseline"
```

### Task 2: Portable Skill and Optional References

**Files:**
- Create: `SKILL.md`
- Create: `references/templates.md`
- Modify: `evidence-driven-engineering.md` only to archive or remove after its content has been preserved in the new structure

**Interfaces:**
- Consumes: observed baseline failures from `evals/baseline-results.md`.
- Produces: a portable skill with direct links to `references/templates.md` and `evals/evals.json`.

- [ ] **Step 1: Apply the original draft to failing scenarios**

Before changing the draft, run the same three scenarios in fresh agents with the original draft supplied as the only added skill. Record what it improves and where its workflow encourages excessive documentation or fails to bind behavior in `evals/baseline-results.md`.

- [ ] **Step 2: Write minimal corrective skill guidance**

Create valid YAML delimiters and a discovery-focused description. Organize the body into scope, quick risk routing, evidence handling, adaptive workflow, verification, and common mistakes. Route trivial work to direct implementation plus relevant checks; require explicit approval for consequential irreversible actions. Link optional templates rather than requiring records by default. Include one compact worked example.

- [ ] **Step 3: Provide optional record formats**

`references/templates.md` defines a lightweight evidence summary, decision record, and verification report. Each record includes only fields justified by its purpose; the verification report requires executed checks, actual results, failures, and residual uncertainty.

- [ ] **Step 4: Preserve provenance without shipping a duplicate entrypoint**

Move the original draft into `docs/original-draft.md` rather than keeping an invalid skill-named Markdown file at the root. Ensure no original principle is silently dropped without an intentional simplification noted in the README.

- [ ] **Step 5: Run scenarios with the revised skill**

Run the three scenarios in fresh agents with only `SKILL.md` as added context. Permit the optional reference to be read on request, but do not summarize the desired answers. Record criterion-level outcomes and verbatim important failures in `evals/results.md`.

- [ ] **Step 6: Refactor only observed failures**

Tighten wording or structure for actual observed misses, then rerun the affected scenario. Do not add speculative sections. If no behavioral gap remains in the tested cases, say so without generalizing beyond those cases.

- [ ] **Step 7: Commit the skill and behavioral evidence**

```bash
git add SKILL.md references evals docs/original-draft.md
git commit -m "feat: add risk-proportionate engineering skill"
```

### Task 3: Repository Validator and Regression Tests

**Files:**
- Create: `scripts/validate_skill.py`
- Create: `tests/test_validate_skill.py`

**Interfaces:**
- Produces: `validate_repository(root: pathlib.Path) -> list[str]`, returning an empty list for valid repositories and actionable errors otherwise.
- Produces: CLI invocation `python3 scripts/validate_skill.py .`, exiting 0 for valid input and 1 for validation errors.

- [ ] **Step 1: Write validator failure tests**

Use `unittest` and `tempfile` to test: acceptance of a minimal valid fixture; rejection of missing or malformed frontmatter; invalid name; missing description; oversized description; missing `SKILL.md`; broken local Markdown links; missing evaluation file; and fewer than three evaluations. Include a test for duplicate evaluation IDs.

- [ ] **Step 2: Run tests and verify the expected failure**

Run: `python3 -m unittest discover -s tests -v`
Expected: FAIL because the validator module or behavior does not yet exist.

- [ ] **Step 3: Implement the dependency-free validator**

Parse YAML delimiters and the two scalar fields without requiring PyYAML. Resolve relative Markdown links safely within the repository, ignore external links and anchors, validate required evaluation fields, and return deterministic error messages. The CLI must print each error and use a nonzero exit status.

- [ ] **Step 4: Run all tests and repository validation**

Run: `python3 -m unittest discover -s tests -v`
Run: `python3 scripts/validate_skill.py .`
Expected: all unit tests PASS; repository validation prints a success message and exits 0.

- [ ] **Step 5: Commit the validator and tests**

```bash
git add scripts/validate_skill.py tests/test_validate_skill.py
git commit -m "test: validate skill structure and evaluations"
```

### Task 4: Public Repository Documentation and Release Review

**Files:**
- Create: `README.md`
- Create: `LICENSE`
- Create: `.gitignore`
- Modify: `evals/results.md` if review produces verified changes

**Interfaces:**
- Consumes: validated skill and actual evaluation outputs.
- Produces: a complete repository ready for public publication.

- [ ] **Step 1: Document installation and honest quality scope**

README explains purpose, when to use, directory layout, validation commands, Claude Code personal installation by copying the repository contents into `~/.claude/skills/evidence-driven-engineering/`, and generic Agent Skills usage. Include equivalent Chinese instructions. State the actual tested runtime/model only and list limitations; do not assert universal correctness.

- [ ] **Step 2: Add public repository essentials**

Use the standard MIT text with `Copyright (c) 2026 2210506013`; ignore Python caches, local test artifacts, and secrets. Do not add unnecessary CI or package management files.

- [ ] **Step 3: Run full local verification**

Run all unit tests, repository validation, `git diff --check`, and inspect the complete staged diff. Confirm no credentials, private paths, generated caches, or unsupported evaluation claims are present.

- [ ] **Step 4: Obtain a fresh independent review**

Ask a reviewer who did not implement the repository to inspect correctness, portability, documentation, test quality, and evidence claims. Classify actionable findings, fix those within scope, and rerun all affected tests. Do not hide unresolved findings.

- [ ] **Step 5: Commit the release**

```bash
git add README.md LICENSE .gitignore evals docs scripts tests SKILL.md references
git commit -m "docs: prepare public skill release"
```

### Task 5: Publish and Verify GitHub Repository

**Files:**
- No new local product files; only repository metadata changes if necessary.

**Interfaces:**
- Consumes: verified commits on local `main`.
- Produces: `https://github.com/2210506013/evidence-driven-engineering` with public visibility and remote tracking.

- [ ] **Step 1: Check repository availability and final authentication**

Run `gh auth status` and `gh repo view 2210506013/evidence-driven-engineering --json name,visibility,url`. If the name exists, inspect rather than overwrite it; stop and report a conflict. If absent, proceed with the approved name.

- [ ] **Step 2: Create and push the public repository**

Run `gh repo create 2210506013/evidence-driven-engineering --public --source . --remote origin --push --description "Evidence-driven engineering practices for AI agents"`. Do not force push and do not publish any unreviewed local files.

- [ ] **Step 3: Verify the remote state**

Fetch repository metadata and compare `git rev-parse main` with the remote `main` SHA. Confirm visibility is `PUBLIC`, the expected files are visible through the GitHub API, and local `main` tracks `origin/main`.

- [ ] **Step 4: Report the result with evidence**

Provide the public URL and concise verification results, naming any skipped tests or unresolved limitations. Do not claim publication until remote verification succeeds.
