#!/usr/bin/env python3
"""Install selected skills into an agent's skills directory.

Links by default so a skill follows this checkout and an update here reaches every install.
Pass --copy for a standalone install that does not depend on this clone staying put.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
MANIFEST = ROOT / "manifests" / "skills.json"
PROFILES = ROOT / "manifests" / "profiles.json"


def target_dir(agent: str, scope: str, project: Path | None) -> Path:
    home = Path.home()
    if agent == "claude":
        return (project / ".claude" / "skills") if scope == "project" else home / ".claude" / "skills"
    if agent == "codex":
        # Codex reads linked skills from ~/.agents/skills regardless of scope.
        return home / ".agents" / "skills"
    raise SystemExit(f"unknown agent: {agent}")


def resolve_skills(profile: str) -> list[str]:
    profiles = json.loads(PROFILES.read_text())["profiles"]
    if profile not in profiles:
        raise SystemExit(f"unknown profile '{profile}'. choices: {', '.join(profiles)}")
    return profiles[profile]


def install_one(name: str, dest_root: Path, copy: bool) -> str:
    src = SKILLS_DIR / name
    if not src.is_dir():
        return f"skip {name}: not published yet (run skills.py to verify and add it)"
    dest = dest_root / name
    if dest.exists() or dest.is_symlink():
        if dest.is_symlink() or dest.is_file():
            dest.unlink()
        else:
            shutil.rmtree(dest)
    if copy:
        shutil.copytree(src, dest)
        return f"copied {name}"
    dest.symlink_to(src, target_is_directory=True)
    return f"linked {name}"


def main() -> int:
    p = argparse.ArgumentParser(description="Install skills into an agent.")
    p.add_argument("--agent", choices=["claude", "codex", "all"], required=True)
    p.add_argument("--profile", default="lean")
    p.add_argument("--scope", choices=["user", "project"], default="user")
    p.add_argument("--target", help="project path, required for --scope project")
    p.add_argument("--copy", action="store_true", help="copy instead of link")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    project = None
    if args.scope == "project":
        if not args.target:
            raise SystemExit("--scope project needs --target <project-path>")
        project = Path(args.target).expanduser().resolve()

    agents = ["claude", "codex"] if args.agent == "all" else [args.agent]
    names = resolve_skills(args.profile)

    for agent in agents:
        dest_root = target_dir(agent, args.scope, project)
        print(f"\n{agent}: {dest_root}  (profile: {args.profile}, {len(names)} skills)")
        if args.dry_run:
            for n in names:
                print(f"  would install {n}")
            continue
        dest_root.mkdir(parents=True, exist_ok=True)
        for n in names:
            print("  " + install_one(n, dest_root, args.copy))
    return 0


if __name__ == "__main__":
    sys.exit(main())
