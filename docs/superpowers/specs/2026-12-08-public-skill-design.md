# Evidence-Driven Engineering: Public Skill Design

## Intent

Turn the existing principles into a concise, portable Agent Skill that helps agents make traceable decisions and verify outcomes without imposing heavyweight documentation on every task. Publish it as a reusable public repository rather than a single Markdown draft.

## Goals

- Preserve the original emphasis on observable acceptance criteria, evidence-backed decisions, risk-based autonomy, independent verification, and revisable decisions.
- Use a valid `SKILL.md` with YAML frontmatter, progressive disclosure, and concrete guidance.
- Scale effort to task risk; lightweight tasks must not produce ceremony disproportionate to their value.
- Include at least three representative evaluations, structural validation, and bilingual installation/usage documentation.
- Publish under the MIT license through GitHub CLI to the authenticated account `2210506013`.

## Non-goals

- A Claude Code plugin or marketplace package.
- A replacement for project-specific engineering standards or specialized debugging, TDD, security, or deployment procedures.
- An autonomous verifier: deterministic checks and fresh review provide evidence, not proof of universal correctness.
- Guarantees across untested agent runtimes or models.

## Approaches

1. **Format-only correction:** quick, but does not address discoverability, proportionality, or actual agent behavior.
2. **Standard standalone Agent Skill repository:** valid skill, adaptive workflow, examples, evaluation and validation assets, bilingual README, and MIT license. Selected because it balances reuse, quality, and maintenance.
3. **Full Claude Code plugin:** broader distribution machinery that is unnecessary for this single portable skill.

## Structure

- `SKILL.md`: discovery metadata, applicability, risk routing, core workflow, verification rules, and a concise example.
- `references/templates.md`: optional lightweight and significant-decision records, loaded only when needed.
- `evals/evals.json`: representative tasks with observable expected behavior and negative constraints.
- `scripts/validate_skill.py`: dependency-free frontmatter, naming, file-reference, and evaluation validation.
- `tests/test_validate_skill.py`: standard-library tests for valid input and rejection cases.
- `README.md`: English overview followed by Chinese installation and usage guidance.
- `LICENSE`: MIT, with copyright attribution recorded as `2210506013` unless the owner later changes it.
- `.gitignore`: Python caches and local evaluation results.
- `docs/superpowers/`: approved design and implementation plan for this repository's development.

## Execution and publication

Establish baseline behavior on three scenarios before editing the skill. Implement the structure and content, then run the same scenarios with only the proposed skill as added guidance. Compare actual behavior against the rubrics and retain an honest evaluation record, including the models/runtimes used and any remaining limitations.

Validate the repository and run all local tests before publishing. Create the default branch as `main`, commit all intended files, and create a public GitHub repository named `evidence-driven-engineering` under `2210506013`. The approved repository name and public visibility need no repeated confirmation; any authentication failure or ownership conflict must be reported rather than bypassed.

The builder may refine wording, tests, and documentation where the approved goals remain unchanged. Any claim of effectiveness must be limited to scenarios actually run and evidence actually observed.
