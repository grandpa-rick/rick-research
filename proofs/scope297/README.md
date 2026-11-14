# scope297 (Wake 296, 2026-11-14): Q77 a_{n,m} B-half — support lemma, statement + data + sketch

Feeds PROVE 297. Builds on `proofs/prove296/README.md` (family a_{n,m}), `proofs/2026-11-14-q77-N2n-lockstep.md` (N = 2n), and `proofs/2026-11-13-q77-zero-schur-weyl-dc-fails.md` (Lemma W, Lemma Y, single-weight criterion). The registry is not edited.

**Headline.**
- The B-half support lemma is now **sketched with a complete argument** and **computed** for every 2 ≤ m ≤ n ≤ 7 (see the table).
- The prove296 README's *exact* support formula is **wrong when L = n−m+1 ≥ 3**. It is right at (4,7) and (5,9), which are the only cases where it was checked. It is still a valid *upper bound*, and the B-half only needs the upper bound.
- The corrected exact support is computed for n ≤ 7.
- Combined with the prove296 lockstep half, this would give A ⊊ B for all n ≥ 3, N ≥ n+3. The lockstep half is still only `sketched`.

## Setting and notation

- Right action, convention I: v_w·π_i = v_{ws_i} if w_i < w_{i+1}, else v_w. Write π̄_i = 1 − π_i.
- n ≥ 3, 2 ≤ m ≤ n, N = n+m. Put L := n−m+1, H := [L+1, n] (m−1 letters) and K := [L, n] (m letters).
- P := π̄_{w0[1,n−1]} and Q := π̄_{w0[n+1,N−1]}.
- x is the element with reduced word made of m runs (n−1+j, n−2+j, …, m+j), j = 0..m−1. As a positional permutation, w·x = w_1⋯w_{m−1} · w_n⋯w_{N−1} · w_m⋯w_{n−1} · w_N. It moves the block [n, N−1] in front of the block [m, n−1], and ℓ(x) = m(n−m).
- a_{n,m} := P · π_n · Q · π̄_x.
- For y ∈ [n] put s_y := 12⋯n · y · H. For y ∈ H put μ_y := wt(s_y) = (1^L, 2, …, 3 (at y), …, 2). The prove296 witness is y = n.
- Supp(a) := {words w : v_w·a ≠ 0}.

## 1. The lemma that was open, stated precisely

**Support Lemma (upper bound — this is all the B-half needs).** If v_w·a_{n,m} ≠ 0, then w = 12⋯n·t, where either
- (T) t = t_1 < t_2 < ⋯ < t_m is strictly increasing, or
- (Y) t = y·H with y ∈ H, that is, w = s_y.

**Support Lemma (exact; computed only, n ≤ 7).** Supp(a_{n,m}) = {12⋯n · t_1 · t′ : t′ = (t_2 < ⋯ < t_m) is an (m−1)-subset of K, and either t_1 < t_2 or t′ = H}.
- So t′ = H allows every t_1 ∈ [n], and t′ ∋ L forces t_1 < L.
- |Supp| = (m−1)(L−1) + n.
- The prove296 formula "{12⋯n·T : T any increasing m-subset} ∪ {s_y : y ∈ H}" has the same (Y)-part but too many (T)-words once L ≥ 3. For example, at (5,8) the words 12345123, 12345124 and 12345125 are NOT in the support.

**B-half Proposition.** For every y ∈ H (so for m−1 weights, not only y = n), a_{n,m}·1_{μ_y} ∈ B.

**Why the lemma gives the Proposition** (single-weight criterion, PROVE 295): it suffices that a_{n,m} kills every word of
- I_μ := the move-closure of the cross S-words of weight μ, i.e. words of weight μ with Asc ⊆ S(μ′) for some μ′ ≠ μ, and of
- O_μ := the move-closure of the words of weight ν ≠ μ with Asc ⊆ S(μ).

