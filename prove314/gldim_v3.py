"""PROVE 314 v3: test gl.dim(S) bifurcation per weight block.

Changes from v2:
  - Use numpy (floats) for the big dim A, dim S, dim B computations (fast).
  - Keep sympy for per-block exact gl.dim (small matrices).
  - Compute dim A, S, B both unrestricted AND per-block.
  - Compute gl.dim per weight block — the relevant structural invariant.

Rick's convention: T_i(e_w) = e_{w s_i} - e_w (ascending) else 0, so T_i^2 = -T_i.
"""
import sys
import itertools
import time
import json
import numpy as np
import sympy as sp
from sympy import Matrix, Rational, zeros, eye, Symbol, Poly, gcdex

sys.setrecursionlimit(10000)


# ---------------------------------------------------------------------
# Setup & action
# ---------------------------------------------------------------------
def setup(n, N):
    LETTERS = list(range(1, n + 1))
    WORDS = list(itertools.product(LETTERS, repeat=N))
    widx = {w: i for i, w in enumerate(WORDS)}
    return WORDS, widx


def T_matrix_np(n, N, i, widx):
    d = len(widx)
    M = np.zeros((d, d), dtype=np.int64)
    for w, r in widx.items():
        a, b = w[i - 1], w[i]
        if a < b:
            ws = list(w); ws[i - 1], ws[i] = ws[i], ws[i - 1]
            ws = tuple(ws)
            M[widx[ws], r] += 1
            M[r, r] -= 1
    return M


def weight_blocks(n, N, widx):
    blocks = {}
    for w, idx in widx.items():
        mu = tuple(w.count(i) for i in range(1, n + 1))
        blocks.setdefault(mu, []).append(idx)
    return sorted(blocks.items())


# ---------------------------------------------------------------------
# NUMPY: dim A, dim S, dim B using floats + rank
# ---------------------------------------------------------------------
def dim_A_np(T_list, d):
    """BFS build of A basis, using rank tracking over floats."""
    I = np.eye(d, dtype=np.float64)
    basis = [I]
    flats = [I.flatten()]
    frontier = [I]
    for _ in range(200):
        new_frontier = []
        for M in frontier:
            for T in T_list:
                prod = M @ T.astype(np.float64)
                stacked = np.array(flats + [prod.flatten()])
                r = np.linalg.matrix_rank(stacked, tol=1e-9)
                if r > len(flats):
                    flats.append(prod.flatten())
                    basis.append(prod)
                    new_frontier.append(prod)
        if not new_frontier:
            break
        frontier = new_frontier
    return basis


def commutant_dim_np(gens, d):
    """dim commutant via kron + SVD."""
    I = np.eye(d, dtype=np.float64)
    op_rows = []
    for a in gens:
        a_f = a.astype(np.float64)
        op_block = np.kron(a_f, I) - np.kron(I, a_f.T)
        op_rows.append(op_block)
    op_mat = np.vstack(op_rows)
    # Rank via SVD singular values only.
    s = np.linalg.svd(op_mat, compute_uv=False)
    tol = max(op_mat.shape) * max(s[0] if s.size else 1, 1e-9) * np.finfo(float).eps * 100
    rank = int((s > tol).sum())
    return d * d - rank


def commutant_basis_np(gens, d):
    """Numpy basis of commutant as list of d x d numpy matrices (floats).
    Use np.kron for fast op construction + svd with full_matrices=False.
    """
    I = np.eye(d, dtype=np.float64)
    op_rows = []
    for a in gens:
        a_f = a.astype(np.float64)
        op_block = np.kron(a_f, I) - np.kron(I, a_f.T)
        op_rows.append(op_block)
    op_mat = np.vstack(op_rows)
    u, s, vh = np.linalg.svd(op_mat, full_matrices=False)
    tol = max(op_mat.shape) * max(s[0] if s.size else 1, 1e-9) * np.finfo(float).eps * 100
    rank = int((s > tol).sum())
    # Vh has shape (min(m,n), n). Rows rank..end are null space basis.
    null_rows = vh[rank:]  # (null_dim, d^2)
    basis = [null_rows[c].reshape(d, d) for c in range(null_rows.shape[0])]
    return basis


