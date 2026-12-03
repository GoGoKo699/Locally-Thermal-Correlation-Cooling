"""Verify the three-mode reset at the minimum reversible recovery work."""

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import product
import unittest


Q = F(9, 20)
ERROR = F(3, 200)
AB_OCCUPATIONS = {"00": 0, "+": 1, "-": 1, "11": 2}
PAIRS = (
    (("00", 0), ("-", 0)),
    (("00", 1), ("-", 1)),
    (("+", 0), ("+", 1)),
    (("11", 0), ("11", 1)),
)


def pair_masses():
    d = F(19, 50)
    c = (2 * Q - ERROR - (2 - ERROR) * d) / (1 - ERROR)
    b = Q - ERROR * (c + d)
    return 1 - b - c - d, b, c, d


def decimal(value):
    return Decimal(value.numerator) / Decimal(value.denominator)


def entropy(weights):
    return -sum(value * value.ln() for value in weights if value > 0)


def binary_entropy(value):
    return entropy((value, 1 - value))


def occupation(label):
    ab, c = label
    return AB_OCCUPATIONS[ab] + c


class ReversibleWorkTest(unittest.TestCase):
    def test_separable_bath_marginals_and_sector_spectra(self):
        masses = pair_masses()
        self.assertEqual(sum(masses), 1)
        self.assertTrue(all(mass > 0 for mass in masses))
        weights = {
            label: mass * member_weight
            for pair, mass in zip(PAIRS, masses)
            for label, member_weight in zip(pair, (1 - ERROR, ERROR))
        }
        self.assertEqual(sum(c * mass for (_, c), mass in weights.items()), Q)
        self.assertEqual(
            sum(AB_OCCUPATIONS[ab] * mass for (ab, _), mass in weights.items()),
            2 * Q,
        )
        for c_label in (0, 1):
            vacuum, plus, minus, full = (
                weights[ab, c_label] for ab in ("00", "+", "-", "11")
            )
            self.assertLess((plus - minus) ** 2, 4 * vacuum * full)

        input_sectors = [Counter() for _ in range(5)]
        for label, bath_weight in weights.items():
            for target, target_weight in enumerate((1 - Q, Q)):
                input_sectors[occupation(label) + target][bath_weight * target_weight] += 1
        output_sectors = [Counter() for _ in range(5)]
        for pair, mass in enumerate(masses):
            for target, retained in product(range(2), repeat=2):
                sector = pair.bit_count() + target + retained
                output_weight = mass * (ERROR if target else 1 - ERROR)
                output_weight *= Q if retained else 1 - Q
                output_sectors[sector][output_weight] += 1
        self.assertEqual(input_sectors, output_sectors)

    def test_complete_replacement_and_gibbs_output(self):
        masses = pair_masses()
        output_labels = {}
        weights = {}
        for label, (pair, mass) in enumerate(zip(PAIRS, masses)):
            for member, bath_label in enumerate(pair):
                self.assertEqual(occupation(bath_label), label.bit_count() + member)
                weights[bath_label] = mass * (ERROR if member else 1 - ERROR)
                for target in (0, 1):
                    output_labels[target, bath_label] = (member, target, label)
        self.assertEqual(len(set(output_labels.values())), 16)

        for row, col in product(range(2), repeat=2):
            actual = Counter()
            for label, weight in weights.items():
                output_row = output_labels[row, label]
                output_col = output_labels[col, label]
                actual[output_row, output_col] += weight
            expected = Counter({
                ((member, row, pair), (member, col, pair)): mass * probability
                for pair, mass in enumerate(masses)
                for member, probability in enumerate((1 - ERROR, ERROR))
            })
            self.assertEqual(actual, expected)

        with localcontext() as context:
            context.prec = 40
            q, e = decimal(Q), decimal(ERROR)
            beta_gap = ((1 - q) / q).ln()
            work_from_bath = (
                beta_gap * (e - q) + binary_entropy(q) - binary_entropy(e)
            )
            exact_bound = e * (e / q).ln() + (1 - e) * ((1 - e) / (1 - q)).ln()
            self.assertLess(abs(work_from_bath - exact_bound), Decimal("1e-38"))
            self.assertLess(abs(exact_bound - Decimal("0.5229645518")), Decimal("1e-10"))

    def test_lower_and_upper_inventory(self):
        # The ratios come from the principal-minor bounds on the doubleton block.
        q, e = Q, ERROR
        p2_min = 3 * q - 1 - 2 * e
        largest_diagonal = p2_min / 3
        for ratio in (F(15, 2), F(63, 25), F(2)):
            self.assertGreater(largest_diagonal, e)
            coefficient = 2 * (q - largest_diagonal) / (largest_diagonal - e)
            self.assertLessEqual(max(F(2), coefficient), ratio)
            largest_diagonal = p2_min - ratio * e
        nu_min = p2_min - e
        ppt_leakage_ratio = 2 * (q - largest_diagonal) / (nu_min - 2 * e)
        self.assertEqual(ppt_leakage_ratio, F(64, 55))
        self.assertGreater(q - 3 * e, e)

        n = 3 * q - e
        d_max = q / (1 - e * (1 + ppt_leakage_ratio))
        b_min = (q - e * (n + (ppt_leakage_ratio - 1) * d_max)) / (1 - e)
        self.assertGreater(b_min, n / 2 * (1 - n / 2))
        with localcontext() as context:
            context.prec = 40
            d_q, d_e, d_n, b = map(decimal, (q, e, n, b_min))
            gap = d_n - b
            coefficient = 4 * gap + 1 - d_n
            d = (coefficient - (coefficient ** 2 - 12 * gap ** 2).sqrt()) / 6
            a = 1 - d_n + d
            c = gap - 2 * d
            self.assertTrue(all(weight > 0 for weight in (a, b, c, d)))
            self.assertLess(abs(c ** 2 - a * d), Decimal("1e-38"))
            base = 3 * binary_entropy(d_q) - binary_entropy(d_e)
            lower = base - entropy((a, b, c, d))
            upper = base - entropy(tuple(map(decimal, pair_masses())))
            unrestricted = base - 2 * binary_entropy(d_n / 2)
            self.assertGreater(lower, Decimal("0.842200"))
            self.assertLess(upper, Decimal("0.850492"))
            self.assertLess(unrestricted, lower)
            self.assertLess(upper - lower, Decimal("0.008291"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
