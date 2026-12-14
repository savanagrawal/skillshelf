#!/usr/bin/env python3
"""Manage the skills in this repo: validate, list, check for upstream updates, add, update.

Pins are deliberate. check-updates only reports; add and update change files and rewrite
the manifest, so provenance stays recorded rather than drifting.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
MANIFEST = ROOT / "manifests" / "skills.json"
PROFILES = ROOT / "manifests" / "profiles.json"

LICENCE_FILENAMES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "COPYING")

# Per-agent adapter files, keyed by their path under a skill folder. An adapter
# present on disk means the skill targets that agent, so the manifest's "agents"
# list must name it. The reverse does not hold: claude and codex are supported
# through the portable SKILL.md alone, so an agent may be listed without an
# adapter of its own.
ADAPTER_AGENTS = {"agents/openai.yaml": "codex", "agents/gemini.toml": "gemini"}


def load_manifest() -> dict:
    return json.loads(MANIFEST.read_text())


def save_manifest(data: dict) -> None:
    MANIFEST.write_text(json.dumps(data, indent=2) + "\n")


def find_skill(data: dict, name: str) -> dict | None:
    for s in data["skills"]:
        if s["name"] == name:
            return s
    return None


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def skill_files(folder: Path) -> dict[str, str]:
    """Hash every file under a skill folder, keyed by path relative to the folder."""
    out: dict[str, str] = {}
    for p in sorted(folder.rglob("*")):
        if p.is_file():
            out[str(p.relative_to(folder))] = sha256_file(p)
    return out


def parse_frontmatter(skill_md: Path) -> dict:
    text = skill_md.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return {}
    fields: dict[str, str] = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if km:
            fields[km.group(1)] = km.group(2).strip()
    return fields


def read_description(skill_md: Path) -> str:
    """Return a skill's full description, handling YAML folded/literal blocks.

    parse_frontmatter only keeps the key line, so for a `description: >` block it
    returns just ">". Routing and overlap work needs the real text, so collect the
    indented continuation lines up to the next top-level key.
    """
    text = skill_md.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return ""
    fm = m.group(1)
    dm = re.search(r"^description:\s*(.*)$", fm, re.MULTILINE)
    if not dm:
        return ""
    first = dm.group(1).strip()
    if first and first not in (">", "|", ">-", "|-", ">+", "|+"):
        return first
    out: list[str] = []
    started = False
    for line in fm.splitlines():
        if re.match(r"^description:\s*", line):
            started = True
            continue
        if started:
            if re.match(r"^[A-Za-z0-9_-]+:", line):  # next top-level key
                break
            out.append(line.strip())
    return " ".join(x for x in out if x).strip()


def git(*args: str, cwd: Path | None = None) -> str:
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True, capture_output=True, text=True
    ).stdout.strip()


# --- commands ---------------------------------------------------------------


def cmd_validate(_: argparse.Namespace) -> int:
    data = load_manifest()
    errors: list[str] = []
    warnings: list[str] = []
    names = {s["name"] for s in data["skills"]}

    for s in data["skills"]:
        name = s["name"]
        folder = SKILLS_DIR / name

        if s.get("owner_type") == "third_party" and s.get("status") == "ship":
            if not s.get("licence") or s["licence"] == "UNKNOWN":
                errors.append(f"{name}: shipped third-party skill has no known licence")

        if not s.get("verified"):
            warnings.append(f"{name}: not verified yet, no files published")
            continue

        if not folder.is_dir():
            errors.append(f"{name}: verified but skills/{name}/ is missing")
            continue

        skill_md = folder / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{name}: no SKILL.md")
        else:
            fm = parse_frontmatter(skill_md)
            if not fm.get("name"):
                errors.append(f"{name}: SKILL.md frontmatter missing 'name'")
            if not fm.get("description"):
                errors.append(f"{name}: SKILL.md frontmatter missing 'description'")

        if s.get("owner_type") == "third_party":
            if not any((folder / fn).is_file() for fn in LICENCE_FILENAMES):
                errors.append(f"{name}: third-party skill has no LICENSE file")

        recorded = s.get("files") or {}
        actual = skill_files(folder)
        for rel, h in recorded.items():
            if rel not in actual:
                errors.append(f"{name}: recorded file missing: {rel}")
            elif actual[rel] != h:
                errors.append(f"{name}: file changed since pinned: {rel}")
        for rel in actual:
            if rel not in recorded:
                errors.append(f"{name}: unrecorded file on disk: {rel}")

        agents = s.get("agents") or []
        for adapter, agent in ADAPTER_AGENTS.items():
            if adapter in actual and agent not in agents:
                errors.append(f"{name}: has {adapter} but agents is missing '{agent}'")

    profiles = json.loads(PROFILES.read_text())
    for pname, members in profiles["profiles"].items():
        for m in members:
            if m not in names:
                errors.append(f"profile '{pname}' references unknown skill '{m}'")

    for w in warnings:
        print(f"warn: {w}")
    for e in errors:
        print(f"error: {e}")
    if errors:
        print(f"\n{len(errors)} error(s).")
        return 1
    print(f"\nok: {len(data['skills'])} skills, {len(warnings)} not yet verified.")
    return 0


def cmd_list(_: argparse.Namespace) -> int:
    """Print the catalog grouped by category. Categories are for humans and profiles;
    an agent still selects by each skill's description, not by this grouping."""
    data = load_manifest()
    by_cat: dict[str, list[dict]] = {}
    for s in data["skills"]:
        by_cat.setdefault(s.get("category", "misc"), []).append(s)
    w = max((len(s["name"]) for s in data["skills"]), default=4)
    for cat in sorted(by_cat):
        print(f"\n[{cat}]")
        for s in sorted(by_cat[cat], key=lambda s: s["name"]):
            src = "own" if s.get("owner_type") == "owned" else (
                s.get("upstream_repository") or "").replace("https://github.com/", "")
            print(f"  {s['name']:<{w}}  {s.get('status',''):<7}  {s.get('licence',''):<11}  {src}")
    return 0