# ---------------------------------------------------------------------
# SYMPY: per-weight-block gl.dim computation (exact)
# ---------------------------------------------------------------------
def T_matrix_sympy(n, N, i, widx):
    d = len(widx)
    M = zeros(d, d)
    for w, r in widx.items():
        a, b = w[i - 1], w[i]
        if a < b:
            ws = list(w); ws[i - 1], ws[i] = ws[i], ws[i - 1]
            ws = tuple(ws)
            M[widx[ws], r] += 1
            M[r, r] -= 1
    return M


def restrict_sympy(M, idxs):
    k = len(idxs)
    out = zeros(k, k)
    for i, r in enumerate(idxs):
        for j, c in enumerate(idxs):
            out[i, j] = M[r, c]
    return out


def build_subalgebra_sympy(gens, d):
    I = eye(d)
    basis = [I]
    flats = [list(I)]
    frontier = [I]
    for _ in range(200):
        new_frontier = []
        for M in frontier:
            for g in gens:
                prod = M * g
                stack = Matrix(flats + [list(prod)])
                if stack.rank() > len(flats):
                    flats.append(list(prod))
                    basis.append(prod)
                    new_frontier.append(prod)
        if not new_frontier:
            break
        frontier = new_frontier
    return basis


def commutant_basis_sympy(gens, d):
    unknowns = sp.symarray('x', (d, d))
    X = Matrix(d, d, lambda i, j: unknowns[i, j])
    eqs = []
    for A in gens:
        comm = X * A - A * X
        for i in range(d):
            for j in range(d):
                eqs.append(comm[i, j])
    flat_unknowns = [unknowns[i, j] for i in range(d) for j in range(d)]
    M, _ = sp.linear_eq_to_matrix(eqs, flat_unknowns)
    ns = M.nullspace()
    return [Matrix(d, d, [vec[i] for i in range(d * d)]) for vec in ns]


def mult_table_sympy(basis):
    d = len(basis)
    dim_amb = basis[0].rows
    def flatten(M):
        return Matrix(dim_amb * dim_amb, 1, list(M))
    B = Matrix.hstack(*[flatten(b) for b in basis])
    L = []
    R = []
    for b_i in basis:
        cols = []
        for b_j in basis:
            x = B.solve(flatten(b_i * b_j))
            cols.append(x)
        L.append(Matrix.hstack(*cols))
    for b_j in basis:
        cols = []
        for b_i in basis:
            x = B.solve(flatten(b_i * b_j))
            cols.append(x)
        R.append(Matrix.hstack(*cols))
    return L, R


def jacobson_radical_sympy(L_list):
    d = len(L_list)
    G = zeros(d, d)
    for i in range(d):
        for j in range(d):
            G[i, j] = (L_list[i] * L_list[j]).trace()
    return G.nullspace()


