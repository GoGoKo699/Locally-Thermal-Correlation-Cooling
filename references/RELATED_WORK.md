# Related work

## Finite reservoirs and cooling

Xuereb, Stratton, Rolandi, He, Huber, and Bakhshinezhad optimize unitary qubit cooling with independent thermal auxiliaries, including the role of energy-sector sorting and the energetic structure of a machine. The sorting principle is a starting point here. Our bath has fixed, equal local temperatures and an optimized joint state. The new step is a partition bound that optimizes its correlation cost over bath spectra and all conserving controls. [Cooling a Qubit Using n Others](https://doi.org/10.1103/hrph-dbv7).

## Correlations as a thermodynamic resource

Micadei and colleagues prepared initially correlated thermal spins and demonstrated reversal of the direction of heat flow. Their two spins start correlated with each other at different effective temperatures. Here the target starts independent, and the correlations are internal to the finite bath. [Reversing the direction of heat flow using quantum correlations](https://doi.org/10.1038/s41467-019-10333-7).

Sapienza, Cerisola, and Roncaglia study the work of forming locally identical states and the role of finite-size correlations under a single-shot work model. We use relative entropy as a measure of the supplied bath's excess free energy. Our operational result optimizes that quantity over baths that implement one specified cooling or reset task. [Correlations as a resource in quantum thermodynamics](https://doi.org/10.1038/s41467-019-10572-8).

De Chiara and Antezza use correlated ancillas to power repeated-interaction thermal machines, and Latune, Sinayskiy, and Petruccione relate correlations and coherence to the effective temperatures of such machines. Their analysis motivates inspecting locally thermal baths. The one-shot model here fixes the number of equal-gap modes and optimizes over arbitrary number-conserving unitaries, giving a cost for the initial bath state. [Quantum machines powered by correlated baths](https://arxiv.org/abs/2006.12848) and [Quantum coherence, many-body correlations, and non-thermal effects for autonomous thermal machines](https://doi.org/10.1038/s41598-019-39300-4).

[Perarnau-Llobet et al.](https://doi.org/10.1103/PhysRevX.5.041011) optimize extractable work from locally thermal ensembles, including an entropy constraint. The local thermality and total correlation are common ingredients. Here the controller conserves total energy and must erase an independent input register. Its joint failure probability and the initial variance of bath energy determine the [cost per site](../science/fluctuations.md). The conditional entropy bounds use the Gibbs fixed point and positivity of relative entropy, applied separately to the weights assigned to successful and unsuccessful vacuum tests.

## Reversible recovery

Brandão, Horodecki, Oppenheim, Renes, and Spekkens identify free energy as the conversion rate for asymptotically reversible thermodynamic transformations. Reeb and Wolf keep final system–bath correlations explicit in their Landauer equality for a Gibbs reservoir. The [three-mode work law](../science/reversible-work.md) uses the corresponding mean-work convention and an entropy balance for a supplied correlated finite bath. Its extra requirement is exact equality of the sector spectra on the Gibbs test, while the reset must still work on every input. [The Resource Theory of Quantum States Out of Thermal Equilibrium](https://arxiv.org/abs/1111.3882) · [An improved Landauer Principle with finite-size corrections](https://arxiv.org/abs/1306.4352)

The [three-mode Off the Wall study](https://github.com/GoGoKo699/Quantum-Off-the-Wall/blob/ad83b4e6751673bf33db56413a020e0b253806f7/science/three-mode-reset.md) already gives the finite-error PPT leakage bound and a family of baths that reach the ideal work. The sector-spectral factorization and the tighter inventory interval at that work are derived here.

## Mathematical tools

The converse uses the trace variational principle for the sum of the smallest eigenvalues and the Gibbs variational principle for entropy. Number-preserving rotations act on fermionic orbitals by the corresponding single-particle unitary. The two-mode witness uses the necessity of positive partial transpose on an ordinary occupation-factor bipartition. [Lostaglio's review](https://doi.org/10.1088/1361-6633/ab46e5) and [Peres's separability criterion](https://doi.org/10.1103/PhysRevLett.77.1413).

## Related projects

[Quantum-Thermal-Correlation-Cost](https://github.com/GoGoKo699/Quantum-Thermal-Correlation-Cost) prices inter-reservoir correlation for bosonic quantum transmission. [Fermionic-Reset-Complexity](https://github.com/GoGoKo699/Fermionic-Reset-Complexity) prices dissipative action from a Markovian sink. [Finite-Bath-Coherence-Frontier](https://github.com/GoGoKo699/Finite-Bath-Coherence-Frontier) asks how a globally Gibbs bath can preserve target coherence during relaxation. The equal-gap problem here instead asks for the size of a finite correlation resource under a single conserving unitary. These comparisons describe the cited results and their models.

## What storage changes

The [noisy reset theorem](../science/noisy-reset.md) uses the [thermal testing argument in Locally Thermal Memory](https://github.com/GoGoKo699/Locally-Thermal-Memory/blob/main/science/rare-events.md). That argument bounds arbitrary quantum tests on the stored bath. Here the Gibbs input sets the size of the test, and the matching construction has to fit the available positions in each excitation sector. Independent thermal auxiliaries in [Xuereb and coauthors](https://arxiv.org/abs/2506.10059) and work extraction from locally thermal states in [Perarnau-Llobet and coauthors](https://arxiv.org/abs/1407.7765) motivate different optimizations. [Watrous](https://cs.uwaterloo.ca/~watrous/TQI/) gives the channel distance, entropy and majorization background used in the [learning guide](../learning/WATROUS_BRIDGE.md).
