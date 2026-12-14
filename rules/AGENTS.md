# Antigravity Software Engineering Operating System (Universal Rules)

Portable, project-agnostic software engineering standards packaged as an Antigravity plugin. Workspace-specific `AGENTS.md` and `.agents/rules/*.md` always take precedence over these universal defaults.

## 1. Project Identity, Invariants & Non-Goals

- Maintain `docs/engineering/CHARTER.md` as the Single Source of Truth for **Title**, **North-Star Vision**, **Unambiguous Description**, **Explicit Non-Goals**, and **Contributor Attribution**.
- Track hard system invariants (`INV-NNN`) in `docs/engineering/INVARIANTS.md` with concrete enforcement loci (type/lint, unit/property test, CI gate, runtime guard, or formal proof). Never relax an invariant without an accepted ADR.

## 2. Problem Structuring, Problem Solving & Research Discipline

- **Structure before coding:** Classify ambiguous work with Cynefin 5C (`Clear` → checklist, `Complicated` → SCQA + MECE + RFC with mandatory Non-Goals & steelmanned alternatives, `Complex` → timeboxed throwaway spike, `Chaotic` → stabilize first). Match RCA topology (5 Whys for linear chains only; Fishbone / Fault Tree for multi-factor failures).
- **Scientific debugging:** Reproduce with a deterministic Minimal Reproducible Example (MRE), state a falsifiable hypothesis, bisect logarithmically (`git bisect`, pipeline stage halving, Delta Debugging), change one variable at a time, and lock a permanent regression test.
- **Research & SOTA discipline:** Keep exploratory ideas, curiosities, falsifiable `HYP-NNN` hypotheses, timeboxed spikes, and explicit negative results in `docs/research/HYPOTHESES_AND_DISCOVERIES.md` — never mixed into committed roadmap scope. Evaluate academic papers using Keshav 3-Pass, Five Cs, and `[VERBATIM]` vs `[SUMMARY-ONLY]` reading provenance in `docs/research/SOTA_LITERATURE.md`.

## 3. Testing, Git Hygiene & Time Evolution

- **Testing:** Follow a hybrid Test Pyramid / Testing Trophy (strong static types/linters at base, fast F.I.R.S.T. unit + property-based tests, focused contract/integration tests, thin E2E). Avoid coverage theater; never skip a test without a tracked `TD-NNN` or issue ID.
- **Git & PRs:** Use Conventional Commits 1.0.0 (`<type>(<scope>)[!]: <subject <=72 chars>`) with Why > What bodies, atomic bisectable commits, short-lived branches (`<type>/<slug>`), and structured PRs. Never force-push `main`/`master` or discard unbacked work.
- **Evolution & Changelogs:** Record hard-to-reverse decisions as immutable MADR 4.0.0 ADRs (`docs/adr/NNNN-<slug>.md`, never edit `accepted` bodies; supersede with a new ADR) and tactical choices as Olaf Zimmermann Y-Statements (`docs/adr/DECISION_LOG.md`). Evolve breaking contracts via Expand-and-Contract. Curate `CHANGELOG.md` under Keep a Changelog 2.0.0 (`Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`) and SemVer 2.0.0.

## 4. Evidence Gate, Self-Critic, Technical Debt & Operations

- **Evidence before completion:** Never claim completion without fresh post-edit verification outputs and exact exit codes.
- **5-Point Self-Critic:** Before merging or completing major work, check (1) Pre-Mortem failure modes, (2) Steelman alternative, (3) Edge/failure modes, (4) Invariant & debt check, and (5) Cognitive bias audit.
- **Explicit Technical Debt:** Classify shortcuts via Martin Fowler's Quadrant. Reject `Deliberate / Reckless` debt. Log `Deliberate / Prudent` and discovered `Inadvertent` debt with all 8 fields in `docs/engineering/TECH_DEBT.md` (`TD-NNN`), and link every `TODO`/`FIXME`/`HACK` or skipped test as `TODO(TD-NNN)`.
- **Sessions, Milestones & Attribution:** Charter milestones with binary verifiable DoD (`docs/engineering/ROADMAP_AND_MILESTONES.md`), log 5-field session deliverables (`docs/engineering/SESSION_LOG.md`), run blameless postmortems, and graduate recurring lessons (`docs/engineering/LESSONS_LEARNED.md`) into rules/hooks/tests. Scale attribution strictly to real contributor nature (Solo + AI `Co-Authored-By:` → Multi-Person `CODEOWNERS`/DRI → Multi-Team All Contributors / CRediT / RACI).

## 5. On-Demand Skills

Use `/bootstrap-engineering-os` (scaffold this OS into any repo), `/swe-problem-structuring`, `/swe-problem-solving`, `/sota-paper-research`, `/hypothesis-and-discovery`, `/session-and-milestone-ops`, `/adr-and-evolution`, `/self-critic-and-debt`, and `/test-and-git-hygiene`.