def primitive_idempotents_sympy(basis_S, L_list, R_list, rad_coord):
    """Find primitive orthogonal idempotents summing to 1 in S (basic alg over Q, split)."""
    d = len(basis_S)
    # Build quotient basis of S / rad.
    if rad_coord:
        rad_mat = Matrix.hstack(*rad_coord)
    else:
        rad_mat = None
    quot = []
    cur = rad_mat
    for i in range(d):
        e = zeros(d, 1); e[i] = 1
        if cur is None:
            cur = e; quot.append(e)
        else:
            t = Matrix.hstack(cur, e)
            if t.rank() > cur.rank():
                cur = t; quot.append(e)
    d_ss = len(quot)
    if d_ss == 0:
        return []
    if rad_coord:
        full = Matrix.hstack(*(quot + rad_coord))
    else:
        full = Matrix.hstack(*quot)
    full_inv = full.inv()

    def proj(v):
        return full_inv[:d_ss, :] * v

    # Induce L, R on S/rad
    L_q = []
    R_q = []
    for k in range(d_ss):
        a_coord = quot[k]
        L_a = zeros(d, d)
        for i in range(d):
            if a_coord[i] != 0:
                L_a += a_coord[i] * L_list[i]
        cols = [proj(L_a * quot[j]) for j in range(d_ss)]
        L_q.append(Matrix.hstack(*cols))
        R_a = zeros(d, d)
        for i in range(d):
            if a_coord[i] != 0:
                R_a += a_coord[i] * R_list[i]
        cols = [proj(R_a * quot[j]) for j in range(d_ss)]
        R_q.append(Matrix.hstack(*cols))

    # Center of S/rad
    eqs = Matrix.vstack(*[L_q[a] - R_q[a] for a in range(d_ss)])
    Z_basis = eqs.nullspace()
    d_Z = len(Z_basis)
    if d_Z == 0:
        # degenerate
        return [zeros(d, 1) + Matrix(d, 1, lambda i, j: 1 if i == 0 else 0)]

    # Find a generic element z in Z with square-free char poly
    x = Symbol('x')
    for coeffs in [
        [sp.Integer(i + 1) for i in range(d_Z)],
        [sp.Integer(i * i + 1) for i in range(d_Z)],
        [sp.Integer(2 * i + 3) for i in range(d_Z)],
        [sp.Integer(7 * i + 2) for i in range(d_Z)],
        [sp.Integer(11 - 3 * i) for i in range(d_Z)],
    ]:
        z_ss = zeros(d_ss, 1)
        for i in range(d_Z):
            z_ss += coeffs[i] * Z_basis[i]
        L_z = zeros(d_ss, d_ss)
        for a in range(d_ss):
            if z_ss[a] != 0:
                L_z += z_ss[a] * L_q[a]
        cp = L_z.charpoly(x).as_expr()
        sqf = sp.sqf(cp, x)
        _, factors = sp.factor_list(sqf)
        try:
            idems_ss = _build_poly_idems(factors, L_z, d_ss, x)
            ok = all(sp.simplify(e * e - e) == zeros(d_ss, d_ss) for e in idems_ss)
            if not ok:
                continue
            s = zeros(d_ss, d_ss)
            for e in idems_ss:
                s += e
            if sp.simplify(s - eye(d_ss)) != zeros(d_ss, d_ss):
                continue
            break
        except Exception:
            continue
    else:
        raise RuntimeError("Could not split Z of S/rad")

    # Construct central idempotents in S/rad, then lift to S.
    one_S = zeros(d, 1); one_S[0] = 1
    one_ss = proj(one_S)
    central_in_S = []
    for idem_op in idems_ss:
        e_ss = idem_op * one_ss
        e_S = _lift_idem(e_ss, quot, L_list, d)
        central_in_S.append(e_S)

    # Decompose each central idempotent further if block has matrix dim > 1.
    primitives = []
    for e_coord in central_in_S:
        # Compute size of M_n block: n_i^2 = dim(e S e / e rad e).
        L_e = zeros(d, d)
        for i in range(d):
            if e_coord[i] != 0:
                L_e += e_coord[i] * L_list[i]
        R_e = zeros(d, d)
        for i in range(d):
            if e_coord[i] != 0:
                R_e += e_coord[i] * R_list[i]
        d_eSe = (R_e * L_e).rank()
        # Approximate: eSe / e rad e has dim = d_eSe - d_erade.
        if rad_coord:
            rad_mat2 = Matrix.hstack(*rad_coord)
            d_erade = (R_e * L_e * rad_mat2).rank()
        else:
            d_erade = 0
        n_sq = d_eSe - d_erade
        n_i = int(sp.sqrt(n_sq))
        if n_i == 1:
            primitives.append(e_coord)
        else:
            # Need to split into n_i primitive idempotents in M_{n_i}(Q).
            sub = _split_matrix_block(e_coord, basis_S, L_list, R_list, rad_coord, d, n_i, x)
            primitives.extend(sub)

    return primitives


def _build_poly_idems(factors, L_z, d_ss, x):
    full_poly = sp.Integer(1)
    for f, _ in factors:
        full_poly = full_poly * f
    idems = []
    for i, (f_i, _) in enumerate(factors):
        rest = sp.cancel(full_poly / f_i)
        u, v, g = gcdex(f_i, rest, x)
        g_s = sp.simplify(g)
        if g_s != 1:
            u = u / g_s; v = v / g_s
        idem_poly = sp.expand(v * rest)
        poly = Poly(idem_poly, x)
        coefs = poly.all_coeffs()
        out = zeros(d_ss, d_ss)
        for c in coefs:
            out = out * L_z + c * eye(d_ss)
        idems.append(out)
    return idems


