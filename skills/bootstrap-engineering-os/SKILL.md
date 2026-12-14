---
name: bootstrap-engineering-os
description: "Scaffolds a complete 3-tier Antigravity Software Engineering Operating System (AGENTS.md, scoped rules, skills, read-only specialist subagents, deterministic pre-tool & commit-msg hooks, and living docs/engineering, docs/adr, docs/research governance docs) tailored to any repository's language stack, invariants, and solo/team contributor model. Use when onboarding a new or existing repository to industry-standard SWE best practices."
---

# Bootstrap Antigravity Software Engineering Operating System

Install and tailor a zero-bloat, 3-tier progressive-disclosure Engineering Operating System into any repository, grounded in the repository's real tech stack, verification commands, invariants, and contributor model.

## When to Use / When Not to Use

- **Use this skill when**:
  - Setting up a new or existing repository with industry-standard SWE customizations (`AGENTS.md`, `.agents/rules/`, `.agents/skills/`, `.agents/agents/`, `.agents/hooks.json`, `.githooks/commit-msg`, `.github/PULL_REQUEST_TEMPLATE.md`, and `docs/{engineering,adr,research}/`).
  - Migrating an ad-hoc prompt/doc setup into a budget-disciplined, validated Antigravity architecture.
- **Do not use this skill when**:
  - The repository already has an active Engineering OS and you only need to author a single ADR, RFC, hypothesis, or debt item — invoke the specific skill directly (`/adr-and-evolution`, `/swe-problem-structuring`, `/hypothesis-and-discovery`, `/self-critic-and-debt`).

## Step-by-Step Protocol

### Step 1 — Survey the Target Repository First (Never Guess)
Before creating any file, inspect the repository's actual ground truth:
1. **Identity & Package Metadata:** Check `README.md`, `LICENSE`, `pyproject.toml`, `package.json`, `Cargo.toml`, `go.mod`, `CITATION.cff`, and `git log --oneline -n 20`.
2. **Language Stack & Verification Commands:** Identify real lint, format, typecheck, build, and test commands (and verify them locally).
3. **Contributor Nature (Attribution Tier):**
   - *Solo (+ AI provenance)* → `LICENSE`, clean git identity, `Co-Authored-By:` trailers; **do NOT** create artificial `CODEOWNERS` or RACI matrices.
   - *Multi-Person (`>=2` active maintainers)* → add `.github/CODEOWNERS` and single DRI per milestone/postmortem.
   - *Multi-Team / Collaborative Research* → add All Contributors, CRediT (`ANSI/NISO Z39.104-2022`), and cross-team RACI.
4. **Real Invariants & Existing Debts:** Extract actual non-negotiable architectural invariants (`INV-001`..`INV-NNN`) and real baseline technical debts (`TD-001`..`TD-NNN`) directly from code, CI workflows, and issues — never fabricate placeholder invariants.

### Step 2 — Scaffold the 3-Tier Architecture
If the `antigravity-swe-os` repo is available locally, run its scaffolder (or create the structure directly):
```bash
python3 /path/to/antigravity-swe-os/scripts/bootstrap.py \
  --target /path/to/repo \
  --name "<Project Title>" \
  --stack "<python,typescript,rust,go>" \
  --attribution solo   # or multi-person | multi-team
```
Ensure the resulting layout strictly obeys Antigravity's customization rules:
- **Tier 1 (Always-on index + scoped rules):**
  - Root `AGENTS.md` kept concise (`<= 8 KB`, ~5–10% of the 20k-token rules budget): canonical Title/Vision/Description, Non-Goals, Attribution, Hard Invariants summary, Verified Commands, Directory Map, and Progressive-Disclosure Index.
  - Flat 1-level `.agents/rules/*.md` files: use `trigger: glob` (with `**/`-prefixed quoted comma-separated globs) for language/test/doc rules, and `trigger: model_decision` for cross-cutting process rules (`invariants-and-architecture`, `git-and-evolution`, `problem-solving-and-research`, `self-critic-and-debt`). Avoid `trigger: manual` and never nest rules in subdirectories.
- **Tier 2 (On-demand skills & read-only specialist subagents):**
  - Either mount the `antigravity-swe-os` plugin via `.agents/plugins.json` (recommended so skills stay DRY across repos) OR vendor tailored skills under `.agents/skills/<name>/SKILL.md` with bundled `references/*.md` (zero deprecated `.agents/workflows/`).
  - Add read-only specialist subagents under `.agents/agents/{self-critic,research-synthesizer}.md` with `commandExecutionPolicy: "off"`.
- **Tier 3 (Deterministic guardrails & Git/PR tooling):**
  - `.agents/hooks.json` (strict camelCase protojson: `PreToolUse` matching `run_command` and file-edit tools) pointing to `./scripts/pre_tool_guard.py`.
  - Stdlib-only `.agents/scripts/{pre_tool_guard,commit_msg_check,validate_swe_os}.py`.
  - Opt-in executable `.githooks/commit-msg` (leave `.git/config` untouched unless the user asks to activate `git config core.hooksPath .githooks`) and `.github/PULL_REQUEST_TEMPLATE.md`.
- **Living Governance, Evolution & Research Docs:**
  - `docs/engineering/{CHARTER,INVARIANTS,ROADMAP_AND_MILESTONES,SESSION_LOG,LESSONS_LEARNED,TECH_DEBT}.md`
  - `docs/adr/{README,0000-use-madr-and-engineering-os,DECISION_LOG}.md`
  - `docs/research/{HYPOTHESES_AND_DISCOVERIES,SOTA_LITERATURE}.md`
  - Additive `## [Unreleased]` section in `CHANGELOG.md` (Keep a Changelog 2.0.0) and `.gitignore` entry for `.agents/teamwork/` (while keeping `.agents/` customizations tracked).

### Step 3 — Tailor & Validate End-to-End
1. Replace every template placeholder (`<PROJECT_NAME>`, `<STACK_COMMANDS>`, `<AUTHOR>`) with real, repo-verified values.
2. Run the repo's real lint/format/test commands plus the customization validator (`python3 .agents/scripts/validate_swe_os.py --strict`).
3. Verify zero existing runtime source files or tests were broken, and record the bootstrap milestone in `docs/engineering/SESSION_LOG.md` and `docs/adr/0000-use-madr-and-engineering-os.md`.

## Verification Checklist
- [ ] Root `AGENTS.md` is concise (`<= 8 KB`) with verified commands and zero unresolved placeholders.
- [ ] All `.agents/rules/*.md` files sit flat (1 level deep) with valid `trigger: glob` or `trigger: model_decision` frontmatter.
- [ ] `.agents/hooks.json` uses valid camelCase protojson and `./scripts/pre_tool_guard.py` executes cleanly.
- [ ] `.githooks/commit-msg` is executable (`chmod +x`) and `.git/config` was not silently mutated.
- [ ] `docs/engineering/`, `docs/adr/`, and `docs/research/` contain real repo-grounded Charter, Invariants, and Tech Debt entries.
- [ ] Strict validator and the repository's own lint/test gates pass after the final edit.
