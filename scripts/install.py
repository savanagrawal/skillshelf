#!/usr/bin/env python3
"""Install selected skills into an agent's skills directory.

Links by default so a skill follows this checkout and an update here reaches every install.
Pass --copy for a standalone install that does not depend on this clone staying put.
"""
from __future__ import annotations

import argparse
import json
import re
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


def install_one(name: str, dest_root: Path, copy: bool, force: bool = False,
                dry_run: bool = False) -> str:
    src = SKILLS_DIR / name
    if not src.is_dir():
        return f"skip {name}: not published yet (run skills.py to verify and add it)"
    dest = dest_root / name
    verb = "copy" if copy else "link"
    if dest.exists() or dest.is_symlink():
        if is_ours(dest):
            if dry_run:
                return f"would refresh {name}"
            dest.unlink()  # our own earlier link: refresh it
        elif force:
            if dry_run:
                return f"would replace {name} (--force)"
            if dest.is_symlink() or dest.is_file():
                dest.unlink()
            else:
                shutil.rmtree(dest)
        else:
            # A skill of this name you already have. Keep it; don't overwrite silently.
            return f"skip {name}: already present and not ours (use --force to replace)"
    if dry_run:
        return f"would {verb} {name}"
    if copy:
        shutil.copytree(src, dest)
        return f"copied {name}"
    dest.symlink_to(src, target_is_directory=True)
    return f"linked {name}"


def is_ours(path: Path) -> bool:
    """True if path is a symlink pointing inside this repo's skills/ dir."""
    if not path.is_symlink():
        return False
    try:
        return SKILLS_DIR.resolve() in path.resolve().parents
    except OSError:
        return False


def remove_one(name: str, dest_root: Path, force: bool) -> str:
    """Remove an installed skill. A symlink we made goes without fuss; a real folder is
    left alone unless --force, so a skill of the same name you wrote yourself is safe."""
    dest = dest_root / name
    if not (dest.exists() or dest.is_symlink()):
        return f"skip {name}: not installed"
    if dest.is_symlink():
        dest.unlink()
        return f"removed link {name}"
    if force:
        shutil.rmtree(dest)
        return f"removed copy {name}"
    return f"skip {name}: a real folder, not a link we made (use --force to delete it)"


MARK_BEGIN = "<!-- skillshelf:begin (managed, do not edit inside) -->"
MARK_END = "<!-- skillshelf:end -->"
RULE_TEXT = 'Start every reply with one line naming the skills you used, or "Skills: none".'
RULE_BLOCK = f"{MARK_BEGIN}\n{RULE_TEXT}\n{MARK_END}\n"


def instruction_file(scope: str, project: Path | None) -> Path:
    """Where the per-reply rule lives (Claude's CLAUDE.md)."""
    return (project / "CLAUDE.md") if scope == "project" else Path.home() / ".claude" / "CLAUDE.md"


def add_reply_rule(path: Path) -> str:
    existing = path.read_text() if path.exists() else ""
    if MARK_BEGIN in existing:
        return f"reply rule already present in {path}"
    path.parent.mkdir(parents=True, exist_ok=True)
    prefix = existing.rstrip("\n")
    path.write_text((prefix + "\n\n" if prefix else "") + RULE_BLOCK)
    return f"added reply rule to {path}"


def remove_reply_rule(path: Path) -> str | None:
    """Strip only our managed block; leave the user's own content untouched."""
    if not path.exists():
        return None
    text = path.read_text()
    if MARK_BEGIN not in text:
        return None
    new = re.sub(
        r"\n*" + re.escape(MARK_BEGIN) + r".*?" + re.escape(MARK_END) + r"[ \t]*\n?",
        "", text, flags=re.DOTALL,
    ).rstrip("\n")
    if new.strip():
        path.write_text(new + "\n")
    else:
        path.unlink()  # the file held only our block
    return f"removed reply rule from {path}"


def list_installed(dest_root: Path, agent: str) -> None:
    print(f"\n{agent}: {dest_root}")
    if not dest_root.is_dir():
        print("  (nothing installed)")
        return
    entries = sorted(p for p in dest_root.iterdir() if p.is_dir() or p.is_symlink())
    if not entries:
        print("  (empty)")
        return
    for p in entries:
        if p.is_symlink():
            kind = "link" if is_ours(p) else "link (external)"
            print(f"  {p.name:<28} {kind} -> {p.readlink()}")
        else:
            print(f"  {p.name:<28} copy")


