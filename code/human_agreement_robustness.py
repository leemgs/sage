#!/usr/bin/env python3
"""Chance-corrected agreement that is robust to skewed label distributions.

Fleiss' kappa falls when one label dominates (the "kappa paradox") even if raters
usually agree. For every rating slot this reports, next to Fleiss' kappa:
  * Gwet's AC1 for several raters (Gwet 2008, 2014), nominal categories;
  * the mean pairwise percent agreement and its range over annotator pairs;
  * the share of pooled labels taken by the most frequent value (prevalence).
q (number of categories) is the codebook size for coded slots and the number of
distinct values observed for the free-text answer slot.

Usage: python code/human_agreement_robustness.py --annotations paper/results/human_iaa \
          --out paper/results/human_iaa/agreement_robustness.json
"""
from __future__ import annotations
import argparse
import itertools
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import annotation_cli as cli  # noqa: E402


def gwet_ac1(items, q):
    """items: list of label lists (one list per item, one label per rater)."""
    r = len(items[0])
    pa = sum(sum(c * (c - 1) for c in Counter(labels).values()) / (r * (r - 1))
             for labels in items) / len(items)
    total = Counter(x for labels in items for x in labels)
    pi = [v / (len(items) * r) for v in total.values()]
    pe = sum(p * (1 - p) for p in pi) / (q - 1)
    return (pa - pe) / (1 - pe)


def analyse(by_item, slot):
    items = list(by_item.values())
    q = len(cli.ALLOWED[slot]) if slot in cli.ALLOWED else len({x for v in items for x in v})
    pairs = {}
    for a, b in itertools.combinations(range(len(items[0])), 2):
        pairs[f"{a + 1}-{b + 1}"] = sum(v[a] == v[b] for v in items) / len(items)
    pooled = Counter(x for v in items for x in v)
    return {"n_items": len(items), "categories": q,
            "fleiss_kappa": cli.fleiss_kappa(by_item),
            "gwet_ac1": gwet_ac1(items, q),
            "mean_pairwise_agreement": sum(pairs.values()) / len(pairs),
            "pairwise_agreement_range": [min(pairs.values()), max(pairs.values())],
            "most_frequent_label_share": max(pooled.values()) / sum(pooled.values())}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--annotations", default="paper/results/human_iaa")
    p.add_argument("--out", default="paper/results/human_iaa/agreement_robustness.json")
    a = p.parse_args()
    packets, _ = cli.load_completed_annotations(a.annotations)
    by_slot = {s: defaultdict(list) for s in cli.RATING_SLOTS}
    for _, rows in packets:
        for row in rows:
            for slot in by_slot:
                by_slot[slot][row["item_id"]].append(row[slot].strip().casefold())
    report = {"n_annotators": len(packets),
              "slots": {s: analyse(v, s) for s, v in by_slot.items()}}
    Path(a.out).write_text(json.dumps(report, indent=2) + "\n")
    print(f"{'slot':16s} {'kappa':>6s} {'AC1':>6s} {'pairwise':>9s} {'modal':>6s}")
    for s, v in report["slots"].items():
        print(f"{s:16s} {v['fleiss_kappa']:6.2f} {v['gwet_ac1']:6.2f} "
              f"{100 * v['mean_pairwise_agreement']:8.1f}% {100 * v['most_frequent_label_share']:5.1f}%")


if __name__ == "__main__":
    main()
