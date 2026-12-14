#!/usr/bin/env python3
"""Bootstrap the 3-tier Antigravity SWE Operating System into any repository.

Stdlib-only (Python 3.11+). Safe by default: never overwrites existing files
unless --force is passed, and never mutates .git/config.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import date
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parent.parent


def write_file(path: Path, content: str, *, force: bool, dry_run: bool, executable: bool = False) -> str:
    if path.exists() and not force:
        return f"SKIP (exists): {path}"
    if dry_run:
        return f"PLAN (write):  {path}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    if executable:
        path.chmod(0o755)
    return f"WROTE:         {path}"


def copy_file(src: Path, dst: Path, *, force: bool, dry_run: bool, executable: bool = False) -> str:
    if dst.exists() and not force:
        return f"SKIP (exists): {dst}"
    if dry_run:
        return f"PLAN (copy):   {dst}"
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    if executable:
        dst.chmod(0o755)
    return f"COPIED:        {dst}"


def ensure_gitignore(target: Path, *, dry_run: bool) -> str:
    gi = target / ".gitignore"
    marker = ".agents/teamwork/"
    if gi.is_file():
        text = gi.read_text(encoding="utf-8")
        if marker in text:
            return f"OK (.gitignore already contains {marker})"
        if dry_run:
            return f"PLAN (append): {gi} (+{marker})"
        sep = "" if text.endswith("\n") or not text else "\n"
        gi.write_text(
            f"{text}{sep}\n# Antigravity teamwork runtime artifacts\n{marker}\n",
            encoding="utf-8",
        )
        return f"UPDATED:       {gi} (+{marker})"
    if dry_run:
        return f"PLAN (write):  {gi}"
    gi.write_text(f"# Antigravity teamwork runtime artifacts\n{marker}\n", encoding="utf-8")
    return f"WROTE:         {gi}"


def render_agents_md(name: str, desc: str, author: str, attribution: str) -> str:
    return f"""# {name}

Canonical project index and always-on Antigravity rules.

## Project Identity (SSoT: `docs/engineering/CHARTER.md`)

- **Title:** {name}
- **Description:** {desc}
- **Attribution Mode:** `{attribution}` (Author/Maintainer: {author})

## Hard Invariants (Registry: `docs/engineering/INVARIANTS.md`)

- **`INV-001` (Verification Gate):** Run fresh post-edit lint, typecheck, and test commands before claiming completion; every `TODO`/`FIXME`/`HACK` or skipped test MUST cite `TD-NNN` in `docs/engineering/TECH_DEBT.md`.
- **`INV-002` (Workspace Hygiene):** Keep `.agents/teamwork/` gitignored and keep `.agents/` customizations valid under `python3 .agents/scripts/validate_swe_os.py --strict`.

## Verified Commands

```bash
# Replace with this repository's real lint, typecheck, build, and test commands:
python3 .agents/scripts/validate_swe_os.py --strict
```

## Directory Map

- `.agents/` — Antigravity OS (`rules/`, `skills/` or `plugins.json`, `agents/`, `hooks.json`, `scripts/`).
- `docs/engineering/` — Charter, invariants, roadmap/milestones, session log, lessons learned, tech debt register.
- `docs/adr/` — Immutable MADR 4.0.0 ADRs and tactical Y-Statement decision log.
- `docs/research/` — Ideas, falsifiable `HYP-NNN` hypotheses, spikes, negative results, and SOTA literature notes.
"""


def render_rules() -> dict[str, str]:
    return {
        "invariants-and-architecture.md": """---
trigger: model_decision
description: "Enforce project architectural invariants (docs/engineering/INVARIANTS.md) and explicit non-goals across design and implementation."
---

# Invariants & Architectural Discipline

- Consult `docs/engineering/INVARIANTS.md` (`INV-NNN`) before modifying core interfaces, schemas, or persistence contracts.
- Never relax or remove an invariant without authoring an accepted MADR 4.0.0 ADR under `docs/adr/`.
- Respect the explicit Non-Goals in `docs/engineering/CHARTER.md`.
""",
        "git-and-evolution.md": """---