PHASE_ORDER = ["understand", "plan", "produce", "review"]
ROUTING_TABLE = SKILLS_DIR / "skill-router" / "references" / "routing-table.md"


def render_routing_table(data: dict) -> str:
    """Render the routing table as markdown, grouped by phase.

    The skill-router skill ships this text as a bundled file so it works wherever the
    skill is installed, not only inside this clone. One renderer feeds both the file and
    `route`'s stdout, so they can never disagree.
    """
    by_phase: dict[str, list[dict]] = {ph: [] for ph in PHASE_ORDER}
    for s in data["skills"]:
        if s["name"] == "skill-router" or not s.get("verified"):
            continue
        for ph in s.get("phase", []):
            by_phase.setdefault(ph, []).append(s)

    lines = [
        "# Routing table",
        "",
        "Generated from `manifests/skills.json` by `python3 scripts/skills.py route --write`.",
        "Do not edit by hand: change the routing fields in the manifest and regenerate.",
        "",
        'Pick one skill per lens. Skills that list each other under "conflicts" do the same',
        "job, so choose one. Order by phase: plan, produce, then review.",
    ]
    for ph in PHASE_ORDER:
        items = by_phase.get(ph, [])
        if not items:
            continue
        lines.append("")
        lines.append(f"## {ph}")
        for s in sorted(items, key=lambda s: (s.get("intent", ""), s["name"])):
            overlay = " [overlay]" if s.get("overlay") else ""
            bits = []
            if s.get("when_not"):
                bits.append(f"not when: {s['when_not']}")
            if s.get("conflicts_with"):
                bits.append(f"conflicts: {', '.join(s['conflicts_with'])}")
            suffix = (" - " + " | ".join(bits)) if bits else ""
            lines.append(f"- **{s['name']}** ({s.get('intent', '')}){overlay}{suffix}")
    return "\n".join(lines) + "\n"


def cmd_route(args: argparse.Namespace) -> int:
    """Print the routing table, or with --write refresh the skill's bundled copy.

    The table lists every candidate per phase with its intent, when-not line, overlay flag
    and conflicts; it does not choose. The agent reads it, picks one skill per lens,
    resolves conflicts and sequences them. See the skill-router skill.
    """
    data = load_manifest()
    text = render_routing_table(data)
    if getattr(args, "write", False):
        ROUTING_TABLE.parent.mkdir(parents=True, exist_ok=True)
        ROUTING_TABLE.write_text(text)
        # Re-pin skill-router: the bundled table is one of its files, so its hash moved.
        router = find_skill(data, "skill-router")
        if router is not None:
            router["files"] = skill_files(SKILLS_DIR / "skill-router")
            save_manifest(data)
        print(f"wrote {ROUTING_TABLE.relative_to(ROOT)} and re-pinned skill-router.")
        return 0
    print(text)
    return 0


