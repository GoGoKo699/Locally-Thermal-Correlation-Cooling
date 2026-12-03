# Locally Thermal Correlation Cooling

**How much correlation must a finite bath supply to reset a target when every bath mode is already at the target’s temperature?** An exact entropy bound answers this question even when the controller can apply arbitrary energy-conserving interactions. A sequence of nearest-neighbor mode rotations reaches the bound.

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
- [Learning route](learning/README.md) starts from Lostaglio’s thermodynamics review and develops the argument over [30 milestones](learning/MILESTONES.md).
- [References](references/RELATED_WORK.md) separate the inherited methods from the finite-bath results.
- [Reading guide](llms.txt) maps scientific questions to their authoritative pages.

Run the finite checks with Python 3.11 or later. The [verification guide](verification/README.md) describes their scope.

```bash
python verification/check_cooling.py
python verification/check_reversible_work.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
