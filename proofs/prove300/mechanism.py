"""PROVE 300 mechanism verification: a_{n,2} * 1_{mu_n} = -pibar_w on V^{⊗N}.

Verifies the three sub-claims of the proof:
(A) bar-stripped factors(n,2) is a reduced word for shuffle-long w.
(B) The I-branch (pi_n -> 1) vanishes on every mu_n-word, via pigeonhole.
(C) pibar_w vanishes on every non-mu_n-word, via two-step argument:
    - position n+1 (0-indexed) is preserved under pi_{tau'} where
      tau' = w * w0^{(3..n+1)}, forcing b = n.
    - after run 1 of tau', 0-indexed position n-1 has value in {n-1, n};
      first operator of run 2 (pibar_n) kills unless a = n.

Also sanity-checks the main identity on full V^{⊗N} at (n,N) in {(2,4),(3,5),(4,6)}.
"""
import sys, itertools, time
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import apply, factors, act, w0word


def verify_main_identity(n, N_max_full=None):
    """Full-space check of a_{n,2}*1_{mu_n} = -pibar_w on V^{⊗N}."""
    N = n + 2
    if N_max_full is not None and n**N > N_max_full:
        print(f'  n={n}: full V^{N} too large (n^N = {n**N}), skipping')
        return None

    # Shuffle-long w (0-indexed one-line): (n-1, n, n+1, n-2, ..., 0).
    w_perm = tuple(list(range(n-1, n+2)) + list(range(n-2, -1, -1)))

    # Reduced word for w via bubble sort.
    cur = list(w_perm)
    red_word = []
    while True:
        done = True
        for k in range(N - 1):
            if cur[k] > cur[k + 1]:
                cur[k], cur[k + 1] = cur[k + 1], cur[k]
                red_word.append(k + 1)
                done = False
                break
        if done:
            break
    red_word_w = list(reversed(red_word))
    pibarw = [(i, 1) for i in red_word_w]

    fs_a, _ = factors(n, 2)
    mu_n = tuple(1 if c < n else 3 for c in range(1, n + 1))
    wt = lambda w: tuple(w.count(c) for c in range(1, n + 1))
    V = list(itertools.product(range(1, n + 1), repeat=N))

    t0 = time.time()
    bad = 0
    for v in V:
        if wt(v) == mu_n:
            Tv = apply({v: 1}, fs_a)
        else:
            Tv = {}
        Rv = apply({v: 1}, pibarw)
        s = dict(Rv)
        for tgt, c in Tv.items():
            s[tgt] = s.get(tgt, 0) + c
        s = {k: c for k, c in s.items() if c}
        if s:
            bad += 1
    print(f'  (n,N)=({n},{N}): a*1_mu + pibar_w = 0? bad={bad}/{len(V)} [{time.time()-t0:.2f}s]')
    return bad


def verify_claimA_reduced(n):
    """(A) bar-stripped factors(n, 2) is a reduced word for w."""
    N = n + 2
    w_perm = tuple(list(range(n-1, n+2)) + list(range(n-2, -1, -1)))
    fs_a, _ = factors(n, 2)
    bar_stripped = [g for g, _ in fs_a]
    # Apply bar-stripped sequence as adjacent transpositions to identity.
    cur = list(range(N))
    for i in bar_stripped:
        cur[i - 1], cur[i] = cur[i], cur[i - 1]
    length_matches = len(bar_stripped) == sum(
        1 for i in range(N) for j in range(i + 1, N) if w_perm[i] > w_perm[j]
    )
    produces_w = tuple(cur) == w_perm
    print(f'  (n,N)=({n},{N}): bar-stripped = {bar_stripped}, produces w={produces_w}, length match={length_matches}')
    return produces_w and length_matches


def verify_claimB_I_vanishes(n):
    """(B) I-branch vanishes on every mu_n-word."""
    N = n + 2
    fs_a, _ = factors(n, 2)
    # I-branch: strip the (n, 0) factor (don't include pi_n).
    I_seq = [(i, 1) for (i, b) in fs_a if not (i == n and b == 0)]
    mu_n = tuple(1 if c < n else 3 for c in range(1, n + 1))
    wt = lambda w: tuple(w.count(c) for c in range(1, n + 1))
    V = list(itertools.product(range(1, n + 1), repeat=N))
    mu_words = [v for v in V if wt(v) == mu_n]
    nonzero = sum(1 for v in mu_words if apply({v: 1}, I_seq))
    print(f'  (n,N)=({n},{N}): I-branch nonzero on {nonzero}/{len(mu_words)} mu_n-words')
    return nonzero == 0