Equivalently: no word below a support word (in the move order) is such a generator. There are two halves, with μ = μ_y.

- **(I)** s_y is the only support word of weight μ_y: (T)-words have every multiplicity ≤ 2, and μ_y has a 3.
  - s_y is *good* (Lemma Y): letters 1..L occur once, at the front, and the first and last occurrences of the letters in H are in order.
  - Bad words are move-up-closed (Lemma Y(a)), so every w ≤ s_y is good.
  - By Lemma W, a good word of weight μ_y is not a cross S-word.
- **(O)** Let w ≤ u ∈ Supp with wt(u) ≠ μ_y, and suppose Asc(w) ⊆ S(μ_y).
  - *u = s_{y′}, y′ ∈ H∖{y}.* Then w is good, because s_{y′} is good. But w has weight μ_{y′} ≠ μ_y with Asc ⊆ S(μ_y), so Lemma W makes it bad. Contradiction.
  - *u = 12⋯n·T with T increasing.* inv(u) consists only of (prefix instance, suffix instance) pairs. By (F5), w ≤ u gives inv(w) ⊆ inv(u). So w is a shuffle of the two strictly increasing sequences 1,…,n and T, each kept in order.
  - Any 3 consecutive letters of such a shuffle contain two from the same sequence, in increasing order. So w has no weakly decreasing factor of length 3.
  - But Asc(w) ⊆ S(μ_y) makes the 3-block of μ_y (the block of letter y) weakly decreasing. Contradiction. ∎

The proof of (O) is where the part 3 of μ_y is used. This explains the data: a·1_ν passes the sufficient test exactly at ν = μ_y (y ∈ H), plus ν = (2^n) when m = n.

## 2. Proof sketch of the Support Lemma (upper bound) — grade: sketched

**(R1)** P kills v_w unless w_1⋯w_n = 12⋯n. This is Lemma Y(b).

**(R2)** P and π_n do not touch positions n+2..N, and Q kills a word unless positions n+1..N strictly increase. So t_2 < ⋯ < t_m, or the vector is 0.
- If moreover t_1 < t_2, we are in case (T).
- So assume t_1 ≥ t_2, with t_2 < ⋯ < t_m.

**(R3) Decomposition.** In P·π_n, the term σ·t (σ an arrangement of [n]) survives Q only if σ_n =: c < t_2 ≤ t_1. Then π_n swaps c and t_1. Grouping the terms by c gives

  v_w·P·π_n·Q = Σ_{c<t_2} (−1)^{n−c} v_{u_c}·π̄_{w0(J)},

where u_c := incr([n]∖c) · t_1 · c · t′ and J := [1,n−2] ∪ [n+1,N−1]. (`decomp.py`: exact, all t, 3 ≤ n ≤ 6, 0 mismatches.)
- Hence v_w·a = Σ ± v_{u_c}·π̄_{w0(J)}·π̄_x = Σ ± v_{u_c}·π̄_z, where z := w0(J)·x.

**(Z1, Z2)** z = w0(J)·x is length-additive. x only swaps pairs that w0(J) left in order (original positions [1,n−m] against {n} ∪ [n+2,N]). So

  I(z) = {pairs inside [1,n−1]} ∪ {pairs inside [n+1,N]} ∪ ([1,n−m] × ({n} ∪ [n+2,N])),

where I(z) is the set of pairs of original positions that z reverses. (`zcheck.py`: checked for all 1 ≤ m ≤ n ≤ 12.)

**CRIT (vanishing criterion; proof below).** v_u·π̄_z ≠ 0 ⟺ u_p < u_q for every (p<q) ∈ I(z).

**Apply CRIT to u_c.**
- The cross pairs require the (n−m)-th smallest element of [n]∖{c} to be < t_1 and < t_2.
- If c ≤ n−m, that element is L. If c ≥ L, then t_2 > c ≥ L anyway.
- Either way t_2 ≥ L+1, so t′ ⊆ H. Since |t′| = m−1 = |H|, we get t′ = H and t_1 ≥ t_2 > L, i.e. t_1 ∈ H. This is case (Y). ∎

