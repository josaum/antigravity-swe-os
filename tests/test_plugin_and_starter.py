"""End-to-end verification tests for antigravity-swe-os plugin & starter kit."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN_REPO_TERMS = re.compile(
    r"\b(jcube|tailflow|event_jepa_cube|event-jepa-cube|mycelia|gho-bradesco|v63_preflight|v5_postmortem)\b",
    re.IGNORECASE,
)


def test_plugin_manifest_valid() -> None:
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    assert manifest["name"] == "antigravity-swe-os"
    assert manifest["repository"]["url"].startswith("https://")


def test_hooks_json_and_script_exists() -> None:
    hooks = json.loads((ROOT / "hooks.json").read_text(encoding="utf-8"))
    pre = hooks["hooks"]["PreToolUse"]
    assert len(pre) == 2
    assert (ROOT / "scripts" / "pre_tool_guard.py").is_file()


def test_rules_agents_md_concise() -> None:
    agents = ROOT / "rules" / "AGENTS.md"
    assert agents.is_file()
    raw = agents.read_bytes()
    assert len(raw) <= 8192
    assert not raw.decode("utf-8").lstrip().startswith("---\n")


def test_all_skills_and_references_valid() -> None:
    expected_skills = {
        "bootstrap-engineering-os",
        "swe-problem-structuring",
        "swe-problem-solving",
        "sota-paper-research",
        "hypothesis-and-discovery",
        "session-and-milestone-ops",
        "adr-and-evolution",
        "self-critic-and-debt",
        "test-and-git-hygiene",
    }
    found = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
    assert found == expected_skills

    link_re = re.compile(r"\[[^\]]+\]\((references/[^)]+)\)")
    for skill_file in sorted((ROOT / "skills").glob("*/SKILL.md")):
        text = skill_file.read_text(encoding="utf-8")
        assert text.startswith("---\n")
        assert f"name: {skill_file.parent.name}" in text
        assert "description:" in text
        for rel in link_re.findall(text):
            assert (skill_file.parent / rel).is_file(), f"Broken link {rel} in {skill_file}"


def test_zero_project_specific_leakage_in_plugin_and_starter() -> None:
    for folder in ["rules", "skills", "scripts", "starter"]:
        for path in sorted((ROOT / folder).rglob("*")):
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8")
            hits = FORBIDDEN_REPO_TERMS.findall(text)
            assert not hits, f"Project-specific leakage in {path.relative_to(ROOT)}: {hits}"


def test_pre_tool_guard_blocks_force_push_main_and_allows_safe_cmd() -> None:
    guard = ROOT / "scripts" / "pre_tool_guard.py"

    denied = subprocess.run(
        [sys.executable, str(guard)],
        input=json.dumps(
            {
                "toolName": "run_command",
                "toolInput": {"CommandLine": "git push --force origin main"},
            }
        ),
        text=True,
        capture_output=True,
        check=True,
    )
    out = json.loads(denied.stdout)
    assert out.get("decision") == "deny"

    allowed = subprocess.run(
        [sys.executable, str(guard)],
        input=json.dumps(
            {
                "toolName": "run_command",
                "toolInput": {"CommandLine": "pytest tests/ -q"},
            }
        ),
        text=True,
        capture_output=True,
        check=True,
    )
    assert json.loads(allowed.stdout) == {}


def test_commit_msg_check_accepts_valid_and_rejects_invalid(tmp_path: Path) -> None:
    checker = ROOT / "scripts" / "commit_msg_check.py"

    good = tmp_path / "good.txt"
    good.write_text("feat(core): add deterministic retry backoff\n", encoding="utf-8")
    r_good = subprocess.run([sys.executable, str(checker), str(good)], capture_output=True, text=True)
    assert r_good.returncode == 0

    bad = tmp_path / "bad.txt"
    bad.write_text("wip stuff\n", encoding="utf-8")
    r_bad = subprocess.run([sys.executable, str(checker), str(bad)], capture_output=True, text=True)
    assert r_bad.returncode != 0


def test_bootstrap_and_strict_validator_end_to_end(tmp_path: Path) -> None:
    repo = tmp_path / "demo-repo"
    repo.mkdir()

    # Dry run creates nothing
    dry = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "bootstrap.py"),
            "--target",
            str(repo),
            "--name",
            "Demo Project",
            "--dry-run",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "PLAN" in dry.stdout
    assert not (repo / "AGENTS.md").exists()

    # Real bootstrap with vendored skills and plugin mount
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "bootstrap.py"),
            "--target",
            str(repo),
            "--name",
            "Demo Project",
            "--description",
            "Demo service with strict invariants.",
            "--author",
            "Jane Doe",
            "--attribution",
            "solo",
            "--vendor-skills",
            "--plugin-path",
            str(ROOT),
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    assert (repo / ".agents" / "plugins.json").is_file()
    assert len(list((repo / ".agents" / "skills").glob("*/SKILL.md"))) == 8

    # Run the installed strict validator inside the newly bootstrapped repo
    val = subprocess.run(
        [
            sys.executable,
            str(repo / ".agents" / "scripts" / "validate_swe_os.py"),
            "--root",
            str(repo),
            "--strict",
            "--json",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    summary = json.loads(val.stdout)
    assert summary["ok"] is True
    assert summary["failed"] == 0
    assert summary["passed"] == summary["total"]
