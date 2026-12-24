# Project understanding map

The 30 milestones trace the exact cooling and reset frontier from thermal operations and spectral rearrangement. The first 12 connect individual Gibbs marginals to the entropy cost of a channel. The remaining 18 build the one-site proof, then follow joint failures from finite registers to a macroscopic energy constraint. For noisy storage, work through M03, M10, M27 and M28 alongside the [Watrous guide](WATROUS_BRIDGE.md). The [Lostaglio supplement](LOSTAGLIO_BRIDGE.md) gives the thermodynamic background and a worked two-mode example.

## Background and preliminaries

### M01 One thermal mode

**Central question.** What does a bath site's temperature determine?

**Understanding target.** Compute the Gibbs excitation probability from the gap and inverse temperature. Recognize occupation one half as the infinite-temperature limit.

**Prerequisites.** None within this map.

**Conceptual connection.** A marginal constrains single-site energy even when joint states vary.

**Canonical source.** [Assumptions and context](../science/assumptions-and-context.md).

### M02 The product Gibbs fixed point

**Central question.** Why does an independent thermal bath at the same temperature fail to cool?

**Understanding target.** Express the joint Gibbs product as a function of total number and show it is unchanged by every conserving unitary.

**Prerequisites.** [M01](#m01-one-thermal-mode).

**Conceptual connection.** Cooling therefore requires a resource absent from the equilibrium product.

**Canonical source.** [Assumptions and context](../science/assumptions-and-context.md).

### M03 Local marginals and global entropy

**Central question.** How can two equally warm sites describe a different joint resource?

**Understanding target.** Find two states with the same thermal marginals and distinct joint entropies. Connect the missing entropy to total correlation. For [noisy storage](WATROUS_BRIDGE.md#a-bath-with-thermal-pairs), check all four pair probabilities from the 64 seeds. Use entropy concavity to show that an equal mixture with the thermal product spends at most half the thermal entropy.

**Prerequisites.** [M01](#m01-one-thermal-mode).

**Conceptual connection.** Local energy data leave room to redistribute population among normal modes.

**Canonical source.** [Assumptions and context](../science/assumptions-and-context.md).

### M04 Charge sectors and their dimensions

**Central question.** What information does equal spacing preserve?

**Understanding target.** Write the conserved total excitation and count the dimension of each sector with binomial coefficients.

**Prerequisites.** [M01](#m01-one-thermal-mode).

**Conceptual connection.** Degeneracy is what makes a spectral rearrangement possible at fixed energy.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M05 Number pinching

**Central question.** Why can the entropy converse ignore coherences between different charges?

**Understanding target.** Average over common phase rotations, track the one-site marginals, and compare entropy and measured output occupation.

**Prerequisites.** [M03](#m03-local-marginals-and-global-entropy), [M04](#m04-charge-sectors-and-their-dimensions).

**Conceptual connection.** The proof can keep coherences within a charge sector while removing those between sectors.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M06 Minimum trace over a projector

**Central question.** Which eigenvalues contribute to the coldest target in one sector?

**Understanding target.** Show that a rank-fixed projector attains minimum trace by selecting the smallest eigenvalues of the sector state.

**Prerequisites.** [M04](#m04-charge-sectors-and-their-dimensions).

**Conceptual connection.** A continuous optimization over unitaries becomes a sorting problem.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M07 Relative entropy and a constraint

**Central question.** How does a mean occupation constrain entropy?

**Understanding target.** Prove the Gibbs variational bound by expanding relative entropy to a weighted distribution.

**Prerequisites.** [M03](#m03-local-marginals-and-global-entropy).

**Conceptual connection.** An artificial fugacity and a score penalty become dual variables for the two constraints.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M08 Normal orbitals

**Central question.** What is the occupation of a superposition of bath modes?

**Understanding target.** Compute the one-particle covariance and obtain a normal-orbital occupation from a normalized vector.

**Prerequisites.** [M03](#m03-local-marginals-and-global-entropy).

**Conceptual connection.** A mode rotation can expose a cold orbital even when the position basis has no cold site.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M09 A fermionic swap

**Central question.** How do the swap phases affect the target?

**Understanding target.** Write the adjacent occupation-basis swap with its allowed phases and trace out the old target. Follow what happens to an independent reference.

**Prerequisites.** [M08](#m08-normal-orbitals).

**Conceptual connection.** A known diagonal bath marginal suffices to construct a reset channel.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M10 Reset error with a reference

**Central question.** What guarantee does half-diamond error provide?

**Understanding target.** Compare the output states for two replacement channels tensored with an identity channel and recover the trace distance of the replacement states. In the [block exchange](WATROUS_BRIDGE.md#count-the-places-where-a-block-is-empty), show why the half-diamond error equals the probability of at least one excitation in the whole block. See Watrous §§3.3.2–3.3.3.

**Prerequisites.** [M09](#m09-a-fermionic-swap).

**Conceptual connection.** A single input test gives a lower bound, while replacement attains the same error for the worst input.

**Canonical source.** [Assumptions and context](../science/assumptions-and-context.md).

### M11 Separability and partial transpose

**Central question.** How can a bath fail an entanglement test without changing either marginal?

**Understanding target.** Take a partial transpose of a two-site number-block state and relate the 00 and 11 weights to its one-particle coherence.

**Prerequisites.** [M05](#m05-number-pinching).

**Conceptual connection.** A positivity constraint on coherence will set a bound on cooling.

**Canonical source.** [Witnesses and extensions](../science/witnesses-and-extensions.md).

### M12 Inventory and formation work

**Central question.** Which resource does the problem count?

**Understanding target.** Write the Gibbs-relative free energy in terms of energy and entropy. Identify the state variables fixed by the thermal marginals.

**Prerequisites.** [M03](#m03-local-marginals-and-global-entropy), [M07](#m07-relative-entropy-and-a-constraint).

**Conceptual connection.** An entropy deficit prices a supplied state. Independent work and time constraints govern its preparation.

**Canonical source.** [Assumptions and context](../science/assumptions-and-context.md).

## Narrative and results

### M13 The one-target problem

**Central question.** Which quantities may vary at fixed bath size and temperature?

**Understanding target.** State both optimization tasks, fixed Gibbs-input cooling and uniform reset. Identify the bath domain, allowed operations and the cost.

**Prerequisites.** [M02](#m02-the-product-gibbs-fixed-point), [M10](#m10-reset-error-with-a-reference), [M12](#m12-inventory-and-formation-work).

**Conceptual connection.** The input used for the converse can depend on which guarantee the protocol promises.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M14 The two branches of a bath eigenstate

**Central question.** Why does one bath eigenvalue appear in adjacent total-number sectors?

**Understanding target.** List the joint input weights for empty and occupied target branches. Sort separately in each total-number sector.

**Prerequisites.** [M05](#m05-number-pinching), [M06](#m06-minimum-trace-over-a-projector), [M13](#m13-the-one-target-problem).

**Conceptual connection.** A single bath eigenstate can be selected for target excitation in both branches, in one, or in neither.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M15 Counts that join neighboring sectors

**Central question.** Which capacities constrain the two branch counts?

**Understanding target.** Derive the consecutive-sector rank equation from the target-excited subspace dimension.

**Prerequisites.** [M04](#m04-charge-sectors-and-their-dimensions), [M14](#m14-the-two-branches-of-a-bath-eigenstate).

**Conceptual connection.** The count identity couples choices that would otherwise look like independent rearrangements.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M16 An exponential tilt for cooling

**Central question.** How do energy and desired cooling enter the entropy proof?

**Understanding target.** Assign each bath eigenstate a score from its two branch flags. Form the fugacity-weighted partition sum.

**Prerequisites.** [M07](#m07-relative-entropy-and-a-constraint), [M14](#m14-the-two-branches-of-a-bath-eigenstate), [M15](#m15-counts-that-join-neighboring-sectors).

**Conceptual connection.** The penalty rewards low score at the same total bath occupation.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M17 Overlap of the two flags

**Central question.** Why is it advantageous for both flags to select the same bath eigenstate in the partition bound?

**Understanding target.** Expand the two exponential factors, identify the positive overlap term, and bound its weighted count by either total flag count.

**Prerequisites.** [M15](#m15-counts-that-join-neighboring-sectors), [M16](#m16-an-exponential-tilt-for-cooling).

**Conceptual connection.** The upper bound depends on two aggregate counts connected by one affine constraint.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M18 The crossing of the two counts

**Central question.** When do equal aggregate counts maximize the partition bound?

**Understanding target.** Write the two slopes of the piecewise affine bound and check the necessary inequalities.

**Prerequisites.** [M17](#m17-overlap-of-the-two-flags).

**Conceptual connection.** The crossing has the partition value of one cold orbital and equally filled hot orbitals.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M19 Choosing the tilt at positive temperature

**Central question.** Why do the slopes have the needed signs for Gibbs-input cooling?

**Understanding target.** Relate the tilt to the occupations of the proposed cold and hot orbitals. Interpret one slope condition as a weighted mean whose midpoint is at most one half.

**Prerequisites.** [M16](#m16-an-exponential-tilt-for-cooling), [M18](#m18-the-crossing-of-the-two-counts).

**Conceptual connection.** The temperature restriction enters through one precise comparison.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M20 The entropy frontier

**Central question.** How does the partition result become a sharp resource lower bound?

**Understanding target.** Evaluate the variational inequality at the chosen fugacity and penalty and obtain the binary entropies.

**Prerequisites.** [M07](#m07-relative-entropy-and-a-constraint), [M18](#m18-the-crossing-of-the-two-counts), [M19](#m19-choosing-the-tilt-at-positive-temperature).

**Conceptual connection.** The proof explains why total correlation grows when the same target error is demanded of a smaller bath.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M21 A cold orbital hidden in warm sites

**Central question.** How are the local margins enforced at equality?

**Understanding target.** Construct a normal-mode product with one cold orbital and equally warm spectators. Choose the cold vector with uniform site magnitude and compute every local occupation.

**Prerequisites.** [M08](#m08-normal-orbitals), [M20](#m20-the-entropy-frontier).

**Conceptual connection.** Uniform local occupation is a covariance statement rather than equality of the orbital occupations.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M22 Extracting the mode with local rotations

**Central question.** How can the target access a delocalized orbital?

**Understanding target.** Choose adjacent Givens rotations to compress the uniform orbital onto a single site, then apply an excitation-preserving swap.

**Prerequisites.** [M09](#m09-a-fermionic-swap), [M21](#m21-a-cold-orbital-hidden-in-warm-sites).

**Conceptual connection.** Only one orbital needs to be extracted, so the number of rotations grows linearly in the bath size.

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M23 Uniform reset at inverted populations

**Central question.** Which probe restores the entropy proof when the bath has inverted populations?

**Understanding target.** Test the channel on occupation equal to the warm-orbital occupation. Use convexity of the log partition function to obtain both slope conditions and identify the feasible error floor.

**Prerequisites.** [M10](#m10-reset-error-with-a-reference), [M16](#m16-an-exponential-tilt-for-cooling), [M18](#m18-the-crossing-of-the-two-counts), [M22](#m22-extracting-the-mode-with-local-rotations).

**Conceptual connection.** A guarantee on every input can be stronger than a guarantee on one inverted thermal input. Verify this by checking both basis outputs of the [interacting counterexample](../science/witnesses-and-extensions.md#a-population-inverted-counterexample).

**Canonical source.** [Frontier and proof](../science/frontier.md).

### M24 The large-bath inventory

**Central question.** What is left over after a reset from a Gibbs input?

**Understanding target.** Rewrite the exact cost as two Bernoulli divergences and expand the warm-orbital term at fixed occupation and error.

**Prerequisites.** [M12](#m12-inventory-and-formation-work), [M20](#m20-the-entropy-frontier), [M22](#m22-extracting-the-mode-with-local-rotations).

**Conceptual connection.** The retained bath resource explains the finite-size premium over the target free-energy increment.

**Canonical source.** [Assumptions and context](../science/assumptions-and-context.md).

### M25 The two-site separability floor

**Central question.** What prevents two separable bath modes from cooling a Gibbs target arbitrarily far?

**Understanding target.** Apply the coherence bound from partial transpose to the smallest-eigenvalue calculation in each charge sector, then find a saturating state.

**Prerequisites.** [M11](#m11-separability-and-partial-transpose), [M14](#m14-the-two-branches-of-a-bath-eigenstate), [M20](#m20-the-entropy-frontier).

**Conceptual connection.** A measured target occupation below the threshold can certify bath entanglement under the stated model.

**Canonical source.** [Witnesses and extensions](../science/witnesses-and-extensions.md).

### M26 Separable reset for an unknown input

**Central question.** Can the separability threshold also be realized as a channel guarantee?

**Understanding target.** Use the occupied target probe for the lower bound and show how a separable phase-averaged bath supplies a cold marginal.

**Prerequisites.** [M09](#m09-a-fermionic-swap), [M10](#m10-reset-error-with-a-reference), [M25](#m25-the-two-site-separability-floor).

**Conceptual connection.** Thermal-input cooling and uniform reset can share a threshold while their simplest attaining baths differ.

**Canonical source.** [Witnesses and extensions](../science/witnesses-and-extensions.md).

### M27 Rank packing for several targets

**Central question.** Which dimensions decide whether a perfect simultaneous reset is possible?

**Understanding target.** Convolve the bath sector ranks with the degeneracies of full-rank target inputs. Compare each total-sector rank with the target-vacuum dimension. Sum the constraints using a fugacity and construct delocalized vacuum orbitals at equality. For a [diagonal bath after storage](WATROUS_BRIDGE.md#count-the-places-where-a-block-is-empty), count the strings with five excitations that leave the first ten of 21 sites empty. Use M06 to choose which strings to move there.

**Prerequisites.** [M04](#m04-charge-sectors-and-their-dimensions), [M13](#m13-the-one-target-problem), [M21](#m21-a-cold-orbital-hidden-in-warm-sites).

**Conceptual connection.** At zero error the remaining warm orbitals must hold all initial bath excitations.

**Canonical source.** [Exact joint reset](../science/witnesses-and-extensions.md#cooling-several-targets-exactly).

### M28 Joint failures and the Gibbs test

**Central question.** What bath makes the targets fail together at minimum initial cost?

**Understanding target.** Divide a Gibbs block into vacuum and nonvacuum events. Reweight them to the allowed joint error, solve the mean equation and explain why the comparison state saturates the relative entropy bound. Recover the optimal sector ranks from equality. In the [noisy setting](../science/noisy-reset.md), evaluate the same vacuum test at the bath temperature. Explain how its size $`(3/4)^t`$ and the projective list length determine the threshold, then predict the limiting success at its center for a half budget.

**Prerequisites.** [M02](#m02-the-product-gibbs-fixed-point), [M07](#m07-relative-entropy-and-a-constraint), [M10](#m10-reset-error-with-a-reference), [M27](#m27-rank-packing-for-several-targets).

**Conceptual connection.** Even with an arbitrary input, one product test can determine the spectrum of an interior optimizer.

**Canonical source.** [The finite register theorem](../science/joint-reset.md) and [reset after noisy storage](../science/noisy-reset.md).

### M29 Energy fluctuations and Gaussian baths

**Central question.** What does the supply need to gain an extensive saving at fixed joint error?

**Understanding target.** Bound the difference in conditional mean occupation using total variance. Explain how the successful and remaining weights obey different entropy bounds, why a mixture attains them and why independent orbital occupations force the zero-error cost density.

**Prerequisites.** [M05](#m05-number-pinching), [M08](#m08-normal-orbitals), [M28](#m28-joint-failures-and-the-gibbs-test).

**Conceptual connection.** Equal single-site temperatures permit radically different fluctuations in both total energy and log eigenvalues.

**Canonical source.** [The variance tradeoff](../science/fluctuations.md).

### M30 The complete resource account

**Central question.** What distinguishes the correlation supplied before reset from work spent restoring the bath?

**Understanding target.** Reconcile the finite and growing-register costs with their respective bath restrictions. On the three-site Gibbs test derive the work identity, check the equality condition of zero final target–bath mutual information and trace the occupation ratios through the sector-spectrum identity. Explain why a fully separable construction can need a larger inventory at the same work.

**Prerequisites.** [M12](#m12-inventory-and-formation-work), [M24](#m24-the-large-bath-inventory), [M26](#m26-separable-reset-for-an-unknown-input), [M29](#m29-energy-fluctuations-and-gaussian-baths).

**Conceptual connection.** Energy fluctuations affect which initial states a supplier can deliver. Reversible recovery separately credits the spent bath for the free energy it still holds.

**Canonical source.** [Register cost](../science/fluctuations.md), [three-mode reset at minimum reversible work](../science/reversible-work.md) and [verification](../verification/README.md).
