#!/usr/bin/env python3
"""Scaffold a new, original skill from templates/skill-template and register it.

For skills you write yourself. To import an existing skill from GitHub, use
scripts/skills.py add instead, so its provenance and licence are recorded.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
TEMPLATE = ROOT / "templates" / "skill-template"
MANIFEST = ROOT / "manifests" / "skills.json"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    p = argparse.ArgumentParser(description="Scaffold a new skill.")
    p.add_argument("name", help="lowercase-with-hyphens")
    p.add_argument("--holder", help="copyright holder for the manifest")
    p.add_argument("--category", default="misc", help="catalog group, e.g. design, engineering")
    p.add_argument("--phase", nargs="+", default=["produce"],
                   choices=["understand", "plan", "produce", "review"],
                   metavar="PHASE", help="router phase(s): understand plan produce review")
    p.add_argument("--intent", help="router intent slug (default: the skill name)")
    p.add_argument("--conflicts", nargs="*", default=[], metavar="SKILL",
                   help="skills that do the same job; keep symmetric in the manifest")
    p.add_argument("--when-not", dest="when_not", default="",
                   help="one line: when NOT to use this skill")
    args = p.parse_args()

    name = args.name
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
        raise SystemExit("name must be lowercase letters, digits and hyphens")

    dest = SKILLS_DIR / name
    if dest.exists():
        raise SystemExit(f"skills/{name}/ already exists")

    shutil.copytree(TEMPLATE, dest)
    skill_md = dest / "SKILL.md"
    text = skill_md.read_text().replace("REPLACE-WITH-SKILL-NAME", name)
    skill_md.write_text(text)

    files = {
        str(f.relative_to(dest)): sha256_file(f)
        for f in sorted(dest.rglob("*")) if f.is_file()
    }
    data = json.loads(MANIFEST.read_text())
    if any(s["name"] == name for s in data["skills"]):
        raise SystemExit(f"'{name}' is already in the manifest")
    data["skills"].append({
        "name": name, "status": "ship", "owner_type": "owned",
        "upstream_repository": None, "upstream_path": None, "upstream_ref": None,
        "licence": "MIT", "licence_holder": args.holder, "agents": ["claude", "codex"],
        "verified": False, "snapshot_sha256": None, "files": files, "notes": "original work",
        "category": args.category,
        "phase": args.phase, "intent": args.intent or name,
        "overlay": False, "when_not": args.when_not, "conflicts_with": args.conflicts,
    })
    MANIFEST.write_text(json.dumps(data, indent=2) + "\n")

    print(f"created skills/{name}/ and added it to the manifest "
          f"(phase {', '.join(args.phase)}, intent '{args.intent or name}').")
    print(f"next: write {skill_md.relative_to(ROOT)} (the description is the trigger; "
          f"see docs/authoring.md), then run scripts/skills.py validate.")
    print("it starts unverified, so it stays out of the routing table until you set "
          "\"verified\": true and run: python3 scripts/skills.py route --write")
    print(f"to use it in an agent once written: "
          f"python3 scripts/install.py --agent claude --skill {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