def _lift_idem(e_ss, quot, L_list, d):
    e_cur = zeros(d, 1)
    for i in range(len(quot)):
        if e_ss[i] != 0:
            e_cur += e_ss[i] * quot[i]
    for _ in range(d + 5):
        L_e = zeros(d, d)
        for i in range(d):
            if e_cur[i] != 0:
                L_e += e_cur[i] * L_list[i]
        e_sq = L_e * e_cur
        e_cb = L_e * e_sq
        e_new = 3 * e_sq - 2 * e_cb
        if sp.simplify(e_new - e_cur) == zeros(d, 1):
            break
        e_cur = e_new
    return e_cur


def _split_matrix_block(e_coord, basis_S, L_list, R_list, rad_coord, d, n_i, x):
    """Split central idempotent e (with eSe/erade = M_n(Q)) into n primitive idems."""
    L_e = zeros(d, d)
    for i in range(d):
        if e_coord[i] != 0:
            L_e += e_coord[i] * L_list[i]
    R_e = zeros(d, d)
    for i in range(d):
        if e_coord[i] != 0:
            R_e += e_coord[i] * R_list[i]
    eSe_cs = (R_e * L_e).columnspace()
    if not eSe_cs:
        return [e_coord]
    eSe_mat = Matrix.hstack(*eSe_cs)
    d_eSe = len(eSe_cs)
    # Find generic element of eSe with square-free charpoly on eSe.
    for coeffs in [
        [sp.Integer(i + 2) for i in range(d)],
        [sp.Integer(i * i + 1) for i in range(d)],
        [sp.Integer(7 * i + 3) for i in range(d)],
        [sp.Integer(13 - i) for i in range(d)],
        [sp.Integer((i + 1) ** 3) for i in range(d)],
    ]:
        generic = zeros(d, 1)
        for i in range(d):
            generic[i] = coeffs[i]
        x_coord = R_e * (L_e * generic)  # e * s * e
        # Represent L_{x_coord} on eSe.
        L_x = zeros(d, d)
        for i in range(d):
            if x_coord[i] != 0:
                L_x += x_coord[i] * L_list[i]
        L_x_eSe = zeros(d_eSe, d_eSe)
        for j in range(d_eSe):
            img = L_x * eSe_cs[j]
            sol = eSe_mat.solve(img)
            L_x_eSe[:, j] = sol
        cp = L_x_eSe.charpoly(x).as_expr()
        sqf = sp.sqf(cp, x)
        _, factors = sp.factor_list(sqf)
        # Need exactly n_i distinct linear factors (for M_n split)
        if len(factors) < n_i:
            continue
        try:
            idems_in_eSe = _build_poly_idems(factors, L_x_eSe, d_eSe, x)
            ok = all(sp.simplify(e * e - e) == zeros(d_eSe, d_eSe) for e in idems_in_eSe)
            if not ok:
                continue
            e_in_eSe = eSe_mat.solve(e_coord)
            prims = []
            for op in idems_in_eSe:
                p_in_eSe = op * e_in_eSe
                p_S = eSe_mat * p_in_eSe
                p_S = _lift_idem_direct(p_S, L_list, d)
                prims.append(p_S)
            return prims
        except Exception:
            continue
    # Fallback: use e as a block (over-estimate idempotent count)
    return [e_coord]


def _lift_idem_direct(e_cur, L_list, d):
    for _ in range(d + 5):
        L_e = zeros(d, d)
        for i in range(d):
            if e_cur[i] != 0:
                L_e += e_cur[i] * L_list[i]
        e_sq = L_e * e_cur
        e_cb = L_e * e_sq
        e_new = 3 * e_sq - 2 * e_cb
        if sp.simplify(e_new - e_cur) == zeros(d, 1):
            break
        e_cur = e_new
    return e_cur


def cartan_matrix_sympy(prims, L_list, R_list):
    d = L_list[0].rows
    k = len(prims)
    C = zeros(k, k)
    for i in range(k):
        e_i = prims[i]
        L_ei = zeros(d, d)
        for a in range(d):
            if e_i[a] != 0:
                L_ei += e_i[a] * L_list[a]
        for j in range(k):
            e_j = prims[j]
            R_ej = zeros(d, d)
            for a in range(d):
                if e_j[a] != 0:
                    R_ej += e_j[a] * R_list[a]
            C[i, j] = (R_ej * L_ei).rank()
    return C


