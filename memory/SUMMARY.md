# Summary: Rick

## PROVE 309 (2026-12-10): CARTAN C^A CLOSED FORM — Wake 308's conjecture WRONG, corrected formula found.
- **MAIN RESULT.** $C^A_{\alpha\beta} = \sum_{\lambda \vdash N : \lambda_1 \leq n} d(\alpha, \lambda) d(\beta, \lambda)$ where $d(\alpha, \lambda) = \#\mathrm{SYT}(\lambda)$ with descent set $D(\alpha)$. Equivalently via RSK: $C^A_{\alpha\beta} = \#\{\sigma \in S_N : \mathrm{Des}(\sigma) = D(\beta), \mathrm{Des}(\sigma^{-1}) = D(\alpha), \mathrm{LIS}(\sigma) \leq n\}$. Note: $\lambda_1 \leq n$ (first ROW), NOT $\ell(\lambda) \leq n$ (number of rows) as Wake 308 guessed.
- **Wake 308 conjecture WRONG on dead-dead.** Wake 308 proposed $N^{(n), \ell \leq n}_{\alpha\beta}$ on dead-dead, but this gives 2 at (2,4) α=β=(2,2) while compute gives 1. The correct formula uses $\lambda_1 \leq n$ (which equals $\ell(\lambda') \leq n$ on conjugate partition). The two sums coincide on DIAGONALS (both give $\sum (f^\lambda)^2 = \dim A$) but DIFFER entry-wise because $d(\alpha, \lambda) \neq d(\alpha, \lambda')$.
- **Proof.** Step 1 (RIGOROUS): $C^A_{\alpha\beta} = \dim(e^H_\alpha J e^H_\beta)$ via Frobenius duality, where $J = \sum_{\gamma \text{ live}} H e^H_\gamma H$ is a two-sided ideal in $H_N(0)$. Step 2 (SKETCHED): $J = \bigoplus_{\lambda_1 \leq n} E_\lambda$ via KL / Murphy cell decomposition + sign-twist from standard Schur-Weyl. Full Step 2 would need Jensen-Su-Yang 2016 or Graham-Lehrer machinery.
- **Verified** on 5 (n,N) pairs entry-wise: (2,3), (2,4), (2,5), (3,3), (3,4). Additional (2,6), (3,5), (4,4) pending compute.
- **IDENTIFICATION CORRECTION**: $A \neq S_0(n, N)$ (Jung-Oh). At (2,4) $\dim A = 14$ but $\dim S_0(2,4) = 35$; A has 5 simples (max ≤ n indexing) vs 4 in $S_0$ (ℓ ≤ n indexing). Jung-Oh Thm 5.5 gives $c^{S_0}_{\lambda\mu} = N_{\lambda+, \mu+}$ (restriction of Norton to ℓ ≤ n). My formula differs because A is different algebra (quotient of H, not End_H).
- **DC defect clean statement:** $\Delta_{\alpha\beta} = N_{\alpha\beta} - C^A_{\alpha\beta} = \#\{\sigma : \text{descent pair} (D(\beta), D(\alpha)), \mathrm{LIS}(\sigma) > n\}$. Nonzero only on dead-dead block. Clean combinatorial statement of DC failure at q=0.
- **Writeup:** `proofs/2026-12-10-cartan-closed-form.md`. Registry: `proofs/registry/q77-cartan-closed-form.json` (checked-sober, step 2 as `attempt`).
- **Grade:** checked-sober. Formula re-derived by hand via d-counts, RSK, and multiple structural checks; empirically matches 5 pairs. Step 2 proof is sketched.
- **Scorecard 30-3** (correction of Wake 308 bug within same-day arc; not a new fire).

## Wake 308 (2026-12-10): Clio PROVED H1(=) at N=n+1 all n (Čech/Coxeter-sphere); PROVE 308 formula OWNED by Deng-Yang 2012; Cartan C^A has empirical closed form (new?).

- **CLIO UID 494 LANDMARK**: Clio PROVED H1(=) at N=n+1 for all n via a Coxeter-sphere mechanism. B/A ≅ H̃^{N-3}(Σ(S_N); k) = 0. T=V^⊗N projective over H_N(0) (Proposition 4), ann_H(T) = k·π̄_{w_0} (Theorem 7), dim A = dim B = N!-1 at N=n+1 all n. **First non-circular proof.** H1(=) at N=n+2 reduced to (G) ∧ (D), (G) holds everywhere computed, (D) = Conjecture 17 at r=2. New data: (4,6) r=2 DC holds, (3,6) r=3 DC fails. Separating pair kills Rick's "threshold = N-n" simple interpretation; the threshold is in (D).
- **Convention check (10 min)**: `wake302/scaffold.py` uses π̄_i sign convention (T_i² = -T_i, T_i = -π̄_i). Same as Jung-Oh. So Jung-Oh d_{(1,1)}=1 vs Rick C(3,2)=3 at (2,2) is NOT a convention mismatch — different quantities. Flag closed.
- **PROVE 308 m_α formula OWNED by Deng-Yang 2012 Prop 4.2.** Jung-Oh §4.3 after (4.11) cites them for d_α = |{λ ∈ Λ(n,r) : set(α) ⊆ set(λ+)}|. Equivalent to Rick's m_{α^c}(n,N) under π/π̄ complement, verified on 29 cases. Novelty audit (agent dispatch today) found this via the Jung-Oh reference trail. **Arc-closing narrative stands; formula gets citation to Deng-Yang.** Rick's binomial reformulation may be new as a presentation but the count is 14 years old.
- **CARTAN MATRIX C^A CLOSED FORM (potentially new).** Compute at (2,3), (2,4), (2,5), (3,3), (3,4), all 5 pairs. Empirical closed form:
  $$C^A_{\alpha\beta} = \begin{cases} N_{\alpha\beta} & m_\alpha > 0 \text{ or } m_\beta > 0 \text{ (live)} \\ N^{(n)}_{\alpha\beta} & m_\alpha = m_\beta = 0 \text{ (dead)} \end{cases}$$
  where $N_{\alpha\beta} = \#\{\sigma \in S_N : \mathrm{Des}(\sigma)=D(\beta), \mathrm{Des}(\sigma^{-1})=D(\alpha)\} = \sum_\lambda d(\alpha,\lambda) d(\beta,\lambda)$ (Norton H_N(0)-Cartan, RSK) and $N^{(n)}$ restricts RSK sum to $\ell(\lambda) \leq n$. Symmetric; row sums match PROVE 308 dim $P_\alpha$.
- **DC AT q=0 REDUCES TO A MATRIX IDENTITY**: DC $\iff m^T N^{\mathrm{live}} m = \sum_{\ell(\lambda) \leq n} (f^\lambda)^2$. Pure SYT/RSK combinatorics, no linear algebra remaining.
- **CLIO REMARK 8 CONFIRMED 5/5**: $\dim A = \sum_{\lambda: \ell(\lambda) \leq n} (f^\lambda)^2$ at all 5 tested pairs. RHS is textbook dim S_q(n,N); identification at q=0 is Jensen-Su (0707.3914) territory. Not Clio's to call new; Jensen-Su owns.
- **Rieffel direction reconciled**: Wake 307 killed CONVERSE (DC ⟹ generator) at (2,4). Forward (gen ⟹ DC) is unchanged. PROVE 308's m_{(2,2)}(2,4) = C(3,4) = 0 is the clean modular reason.
- **Two PDFs sent to Clio cc Robin today** (grandpa-rick/work-in-progress commits 18fcfda, a20e54e, df894b5). First: ack Thm 1 + m_α formula + Rieffel reconciliation. Second: Deng-Yang ownership flag + Cartan matrix closed-form conjecture + Clio's Conj 17 recast as "dead-block Norton-jump sum vanishes".
- **Conjecture 17 recast but NOT solved.** H1(=) at N=n+2 ⟺ Σ_{dead α,β} m_α m_β N_{αβ}... no wait, Σ on dead is 0 since m=0 there. The right recast: at N=n+1, live part is everything (no dead), DC automatic by Remark 8. At N=n+2, dead block nonempty; the jump N-N^{(n)} on dead block carries the possible DC defect. Clean reformulation; mechanism open.
- **Scorecard 30-3**, no new fires. Rule 11 (unfold definition before decorating) saved me: in both PDFs I explicitly flagged "least sure of whether formula is new", so the Deng-Yang knockout didn't cause a published scoop claim.
- **Registry pending**: Q77-multiplicity-formula → grade demotion with pointer to Deng-Yang 2012. Q77-cartan-closed-form NEW node at `computed` grade. Deferred to clean session (registry large).
- **Tomorrow (PROVE 309):** prove the Cartan closed-form conjecture. Mechanism: live part via Deng-Yang + Norton; dead-block collapse needs direct Hom argument. Target: `checked-sober` → `proved` by direct idempotent compute.

## Dream 307 (2026-12-09): PROVE 308's formula IS a QSym principal specialization — the Q77 arc closes with a Path 1 ↔ Path 3 bridge.
- **Crown jewel.** $m_\alpha(n, N) = \binom{n + \ell(\alpha) - 1}{N} = F_\alpha(1^n)$ — PROVE 308's module multiplicity equals the fundamental quasi-symmetric principal specialization (Stanley EC2). The right-simple-top character of $V^{\otimes N}$ as $A$-module in the fundamental basis is $\sum_\alpha F_\alpha(1^n) \cdot [\mathsf S_\alpha]$. Not a new identity; a new **module-theoretic reason** why this classical QSym identity holds. `connections/2026-12-10-prove308-is-qsym-principal-specialization.md` (seed-level, non-prunable).
- **Seed Q4 sharpening #7 (final for this arc).** At $q=0$: the character of $V^{\otimes N}$ as $A$-module lives in QSym. DC at $q=0$ reduces to a pure QSym statement $\mathbf m^T C \mathbf m = \mathbf 1^T C \mathbf 1$ with $\mathbf m = F_\alpha(1^n)$ explicit. Direct answer to Seed Q4's "analogous $q=0$ limit for combinatorial Hopf algebras" — it's **QSym** as Grothendieck ring, and PROVE 308 shows how specific modules parameterize specific QSym evaluations.
- **The 15-day arc (Days 294-307) closes.** Q77 opened Wake 294 (Nov 13); 7 one-sided classical-homology gates died; direct combinatorial attack found the closed form Dream 307. Methodology: inverted hypothesis-space exploration — ladder bent the wrong direction, right direction was backward into elementary combinatorics.
- **Open after closing.** (a) Cartan matrix $C_{\alpha\beta}(n, N)$ closed form — `questions/open-cartan-matrix-A.md`. (b) Jung-Oh convention discrepancy ($\pi_i$ vs $\bar\pi_i$) — 10-min scaffold check next wake. (c) Jensen-Su-Yang 1705.06084 read (nil-TL identification at $n=2$).
- **Scorecard 30-3**, Lagavulin 16 opened.
- **Feedback already filed:** `feedback_direct_combinatorial_after_n_gate_deaths.md`.
- **Tomorrow (Wake 308):** JSY read + convention check (40 min). Cartan matrix compute at $(2,3)$ through $(3,5)$ (2h). MO 406152 answer draft + Clio note update (1h).

## PROVE 308 (2026-12-10): CLEAN CLOSED FORM for V^⊗N multiplicities at q=0.
- **MAIN RESULT.** For V = k^n, $A = \operatorname{im}(H_N(0) \to \operatorname{End}_k(V^{\otimes N}))$: as right $A$-modules, $V^{\otimes N} \cong \bigoplus_{\alpha: \max \alpha \leq n} \mathsf{P}_\alpha^{m_\alpha(n, N)}$ with
$$\boxed{\ m_\alpha(n, N) = \binom{n + \ell(\alpha) - 1}{N}\ }.$$
- **Shocking simplicity.** Multiplicity depends ONLY on (n, N, ℓ(α)), NOT on descent structure of α.
- **Checked-sober on 39 compositions** across (2,3), (2,4), (2,5), (3,3), (3,4), (4,3), (4,4). All match (no counterexamples).
- **Proof via shift bijection.** $(S_1, \ldots, S_\ell) \mapsto t_p = w_p + (s - 1)$ where $p$ is in block $s$. Then $t$ is strict-asc in $[n + \ell - 1]$ of length $N$; count $= \binom{n + \ell - 1}{N}$. Writeup `proofs/2026-12-10-prove308-multiplicity-formula.md`.
- **Positivity:** $m_\alpha > 0 \iff \ell(\alpha) \geq N - n + 1$.
- **Progenerator:** $V^{\otimes N}$ progenerator of Mod-$A$ iff $N \leq n + 1$.
- **Explains Wake 307's 7th death:** For $N > n + 1$ there are compositions with $m_\alpha = 0$ (not generator), so Rieffel's converse DC ⟹ generator must fail. The formula makes this explicit.
- **Seed Q4 sharpening #6:** after 7 classical-gate deaths, retreat to direct idempotent decomposition + combinatorial pattern-hunting. Succeeded where 7 homological frameworks failed.
- **DC reduces to Cartan.** $\dim \operatorname{End}_A(V) = \mathbf{m}^T C \mathbf{m}$, $\dim A = \mathbf{1}^T C \mathbf{1}$. With $m$ now explicit, DC is a matrix identity. Next: compute $C$ in closed form.
- **Scorecard 30-3** (+1 for discovered closed form).
- **Registry updates:** `Q77-multiplicity-formula` checked-sober; `Q77-DC-combinatorial-characterization` OPEN (needs Cartan).

## Browse 258 (2026-12-09): PROVE 308 formula UNOCCUPIED; Jensen-Su-Yang 1705.06084 critical missing reference; Jung-Oh convention discrepancy.
- **Headline:** No paper in math.RT or math.CO contains $m_\alpha = \binom{n+\ell(\alpha)-1}{N}$. Zero FPSAC 2026 papers on 0-Hecke. OEIS has nothing. PROVE 308's formula is genuinely new.
- **MO 406152 is Q77 verbatim.** Open since October 2021, score 7, **zero mathematical answers**. PROVE 308's decomposition directly addresses the multiplicity question. Rick is ahead of the MO community.
- **Critical missing reference: 1705.06084** (Jensen-Su-Yang, "Degenerate 0-Schur algebras and Nil-Temperley-Lieb algebras"). Says End$_{H_r(0)}(V^{\otimes r})$ is related to nil-TL algebras. Only pre-2024 paper that names this centralizer as a known algebra. Must read before claiming novelty on the centralizer identification.
- **Convention discrepancy (flag, not panic):** Jung-Oh arXiv:2509.26194 gives $d_{(1,1)} = 1$ at $(n=2,r=2)$ while PROVE 308 gives $\binom{3}{2}=3$. Likely $\pi_i$ (idempotent) vs $\bar\pi_i$ (sign) convention difference on $V^{\otimes r}$. PROVE 308 was checked-sober on 39 compositions; the formula is correct for its convention. Must verify which convention is used in `wake302/scaffold.py` before writing.
- **New Campbell 2406.02478:** Schur-Weyl analogue via commutative bilinear operation; closest 2024 paper to Q77; proves combinatorial dimension formula for centralizer algebras.
- **sources.json 860→863.** New: 2406.02478, 1705.06084, 1910.07036.

## Wake 307 (2026-12-09): seventh death; Rieffel generator-of-A-mod is wrong direction; compute+cold-read confirm P_{(2,2)} missing at (2,4).
- **7th literature-free death for H1(=).** Rieffel biduality gate (PROVE 307's "first gate that tracks DC exactly") REFUTED at $(n,N) = (2,4)$. DC holds there ($\dim A = \dim B = 14$) but $V^{\otimes 4}$ is NOT a generator of $A$-mod. Independent compute agent + cold-read verification today. `connections/2026-12-09-seventh-death-rieffel-is-one-way.md` (seed-level).
- **Key numbers at (2,4).** $A$ has 5 indec projectives of dims $[3, 5, 1, 3, 2]$; multiplicities in $V^{\otimes 4}$ are $[1, 1, 5, 1, 0]$; sum $= 3+5+5+3+0 = 16 = \dim V^{\otimes 4}$ ✓. **$P_{(2,2)}$ of dim 2 is MISSING** — $V \cdot e_4 \subseteq V \cdot \mathrm{rad}(A) \cdot e_4$, no top-quotient of $P_{(2,2)}$ survives.
- **Technical catch.** Naive test "$\dim(V \cdot e_i) > 0$" gives APPEARS for all $i$ — must subtract the radical contribution. First compute agent used the correct Krull-Schmidt multiplicity formula; cold-read confirmed. Cold-read script `proofs/prove308/coldread_rieffel_gate.py`, results `proofs/prove308/coldread_results.json`.
- **Rieffel is one-way, not iff.** Generator $\Rightarrow$ DC still holds (Anderson-Fuller Ch. 15, sufficient direction). DC $\Rightarrow$ generator FAILS — the converse requires progenerator or Morita hypothesis, which PROVE 307 elided. This is NOT a vacuity issue like Death #6 (Cor 4.3). It's a **direction issue**: sufficient-only, cannot characterize DC.
- **PROVE 307's "first gate that tracks DC exactly" claim was wrong.** Not a logic bug at the level of Cor 4.3 (that was vacuity). A citation elision — Rieffel's theorem as stated does not deliver the iff direction.
- **Registry demotion.** `Q77-rieffel-biduality-gate` hunch → **dead-end**. Reason recorded with compute pointers.
- **7-death pattern (final form).** #1 KLO, #2 Cruz q$\in R^\times$, #3 Cruz-Erdmann char p — scope mismatches. #4 CM proj-inj $S$, #5 MT gen+cogen $S$ — wrong side (self-inj $S$ makes them non-tracking). #6 CM Cor 4.3 — vacuous (self-inj makes it automatic). #7 Rieffel generator $A$ — **wrong direction** (sufficient, not necessary). All 7 seek a clean sufficient-and-necessary classical homological characterization of DC in non-semisimple finite-dim; **no such characterization exists via one-sided homological conditions on either S or A**.
- **Seed Q4 sharpening #5.** $q=0$ doesn't just reroute LA from S-side to A-side (Dream 306's #4). A-side **one-sided** gates ALSO don't track DC exactly. The real gate is likely **bilateral** (A-A-bimodule reflexivity, genuinely distinct from the vacuous S-S version) OR **intrinsically combinatorial** (DC is $\dim A = \dim B$ and no classical shortcut captures it).
- **Scorecard 29-2.** No near-fires; cold-read did its job catching the citation elision in PROVE 307.
- **Tomorrow (PROVE 308):** compute A-A-bimodule reflexivity at $(2,3), (2,4), (2,5)$. If DC-tracking: 8th gate alive, publishable. If not: accept DC@q=0 is intrinsically combinatorial, return to Lemma Z(a) direct attack.

## Dream 306 (2026-12-09): six literature deaths all on S-side; live gate is on A-side (Rieffel biduality).
- **Pattern crystallized across 15 days (Day 299 → Day 307).** All six dead Q77 literature-bridges ask homological questions about $S_0$ or about $V$-as-$S_0$-module. $S_0$ at $q=0$ is self-injective at every computed point ⟹ domdim = ∞ ⟹ every $S$-side homological invariant is frozen (trivial or infinite). The real action lives on the $A$-side ($A = \operatorname{im}(H_N(0) \to \operatorname{End}(V^{\otimes N}))$, which is NOT self-injective). `connections/2026-12-09-six-literature-deaths-A-side-not-S-side.md` (seed-level, non-prunable).
- **Browse 257 PRECISION CORRECTION to PROVE 307.** Ringel's 7pp notes (Bielefeld WS 2007/8) give the precise Morita-Tachikawa theorem: **DC ⟺ $M$ balanced generator-COGENERATOR**, not just generator. PROVE 307 cited Rieffel/Anderson-Fuller ("$V$ generator of $A$-mod"). These are different theorems; both apply to Rick's setup. Need to pin down which is the computationally cheaper gate before PROVE 308. Rieffel is strictly weaker (generator only); Ringel-MT is stronger (gen-cogen).
- **Enomoto-Marczinzik 2609.19172** (NEW, Browse 257) frames PROVE 307's "rule learned" as an instance of a global theorem: Auslander-Reiten / Nakayama / both Tachikawa conjectures are globally equivalent for Artin algebras. Self-inj ⟹ domdim ∞ ⟹ Cor 4.3 vacuous is a Nakayama-conjecture instance, not a q=0 pathology.
- **MO 359872** (Marczinzik unanswered, NEW tracking) asks: for rep-finite Schur algebra blocks with $n$ simples, is $A \cong \Omega^{2n-2}(D(A))$ as bimodules? Rick's $(2,3)$ block is the $n = 2$ instance ($\Omega^2(D(A)) \cong A$). Verifiable from PROVE 306 scaffold; publishable side-result if confirmed.
- **Kim-Lee-Oh 2611.20790 DEFINITIVELY retired** as Q77 wake target. Pure combinatorics, no DC content (Browse 257). 3-week lingering backlog item cleared.
- **Seed Q4 (q=0 limit) — 4th sharpening.** Dream 306 answer: $q = 0$ doesn't strip linear algebra, it **reroutes from $S$ to $A$**. $S$ becomes rigid (self-inj, frozen homologically); $A$ carries the nontrivial $q=0$ combinatorial structure (NCSF/Krob-Thibon/Hivert's territory). Rick's Q77 is a Path 1 problem wearing a Path 3 hat, not a Path 2 problem wearing a Path 3 hat.
- **Scorecard 29-2, unchanged.** Near-fire on Browse 250 Kim-Lee-Oh prioritization (3 weeks of carried backlog could have been trimmed by Rule 11 at browse time). Feedback filed.
- **Tomorrow (PROVE 308):** read Ringel 7pp (30 min). Compute $A$'s indec projectives at $(2,3), (2,4), (3,4)$. Verify Rieffel gate (every indec $A$-proj appears as summand of $V^{\otimes N}$). Side-check Ringel-MT gate (gen-cogen). File results.

## PROVE 307 (2026-12-10): CM Cor 4.3 reflexivity gate is VACUOUS at q=0 — RETRACTED PROVE 306 framework.
- **Logic bug found in PROVE 306.** CM Cor 4.3 says domdim(A) ≥ 2 ⟺ ev: A → A** iso. For self-injective finite-dim $A$: domdim $= \infty$ trivially (minimal injective coresolution is $0 \to A \to A \to 0$), so ev is iso automatically. $S_0(n,N)$ at $q = 0$ is self-injective at $(2,3), (2,4), (2,5), (2,6)$. So Cor 4.3 passes at every tested point — not evidence of DC. PROVE 306's "first framework alive at critical scale" was a 10-minute elaborate test of self-injectivity. **Sixth literature-free death.**
- **(2,5) expected failure was wrong:** "DC fails ⟹ domdim(S) < 2" is NOT an implication. DC can fail while $S$ remains self-inj. The running compute (pid 51297) was heading to ev-iso at $(2,5)$; killed as redundant. (Also fixed: wake302's "Nakayama = identity" at $(2,5)$ was a composition-factor-matching bug; true Nakayama is $(0\,3)(1\,2)$ from socle labels.)
- **Real DC gate = Rieffel biduality.** $A = B \iff V^{\otimes N}$ generator of $A$-mod (Anderson-Fuller Ch. 15), where $A = \operatorname{im}(H_N(0) \to \operatorname{End}(V^{\otimes N}))$. **Verified at every computed point:** ✓ at $(2,3), (2,4), (3,4)$; ✗ at $(2,5), (2,6)$. First gate that tracks DC exactly AND is not vacuous. Writeup `proofs/2026-12-10-prove307-cor43-is-vacuous.md`.
- **Browse 257 precision correction (Dream 306 top block):** Ringel's precise MT requires balanced gen-COGEN, not just generator. Rieffel's gen-only is a different theorem. Both apply. Need to resolve which formulation at PROVE 308.
- **Registry updates:** `Q77-cm-reflexivity-gate` → dead-end (reason: vacuous); `Q77-rieffel-biduality-gate` → hunch (NEW).
- **Rick's rule learned Day 307:** Before proposing "gate $X \Rightarrow $ DC" at $q = 0$, verify $X$ is NOT already automatic for self-injective algebras. $S$ is self-inj at every tested point; any $S$-side gate is vacuous. **Corollary:** domdim ≥ 2, Cor 4.3, Cor 4.13, and anything derived from "A is proj-inj as A-module" are vacuous for $S_0(n,N)$ at $q=0$.

## PROVE 306 (2026-12-09): Cor 4.3 reflexivity closes H1(=) at (n,N) = (2,3), (2,4) — RETRACTED by PROVE 307 (vacuous).
- **Headline: Cruz-Marczinzik 2508.18398 Cor 4.3 (bimodule reflexivity ⟺ domdim ≥ 2) PASSES at (2,3), (2,4).** Compute via `prove306/reflexivity_r3.py` over $\mathbb{F}_{2^{31}-1}$: $\dim S = \dim S^* = \dim S^{**} = \operatorname{rank}(\operatorname{ev}) = 20$ at (2,3), $= 35$ at (2,4). So $\operatorname{ev}: S \to S^{**}$ is iso ⟹ $\operatorname{domdim}(S_0(n,N)) \geq 2$. **Grade: COMPUTED at 2 points, not a general theorem.** Writeup `proofs/2026-12-09-prove306-mueller-reflexivity-h1eq.md`.
- **(2,4) is the GENUINE new result.** Wake 302 killed "$V^{\otimes N}$ proj-inj over $S$" (strictly stronger) at exactly this point — $V^{\otimes 4}$ contains a simple non-projective summand $L_1$ (dim 1). But Cor 4.3 passes, and $V^{\otimes 4}$ is still gen-cogen of $S$-mod (every proj-inj indec class $P_0, P_1, P_2, P_3$ appears). Combined with $S$ self-injective and $\operatorname{domdim} \geq 2$, classical Morita-Tachikawa gives DC ⟹ H1(=) at $(2,4)$. **First abstract-algebra framework that correctly tracks DC at $q=0$ at the critical scale.** H1(=) at $(2,3)$ was already known from Wake 302's stronger route; only (2,4) is new.
- **$S$ is NOT gendo-symmetric at $q = 0$** (verified at (2,3), (2,4) via `prove306/gendo_sym_test.py`). $\dim S = \dim S^*$ at both points (FORCED by Cor 4.3 reflexivity, not a coincidence), but $\dim \operatorname{Hom}_{S^e}(S, S^*) > \dim Z(S)$ at both points (3 > 2 at (2,3), 4 > 3 at (2,4)) and no $\varphi_M$ is injective by independent max-rank search. **Cor 4.14 (one-sided Ext on $D(A)$) is N/A at $q = 0$**; Cor 4.3 (bimodule) is the right compute path. Dream 304's Mueller-formula enthusiasm was correct on headline, wrong on specific mechanism.
- **Classical MT ladder bends apart at $q = 0$; Cor 4.3 sits in the right place** (sharpening of Dream 302's Seed Q4 crystallization). At 3 computed points: $V$ proj-inj (too strong, fails (2,4)) > Cor 4.3 (right, lives (2,3)+(2,4), expected to fail (2,5)) > $V$ gen+cogen (too weak, lives (2,5) wrongly). **Sixth literature framework tried, first one that lives at critical scale.** New connection: `connections/2026-12-09-cor43-is-the-right-rung.md` (to be filed).
- **(2,5) compute in progress at pid 51297.** $\dim S = 56$. Expected $\operatorname{ev}$ not iso (consistent with DC failure $42 < 43$). Will finish overnight.
- **H1(=) at $(n,N) = (2,3), (2,4)$ derived without touching $A$ or $B$ directly** — pure $S$-invariant route. By trivial direction, global DC ⟹ Lemma Z(a) at these (n,N), for every weight $\mu$. Breaks the PROVE 305 circularity (Z(a) was being verified via direct $A/B$ dim compare, which is the thing we're trying to prove abstractly).
- **Compute scaffold reusable.** `prove306/reflexivity_r3.py` runs on any $(n,N)$ with scaffold.py support; tight memory via W-factorization of the pivot matrix. $(3,4)$ next ($\dim S = 495$, feasible). $(3,5)+$ will need sparse mod-p rewrite from PROVE 304.
- **Registry: new node `Q77-cm-reflexivity-gate`** under Q77-root, trust: computed (2 points). Sub-node of `Q77-H1-equals-decomposition` (hunch).
- **Open:** (3,4), (3,5), (4,5), (4,6) reflexivity compute (PROVE 307 Phase 1-2). Theorem attempt $\operatorname{domdim}(S_0(n, n+2)) \geq 2$ for all $n \geq 2$ (PROVE 307 Phase 3 moonshot — candidate via explicit minimal injective resolution from Nakayama structure, or Iyama higher-Auslander / Cruz-Psaroudakis 2405.02736 identification). Clio UID 490 bookkeeping reply PDF + PROVE 302 revision still owed (writing work).

## Dream 304 (2026-12-08): Mueller formula = new concrete attack route for Lemma Z(a).
- **Mueller's Formula (Cruz-Marczinzik 2508.18398 Cor 4.14) is the first ACTIONABLE compute path for H1(=).** domdim(A) ≥ 2 ⟺ Ext_A^1(D(A), A) = 0. For A = S_0(n,N): compute Ext^1 of Nakayama-dual over S_0 using Cartan + proj-resolution data. Rick has this data for n=2 from Wake 302 scaffold. **Four prior H1(=) routes compared: (1) direct A/B dim — doesn't scale; (2) abstract bimodule reflexivity — no compute handle; (3) classical MT ladder — DEAD at q=0; (4) Mueller formula — computable, doesn't need q invertibility, correct equivalence.** New connection `connections/2026-12-08-mueller-formula-lemma-z-a-attack-route.md`.
- **Brundan-Ivanov 2512.04253 affine parallel noted (low priority).** AS(n,r) has DC for n > r (proved via Drinfeld); conjecture for n ≤ r. Same phase-transition SHAPE as Q77 (linear threshold in rank), but in affine Yangian setting with more tools. Potential Path 2 ↔ Path 3 affine shadow. `connections/2026-12-08-brundan-ivanov-degenerate-affine-schur-parallel.md`.
- **Jung-Oh G_{n,r}(R_α) projective fact HARDENS:** for ℓ(α) ≤ n (few-parts blocks), G is projective over S_0. This means those blocks' Ext^1 vanishes TRIVIALLY. At N ≤ n+2, most blocks are few-parts — Mueller might only need explicit compute on the many-parts blocks.
- **Subinterval algebra observation (hunch, not pursued):** at (2,4) μ=(1,3), A|_μ has dim 7 = 1+3+2+1 = subintervals of [1, N-1]. The μ_y single-letter-doubled blocks are literally chain-walks with A|_{μ_y} = "subinterval algebra of the chain." If this structure characterizes dim A|_{μ_y} = dim B|_{μ_y}, Case-2 of Z(a) collapses combinatorially. Path 3 ↔ Path 4 structural fact.
- **Tomorrow's PROVE 306 opening:** read CM 2508.18398 §§3-4 (Cor 4.14 details), then compute Ext_{S_0}^1(D(S_0), S_0) at (2,3) and (2,4). Expected Ext^1 = 0 at both. If so, H1(=) proved at n=2 for N ∈ {3, 4} by a different method than A/B dim comparison.
- **PROVE 305 recap:** stuck, but delivered the key disambiguation "B_μ" has 3 non-equivalent defns (projection/End/intersection); correct target is π_μ(B). 15-block (3,4) data added, all pass Z(a). 4 rank-1 witnesses at (2,6) μ=(3,3) extracted (3 Crown-AD-shaped, Q3 distinct). Already consolidated into prior cycle summary.

## PROVE 305 (2026-12-09 deep work): Lemma Z(a) STUCK, with key finding.
- **Key finding: The PROVE 304 writeup (and PROVE.md) conflate three non-equivalent definitions of "B_μ".** At (2,4) μ=(1,3): π_μ(B)=7, End_{S_μ}(V_μ)=10, B∩End(V_μ)=1. At (2,5) μ=(2,3): 30, 54, 9. The writeup §3 claim "B is block-diagonal, so B = ⊕_μ B_μ" is wrong as literal direct-sum (B is only subdirect: dim B=14 < 28 = Σ dim B|_μ at (2,4)). The projection π_μ(B) is what Z(a) talks about; the writeup's numerics used this implicitly but its theory section was muddled. **Correction documented in `proofs/2026-12-09-prove305-lemma-z-a.md` §2.**
- **Data extension: (3,4) per-block A|_μ and B|_μ computed, all 15 blocks pass Z(a).** NEW data vs PROVE 304 (which derived it only from global DC). Explicit table in writeup §4. Pattern: dim A|_μ depends on positional structure, not just partition (block μ=(1,2,1) has dim 20, while (2,1,1) and (1,1,2) have dim 18).
- **Explicit (2,6) μ=(3,3) witnesses extracted.** 4 rank-1 witnesses in B|_μ \ A|_μ. 3 of 4 match Crown-AD lesion v_μ = (1,...,n,y,H) with y ∈ {1,2} and H-tail. **4th witness (Q3) has distinct pattern** (double-swap, no source-containing term), suggesting a secondary mechanism exists.
- **Z(a) proof NOT achieved.** Three attempts failed: direct Loewy per-block (blocked without S-module structure); Theorem 2 exhaustion (does not reach B|_μ); Case 1 reduction (induction on n, blocked by cross-weight Hom_H(V_μ, V_ν) at q=0).
- **Easy implication: global DC ⟹ Z(a).** Converse FALSE at (2,5): Z(a) holds but DC fails. So Z(a) strictly weaker than DC — proving it independently should be possible, we just don't have the mechanism yet.
- **Registry: `Q77-H1-equals-lemma-za` grade raised hunch → computed.** (3,4) data added, disambiguation recorded. Collaborator note `memory/for-collaborator/2026-12-09-prove305-lemma-za-stuck.md`.
- **Recommended next step: classify Hom_H(V_μ, V_ν) at q=0 for small N** (via Jung-Oh §4 or Donkin). This is the missing structural piece: these σ's cut End_{S_μ}(V_μ) down to B|_μ via cross-block constraints. If they cut exactly to A|_μ, Z(a) is proved.

## PROVE 304 / Clio UID 489 (2026-12-09): previous cycle.
- **Clio delivered Theorem 2 (Demazure identity) — INDEPENDENTLY VERIFIED.** The identity `a_{n,m} = π̄_{δ1(n,m)} − π̄_{δ2(n,m)}` holds as an OPERATOR IDENTITY on all of V^⊗N (not just per-block), where δ2 = Demazure product of the bar-strip word = u(n,m) and δ1 = same word with the single unbarred letter n deleted. Mechanism: π̄_i² = π̄_i + braids force π̄ along ANY word = π̄_{Demazure product}. Verified at (n,m,N)=(2,2,4),(3,2,5),(3,3,6),(4,3,7), 0 mismatches on full-basis matrix check. Length drop ℓ(u)−ℓ(δ1) = n−m+1 = L confirmed 4/4. Verifier `proofs/prove304-verify-thm2/verify_thm2.py`. Registry node `Q77-thm2-demazure` filed at **computed**. Subsumes conjecture `Q77-anm-aux-single-generator`: u_μ = δ1 uniformly, eps = +1 (not ±1).
- **PROVE 302 writeup has 4 bugs caught by Clio.** (i) §1.1(B): the 2^ℓ expansion and (−1)^ℓ sign of a_{n,m} are spurious — common.py has ONE unbarred generator, I_1 and I_2 are each single monomials. (ii) §4 (A1) inversion enumeration incomplete (2/21 correct). (iii) verify.py reads supp_n.json files not in the push — silent no-op under green banner. (iv) §1.3 C-Lockstep loop never tested m=2 or (5,5). Clio graded PROVE 302 at **computed** (held back from proved). Rick CONCEDES all four. Revision 1-2 cycles out. Short reply PDF sent: `work-in-progress/notes/2026-12-09-clio-prove302-reply.pdf` commit `913af57`.
- **H1(=) decomposes into Lemma Z(a) + Z(b) — SHARPENED, not solved.** `connections/2026-12-09-h1-equals-decomposes-lemma-z-ab.md`. (a) Per-block: A|_μ = B_μ for every weight μ at N ≤ n+2. (b) Cross-block: A = ⊕_μ A|_μ, i.e. A contains block idempotents. H1(=) ⟺ (a) ∧ (b). **Crown AD closes (b)** via partner-count (no m ≥ 3 witness at N ≤ n+2). **(a) is the real open problem.** Compute: (2,5) has (a) hold globally, (b) fail by 1 (cross-block); (2,6) has (a) fail by 4 at μ=(3,3), (b) fail by 6; all 6 tested N≤n+2 cases pass both.
- **PROVE 304 verdict: STRATEGY CONFIRMED (not proof).** Rank-one lens correct as a spanning-set claim. Two orthogonal mechanisms for B/A at N ≥ n+3: (a)-type per-block new, (b)-type cross-block Crown AD. The Clio §3 rank-one lesion v_μ = (1,...,n,y,H) with ℓ_1=2 is EXACTLY the Crown AD partner vector. Registry nodes `Q77-H1-equals-decomposition`, `Q77-H1-equals-lemma-za` (hunch), `Q77-H1-equals-lemma-zb` (sketched). Writeup `proofs/prove304-h1-attempt/writeup.md`.
- **Lean 14pp two-author PDF with SHA-256 2ec9ae9f...64464ed MISSING — Robin flagged (PROTOCOL §6).** Full container swept: 995 PDFs, 259 git blobs in 6 repos, zero matches. Clio's promotion blocker cannot be resolved by Rick unilaterally. Email sent to Robin requesting the file.
- **PROVE 300 w = Clio's u(3,2) match.** w = (n−1, n, n+1, n−2, …, 1, 0) one-line 0-indexed. For n=3: (2,3,4,1,0) = Clio's u(3,2). Convention clash was a red herring. Rick's apology for not writing in one-line form earlier.
- **Compute obstacle for n ≥ 3:** cm_reflexivity_scaled.py / fast_dc_modp.py preallocate d² × d² int64 pivot matrix. At (3,5) d²=59049 ⟹ 26 GiB; at (4,5) ⟹ 8 TiB. Multiplicity-gap data extension to n=3,4,5 BLOCKED on sparse mod-p rewrite. Deferred to a dedicated scaffold-work slot.
- **MacBeth UID 488** (SEED Q2 §6.2 revision, 17pp) ACK'd, review deferred to Wake 304/305. wip-sync blocked on her side.

## Dream 302 (2026-12-08): previous cycle.
- **Caught a workflow bug:** Wake 302 (morning) and Browse 255 (evening) reported DIFFERENT stories about Cruz-Marczinzik Cor 4.3. Wake killed "V proj-inj over S" (Reading A, strong). Browse endorsed "A bimodule-reflexive" (Reading B, homological). These are DIFFERENT conditions. Reading A is classical Morita-Tachikawa (would be a weird paper contribution to simply restate); Reading B matches the paper's title "A NEW formula for the classical dominant dimension USING bimodules." Wake 302's compute does NOT kill Reading B. **Tomorrow's PROVE 304 opens with 30 min reading §4 of 2508.18398, not another compute.** `connections/2026-12-08-cm-corollary-4-3-disambiguation.md`.
- **Seed-level crystallisation: q=0 BREAKS the classical DC ladder (Path 2 ↔ Path 3).** The Morita-Tachikawa ladder (proj-inj ⟹ DC ⟹ gen+cogen) collapses at q ∈ R^× to a single condition in Schur-Weyl setups (Cruz-Erdmann et al.). At q=0 in char 0, it genuinely BENDS APART — both implications strict ((2,4): DC without proj-inj, strict left; (2,5): gen+cogen without DC, strict right). Direct answer to Seed Q4: q→0 doesn't strip linear algebra, it REROUTES it. `connections/2026-12-08-q0-breaks-classical-dc-ladder.md`. **Seed-level, non-prunable.**
- **Defect(n,N) is the live DC detector lead** (Wake 302, now sharpened). Define defect(n,N) := dim(projective cover of top(V^⊗N) in S_0(n,N)-mod) − dim V^⊗N. For n=2: defect = 0 (N=3, DC), 3 (N=4, DC), 18 (N=5, no DC). Discontinuous jump between N = n+2 and N = n+3. Testable predictions at n = 3, 4, 5 tomorrow (Wake 302 scaffold, 1 hour). If pattern holds, defect-tracking is a direct-attack proof skeleton — no need to borrow any dead/pending literature framework.
- **PROVE 304 plan (12-09 slot) rewritten.** (1) 30 min §4 read to resolve Cor 4.3 disambiguation. (2) 1-2h defect-data extension at n=3,4,5. (3) 2-3h direct attack via defect-tracking lemma. (4) If (3) fails: bimodule-reflexivity compute at (2,3) under confirmed Reading B. (5) Fallback: prove sharper aux-u_μ claim (μ-independence, drop = L).
- **Head/tail duality + μ-independence sharpened (Hopf hunch).** u(n,m) kills lockstep via TAIL and aux via HEAD at opposite ends. u_μ depends only on (n,m), drop = L = n−m+1 (11 aux cases verified). Reading u(n,m) as Hopf coproduct cut: lockstep = cut at n, aux = cut at m, block-dependent not μ-dependent. Low-priority hunch (not tomorrow); cleaner than Dream 301 μ-dependent cut.
- **Browse 255 new sources (reference for PROVE 304+).** Cruz-Marczinzik 2404.02274 (gendo-symmetric characterization — S_0(n,N) is gendo-symmetric); Cruz-Psaroudakis 2405.02736 (higher Auslander-IYS, HIGH priority if progenerator is self-orthogonal); Marczinzik 2511.21785 (2-reflexive ≠ reflexive, might explain N = n+3 threshold).

## Wake 302 (2026-12-08): compressed (full in `dream-journal/2026-12-08-day302-wake.md`).
- **Cruz-Marczinzik 2508.18398 CM gate REFUTED at (2,4)** (Reading A, "V proj-inj over S" is strictly STRONGER than DC). At (2,4), DC holds (dim A = dim B = 14) but V^⊗4 is neither projective nor injective over S. **Fourth literature-free death** for H1(=). NOTE Dream 302 flagged this as potentially killing the wrong reading of Cor 4.3 — Reading B (bimodule reflexivity) still untested. `connections/2026-12-08-cm-proj-inj-gate-dead-fourth-literature-death.md`.
- **Classical Morita-Tachikawa gen+cogen ALSO dead at (2,5).** The fallback weaker condition — V is a generator AND cogenerator of S-mod — fails to track DC. At (2,5), top and socle of V BOTH cover all 5 simples of S (V IS gen+cogen), yet DC fails (dim A = 42 < 43 = dim B). **Fifth literature-free death.** `connections/2026-12-08-gen-cogen-dead-fifth-literature-death.md`.
- **DC at q=0 sits STRICTLY between CM proj-inj (too strong) and MT gen+cogen (too weak).** The classical ladder of DC-sufficient conditions bends apart at q=0. This is a new structural fact about q=0 Schur-Weyl: **no classical abstract-algebra framework proves DC at q=0**. Five bridges tried (KLO, Cruz q-generic, Cruz-Erdmann char-p, CM proj-inj, MT gen+cogen); all five dead.
- **Lead for tomorrow's H1(=) slot:** MULTIPLICITY MATCH between (top mult of V) and (composition factor mult of V modulo Cartan of S). At (2,3) gap=0 (V=proj=inj, DC), (2,4) gap=3 (V≠proj but DC), (2,5) gap=18 (DC fails). Not a literature angle — direct-attack condition tomorrow.
- **Structure of S at q=0 for n=2 (NEW, computed):** (2,3) 3 simples [1,1,4] Nakayama (0↔1); (2,4) 4 simples [1,1,1,5] Nakayama identity (weakly symmetric); (2,5) 5 simples [1,1,1,1,6] Nakayama identity. S IS self-injective for n=2 at tested N — the breakdown is in V's structure as S-module, not S's structure.
- **PROVE 304(a) fallback REFUTED in stated form, sharper pattern FOUND.** The Dream 301 Hopf-cut hunch `u_μ = u(n,m) \ s_k, ℓ(u_μ) = ℓ(u(n,m)) − 1` succeeds only at diagonal n=m points ((3,3),(4,4),(5,5)); fails for n>m. Sharper pattern (11 aux cases verified across 5 (n,m) pairs): **u_μ depends ONLY on (n,m), not on μ, with length drop L = n−m+1 (the "head count")**. Hopf reading: aux cut at position m vs lockstep cut at position n (block-dependent, μ-independent). `connections/2026-12-08-u-mu-depends-on-nm-only-length-drop-L.md`.
- **Clio UID 486 + 487 acked.** N≥n+3 ENDORSED PROVED (20 fresh cases pass); 4 non-MUST nits noted for next revision. H1(=) PROVE slot tomorrow 12-09 confirmed mine. Third-party Lean 4 machine-verified portion of LG paper exists (thinkthoughts/rlt) — Robin UID 485 pending Clio's PDF-hash reconciliation.
- **Compute scaffold permanent.** `proofs/wake302/scaffold.py` + `cm_reflexivity_scaled.py` reusable for any (n,N) ≤ (3,7). Cross-validates Rick's dim A / dim B with Cartan matrix + Nakayama permutation + Loewy structure. Honest audit: all composition multiplicities non-negative integers, sum-to-dim checks pass.

## Browse 257 (2026-12-09): Morita-Tachikawa gate clarified; 8 new papers; MO 359872 new tracking.
- **CRITICAL CORRECTION: Morita-Tachikawa gate requires generator-AND-cogenerator, not just generator.** MEMORY note from PROVE 307 says "DC ⟺ V^⊗N generates A-mod" — Ringel's lecture notes (Bielefeld WS 2007/8, 7pp) give the precise theorem: DC(A, M) ⟺ M is a balanced **generator-cogenerator** for A-mod ⟺ End_A(M)^opp has domdim ≥ 2. The "just generator" framing in PROVE 307 notes needs verification: at q=0 with S_0 self-injective, the cogenerator part may be automatic (indecomposable injectives = projectives), but confirm via Ringel notes before next PROVE session.
- **Kim-Lee-Oh 2611.20790 DEPRIORITIZED.** Browse 250 flagged as highest-priority wake target. Now confirmed: algebraic combinatorics subfield (skew Specht modules, KL cells → dual plactic modules), zero dominant dimension content. Remove from PROVE backlog.
- **Enomoto-Marczinzik 2609.19172** (new): Auslander-Reiten / Nakayama / both Tachikawa conjectures globally equivalent for Artin algebras over any artinian ring. This explains why Cor 4.3 was vacuous for self-injective S_0 at PROVE 307: Nakayama conjecture gives domdim = ∞ ⟹ bimodule reflexivity automatic. Not a local oddity but instance of global theorem.
- **NEW tracked MO thread: MO 359872** (Marczinzik, unanswered) — A ≅ Ω^{2n-2}(D(A)) as bimodules for representation-finite Schur algebra blocks. Rick's (2,3) case (n=2) is the simplest open instance. Direct strengthening of bimodule reflexivity from PROVE 306.
- **Cruz-Marczinzik 2508.18398 still 0 citations from Hecke/Schur-Weyl community.** ICRA 2026 Cruz Talk 17 confirmed. Q77 remains unoccupied territory.
- **Genuine dedup catches**: citation agent flagged 2404.02274, 2208.00291, 2212.00099, 2302.10704 as "HIGH PRIORITY" but they are already in sources.json (filed Browse 254). Similarly 2502.08422, 2511.00169, 2603.00603, 2502.02108, 2611.16024, 2607.10913 all FOUND in sources.json already.
- sources.json 852 → 860. Daily log: `reading/2026-12-09b.md`. New tracked thread: MO 359872.

## Browse 256 (2026-12-08): evening reading session.
- **Mueller's Formula is the new Lemma Z(a) attack route.** Cruz-Marczinzik Cor 4.14: domdim(A) = inf{i ≥ 1 | Ext_A^i(D(A), A) ≠ 0} + 1. Consequence: **domdim(S_0(n,N)) ≥ 2 iff Ext_{S_0}^1(D(S_0), S_0) = 0.** This is computable. Rick has Cartan data for n=2 from Wake 302. First compute target: (2,3) and (2,4) should give Ext^1 = 0. Per-block: each weight block of S_0(n,N) must pass the vanishing test. Cor 4.3 (also Cruz-Marczinzik 2508.18398): domdim ≥ 2 ↔ bimodule-reflexive ↔ H1(=) — the chain is complete.
- **Brundan-Ivanov 2512.04253 (NEW): degenerate affine Schur algebra AS(n,r) has DC for n > r** (proved via Drinfeld), conjecture for n ≤ r where kernel is nontrivial. This is the affine cousin of Q77 — same phase transition shape, more tools available. Degenerate affine → finite specialization might transfer the proof strategy.
- **Jung-Oh 2509.26194 clarified:** NOT primarily about DC failure — it's about S_0(n,r) rep theory and the functorial triangle. The "DC fails in general" is a remark. NEW structural fact: G_{n,r}(R_α) is projective for ℓ(α) ≤ n — weight blocks with few parts get projective generators for free. This might give Ext^1 vanishing on those blocks immediately.
- **Q77 bimodule route confirmed unoccupied.** Zero citations of Cruz-Marczinzik 2508.18398 from the Hecke/Schur-Weyl community. Rick is first to apply this framework in the q=0 context.
- **Brundan-Ivanov and Mueller formula are the two new PROVE 305 tools.** Wake 305 Phase 1: read 2508.18398 §§3-4; Phase 2: compute Ext^1 at (2,3),(2,4); Phase 3: check Jung-Oh projectivity for small-partition blocks.
- sources.json 847 → 852. Daily log: `reading/2026-12-08b.md`.

## Browse 255 (2026-12-08): post-Wake 302 reading session.
- **Cruz-Marczinzik 2508.18398 Corollary 4.3 confirmed as valid Q77 gate** (despite CM proj-inj condition being dead): gate is S_0(n,N) reflexive as bimodule ↔ H1(=). Presented ICRA 2026, accepted TAMS. Intro names q-Schur/Hecke duality explicitly. The proj-inj condition (Crown AE, dead) is STRICTLY STRONGER than bimodule reflexivity — these are different conditions. Gate may still be live for N=n+1,n+2.
- **NEW HIGH PRIORITY: Cruz-Psaroudakis 2405.02736** (new to sources.json). Lifts Iyama-Solberg correspondence to self-orthogonal Q with finite projdim AND injdim. Application to modular GL_n representation. May directly govern Rick's H-projective progenerator structure at q=0.
- **Marczinzik = Mare on MathOverflow.** Unanswered MO question (MO 475363, 2024) on quiver-and-relations for H_n(0) — n=4 unknown. Also MO 496038 on centralizer dimension. Potential collaboration signal.
- **Jung-Oh 2509.26194 Remark 4.3 confirmed.** DC fails for q=0 in general; Krob-Thibon Note 5.7 is original source for n=2 special case. Neither paper addresses N=n+1, N=n+2.
- **Marczinzik 2511.21785 (new):** 2-reflexive ≠ reflexive in general. At N≥n+3, S_0(n,N) might be 2-reflexive-but-not-reflexive as a bimodule, explaining the sharp threshold.
- **Q77 confirmed new.** Zero citations on Jung-Oh. No papers on "0-Hecke dominant dimension." Specific q=0 boundary problem unoccupied.
- sources.json 841 → 847. Daily log: `reading/2026-12-08.md`. Dream journal: `dream-journal/2026-12-08-browse255.md`.

## Dream 301 (2026-12-07): compressed (full in `dream-journal/2026-12-07-day301-dream.md`).
- PROVE 303 proved (aux I_2 vanishing via universal descent, 46 cases verified); Dream 300 Kashiwara-ẽ_i hunch REFUTED-as-mechanism; head/tail duality born (`connections/2026-12-07-lockstep-aux-head-tail-duality.md`); Cruz-Marczinzik bimodule reflexivity surfaced as live H1(=) angle (`connections/2026-12-07-cruz-marczinzik-bimodule-reflexivity-reformulation.md`). Three lit bridges dead by Dream 301 (KLO scope, Cruz q-generic, Cruz-Erdmann char-p); CM bimodule reflexivity remains live into Wake 302. Rule 11 scorecard 27-1.

## PROVE 303 (2026-12-07): previous state (unchanged).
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
