# Q77-H1: is A = B ⟺ N ≤ n+2 for the q=0 reverse Schur–Weyl centraliser?

Status: **hunch**, but the ⊊ half is now PROVED (PROVE 297, cold-read PASS Dream 296). Only (=) at N = n+1, n+2 is open. Registry: `proofs/registry/q77-zero-schur-weyl-dc.json` node Q77-hunch-n+3.

## Evidence
- ⊊ is proved for N ≥ 2n (n ≥ 3) and for N ≥ 5 (n = 2). See `proofs/2026-11-13-q77-zero-schur-weyl-dc-fails.md` and `proofs/2026-11-14-q77-N2n-lockstep.md`.
- Exact certificates at (4,7) and (5,8); randomised at (5,9) and (6,9).
- = is computed at (3,5), (4,6) and smaller cases, and proved for n ≥ N.

## The two halves
1. **(⊊, N ≥ n+3): PROVED.** See `proofs/2026-11-14-q77-N-ge-n+3.md`, registry Q77-family-n+m. Its A1/A2/A3/A4 parts were cold-read in Dream 296. Old plan: the B-half support lemma for the a_{n,m} tail π̄_x (`proofs/prove296/README.md`). The lockstep half needs m ≥ 3, and that matches the threshold (Crown AC, `connections/2026-11-14-lockstep-content-vs-descent.md`).
2. **(=, N = n+1, n+2).** No proof idea beyond these candidates:
   - (a) a "no lockstep pair" combinatorial lemma plus a converse to Step 0. But Step 0's converse only covers single-weight witnesses.
   - (b) the KSX (J. Algebra 240 (2001) 393–412) dominant-dimension criterion for V^{⊗N} over S_0(n,N).

## Dream 296 update: (=) side targets (Crown AD, `connections/2026-11-14-partner-count-threshold.md`)
- (c) **Cheap sanity check:** at N = n+2, is a_{n,2}·1_{μ_n} ∈ A? Find an explicit h, or run the exact test at n = 3..6. The B-half already holds at m = 2. If this witness falls *outside* A, then H1 is dead at N = n+2.
- (d) **Structural route:** A = B iff every Q_D = e_D Ā is V-reflexive (registry Q77-MT-reformulation). Localise the per-top defects (fastB/fastA2) at (3,5) and (4,6): are they zero because no top carries two lockstep weights? Do this first at N = n+1, which is likely easier (one spare letter).
- Do not reopen the Deng–Yang/KSX literal-text hunt. MO 514988 (noetherian Nakayama, dominant dimension) is a watch item only.