# ---------------------------------------------------------------------
# Projective resolutions (abstract rep)
# ---------------------------------------------------------------------
def right_module_regular(e_coord, basis_S, L_list):
    d = len(basis_S)
    L_e = zeros(d, d)
    for i in range(d):
        if e_coord[i] != 0:
            L_e += e_coord[i] * L_list[i]
    _, pivots = L_e.rref()
    pivots = list(pivots)
    cols = [L_e[:, p] for p in pivots]
    if not cols:
        return 0, [], None, []
    P_mat = Matrix.hstack(*cols)
    dim_P = len(pivots)
    actions = []
    for a in range(d):
        A_mat = zeros(dim_P, dim_P)
        for col_idx, b in enumerate(pivots):
            prod_coord = L_list[b][:, a]
            img = L_e * prod_coord
            sol = P_mat.solve(img)
            A_mat[:, col_idx] = sol
        actions.append(A_mat)
    return dim_P, actions, P_mat, pivots


def module_top_mults(M_actions, dim_M, prims, L_list, rad_coord):
    d = L_list[0].rows
    rad_M_cols = []
    for r_coord in rad_coord:
        R_r_on_M = zeros(dim_M, dim_M)
        for a in range(d):
            if r_coord[a] != 0:
                R_r_on_M += r_coord[a] * M_actions[a]
        for col in range(dim_M):
            rad_M_cols.append(R_r_on_M[:, col])
    rad_M_cs = []
    if rad_M_cols:
        rad_M_mat = Matrix.hstack(*rad_M_cols)
        rad_M_cs = rad_M_mat.columnspace()
    dim_rad_M = len(rad_M_cs)
    dim_top_M = dim_M - dim_rad_M
    top_reps = []
    cur = Matrix.hstack(*rad_M_cs) if rad_M_cs else None
    for i in range(dim_M):
        e = zeros(dim_M, 1); e[i] = 1
        if cur is None:
            cur = e; top_reps.append(e)
        else:
            t = Matrix.hstack(cur, e)
            if t.rank() > cur.rank():
                cur = t; top_reps.append(e)
        if len(top_reps) == dim_top_M:
            break
    mults = []
    for j in range(len(prims)):
        e_j = prims[j]
        R_ej_M = zeros(dim_M, dim_M)
        for a in range(d):
            if e_j[a] != 0:
                R_ej_M += e_j[a] * M_actions[a]
        if dim_top_M == 0:
            mults.append(0); continue
        cols = [R_ej_M * t for t in top_reps]
        mat = Matrix.hstack(*cols)
        if rad_M_cs:
            full = Matrix.hstack(mat, Matrix.hstack(*rad_M_cs))
            dim_ejtop = full.rank() - dim_rad_M
        else:
            dim_ejtop = mat.rank()
        mults.append(dim_ejtop)
    return mults, dim_rad_M, rad_M_cs, top_reps


def build_simple_module(simple_idx, prims, basis_S, L_list, rad_coord):
    e_i = prims[simple_idx]
    dim_P, P_actions, P_mat, pivots = right_module_regular(e_i, basis_S, L_list)
    d = len(basis_S)
    rad_P_cols = []
    for r_coord in rad_coord:
        R_r_on_P = zeros(dim_P, dim_P)
        for a in range(d):
            if r_coord[a] != 0:
                R_r_on_P += r_coord[a] * P_actions[a]
        for col in range(dim_P):
            rad_P_cols.append(R_r_on_P[:, col])
    rad_P_cs = []
    if rad_P_cols:
        rad_P_mat = Matrix.hstack(*rad_P_cols)
        rad_P_cs = rad_P_mat.columnspace()
    dim_rad_P = len(rad_P_cs)
    dim_L = dim_P - dim_rad_P
    top_reps = []
    cur = Matrix.hstack(*rad_P_cs) if rad_P_cs else None
    for i in range(dim_P):
        e = zeros(dim_P, 1); e[i] = 1
        if cur is None:
            cur = e; top_reps.append(e)
        else:
            t = Matrix.hstack(cur, e)
            if t.rank() > cur.rank():
                cur = t; top_reps.append(e)
        if len(top_reps) == dim_L:
            break
    if rad_P_cs:
        full_P = Matrix.hstack(Matrix.hstack(*top_reps), Matrix.hstack(*rad_P_cs))
    else:
        full_P = Matrix.hstack(*top_reps)
    L_actions = []
    for a in range(d):
        act = zeros(dim_L, dim_L)
        for j in range(dim_L):
            img = P_actions[a] * top_reps[j]
            sol = full_P.solve(img)
            for r in range(dim_L):
                act[r, j] = sol[r]
        L_actions.append(act)
    return dim_L, L_actions


