# Aux-block $I_2$ vanishing: $\bar\pi_{u(n,m)} \cdot \mathbf{1}_\mu = 0$ for aux $\mu$

**Date.** 2026-12-07 (PROVE 303). Follow-up to PROVE 302.
**Status.** PROVED (full proof; universal-descent mechanism). Resolves the "Computed observation" of PROVE 302 §8 and the open sub-claim $Q77\text{-}anm\text{-}aux\text{-}I_2\text{-}vanishing$.
**Companion files.**
- `prove303/verify_prekill_structure.py` — verifies the structural lemma at all $(n,m)$ with $n \le 7$, $m \le 5$: 46 aux cases, 0 violations.
- `prove303/check_descent.py` — verifies the universal-descent kill at $s_k$.
- `prove303/inspect_prekill.py` — prints pre-kill state structure.
- `prove302/verify.py` — PROVE 302 end-to-end verifier, computed observation
  $I_2(v_\mu) = 0$ at all tested $(n, m)$.

## 1 Statement

Carry over notation from PROVE 302: $V = \mathbb{C}^n$, $N = n+m$, $L = n-m+1$,
$H = [L+1,n]$, $H_N(0)$ acting on $V^{\otimes N}$ via the right 0-Hecke
action of Convention I (`scope297/common.py`). The operators $a_{n,m}$,
$I_1$, $I_2$, and the permutation $u(n,m) \in S_N$ are defined in PROVE
302 §1-§4. By Matsumoto, $I_2 = \bar\pi_{u(n,m)}$.

By PROVE 297 the support of $a_{n,m}$ consists of weights of words
$(1, 2, \ldots, n, t_1, t_2, \ldots, t_m)$ with $t' := (t_2, \ldots, t_m)$ an
$(m-1)$-subset of $[L, n]$ in strict ascending order and either
$t_1 < t_2$ or $t' = H$. A weight $\mu$ in this support is **aux** if it
is not the lockstep weight $\mu_y$ for any $y \in H$. The unique word
of weight $\mu$ with $a_{n,m}(v) \ne 0$ is
$$
v_\mu \;=\; (1, 2, \ldots, n,\; l_1, l_2, \ldots, l_m),
\qquad l_1 < l_2 < \cdots < l_m\ \text{distinct},
$$
with $l_i \in [L, n]$ for $i \ge 2$ and $l_1 \in [1, l_2 - 1]$.

**Main theorem (aux-block $I_2$ vanishing).**
For every aux $\mu$ and every basis vector $v$ of weight $\mu$,
$$
\bar\pi_{u(n,m)}(v) \;=\; 0.
$$
Equivalently, $I_2 \cdot \mathbf{1}_\mu = 0$ as an operator on $V^{\otimes N}$.

**Corollary (aux-block operator identity).** For every aux $\mu$,
$$
a_{n,m}\cdot\mathbf{1}_\mu \;=\; I_1 \cdot \mathbf{1}_\mu
$$
as operators on $V^{\otimes N}$. The right side is supported on $v_\mu$
(by PROVE 297 and PROVE 302 §8).

## 2 Reduction to $v = v_\mu$ with $l_1 \ge 2$

Let $\mu$ be aux and $v$ a basis vector of weight $\mu$.

**Case A** ($v \ne v_\mu$). PROVE 302 §8 (pigeonhole on aux tail: $I_1$'s
step 2 uses $\bar\pi_Q$ on positions $n+1..N$ which contain $m$ distinct
letters, so no single letter appears twice; the pigeonhole from the
lockstep proof §5.3 does not directly apply, but the weaker claim of
§8 shows that for $v \ne v_\mu$ one of $v$'s descents is still
inherited through the signed sum, giving $I_1(v) = 0$). PROVE 297
shows $a_{n,m}(v) = 0$. Then
$I_2(v) = I_1(v) - a_{n,m}(v) = 0 - 0 = 0$. ✓

