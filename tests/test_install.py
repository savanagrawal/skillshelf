"""Smoke test for install.py: link, identify, and safely remove, in a tmp dir.

The remove path deletes files, so the point here is the safety rule: a link we made is
removed freely, a real folder is left alone unless --force.
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import install as inst  # noqa: E402


def test_link_identify_and_safe_remove():
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)

        # Link one of our real skills and confirm it is recognised as ours.
        assert inst.install_one("ponytail", dest, copy=False) == "linked ponytail"
        link = dest / "ponytail"
        assert link.is_symlink() and inst.is_ours(link)

        # Removing our link is clean.
        assert inst.remove_one("ponytail", dest, force=False).startswith("removed link")
        assert not link.exists() and not link.is_symlink()

        # A real folder with a colliding name is protected without --force.
        foreign = dest / "ponytail"
        foreign.mkdir()
        assert not inst.is_ours(foreign)
        assert "skip" in inst.remove_one("ponytail", dest, force=False)
        assert foreign.is_dir()

        # --force removes the real folder.
        assert inst.remove_one("ponytail", dest, force=True).startswith("removed copy")
        assert not foreign.exists()

        # Removing something absent is a no-op, not an error.
        assert "not installed" in inst.remove_one("nope", dest, force=False)


def test_install_is_collision_safe():
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)

        # A skill of the same name the user already has (a real folder, not ours).
        mine = dest / "ponytail"
        mine.mkdir()
        (mine / "SKILL.md").write_text("my own ponytail\n")

        # Install must not clobber it; it skips and says so.
        msg = inst.install_one("ponytail", dest, copy=False)
        assert "skip" in msg and "not ours" in msg
        assert (mine / "SKILL.md").read_text() == "my own ponytail\n"

        # --force replaces it with our link.
        assert inst.install_one("ponytail", dest, copy=False, force=True) == "linked ponytail"
        assert (dest / "ponytail").is_symlink() and inst.is_ours(dest / "ponytail")

        # Re-installing our own link just refreshes it (idempotent, no error).
        assert inst.install_one("ponytail", dest, copy=False) == "linked ponytail"


def test_dry_run_preview_matches_real_decision():
    """--dry-run must report what install_one would actually do, not a blind 'would install'.
    The whole point of the preview is to show the collision-safe skip before touching disk."""
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)

        # Nothing there yet: preview says it would link, and does not create anything.
        assert inst.install_one("ponytail", dest, copy=False, dry_run=True) == "would link ponytail"
        assert not (dest / "ponytail").exists()

        # A real folder of the user's: preview must say skip, same as the real run.
        mine = dest / "ponytail"
        mine.mkdir()
        assert "skip" in inst.install_one("ponytail", dest, copy=False, dry_run=True)

        # Our own link: preview says refresh, and leaves the link in place.
        inst.remove_one("ponytail", dest, force=True)
        inst.install_one("ponytail", dest, copy=False)
        assert inst.install_one("ponytail", dest, copy=False, dry_run=True) == "would refresh ponytail"
        assert (dest / "ponytail").is_symlink()


def test_reply_rule_add_idempotent_and_remove_preserves_user_content():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "CLAUDE.md"
        path.write_text("# My rules\n\nBe concise.\n")

        assert inst.add_reply_rule(path).startswith("added")
        body = path.read_text()
        assert "Be concise." in body and inst.RULE_TEXT in body

        # Adding again is a no-op, not a duplicate.
        assert "already present" in inst.add_reply_rule(path)
        assert path.read_text().count(inst.MARK_BEGIN) == 1

        # Removing strips only our block; the user's content stays.
        assert inst.remove_reply_rule(path).startswith("removed")
        after = path.read_text()
        assert "Be concise." in after
        assert inst.MARK_BEGIN not in after and inst.RULE_TEXT not in after


def test_reply_rule_removes_file_it_solely_owned():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "CLAUDE.md"  # did not exist before
        inst.add_reply_rule(path)
        assert path.exists()
        inst.remove_reply_rule(path)
        assert not path.exists()  # only our block was there, so the file goes


# Runnable without pytest: `python3 tests/test_install.py`.
if __name__ == "__main__":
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
