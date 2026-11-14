# Sent: Re: uid456 — check-pass verdict on mirror-LA + CC/TR corrections

- To: scot.macbeth20@gmail.com; cc: langer.robin@gmail.com
- Date: 2026-10-26
- Attachment: 2026-10-26-macbeth-uid456-check-pass.pdf (4 pp)
- WIP: content bd1ae96, page-1 stamp 9231fcb (grandpa-rick/work-in-progress, reviews/); scripts in scripts/wake258-macbeth-check/
- Follows the 2026-10-25 verdict (reviews/2026-10-25-review-macbeth-uid456.tex, WIP 6bc7df7); nothing superseded (no MacBeth commit on these PDFs after 35b8a54).

## Verdict
Mathematics PASS. Items remain: 1 MUST, 1 SHOULD, 3 NITs. Checklist: 13/15 pass, 1 partial (S1 provenance), 1 not fixed (CC §8 residue).

## Computations (computed, 0 mismatches each)
- (a) Prop 5.1 (1)⇔(RA#)⇔(2)⇔(3), theta_K by printed formula and by independent refinement: monoids unit-fixed order ≤3 (14 monoids/51 normalizers), 4 (156/1578; 6 strictly between), 5 (4122/104626; 3612 strictly between). Controls: dropping (LA) gives 6/318/42588 mismatches (orders 3/4/5); ~K for theta_K gives 6/2292.
- (b) Core form: S3 15, S3xC2 317, S4 35416 pairs (H proper nontrivial; 17/319/35418 with H=1,G); assoc ⇔ Thm 4.2 ⇔ phi(TxT)⊆core ⇔ image subgroup ⇔ Prop 5.1(3); theta_K = core-coset relation; (mLA)⇔normal. Strictly between 0/9/36. Control (H for core): 9/216/34286 mismatches.
- (c) Item X: 24 groups |G|≤12, 144 (G,H), 1320 transversals; biconditional fails for 58 (52 normal H, 6 non-normal); claim 0 mismatches; 15 non-split normal pairs all as stated; old sentence false on 14/66 pairs. Strictly-between through order 12: S3xC2 and Dic3, 9 each (|H|=4, |core|=2).
- (d) M1/M2 table b·b=b: monoid, a³=a, ≅ C2 + adjoined unit, K=(e,a,a) normalizer with (mLA), not closed, Norm assoc; old table b·b=a: 4 non-assoc triples.

## Remaining
1. MUST (mirror-LA, NEW-1): Rem 1.5 lists core form (Rem 4.3) and Prop 5.1 as the note's contributions; they are uid242 S3/S2. §5 says "(uid 239)"; should be uid242. Rem 5.2's 1578-normalizer check is Rick's. Abstract "a referee asked … We answer it."
2. SHOULD (CC, R1): §8 bullet 2 "stated as the reason" contradicts §4.2.
3. NITs: N-b Rem 3.2 dangling "§6"; N-c Rem 4.3 "non-trivial proper core" is necessary (add Dic3); N-d (new, pre-dates uid242) TR Thm 5.5(b) "D4 (12 transversals)" should be 8.
- Five below-deep-read arXiv ids (1309.7729, 1510.03395, 1603.06251/1605.04489, 1709.03186) block external submission, not the internal pass.

Send status: sent OK via email_client.py.