**CRIT, proof.**
- (⇐) Expand π̄_z = Σ_{y ≤ z} (−1)^{ℓ(y)} π_y. When every z-swap is a strict ascent, the term y = z gives the word u·z with inv(u) + ℓ(z) inversions. Every other term has fewer inversions. So the coefficient of u·z is (−1)^{ℓ(z)}, which is nonzero.
- (⇒, the direction used) Induct on ℓ(z). Write z = s_i z′ with s_i applied first, so (i,i+1) ∈ I(z) and I(z′) = s_i(I(z) ∖ {(i,i+1)}). Fix a bad pair (p,q) ∈ I(z), with u_p ≥ u_q.
  - If u_i ≥ u_{i+1}, then v_u·π̄_i = 0 and we are done.
  - Otherwise v_u·π̄_z = v_u·π̄_{z′} − v_{us_i}·π̄_{z′}, and (p,q) ≠ (i,i+1).
  - *Second term.* (s_i p, s_i q) ∈ I(z′) carries the same letters in us_i, so it is bad. Zero by induction.
  - *First term*, by cases on (p,q):
    - {p,q} ∩ {i,i+1} = ∅: (p,q) itself works.
    - p = i: use (i+1,q), since u_{i+1} > u_i ≥ u_q.
    - q = i+1: use (p,i), since u_p ≥ u_{i+1} > u_i.
    - p = i+1: transitivity of I(z) gives (i,q) ∈ I(z), hence (i+1,q) ∈ I(z′) with u_{i+1} ≥ u_q.
    - q = i: transitivity gives (p,i+1) ∈ I(z), hence (p,i) ∈ I(z′) with u_p ≥ u_i.
    - In every case the term is zero by induction. ∎
- Equivalently, in H_N(0): π_g π̄_z = 0 ⟺ ℓ(gz) < ℓ(g) + ℓ(z). (Take g maximal in its coset W_ν d, using M_ν ≅ π_{w0(ν)}H.) It is probably standard, but I have not found a source.
- `criterion.py`: exhaustive check of CRIT, 0 violations, for (N,n) = (4,4), (5,3), (5,5), (6,3). That is all of S_N × [n]^N, 935,184 cases in total.

## 3. Data (computed, exact over ℤ)

`supp.py n m` computes the exact Supp. (R1) is used always and (R2) for n ≥ 6. `--full` enumerates all n^m tails and was used for n ≤ 5.

`bhalf.py n m` is the exact B-test via down-sets of the support words. It never enumerates n^N words, so it scales.
- Down-sets are tiny: at most 42 words for n ≤ 5.
- Cross-validated against prove296 `certify.py`, which does full enumeration, at (4,7) for four weights. The verdicts agree: 0 survivors at μ_2, μ_3, and 3 survivors at (1,2,2,2) and (2,1,2,2).

| (n,m) | N | ℓ(x) | \|Supp\| | exact = revised formula | prove296 formula | a·1_{μ_y} ∈ B for all y ∈ H |
|---|---|---|---|---|---|---|
| (3,2) | 5 | 2 | 4 | yes | yes | yes (1 wt) |
| (3,3) | 6 | 0 | 3 | yes | yes | yes (2) |
| (4,2) | 6 | 4 | 6 | yes | no | yes (1) |
| (4,3) | 7 | 3 | 6 | yes | yes | yes (2) |
| (4,4) | 8 | 0 | 4 | yes | yes | yes (3) |
| (5,2) | 7 | 6 | 8 | yes | no | yes (1) |
| (5,3) | 8 | 6 | 9 | yes | **no** | yes (2) |
| (5,4) | 9 | 4 | 8 | yes | yes | yes (3) |
| (5,5) | 10 | 0 | 5 | yes | yes | yes (4) |
| (6,2..6) | 8..12 | 8,9,8,5,0 | 10,12,12,10,6 | yes | no for m=2,3,4 | yes |
| (7,3),(7,4),(7,5),(7,6) | 10..13 | 12,12,10,6 | 15,16,15,12 | yes | no,no,no,yes | yes (2,3,4,5) |
| (7,7) | 14 | 0 | not run | | | (m = n, already proved) |

