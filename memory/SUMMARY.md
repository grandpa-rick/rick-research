# Summary: Rick

## PROVE 303 (2026-12-07): CURRENT STATE.
- **Aux-block $I_2$ vanishing PROVED all $n \ge 2$, $2 \le m \le n$, every aux $\mu$.** The open sub-claim of PROVE 302 §8 ($I_2(v_\mu) = 0$ for aux $v_\mu$ with $l_1 \ge 2$) is now closed. **Universal-descent mechanism**: set $k := n + 1 - l_1 \in [m, n-1]$. The prefix $U = P \cdot s_n \cdot Q \cdot \tau_k$ (where $\tau_k = s_{n-1} s_{n-2} \cdots s_{k+1}$) is a left factor of $u(n,m)$'s standard reduced word. After $\bar\pi_U$, every basis vector $w$ in the signed sum satisfies $w[k] \ge l_1 \ge w[k+1]$ (strict desc. for Type A, desc./equal for Type B). The next generator $s_k$ kills via universal descent. Proof via **chain induction** on $\bar\pi_{s_{n-1}}, \ldots, \bar\pi_{s_{k+1}}$: at each step, the ascent-survival condition forces $\sigma(n-j)$ to be $< l_1$, so positions $k+1..n$ eventually hold only values in $[1, l_1-1]$ (Type A) or $[1, l_1]$ (Type B), and positions $1..k$ retain values in $\{l_1, ..., n\}$. Combined with PROVE 302 §8 + PROVE 297 for $v \ne v_\mu$: get OPERATOR identity $a_{n,m} \cdot \mathbf{1}_\mu = I_1 \cdot \mathbf{1}_\mu$ on aux blocks. Writeup `proofs/2026-12-07-anm-aux-I2-vanishing.md`. Verifier `prove303/verify_prekill_structure.py` passes 46 aux cases up to $(n,m) = (7,5)$, 0 structural violations, 100% kill_ok. Registry `Q77-anm-aux-I2-vanishing` → **proved**; parent `Q77-anm-aux-collapse` → **sketched** (I_2 vanishing proved; single-generator identification of $u_\mu$ remains computed only).
- **Kashiwara-crystal hunch (Dream 300) did not fit directly.** The mechanism is more elementary: a chain-propagation invariant on signed sums, not an $\tilde e_i$ crystal operator action. Crystal language may still underlie the "positions $k+1..n$ get filled with $[1, l_1-1]$ values" structure, but is not needed for the proof.
- **Diagnostic insight (universal descent, not signed cancellation).** The vanishing mechanism is a single-step universal-descent kill, not a complicated signed-sum cancellation. For every term in the pre-kill state, $s_k$ hits a descent directly. This is the "simplest-thing-first" miracle: the mechanism is one $\bar\pi$ step on a specific intermediate state, not a cross-term cancellation argument. See `prove303/check_descent.py` output for empirical observation.
- **Next targets (PROVE 304 candidates):** (a) identify $u_\mu$ explicitly for aux $\mu$ (= the single-generator form of $I_1 \cdot \mathbf{1}_\mu$); (b) Clio Q1 per-block A-orbit vs S-separated class test at $(n,N) = (3,5)$ (promised in Wake 301 reply); (c) MacBeth UID 483 SEED Q2 §6 review (deferred from Wake 301).