def build_phi_block(j_simple, top_rep, M_actions, prims, basis_S, L_list):
    d = len(basis_S)
    dim_M = M_actions[0].rows
    e_j = prims[j_simple]
    L_ej = zeros(d, d)
    for a in range(d):
        if e_j[a] != 0:
            L_ej += e_j[a] * L_list[a]
    _, pivots_j = L_ej.rref()
    pivots_j = list(pivots_j)
    cols = [M_actions[b] * top_rep for b in pivots_j]
    if not cols:
        return zeros(dim_M, 0), 0
    return Matrix.hstack(*cols), len(pivots_j)


def resolve_abstract(M_actions, dim_M, prims, basis_S, L_list, rad_coord, max_steps):
    d = len(basis_S)
    k = len(prims)
    length = 0
    seen_dims = []
    for step in range(max_steps + 1):
        if dim_M == 0:
            return length
        seen_dims.append(dim_M)
        # Detect cyclic kernel: if we see the same dim_M three times after step 2,
        # it's almost certainly infinite.
        if len(seen_dims) > 4 and seen_dims[-1] == seen_dims[-2] == seen_dims[-3]:
            return "infinite"
        mults, dim_rad_M, rad_M_cs, top_reps = module_top_mults(
            M_actions, dim_M, prims, L_list, rad_coord)
        if sum(mults) == 0:
            return "infinite"
        top_reps_by_j = [[] for _ in range(k)]
        rad_M_mat = Matrix.hstack(*rad_M_cs) if rad_M_cs else None
        for j in range(k):
            e_j = prims[j]
            R_ej_M = zeros(dim_M, dim_M)
            for a in range(d):
                if e_j[a] != 0:
                    R_ej_M += e_j[a] * M_actions[a]
            cands = [R_ej_M * t for t in top_reps]
            cs = []
            cur = rad_M_mat
            for c in cands:
                if cur is None:
                    cur = c; cs.append(c)
                else:
                    t2 = Matrix.hstack(cur, c)
                    if t2.rank() > cur.rank():
                        cur = t2; cs.append(c)
                if len(cs) >= mults[j]:
                    break
            top_reps_by_j[j] = cs
        block_dims = []
        block_actions = []
        block_top_reps = []
        for j in range(k):
            dim_P_j, P_j_actions, _, _ = right_module_regular(prims[j], basis_S, L_list)
            for copy in range(mults[j]):
                block_dims.append(dim_P_j)
                block_actions.append(P_j_actions)
                block_top_reps.append((j, top_reps_by_j[j][copy]))
        dim_P = sum(block_dims)
        P_actions = []
        for a in range(d):
            M = zeros(dim_P, dim_P)
            off = 0
            for bd, bact in zip(block_dims, block_actions):
                for i in range(bd):
                    for jj in range(bd):
                        M[off + i, off + jj] = bact[a][i, jj]
                off += bd
            P_actions.append(M)
        phi = zeros(dim_M, dim_P)
        off = 0
        for (j_s, tr), bd in zip(block_top_reps, block_dims):
            block_phi, block_dim = build_phi_block(j_s, tr, M_actions, prims, basis_S, L_list)
            assert block_dim == bd, (block_dim, bd)
            for c in range(bd):
                phi[:, off + c] = block_phi[:, c]
            off += bd
        ker_cs = phi.nullspace()
        dim_ker = len(ker_cs)
        if dim_ker == 0:
            return length
        ker_mat = Matrix.hstack(*ker_cs)
        new_M_actions = []
        for a in range(d):
            img = P_actions[a] * ker_mat
            act = zeros(dim_ker, dim_ker)
            for c in range(dim_ker):
                sol = ker_mat.solve(img[:, c])
                act[:, c] = sol
            new_M_actions.append(act)
        M_actions = new_M_actions
        dim_M = dim_ker
        length += 1
        if length > max_steps:
            return "infinite"
    return "infinite"


