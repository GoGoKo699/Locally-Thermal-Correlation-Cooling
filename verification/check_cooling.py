#!/usr/bin/env python3
"""Finite checks for the locally thermal correlation cooling theorems."""

from fractions import Fraction
from itertools import product
from math import comb, exp, log, prod, sqrt
import unittest


def binomial(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def entropy(probabilities):
    return -sum(p * log(p) for p in probabilities if p > 0)


def binary_entropy(p):
    return entropy((p, 1 - p))


def sorted_occupation(sectors, q):
    """Place the smallest joint eigenvalues where the target is occupied."""
    total = 0
    for filled_sector, filled_bath in enumerate(sectors, start=1):
        empty_bath = sectors[filled_sector] if filled_sector < len(sectors) else []
        weights = sorted([(1 - q) * p for p in empty_bath] + [q * p for p in filled_bath])
        total += sum(weights[:len(filled_bath)])
    return total


def orbital_spectrum(occupations):
    """List the independent-orbital weights grouped by bath particle number."""
    sectors = [[] for _ in range(len(occupations) + 1)]
    for bits in product((0, 1), repeat=len(occupations)):
        weight = prod(p if occupied else 1 - p for p, occupied in zip(occupations, bits))
        sectors[sum(bits)].append(weight)
    return sectors


def assignment_partition(m, e, z, u, v):
    """Compute the greatest exponential weight for the given empty-branch counts."""
    partition = 0.0
    for k, size in enumerate(comb(m, k) for k in range(m + 1)):
        f = size - e[k + 1]
        both = min(e[k], f)
        empty_only = e[k] - both
        filled_only = f - both
        neither = size - empty_only - filled_only - both
        partition += z**k * (neither + empty_only * u + filled_only * v + both * u * v)
    return partition


class CoolingChecks(unittest.TestCase):
    def test_quadratic_spectrum_and_sorted_output(self):
        bath_occupations = (Fraction(1, 5), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10))
        for m, q, scale in product(range(2, 8), bath_occupations,
                                   (Fraction(0), Fraction(1, 3), Fraction(1))):
            with self.subTest(m=m, q=q, scale=scale):
                floor = max(0, m * q - (m - 1))
                x = floor + scale * (q - floor)
                y = (m * q - x) / (m - 1)
                sectors = orbital_spectrum([x] + [y] * (m - 1))
                self.assertEqual(sum(sum(k * p for p in weights)
                                     for k, weights in enumerate(sectors)), m * q)
                self.assertEqual(sorted_occupation(sectors, y), x)
                if q <= Fraction(1, 2):
                    self.assertEqual(sorted_occupation(sectors, q), x)
                self.assertAlmostEqual(entropy(p for weights in sectors for p in weights),
                                       binary_entropy(x) + (m - 1) * binary_entropy(y))

    def test_partition_bound_over_sector_counts(self):
        for m in range(2, 6):
            count_ranges = [range(1 + min(comb(m, k), comb(m, k - 1)))
                            for k in range(1, m + 1)]
            profiles = [(0, *counts, 0) for counts in product(*count_ranges)]
            for q, scale in product((0.2, 1 / 3, 0.5, 0.7, 0.9), (1 / 6, 1 / 2, 5 / 6)):
                floor = max(0, m * q - (m - 1))
                x = floor + scale * (q - floor)
                y = (m * q - x) / (m - 1)
                probes = (q, y) if q <= 0.5 else (y,)
                for probe in probes:
                    with self.subTest(m=m, q=q, scale=scale, probe=probe):
                        z = y / (1 - y)
                        beta = log(z / (x / (1 - x)))
                        u = exp(-(1 - probe) * beta)
                        v = exp(-probe * beta)
                        expected = (1 + z)**(m - 1) * (1 + z * exp(-beta))
                        maximum = max(assignment_partition(m, e, z, u, v) for e in profiles)
                        self.assertAlmostEqual(maximum / expected, 1.0, places=13)

    def test_separable_floor_and_exact_two_mode_witnesses(self):
        for q_int in range(1, 40):
            q = q_int / 40
            r_floor = max(0, 2 * q - 1)
            for r_int, z_int in product(range(41), range(6)):
                r = r_floor + (q - r_floor) * r_int / 40
                a, b = 1 - 2 * q + r, q - r
                z = min(b, sqrt(a * r)) * z_int / 5
                with self.subTest(q=q, r=r, z=z):
                    sectors = [[a], [b + z, b - z], [r]]
                    sorted_excited = sorted_occupation(sectors, 1)
                    self.assertAlmostEqual(sorted_excited, q - z, places=14)
                    self.assertGreaterEqual(sorted_excited + 1e-14, q * q)
                    if q <= 0.5:
                        sorted_x = sorted_occupation(sectors, q)
                        stated_x = (q - z - max(q * q - r - (1 - q) * z, 0)
                                    - max(r - q * q - q * z, 0))
                        self.assertAlmostEqual(sorted_x, stated_x, places=14)
                        self.assertGreaterEqual(sorted_x + 1e-14, q * q)
            p = Fraction(q_int, 40)
            phase_average = [[(1 - p)**2], [2 * p * (1 - p), 0], [p**2]]
            self.assertEqual(sorted_occupation(phase_average, 1), p**2)
            if p <= Fraction(1, 2):
                self.assertEqual(sorted_occupation([[1 - p], [0, 0], [p]], p), p * p)
                self.assertEqual(sorted_occupation([[1 - 2 * p], [2 * p, 0], [0]], p), 0)

    def test_perfect_rank_condition_and_attainment(self):
        trials = ((2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (5, 1), (5, 3))
        for m, t in trials:
            rank_ranges = [range(1 + comb(m, j)) for j in range(m - t + 1)]
            feasible = []
            for ranks in product(*rank_ranges):
                sector_ranks = [sum(binomial(t, k - j) * r for j, r in enumerate(ranks))
                                for k in range(m + 1)]
                if all(r <= comb(m, k) for k, r in enumerate(sector_ranks)):
                    feasible.append(ranks)
            with self.subTest(m=m, t=t):
                for z in (Fraction(1, 3), Fraction(1), Fraction(5, 2)):
                    self.assertEqual(max(sum(r * z**j for j, r in enumerate(ranks))
                                         for ranks in feasible), (1 + z)**(m - t))
                for y in (Fraction(1, 4), Fraction(3, 4), Fraction(1)):
                    q = (m - t) * y / m
                    sectors = orbital_spectrum([0] * t + [y] * (m - t))
                    target_sectors = orbital_spectrum([q] * t)
                    for k in range(m + t + 1):
                        weights = [p * a for j, sector in enumerate(sectors)
                                   if 0 <= k - j <= t for p in sector
                                   for a in target_sectors[k - j]]
                        weights.sort(reverse=True)
                        self.assertEqual(sum(weights[binomial(m, k):]), 0)
                    self.assertAlmostEqual(entropy(p for sector in sectors for p in sector),
                                           (m - t) * binary_entropy(y))

    def test_inverted_temperature_witness(self):
        q, x = Fraction(3, 4), Fraction(3, 5)
        interacting_weights = (13, 103, 371, 513)
        a, b, c, d = (Fraction(p, 1000) for p in interacting_weights)
        self.assertEqual(a + b + c + d, 1)
        self.assertEqual(b + c + 2 * d, 2 * q)
        x_empty, x_filled = d, a + b + d
        self.assertEqual(x_empty, Fraction(513, 1000))
        self.assertEqual(x_filled, Fraction(629, 1000))
        self.assertEqual((1 - q) * x_empty + q * x_filled, x)
        self.assertEqual(sorted_occupation([[a], [b, c], [d]], q), x)
        quadratic = orbital_spectrum((x, 2 * q - x))
        quadratic_weights = sorted(p * 1000 for sector in quadratic for p in sector)
        self.assertEqual(quadratic_weights, [40, 60, 360, 540])
        self.assertGreater(prod(int(p)**int(p) for p in quadratic_weights),
                           prod(p**p for p in interacting_weights))


if __name__ == "__main__":
    unittest.main(verbosity=2)