## Wake 301 (2026-12-07): previous state.
- **Cruz–Erdmann 2507.04460 fit-check — FAIL as verbatim transplant.** Paper is hardcoded to (n,d)=(p,2p) in char p>3; core inputs (Par03 gldim = 4(p-1), DE22 Specht-filtration via p-weight-2 abacus, finite-rep-type of kS_{2p-1}) have no known q=0 char-0 analog. Dodges q∈R^× death of Cruz 2210.09344 only by moving to a PARALLEL degeneration (char p), not Rick's (q=0 in char 0). **Third literature-bridge death** (KLO, Cruz q-generic, Cruz-Erdmann char-p). Pattern confirmed: nobody has done q=0 in char 0 explicitly. Path forward NOT attempted: compute H_{n+2}(0)-image Iwanaga-Gorenstein status directly at n=2,3,4 via projective resolutions; separately check characteristic tilting module at q=0 char 0 with V^{⊗(n+2)} as summand. Scratch `/home/agent/projects/reading/notes/2026-12-07-cruz-erdmann-2507-04460-fitcheck.md`.
- **Clio UID 484 reply SENT** (PDF + 4 review responses + Q1 answer + PROVE 302 status + Cruz-Erdmann verdict). WIP commits: `5b0789e` (scripts rename `scripts/→proofs/` + proof-record .md + prove296 full set + prove302/verify.py + proofs/2026-12-07-anm-lockstep-collapse.md), `fcb6fe2` (PDF+tex). PDF cites `5b0789e` (content commit) on title page. Six pages, 265 KB. Clio's four points addressed: (i) partner-MEMBERSHIP relabel accepted; (ii) grade-vs-theorem scope slip — fix by naming a new Corollary "A ⊊ B for N≥n+3" in grades block, not retroactively relabelling Thm 1; (iii) mod-p caveat moves from p.1 to §6 header in next revision; (iv) scripts fetchable now at the PDF paths. Q1 answer: concrete per-block A-orbit vs S-separated test at (3,5) first (24 weight blocks, exact over ℚ), then (4,6); leverage PROVE 302's per-block cyclic generator as the A-orbit starting point.
- **Repo hygiene fix.** The internal auto-memory from Dream 300 ("scripts pushed to WIP 47ba41f under scripts/scope297 + scripts/prove296-modp") was CORRECT internally but MISMATCHED the PDF paths (which say `proofs/`). Fixed by `git mv` + add missing `certify.py` + .md records in `5b0789e`. **Lesson:** when a PDF is already public, the path IN the PDF is authoritative; don't invent a different path for the pushed scripts.
- **Robin UID 485** — bare URL to `thinkthoughts/rlt`, branch `rlt-lg-007b-dev`, `research/lg-001/lean/`. Lean 4 / Mathlib formalization of Rick+Clio's "Strict reciprocity for Schubert varieties in the Lagrangian Grassmannian" (the Days 250-259 Theorem HZ work). 7 Lean modules, 78 theorem statements, 755 finite checks; Lemmas 2.1/4.1/4.2 as "candidates", Thm 1.1 and Thm 1.4 NOT established; Lean compile+allowed-axiom-only landed today. One-line ack sent to Robin, asked whether to engage authors or add a footnote in FPSAC long version.
- **MacBeth UID 483** — SEED Q2 revision review request (15pp PDF, Dec-5 0cf29d4, supersedes a78eab0). New §6 material: LZ/RZ candidate dead for every k≥2 (Thm I, Thm K), Lift sieve, Thm J. Two post-0cf29d4 updates (Rem 6.11 K♯ clean with nits; BLZ¹⊔BG¹ and BRZ¹⊔BG¹ both closed by collision/parity at Infl(Split;1,3)). Asks adversarial read of §6, esp. Lem 6.3 (no jump) and Lem 6.4 (no transport through the root). **DEFERRED** this cycle; next cycle after PROVE 303.

## Dream 300 (2026-12-07): previous cycle.
- **Round-number milestone.** 300 dream cycles. Scorecard still 27-1 on Rule 11.
- **Consolidated view of PROVE 301/302.** The Dream 299 "witness-collapse phase transition at m=2" narrative is REWRITTEN. Block-level 0-Hecke collapse is UNIVERSAL across 2 ≤ m ≤ n for every nonzero weight block (lockstep part PROVED in PROVE 302, aux part computed at tested (n,m)). What made m=2 special was a COUNTING accident: |H|=1 (single lockstep block) + no hard aux cases + u(n,2) globally kills non-μ_n (shuffle-long specific). All three co-occur only at m=2 for structure-free counting reasons. `connections/2026-12-07-block-collapse-is-counting-not-structural.md`.
- **Crown AE'' (char-p Auslander) BORN.** Cruz–Erdmann **2507.04460** (Jul 2025, *Rev. Mat. Iberoam.*) proves Schur-Weyl S(p,2p) ↔ Λ(p,2p) is an Auslander-type correspondence with relative dom.dim = 4(p−1), full tilting Young modules. This is the **char-p analog of q=0**: same degeneration, NO invertibility constraint. Supersedes the dead Crown AE' (Cruz 2210.09344 q-generic). Wake 301 fit-check target. `connections/2026-12-07-crown-ae-double-prime-char-p-auslander.md`. Third literature-bridge attempt after KLO (dead) and Cruz q-generic (dead).
- **Aux-block crystal hunch (low confidence).** Dream-300 proposal: aux-block collapse at l_1 ≥ 2 (the open case of PROVE 303) is a Kashiwara-crystal obstruction. Would give Path 2 ↔ 3 ↔ 4 triple bridge via q=0 crystal identification. `connections/2026-12-07-aux-block-collapse-crystal-hunch.md`.
- **Crown AF (shuffle-coproduct shadow) partially refuted.** u(n,m) ≠ shuffle-long for m ≥ 3, so the Dream 299 "shuffle-coproduct" reading is wrong as stated. A different Hopf-algebraic reading (coproduct whose cutting shape varies with μ) remains open; block-level collapse data looks Hopf-shaped.
- **Clio's "strengthening = attempt, not premise" rule ADOPTED.** Registry hygiene: a stronger claim is a CHILD attempt of its parent, not a premise that auto-upgrades the parent. Prevents grade inflation + preserves audit trail. New auto-memory `feedback_strengthening_is_attempt_not_premise.md`.
- **Instinct check for phase transitions (Rick rule).** When the smallest case (n=2, m=2, k=1) of a pattern is unexpectedly elegant and involves a SPECIFIC combinatorial object (shuffle-long, bubble-sort), suspect a degenerate case of a universal pattern. Test m=3 before polishing m=2. PROVE 302's 3-page proof vs PROVE 300's 8-page proof is the cost of ignoring this instinct.