# ---------------------------------------------------------------------
# Main per-block
# ---------------------------------------------------------------------
def process_block(mu, idxs, T_full_sympy, n, N):
    d_mu = len(idxs)
    print(f"\n  --- block mu = {mu}, d_mu = {d_mu} ---", flush=True)
    T_block = [restrict_sympy(T, idxs) for T in T_full_sympy]
    basis_A = build_subalgebra_sympy(T_block, d_mu)
    dA_mu = len(basis_A)
    print(f"    dim A_mu = {dA_mu}", flush=True)
    basis_S = commutant_basis_sympy(basis_A, d_mu)
    dS_mu = len(basis_S)
    print(f"    dim S_mu = {dS_mu}", flush=True)
    if dS_mu == 1:
        return {'mu': mu, 'd_mu': d_mu, 'dim_A': dA_mu, 'dim_S': dS_mu,
                'num_simples': 1, 'gl_dim': 0, 'cartan_det': 1,
                'cartan': [[1]], 'dim_rad': 0}
    # Ensure identity is first basis element.
    I_mu = eye(d_mu)
    found = False
    for i, M in enumerate(basis_S):
        if M == I_mu:
            if i != 0:
                basis_S[0], basis_S[i] = basis_S[i], basis_S[0]
            found = True
            break
    if not found:
        # Prepend I_mu and re-select basis
        I_flat = Matrix(d_mu * d_mu, 1, list(I_mu))
        all_flats = [I_flat] + [Matrix(d_mu * d_mu, 1, list(M)) for M in basis_S]
        all_mats = [I_mu] + basis_S
        stacked = Matrix.hstack(*all_flats)
        _, pivots = stacked.rref()
        basis_S = [all_mats[p] for p in pivots]
    L_list, R_list = mult_table_sympy(basis_S)
    rad_coord = jacobson_radical_sympy(L_list)
    dim_rad = len(rad_coord)
    print(f"    dim rad(S_mu) = {dim_rad}", flush=True)
    try:
        prims = primitive_idempotents_sympy(basis_S, L_list, R_list, rad_coord)
    except Exception as ex:
        print(f"    [ERR] primitive_idempotents: {ex}", flush=True)
        return {'mu': mu, 'd_mu': d_mu, 'dim_A': dA_mu, 'dim_S': dS_mu,
                'num_simples': None, 'gl_dim': 'ERR', 'cartan_det': None, 'dim_rad': dim_rad,
                'error': str(ex)}
    num_simples = len(prims)
    sum_e = zeros(len(basis_S), 1)
    for p in prims:
        sum_e += p
    one_c = zeros(len(basis_S), 1); one_c[0] = 1
    sum_ok = sp.simplify(sum_e - one_c) == zeros(len(basis_S), 1)
    print(f"    # primitive idempotents = {num_simples}, sum_to_1 = {sum_ok}", flush=True)
    C = cartan_matrix_sympy(prims, L_list, R_list)
    detC = C.det()
    print(f"    Cartan det = {detC}, C = {C.tolist()}", flush=True)

    max_steps = max(2 * dS_mu, 10)
    gl_dim = 0
    lens = []
    for i in range(num_simples):
        dim_L_i, L_i_actions = build_simple_module(i, prims, basis_S, L_list, rad_coord)
        length = resolve_abstract(L_i_actions, dim_L_i, prims, basis_S, L_list, rad_coord, max_steps)
        lens.append(length)
        if length == "infinite":
            gl_dim = "infinite"
        elif isinstance(gl_dim, int):
            gl_dim = max(gl_dim, length)
    print(f"    gl.dim(S_mu) = {gl_dim}, resolution lens: {lens}", flush=True)
    return {'mu': mu, 'd_mu': d_mu, 'dim_A': dA_mu, 'dim_S': dS_mu,
            'num_simples': num_simples, 'gl_dim': gl_dim, 'cartan_det': int(detC),
            'cartan': C.tolist(), 'dim_rad': dim_rad, 'resolution_lens': lens,
            'sum_to_1': bool(sum_ok)}


