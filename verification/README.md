# Verification

From the repository root, run the checks with Python 3.11 or newer. Both scripts use the standard library.

```bash
python3 verification/check_cooling.py
python3 verification/check_reversible_work.py
```

- Exact rational probabilities check the hot and cold natural-orbital spectrum against independent sorting in every joint number sector for baths of two through seven modes. The cases include positive and inverted bath occupations and both endpoints of the feasible reset range.
- Exhaustive sector-count enumeration for baths of two through five modes checks the partition bound at interior reset points across bath occupations on both sides of infinite temperature. For nonnegative temperatures it also checks the bound for Gibbs-input cooling.
- Two-mode sorting checks the separable floor across bath occupations and the Gibbs-input cooling formula at nonnegative temperatures. Exact probabilities verify the phase-average separable witness, the diagonal Gibbs-input witness, and the coherent vacuum witness.
- Small-bath rank enumeration checks the finite multi-target generating-function bound. The constructive spectra are checked against the joint target-vacuum dimension in every charge sector, including baths at the feasibility endpoint.
- The population-inverted witness is checked with exact rational occupation and an integer comparison certifying the strict entropy gain.

The work checker verifies exact rational occupations, conditional PPT, and sector spectra. It checks the action on all four target matrix units and uses high-precision arithmetic for the Gibbs-input work and entropy bounds. The sector-factorization and all-PPT inventory bounds follow from the [work proof](../science/reversible-work.md).

The finite tests provide independent arithmetic and sector-sorting checks. The [frontier proof](../science/frontier.md) and the [extension proofs](../science/witnesses-and-extensions.md) establish the statements outside the tested sizes and parameters.
