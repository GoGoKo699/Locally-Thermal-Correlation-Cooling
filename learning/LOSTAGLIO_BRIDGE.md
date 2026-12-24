# From thermal operations to cooling with bath correlations

This thermodynamics supplement accompanies the [Watrous guide](WATROUS_BRIDGE.md). Read Matteo Lostaglio, *An introductory review of the resource theory approach to thermodynamics*, Reports on Progress in Physics **82**, 114001 (2019). Use the [open author version, v2](https://arxiv.org/pdf/1807.11549v2) and the [published article](https://doi.org/10.1088/1361-6633/ab46e5). Sections I B–C introduce energy-preserving control with a Gibbs environment. Sections II A–B cover Gibbs-stochastic population maps and majorization. Sections II C.2–3 explain free energy and work of formation. Section III A connects time-translation symmetry to coherence.

| From the review | In this project |
|---|---|
| An energy-preserving unitary acts within a total-energy sector. | Equal gaps identify sectors by total excitation number. Inside each sector, sorting eigenvalues determines the coldest marginal for a supplied bath. |
| A product of Gibbs states at one temperature is fixed by energy-preserving dynamics. | Replacing the product bath by a correlated state with the same one-site Gibbs states supplies the resource. |
| Relative entropy to the Gibbs reference measures excess free energy. | The bath energy is fixed by its margins, so the dimensionless cost is the entropy deficit $`m h(q)-S(\rho_B)`$. |
| Coherences between unequal energies transform under time translations. | The attaining bath uses coherences between site occupations within a single energy sector. Its full density operator commutes with total number. |

## A two-mode example

Take two bath sites with $`q=1/4`$ and ask for an exact vacuum reset. Give the symmetric orbital occupation zero and the antisymmetric orbital occupation $`1/2`$. The bath is the equal mixture of the vacuum and the antisymmetric one-particle state. Each site is occupied with probability $`1/4`$, while a rotation by $`\pi/4`$ on the two modes exposes a vacuum mode. A swap then erases the target. The initial cost is $`2h(1/4)-h(1/2)\approx0.431523`$ nats.

The example gives an upper bound for the minimum required resource. The [finite-bath converse](../science/frontier.md) supplies the matching lower bound by counting eigenvalues inside each energy sector and applying an entropy variational bound. The [two-mode witness](../science/witnesses-and-extensions.md) shows that a separable bath with these same marginal occupations cannot reduce a Gibbs target below $`1/16`$, even when the controller can interact with all three modes.

## A vacuum test on two targets

Section II A uses the fact that a common Gibbs product is fixed. Apply that observation with a freely chosen test occupation $`w`$. Since all inputs must work, the proof can choose a temperature different from the one at the bath sites.

Take four bath sites, two targets, $`w=1/2`$ and error $`x=1/4`$. In the extracted block, give vacuum probability $`3/4`$ and each other string probability $`1/12`$. Its mean count is $`1/3`$. Two independent spectators at half filling add one excitation on average, so the Fourier rotation gives every site occupation $`q=1/3`$. A fixed exchange gives exactly the requested joint error. The cost is $`4h(1/3)-2\ln 2-h(1/4)-(\ln 3)/4`$ nats.

On the common Gibbs test at half filling the reference vacuum probability is $`1/4`$. Changing it to $`3/4`$ while keeping the conditional distributions fixed gives the [relative entropy equality](../science/joint-reset.md#converse-and-equality). For a growing block the two conditional bath energies can separate by order bath size. [The fluctuation proof](../science/fluctuations.md) bounds that separation and explains why a Gaussian supply cannot take full advantage of joint failures.

## A bath can retain useful free energy after reset

After the cold mode has been extracted and swapped, the other bath modes may still carry excess free energy. Follow the [three-mode ledger](../science/reversible-work.md#work-equality-for-a-reset-channel) and derive the bath loss from energy and entropy conservation. Check that its excess over the target free-energy gain is exactly final target–bath mutual information. The zero-excess condition leads to the [sector-spectrum criterion](../science/reversible-work.md#what-the-bath-spectrum-must-contain). Compare the relative entropy used for asymptotic mean work with the review's deterministic work costs in Section II C.3.

The review supplies the background framework. The optimized correlation cost, its attaining circuit, and the witness are derived in the project's scientific pages.
