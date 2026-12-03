# From thermal operations to cooling with bath correlations

The educational anchor is Matteo Lostaglio, *An introductory review of the resource theory approach to thermodynamics*, Reports on Progress in Physics **82**, 114001 (2019). Use the [open author version, v2](https://arxiv.org/pdf/1807.11549v2) and the [published article](https://doi.org/10.1088/1361-6633/ab46e5). Sections I B–C introduce energy-preserving control with a Gibbs environment. Sections II A–B cover Gibbs-stochastic population maps and majorization. Sections II C.2–3 explain free energy and work of formation. Section III A connects time-translation symmetry to coherence.

| From the review | In this project |
|---|---|
| An energy-preserving unitary acts within a total-energy sector. | Equal gaps identify sectors by total excitation number. Inside each sector, sorting eigenvalues determines the coldest marginal for a supplied bath. |
| A product of Gibbs states at one temperature is fixed by energy-preserving dynamics. | Replacing the product bath by a correlated state with the same one-site Gibbs states supplies the resource. |
| Relative entropy to the Gibbs reference measures excess free energy. | The bath energy is fixed by its margins, so the dimensionless cost is the entropy deficit $`m h(q)-S(\rho_B)`$. |
| Coherences between unequal energies transform under time translations. | The attaining bath uses coherences between site occupations within a single energy sector. Its full density operator commutes with total number. |

## A two-mode example

Take two bath sites with $`q=1/4`$ and ask for an exact vacuum reset. Give the symmetric orbital occupation zero and the antisymmetric orbital occupation $`1/2`$. The bath is the equal mixture of the vacuum and the antisymmetric one-particle state. Each site is occupied with probability $`1/4`$, while a rotation by $`\pi/4`$ on the two modes exposes a vacuum mode. A swap then erases the target. The initial cost is $`2h(1/4)-h(1/2)\approx0.431523`$ nats.

The example gives an upper bound for the minimum required resource. The [finite-bath converse](../science/frontier.md) supplies the matching lower bound by counting eigenvalues inside each energy sector and applying an entropy variational bound. The [two-mode witness](../science/witnesses-and-extensions.md) shows that a separable bath with these same marginal occupations cannot reduce a Gibbs target below $`1/16`$, even when the controller can interact with all three modes.

## A bath can retain useful free energy after reset

After the cold mode has been extracted and swapped, the other bath modes may still carry excess free energy. Follow the [three-mode ledger](../science/reversible-work.md#work-equality-for-a-reset-channel) and derive the bath loss from energy and entropy conservation. Check that its excess over the target free-energy gain is exactly final target–bath mutual information. The zero-excess condition leads to the [sector-spectrum criterion](../science/reversible-work.md#what-the-bath-spectrum-must-contain). Compare the relative entropy used for asymptotic mean work with the review's deterministic work costs in Section II C.3.

The review supplies the background framework. The optimized correlation cost, its attaining circuit, and the witness are derived in the project's scientific pages.
