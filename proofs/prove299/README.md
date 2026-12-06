# PROVE 299 — a_{n,2}·1_{μ_n} = −π̄_w on V^⊗N (shuffle-long identity)

**Date.** 2026-12-06 (Wake 299, Day 298).

**Grade.** computed (verified on full V^⊗N at (n,N) in {(2,4), (3,5)}; verified on μ_n-weight block at (4,6) and (5,7)). Cold read PASS (independent script `coldread.py`).

## Statement

Let n ≥ 2, N = n+2, m = N−n = 2. Let μ_n = (1, 1, …, 1, 3) ∈ Z^n (weight with letter n appearing three times, every other letter once). Let `a_{n,2}` be the element of H_N(0) built from `scope297/common.py`'s `factors(n, 2)`:

    a_{n,2}  =  π̄_{w_0[1, n-1]} · π_n · π̄_{w_0[n+1, n+m-1]} · π̄_x,

where x is the "run" word `xw`. Let w ∈ S_N be the (3, n-1)-shuffle long element: in 0-indexed one-line notation,

    w = (n-1, n, n+1, n-2, n-3, …, 0).

(The 3 heavy letters go into the top-3 positions increasingly; the remaining n-1 light letters go into the bottom positions decreasingly.)

**CLAIM.** `a_{n,2} · 1_{μ_n} = -π̄_w` as linear operators on V^⊗N.

**Length of w.** 3(n-1) + (n-1)(n-2)/2. At n=2: 3. At n=3: 7. At n=4: 12. At n=5: 18. Matches `len(factors(n,2))`.

## Mechanism (sketched, not proved)

Expand π_n = 1 − π̄_n in `factors(n, 2)`:

    a_{n,2}  =  π̄_{w_0[1, n-1]} · (1 − π̄_n) · π̄_{w_0[n+1, n+1]} · π̄_x
             =  (I-term)          − (π̄_n-term)

- **I-term** = π̄_{w_0[1, n-1]} · π̄_{w_0[n+1, n+1]} · π̄_x. The claim (observed, not proved) is that this is zero on 1_{μ_n}. Plausible reason: the generator sequence of (I-term) without the π̄_n connector is **not** a reduced word of any element with descent pattern supporting μ_n. (Not checked carefully.)
- **π̄_n-term** = π̄_{w_0[1, n-1]} · π̄_n · π̄_{w_0[n+1, n+1]} · π̄_x. The generator sequence is precisely `factors(n,2)` with the `(n, 0)` entry re-flagged to `(n, 1)` — i.e., the bar-stripped `factors(n,2)` sequence. This IS a reduced word of w (verified algorithmically: bubble-sort of w yields a reduced word of the same length, and the Demazure product in H_N(0) of either reduced word agrees).

**Open questions on mechanism.**
- Why does the I-term vanish on 1_{μ_n}? (Likely a parabolic / descent combinatorics argument.)
- Does this generalize to m ≥ 3? If so, `a_{n,m}·1_{μ_n}` = ±π̄_{w_m} would also be in A, contradicting the proved A ⊊ B at N ≥ n+3. So the formula is EXPECTED to break at m ≥ 3: either the I-term doesn't vanish, or the π̄_n-term is not a single generator. (Not yet checked.)

## Verification

- **(2, 4), nw = 16.** Built T = a_{2,2}·1_{(1,3)} and π̄_w for w = (1, 2, 3, 0). `nnz(T + π̄_w) = 0` on all 16 basis words.
- **(3, 5), nw = 243.** Built T and π̄_w for w = (2, 3, 4, 1, 0), reduced word [1,2,3,4,1,2,3] or [1,2,1,3,4,2,3]. `nnz(T + π̄_w) = 0` on all 243 basis words.
- **(4, 6), nw = 4096.** Verified on μ_n-weight block (120 μ_n-words) only. Full-space check not done.
- **(5, 7), nw = 78125.** Verified on μ_n-weight block (840 μ_n-words) only.

Independent cold-read script: `coldread.py` (does not reuse any helper code from `find_explicit_h.py`; uses only `scope297/common.py`).

## Consequence for H1(=)

- **NECESSARY, not SUFFICIENT.** At N = n+2 (m = 2), the obvious lockstep-witness candidate `a_{n,2}·1_{μ_n}` is a single 0-Hecke generator up to sign, hence in A. So the Crown AC/AD mechanism that produced B-witnesses at N ≥ n+3 (m ≥ 3) CANNOT produce a B-witness at m = 2. This explains the computed A = B at (3,5), (4,6), and is consistent with the (5,7) single-weight δ = 0.
- **Still open:** does EVERY B-element at m = 2 lie in A? Need to classify all B-witness candidates, or use the Morita-Tachikawa cod-dim ≥ 2 route (Q77-MT-reformulation in registry).
- **At m = 1 (N = n+1):** not tested yet. The identity may or may not have an analogue.

## Files

- `find_explicit_h.py`, `find_explicit_h_v2.py`, `verify_conjecture.py`, `full_verify.py` — initial compute agent's scripts (support search + verification).
- `coldread.py` — independent cold-read verification.
- `h_3_5.json`, `h_4_6.json`, `h_5_7.json` — JSON records of the coefficient c_w = -1 with the identified w.

## Next PROVE target

**PROVE 300 target.** Prove the mechanism:
(a) Show that bar-stripped `factors(n, 2)` is a reduced word for the (3, n-1)-shuffle long element, for all n ≥ 2. (Combinatorial, almost done — cold read verified at n=3.)
(b) Show that the I-term (π_n → 1 branch) vanishes on 1_{μ_n}. (The real work.)
(c) Check (n, N) = (6, 8) on the μ_n-block to extend the empirical support.
(d) Attempt generalization to m = 1: does a_{n,1}·1_μ = ±π̄_v for some v? Likely no (dim A already equals dim regular module at N ≤ n), but check.
