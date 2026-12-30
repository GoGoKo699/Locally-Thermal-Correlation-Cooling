# Learning route

Start with the [Watrous bridge](WATROUS_BRIDGE.md). Its 21-site example turns a rare event on a stored bath into a reset of ten targets. For the [noisy reset theorem](../science/noisy-reset.md), follow the exercises in [M03](MILESTONES.md#m03-local-marginals-and-global-entropy), [M10](MILESTONES.md#m10-reset-error-with-a-reference), [M27](MILESTONES.md#m27-rank-packing-for-several-targets) and [M28](MILESTONES.md#m28-joint-failures-and-the-gibbs-test).

The [Lostaglio supplement](LOSTAGLIO_BRIDGE.md) covers Gibbs fixed points, energy sectors and the bath cost. Its two-mode example shows how identical one-site temperatures can coexist with a cold normal orbital.

The [30 milestones](MILESTONES.md) connect the mathematical preliminaries to the exact cost, the replacement-channel guarantee, the entanglement witness, and the distinction between supplied inventory and reversible recovery work. For joint failures and energy fluctuations, follow [M27–M29](MILESTONES.md#m27-rank-packing-for-several-targets). For the finite-error recovery result, revisit [M12](MILESTONES.md#m12-inventory-and-formation-work) before [M30](MILESTONES.md#m30-the-complete-resource-account). Read the [science overview](../science/README.md) for the precise scientific account and the [verification guide](../verification/README.md) to reproduce the finite checks.

## Two bath energies improve perfect cooling

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§2.1 and 3.1 alongside the existing milestones. Take an all-excited input to get the necessary sector rank. Then embed every bath sector into the same empty sites and check that the swap works on one half of an entangled state.

[Work through the argument](../science/two-energies.md).
