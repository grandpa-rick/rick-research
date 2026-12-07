"""Inspect the state after applying various prefix of I_2's reduced word to v_mu."""
import sys
sys.path.insert(0, '/home/agent/projects/proofs/scope297')
from common import act, w0word

def fs_I2(n, m):
    xw = []
    for j in range(m):
        xw += list(range(n-1+j, m+j-1, -1))
    return ([(i, 1) for i in w0word(1, n-1)]
          + [(n, 1)]
          + [(i, 1) for i in w0word(n+1, n+m-1)]
          + [(i, 1) for i in xw])


def apply_up_to(v_mu, fs, upto):
    vec = {v_mu: 1}
    for idx in range(upto):
        vec = act(vec, fs[idx][0], fs[idx][1])
        if not vec:
            return vec
    return vec


def all_common_repeat_ranges(vec):
    N = len(next(iter(vec)))
    good = []
    for a in range(1, N+1):
        for b in range(a+1, N+1):
            ok = all(len(set(w[a-1:b])) < b - a + 1 for w in vec)
            if ok:
                good.append((a, b, b-a+1))
    return good


def main():
    for (n, m, v_mu) in [
        (4, 3, (1,2,3,4,2,3,4)),
        (5, 3, (1,2,3,4,5,3,4,5)),
        (5, 4, (1,2,3,4,5,2,3,4,5)),
    ]:
        fs = fs_I2(n, m)
        lenP = len(w0word(1, n-1))
        print(f"=== (n,m)=({n},{m}), v_mu={v_mu}, |P|={lenP}, |u|={len(fs)} ===")
        # After P only
        vec = apply_up_to(v_mu, fs, lenP)
        print(f"After pibar_P (step {lenP}): |supp|={len(vec)}")
        good = all_common_repeat_ranges(vec)
        print(f"  Common repeated-letter ranges (1-indexed [a,b]):")
        for (a, b, L) in sorted(good, key=lambda x: (x[2], x[0])):
            print(f"    [{a}, {b}] length {L}")
        # Sample basis vectors to show structure
        print("  Sample terms (up to 4):")
        for w, c in list(vec.items())[:4]:
            print(f"    c={c:+d}, w={w}")
        print()

        # After P and s_n
        vec = apply_up_to(v_mu, fs, lenP + 1)
        print(f"After pibar_P * pibar_n (step {lenP+1}): |supp|={len(vec)}")
        good = all_common_repeat_ranges(vec)
        print(f"  Common repeated-letter ranges:")
        for (a, b, L) in sorted(good, key=lambda x: (x[2], x[0])):
            print(f"    [{a}, {b}] length {L}")
        print("  Sample terms (up to 4):")
        for w, c in list(vec.items())[:4]:
            print(f"    c={c:+d}, w={w}")
        print()


if __name__ == "__main__":
    main()