trigger: model_decision
description: "Apply when committing, branching, opening PRs, tagging releases, authoring ADRs, or evolving public APIs and schemas."
---

# Git Workflow, Time Evolution & Attribution

- **Conventional Commits 1.0.0:** `^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\\([a-z0-9._/-]+\\))?!?: .{1,72}$` (validated by `.agents/scripts/commit_msg_check.py` / `.githooks/commit-msg`).
- **Atomic & Bisectable:** One logical change per commit; explain Why > What; add `Co-Authored-By:` for AI-assisted sessions.
- **Immutable ADRs:** Record hard-to-reverse decisions in `docs/adr/NNNN-<slug>.md` (MADR 4.0.0). Never mutate an `accepted` ADR body; supersede with a new ADR. Record tactical choices as Y-Statements in `docs/adr/DECISION_LOG.md`.
- **Safe Deprecation:** Use 4-phase Expand-and-Contract for breaking changes and curate `CHANGELOG.md` under Keep a Changelog 2.0.0.
""",
        "problem-solving-and-research.md": """---
trigger: model_decision
description: "Apply when structuring ambiguous problems, designing RFCs, debugging non-trivial bugs, running hypotheses/spikes, or evaluating SOTA papers."
---

# Problem Structuring, Debugging & Research

- **Cynefin Triage:** `Clear` → checklist; `Complicated` → SCQA + MECE + RFC with Non-Goals & steelmanned alternatives; `Complex` → timeboxed throwaway `HYP-NNN` spike; `Chaotic` → stabilize first, then RCA.
- **Scientific Debugging:** Build a deterministic MRE, state a falsifiable hypothesis, bisect (`git bisect`, pipeline halving, Delta Debugging), change one variable at a time, and lock a permanent regression test.
- **Research Rigor:** Log ideas, `HYP-NNN` hypotheses, and negative results in `docs/research/HYPOTHESES_AND_DISCOVERIES.md`. Tag paper claims `[VERBATIM]` vs `[SUMMARY-ONLY]` in `docs/research/SOTA_LITERATURE.md`.
""",
        "self-critic-and-debt.md": """---
trigger: model_decision
description: "Apply before claiming task or milestone completion, during code or plan review, when logging technical debt or TODOs, or when running postmortems."
---

# Evidence Gate, Self-Critic & Technical Debt

- **Evidence Before Completion:** Never claim completion without fresh post-edit verification outputs and exit codes.
- **5-Point Self-Critic:** Before merging, check (1) Pre-Mortem failure modes, (2) Steelman alternative, (3) Edge/failure modes, (4) Invariant & debt check, (5) Cognitive bias audit.
- **Martin Fowler Tech Debt Quadrant:** Reject `Deliberate / Reckless` debt. Log `Deliberate / Prudent` and discovered debt with all 8 fields in `docs/engineering/TECH_DEBT.md` (`TD-NNN`) and cite `TODO(TD-NNN)` in code.
""",
        "docs-and-changelog.md": """---
trigger: glob
globs: "**/docs/**/*.md, **/CHANGELOG.md, **/README.md, **/AGENTS.md"
---

# Documentation & Changelog Standards

- Keep `docs/engineering/CHARTER.md` as Single Source of Truth for Title, Vision, Description, Non-Goals, and Attribution.
- Keep `CHANGELOG.md` compliant with Keep a Changelog 2.0.0 (`## [Unreleased]` + 6 canonical sections: `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`).
- Run `python3 .agents/scripts/validate_swe_os.py --strict` after modifying `.agents/` or governance docs.
""",
    }


def render_docs(name: str, desc: str, author: str, attribution: str, today: str) -> dict[str, str]:
    return {
        "docs/engineering/CHARTER.md": f"""# Project Charter — {name}

