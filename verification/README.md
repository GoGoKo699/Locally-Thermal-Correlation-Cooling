# Verification

From the repository root, run the checks with Python 3.11 or newer. All four scripts use the standard library. Run them with assertions enabled.

```bash
python3 verification/check_register.py
python3 verification/check_cooling.py
python3 verification/check_reversible_work.py
python3 verification/check_storage.py
```

The register checker compares 560 finite cases through seven bath sites with independent vacuum rank sorting on a Gibbs test. It includes inverted populations, the feasibility floor and zero-cost endpoints. It also tests the conditional entropy and variance bounds on 221 seeded random sector permutations, using diagonal-input success probabilities. These stress tests do not certify diamond error for the sampled permutations. Direct enumeration of 16 mixtures checks the mean, variance, vacuum probability, entropy sandwich and the variance of log eigenvalues for each Gaussian component. The final line gives the [three limiting costs](../science/fluctuations.md) in nats per bath site, rounded to six decimals. In order, the three baths are unrestricted, concentrated and Gaussian.

```text
560 finite frontiers, 221 sector permutation tests
16 mixtures and their Gaussian components
Costs (nats/site): 0.178147, 0.205769, 0.274358
```

The [joint reset proof](../science/joint-reset.md) establishes the all-input guarantee. The fluctuation proof establishes the limiting converse and matching supply. The cooling and reversible work scripts should report five and three passing tests respectively.

- Exact rational probabilities check the hot and cold natural-orbital spectrum against independent sorting in every joint number sector for baths of two through seven modes. The cases include positive and inverted bath occupations and both endpoints of the feasible reset range.
- Exhaustive sector-count enumeration for baths of two through five modes checks the partition bound at interior reset points across bath occupations on both sides of infinite temperature. For nonnegative temperatures it also checks the bound for Gibbs-input cooling.
- Two-mode sorting checks the separable floor across bath occupations and the Gibbs-input cooling formula at nonnegative temperatures. Exact probabilities verify the phase-average separable witness, the diagonal Gibbs-input witness, and the coherent vacuum witness.
- Small-bath rank enumeration checks the finite multi-target generating-function bound. The constructive spectra are checked against the joint target-vacuum dimension in every charge sector, including baths at the feasibility endpoint.
- The population-inverted witness is checked with exact rational occupation and an integer comparison certifying the strict entropy gain.

The work checker verifies exact rational occupations, conditional PPT, and sector spectra. It checks the action on all four target matrix units and uses high-precision arithmetic for the Gibbs-input work and entropy bounds. The sector-factorization and all-PPT inventory bounds follow from the [work proof](../science/reversible-work.md).

The finite tests provide independent arithmetic and sector-sorting checks. The [frontier proof](../science/frontier.md) and the [extension proofs](../science/witnesses-and-extensions.md) establish the statements outside the tested sizes and parameters.

## Joint reset after storage

[The storage verifier](check_storage.py) evaluates all 2,097,152 bath strings. It uses exact integer weights within each excitation sector and 40-digit decimal arithmetic for the input entropy. All 210 pair distributions are checked. Omitting the zero seed or repeating a ray fails the local test. A projective mixing weight of 3/4 fails the entropy test, even though the retention probability is 3/4 throughout.

The equal mixture gives joint vacuum probability **0.284251629869363**. Increasing the projective weight to 37/50 gives **0.393661925146111**. The [proof](../science/noisy-reset.md) relates those attainable probabilities to the full replacement channel and establishes the asymptotic optimum.
