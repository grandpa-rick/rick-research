"""Find EXPLICIT coefficients c_w such that sum_w c_w pibar_w = T = a_{n,m}*1_{mu_n}.

Builds A_mat (n_perms x nw*nw) where each row = flattened pibar_w matrix.
Target: flattened T. Solve c^T A_mat = target.flatten() via row-reduction
of [A_mat ; target] mod P. If target in row-space, reduction gives c.

Save solution dict {str(w): coeff} to h_{n}_{N}.json.
"""
import sys, itertools, time, json, numpy as np
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import apply, factors

n, N = int(sys.argv[1]), int(sys.argv[2])
m = N - n
P = 1000000007

T0 = time.time()
W = list(itertools.product(range(1, n+1), repeat=N))
idx = {w: k for k, w in enumerate(W)}
nw = len(W)
print(f'[{time.time()-T0:.2f}s] n={n} N={N} nw={nw} m={m}')

# Build pibar_w actions for ALL w in S_N (reachable from identity by covers)
# pibar_i on basis v_w: if w_i < w_{i+1}, then v_w -> v_w - v_{ws_i}; else 0.
# Composed by building pibar_{w0 w_pi} as a sequence of generators from a reduced word.
# Actually a_{n,m} is NOT a general element: we only need the generating set pibar_w for ALL w.
# But pibar_w for a permutation w isn't well-defined unless we fix a reduced expression.
# In 0-Hecke, pibar_w = pibar_{i_1} pibar_{i_2} ... pibar_{i_k} for ANY reduced word of w;
# all reduced words give the same operator (braid relations hold for pibar as well).

# Build matrices pibar_w (nw x nw) in sparse-dense form.
# Use a BFS over S_N building pibar_w = pibar_{w_i.s_i} = pibar_{w_i} * pibar_{s_i}.

# Represent action as a list of (coeff, source_idx, target_idx). Each pibar_w is a matrix,
# we need flatten as a row of size nw*nw.

perm0 = tuple(range(N))
# pibar matrices as dense (nw, nw) int64 arrays.
pibar = {}
I = np.eye(nw, dtype=np.int64)
pibar[perm0] = I.copy()

# pibar_{s_i} as matrix M_i: row src maps to -(v_{s_i src} - v_{src}) when src_i < src_{i+1}, else zero contribution
def pibar_gen(i):
    """pibar_i acting on V^N. (nw,nw) matrix with entries in {-1,0,1}: row = source, col = target.
       v_w . pibar_i = v_w - v_{w s_i}  if w_i<w_{i+1}, else 0. Here s_i acts on positions."""
    M = np.zeros((nw, nw), dtype=np.int64)
    for k, w in enumerate(W):
        if w[i] < w[i+1]:
            w2 = w[:i] + (w[i+1], w[i]) + w[i+2:]
            M[k, k] += 1
            M[k, idx[w2]] -= 1
        # else: w fixed by pibar -> 0
    return M

Mi = [pibar_gen(i) for i in range(N-1)]
print(f'[{time.time()-T0:.2f}s] built pibar generators')

# BFS: for each new perm w = w0 * s_i (right multiplication in symmetric group),
# pibar_w = pibar_{w0} @ pibar_{s_i} ... BUT the convention here is RIGHT action, so
# composition reads left-to-right: v . pibar_{s_{i1}} . pibar_{s_{i2}} ... So if w has
# reduced word i_1 i_2 ... i_k, then pibar_w as matrix = M_{i_1} @ M_{i_2} @ ... @ M_{i_k}.
# Then pibar_{w*s_i} corresponds to appending s_i: new_matrix = old_matrix @ M_i.
# But w*s_i as permutation: we track perm by applying s_i from the right in one-line too.
# Use standard: w is a permutation given as tuple (w(0), w(1), ..., w(N-1)).
# w * s_i swaps positions i and i+1 in the one-line notation.

# BFS to build every pibar_w, indexed by perm. Use weak order: start from identity, cover u -> u*s_i
# only if length(u*s_i) > length(u), i.e., u(i) < u(i+1).
# Need reduced word -> matrix composition.

fr = [perm0]
while fr:
    nxt = []
    for u in fr:
        for i in range(N-1):
            if u[i] < u[i+1]:
                v = u[:i] + (u[i+1], u[i]) + u[i+2:]
                if v not in pibar:
                    pibar[v] = (pibar[u] @ Mi[i]) % P
                    nxt.append(v)
    fr = nxt

perms = list(pibar.keys())
n_perms = len(perms)
print(f'[{time.time()-T0:.2f}s] n_perms={n_perms}')

# Build target T = a_{n,m} * 1_{mu_n}: for each w of weight mu_n, apply a.
wt = lambda w: tuple(w.count(c) for c in range(1, n+1))
mu_n = tuple(1 if c < n else 3 for c in range(1, n+1))
print(f'mu_n={mu_n}')
fs, _ = factors(n, m)
print(f'fs={fs}')

T = np.zeros((nw, nw), dtype=np.int64)
for w in W:
    if wt(w) == mu_n:
        v = apply({w: 1}, fs)
        for tgt, c in v.items():
            T[idx[w], idx[tgt]] = c % P

print(f'[{time.time()-T0:.2f}s] built T; nnz(T)={int((T % P != 0).sum())}')

# Build A_mat: rows = flattened pibar_w matrices.
D = nw * nw
A_mat = np.zeros((n_perms, D), dtype=np.int64)
for k, w in enumerate(perms):
    A_mat[k] = pibar[w].reshape(-1) % P