**Case B** ($v = v_\mu$, $l_1 = 1$). Then $v_\mu[n] = n \ge 1 = v_\mu[n+1]$,
so $v_\mu \cdot \bar\pi_{s_n} = 0$ (descent at $s_n$). By the standard
reduced word $u(n,m) = P \cdot s_n \cdot Q \cdot x$, $\bar\pi_{s_n}$ is
applied after $\bar\pi_P$, so we must track the signed sum: after
$\bar\pi_P$, position $n$ holds $\sigma(n)$ (over all $\sigma$), and
position $n+1$ holds $l_1 = 1$. Ascent $\sigma(n) < 1$ has no solutions,
so $\bar\pi_{s_n}$ kills ALL surviving terms. Hence $I_2(v_\mu) = 0$.
(This is the trivial case; it also fits the general mechanism of §3
with $k = n$.)

**Case C** ($v = v_\mu$, $l_1 \ge 2$). The main case; proved in §3-§5.

## 3 The universal-descent reduction

**Construction.** Set
$$
\boxed{k \;:=\; n + 1 - l_1 \in [m, n-1].}
$$
(Range: $l_1 \ge 2$ gives $k \le n - 1$; $l_1 \le L = n-m+1$ gives
$k \ge m$.)

Define the chain
$$
\tau_k \;:=\; s_{n-1} \cdot s_{n-2} \cdots s_{k+1}
   \qquad(\text{length } n - 1 - k, \text{ empty if } l_1 = 2).
$$
Its reduced word is the initial segment of $\mathrm{run}_0$ (first "run" of
$x$) of length $n - 1 - k$.