def run(n, N, do_full=True):
    t0 = time.time()
    print(f"\n{'='*70}\n  (n, N) = ({n}, {N})\n{'='*70}", flush=True)
    WORDS, widx = setup(n, N)
    d_V = len(WORDS)
    print(f"  dim V = {d_V}", flush=True)
    T_list_np = [T_matrix_np(n, N, i, widx) for i in range(1, N)]
    T_list_sympy = [T_matrix_sympy(n, N, i, widx) for i in range(1, N)]

    # Full dim A, S, B
    if do_full:
        print(f"  computing full dim A...", flush=True)
        basis_A = dim_A_np(T_list_np, d_V)
        dA = len(basis_A)
        print(f"  dim A = {dA}", flush=True)
        print(f"  computing dim S = dim comm(A)...", flush=True)
        dS = commutant_dim_np(basis_A, d_V)
        print(f"  dim S = {dS}", flush=True)
        print(f"  computing basis of S for dim B...", flush=True)
        basis_S = commutant_basis_np(basis_A, d_V)
        print(f"  computing dim B = dim comm(S)...", flush=True)
        dB = commutant_dim_np(basis_S, d_V)
        print(f"  dim B = {dB}", flush=True)
        DC = (dA == dB)
    else:
        dA, dS, dB = None, None, None
        DC = None

    # Per-weight-block for gl.dim
    blocks = weight_blocks(n, N, widx)
    block_results = []
    gl_dims = []
    for mu, idxs in blocks:
        res = process_block(mu, idxs, T_list_sympy, n, N)
        block_results.append(res)
        gl_dims.append(res.get('gl_dim', 'ERR'))
    if any(g == 'infinite' for g in gl_dims):
        total_gl = 'infinite'
    elif any(g == 'ERR' for g in gl_dims):
        total_gl = 'ERR'
    else:
        total_gl = max((g for g in gl_dims if isinstance(g, int)), default=0)
    elapsed = time.time() - t0
    print(f"\n  >>> (n, N) = ({n}, {N}): dim A = {dA}, dim S = {dS}, dim B = {dB}, DC = {DC}")
    print(f"      gl.dim(S) per-block max = {total_gl}")
    print(f"      elapsed = {elapsed:.1f}s")
    out = {'n': n, 'N': N, 'dim_V': d_V, 'dim_A': dA, 'dim_S': dS, 'dim_B': dB,
            'DC': DC, 'gl_dim_per_block_max': str(total_gl), 'block_results': block_results,
            'elapsed': elapsed}
    return out


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--target', type=str, default='all')
    parser.add_argument('--no_full', action='store_true')
    parser.add_argument('--out', type=str, default='/home/agent/projects/prove314/results.json')
    args = parser.parse_args()
    if args.target == 'all':
        targets = [(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (3, 6)]
    else:
        targets = []
        for pair in args.target.split('|'):
            n, N = pair.split(',')
            targets.append((int(n), int(N)))
    all_results = []
    for n, N in targets:
        try:
            r = run(n, N, do_full=not args.no_full)
            all_results.append(r)
        except Exception as e:
            import traceback
            traceback.print_exc()
            all_results.append({'n': n, 'N': N, 'error': str(e)})
    # Write results
    with open(args.out, 'w') as f:
        # Convert sympy ints (if any) to int for JSON
        def clean(o):
            if isinstance(o, dict):
                return {k: clean(v) for k, v in o.items()}
            if isinstance(o, list):
                return [clean(x) for x in o]
            if isinstance(o, tuple):
                return list(clean(x) for x in o)
            try:
                return int(o)
            except Exception:
                try:
                    return float(o)
                except Exception:
                    return str(o)
        try:
            json.dump([clean(r) for r in all_results], f, indent=2)
        except Exception as e:
            f.write(str(all_results))
    print(f"\n{'='*70}\n  FINAL TABLE\n{'='*70}")
    print(f"  {'(n,N)':<8} {'dim A':<8} {'dim S':<8} {'dim B':<8} {'DC':<6} {'gl.dim(S) max_mu':<20}")
    for r in all_results:
        if 'error' in r:
            print(f"  ({r['n']},{r['N']})   ERROR: {r['error']}")
        else:
            print(f"  ({r['n']},{r['N']})   {str(r['dim_A']):<8} {str(r['dim_S']):<8} {str(r['dim_B']):<8} "
                  f"{str(r['DC']):<6} {str(r['gl_dim_per_block_max']):<20}")