def cmd_check_updates(_: argparse.Namespace) -> int:
    data = load_manifest()
    any_behind = False
    for s in data["skills"]:
        repo = s.get("upstream_repository")
        if not repo:
            continue
        pinned = s.get("upstream_ref")
        try:
            head = git("ls-remote", repo, "HEAD").split()[0]
        except Exception as exc:  # network or missing git: report, do not fail hard
            print(f"{s['name']}: could not reach {repo} ({exc})")
            continue
        if not pinned:
            print(f"{s['name']}: no pin recorded; upstream HEAD is {head[:8]}")
            any_behind = True
        elif not head.startswith(pinned):
            print(f"{s['name']}: pinned {pinned}, upstream HEAD {head[:8]} (review before updating)")
            any_behind = True
    if not any_behind:
        print("all pinned skills are at or ahead of their recorded upstream.")
    return 0


def _checkout(repo: str, ref: str | None, dest: Path) -> str:
    """Clone repo into dest, checkout ref (or default HEAD), return the full commit sha."""
    git("clone", "--no-checkout", "--filter=blob:none", repo, str(dest))
    if ref:
        git("fetch", "--depth", "1", "origin", ref, cwd=dest)
        git("checkout", ref, cwd=dest)
    else:
        git("checkout", "HEAD", cwd=dest)
    return git("rev-parse", "HEAD", cwd=dest)


def _copy_skill(src: Path, name: str) -> Path:
    dest = SKILLS_DIR / name
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(src, dest, ignore=shutil.ignore_patterns(".git"))
    return dest


def cmd_add(args: argparse.Namespace) -> int:
    data = load_manifest()
    name = args.name or Path(args.path).name
    if find_skill(data, name):
        print(f"error: a skill named '{name}' is already in the manifest")
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        clone = Path(tmp) / "repo"
        sha = _checkout(args.repo, args.ref, clone)
        src = clone / args.path
        if not (src / "SKILL.md").is_file():
            print(f"error: {args.path}/SKILL.md not found in {args.repo}@{sha[:8]}")
            return 1
        dest = _copy_skill(src, name)
        for fn in LICENCE_FILENAMES:
            up = clone / fn
            if up.is_file() and not (dest / fn).is_file():
                shutil.copy2(up, dest / fn)
        entry = {
            "name": name, "status": "ship", "owner_type": "third_party",
            "upstream_repository": args.repo, "upstream_path": args.path,
            "upstream_ref": sha, "licence": args.licence, "licence_holder": args.holder,
            "agents": ["claude", "codex"], "verified": False,
            "category": args.category, "phase": args.phase, "intent": args.intent or name,
            "overlay": False, "when_not": args.when_not or "", "conflicts_with": args.conflicts,
            "snapshot_sha256": None, "files": skill_files(dest), "notes": args.notes or "",
        }
    data["skills"].append(entry)
    save_manifest(data)
    print(f"added {name} from {args.repo}@{entry['upstream_ref'][:8]} ({args.licence}), "
          f"routed to phase {', '.join(args.phase)} as '{entry['intent']}'.")
    print("It is unverified, so it stays out of the routing table until you review its files, "
          "confirm the LICENSE, add a row to THIRD_PARTY.md, set \"verified\": true, "
          "then run: python3 scripts/skills.py route --write")
    print(f"to use it in an agent: python3 scripts/install.py --agent claude --skill {name}")
    return 0


def cmd_update(args: argparse.Namespace) -> int:
    data = load_manifest()
    s = find_skill(data, args.name)
    if not s:
        print(f"error: no skill named '{args.name}'")
        return 1
    if not s.get("upstream_repository"):
        print(f"error: {args.name} has no upstream to update from")
        return 1
    ref = args.ref or s.get("upstream_ref")
    with tempfile.TemporaryDirectory() as tmp:
        clone = Path(tmp) / "repo"
        sha = _checkout(s["upstream_repository"], args.ref, clone)
        src = clone / (s.get("upstream_path") or ".")
        new_files = skill_files(src)
        old_files = s.get("files") or {}
        changed = [f for f in new_files if old_files.get(f) != new_files[f]]
        removed = [f for f in old_files if f not in new_files]
        print(f"{args.name}: {s.get('upstream_ref')} -> {sha[:8]}")
        for f in changed:
            print(f"  changed: {f}")
        for f in removed:
            print(f"  removed: {f}")
        if not changed and not removed and (sha.startswith(ref or "") or args.ref is None):
            print("  no file changes.")
        if not args.yes:
            print("\nRe-run with --yes to write these changes and re-pin. "
                  "Confirm the licence has not changed first.")
            return 0
        dest = _copy_skill(src, args.name)
        for fn in LICENCE_FILENAMES:
            up = clone / fn
            if up.is_file():
                shutil.copy2(up, dest / fn)
        s["upstream_ref"] = sha
        s["files"] = skill_files(dest)
        s["verified"] = True
    save_manifest(data)
    print(f"updated {args.name} and re-pinned to {sha[:8]}.")
    return 0