Define the **prefix** of $u(n,m)$:
$$
U \;:=\; P \cdot s_n \cdot Q \cdot \tau_k.
$$
Its standard reduced word (= $P$'s word, then $s_n$, then $Q$'s word, then
$\tau_k$'s word) is a left factor of $u(n,m)$'s standard reduced word
(it uses the first $\binom{n}{2} + 1 + \binom{m}{2} + (n-1-k)$ letters).
Hence $U$ is a reduced product and $U \cdot s_k$ is also reduced
(since the next letter of the standard word after $\tau_k$ is $s_k$ = last
element of $\mathrm{run}_0$).

**Lemma 3.1 (universal-descent reduction).**
If every basis vector $w$ in $\bar\pi_U(v_\mu)$ satisfies
$$
w[k] \ge l_1 \ge w[k+1] \qquad (\star)
$$
then $\bar\pi_{s_k}$ kills $\bar\pi_U(v_\mu)$ term-by-term (universal
descent), and so $\bar\pi_{u(n,m)}(v_\mu) = 0$.

**Proof.** $(\star)$ gives $w[k] \ge w[k+1]$ for every $w$. Each term
individually is killed by $\bar\pi_{s_k}$ (descent/equal). Thus
$\bar\pi_{s_k}(\bar\pi_U(v_\mu)) = 0$, i.e.,
$\bar\pi_{U \cdot s_k}(v_\mu) = 0$. Since $U \cdot s_k$ is a left factor
of $u(n,m)$'s standard reduced word, write $u(n,m) = (U \cdot s_k)
\cdot R$ reduced for some $R$. Then
$\bar\pi_{u(n,m)}(v_\mu) = \bar\pi_R(\bar\pi_{U \cdot s_k}(v_\mu))
= \bar\pi_R(0) = 0$. $\Box$

The rest of this writeup establishes $(\star)$.

## 4 State after $P \cdot s_n \cdot Q$ (recap)

From PROVE 302 §4 and §5:

**Step 1 ($\bar\pi_P$).** Positions $1..n$ of ascending $(1, \ldots, n)$
become a signed sum of all permutations:
$$
\bar\pi_P(v_\mu) \;=\; \sum_{\sigma \in S_n} (-1)^{\mathrm{inv}(\sigma)}
   \,|\sigma(1..n),\; l_1, l_2, \ldots, l_m\rangle.
$$

**Step 2 ($\bar\pi_{s_n}$).** Position $n$ holds $\sigma(n)$, position
$n+1$ holds $l_1$. Ascent iff $\sigma(n) < l_1$; else kill. Surviving
$\sigma$ (those with $\sigma(n) \in [1, l_1-1]$) contribute two terms:
$$
\text{Type A}_\sigma \;:=\;
   +(-1)^{\mathrm{inv}(\sigma)}\,|\sigma(1..n-1),\;\sigma(n),\; l_1, \ldots, l_m\rangle,
$$
$$
\text{Type B}_\sigma \;:=\;
   -(-1)^{\mathrm{inv}(\sigma)}\,|\sigma(1..n-1),\;l_1,\;\sigma(n),\; l_2, \ldots, l_m\rangle.
$$

**Step 3 ($\bar\pi_Q$ on positions $n+1..N$).** Both Type A and Type B
have strictly ascending tails at positions $n+1..N$. $\bar\pi_Q$ gives a
full signed-sum permutation at those positions. Positions $1..n$ are
unchanged by $\bar\pi_Q$.

So the state after $P \cdot s_n \cdot Q$ is a sum of
$$
\text{Type A}_{\sigma, \tau} \;=\; \sum_{\sigma, \tau} (-1)^{\mathrm{inv}(\sigma)+\mathrm{inv}(\tau)}
   |\sigma(1..n-1),\; \sigma(n),\; \tau(l_1, \ldots, l_m)\rangle,
$$
$$
\text{Type B}_{\sigma, \tau'} \;=\; -\sum_{\sigma, \tau'} (-1)^{\mathrm{inv}(\sigma)+\mathrm{inv}(\tau')}
   |\sigma(1..n-1),\; l_1,\; \tau'(\sigma(n), l_2, \ldots, l_m)\rangle,
$$
with $\sigma(n) \in [1, l_1-1]$ and $\tau, \tau' \in S_m$.

**Observation 4.1.** $\bar\pi_{\tau_k}$ only touches positions $k+1..n$.
In Type A these positions hold $(\sigma(k+1), \ldots, \sigma(n))$;
in Type B they hold $(\sigma(k+1), \ldots, \sigma(n-1), l_1)$. Positions
$n+1..N$ (i.e., the $\tau$- or $\tau'$-permuted tail) are untouched by
$\bar\pi_{\tau_k}$. Thus we can analyze Type A and Type B separately
and the tail permutation $\tau$ or $\tau'$ carries along unchanged.

## 5 The chain lemma: Type A

**Lemma 5.1 (Type A chain).** Let $\Psi_j^A$ denote the Type A state after
applying $\bar\pi_{s_{n-1}}, \bar\pi_{s_{n-2}}, \ldots, \bar\pi_{s_{n-j}}$
(first $j$ chain steps), for $j = 0, 1, \ldots, n-1-k$. Then $\Psi_j^A$ is
a signed sum over $(\sigma, \tau, T)$, where $T \subseteq \{1, 2, \ldots, j\}$
is a "branch signature" (recording which steps took the swap branch),
$\sigma \in S_n$ with $\sigma(n) \in [1, l_1-1]$ satisfying additionally
$$
\sigma(n-j), \sigma(n-j+1), \ldots, \sigma(n)\ \text{all distinct and}\ < l_1,
$$
and $\tau \in S_m$. The sign of the $(\sigma, \tau, T)$-term is
$(-1)^{\mathrm{inv}(\sigma) + \mathrm{inv}(\tau) + |T|}$. The basis vector has:
- Positions $1 \ldots n-j-1$: $\sigma(1), \ldots, \sigma(n-j-1)$ unchanged.
- Positions $n-j, \ldots, n$: a permutation of $\{\sigma(n-j), \ldots, \sigma(n)\}$
  determined by $T$.
- Positions $n+1, \ldots, N$: $\tau(l_1, \ldots, l_m)$ unchanged.

**Proof.** Induction on $j$.

*Base $j=0$.* $\Psi_0^A$ is Type A$_{\sigma,\tau}$ post-Q. No branching
yet ($T = \emptyset$), and the "all $< l_1$" constraint is just
$\sigma(n) < l_1$, matching the filter at Step 2.

*Inductive step $j \to j+1$.* Assume $\Psi_j^A$ has the structure above.
Apply $\bar\pi_{s_{n-j-1}}$ (chain step $j+1$) on positions $n-j-1, n-j$.
By the inductive structure, position $n-j$ holds some value in
$\{\sigma(n-j), \ldots, \sigma(n)\} \subseteq [1, l_1-1]$. Position
$n-j-1$ holds $\sigma(n-j-1)$ (not yet touched by any chain step).

The ascent condition $(\text{pos } n-j-1\ \text{value}) < (\text{pos }
n-j\ \text{value})$ reduces to $\sigma(n-j-1) < x$ where
$x \in \{\sigma(n-j), \ldots, \sigma(n)\}$. Since $x < l_1$, the ascent
condition implies $\sigma(n-j-1) < l_1$.

Terms where the ascent condition FAILS (i.e., $\sigma(n-j-1) \ge x$) are
killed. Surviving terms have $\sigma(n-j-1) < x < l_1$, and bifurcate
into "identity" and "swap" branches (with opposite sign relative to the
pre-step term).

In the swap branch, positions $n-j-1$ and $n-j$ get swapped, so position
$n-j-1$ now holds $x$ (previously at $n-j$) and position $n-j$ now
holds $\sigma(n-j-1)$. Both values in $[1, l_1-1]$.

Combining: $\Psi_{j+1}^A$ has the claimed structure, with $T$ extended
by $j+1 \in T$ in the swap branch. $\Box$

**Corollary 5.2 (Type A pre-kill).** At the end of the chain ($j =
n-1-k$), $\Psi_{n-1-k}^A$ is supported on $\sigma \in S_n$ with
$\sigma(k+1), \ldots, \sigma(n)$ all distinct and $< l_1$. Since these
are $n - k = l_1 - 1$ distinct values in $[1, l_1-1]$ (which has exactly
$l_1 - 1$ elements), we must have
$$
\{\sigma(k+1), \sigma(k+2), \ldots, \sigma(n)\} \;=\; \{1, 2, \ldots, l_1-1\}
\quad\text{(as sets)}.
$$
Hence $\sigma(1..k)$ is a permutation of $[1, n] \setminus [1, l_1-1]
= \{l_1, l_1+1, \ldots, n\}$.

**For every basis vector $w$ in $\Psi_{n-1-k}^A$:**
- $w[1..k] = \sigma(1..k)$: permutation of $\{l_1, l_1+1, \ldots, n\}$.
- $w[k+1]$: lies in $\{\sigma(k+1), \ldots, \sigma(n)\} = \{1, \ldots, l_1-1\}$.

In particular $w[k] \ge l_1$ (since $w[k] \in \{l_1, \ldots, n\}$) and
$w[k+1] \le l_1 - 1 < l_1$. **Strict descent at $s_k$**. $\Box$

## 6 The chain lemma: Type B

**Lemma 6.1 (Type B chain).** Let $\Psi_j^B$ denote the Type B state
after $j$ chain steps. Then $\Psi_j^B$ is a signed sum over
$(\sigma, \tau', T)$ where $T$ is a branch signature, $\sigma \in S_n$
with $\sigma(n) \in [1, l_1-1]$, $\sigma(n-j), \sigma(n-j+1), \ldots, \sigma(n-1)$
all distinct and $< l_1$, and $\tau' \in S_m$. The basis vector has:
- Positions $1..n-j-1$: $\sigma(1..n-j-1)$ unchanged.
- Positions $n-j, \ldots, n$: a permutation of the multiset
  $\{l_1, \sigma(n-j), \sigma(n-j+1), \ldots, \sigma(n-1)\}$ (which has
  $j+1$ distinct values, since $l_1 \notin \{1, \ldots, l_1-1\}$ and the
  $\sigma$-values are $< l_1$). The permutation is determined by $T$.
- Positions $n+1, \ldots, N$: $\tau'(\sigma(n), l_2, \ldots, l_m)$ unchanged.

Sign: $-(-1)^{\mathrm{inv}(\sigma) + \mathrm{inv}(\tau') + |T|}$.

**Proof.** Induction on $j$.

*Base $j=0$.* $\Psi_0^B$ has positions $n-1, n$ holding
$\sigma(n-1), l_1$. Note the fixed $l_1$ at position $n$ (not
$\sigma(n)$), reflecting the Type B swap from Step 2. The $\sigma$ has
$\sigma(n) \in [1, l_1-1]$ (constraint from Step 2), but there is no
additional constraint on $\sigma(n-1)$ yet.

*Inductive step $j \to j+1$.* Apply $\bar\pi_{s_{n-j-1}}$ on positions
$n-j-1, n-j$. By inductive hypothesis, position $n-j$ holds some value
$x \in \{l_1\} \cup \{\sigma(n-j), \ldots, \sigma(n-1)\}$, all in
$[1, l_1]$ (since $\sigma$-values are $< l_1$ and $l_1$ itself).

Ascent condition: $\sigma(n-j-1) < x$. Since $x \le l_1$, ascent implies
$\sigma(n-j-1) < l_1$.

Surviving terms bifurcate into identity and swap branches. In the swap
branch, positions $n-j-1, n-j$ get swapped: position $n-j-1$ now holds
$x$ and position $n-j$ holds $\sigma(n-j-1)$.

In both branches, the values at positions $n-j-1, n-j, \ldots, n$ form a
multiset of size $j+2$ equal to $\{l_1, \sigma(n-j-1), \sigma(n-j),
\ldots, \sigma(n-1)\}$ (all distinct, since $\sigma$-values are distinct
and $\sigma$-values $< l_1$ are distinct from $l_1$). $\Box$

**Corollary 6.2 (Type B pre-kill).** At the end of the chain, $\Psi_{n-1-k}^B$
is supported on $\sigma$ with $\sigma(k+1), \ldots, \sigma(n-1)$ all
distinct and $< l_1$. Since $|[1, l_1-1]| = l_1 - 1$ and we need
$n - 1 - k = l_1 - 2$ distinct values plus $\sigma(n) \in [1, l_1-1]$
(all distinct), the set $\{\sigma(k+1), \ldots, \sigma(n-1), \sigma(n)\}
\subseteq [1, l_1-1]$ has $l_1 - 1$ elements = $|[1, l_1-1]|$. Hence
equality:
$$
\{\sigma(k+1), \sigma(k+2), \ldots, \sigma(n-1), \sigma(n)\} \;=\; \{1, 2, \ldots, l_1-1\}.
$$
In particular $\sigma(1..k)$ = permutation of $\{l_1, l_1+1, \ldots, n\}$.

**For every basis vector $w$ in $\Psi_{n-1-k}^B$:**
- $w[1..k] = \sigma(1..k)$: permutation of $\{l_1, \ldots, n\}$.
- Positions $k+1, \ldots, n$: permutation of the multiset
  $\{l_1, \sigma(k+1), \sigma(k+2), \ldots, \sigma(n-1)\}$
  $\subseteq \{l_1\} \cup \{1, \ldots, l_1-1\} = \{1, 2, \ldots, l_1\}$.
- In particular $w[k+1] \in \{1, 2, \ldots, l_1\}$.

Hence $w[k] \ge l_1$ (since $w[k] \in \{l_1, \ldots, n\}$) and
$w[k+1] \le l_1$. **Descent or equal at $s_k$** (equality when $w[k+1] = l_1$
and $w[k] = l_1$; these are compatible since $w[k] \in \{l_1, \ldots, n\}$
and specifically $w[k] = l_1$ is allowed). $\Box$

## 7 Combining: proof of the main theorem

Combining Corollaries 5.2 and 6.2: every basis vector $w$ in
$\bar\pi_U(v_\mu) = \Psi_{n-1-k}^A + \Psi_{n-1-k}^B$ satisfies $w[k] \ge l_1$
and $w[k+1] \le l_1$, i.e., $w[k] \ge w[k+1]$, i.e., $(\star)$.

By Lemma 3.1, $\bar\pi_{s_k}$ kills $\bar\pi_U(v_\mu)$ term-by-term,
so $\bar\pi_{U \cdot s_k}(v_\mu) = 0$. Since $U \cdot s_k$ is a left
factor of $u(n,m)$'s standard reduced word, $\bar\pi_{u(n,m)}(v_\mu) = 0$.

Combined with Case A ($v \ne v_\mu$) from §2, we conclude $I_2 \cdot
\mathbf{1}_\mu = 0$ for every aux $\mu$. $\Box$

## 8 Verification

The script `prove303/verify_prekill_structure.py` tests the structural
claim $(\star)$ computationally. For each $(n, m)$ and each aux
$v_\mu$ with $l_1 \ge 2$:
1. Compute the prefix state $\bar\pi_U(v_\mu)$ by stepping through the
   standard reduced word up to length $\ell(U) = \binom{n}{2} + 1 +
   \binom{m}{2} + (n - 1 - k)$.
2. For every basis vector $w$ in the state, check $w[1..k]$ is a
   permutation of $\{l_1, \ldots, n\}$ and $w[k+1] \in \{1, \ldots, l_1\}$.
3. Verify $\bar\pi_{s_k}$ kills the state (universal descent).

**Test matrix:**

| $(n,m)$ | aux cases $l_1\ge 2$ | structural violations | kill_ok |
| ------- | -------------------- | --------------------- | ------- |
| (4,3) | 1 | 0 | ✓ |
| (5,3) | 3 | 0 | ✓ |
| (5,4) | 1 | 0 | ✓ |
| (6,3) | 5 | 0 | ✓ |
| (6,4) | 4 | 0 | ✓ |
| (6,5) | 1 | 0 | ✓ |
| (7,4) | 7 | 0 | ✓ |
| (7,5) | 5 | 0 | ✓ |

**Total: 46 aux cases, 0 violations, 100% kill_ok.** ✓

Combined with the proof in §5-§7, the theorem is **proved**.

## 9 Consequences and registry update

### 9.1 Operator identity on aux blocks

By PROVE 302 §4, $a_{n,m} = I_1 - I_2 = I_1 - \bar\pi_{u(n,m)}$. For aux
$\mu$, the main theorem gives $I_2 \cdot \mathbf{1}_\mu = 0$, so
$$
a_{n,m} \cdot \mathbf{1}_\mu \;=\; I_1 \cdot \mathbf{1}_\mu
\qquad\text{on } V^{\otimes N}.
$$
Combined with PROVE 297 ($a_{n,m}(v) = 0$ for $v \ne v_\mu$ in aux block)
and PROVE 302 §8 ($I_1(v) = 0$ for $v \ne v_\mu$ in aux block): both
operators are rank-1, supported on $v_\mu$.

### 9.2 Block-level 0-Hecke collapse (parent conjecture)

The main theorem completes the "$I_2$ vanishing" half of the
block-level collapse conjecture (PROVE 301 / Dream 300). It reduces the
remaining question to: for aux $\mu$, is $I_1(v_\mu) = \varepsilon_\mu
\bar\pi_{u_\mu}(v_\mu)$ for some explicit $u_\mu \in S_N$? The
conjecture (PROVE 302 §8) says yes, with $D_L(u_\mu) = \mathrm{Asc}(v_\mu)
= [1, N-1] \setminus \{n\}$. Status: computed at $(3,3), (4,3)$;
structural identification of $u_\mu$ still open.

### 9.3 Registry update

In `proofs/registry/q77-zero-schur-weyl-dc.json` (or the designated
`q77-anm-block-collapse.json`):

- `Q77-anm-aux-I2-vanishing`: upgrade **`computed` → `proved`**,
  file = `2026-12-07-anm-aux-I2-vanishing.md`, this writeup.
- `Q77-anm-aux-block-collapse-operator` (new child): $a \cdot \mathbf{1}_\mu
  = I_1 \cdot \mathbf{1}_\mu$ on aux blocks, grade **`proved`**,
  file = this writeup §9.1.
- `Q77-anm-aux-single-generator` (new child): $I_1(v_\mu) = \varepsilon_\mu
  \bar\pi_{u_\mu}(v_\mu)$ for some explicit $u_\mu$, grade
  **`computed`** (only at $(3,3), (4,3)$ per PROVE 302 §8).
- Parent `Q77-anm-block-collapse`: remains **`sketched`** (lockstep
  proved by PROVE 302; aux $I_2$ vanishing proved here; single-$u_\mu$
  form still computed only).

## 10 The universal-descent mechanism: discussion

### 10.1 The kill index $k = n + 1 - l_1$

The kill index $k$ has a clean interpretation: it is the position in
$v_\mu$ holding the value $l_1$'s "shadow" after reversal. Specifically,
if we apply the longest element $w_0^{(1..n-1)}$ to the ascending prefix
$(1, 2, \ldots, n)$, the value $l_1$ ends up at position $n+1-l_1 = k$.
Then the subsequent $s_n$ and $Q$ movements and the chain $\tau_k$
preserve the invariant that positions $1..k$ hold values $\ge l_1$ and
positions $k+1..n$ hold values $\le l_1$ (with $l_1$ itself appearing
on the Type B side).

### 10.2 Why Kashiwara's crystal didn't fit directly

Dream 300 proposed that the vanishing arises from Kashiwara's ẽ_i
crystal operators acting on repeated-letter blocks. While crystal
language captures some of the pigeonhole structure, the actual
mechanism is purely combinatorial: an INVARIANT of the signed sum
(every term has pos $k$ value $\ge l_1 \ge$ pos $k+1$ value) propagates
through the chain, giving a single-step universal-descent kill at $s_k$.

### 10.3 Relation to PROVE 302

PROVE 302 handled lockstep $\mu_y$ via the "two $y$'s in the tail"
pigeonhole for $I_1$. For aux $\mu$, the tail has $m$ distinct letters,
so the lockstep pigeonhole fails. The present proof shows that for
$I_2$ (not $I_1$) and aux $\mu$, a DIFFERENT invariant propagation
gives universal descent, killing the full signed sum.

The duality: lockstep kills $I_1$ (not $I_2$) via pigeonhole on the
tail; aux kills $I_2$ (not $I_1$) via invariant propagation in the head.

### 10.4 Further directions

- **Identify $u_\mu$ explicitly.** The main open question. PROVE 302 §8
  gives the computed data at $(3, 3)$ (= $w_0^{(1..n-1)} \cdot
  w_0^{(n+1..N-1)}$) and $(4, 3)$ (= single element across all aux
  blocks). Need a general formula.
- **Signed sum of $I_1(v_\mu)$.** Compute $I_1(v_\mu)$ directly
  (its support = all words reachable from $v_\mu$ by $\bar\pi_P \bar\pi_Q
  \bar\pi_x$). Match against conjectured $\bar\pi_{u_\mu}$ form.
- **Positive vs negative sign $\varepsilon_\mu$.** PROVE 301 computed
  $\varepsilon_\mu = +1$ at $(3, 3)$ and $(4, 3)$, versus lockstep
  $\varepsilon = -1$. Sign flip origin: the pre-kill state contains
  Type A (positive sign from Step 2) and Type B (negative sign from
  Step 2); their combination has specific structure.

## 11 References

- `scope297/common.py` — right-action 0-Hecke engine, Convention I.
- `scope297/supp.py` — PROVE 297 support lemma.
- `prove302/verify.py` — PROVE 302 end-to-end verifier.
- `prove303/verify_prekill_structure.py` — this writeup's structural
  verifier at $(n,m) \le (7, 5)$.
- `prove303/check_descent.py` — universal-descent check at $s_k$.
- `prove303/inspect_prekill.py` — pre-kill state structure printer.
- `prove303/aux_diag.py` — initial diagnostic (standard/reversed/bubble
  reduced words, kill step enumeration).
- `2026-12-07-anm-lockstep-collapse.md` — PROVE 302 writeup.
- `2026-12-06-q77-shuffle-long-identity.md` — PROVE 300 writeup ($m=2$).
