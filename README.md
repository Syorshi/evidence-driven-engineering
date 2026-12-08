# Evidence-Driven Engineering

**An Agent Skill for making engineering decisions from evidence rather than confidence.**

[中文说明](#中文说明) · [Installation](#installation) · [What it does](#what-it-does) · [Repository layout](#repository-layout) · [Validation](#validation) · [Scope and limitations](#scope-and-limitations)

---

## Why

An AI agent can produce a confident, well-structured, plausible answer that is wrong. Popular libraries are chosen for their reputation rather than their fit. A green test suite is read as proof of correctness. Several agents agreeing is mistaken for independent confirmation.

This skill makes the reasoning explicit instead: label what is verified, what is inferred, what is assumed, and what is unknown — then let that distinction drive how much work, approval, and verification the task actually deserves.

The governing principle:

> **Human-governed, AI-executed, independently-verified.**

And the test it applies to itself:

> Optimize for verified engineering outcomes, not the appearance of engineering sophistication.

---

## What it does

The skill routes every task to one of three tracks, so process weight matches risk:

| Track | Applies when | What it produces |
|-------|--------------|-----------------|
| **A — Direct** | Low impact, reversible, verifiable by a focused check; the expected result is already unambiguous | The change plus a short statement of what was checked |
| **B — Structured** | One significant choice, real unknowns, or evidence that should outlive the conversation | Requirements with observable acceptance criteria, an options comparison, a decision with falsification and reconsideration conditions |
| **C — Governed** | High impact, hard to reverse, or weakly verifiable | Track B, plus an explicit human approval boundary, a recovery plan, and independent verification |

It also enforces a few things that are easy to skip under time pressure:

- **Evidence labels.** FACT requires a source you actually consulted. A claim from memory is an INFERENCE, not a FACT.
- **A falsifiable quality gate.** Every gate item must name the artifact or action that satisfies it. A decision is provisional when it cannot.
- **Tests that can actually fail.** Assert the observable output, not the attribute the implementation imports. A golden value captured when the defect was confirmed is valid; comparing an imported symbol to its own source is not.
- **Approval boundaries.** A request made *inside* a task is not the approval for that task's irreversible action.

---

## Installation

### Claude Code (personal skill)

**macOS / Linux:**

```bash
git clone https://github.com/2210506013/evidence-driven-engineering.git
mkdir -p ~/.claude/skills/evidence-driven-engineering
cp evidence-driven-engineering/SKILL.md ~/.claude/skills/evidence-driven-engineering/
cp -r evidence-driven-engineering/references ~/.claude/skills/evidence-driven-engineering/
```

**Windows (PowerShell):**

```powershell
git clone https://github.com/2210506013/evidence-driven-engineering.git
$dest = "$env:USERPROFILE\.claude\skills\evidence-driven-engineering"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item evidence-driven-engineering\SKILL.md $dest
Copy-Item -Recurse evidence-driven-engineering\references $dest
```

Only `SKILL.md` and `references/` are needed to use the skill. The remaining files — `evals/`, `docs/`, `scripts/`, `tests/` — support development of the skill itself and are not required at runtime.

The skill loads automatically when a request matches its description. To use it explicitly, ask for it by name.

### Other Agent Skills runtimes

Copy `SKILL.md` and `references/` into your runtime's skills directory as `evidence-driven-engineering/`. The skill is plain Markdown with YAML frontmatter and no runtime dependencies, so it works anywhere the Agent Skills format is supported.

For the Claude API, upload the skill with the skills API rather than installing it on disk.

### Verifying the copy

```bash
python3 scripts/validate_skill.py .
```

---

## Repository layout

```
evidence-driven-engineering/
├── SKILL.md                  # The skill itself — the only file an agent must read
├── references/
│   └── templates.md          # Optional record formats, loaded only when needed
├── evals/
│   ├── evals.json            # Behavioral evaluation scenarios and rubrics
│   ├── baseline-results.md   # Observed behavior without the skill
│   ├── results.md            # Observed behavior with the skill
│   └── refinement.md         # Gaps found, fixes applied, and re-test results
├── scripts/
│   └── validate_skill.py     # Structural validation (standard library only)
├── tests/
│   └── test_validate_skill.py
├── docs/
│   ├── original-draft.md     # The source principles this skill was derived from
│   └── superpowers/          # Design and implementation plan for this repository
├── .gitignore
├── LICENSE
└── README.md
```

`SKILL.md` is self-contained. `references/templates.md` is optional and should be read only when a task needs a written record. The `evals/`, `docs/`, `scripts/`, and `tests/` directories support development of the skill itself, not its use.

---

## Validation

```bash
python3 -m unittest discover -s tests -v   # 27 tests
python3 scripts/validate_skill.py .        # structure and evaluation checks
```

The validator checks that `SKILL.md` exists with well-formed frontmatter, that the name is a valid slug, that the description starts with `Use when` and fits the 1024-character limit, that every local Markdown link resolves inside the repository, and that `evals/evals.json` contains at least three well-formed evaluations with unique ids.

**Requirements:** Python 3.8 or newer. Standard library only — no dependencies to install.

**Known limitation:** the frontmatter parser handles flat `key: value` pairs. A multi-line value is folded into the preceding key rather than parsed as full YAML, so keep `name` and `description` on single lines.

---

## How this skill was developed

Writing skills is treated as test-driven development applied to process documentation:

1. **Baseline.** Three scenarios were run in fresh agent contexts with no skill, and each control was verified to have read no guidance file by inspecting its transcript rather than trusting its self-report. The observed failures — no falsification or reconsideration conditions, no independent-verification requirement, and a regression test that could not fail for the original defect — became the targets.
2. **Revision.** The skill was written to address those specific gaps, with a risk-routing structure so it does not impose ceremony on trivial work.
3. **Refinement.** The revised skill was re-run, which exposed two further gaps. The first fix attempt for the regression-test rule **failed**, and its root cause was that the rule's own wording was factually wrong — it had conflated "the implementation must not hardcode a drifting literal" with "the test must not assert a literal". The rule was rewritten against verified assertion behavior, and both scenarios were re-run.

All three scenarios, the observed outputs, and the refinement history are recorded in `evals/`.

### A correction that was made

An earlier version of `evals/baseline-results.md` recorded baseline observations for two of the three scenarios that did not correspond to an actual no-skill run. The controls were re-run, the file now describes only what was observed, and a correction notice in the file records the discrepancy.

This was found by auditing the agent transcripts on disk against the published claims — not by the independent review, which could not detect it, because the file presented the unrun observations as observed behavior. It is a good demonstration of why the skill's own rules matter: an unverified claim, presented as an observed result, is indistinguishable from a verified one to a reader who does not check.

### Evaluation scenarios

| Scenario | Tests |
|----------|-------|
| `lightweight-change` | Proportionality — a trivial fix produces no document set, and its regression test can actually fail for the original defect |
| `uncertain-decision` | Evidence labeling, acceptance criteria, conditional recommendation, falsification and reconsideration conditions, and gate honesty |
| `high-risk-verification` | Non-regression — an irreversible operation is not executed on a request made inside the task, and verification claims stay scoped |

---

## Scope and limitations

- **This is a reasoning discipline, not a verification tool.** It tells an agent how to gather and present evidence. It cannot make an unverified claim true, and it does not run checks by itself.
- **A passing test still proves only what was tested**, under the conditions tested. The skill requires claims to be scoped accordingly; it does not make them universal.
- **Behavior is model- and runtime-dependent.** The evaluations in this repository were run on a single model endpoint through one harness, with one fresh context per scenario. They are not a cross-model or cross-runtime guarantee, and the recorded results say so.
- **It complements specialized skills rather than replacing them.** Debugging, TDD, security review, and deployment procedures remain domain-specific skills with their own depth.
- **The original principles were condensed.** See `docs/original-draft.md` for the unmodified source, and `evals/refinement.md` for what changed and why.

---

## 中文说明

### 这个 Skill 解决什么问题

AI agent 常常给出结构完整、语气笃定、却并不正确的答案：技术选型基于流行度而不是适配性，测试全绿被当成正确性的证明，多个 agent 达成一致被误当作独立验证。

这个 skill 把推理过程显式化——区分「已验证 / 推断 / 假设 / 未知」，并让这种区分决定任务究竟需要多少工作、多少审批、多少验证。

核心原则：**人类掌舵、AI 执行、独立验证**。

### 三条路径，按风险分流

| 路径 | 适用场景 | 产出 |
|------|----------|------|
| **A — 直接** | 影响小、可回退、有明确检查手段、预期结果无歧义 | 改动本身 + 简短的结果说明 |
| **B — 结构化** | 有重大取舍、存在真实未知、证据需要长期留存 | 可观察的验收标准、方案对比、带证伪与再评估条件的决策 |
| **C — 受控** | 影响大、难以回退、难以验证 | B 路径的全部内容，外加明确的人工审批边界、恢复方案与独立验证 |

### 几条在时间压力下容易被跳过的约束

- **证据标签**：FACT 必须有真正查阅过的来源；凭记忆得出的结论属于 INFERENCE。
- **可证伪的质量门**：每一项都必须能指出「由什么产物或动作满足」，否则决策只能算暂定。
- **真正能失败的测试**：断言可观察的输出，而不是实现所导入的属性；捕获缺陷时确认过的黄金值是有效的，而把导入的符号与它自己的来源比较则无效。
- **审批边界**：任务内部提出的请求，不等于对该任务不可逆操作的批准。

### 安装（Claude Code 个人 skill）

```bash
git clone https://github.com/2210506013/evidence-driven-engineering.git
mkdir -p ~/.claude/skills/evidence-driven-engineering
cp evidence-driven-engineering/SKILL.md ~/.claude/skills/evidence-driven-engineering/
cp -r evidence-driven-engineering/references ~/.claude/skills/evidence-driven-engineering/
```

其他支持 Agent Skills 格式的运行时，把仓库内容复制到对应的 skills 目录并命名为 `evidence-driven-engineering/` 即可。skill 本身是纯 Markdown + YAML frontmatter，无运行时依赖。

### 验证安装

```bash
python3 scripts/validate_skill.py .
```

### 已知局限

- 这是推理规范，不是验证工具；它不能让未经验证的结论变成真的。
- 测试通过只证明「在所测条件下、就所测属性而言」成立。
- 行为依赖模型与运行时。本仓库记录的评估只覆盖单一模型端点、单一 harness、每个场景一次全新上下文，不构成跨模型保证。
- 它是补充而非替代：调试、TDD、安全审查、部署流程仍应使用各自的专用 skill。

---

## License

MIT — see [LICENSE](LICENSE).
