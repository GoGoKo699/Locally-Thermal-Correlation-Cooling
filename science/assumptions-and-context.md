# Model, resource, and context

## Thermal marginals and a reference-safe reset

The target $`S`$ and each of the $`m\ge2`$ bath sites have Hamiltonian $`\Delta |1\rangle\langle1|`$ with the same gap $`\Delta\gt 0`$. The single-site Gibbs state is $`\tau_q=\mathrm{diag}(1-q,q)`$, where $`q=(1+e^{\beta\Delta})^{-1}`$. The uniform-reset theorem allows $`0\lt q\lt 1`$, including population inversion when $`\beta\lt 0`$. The fixed Gibbs-input cooling theorem uses $`0\lt q\le1/2`$. The zero-temperature endpoint $`q=0`$ is immediate because each bath site is already vacuum.

The bath state $`\rho_B`$ has each one-site marginal exactly $`\tau_q`$. Its correlations are supplied independently of the target and any reference. A deterministic joint unitary acts on these $`m+1`$ qubits, commutes with their total Hamiltonian, and is followed by discarding the bath. Thus the counted bath is the full set of auxiliary quantum systems. The protocol uses no additional cold systems, work storage, side information about bath preparation, or postselection.

The reset error of a channel $`\Phi`$ on the target is

```math
\epsilon(\Phi)=\frac12\|\Phi-\mathcal R_0\|_\diamond,
\qquad \mathcal R_0(X)=\mathrm{Tr}(X)|0\rangle\langle0|.
```

This measures the worst distance from vacuum replacement over inputs that may be entangled with a reference. The [frontier proof](frontier.md) tests an input chosen for the requested error and attains the bound with a replacement channel for every input. In the non-inverted regime the Gibbs input alone gives the same lower bound. Exact reset corresponds to $`x=0`$ and is feasible when $`mq\le m-1`$. At $`x=q`$, a site from an uncorrelated Gibbs product suffices.

For [joint reset](joint-reset.md), replace the target by $`t`$ qubits of the same gap and the output vacuum by $`|0^t\rangle`$. The distance is charged once on this whole channel. Many targets can be excited on the same failed trial. The [variance constraint](fluctuations.md) concerns the initial total occupation of the bath, with no observation of that occupation made available to the controller.

## Correlation inventory and consumption

The charged resource is the bath's initial total correlation in nats,

```math
C=D(\rho_B\|\tau_q^{\otimes m})=m h(q)-S(\rho_B).
```

The equality uses the specified local marginals. At finite positive $`\beta`$, the same quantity is $`\beta`$ times the excess equilibrium-referenced free energy $`F_\beta(\rho_B)-F_\beta(\tau_q^{\otimes m})`$, where $`F_\beta(\rho)=\mathrm{Tr}(H_B\rho)-\beta^{-1}S(\rho)`$. The local Gibbs constraints fix the mean bath energy, so the excess resides entirely in the entropy deficit. At $`q=1/2`$ the dimensionless entropy deficit remains well defined.

For fixed $`q`$ and $`x`$, the optimal inventory can be written using Bernoulli relative entropy $`d(p\|q)=p\ln(p/q)+(1-p)\ln((1-p)/(1-q))`$,

```math
C_m(x)=d(x\|q)+(m-1)d\!\left(q+\frac{q-x}{m-1}\,\middle\|\,q\right).
```

The first term is the increase in the target's Gibbs-relative free energy on the Gibbs input. The second is the residual Gibbs-relative free energy in the output bath of the attaining protocol on that input. The same unitary produces a product of the target in $`\tau_x`$ and bath modes in $`\tau_q\otimes\tau_y^{\otimes(m-1)}`$ in the extracted basis. The finite-bath inventory includes both terms. At fixed $`q`$ and $`x`$, the second term is $`(q-x)^2/[2q(1-q)(m-1)]+O((m-1)^{-2})`$. For exact reset, the inventory tends to $`-\ln(1-q)`$.

The circuit counts the mode rotations required to distribute and recover the cold mode once the input states are supplied. Its correlation budget quantifies the supplied bath as a state. Work, time, and device costs for fabricating that state from a laboratory reservoir are separate quantities.

The [three-mode work comparison](reversible-work.md) adds an ideal reversible mean-work ledger for the Gibbs test input. It compares the correlation supplied at the start with the net work needed to restore the spent bath. The channel guarantee still holds for arbitrary target-reference inputs.

## Scientific context

- Xuereb et al. characterize unitary qubit cooling using product thermal machines and reduce optimized cooling to rearrangement in the available energy sectors. Their equal-temperature energy-conserving case fixes the full Gibbs product. Here the one-site temperatures still agree and only the bath's joint state varies. Optimizing over that joint state turns sector sorting into a bound on the required correlation inventory. [Cooling a Qubit Using n Others](https://doi.org/10.1103/hrph-dbv7)
- Latune, Sinayskiy, and Petruccione show how correlations and energy-degenerate coherences affect the apparent temperature seen by an autonomous thermal machine. The finite one-shot question here measures a specified reset channel and optimizes over the entire supplied bath and every allowed unitary. [Quantum coherence, many-body correlations, and non-thermal effects for autonomous thermal machines](https://www.nature.com/articles/s41598-019-39300-4)
- Png, Hu, and Scarani find finite-resource Gaussian cooling limits and non-Gaussian enhancements for bosonic thermal auxiliaries. The equally spaced qubit occupation sectors and the fixed local marginals here permit a quadratic exchange circuit to saturate a converse that also covers interactions. [Sub-Bath Cooling in Bosonic Systems](https://doi.org/10.1103/3qnz-6bcz)
- Reeb and Wolf derive finite-size corrections to Landauer heat bounds for a bath starting in a joint Gibbs state. The resource here is the initial free-energy inventory under exact one-site Gibbs constraints, with energy-conserving control. [An improved Landauer Principle with finite-size corrections](https://arxiv.org/abs/1306.4352)
