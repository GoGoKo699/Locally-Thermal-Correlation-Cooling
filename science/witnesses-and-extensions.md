# Exact cooling witnesses

## Two bath modes: a separable floor

For two equal-gap bath modes with local Gibbs occupation $`0\le q\le1`$, the smallest reset error attainable with a separable bath is $`q^2`$, even with arbitrary number-conserving control. At $`0\lt q\le1/2`$ the same floor holds for cooling the Gibbs input alone, while an entangled bath can reset perfectly. Separability here uses the ordinary tensor product of the two local occupation registers. Stricter local parity restrictions on state preparation are a separate convention.

Number pinching leaves every achievable target occupation on a diagonal input unchanged. For separability, this pinching is a mixture of products of local phase rotations. The pinched bath has populations $`(a,b,b,r)=(1-2q+r,q-r,q-r,r)`$ in the basis $`(00,01,10,11)`$, with an off-diagonal entry of modulus $`z`$ in the one-particle block. Positivity gives $`z\le b`$. The two-qubit positive-partial-transpose criterion gives separability exactly when $`z\le\sqrt{ar}`$. The one-particle block eigenvalues are $`b\pm z`$. [Separability of Mixed States](https://arxiv.org/abs/quant-ph/9605038)

### Uniform reset

On input $`|1\rangle`$, total sector two has the two nonzero candidate weights $`b\pm z`$ and only one target-empty state. This sector alone must leave at least $`b-z`$ in the target-occupied subspace. Sector three gives $`r`$, so the final occupation is at least $`q-z`$. The separable bound $`z\le q(1-q)`$ follows because $`b=\sqrt{ar}`$ at $`r=q^2`$, with $`b`$ decreasing and $`\sqrt{ar}`$ increasing over the allowed range $`\max(0,2q-1)\le r\le q`$.

For attainment, choose a uniform common phase $`\phi`$ and average $`(|\psi_\phi\rangle\langle\psi_\phi|)^{\otimes2}`$, where $`|\psi_\phi\rangle=\sqrt{1-q}|0\rangle+e^{i\phi}\sqrt q|1\rangle`$. This separable state has $`r=q^2`$ and $`z=q(1-q)`$. A rotation brings its lower-occupation orbital to the site next to the target. The orbital is diagonal with occupation $`q^2`$. Swapping this marginal into the target realizes replacement, including on inputs entangled with a reference.

### Gibbs-input cooling at nonnegative temperature

For $`q\le1/2`$ and Gibbs input $`\tau_q`$, place the smallest eigenvalues in the target-occupied subspace of each number sector. Denoting the positive part by $`[s]_+=\max(s,0)`$, the resulting minimum is

```math
x_{min}=q-z-[q^2-r-(1-q)z]_+-[r-q^2-qz]_+.
```

To obtain this expression, the sector with one particle contributes the smallest of $`(1-q)(b+z),(1-q)(b-z),qa`$. The sector with two particles contributes the two smallest of $`(1-q)r,q(b+z),q(b-z)`$. The three-particle sector contributes $`qr`$. The displayed result decreases with $`z`$ at fixed $`r`$, so the optimal separable choice saturates the tighter of positivity and partial transpose.

- For $`q^2\le r\le q`$, set $`z=b`$. Then $`x_{\min}=\min(r,2q^2-qr)\ge q^2`$.
- For $`0\le r\le q^2`$, set $`z=\sqrt{ar}`$. Then $`x_{\min}=\min(q-z,q-q^2+r-qz)\ge q^2`$. The first term uses $`z\le q-q^2`$. For the second term, put $`c=1-2q\ge0`$ and square the nonnegative sides of $`r+qc\ge q\sqrt{r(c+r)}`$. Their squared difference is $`(1-q^2)r^2+(2q-q^2)cr+q^2c^2\ge0`$.

The diagonal mixture with $`r=q`$ and $`z=0`$ attains the floor. With coherence, the bath mixture $`(1-2q)|00\rangle\langle00|+2q|+\rangle\langle+|`$, where $`|+\rangle=(|01\rangle+|10\rangle)/\sqrt2`$, has the same local marginals and one empty natural orbital. Swapping that orbital with the target reaches zero at the sharp cost $`2h(q)-h(2q)`$.

## Cooling several targets exactly

For positive error on the whole register, see the [finite formula and its equality conditions](joint-reset.md). At zero error the following rank test also decides feasibility for a specified bath.

Let the bath supply $`m\ge1`$ equal-gap modes with local Gibbs occupation $`q`$. The task is to put $`t`$ targets in vacuum using a single number-conserving unitary. First test the unitary on target input $`\tau_q^{\otimes t}`$, uncorrelated with the bath. For $`0\lt q\lt 1`$, let $`r_j`$ be the rank of the bath state compressed to its $`j`$-particle sector. Set ranks and binomial coefficients outside their natural ranges to zero.

Perfect cooling is possible for that bath state exactly when, for every total particle number $`k`$,

```math
\sum_{a=0}^t \binom{t}{a} r_{k-a}\le \binom{m}{k}.
```

The left side counts the rank of the input block in sector $`k`$. Every target eigenstate in its $`a`$-particle sector has positive weight. The right side counts the dimension in which all targets are empty. A sector unitary can map the support into this subspace exactly when that dimension suffices. For a bath with coherences across particle numbers, the sectorwise calculation still applies because the projection onto all targets empty commutes with total particle number.

The same rank condition characterizes exact vacuum replacement for arbitrary target inputs, including inputs entangled with a reference. The Gibbs test input has full support on the target register. If the test succeeds with unit probability, the unitary maps the entire support of $`\tau_q^{\otimes t}\otimes\rho_B`$ to the target-vacuum subspace. For any target input, its joint support with the supplied bath lies in that same input support. The targets therefore finish in a pure state decoupled from any reference.

For $`t\ge1`$ and $`0\lt q\lt 1`$, positive bath support at particle number $`j`$ requires $`j+t\le m`$, since all targets are initially occupied with positive probability. The fixed bath mean $`mq`$ therefore requires $`t\lt m`$ and $`mq\le m-t`$. These conditions are sufficient, and the exact cost is

```math
C_{m,t}(0)=m h(q)-(m-t)h\!\left(\frac{mq}{m-t}\right).
```

To bound the bath entropy, multiply the rank inequalities by $`u^k`$ and sum over $`k`$, for any $`u\gt 0`$. This yields

```math
(1+u)^t\sum_jr_j u^j\le(1+u)^m.
```

Pinching increases entropy. On the pinched support, comparison with the state assigning weight proportional to $`u^j`$ per eigenvector gives $`S(\rho_B)\le (m-t)\log(1+u)-mq\log u`$. Minimizing over $`u`$ yields the claimed entropy, with the endpoint $`mq=m-t`$ obtained in the limit $`u\to\infty`$.

To attain it, prepare $`t`$ vacuum orbitals and $`m-t`$ independent orbitals of occupation $`mq/(m-t)`$. A Fourier change of basis spreads them uniformly across the $`m`$ physical bath modes, so each local marginal has occupation $`q`$. Undo the change of basis and swap the $`t`$ vacuum orbitals into the targets. Every operation preserves particle number. For $`t=0`$ the cost is zero. At $`q=0`$ the Gibbs test is already vacuum for any $`t`$. Exact channel replacement at $`q=0`$ has zero cost when $`t\le m`$ by swapping into the vacuum bath. When $`t\gt m`$, the fully occupied target input cannot empty into the smaller bath. For $`q=1`$ and $`t\gt 0`$ the Gibbs test and bath together occupy the full sector, so cooling is impossible.

## A population-inverted counterexample

The all-control equality for the Gibbs-input cooling task in the [main theorem](frontier.md) uses $`q\le1/2`$. At $`q=3/4`$, with two bath modes and required output occupation $`x=3/5`$ on input $`\tau_q`$, the optimal quadratic bath has entropy $`h(3/5)+h(9/10)=0.99809464\ldots`$ nats.

A number-preserving quadratic unitary makes the output target an orbital of the joint input. Its occupation is a convex combination of $`q`$ and the occupation $`\nu`$ of a normalized bath orbital. The independent Gibbs target has zero first moments, so the target-bath cross terms vanish. To reach $`x\lt q`$, the bath must have such an orbital with $`\nu\le x`$. Choose that orbital as the first bath mode. Number pinching leaves its occupation unchanged and can only raise the bath entropy. Subadditivity and the fixed mean $`2q`$ then give $`S(\rho_B)\le h(\nu)+h(2q-\nu)`$. The entropy upper bound is increasing for $`\nu\le q`$ in the feasible interval, by concavity of $`h`$. A product of the two natural modes with occupations $`x`$ and $`2q-x`$, delocalized over both sites, attains the bound at $`\nu=x`$.

Use instead a bath with weights $`(13,103,371,513)/1000`$ on the vacuum, two orthonormal balanced one-particle orbitals, and the filled state, respectively. Its mean particle number is $`3/2`$ and both local occupations are $`3/4`$. In joint sector one, put only the initially occupied target branch of the vacuum bath eigenvector in the target-occupied subspace. In sector two, use the initially occupied branch of the one-particle eigenvector of weight $`103/1000`$ and the initially empty branch of the filled bath eigenvector. Sector zero and sector three have fixed target occupation. This is a valid number-sector permutation and gives final occupation

```math
\tfrac34\,(13+103)/1000+513/1000=3/5.
```

The bath entropy is $`1.00086137\ldots`$ nats, which is larger at the same local energy. The sign can be checked in exact integer arithmetic. With both probability lists written over $`1000`$, the quadratic weights have numerators $`(40,60,360,540)`$. The entropy difference has the sign of

```math
40^{40}60^{60}360^{360}540^{540}-13^{13}103^{103}371^{371}513^{513}\gt 0.
```

Thus this interacting protocol uses strictly less initial correlation than every quadratic protocol for the specified Gibbs-input occupation test. Its output occupations on the pure inputs $`|0\rangle`$ and $`|1\rangle`$ are $`0.513`$ and $`0.629`$, respectively. Its uniform reset error is at least $`0.629`$.