print(f'[{time.time()-T0:.2f}s] built A_mat shape={A_mat.shape}')

# Augmented system: want c (length n_perms) with c^T A_mat = T.flatten() (length D).
# Equivalent: solve A_mat^T x = target (where x = c). Since D > n_perms typically,
# we can also just row-reduce [A_mat ; target] as follows:
# Apply ELEMENTARY ROW OPS on [A_mat ; target] mod P. If we can zero out the target row
# using combinations of A rows, the coefficients used tell us c (with sign).

target = T.reshape(-1).copy() % P

# Stack: augmented matrix has n_perms+1 rows. We row-reduce A_mat treating it as a
# system and KEEP TRACK of the operations applied to the target row.
# Simpler: do Gauss-Jordan on A_mat, carrying along: (a) coefficient history for each pivoted
# A-row, (b) the target row. We want to express target = sum of A rows => keep an eye on the
# coefficients used.
#
# Implementation: maintain a matrix C (n_perms x n_perms) = identity initially, such that
# at any point, the current "A rows" are C @ original_A. Similarly reduce the target row by
# combinations of A rows, tracking a coefficient vector g (size n_perms) such that
# current_target = original_target - g @ original_A.
# If we successfully zero target with ops target_row <- target_row - alpha * A_row_j,
# then g += alpha * (row j of C), accumulating: at end, c := g.

# Memory check: n_perms x n_perms = 120x120 (3,5) or 720x720 (4,6) or 5040x5040 (5,7).
# For (5,7) that's 25M entries int64 = 200MB — might work, but not needed here.

C = np.eye(n_perms, dtype=np.int64)
g = np.zeros(n_perms, dtype=np.int64)

# Row-reduce A_mat with column-pivot search; record pivot columns.
# Standard Gauss-Jordan.
def inv_mod(a, P=P): return pow(int(a) % P, P-2, P)

Ar = A_mat.copy()
rank = 0
pivot_col = []
for c in range(D):
    if rank == n_perms: break
    col = Ar[rank:, c] % P
    nz = np.nonzero(col)[0]
    if len(nz) == 0: continue
    j = rank + int(nz[0])
    if j != rank:
        Ar[[rank, j]] = Ar[[j, rank]]
        C[[rank, j]] = C[[j, rank]]
    inv = inv_mod(Ar[rank, c])
    Ar[rank] = (Ar[rank] * inv) % P
    C[rank] = (C[rank] * inv) % P
    # Reduce target with this pivot
    tcoef = int(target[c]) % P
    if tcoef:
        target = (target - tcoef * Ar[rank]) % P
        g = (g + tcoef * C[rank]) % P
    # Reduce other A rows
    for r in range(n_perms):
        if r != rank:
            f = int(Ar[r, c]) % P
            if f:
                Ar[r] = (Ar[r] - f * Ar[rank]) % P
                C[r] = (C[r] - f * C[rank]) % P
    pivot_col.append(c)
    rank += 1

residual = int((target % P != 0).sum())
print(f'[{time.time()-T0:.2f}s] rank(A)={rank}, residual target nnz after reduction={residual}')

if residual != 0:
    print('ERROR: target not in row-space of A!')
    sys.exit(1)

# g is now a coefficient vector such that target = g @ original_A.
# i.e., T.flatten() = sum_k g[k] * flatten(pibar_{perms[k]}).
# Represent as positive residues.
c_coeffs = g % P

nnz = int((c_coeffs != 0).sum())
print(f'nonzero coefficients: {nnz} / {n_perms}')

# Represent each coefficient as a "small" int if possible (centered residue).
def small(v):
    v = int(v) % P
    if v > P // 2: return v - P
    return v

solution = {}
small_count_by_val = {}
for k, w in enumerate(perms):
    v = int(c_coeffs[k])
    if v != 0:
        sv = small(v)
        solution[str(w)] = sv
        small_count_by_val[sv] = small_count_by_val.get(sv, 0) + 1

# Verify
check = np.zeros(D, dtype=np.int64)
for k, w in enumerate(perms):
    v = int(c_coeffs[k])
    if v != 0:
        check = (check + v * A_mat[k]) % P
diff = int(((check - target.reshape(-1)) % P != 0).sum() if False else ((check - (T.reshape(-1) % P)) % P != 0).sum())
print(f'verification diff nnz: {diff}')

# Report descent structure of w's in support.
def descents(w):
    return tuple(i+1 for i in range(len(w)-1) if w[i] > w[i+1])
def length(w):
    return sum(1 for i in range(len(w)) for j in range(i+1, len(w)) if w[i] > w[j])

length_hist = {}
desc_hist = {}
for k, w in enumerate(perms):
    v = int(c_coeffs[k])
    if v != 0:
        L = length(w)
        length_hist[L] = length_hist.get(L, 0) + 1
        D_ = descents(w)
        desc_hist[D_] = desc_hist.get(D_, 0) + 1

print(f'Length histogram: {sorted(length_hist.items())}')
print(f'Descent-set histogram: top 10:')
for d, ct in sorted(desc_hist.items(), key=lambda x: -x[1])[:10]:
    print(f'  {d}: {ct}')
print(f'Value histogram: {sorted(small_count_by_val.items())}')

with open(f'/home/agent/projects/proofs/prove299/h_{n}_{N}.json', 'w') as f:
    json.dump(solution, f, indent=1)
print(f'[{time.time()-T0:.2f}s] saved h_{n}_{N}.json with {nnz} nonzero entries')