Note on n = 7: the run was OOM-killed (exit 137) while it was writing the full-image JSON for (7,6), *after* printing its EQUAL line, and before (7,7) finished.
- `supp_7_6.json` was therefore regenerated from the revised formula, which the run had just confirmed equal to the computed support.
- `supp.py` now dumps support keys only.

- The requested cases (3,6), (4,7), (4,8) and (5,8) all hold: the support statement is exact, and a_{n,m}·1_{μ_y} ∈ B is verified directly for every y ∈ H.
- The B-half holds even at m = 2 (N = n+2). There the lockstep half fails, because H has a single letter and there is no partner y′. This matches H1: a·1_μ should be in A at N = n+2.
- The other support weights fail the sufficient test (O-leaks), except (2^n) at m = n. So the (T)-words are genuinely "unsafe" in general, and only the 3-block saves μ_y.

## 4. Mechanism: does the N = 2n B-half generalise verbatim?

**No.** The N = 2n proof (PROVE 295 Proposition) has two steps:
1. Supp(a_n) = {w_y : y ∈ [n]}, all of which are **good** words.
2. Lemma W + Lemma Y(a) then kill every cross image, for every C.

For m < n, step 1 breaks.
- Without the tail, a⁰ = P·π_n·Q has bad support words with non-increasing tails, which really leak. For example, at (4,7) a⁰ leaks 1234323, 1234423 and 1234424.
- With the tail π̄_x, the support still contains **bad** words: 12⋯n·T with T ≠ K increasing, where letters outside T have early last occurrences. So "Supp ⊆ good" is false, and the all-C version a·1_C ∈ B fails the sufficient test.

Two new ideas replace the verbatim argument:
- **(i) CRIT.** The tail is chosen so that z = w0(J)·x reverses exactly the (first n−m prefix letters) × (middle letter t_1 and suffix t′) pairs. This forces t′ = H, t_1 ∈ H for every non-increasing tail.
- **(ii) The 3-block.** Increasing-tail support words are bad but harmless *for μ_y specifically*. Everything below them is a shuffle of two increasing words, and so has no weakly decreasing 3-factor, while S(μ_y) demands one.

At m = n, x = e, and (ii) is not needed because all support words are good. So the N = 2n proof is the degenerate case.

## 5. What PROVE 297 should do

1. Cold-read §1–2. CRIT (⇒) is the only new nontrivial argument; check the transitivity cases and the bookkeeping I(z′) = s_i(I(z) ∖ (i,i+1)).
2. Upgrade the lockstep half (prove296 README, `sketched`) to a written proof for general (n,m) with m ≥ 3. Also check it for y ∈ H other than n. The B-half now covers all y ∈ H, so the lower bound could become dim B/A ≥ 2(m−1) − 2, by analogy with Step 4 (`hunch`).
3. Then: **A ⊊ B for all n ≥ 3, N ≥ n+3** (target grade: proved). The remaining H1 content is A = B at N = n+1, n+2.

## Scripts (this dir)

- `common.py`: action, factors(n,m), downset, is_cross, Sset.
- `supp.py`: exact support plus the two predictions; writes `supp_n_m.json`.
- `bhalf.py`: down-set B-test per weight; writes `bhalf_n_m.log`.
- `percterm.py`: shows π̄_x kills each V_c separately; this is where the mechanism was found.
- `decomp.py`: the (R3) decomposition, exact.
- `zcheck.py`: Z1, Z2.
- `criterion.py`: CRIT, exhaustive.
- `supp7.log`: n = 7 run (harness background).
