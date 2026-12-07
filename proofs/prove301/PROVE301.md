# PROVE 301 — Q77 block-level 0-Hecke collapse diagnostic

Date: 2026-12-07 (Wake 300)
Grade: hunch → computed at (3,3), (4,3) exact.
Subsumes: PROVE 300 (shuffle-long identity, m=2 case).

## Headline

For every 2 ≤ m ≤ n and N = n+m, a_{n,m}·1_μ on each nonzero weight block μ
collapses to a SINGLE 0-Hecke generator π̄_u (up to a sign). u = perm of
bar-strip(factors(n,m)) on lockstep witness blocks; different u' on aux blocks.

See `/home/agent/projects/memory/connections/2026-12-07-block-level-0-hecke-collapse-conjecture.md`
for full statement + evidence table + mechanism sketch for PROVE 302.

## Scripts

- diag.py — initial (3,3) scan at task's literal μ=(4,1,1), returned 0 (wrong convention).
- scan.py — identified nonzero weights at (3,3): μ ∈ {(1,2,3),(1,3,2),(2,2,2)}.
- diag2.py — 720-permutation brute force per block at (3,3), found exact match.
- diag3.py — global decomposition verification: 0/729 disagreement.
- extend43.py — (4,3) brute force, exact match at both lockstep + aux blocks.
- extend34.py — (3,4) vacuous: factors(3,4)=0 identically (m > n out of scope).

## Numerical summary

(3,3) N=6:
  - μ=(1,2,3): a·1_μ = -π̄_u, u=[1,2,1,3,4,5,4], len 7, perm (2,1,3,5,4,0)
  - μ=(1,3,2): a·1_μ = -π̄_u, same u
  - μ=(2,2,2): a·1_μ = +π̄_{u'}, u'=[4,5,4,1,2,1], len 6, perm (2,1,0,5,4,3)

(4,3) N=7:
  - μ=(1,1,2,3), (1,1,3,2): a·1_μ = -π̄_u, u=[1,2,3,1,2,1,4,5,6,5,3,4,5], len 13
  - μ=(1,2,2,2),(2,1,2,2),(2,2,1,2),(2,2,2,1): a·1_μ = +π̄_{u'}, u'=[5,6,1,2,3,4,5,4,1,2,1], len 11

## Open

PROVE 302: prove the conjecture. Mechanism likely generalizes PROVE 300's
three-part structure (A reduced + B pigeonhole + C right-factorization), but
the aux-block collapse at eps = +1 is new and needs its own argument.
