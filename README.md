# Locally Thermal Correlation Cooling

**How much correlation does a bath need to erase a quantum register if each bath site looks thermal?** One energy-conserving unitary must reset the entire register, even when its input is entangled with a reference. The exact answer depends on how errors can occur together.

One optimal bath hides a block of orbitals that is jointly empty with the required success probability. A fixed mode rotation exposes the block and an exchange transfers it to the targets. The [finite-register theorem](science/joint-reset.md) gives the minimum initial total correlation for every joint error tolerance, allowing arbitrary conserving interactions.

## What survives noisy storage?

Suppose every pair of bath spins is a thermal product at excitation probability $`1/4`$. Allow half the full thermal entropy as initial total correlation. Each site independently keeps its state with probability $`r`$ and returns to thermal equilibrium otherwise. For $`\lfloor\log_{4/3}n\rfloor`$ targets and $`n`$ bath spins, the [optimal joint reset](science/noisy-reset.md) satisfies

```math
\sqrt n\,r-2\sqrt{\ln n}\to x
\quad\Longrightarrow\quad
1-\epsilon_n^*\to\Phi(x)/2.
```

Here $`\epsilon_n^*`$ is the least half-diamond error and $`\Phi`$ is the standard normal CDF. At the center, **one quarter** is optimal in the limit. [Locally Thermal Memory](https://github.com/GoGoKo699/Locally-Thermal-Memory) bounds how often any quantum bath can trigger a rare thermal event. Here the Gibbs target input forces just such an event. A fixed permutation within each bath excitation sector and a block exchange attain the bound without flags.

## The role of energy fluctuations

Consider equal gaps, 30% excitation at every bath site, one target per two bath sites and 25% allowed half-diamond error to joint vacuum replacement. As the bath grows, the minimum cost per bath site depends on the supplied state.

| Bath supply | Nats per site |
|---|---:|
| Any correlations compatible with the marginals | 0.178147 |
| Total excitation has standard deviation sublinear in bath size | 0.205769 |
| Number-conserving fermionic Gaussian state | 0.274358 |

The lowest cost requires energy fluctuations proportional to bath size. A Gaussian bath pays the perfect-reset cost per site even at fixed nonzero error. The [variance bound and construction](science/fluctuations.md) give the full tradeoff when the target fraction is strictly between zero and the empty-site probability.

## One target

For $`m\geq2`$ bath modes of equal gap, let $`q`$ be their common Gibbs occupation and let $`x`$ be the allowed half-diamond error to vacuum replacement. For $`0\lt q\lt 1`$ the feasible error floor is $`\max(0,mq-(m-1))`$. From that floor to $`x=q`$, the minimum initial bath correlation, in nats, is

```math
C_{\min}(m,q,x)=m h(q)-h(x)-(m-1)h\!\left(\frac{mq-x}{m-1}\right),
```

where $`h`$ is binary entropy. The bath contains a delocalized orbital of occupation $`x`$. Its other orbitals share the remaining occupation equally, so every site has occupation $`q`$. At most $`m-1`$ adjacent rotations bring the cold orbital next to the target, and one fermionic swap replaces the target state. The replacement guarantee applies to arbitrary inputs, including those entangled with a reference.

## Consequences

| Question | Result |
|---|---|
| Can many-body interactions reduce the correlation cost? | The [converse](science/frontier.md) covers every joint unitary that preserves total excitation. |
| Can two separable bath modes reset perfectly? | For $`0\lt q\leq 1/2`$, target occupation below $`q^2`$ on a Gibbs input witnesses entanglement. The best uniform reset error with two separable bath modes is $`q^2`$. |
| Can one bath reset several targets exactly? | For $`r`$ targets and $`0\lt q\lt 1`$, exact reset is feasible when $`mq\leq m-r`$. The cost is fixed by the number and occupation of the remaining warm orbitals. |
| How much correlation is needed at minimum reversible work? | [Three-mode work equality](science/reversible-work.md) characterizes the bath spectrum. At local Gibbs occupation 0.45 and 1.5% half-diamond error, the fully separable optimum lies between 0.84220 and 0.85050 nats at minimum work. The unrestricted optimum is 0.71466 nats. |
| What changes at population inversion? | At $`q=3/4`$, an interacting unitary beats the quadratic cost for cooling a fixed Gibbs input to occupation $`3/5`$. The uniform reset bound still holds. |

The [two-mode witness, multiple-target theorem and inverted example](science/witnesses-and-extensions.md) give the models and proofs. The [physical assumptions and context](science/assumptions-and-context.md) explain the distinction between supplied bath correlation, formation work, and extraction gates.

## Read and reproduce

- [Science overview](science/README.md) leads from the physical model to the proof and the limits of the result.
- [Learning route](learning/README.md) starts from Watrous on channels and entropy, with Lostaglio on thermal operations and develops the argument over [30 milestones](learning/MILESTONES.md).
- [References](references/RELATED_WORK.md) separate the inherited methods from the finite-bath results.
- [Reading guide](llms.txt) maps scientific questions to their authoritative pages.

Run the finite checks with Python 3.11 or later. The [verification guide](verification/README.md) describes their scope.

```bash
python verification/check_register.py
python verification/check_cooling.py
python verification/check_reversible_work.py
python3 verification/check_storage.py
```

## Two bath energies improve perfect cooling

For n divisible by four, the maximum exact reset size is 3n/4 − (1.681665725… + o(1)) √n/log₂ n. Restricting the bath to weight n/4 gives the larger coefficient 1.892941903….

Number conservation turns the rank budget into empty sites that can be swapped with the input. See also [Thermal-Marginal-Rank](https://github.com/GoGoKo699/Thermal-Marginal-Rank). The missing Schmidt directions impose a count-dependent limit on overlap with product Gibbs.

[Result and argument](science/two-energies.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