_STOP = set((
    "a an the of to for and or in on with use used using when not this that it its your you "
    "user who what how do does make build help review check into from each per via at as be is "
    "are then them they their about any all more most into out over under"
).split())


def _desc_tokens(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 3 and w not in _STOP}


def cmd_lint(args: argparse.Namespace) -> int:
    """Flag skills whose trigger descriptions overlap, so they can be deduplicated.

    A heuristic, not proof: high overlap means two skills may compete for the same tasks.
    """
    data = load_manifest()
    descs: dict[str, set[str]] = {}
    for s in data["skills"]:
        if not s.get("verified"):
            continue
        # skill-router's description spans every domain by design, so it would flag
        # against everything; it is not a peer competing for the same tasks.
        if s["name"] == "skill-router":
            continue
        smd = SKILLS_DIR / s["name"] / "SKILL.md"
        if smd.is_file():
            descs[s["name"]] = _desc_tokens(read_description(smd))
    names = sorted(descs)
    flagged = 0
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            sa, sb = descs[a], descs[b]
            if not sa or not sb:
                continue
            jac = len(sa & sb) / len(sa | sb)
            if jac >= args.threshold:
                flagged += 1
                print(f"overlap {jac:.2f}  {a} <-> {b}  shared: {', '.join(sorted(sa & sb)[:8])}")
    print(f"\n{flagged} overlapping pair(s) at threshold {args.threshold}." if flagged
          else f"no description overlap at or above {args.threshold}.")
    return 1 if (flagged and args.fail) else 0


def main() -> int:
    p = argparse.ArgumentParser(description="Manage skillshelf.")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("validate", help="check files, hashes, licences and profiles")
    sub.add_parser("list", help="print the catalog from the manifest")
    sub.add_parser("check-updates", help="report pins behind upstream (read-only)")

    rt = sub.add_parser("route", help="print the routing table (phases x skills) for picking skills")
    rt.add_argument("--write", action="store_true",
                    help="refresh the skill-router bundled routing-table.md and re-pin it")

    ln = sub.add_parser("lint", help="flag skills whose descriptions overlap")
    ln.add_argument("--threshold", type=float, default=0.35, help="Jaccard overlap to flag")
    ln.add_argument("--fail", action="store_true", help="exit non-zero if any pair is flagged")

    a = sub.add_parser("add", help="import a skill from a GitHub repo")
    a.add_argument("repo", help="e.g. https://github.com/owner/repo")
    a.add_argument("path", help="path to the skill folder inside the repo")
    a.add_argument("--ref", help="commit or tag to pin (default: upstream HEAD)")
    a.add_argument("--licence", required=True, help="SPDX id, e.g. MIT")
    a.add_argument("--holder", help="copyright holder")
    a.add_argument("--name", help="local name (default: the folder name)")
    a.add_argument("--notes", help="manifest note")
    a.add_argument("--category", default="misc", help="catalog group, e.g. design, engineering")
    a.add_argument("--phase", nargs="+", default=["produce"], choices=PHASE_ORDER,
                   metavar="PHASE", help="router phase(s): understand plan produce review")
    a.add_argument("--intent", help="router intent slug (default: the skill name)")
    a.add_argument("--conflicts", nargs="*", default=[], metavar="SKILL",
                   help="skills that do the same job; keep symmetric in the manifest")
    a.add_argument("--when-not", dest="when_not", default="",
                   help="one line: when NOT to use this skill")

    u = sub.add_parser("update", help="re-fetch a skill and re-pin")
    u.add_argument("name")
    u.add_argument("--ref", help="commit or tag to update to (default: upstream HEAD)")
    u.add_argument("--yes", action="store_true", help="write the changes, not just preview")

    args = p.parse_args()
    return {
        "validate": cmd_validate, "list": cmd_list, "check-updates": cmd_check_updates,
        "route": cmd_route, "lint": cmd_lint, "add": cmd_add, "update": cmd_update,
    }[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