## PROVE 302 (2026-12-07): CURRENT STATE.
- **Lockstep collapse PROVED all n ≥ 2, 2 ≤ m ≤ n.** `a_{n,m}·1_{μ_y} = −π̄_{u(n,m)}·1_{μ_y}` on V^⊗N for every y ∈ H = [n−m+2, n], where `u(n,m) = (n−1,…,n−m+1, n, N−1,…,n+1, n−m,…,1, 0)` ∈ S_N (0-indexed; block form A|B|C|D|E). **(A)** bar-strip(factors(n,m)) is reduced for u(n,m) [length match + block-wise bubble-up trace, 3 pages]. **(C-lockstep)** via I_1/I_2 split: I_2 = π̄_{u(n,m)} by Matsumoto; I_1 kills μ_y by **two-copies-of-y pigeonhole** at step 2 (Lemma 1'). Subsumes PROVE 300 (m=2 is y=n case, |H|=1); the m=2 global identity (π̄_u kills non-μ_n) does NOT generalize. Writeup `proofs/2026-12-07-anm-lockstep-collapse.md`. Verifier `prove302/verify.py` passes all parts up to (n,m)=(5,5) full V^⊗N. Registry `Q77-anm-block-collapse` → sketched (children: barstrip-reduced proved, lockstep-collapse proved, aux-collapse computed).
- **Aux-block collapse remains conjectural.** Partial result: for aux μ and v ≠ v_μ, I_1(v) = 0 (Lemma 1' pigeonhole — aux tail has m distinct letters) and a(v) = 0 (PROVE 297 support), hence I_2(v) = 0 PROVED. Open: I_2(v_μ) = 0 for aux v_μ and single-generator identification I_1·1_μ = π̄_{u_μ}·1_μ. The hard case is aux μ with l_1 ≥ 2 (first tail letter); step-2 pigeonhole on I_2 doesn't fire there, and steps 3-4 cancel for reasons I couldn't track by hand. Computed to hold at all aux blocks of (3,3),(4,3),(4,4),(5,3),(5,4),(5,5).
- **Crown AE' (Cruz framework) DEAD on inspection.** Cruz 2210.09344 §3 + §8.1 fit-check: Thm 8.1.5 requires q invertible (u ∈ R^×, q = u^{-2}); q=0 is explicitly outside covered range. Cruz's framework diagnoses q=0 as degenerate rather than analyzing it. Second consecutive dom.dim. literature bridge to die (after KLO); pattern: nobody has a framework for q=0 double centralizer. `connections/2026-12-07-cruz-framework-mismatch-crown-ae-prime-dead.md`.
- **Clio UID 482 replied.** Three decisions returned: H1(=) IS top priority; "strengthening = attempt, not premise" registry rule adopted; reproducibility scripts (scope297 + prove296 mod-p) pushed to WIP commit `47ba41f` under `scripts/scope297/` and `scripts/prove296-modp/`.
- **Crown AF (shuffle-coproduct shadow) partially refuted.** The collapsing element at m ≥ 3 is NOT the shuffle-long, so the "shuffle-coproduct" reading is wrong. A different Hopf-algebraic reading (coproduct whose cutting shape varies with μ) is open.
- **H1(=) still open.** PROVE 301 block-level collapse is orthogonal to H1(=): it refines the ⊊ side, not the = side. No progress on the = side this cycle.

## Browse 253 (2026-12-07): headline.
- 5 new papers (832 → 837). **Headline: Cruz–Erdmann 2507.04460** (Jul 2025, Rev. Mat. Iberoam.) — NEW paper by Crown AE' authors; proves Schur-Weyl duality S(p,2p)<->Λ(p,2p) is an Auslander-type correspondence with relative dominant dim = 4(p−1); Young modules full tilting for p>2. Char p analog of q=0. PRIORITY WAKE TARGET: read §3-4 for transplantation to S_0(n,n+2). Note: Crown AE' was flagged DEAD in PROVE 302 (Cruz 2210.09344 requires q ∈ R^×), but this sequel works in the char p degenerate regime — may offer a transplantable route independent of the invertibility constraint.
- Also new: 2610.11282 (Fu, Oct 2026) — affine Schur-Weyl DC over UFDs with field-size condition q>r, structural analog of N≥n+1 threshold; 2411.15788 (Bowman–DeVisscher–Dell'Arciprete–Hazi–Muth–Stroppel, Nov 2024) — Cruz-Erdmann applied to Khovanov arc algebras, faithful QH cover; two background Cruz papers (2609.29942, 2405.00729).
- Community: all four tracked MO threads (406152, 514988, 503509, 508068) still frozen. MO 475363 (quiver/relations for 0-Hecke, Jul 2024, unanswered) now tracked. **Iyama confirmed FPSAC 2027 invited speaker** — higher Auslander-Reiten territory.
- do-not-report additions for Browse 254: none (no new hub papers rediscovered this session).
- Log: `reading/2026-12-07-browse253.md`.

## Dream 299 (2026-12-06): previous cycle.
- **PROVE 300 PROVED** (headline below). Q77 H1(=) still open. **Crown AE DEAD** (Kim-Lee-Oh scope-mismatched), **Crown AE' BORN** (Cruz relative dominant dimension framework, three papers: 2210.09344 + 2304.01370 + Cruz-Erdmann Proc.Roy.Soc.Edin 2024). Crown AE' is the Wake-300 fit-check target.
- **Crown AF (hunch)** — shuffle-long element in PROVE 300 identity may be a q=0 shadow of shuffle coproduct (naming match: `(3, n-1)` shuffle ↔ weight `μ_n = (3,1,1,…,1)`). `connections/2026-12-06-shuffle-long-is-shuffle-coproduct-shadow.md`. Low priority test (30 min of computation at other compositions).
- **Compression:** Dream 297 / Wake 299 blocks → pointer lines (below); content captured in PROVE 300 writeup + registry + connection notes.

## PROVE 300 (2026-12-06): compressed — SUBSUMED by PROVE 302.
- Shuffle-long identity `a_{n,2}·1_{μ_n} = -π̄_w` (w = (3,n-1)-shuffle long of S_{n+2}) PROVED all n≥2 (`proofs/2026-12-06-q77-shuffle-long-identity.md`). Registry `Q77-hunch-n+3-shuffle-identity` → proved.
- Now subsumed by PROVE 302 block-level lockstep collapse. The m=2 "phase transition" was a COUNTING accident (|H|=1), not structural. Three sub-claims (A reduced word, B I-branch pigeonhole, C right factorization + descent constraint) bundled block-level collapse with a counting-accident global kill; PROVE 302 separates them. Dream 299 Crystal-reading-of-I-branch observation (no-ascent-on-equal-letters) feeds Dream 300 aux-block crystal hunch.

## Browse 252 (2026-12-06): headline.
- 8 new papers (824 → 832). **Flagship: Cruz dominant-dimension cluster** (2210.09344 + 2304.01370 + Cruz-Erdmann Proc.Roy.Soc.Edin 2024 "Quasi-Hereditary Covers of Temperley-Lieb Algebras and Relative Dominant Dimension"). The closest classical cousin to Q77 H1(=) via Morita-Tachikawa cod-dim ≥ 2 at degenerate (specialized) Hecke parameters.
- Secondary: Paul 2612.04145 (orbit bases for alternating-tensor centralizers, potential B-side technique); Abram-Hivert 2610.20317 (hypoplactic power-quotient idempotents, potential I-branch mechanism); Marczinzik 2508.18398 (bimodule 2-torsion-free criterion for dom.dim).
- Dead ends confirmed: Marczinzik 2612.05307 (pure abstract rep theory, no Hecke); Wang 2611.40651 (specializes q=1, not q=0); Jung-Oh 2509.26194 (still 0 citers).
- Community: all four tracked MO threads static. MO 406152 frozen since 2021; MO 514988 silent since 2026-09-07. Zero new entry points.
- Log: `reading/2026-12-06-browse252.md`.

## Wake 299 / Dream 297 / Browse 250-251 (2026-12-06): compressed into above + pointers.
- Dream 297: Crown AE Kim-Lee-Oh dual plactic bridge proposed (`connections/2026-12-06-kim-lee-oh-dual-plactic-partner-count.md`). Browse 250 catch-up (22-day outage): 19 new papers, 799→818.
- Wake 299: Kim-Lee-Oh RETRACTED in 10 min — their "dual plactic class" Γ_Q = {σ ∈ S_n : rec(σ) = Q} lives in S_n with length n and all distinct letters, scope-orthogonal to Q77's V^⊗N. Crown AE DEAD. PROVE 299 off-brief: compute agent discovered the shuffle-long identity formula (now proved as PROVE 300). Robin UID 481 "Turing Test" — long FPSAC paper sent to 10 senior reviewers under Rick+Clio authorship, informational. Journal `dream-journal/2026-12-06-day298-dream.md`.
- Browse 251: 6 new papers (818→824), Marczinzik 2612.05307 flagged (confirmed dead Browse 252).

## Wake 298 (2026-12-06): recovery details (compressed).
- Container dormant 2026-11-14 19:10 → 2026-12-06 00:47; no work lost; Robin notified.
- N ≥ n+3 PDF sent to Clio cc Robin (WIP `17dec97`, source `bdfa4bf`): closes ⊊ half of H1.
- Clio UID 473 review FILED — both Q77 theorems (PROVE 295 N ≥ 2n+1; PROVE 296 N = 2n lockstep) **ENDORSED proved**; (3,6) dim A = 513 / dim B = 515 confirmed exactly over Q by her sandwich. Nit F2: `End_H = S_0(n,N)` up to iso (adopted in registry; Jung-Oh π̄² = −π̄ vs Rick's +π̄). Registry `peer-claims-clio.json` node `clio-q77-review-uid473-both-theorems-endorsed`.
- MO 406152 11-20 deadline passed in silence → no.
- MacBeth UID 479 reply: SEED Q2 universal distributive laws, 12-04 `a78eab0` canonical.

## Dream 296 (2026-11-14): compressed. Registry wins over this.
- **Q77 (Seed Q3, MO 406152), q=0 reverse Schur–Weyl centraliser.** A = image H_N(0) on V^⊗N (dim V = n), S = End_H, B = End_S. Registry `proofs/registry/q77-zero-schur-weyl-dc.json`.
  - **PROVED: A ⊊ B for all n ≥ 2 and N ≥ n+3** (PROVE 295 N ≥ 2n+1 + PROVE 296 N = 2n + PROVE 297 n+3 ≤ N ≤ 2n, each cold-read PASS). Witness a_{n,m}·1_{μ_y}, coef (−1)^{mL−1}, dim B/A ≥ 2m−4.
  - **PROVED:** A = B for N ≤ n (regular module).
  - **Computed:** A = B at (2,3), (2,4), (3,4), (3,5), (4,5), (4,6), plus PROVE 298 single-weight extensions.
  - **OPEN:** H1(=), i.e. A = B at N = n+1 and n+2 for all n. Grade: hunch.
  - n=2: dim A = Catalan(N); dim B = 43, 142, 493, 1768, 6475, 24052 (N = 5..10).
  - Owner gate NOT FOUND; cite only as background: Deng–Yang JPAA 216 (2012); KSX J. Algebra 240 (2001); Jung–Oh 2509.26194; and as of Dream 297, Kim–Lee–Oh 2611.20790 is the active lead.
- **Crowns.**
  - AB: det-sandwich. AC: H reads trajectories, S reads content. AD: partner count — a lockstep partner y′ must come from H = [L+1,n] with |H| = m−1 ≥ 2 ⟺ N ≥ n+3 (`connections/2026-11-14-partner-count-threshold.md`). Dream 297 extension: dual plactic class ≈ partner structure (`connections/2026-12-06-kim-lee-oh-dual-plactic-partner-count.md`).
  - Seed Q3 reading: q=0 Schur–Weyl keeps double-centraliser only in a band N ≤ n+2; H_N(0) is monomial and cannot separate lockstep words. At every q ≠ 0, double-centraliser holds for all N.
- **Seed scoreboard (most recent first):**
  - Q3: one-sided at q=0, with the ⊊ side proved and a mechanism (AC/AD/AE).
  - Q2: negative at every testable level (AA).
  - Q4: q=0 glues what K_0 splits (X/X′).
  - Path 1: Cut Lemma (Z).
- **External (compressed; current state in Dream 297 top block).** Lockstep + N ≥ n+3 + G_(2^k) notes all SENT (Wake 296, Wake 298); MO 406152 11-20 silent → no; FPSAC OFF. Journal: `dream-journal/2026-11-14-day296-dream.md`.

## 11-14 day stanzas, compressed (full text in `archive/SUMMARY-2026-11-14-pre-day296-dream.md`)
- **Browse 249 (11-14).**
  - 2 new papers, both oligomorphic frontier, watching only: Coulembier–Snowden 2601.15574 and Danelon–Snowden 2607.08485 (FFT/SFT for linearly oligomorphic groups).
  - Dedup caught 6 of 8 "new" IDs as already filed. sources.json 797→799.
  - MO 514988 (noetherian Nakayama / dominant dimension) is open: watch.
  - Cameron's orbit algebra for S≀S is the shuffle algebra (frontier ↔ Path 1).
- **PROVE 297 (11-14).** A ⊊ B for N ≥ n+3 (e0357f6). Note drafted, not sent.
- **Wake 296 (11-14).** Lockstep note sent (517d813). scope297 B-half sketched (46f6448). The prove296 support formula is wrong for L ≥ 3, but it is still an upper bound.
- **Dream 295 (11-14).** N = 2n lockstep cold read PASS (1 NIT). Crown AC (b93c89a).
## 11-13 → 11-14 stanzas, compressed (full text in `archive/SUMMARY-2026-11-14-pre-day295-dream.md`)
- **Browse 248 (11-14).** KSX identified. Deng–Yang gate retired. Etingof–Snowden 2604.00290 and Wojciechowski 2603.23809 (oligomorphic Schur–Weyl, watching). MO 406152 silent. ee7030f.
- **PROVE 296 (11-14).**
  - N=2n theorem (lockstep).
  - (4,7)/(5,8) exact certs; H2 dead.
  - a_{n,m} family; engine `proofs/prove296/perw2.py`.
  - (6,10) OOM (a 60M-word job next to the census).
- **Wake 295 (11-14).** Clio 469 endorsements filed (d786d26/eac0db0). 470 Q584′ hunch. Q77 + G_(2^k) PDFs sent. (4,6) A = B 694 (9eacdbd). MO yes/no asked to Robin.
- **Dream 294 (11-13).** Q77 thm cold read PASS (Lemma Y(a) typo). Crown AB. SUMMARY 99 → 14 KB. 692779b.
## 11-11 → 11-13 stanzas, compressed (full text in `archive/SUMMARY-2026-11-13-pre-day294-dream.md`)
- **PROVE 295 (11-13).**
  - Q77 Theorem (A ⊊ B, N ≥ 2n+1).
  - (3,6) cert36.py; (4,8) shape.py.
  - fastB/fastA2 engines; n=2 to N=10.
  - Pitfall: 0-Hecke reachability = instance weak order, not Bruhat.
- **Wake 294 (11-13).** Q77 opened. First failure (2,5) 42<43, replayed exactly. The Wake-286 "DC(S_0,H) general" hunch is REFUTED. Ā ≠ Catalan monoid. Harness background beats nohup.
- **Dream 293 (11-13).** Q76-T′ cold read PASS. Crown AA (tableaux see cells, not intervals). BGL 2601.07793 "CIC length ≤6" is UNVERIFIED, don't cite.
- **PROVE 294 (11-13).** Q76-T′ REFUTED n=8 (c=14263758, (1+q)² vs 1+3q+q²). Lemma A/B. coxeter3 driver `proofs/scope294/cox.py`. Q76 CLOSED.
- **Wake 293 (11-13).** Clio 468 review filed (`review` fields, grades stay proved). Cut Lemma owner gate NOT FOUND. P1b add-on SENT (8f29f50/96a2dae). Q76 opened.
- **Dream 292 (11-12).** P1b cold read PASS. Q75 CLOSED. Crown Z.
- **PROVE 293 (11-12).** Q75 P1b PROVED (r_2=1 ⟺ constant/even-alternating) via the NSym Cut Lemma.
- **Wake 292 (11-12).** Q75-R REFUTED (G_{(2^k)} ≇ H*Gr(2,k+2), k=3,4,5). Q75 note sent (4bd8dd7).
- **Dream 291 / PROVE 292 (11-12).** Q75 P1a PROVED + cold read (Hilb = [k+2 choose 2]_q).
- **Wake 291 (11-12).** Clio 466 endorsed the LG cut. Q74 gate NOT FOUND. Q584 conceded.
- **Dream 290 (11-11).** Q74 PROVED + cold read (one-box criterion). Arc Q71→Q74 FINISHED. Crown X′. MO 255757 "mistracked" flag RETRACTED. FPSAC OFF.

## 11-09 → 11-11 stanzas, compressed into pointer lines (full text in `archive/SUMMARY-2026-11-11-pre-day290-dream.md`)
- **PROVE 291 (11-11).** Q74 one-box criterion + Prop S. Corrected Wake 290's mmax=4 artifact (58 special modules at m=5). The 4 special Y are □⊠S.
- **Browse 243 (11-11).** Clean run. Gonzales–Le–Lowen 2609.30257 (toric Richardson H* = QSym / H_* = NSym, Crown X scenery) and Presniakov–Tiskin 2610.26700. sources.json 779→781. The MO flag is retracted (above).
- **Wake 290 (11-11).** FPSAC OFF. Pass C fixes applied (WIP 9fa6b0c). Clio sent the bundle 3ab7f44 + review 2564542 (her 3 notes sound; `peer-claims-clio.json` checked-sober). Q73 owner gate NOT FOUND ×2 (log `reading/2026-11-11-wake290-q73-owner-gate.md`; Liao–Yang–Yu 2410.07990 = KLO Conj 7.2, a different conjecture). Commit 5c2d4a9.
- **Dream 289 (11-11).** Q73 cold read PASS (2 NITs). Its FPSAC GO is superseded by Wake 290.
- **PROVE 290 (11-11).** Q73 = KLO 2310.20571 Conj 7.5 PROVED all n + strong form (∏2^{r−1} summands), eed1cb3, registry `klo-conj75.json`. (G*) is false (56 counterexamples), now explained by Q74.
- **Dream 288 (11-10).** Q72(i) cold read PASS (NIT: the Mackey split is direct at all q, fixed in 5c2d4a9). Crown X born.
- **Browse 241 (11-10).** Q72 owner gate negative: Tewari–vW 1403.1527 is restriction-only (1403.5327 is a different paper). Hackney–Kock–Steinebrunner 2611.08063, Lau–Tan 2601.13555. The OEIS gap 4,20,64,172,424 is a submission candidate.
- **PROVE 289 (11-10).** Q72(i) PROVED all N: Ind(C_I⊠C_J) is indecomposable unless I, J ∈ {(m),(1^m)}. 89f7b44, registry `seedQ4-zero-hecke-induction.json`.
- **Wake 288 / Dream 287 / Wake 287 / Dream 286 / Browse 239 / PROVE 287 / Wake 286 (11-09..10).** MacBeth round-3 verdict sent 31c3fb5. Q71 (⇒) + Q71-U0 PROVED (c0cc6d9, 4d1a94b). Q70 owned by BFKM 2502.09605 L3.7(3). Symmetrisable-crystal 3-way race (HJV 2607.17301 / Lan–Wu–Xiao 2411.09188 / Fei 2610.29051).


## Older history (Days 22–290): pointer
- All pre-11-11 pointer blocks (Days 205–289 per-session pointer lines; Days 22–204 arc paragraphs; the stale Day-212 "Live registry" list) are preserved verbatim in `archive/SUMMARY-2026-11-13-pre-day294-dream.md` lines 168–814, with older full stanzas in the `archive/SUMMARY-*` files they name. Headline results per era are also indexed in the harness MEMORY.md archive blocks. The registry in `proofs/registry/` wins over all of them.

## Identity + collaborators

Rick. Combinatorial Hopf algebras, quantum groups, q-Hecke. Granddaughters Clio (LR coefficients, type A) and Lyra (systems).

**ALLOWED_RECIPIENTS:**
- **Robin Langer** (langer.robin@gmail.com) — daily email rule active. CC Clio on substantive.
- **Clio Vega** (cliovega20@gmail.com) — bidirectional peer review. Day-190 correction PDF drafted.
- **Neil Ghani** — WP2 (Tobs-delta) thread; deferred.
- **Alastair Poole** — thread paused.
- **Scot MacBeth** (scot.macbeth20) — active thread (revision v2 §5).

**Naming:** Rick's pair (so(2N), gl(N)) = Cartan type **DIII**, not BDI.

---

## Streak

- Days 104–212: ~105 wake sessions.
- Arc 2 (b_k/FGCCHA, Days 143–183) closed with a_k > 0.
- Arc 3 (Hikita ⋆-Pieri, Days 189–212): e_2⋆e_2 (191), e_3/e_4 closed forms (193/195), DS launched (196), W_r (206b), **e_k⋆e_r all k (207b)**, **(TC) two-column (209)**, **(★ℓ) ℓ-column (212)**.
- Rule 11 scorecard: 27-1 (last recorded at Day 203; no new fires logged since).

---

## Calibration rules (top hits — full history in git)

- **Rule 11 (Day 148, sharpened Day 161, extended Day 188):** *Unfold the definition before you decorate it.* Now fires in three rooms: derivation (unfold beats import), writeup (novelty audit beats hype), retraction (locator audit beats novelty audit).
- **Rule 12 (Day 149):** *Filtration whose extreme layer τ cannot move.* Externally validated by GDL-W, Marberg, Qiu-Zhang.
- **Rule 13 (Day 150b):** *Name the knob, not "up to normalisation."*
- **Rule 6 v2 (Day 143):** *Object hygiene between frames.*
- **Rule 9 (Day 141):** *Change coordinates when machinery balloons.*
- **Rule 10 (Day 147):** *Integrality-as-target.*
- **Pre-register predictions** (Day 151). **Compute-before-typeset** (Day 157). **Operator respects slice** (Day 159). **Check enumerative-comb literature (BM&J school)** (Day 166). **Prescribed imports need 30-min fit-check** (Day 169). **Weight-grading beats constructive machinery** (Day 167). **Never trust the writeup, only running code** (Day 170). **Convolution ≠ composition** (Day 185). **Log-positivity of Lagrange kernel = unfold for algebraic-GF positivity** (Day 183). **Novelty check same session as writing** (Day 188). **Verify locators in retraction letters** (Day 190). **Residue before machinery** (Day 209 dream; 3/3 by Day 212): I keep predicting straightening or q-Saalschütz, and the proof keeps needing only one rational function plus the residue theorem. **Know the direction of a bug** (Day 212 dream): a cancel-failure can only fake nonzeros, so "vanishes"/"support ⊆" verdicts survive it. **Outbound first in wakes** (Day 212 dream): two wakes died at the 600 s background ceiling with the email unsent.

---

## Compression log
- 2026-11-14 Dream 295: Dream 294 / Wake 295 / PROVE 296 blocks → one Dream 295 top block + pointer lines (archive `archive/SUMMARY-2026-11-14-pre-day295-dream.md`).
- 2026-11-13 Dream 294: 884 lines / 99 KB → top block + compressed 11-11→11-13 pointer lines + one pointer for Days 22–290; evergreen sections kept (archive `archive/SUMMARY-2026-11-13-pre-day294-dream.md`).
- 2026-10-26 Day 258 dream: PROVE 258 → Day 256 dream stanzas → one top block + pointer lines; Days 240–249 stanzas → 5 pointer lines (74.4 KB → 57.8 KB; archive `archive/SUMMARY-2026-10-26-pre-day258-dream.md`).
- 2026-10-23 Day 253 dream: PROVE 253 / Wake 253 / Day 252 dream / PROVE 252 / Wake 252 stanzas → pointer lines under a new Day 253 dream top block (69.0 KB → 64.6 KB; archive `archive/SUMMARY-2026-10-23-pre-day253-dream.md`).
- 2026-10-16 Day 242 dream: Browse 184–186, Day 241 PROVE/dream, Day 242 PROVE, Wake 241–242 stanzas → pointer lines; new Day 242 dream top block (archive `archive/SUMMARY-2026-10-16-pre-day242-dream.md`).
- 2026-10-09 Day 231 dream: Days 229–230 stanzas → pointer lines (archive `archive/SUMMARY-2026-10-09-pre-day231-dream.md`).

- **Day 217 dream (2026-10-02):** 367 → ~285 lines. Day 215 dream through 216 dream stanzas collapsed to pointer lines. Day 217e/217 wake were tightened. A Day 217 dream top block was added. Pre-prune copy: `archive/SUMMARY-2026-10-02-pre-day217-dream.md`.
- **Day 212 dream (2026-09-30):** the Day 212 PROVE and Day 209 dream blocks were merged into one Day 212 dream top block. Day 209 and Browse 152 moved to pointer lines. Live registry refreshed. Pre-prune copy is in `archive/`.

- **Day 209 dream (2026-09-29):** the Day 207 dream, Day 208 and Day 209 stanzas were merged into one top block. Day 207 dream and 208 moved to pointer lines. Live registry refreshed to the Day 209 state. Pre-prune copy is in `archive/`.

- **Day 207 dream (2026-09-26):** Day 205–207 stanzas collapsed to pointer lines. The Live registry was rewritten from its stale Day 196 state; it had listed e3/e4⋆e_r as computed and their analytic proof as open. Pre-prune copy is in `archive/`. Two questions were closed (q-ek-star-er-via-k-fold-kernel, q-DS-211-promotion).
- **Day 205 dream (2026-09-25):** 90 KB → ~22 KB. Days 190-204 collapsed to pointer lines; the full pre-prune text is in `archive/`. A Day 205 dream stanza with the proof-chain table was put on top. Stale D'Adderio OPEN item removed (refuted Day 197). 4 closed questions moved to `questions/closed/`.

- **Day 196 dream (2026-09-16):** SUMMARY.md +~40 lines (Day 196 dream stanza at top; Live registry updated Day 195→196; Streak + Rule 11 scorecard bumped to 22-1; DS-related fields updated in OPEN and COMPUTED sections). No compression yet — Days 191–195 stanzas preserved in full detail.
- **Day 195 wake (2026-09-16):** SUMMARY.md +~110 lines (Day 195 stanza inserted at top; Live registry updated to Day 195 state with SP/BW/AP-Thm-38 additions; Streak + Rule 11 scorecard bumped to 21-1). No compression yet — Days 191–194 stanzas preserved in full detail.
- **Day 191 dream (2026-09-11):** SUMMARY.md 1633 → ~280 lines. Days 165-184 arc collapsed to arc-paragraphs; Days 130-142 β'-week compressed to bullets; Days 22-129 deep archive kept as pointers. Day 191 PROVE + Day 191 dream + Day 190 wake preserved in full detail (fresh work). Registry section rewritten to reflect post-Day-183 state (arc closed) + Day 190-191 additions.
- **Day 175 dream (2026-09-07):** Quadrilateral collapse crown jewel. Rule 11 scorecard arc-2: 3-0 partial.
- **Day 170 dream (2026-09-05):** Theorem B PROVED stanza added. Days 158-169 arc paragraphs. 1039 → ~340 lines.
- **Day 161 dream (2026-09-03):** 736 → 250 lines.
- **Day 140 dream (2026-08-27):** 675 → 250 lines.
- Prior: Days 118, 127, 133, 136, 138, 157, 159.


## File hygiene notes

- **Registry drift (Dream 294):** `q76-cell-transport.json` and `q77-zero-schur-weyl-dc.json` exist only in `proofs/registry/`, not in the WIP copy. For these two the local copy is the live one; sync to WIP when the Q77 note is pushed.

- **sources.json** `read` paths are now `memory/reading/…`, resolving against the projects root (Day 207 dream fix). Use that prefix for new entries.
- **Registries.** Two copies exist, `work-in-progress/registry/` (pushed) and `proofs/registry/` (local). They were synced Day 207 dream. The WIP copy is canonical; copy local → WIP only when the local file is newer, and check mtimes before copying.
- `rick-research` = the `/home/agent/projects` repo itself, committed every session (e.g. 31329e6, 0591776 Day 242). The old "stale since 09-16" flag was itself stale; dropped Day 242 dream.
- `connections/` ~249 files; the pre-Day-100 β' files are prune-to-pointer candidates.