def verify_claimC_pibarw_kills_nonmu(n, N_max_full=None):
    """(C) pibar_w vanishes on every non-mu_n-word."""
    N = n + 2
    if N_max_full is not None and n**N > N_max_full:
        print(f'  (n,N)=({n},{N}): full V^{N} too large, skipping')
        return None
    w_perm = tuple(list(range(n-1, n+2)) + list(range(n-2, -1, -1)))
    cur = list(w_perm)
    red_word = []
    while True:
        done = True
        for k in range(N - 1):
            if cur[k] > cur[k + 1]:
                cur[k], cur[k + 1] = cur[k + 1], cur[k]
                red_word.append(k + 1)
                done = False
                break
        if done:
            break
    red_word_w = list(reversed(red_word))
    pibarw = [(i, 1) for i in red_word_w]
    mu_n = tuple(1 if c < n else 3 for c in range(1, n + 1))
    wt = lambda w: tuple(w.count(c) for c in range(1, n + 1))
    V = list(itertools.product(range(1, n + 1), repeat=N))
    bad = sum(1 for v in V if wt(v) != mu_n and apply({v: 1}, pibarw))
    nonmu_count = sum(1 for v in V if wt(v) != mu_n)
    print(f'  (n,N)=({n},{N}): pibar_w nonzero on {bad}/{nonmu_count} non-mu_n-words')
    return bad == 0


def verify_step5_structural(n):
    """(C) step 5 structural check: pi_tau' applied to v=(1,...,n,a,b) with a < n is 0."""
    N = n + 2
    # tau' reduced word: [n-1, n-2, ..., 1, n, n-1, ..., 2]
    tau_word = list(range(n - 1, 0, -1)) + list(range(n, 1, -1))
    seq = [(i, 1) for i in tau_word]
    all_ok = True
    for a in range(1, n):
        for b in range(1, n + 1):
            v = tuple(list(range(1, n + 1)) + [a, b])
            r = apply({v: 1}, seq)
            if r:
                all_ok = False
                print(f'  FAIL: n={n}, v={v}, pi_tau\'(v) nonzero!')
                break
        if not all_ok:
            break
    print(f'  (n={n}): for all a<n, b in [1,n]: pi_tau\'(1,..,n,a,b) = 0? {all_ok}')
    return all_ok


def verify_step3_position_preservation(n):
    """(C) step 3: pi_tau' preserves 0-indexed position n+1 (= 1-indexed position n+2 = letter b)."""
    N = n + 2
    tau_word = list(range(n - 1, 0, -1)) + list(range(n, 1, -1))
    seq = [(i, 1) for i in tau_word]
    all_ok = True
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            v = tuple(list(range(1, n + 1)) + [a, b])
            r = apply({v: 1}, seq)
            for u in r:
                if u[-1] != b:  # 1-indexed position n+2 = last position
                    all_ok = False
                    print(f'  FAIL: v={v}, u={u}, last letter != b={b}')
                    break
    print(f'  (n={n}): pi_tau\' preserves last position (letter b)? {all_ok}')
    return all_ok


if __name__ == '__main__':
    print('=== (A) bar-stripped factors(n,2) is a reduced word for w ===')
    for n in range(2, 8):
        verify_claimA_reduced(n)

    print('\n=== (B) I-branch vanishes on mu_n-words ===')
    for n in range(2, 6):
        verify_claimB_I_vanishes(n)

    print('\n=== (C) pibar_w vanishes on non-mu_n-words (full V^{⊗N}) ===')
    for n in range(2, 5):
        verify_claimC_pibarw_kills_nonmu(n, N_max_full=5000)

    print('\n=== (C) step 3: pi_tau\' preserves last position ===')
    for n in range(2, 8):
        verify_step3_position_preservation(n)

    print('\n=== (C) step 5 structural: pi_tau\' kills (1,...,n,a,b) when a<n ===')
    for n in range(2, 8):
        verify_step5_structural(n)

    print('\n=== Main identity: a_{n,2}*1_{mu_n} = -pibar_w on full V^{⊗N} ===')
    for n in range(2, 5):
        verify_main_identity(n, N_max_full=5000)