- **Title:** {name}
- **North-Star Vision:** Define the concise long-term engineering outcome for {name}.
- **Description:** {desc}
- **Explicit Non-Goals:**
  - Document what {name} deliberately chooses NOT to build or support.
- **Contributor Attribution Policy (`{attribution}`):**
  - Primary Author / Maintainer: {author}
  - AI-assisted sessions include transparent `Co-Authored-By:` git trailers.
  - Scale attribution strictly with real contributor count (`solo` → `multi-person` with `.github/CODEOWNERS` & DRI → `multi-team` with All Contributors, CRediT `ANSI/NISO Z39.104-2022`, and cross-team RACI).
""",
        "docs/engineering/INVARIANTS.md": f"""# Project Invariants Registry — {name}

Hard invariants that MUST hold true across every commit. Relaxing any invariant requires an accepted ADR in `docs/adr/`.

| ID | Category | Statement | Rationale | Enforcement Locus |
|---|---|---|---|---|
| `INV-001` | Verification | All completion claims require fresh post-edit lint, typecheck, and test outputs. | Prevents stale or assumed green checks. | PR template + CI + `.agents/rules/self-critic-and-debt.md` |
| `INV-002` | Hygiene | `.agents/teamwork/` remains gitignored and `.agents/` customizations stay valid. | Prevents scratch leakage and broken agent configs. | `.gitignore` + `python3 .agents/scripts/validate_swe_os.py --strict` |
""",
        "docs/engineering/ROADMAP_AND_MILESTONES.md": f"""# Roadmap & Milestone Charters — {name}

Update only on real state transitions (`PLANNED` → `IN_PROGRESS` → `BLOCKED` → `DONE` / `DEFERRED`).

## Active Milestones

### M1 — Engineering OS Bootstrap
- **Status:** `DONE` ({today})
- **DRI:** {author}
- **Objective:** Establish deterministic guardrails, scoped rules, skills, and living governance docs.
- **Explicit Non-Goals:** Changing runtime application behavior.
- **Binary Exit Criteria (DoD):**
  - [x] `python3 .agents/scripts/validate_swe_os.py --strict` exits `0`.
""",
        "docs/engineering/SESSION_LOG.md": f"""# Session-by-Session Deliverables Log — {name}

Append one compact 5-field entry at the close of each substantial session.

### {today} — Bootstrap Antigravity SWE Operating System
1. **Goal:** Install the 3-tier Antigravity Engineering OS into `{name}`.
2. **Deliverables (files/commits):** Root `AGENTS.md`, `.agents/`, `.githooks/commit-msg`, `.github/PULL_REQUEST_TEMPLATE.md`, `docs/{{engineering,adr,research}}/`.
3. **Decisions Made:** Adopted MADR 4.0.0 + 3-tier progressive disclosure (`docs/adr/0000-use-madr-and-engineering-os.md`).
4. **Verification Commands & Outcomes:**
   - `python3 .agents/scripts/validate_swe_os.py --strict` → pending initial verification.
5. **Next Concrete Step / Blockers:** Populate real stack commands in `AGENTS.md` and domain invariants in `docs/engineering/INVARIANTS.md`.
""",
        "docs/engineering/LESSONS_LEARNED.md": f"""# Lessons Learned & Postmortem Index — {name}

Curated evergreen lessons promoted from `SESSION_LOG.md` and blameless postmortems. Every `LL-NNN` MUST cite the graduated rule, hook, skill, or test preventing recurrence.

## Index
- *(Add `LL-001` as lessons emerge.)*
""",
        "docs/engineering/TECH_DEBT.md": f"""# Technical Debt Register — {name}

Point-in-time register of consciously accepted (`Deliberate / Prudent`) and discovered (`Inadvertent`) debt using Martin Fowler's Quadrant. `Deliberate / Reckless` debt is rejected.

## Active Entries
- *(Add 8-field `TD-001` entries whenever a prudent shortcut is accepted; link every `TODO(TD-NNN)` in code.)*
""",
        "docs/adr/README.md": f"""# Architecture Decision Records — {name}

