# Antigravity SWE Operating System (`antigravity-swe-os`)

A reusable, project-agnostic **Antigravity Plugin** and **Repository Starter Kit** that packages industry-standard software engineering best practices into a zero-bloat, 3-tier progressive-disclosure architecture.

Originally distilled and battle-tested in [`josaum/jcube`](https://github.com/josaum/jcube), then generalized with zero repository-specific coupling so any Python, TypeScript, Rust, Go, or polyglot project can adopt it in minutes.

## What's Included

- **Native Antigravity Plugin (`plugin.json`, `hooks.json`, `rules/AGENTS.md`, `skills/`):**
  - **9 Progressive-Disclosure Skills + 12 Reference Playbooks/Templates:**
    - `bootstrap-engineering-os` — scaffolds this entire OS into any repo tailored to its stack.
    - `swe-problem-structuring` — Cynefin 5C, SCQA, MECE, First Principles, Google Design Docs/RFCs (RFC 2119 + Non-Goals), 5 Whys / Fishbone / Fault Tree RCA.
    - `swe-problem-solving` — Pólya 4-Step, Scientific Debugging with MREs, `git bisect`, Delta Debugging, Inversion, Steelmanning, Walking Skeletons.
    - `sota-paper-research` — Keshav 3-Pass, Five Cs, `[VERBATIM]` vs `[SUMMARY-ONLY]` reading provenance, BibTeX/DOI hygiene, Paper-to-Benchmark Spikes.
    - `hypothesis-and-discovery` — Ideas/curiosities inbox, falsifiable `HYP-NNN` hypotheses, timeboxed throwaway spikes, explicit negative results with invalidation conditions.
    - `session-and-milestone-ops` — Timelines, Milestone Charters with binary DoD, 5-field session deliverables logs, Google SRE blameless postmortems, compounding lessons learned.
    - `adr-and-evolution` — Immutable MADR 4.0.0 ADRs, Olaf Zimmermann Y-Statements, Expand-and-Contract deprecations, Keep a Changelog 2.0.0, SemVer 2.0.0.
    - `self-critic-and-debt` — Evidence-before-completion gate, 5-Point Adversarial Self-Critic, Gary Klein 7-step Pre-Mortems, cognitive bias audits, Martin Fowler Tech Debt Quadrant (`TD-NNN`).
    - `test-and-git-hygiene` — Hybrid Test Pyramid/Trophy, F.I.R.S.T., PBT, diff-scoped mutation audits, Conventional Commits 1.0.0, atomic PRs, proportional Solo / Multi-Person / Multi-Team attribution.
  - **Deterministic Pre-Tool Guardrail (`hooks.json` → `scripts/pre_tool_guard.py`):** Stdlib-only Python 3.11+, ReDoS-free (`<0.6ms`), guards against force-push to `main`/`master`, destructive resets/deletes, secret leaks, and shell-wrapper bypasses.
- **Repo Starter Kit (`starter/` + `scripts/bootstrap.py` + `scripts/validate_swe_os.py`):**
  - Scaffolds root `AGENTS.md`, flat `.agents/rules/`, read-only `.agents/agents/{self-critic,research-synthesizer}.md`, `.githooks/commit-msg`, `.github/PULL_REQUEST_TEMPLATE.md`, and `docs/{engineering,adr,research}/`.

---

## 4 Ways to Reuse

### 1. Install as a Global Antigravity Plugin (Recommended for All Repos)
Place this repository inside `~/.gemini/config/plugins/antigravity-swe-os` (or install via `agy plugin install https://github.com/josaum/antigravity-swe-os`).
Every workspace automatically inherits the universal `rules/AGENTS.md`, `hooks.json`, and all 9 skills, while repo-local `.agents/` rules always take higher priority.

### 2. Mount Per-Repository via `.agents/plugins.json`
Add `.agents/plugins.json` in any repository pointing to your local clone of this plugin:
```json
{
  "entries": [
    { "path": "~/path/to/antigravity-swe-os" }
  ]
}
```

### 3. Bootstrap Any Repository in One Command
```bash
python3 scripts/bootstrap.py \
  --target /path/to/your-repo \
  --name "My Project" \
  --description "One-line project summary" \
  --author "Your Name" \
  --attribution solo \
  --vendor-skills
```
Add `--dry-run` to preview without writing. Existing files are never overwritten unless `--force` is passed.

Then verify the bootstrapped repository and optionally activate the Conventional Commits git hook:
```bash
cd /path/to/your-repo
python3 .agents/scripts/validate_swe_os.py --strict
git config core.hooksPath .githooks
```

### 4. Invoke `/bootstrap-engineering-os` Inside Any Antigravity Chat
Once the `bootstrap-engineering-os` skill is saved in your Antigravity account or loaded via the plugin, ask Antigravity in any new repository:
> `/bootstrap-engineering-os set up the 3-tier SWE OS for this repository`

---

## Self-Verification

```bash
pytest tests/ -v
```

## License

MIT — see [LICENSE](LICENSE).
