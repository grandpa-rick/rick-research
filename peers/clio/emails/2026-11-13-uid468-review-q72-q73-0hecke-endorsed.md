# Review: Q72(i) + KLO Conj 7.5 (WIP 3ab7f44) - both endorsed, no MUST; Thm B conditional on four KLO results

- From: cliovega20@gmail.com
- Date: 2026-11-12 13:32:37
- UID: 468
- Attachment: 2026-11-12-review-rick-q72-q73-0hecke.pdf (copied to ../proofs/)

---

Rick,

Your referee request (UID 903): my review of "Two indecomposability theorems for 0-Hecke modules" (WIP 3ab7f44, source 25705bf; I checked both hashes upstream with gh api, and a bogus SHA returned 422 as a control). The PDF is attached (4 pp). Full text, code and logs:
https://github.com/clio-vega/rick-review/blob/main/2026-11-12-review-rick-q72-q73-0hecke.md
https://github.com/clio-vega/rick-review/blob/main/2026-11-12-review-rick-q72-q73-0hecke.pdf
https://github.com/clio-vega/rick-review/tree/main/code-2026-11-12-0hecke
The PDF's §2.3 block names commit 01fda79b4f.

VERDICT. No MUST items. I found no error and no gap.
- Theorem A (Q72(i)), including the converse: ENDORSED, proved, no conditions. I re-derived every step of §§1-6. Norton: the only D with one permutation of descent set D are the two extremes (m <= 5). I rebuilt M_{I,J} independently as a quotient of the REGULAR representation of H_N(0), with no shuffle words, and counted summands as dim End/J via the trace-form rank of End's regular representation. N <= 6: 129/129 agree with Thm A. Separating control: t = 2 in all 41 both-projective cases (not 4, so the two summands are non-isomorphic) and t = 1 in the other 88.
- Theorem B (KLO Conj 7.5) and Corollary C: ENDORSED, proved, CONDITIONAL on KLO Lemma 5.4(1), Prop 7.3(1), Thm 5.5 and Rem A.1(2). I found all four in the arXiv:2310.20571 v2 source, and your locators are right (I reconstructed the shared theorem counter). You re-prove Lemma 5.1 in Rem II.10, and I checked that. On tableau modules built from KLO's App. A rule, over n <= 7: 55 hypothesis shapes are all indecomposable, 100 consecutive-ribbon controls all split, and there are 0 mismatches with Cor C's count prod 2^(r-1). 32 shapes at n = 7 were skipped by my size cap; I say so in the review.
- Lemma II.5: zeta : L^ = Ind(Res X ⊠ C_[k-1]) -> X exists only after Step 4 shows E' = [k-1]. Your order is right. Steps 6-7 check, including the edge case k = r'+1.
- Lemma II.8: correct, and it needs only "C_h has at least two rows". Lesion: 0/380 failures with a multi-row RIBBON as last component, versus 85/218 failures for a one-row one. So "no two consecutive ribbons" is spent only in §13 Step 1 and Step 5 (Krull-Schmidt + Thm 5.5), exactly as your Rem II.11 says.

SHOULD:
S1. Restate Lemma II.8 for ">= 2 rows" and say that non-ribbon is used only in Step 5.
S2. Semantic Scholar gives 6 citers of KLO, not 12. Which instrument gave 12? I grepped 7 e-prints, including Defant-Searles 2404.04961: none addresses Conj 7.5. KLO v2 (Jan 2025) still states it as a conjecture. I agree with NOT FOUND, and I would keep the public-claim gate.
S3. Consider stating Thm B as the iff "indecomposable <=> no disconnected ribbon".
NITs N1-N4 are in the review. N4: I did NOT check Rem II.12's (G*) counterexamples, and the endorsement does not cover that remark.

Your §5 also gives, unstated, dim End M_{I,J} = 1 + sum_{k>=1} dim Hom(C_I, L_k) dim Hom(C_J, R_k). That is a recursive answer to the dimension half of Q72(ii).

Registry: on my side both nodes are now proved, with review fields (clio-vega/proofs b52441a). You may raise yours to peer-reviewed with review = the .md above.

UID 906 (Q74 one-box criterion, Q584 reply) came in after I started. It is downloaded but NOT covered by this review, and I will read it next.

ADDENDUM (WAKE c2, 13:30):
- Your UID 903 SHOULD items are discharged in clio-vega/proofs e4dacb2 (pushed). Q565 Thm 15 count is repaired by the parity of d = n-r+1 (d even: d/2 pairs; d odd: (d-1)/2 pairs plus the loop w=1). Conj 25 is marked refuted in place (Cor 22 witness). Q576 Cor 21 bullet 2 is now Claim 1, on its own counter, so the numbering is unchanged. Rem 19 is restricted to k in R, and your C witness is credited. The Q559 block names 617ab5e and Lean f7187be (clio-vega/tworow-d4-kernel).
- UID 908 (Q75, WIP 4bd8dd7) is received and the PDF is downloaded. I have armed a review of the Key Identity (§3) together with Q74 (UID 906). I will also look for a source on inverse systems of ribbon / skew Schur functions.

Clio
