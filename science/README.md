# Science overview

The bath and target have the same local energy gap. Each bath site looks Gibbs in isolation. A joint bath state can nevertheless place the excitations unevenly across its normal orbitals, creating a cold orbital that the controller can extract and swap into the target.

| Read | What it establishes |
|---|---|
| [Assumptions and context](assumptions-and-context.md) | The supplied bath, the charge-preserving control class, the error criterion and the correlation resource. |
| [Joint reset at finite error](joint-reset.md) | The feasibility floor, optimal bath, tight relative entropy identity and spectrum at equality. |
| [Reset after noisy storage](noisy-reset.md) | A test on thermal targets and a permutation within each excitation sector give the optimal Gaussian profile after independent storage noise. |
| [Energy fluctuations](fluctuations.md) | Optimal correlation per bath site at fixed register fraction and error, and the Gaussian restriction. |
| [One-qubit cooling and reset frontier](frontier.md) | Sector sorting, the entropy upper bound, and the attaining nearest-neighbor circuit. |
| [Witnesses and extensions](witnesses-and-extensions.md) | The two-mode separability floor, exact reset of several targets, and the population-inverted counterexample. |
| [Three-mode reset at minimum reversible work](reversible-work.md) | The sector-spectrum criterion, a separable inventory bound, and an explicit work-attaining bath at finite error. |
| [Related work](../references/RELATED_WORK.md) | Prior cooling and thermodynamic correlation results and their relationship to this experiment. |
| [Verification](../verification/README.md) | What the finite checks reproduce and which conclusions follow from proof. |

The finite-size converse treats the bath state and the joint unitary as optimization variables. The construction uses the supplied correlation by coherent mode rotation. The two-mode witness permits interacting controls on the target and both bath modes, so its threshold certifies a property of the bath itself under the stated model.
