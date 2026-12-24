#!/usr/bin/env python3
"""Verify the 21-spin bath permutation and ten swaps. Run with Python 3.11+.

All probabilities and comparisons for sorting are exact. Only the input
entropies and the displayed decimal approximations use rounded arithmetic.
"""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import combinations, product
from math import comb

N, M = 21, 10
DEN = 64 * 16**N  # uniform seed and 21 independent noisy transitions


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def mul(x, y):
    """Elements of F4 are two-bit polynomials modulo X^2 + X + 1."""
    z = (x if y & 1 else 0) ^ (x << 1 if y & 2 else 0)
    return z ^ 0b111 if z & 4 else z


def projective_lines():
    seeds = list(product(range(4), repeat=3))
    points = [v for v in seeds if next((x for x in v if x), 0) == 1]
    check(len(points) == N, "wrong number of rays")

    def column(v):
        a, b, c = v
        return [int((mul(a, x) ^ mul(b, y) ^ mul(c, z)) == 0)
                for x, y, z in seeds]

    columns = list(map(column, points))
    target = {(0, 0): 36, (0, 1): 12, (1, 0): 12, (1, 1): 4}
    for i, j in combinations(range(N), 2):
        check(Counter(zip(columns[i], columns[j])) == target, f"pair {i}, {j}")
    # Negative controls. A proportional column repeats the same bit.
    repeat = column(tuple(mul(2, x) for x in points[0]))
    check(Counter(zip(columns[0], repeat)) == {(0, 0): 48, (1, 1): 16},
          "repeated-ray test")
    # The first row is the zero seed. Deleting it biases every spin.
    check(all(sum(col[1:]) == 15 for col in columns), "zero-seed test")
    print("210 pairs passed. Repeated ray gives P(11)=1/4. Dropping s=0 gives P(1)=15/63.")

    words = Counter(sum(bit << i for i, bit in enumerate(row))
                    for row in zip(*columns))
    check(words.pop(2**N - 1) == 1, "zero seed must give all ones")
    check(len(words) == N and all(w.bit_count() == 5 and c == 3
                                  for w, c in words.items()), "line multiplicities")
    return tuple(words)


def entropy(a):
    """Group equal input probabilities. Each line carries three seeds."""
    def term(p):
        return -p * p.ln() / Decimal(2).ln() if p else Decimal(0)

    total = Decimal(0)
    for k in range(N + 1):
        count = {5: 21, N: 1}.get(k, 0)
        p = (1 - a) * 3**(N - k) / 4**N
        total += (comb(N, k) - count) * term(p)
        if count:
            total += count * term(p + a * (3 if k == 5 else 1) / 64)
    return total


def sorted_success(lines):
    # For a k-set W and a line L take j = |W intersect L|. The transition
    # numerators for 1->1, 1->0, 0->0, 0->1 are 13, 3, 15, 1 respectively.
    line = [[3 * 13**j * 3**(5-j) * 15**(16-k+j) if 0 <= k-j <= 16 else 0
             for j in range(6)] for k in range(N + 1)]
    zero_seed = [13**k * 3**(N-k) for k in range(N + 1)]
    # Count equal numerators so that ties at the last slot can be split.
    sectors = [Counter() for _ in range(N + 1)]
    for w in range(1 << N):
        k = w.bit_count()
        row = line[k]
        num = zero_seed[k] + sum(row[(w & mask).bit_count()] for mask in lines)
        sectors[k][num] += 1

    mass = hits = ranks = 0
    print(" k    rank    selected projective numerator")
    for k, counts in enumerate(sectors):
        check(counts.total() == comb(N, k), f"sector {k} size")
        mass += sum(x * c for x, c in counts.items())
        # This many output words have their first M bits zero.
        rank = left = comb(N - M, k)
        selected = 0
        for x in sorted(counts, reverse=True):
            take = min(left, counts[x])
            selected += take * x
            left -= take
        check(left == 0, f"sector {k} rank")
        ranks += rank
        hits += selected
        if rank:
            print(f"{k:2} {rank:7}    {selected}")
    check(mass == DEN and ranks == 2**(N-M), "normalization or total rank")
    return Fraction(hits, DEN)


def main():
    projective = sorted_success(projective_lines())
    # Thermal weights are constant within each sector. The same permutation
    # therefore maximizes bath-only success for each positive mixing weight.
    thermal = Fraction(3, 4)**M
    check(projective == Fraction(1209373842397849202043, 2361183241434822606848),
          "independent tensor contraction disagrees")
    with localcontext() as ctx:
        ctx.prec = 40
        floor = entropy(Decimal(0)) / 2
        print(f"Entropy floor = {floor:.12f} bits")
        for a in (Fraction(1, 2), Fraction(37, 50), Fraction(3, 4)):
            bits = entropy(Decimal(a.numerator) / a.denominator)
            check((bits >= floor) == (a != Fraction(3, 4)), f"entropy at {a}")
            if bits < floor:
                print(f"a={a}, S={bits:.12f} bits, rejected")
                continue
            p = a * projective + (1 - a) * thermal
            check(p > Fraction(1, 4), f"success at {a}")
            print(f"a={a}, S={bits:.12f} bits, success = {p} ~ {float(p):.15f}")


if __name__ == "__main__":
    main()
