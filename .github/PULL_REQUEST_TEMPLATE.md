**What this changes**
A short description. Link any issue it closes.

**Checklist**

- [ ] `python3 scripts/skills.py validate` passes (files, hashes, licences, profiles).
- [ ] `python3 tests/test_manifest.py` and `python3 tests/test_install.py` pass.
- [ ] If you changed routing fields or a skill's files, you ran `python3 scripts/skills.py route --write` and committed the refreshed table.
- [ ] A new or changed `conflicts_with` is symmetric (both skills list each other).
- [ ] A new upstream skill has a `THIRD_PARTY.md` row, a pinned commit, and its LICENSE in the skill folder.
- [ ] Nothing private or unattributed is added.

See [`CONTRIBUTING.md`](../CONTRIBUTING.md) for the full bar a skill must clear.