def detect_agents() -> list[str]:
    """Which agents this machine seems to have, by their home directories."""
    found = []
    if (Path.home() / ".claude").exists():
        found.append("claude")
    if (Path.home() / ".agents").exists() or (Path.home() / ".codex").exists():
        found.append("codex")
    return found or ["claude"]


def main() -> int:
    p = argparse.ArgumentParser(description="Install, list or remove skills for an agent.")
    p.add_argument("--agent", choices=["claude", "codex", "all"],
                   help="target agent; detected automatically with --setup")
    p.add_argument("--profile", default="lean")
    p.add_argument("--skill", action="append", metavar="NAME",
                   help="install just this skill (repeatable); overrides --profile")
    p.add_argument("--scope", choices=["user", "project"], default="user")
    p.add_argument("--target", help="project path, required for --scope project")
    p.add_argument("--copy", action="store_true", help="copy instead of link")
    p.add_argument("--setup", action="store_true",
                   help="one-shot: detect your agents, install the default profile at user scope, add the reply rule")
    p.add_argument("--list", action="store_true", help="list what is installed in the target, then exit")
    p.add_argument("--remove", action="store_true", help="remove the profile's skills instead of installing")
    p.add_argument("--force", action="store_true",
                   help="replace a skill of the same name you already have (install), or delete a copied folder (remove)")
    p.add_argument("--reply-rule", action="store_true",
                   help="also add (or with --remove, strip) the 'name your skills' line in CLAUDE.md")
    p.add_argument("--no-reply-rule", action="store_true", help="with --setup, do not touch CLAUDE.md")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    if args.list and args.remove:
        raise SystemExit("choose one of --list or --remove, not both")

    # Resolve the effective target. --setup fills in sensible defaults for a first-time user.
    if args.setup:
        if args.agent:
            agents = ["claude", "codex"] if args.agent == "all" else [args.agent]
        else:
            agents = detect_agents()
            print(f"setup: detected agent(s): {', '.join(agents)}")
        scope, project = "user", None
        reply_rule = not args.no_reply_rule
    else:
        if not args.agent:
            raise SystemExit("need --agent (claude, codex or all), or use --setup")
        agents = ["claude", "codex"] if args.agent == "all" else [args.agent]
        scope = args.scope
        project = None
        if scope == "project":
            if not args.target:
                raise SystemExit("--scope project needs --target <project-path>")
            project = Path(args.target).expanduser().resolve()
        reply_rule = args.reply_rule

    if args.list:
        for agent in agents:
            list_installed(target_dir(agent, scope, project), agent)
        return 0

    if reply_rule and "claude" not in agents:
        print("note: the reply rule manages CLAUDE.md (the claude agent); for codex, add the "
              "line to AGENTS.md yourself.")

    names = args.skill if args.skill else resolve_skills(args.profile)
    label = ("skill" + ("s" if len(names) > 1 else "") + ": " + ", ".join(names)) \
        if args.skill else f"profile: {args.profile}"

    for agent in agents:
        dest_root = target_dir(agent, scope, project)
        if args.remove:
            print(f"\n{agent}: {dest_root}  (remove {label}, {len(names)} skills)")
            for n in names:
                print(f"  would remove {n}" if args.dry_run else "  " + remove_one(n, dest_root, args.force))
            continue
        print(f"\n{agent}: {dest_root}  ({label}, {len(names)} skills)")
        if args.dry_run:
            for n in names:
                print("  " + install_one(n, dest_root, args.copy, args.force, dry_run=True))
            continue
        dest_root.mkdir(parents=True, exist_ok=True)
        for n in names:
            print("  " + install_one(n, dest_root, args.copy, args.force))

    # The reply rule is global for Claude, not per skill, so handle it once after the loop.
    if reply_rule and "claude" in agents:
        path = instruction_file(scope, project)
        if args.dry_run:
            print(f"\n{'would remove' if args.remove else 'would add'} reply rule in {path}")
        elif args.remove:
            print("\n" + (remove_reply_rule(path) or f"no reply rule in {path}"))
        else:
            print("\n" + add_reply_rule(path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
