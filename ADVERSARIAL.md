# Adversarial verification — #1022

Second implementation: `code/verify.py` (bitmask enumeration),
independent of `code/compute.py` (set-based) and of the C census
(`code/census.c`).

Checks performed (all PASS, see `logs/verify.log`):

- Both Fano representations: 7 distinct triples, each pair of points
  in exactly one line, max subset ratio exactly 1 over all 127
  nonempty subsets, not 2-colourable over all 128 colourings.
- Census consistency: C(35,7) = 6,724,520 families checked;
  extremal count 30.
- Negative controls:
  - Fano minus one line is 2-colourable (minimality).
  - Single triple and empty family are 2-colourable.
  - Tampered edge list is detected (colourable / ratio ≠ 1 /
    repeated edge).
  - Strictness: at X = V the count equals |X|, so Fano does not
    refute c = 1 itself, only every c > 1. This is exactly the
    boundary behaviour required for c₃ = 1 given Seymour's lower
    bound.
- Edge cases considered: empty X excluded from the sparsity
  condition (0 < 0 would be unsatisfiable); subsets with |X| < 3
  contain no triple, ratio 0; c₃ upper bound uses sets of size
  exactly 3, which is allowed since the condition is size at
  least t = 3.
- Known trap avoided: projective plane of order 3 is 2-colourable,
  so no c₄ = 1 claim is made.

Limitations: the lower bound c_t ≥ 1 is Seymour's classical theorem,
cited not reproved; the census relies on the classical m(3) = 7 to
restrict to exactly 7 edges. The exact value c₃ = 1 is a combination
of classical ingredients; no priority is claimed.
