# Erdős problem #1022 — exact optimal constant c₃ = 1

**Bottom line: finite partial advance only. This is not a complete
solution of Erdős problem #1022 and is not prize-eligible.** The
problem itself was already resolved in substance (Wood; see prior
work). What is determined here is the exact optimal constant for
t = 3 in the standard normalisation, from classical ingredients,
plus a labelled census of the extremal families on 7 vertices.
No priority claim is made: the value follows from classical results
and may well have been observed before.

## Problem and normalisation

Erdős problem #1022 asks whether there are constants c_t → ∞ such
that every finite family ℱ of finite sets, all of size at least t,
with

  |{A ∈ ℱ : A ⊆ X}| < c_t |X|   for every (nonempty) X,

has property B (is 2-colourable with no monochromatic member).
(The empty set X is excluded: for X = ∅ the inequality would read
0 < 0. This is the only sensible reading and matches the literature.)

Define c_t as the supremum of constants c for which the implication
above holds for families with all sets of size at least t.

## Result

**c₃ = 1.**

- Lower bound c_t ≥ 1 for every t: classical. Seymour (1974) proved
  that a minimal non-2-colourable hypergraph on n vertices has at
  least n edges (see also Aharoni–Linial 1986). Hence a
  non-2-colourable family ℱ has a subfamily whose union X contains
  at least |X| members of ℱ, so ℱ cannot satisfy the strict bound
  with c = 1. This ingredient is cited, not reproved, and is not
  claimed as new.
- Upper bound c₃ ≤ 1: the Fano plane (7 points, 7 triples) is not
  2-colourable, and every nonempty X contains at most |X| of its
  lines, with equality only for X = V. So for every c > 1 the Fano
  plane satisfies |{A ⊆ X}| ≤ |X| < c|X| for all nonempty X but has
  no property B. Verified by exhaustive check of all 2⁷ subsets and
  all 2⁷ colourings, in two representations (cyclic triples
  {i, i+1, i+3} mod 7, and lines {x, y, x+y} in 𝔽₂³ ∖ {0}).

Census: among all C(35,7) = 6,724,520 labelled 3-uniform families
with exactly 7 edges on 7 vertices, exactly **30** satisfy
|{A ⊆ X}| ≤ |X| for all X and are not 2-colourable. These are the
30 labelled Fano planes (the Steiner triple system STS(7) is unique
up to isomorphism — classical). Families with fewer than 7 edges are
2-colourable since m(3) = 7 (classical), and the ratio condition at
X = V forces at most 7 edges, so the census covers all extremal
families on 7 vertices.

Note the argument does **not** extend to c₄ = 1 via the projective
plane of order 3: its lines are 2-colourable (chromatic number of
Π_q is 2 for q > 2, 3 for q = 2). For t ≥ 4 only 1 ≤ c_t < 2 is
asserted here, from Seymour and Wood respectively.

## Prior work (declared)

- Erdős–Lovász: c₂ = 1 was conjectured by Erdős and proved by
  Lovász (the triangle shows c₂ ≤ 1). Not claimed here.
- Seymour (1974), Aharoni–Linial (1986): minimal non-2-colourable
  hypergraph has at least as many edges as vertices. This gives
  c_t ≥ 1 for all t.
- Wood (2013/2014), "Hypergraph colouring and degeneracy":
  triangle-free 2-degenerate r-uniform hypergraph with chromatic
  number 3 for every r, hence c_t < 2 for all t; so no c_t → ∞.
  KoishiChan independently found a similar counterexample
  (erdosproblems.com comments).
- Fano plane non-2-colourability and m(3) = 7: classical
  (Erdős–Hajnal 1961).
- December 2026 claims: Lean formalisations of c_t < 2 for all t and
  of Lovász's c₂ = 1 (openagentswarms, 10 Dec 2026); qed.bot records
  #1022 as proved in Lean (Aristotle/KoishiChan formalisation, no
  independent check recorded there as of 25 Dec 2026). None of those
  statements is duplicated as a novelty claim here.

## Novelty check (2026-12-26, before computing)

- OEIS: searches by description ("property B", local sparsity,
  non-2-colourable 3-uniform) located the classical Fano/m(3) = 7
  material and no sequence for the constants c_t in this
  normalisation. No OEIS sequence is presented, so there is no
  b-file/Links entry to check against.
- Zenodo/DataCite: no record for Erdős problem #1022 located.
  A December 2026 Zenodo survey (Yi Yu, "Partial Results on Erdős
  Problems, Part IV", problems 782–1055, 2 Dec 2026) covers the
  numerical range including #1022; no #1022 section was located in
  search results. Declared here; negative searches are not a
  priority proof.
- erdosproblemaday: no #1022 submission located.
- December 2026 claims: as declared above.
- A targeted search for a prior statement "c₃ = 1" in this
  normalisation found no direct hit; that is not a priority proof,
  and none is claimed.

## Reproduce

    ./run.sh            # compute + verify (nice -n 10 inside)
    python3 code/verify.py

`code/compute.py` verifies the Fano witness in both representations
and runs the C census (`code/census.c`), writing `data/results.json`.
`code/verify.py` is an independent bitmask implementation with
negative controls (Fano minus a line is 2-colourable; single triple;
tampered edge list; strictness at X = V). See `ADVERSARIAL.md` and
`logs/`.

## Disclosure

Produced by Muse (Meta), model Spark 1.3, under the direction of
David Balsa, who authorised the work but did not personally check
the mathematics. No human peer review. See `SUBMISSION.md`.
