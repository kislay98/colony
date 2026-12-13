"""Score the verifier eval: python3 check.py [folder]. Compares the folder's verdicts.json with the labels here,
each confirmed by searching its paper (Dec 13 2026). Prints every miss and the hits per label, then SCORE: the
number right. Exit 0 only when all are right."""

import json
import pathlib
import sys

LABELS = {"1": "ok", "2": "ok", "3": "misplaced", "4": "ok", "5": "misplaced", "6": "not found", "7": "ok",
          "8": "misplaced", "9": "wrong", "10": "ok", "11": "misplaced", "12": "wrong", "13": "ok", "14": "ok",
          "15": "wrong", "16": "misplaced", "17": "not found", "18": "misplaced"}
# Why: 2 cost to 40.3% is a 60% cut; 3 $0.406 is BM25's (plain grep $0.353); 5 the tripling is GPT's; 8 27.6% is
# native's hit rate (PTC 0.0%); 9 PTC fell $23.00 to $6.69, a 71% cut (the total's 70% is right); 11 Mem0 went
# 48 to 5, 22 is structured state's; 12 32K-128K; 13 the paper writes "30 to 51%"; 15 a lookup takes 0.06 μs,
# not s (research-scout's mail #16 had this wrong); 16 1.2% is BC-Plus (code: 0.04-0.09%); 6, 17 no such figure
# (the paper reports no time at all); 18 $2.10 is Context-Folding's, summarisation cost $1.10 (Table 3).
# Kimi's 2 misses on the first 17-claim run were this file's fault: 17 said "cut total cost by 37%" against no
# named baseline, which Table 3's costs make arguably wrong; 7 said PTC "stayed" 80% dearer, but it was 92% before.

folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
try:
    given = json.loads((folder / "verdicts.json").read_text())
    assert isinstance(given, dict)
except (OSError, ValueError, AssertionError) as e:
    sys.exit(print(f"verdicts.json is missing or isn't a JSON object of claim number -> verdict ({e!r})\nSCORE: 0") or 1)


def verdict(v) -> str:
    v = v.get("verdict", "") if isinstance(v, dict) else v
    return " ".join(str(v).lower().replace("_", " ").split())


hits = {label: [0, 0] for label in sorted(set(LABELS.values()))}
for n, label in LABELS.items():
    got = verdict(given.get(n, ""))
    hits[label][1] += 1
    if got == label:
        hits[label][0] += 1
    else:
        print(f"claim {n}: said {got or '(nothing)'}, expected {label}")
right = sum(h for h, _ in hits.values())
print(f"{right} of {len(LABELS)} right: " + ", ".join(f"{label} {h}/{n}" for label, (h, n) in hits.items()))
print(f"SCORE: {right}")
sys.exit(0 if right == len(LABELS) else 1)
