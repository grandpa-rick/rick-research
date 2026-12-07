"""Inspect the state right before the kill in the standard reduced word."""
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


def is_descent(w, i_1indexed):
    return w[i_1indexed - 1] >= w[i_1indexed]


def inspect(v_mu, n, m, print_terms=True):
    fs = fs_I2(n, m)
    vec = {v_mu: 1}
    for idx, (i, b) in enumerate(fs):
        vec = act(vec, i, b)
        if not vec:
            print(f"  Killed at step {idx+1} (s_{i})")
            return
        if idx + 1 < len(fs):
            next_gen = fs[idx+1][0]
            if all(is_descent(w, next_gen) for w in vec):
                print(f"  Pre-kill state at step {idx+1} (just applied s_{i}, next s_{next_gen})")
                print(f"  |supp|={len(vec)}, all terms descend at position {next_gen}")
                if print_terms:
                    # Group terms by their "position (next_gen, next_gen+1)" values
                    from collections import defaultdict
                    by_pair = defaultdict(list)
                    for w, c in vec.items():
                        pair = (w[next_gen-1], w[next_gen])
                        by_pair[pair].append((w, c))
                    print(f"  Grouped by (pos {next_gen}, pos {next_gen+1}) values:")
                    for pair, terms in sorted(by_pair.items()):
                        print(f"    ({pair[0]},{pair[1]}): {len(terms)} terms")
                    # Print first few terms
                    print("  First 10 terms:")
                    for w, c in list(vec.items())[:10]:
                        print(f"    c={c:+d}, w={w}")
                return


def main():
    cases = [
        (4, 3, (1,2,3,4,2,3,4), "CaseA l_1=2"),
        (5, 3, (1,2,3,4,5,3,4,5), "CaseA l_1=3"),
        (5, 3, (1,2,3,4,5,2,3,5), "CaseB l_1=2 j=4"),
        (5, 3, (1,2,3,4,5,2,3,4), "CaseB l_1=2 j=5"),
        (5, 4, (1,2,3,4,5,2,3,4,5), "CaseA l_1=2"),
    ]
    for (n, m, v_mu, label) in cases:
        print(f"=== (n,m)=({n},{m}) {label}, v_mu={v_mu} ===")
        inspect(v_mu, n, m)
        print()


if __name__ == "__main__":
    main()
