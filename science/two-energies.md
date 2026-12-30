# Two bath energies improve perfect cooling

**For n divisible by four, the maximum exact reset size is 3n/4 − (1.681665725… + o(1)) √n/log₂ n. Restricting the bath to weight n/4 gives the larger coefficient 1.892941903….**

The n equal-gap bath qubits have exact Gibbs site marginals with excitation 1/4. Every half must be within trace distance 1/4 of product Gibbs. A single conserving unitary resets an independent m-qubit equal-gap input, including with a reference. For bath weight T define D = n−m−T. The all-excited input limits the sector rank to binom(n,D). Rank at most binom(n−m,D) suffices to place the support in a common empty m-site block. On the √n/log₂ n scale these capacities have the same leading logarithm. A random half has a narrower count law than Gibbs. Above the sector cutoff most Schmidt directions are missing. A tangent bound on the usable Gaussian mass is attained by mixing two deficits, one bounded and one on that scale, then averaging cyclic translations to fix all site means. A coefficient of 1.4 fails even with mixtures. The preparation cost is unrestricted.

## How to check the transfer

Take an all-excited input to get the necessary sector rank. Then embed every bath sector into the same empty sites and check that the swap works on one half of an entangled state.

Number conservation turns the rank budget into empty sites that can be swapped with the input. The missing Schmidt directions impose a count-dependent limit on overlap with product Gibbs. The [full proof in Thermal-Marginal-Rank](https://github.com/GoGoKo699/Thermal-Marginal-Rank/blob/main/science/two-energies.md) gives the joint argument.

[Learning guide](../learning/README.md) · [Overview](../README.md)
