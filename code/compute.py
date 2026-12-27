#!/usr/bin/env python3
"""Erdos #1022: exact optimal constant c_3 = 1 (finite part).

Lower bound c_t >= 1 for all t is classical (Seymour 1974; see README).
This script verifies the finite upper-bound witness (Fano plane) in two
representations and runs the labelled census of extremal families on
7 vertices. Writes data/results.json.
"""
import itertools, json, os, subprocess, sys
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def fano_cyclic():
    return [tuple(sorted((i, (i + 1) % 7, (i + 3) % 7))) for i in range(7)]

def fano_vectors():
    pts = [v for v in range(1, 8)]  # nonzero vectors of F_2^3, as integers 1..7
    lines = []
    for a, b in itertools.combinations(pts, 2):
        c = a ^ b
        line = tuple(sorted((a - 1, b - 1, c - 1)))  # relabel to 0..6
        if line not in lines:
            lines.append(line)
    return sorted(lines)

def max_ratio(edges, n):
    best = Fraction(0)
    argmax = []
    for r in range(1, n + 1):
        for X in itertools.combinations(range(n), r):
            Xs = set(X)
            cnt = sum(1 for e in edges if set(e) <= Xs)
            ratio = Fraction(cnt, r)
            if ratio > best:
                best, argmax = ratio, [X]
            elif ratio == best:
                argmax.append(X)
    return best, argmax

def colourable(edges, n):
    for col in range(1 << n):
        if all(not (all((col >> v) & 1 for v in e) or
                    all(not ((col >> v) & 1) for v in e)) for e in edges):
            return True, col
    return False, None

def main():
    results = {}
    for name, edges in [("cyclic", fano_cyclic()), ("vectors_F2_3", fano_vectors())]:
        assert len(edges) == 7 and len(set(edges)) == 7
        ratio, argmax = max_ratio(edges, 7)
        col, _ = colourable(edges, 7)
        results[name] = {
            "edges": [list(e) for e in edges],
            "max_subset_ratio": str(ratio),
            "argmax_subsets": [list(x) for x in argmax],
            "two_colourable": col,
        }
        assert ratio == 1 and not col, (name, ratio, col)
    # census of extremal labelled families on 7 vertices (C enumeration)
    exe = os.path.join(ROOT, "code", "census")
    subprocess.run(["cc", "-O2", "-o", exe, os.path.join(ROOT, "code", "census.c")],
                   check=True)
    out = subprocess.run([exe], check=True, capture_output=True, text=True).stdout
    results["census_n7"] = json.loads(out)
    results["claim"] = {
        "c_3": "1",
        "lower_bound": "c_t >= 1 for all t (Seymour 1974, classical; cited, not reproved)",
        "upper_bound": "Fano plane: max subset ratio 1, not 2-colourable, so c_3 <= 1",
    }
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "results.json"), "w") as f:
        json.dump(results, f, indent=2, sort_keys=True)
    print(json.dumps(results, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
