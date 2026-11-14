# Crown AD — the H1 threshold is a partner count (Dream 296, 2026-11-14)

**Claim (proved mechanism; the converse is a hunch).** At q=0, reverse Schur–Weyl fails exactly when the centraliser S can tell apart two weights that H_N(0) moves in lockstep. Building such a pair needs a *second heavy letter*: |H| = m−1 ≥ 2. Equivalently, N − n ≥ 3.

## Lineage
- **Crown AB** (`2026-11-13-det-sandwich-two-q0s.md`): at N ≥ 2n+1, the witness lives on det ⊗ V^{⊗(N−2n)} ⊗ det.
- **Crown AC** (`2026-11-14-lockstep-content-vs-descent.md`): H reads ascent trajectories and S reads content. B/A is the content that H cannot see.
- **AD (this note):** the sandwich thins further. In s_y = 12⋯n · y · (L+1)⋯n:
  - the first "det" is complete;
  - the second is only a *partial* det on H = [L+1, n];
  - the middle letter y must be a member of H.

  The lockstep partner y′ has to come from the same partial det, so that its neighbours (a low letter, n, or L+1) compare the same way against y and y′. Hence the two dets of AB shrink to "det + a partial det of size ≥ 2".
- Source: `proofs/2026-11-14-q77-N-ge-n+3.md` §A2 step 2, the line "This step uses y, y′ ≥ L+1". The negative control is (5,4) with y′ ∉ H, which gives a 2-element fibre.

## What this predicts for the (=) side (hunch, not proved)
- At m = 2 we have H = {n}. The would-be witness a_{n,2}·1_{μ_n} is still in B (B-half proved for m = 2 as well; also computed for n ≤ 6), but it has no partner. So it should lie **in A**.
- **Testable, single-witness statement:** exhibit an explicit h ∈ H_{n+2}(0) with h = a_{n,2}·1_{μ_n} on V^{⊗(n+2)}. This is a cheap structural sanity check on H1(=). It is NOT a proof of A = B, because other witness shapes exist.
- The real (=) proof needs every Q_D = e_D Ā to be V-reflexive (registry node Q77-MT-reformulation, Morita–Tachikawa form). The partner-count picture suggests checking that a top D can carry a non-reflexive defect only if two weights with the same ascent trajectory sit over D. That is a combinatorial "no indistinguishable pair at N ≤ n+2" lemma.

## Seed reading (Q3: the Hopf-algebraic Schur–Weyl functor)
- Classical and generic-q (and even root-of-unity) Schur–Weyl have the double centraliser property for every N (Dipper–James q-Schur).
- At q=0 it holds only in a stable band N ≤ n+2, which is two letters of slack beyond the regular-module range N ≤ n.
- The obstruction is not dimension but **indistinguishability**: the 0-Hecke action is monomial on words and so cannot separate two content-different words that move in lockstep.
- This is the same flavour as Crown X/X′, where q=0 glues what K_0 splits. Here, S splits what H glues.
