"""Checks on the manifests that run in CI. These do not touch the network."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import skills as skills_cli  # noqa: E402

MANIFEST = json.loads((ROOT / "manifests" / "skills.json").read_text())
PROFILES = json.loads((ROOT / "manifests" / "profiles.json").read_text())

SKILL_NAMES = {s["name"] for s in MANIFEST["skills"]}
REQUIRED_FIELDS = {"name", "status", "owner_type", "licence", "verified", "files", "agents",
                   "category", "phase", "intent"}
PHASES = {"understand", "plan", "produce", "review"}


def test_skill_entries_have_required_fields():
    for s in MANIFEST["skills"]:
        missing = REQUIRED_FIELDS - set(s)
        assert not missing, f"{s.get('name')} missing fields: {missing}"


def test_skill_names_are_unique():
    names = [s["name"] for s in MANIFEST["skills"]]
    assert len(names) == len(set(names)), "duplicate skill name in manifest"


def test_shipped_third_party_skills_have_a_licence():
    for s in MANIFEST["skills"]:
        if s["owner_type"] == "third_party" and s["status"] == "ship":
            assert s["licence"] and s["licence"] != "UNKNOWN", (
                f"{s['name']}: shipped third-party skill needs a known licence")


def test_third_party_skills_record_an_upstream_unless_held():
    for s in MANIFEST["skills"]:
        if s["owner_type"] == "third_party" and s["status"] == "ship":
            assert s.get("upstream_repository"), (
                f"{s['name']}: shipped third-party skill needs an upstream repository")


def test_verified_skills_have_valid_routing():
    for s in MANIFEST["skills"]:
        if not s.get("verified"):
            continue
        name = s["name"]
        assert isinstance(s.get("phase"), list) and s["phase"], f"{name}: needs a non-empty phase list"
        bad = set(s["phase"]) - PHASES
        assert not bad, f"{name}: unknown phase(s) {bad}"
        assert isinstance(s.get("intent"), str) and s["intent"], f"{name}: needs an intent"
        assert isinstance(s.get("overlay", False), bool), f"{name}: overlay must be a bool"
        assert isinstance(s.get("conflicts_with", []), list), f"{name}: conflicts_with must be a list"


def test_conflicts_reference_known_skills():
    for s in MANIFEST["skills"]:
        for c in s.get("conflicts_with", []):
            assert c in SKILL_NAMES, f"{s['name']}: conflicts_with unknown skill '{c}'"
            assert c != s["name"], f"{s['name']}: cannot conflict with itself"


def test_routing_table_matches_manifest():
    # The bundled table ships with skill-router so it works outside this clone; guard against
    # it drifting from the routing fields. Fix a failure with: python3 scripts/skills.py route --write
    table = ROOT / "skills" / "skill-router" / "references" / "routing-table.md"
    assert table.is_file(), "skill-router routing-table.md missing; run: python3 scripts/skills.py route --write"
    expected = skills_cli.render_routing_table(skills_cli.load_manifest())
    assert table.read_text() == expected, (
        "routing-table.md is stale; run: python3 scripts/skills.py route --write")


def test_conflicts_are_symmetric():
    conf = {s["name"]: set(s.get("conflicts_with", [])) for s in MANIFEST["skills"]}
    for name, others in conf.items():
        for o in others:
            assert name in conf.get(o, set()), f"{name} conflicts with {o}, but {o} does not list {name}"


def test_profiles_reference_known_skills():
    for pname, members in PROFILES["profiles"].items():
        for m in members:
            assert m in SKILL_NAMES, f"profile '{pname}' references unknown skill '{m}'"


def test_default_profile_exists():
    assert PROFILES["default"] in PROFILES["profiles"]


def test_unshipped_skills_are_not_in_profiles():
    unshipped = {s["name"] for s in MANIFEST["skills"] if s["status"] in ("hold", "pointer")}
    in_profiles = {m for members in PROFILES["profiles"].values() for m in members}
    assert not (unshipped & in_profiles), f"unshipped skills in a profile: {unshipped & in_profiles}"


# Runnable without pytest: `python3 tests/test_manifest.py`.
if __name__ == "__main__":
    import sys

    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"pass: {fn.__name__}")
        except AssertionError as exc:
            failed += 1
            print(f"FAIL: {fn.__name__}: {exc}")
    print(f"\n{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)
