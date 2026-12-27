#!/usr/bin/env python3
"""Adversarial verification for Erdos #1022 package (independent implementation).

Uses bitmask enumeration, different from compute.py's set-based code.
Includes negative controls. Exits nonzero on any failure.
"""
import itertools, json, os, sys
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAIL = []

def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAIL.append(name)

def mask_of(edge):
    m = 0
    for v in edge:
        m |= 1 << v
    return m

def max_ratio_masks(masks, n):
    best = Fraction(0)
    for X in range(1, 1 << n):
        cnt = sum(1 for m in masks if m & ~X == 0)
        best = max(best, Fraction(cnt, bin(X).count("1")))
    return best

def colourable_masks(masks, n):
    for col in range(1 << n):
        if all((m & col) not in (0, m) for m in masks):
            return True
    return False

def main():
    data = json.load(open(os.path.join(ROOT, "data", "results.json")))
    for name in ("cyclic", "vectors_F2_3"):
        edges = [tuple(e) for e in data[name]["edges"]]
        masks = [mask_of(e) for e in edges]
        check(f"{name}: 7 distinct triples", len(set(edges)) == 7 and all(len(e) == 3 for e in edges))
        check(f"{name}: max subset ratio == 1", max_ratio_masks(masks, 7) == 1)
        check(f"{name}: not 2-colourable", not colourable_masks(masks, 7))
        # each pair of points in exactly one line (Fano plane axioms)
        pairs = [p for e in edges for p in itertools.combinations(sorted(e), 2)]
        check(f"{name}: each pair in exactly one line",
              len(pairs) == 21 and len(set(pairs)) == 21)
    census = data["census_n7"]
    check("census: C(35,7) families checked", census["families_checked"] == 6724520)
    check("census: extremal count == 30 (labelled Fano planes)",
          census["extremal_non_2colourable"] == 30)
    # negative controls
    fano = [mask_of(e) for e in data["cyclic"]["edges"]]
    check("control: Fano minus one line is 2-colourable",
          colourable_masks(fano[:-1], 7))
    check("control: single triple is 2-colourable",
          colourable_masks([mask_of((0, 1, 2))], 7))
    check("control: empty family is 2-colourable", colourable_masks([], 7))
    tampered = fano[:-1] + [mask_of((0, 1, 2))]
    check("control: tampered edge list detected (colourable or ratio != 1 or pairs repeat)",
          colourable_masks(tampered, 7) or max_ratio_masks(tampered, 7) != 1
          or len(set(tampered)) != 7)
    # strictness control: ratio exactly 1 does NOT satisfy <1*|X| at X=V,
    # so c=1 itself is not refuted by Fano; every c>1 is.
    cnt_full = sum(1 for m in fano if m & ~0b1111111 == 0)
    check("control: at X=V count == |X| (strict inequality fails for c=1, holds for c>1)",
          cnt_full == 7)
    if FAIL:
        print("VERIFY FAIL:", FAIL)
        sys.exit(1)
    print("VERIFY PASS")

if __name__ == "__main__":
    main()