Immutable MADR 4.0.0 decision log. Never edit an `accepted` ADR body; supersede it with a new numbered ADR.

| ADR | Title | Status | Date |
|---|---|---|---|
| [ADR-0000](0000-use-madr-and-engineering-os.md) | Adopt MADR 4.0.0 & 3-Tier Antigravity SWE OS | accepted | {today} |
""",
        "docs/adr/0000-use-madr-and-engineering-os.md": f"""---
status: "accepted"
date: {today}
deciders: "{author}"
consulted: "N/A"
informed: "N/A"
---

# ADR-0000: Adopt MADR 4.0.0 & 3-Tier Antigravity SWE OS

## Context and Problem Statement
Engineering standards, architectural decisions, invariants, and verification workflows drift over time unless captured in version-controlled, progressive-disclosure artifacts enforced by automated checks.

## Considered Options
- Option 1: Adopt a 3-tier Antigravity Engineering OS (concise `AGENTS.md` + scoped rules, on-demand skills, deterministic hooks/validator) with immutable MADR 4.0.0 ADRs and living engineering/research docs.
- Option 2: Keep a single monolithic prompt file with ad-hoc prose documentation.
- Option 3: No formal engineering governance artifacts.

## Decision Outcome
Chosen option: **Option 1**, because progressive disclosure protects context budgets while deterministic hooks and strict validation keep standards enforceable over time.

### Consequences
- **Good:** Clear invariants, auditable architectural history, explicit tech debt, and fast session continuity.
- **Bad / Tradeoffs:** Small upfront discipline to update `SESSION_LOG.md`, `INVARIANTS.md`, and `TECH_DEBT.md` at milestone boundaries.
""",
        "docs/adr/DECISION_LOG.md": f"""# Tactical Decision Log (Y-Statements) — {name}

Record small, reversible decisions here as Olaf Zimmermann Y-Statements instead of creating full ADRs.

- **{today} (DEC-001):** In the context of bootstrapping `{name}`, facing potential prompt bloat, we decided for progressive-disclosure rules/skills and neglected a monolithic instruction file, to achieve low token overhead and deterministic enforcement, accepting minor multi-file navigation.
""",
        "docs/research/HYPOTHESES_AND_DISCOVERIES.md": f"""# Engineering Lab Notebook: Ideas, Hypotheses & Discoveries — {name}

Keep exploratory work strictly isolated from committed milestones in `docs/engineering/ROADMAP_AND_MILESTONES.md`.

## Ideas & Curiosities Inbox
- *(Capture raw sparks with explicit promotion triggers.)*

## Hypotheses (`HYP-NNN`) & Timeboxed Spikes
- *(Record falsifiable `HYP-001` entries with commit SHA, seeds, timebox, and verdict.)*

## Negative Results & Withdrawn Claims
- *(Never delete failed experiments — log observed failure, mechanism, and Invalidation Conditions.)*
""",
        "docs/research/SOTA_LITERATURE.md": f"""# State-of-the-Art (SOTA) Literature & Synthesis — {name}

Evaluate papers with Keshav's 3-Pass protocol, Five Cs, and strict `[VERBATIM]` vs `[SUMMARY-ONLY]` reading provenance.

## Critique Ledger
- *(Add Paper Critique Cards and Deliberately Rejected entries with revisit triggers.)*
""",
        "CHANGELOG.md": f"""# Changelog

