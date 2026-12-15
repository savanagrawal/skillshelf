#!/usr/bin/env python3
"""Score a router eval run: did selecting skills with the router beat selecting without it?

Reads cases.json (the prompts and their gold skill sets) and results.json (what each arm
picked), then prints per-case and mean precision/recall/F1 for the two arms and the delta.

The selection step is an LLM choice, so it is not deterministic and lives in results.json,
produced by running each case's prompt through two configurations (see README.md). The
scoring here is deterministic: set overlap against the gold set, so the same results.json
always yields the same numbers.

    python3 score.py                       # uses cases.json and results.json beside this file
    python3 score.py --results other.json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = ("baseline", "with_router")


def prf(picked: list[str], gold: list[str]) -> tuple[float, float, float]:
    p, g = set(picked), set(gold)
    if not p:
        return 0.0, 0.0, 0.0
    hit = len(p & g)
    precision = hit / len(p)
    recall = hit / len(g) if g else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0
    return precision, recall, f1


def main() -> int:
    ap = argparse.ArgumentParser(description="Score a router eval run.")
    ap.add_argument("--cases", type=Path, default=HERE / "cases.json")
    ap.add_argument("--results", type=Path, default=HERE / "results.json")
    args = ap.parse_args()

    gold = {c["id"]: c["gold"] for c in json.loads(args.cases.read_text())["cases"]}
    results = json.loads(args.results.read_text())["cases"]

    totals = {arm: [0.0, 0.0, 0.0] for arm in ARMS}
    n = 0
    print(f"{'case':28} {'arm':12} {'prec':>5} {'rec':>5} {'f1':>5}  picked")
    print("-" * 88)
    for cid, g in gold.items():
        if cid not in results:
            print(f"{cid:28} (no result recorded)")
            continue
        n += 1
        for arm in ARMS:
            picked = results[cid].get(arm, [])
            p, r, f = prf(picked, g)
            for i, v in enumerate((p, r, f)):
                totals[arm][i] += v
            print(f"{cid:28} {arm:12} {p:5.2f} {r:5.2f} {f:5.2f}  {', '.join(picked)}")
        print()

    if not n:
        print("no scored cases")
        return 1
    print("=" * 88)
    print(f"{'MEAN over ' + str(n) + ' cases':28} {'arm':12} {'prec':>5} {'rec':>5} {'f1':>5}")
    means = {}
    for arm in ARMS:
        p, r, f = (t / n for t in totals[arm])
        means[arm] = (p, r, f)
        print(f"{'':28} {arm:12} {p:5.2f} {r:5.2f} {f:5.2f}")
    df = means["with_router"][2] - means["baseline"][2]
    print(f"\nF1 delta (with_router - baseline): {df:+.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