All notable changes to **{name}** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Bootstrapped 3-tier Antigravity Engineering Operating System (`AGENTS.md`, `.agents/`, `.githooks/commit-msg`, `.github/PULL_REQUEST_TEMPLATE.md`, and `docs/{{engineering,adr,research}}/`).
""",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Bootstrap Antigravity SWE OS into a target repository.")
    parser.add_argument("--target", type=Path, required=True, help="Path to target repository")
    parser.add_argument("--name", required=True, help="Canonical project title")
    parser.add_argument(
        "--description",
        default="Software project governed by Antigravity SWE OS.",
        help="Concise project description",
    )
    parser.add_argument("--author", default="Maintainer", help="Primary human author / maintainer")
    parser.add_argument("--attribution", choices=["solo", "multi-person", "multi-team"], default="solo")
    parser.add_argument(
        "--vendor-skills",
        action="store_true",
        help="Copy all 8 generalized skills + references into target .agents/skills/",
    )
    parser.add_argument(
        "--plugin-path",
        type=str,
        default=None,
        help="Register antigravity-swe-os via .agents/plugins.json pointing to this path",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print planned actions without writing files",
    )
    args = parser.parse_args(argv)

    target = args.target.resolve()
    today = date.today().isoformat()
    logs: list[str] = []

    # Root AGENTS.md & .gitignore
    logs.append(
        write_file(
            target / "AGENTS.md",
            render_agents_md(args.name, args.description, args.author, args.attribution),
            force=args.force,
            dry_run=args.dry_run,
        )
    )
    logs.append(ensure_gitignore(target, dry_run=args.dry_run))

    # Tier 1 rules
    for fname, content in render_rules().items():
        logs.append(
            write_file(
                target / ".agents" / "rules" / fname,
                content,
                force=args.force,
                dry_run=args.dry_run,
            )
        )

    # Tier 2 subagents
    for agent_src in sorted((KIT_ROOT / "starter" / "agents").glob("*.md")):
        logs.append(
            copy_file(
                agent_src,
                target / ".agents" / "agents" / agent_src.name,
                force=args.force,
                dry_run=args.dry_run,
            )
        )

    # Tier 2 skills (optional vendor or plugins.json)
    if args.vendor_skills:
        for skill_dir in sorted((KIT_ROOT / "skills").iterdir()):
            if not skill_dir.is_dir() or skill_dir.name == "bootstrap-engineering-os":
                continue
            for src_file in sorted(skill_dir.rglob("*")):
                if src_file.is_file():
                    rel = src_file.relative_to(KIT_ROOT / "skills")
                    logs.append(
                        copy_file(
                            src_file,
                            target / ".agents" / "skills" / rel,
                            force=args.force,
                            dry_run=args.dry_run,
                        )
                    )
    if args.plugin_path:
        plugins_cfg = json.dumps({"entries": [{"path": args.plugin_path}]}, indent=2) + "\n"
        logs.append(
            write_file(
                target / ".agents" / "plugins.json",
                plugins_cfg,
                force=args.force,
                dry_run=args.dry_run,
            )
        )

    # Tier 3 hooks, scripts, git hook, PR template
    logs.append(
        copy_file(
            KIT_ROOT / "hooks.json",
            target / ".agents" / "hooks.json",
            force=args.force,
            dry_run=args.dry_run,
        )
    )
    for script_name in [
        "pre_tool_guard.py",
        "commit_msg_check.py",
        "validate_swe_os.py",
    ]:
        logs.append(
            copy_file(
                KIT_ROOT / "scripts" / script_name,
                target / ".agents" / "scripts" / script_name,
                force=args.force,
                dry_run=args.dry_run,
                executable=True,
            )
        )
    logs.append(
        copy_file(
            KIT_ROOT / "starter" / ".githooks" / "commit-msg",
            target / ".githooks" / "commit-msg",
            force=args.force,
            dry_run=args.dry_run,
            executable=True,
        )
    )
    logs.append(
        copy_file(
            KIT_ROOT / "starter" / ".github" / "PULL_REQUEST_TEMPLATE.md",
            target / ".github" / "PULL_REQUEST_TEMPLATE.md",
            force=args.force,
            dry_run=args.dry_run,
        )
    )

    # Living docs
    for rel_path, content in render_docs(args.name, args.description, args.author, args.attribution, today).items():
        logs.append(write_file(target / rel_path, content, force=args.force, dry_run=args.dry_run))

    for line in logs:
        print(line)
    print(f"\nDone ({len(logs)} actions). Next: run `python3 .agents/scripts/validate_swe_os.py --strict` in {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
