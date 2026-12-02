# The exact correlation cost of one-qubit reset

Let $`m\ge2`$ bath qubits and one target qubit have the same gap. Each bath qubit has Gibbs excitation $`0\lt q\lt 1`$. The bath may be correlated. It is initially independent of the target and its reference. Let $`C`$ denote the bath's total correlation in nats, as defined in [the model](assumptions-and-context.md).

Uniform reset with error at most $`x`$ is feasible exactly when $`x\ge\max(0,mq-(m-1))`$. For feasible $`x\le q`$, set $`y=(mq-x)/(m-1)`$. The minimum $`C`$ is

```math
\boxed{C_m(x)=m h(q)-h(x)-(m-1)h(y)},\qquad
h(p)=-p\ln p-(1-p)\ln(1-p).
```

At $`x\ge q`$ the minimum is zero. For $`0\lt q\le1/2`$, the same minimum also applies if one asks only for final target excitation at most $`x`$ on the Gibbs input $`\tau_q`$. The lower bound allows every joint energy-conserving unitary. An extraction circuit using $`m-1`$ nearest-neighbor Givens rotations followed by one exchange reaches the bound for the full reset channel.

## Lower bound

Write $`n_S=|1\rangle\langle1|`$ and $`N_B=\sum_{j=1}^{m}n_j`$. The total occupation $`n_S+N_B`$ is conserved. A half-diamond error at most $`x`$ implies target excitation at most $`x`$ on every input, by measuring the final excitation. We use a diagonal test state $`\tau_r`$ and specify its occupation $`r`$ below.

### Sort each energy sector

Dephase the bath in the eigenspaces of $`N_B`$. This preserves its local Gibbs marginals, its mean occupation $`mq`$, and the tested final excitation for every allowed unitary. Its entropy can only increase. It therefore suffices to bound the entropy of the dephased bath.

Let $`d_k=\binom{m}{k}`$, with $`d_k=0`$ outside $`0\le k\le m`$. Diagonalize the dephased bath in each occupation sector using a fixed basis. The input vectors in total sector $`k`$ are the bath eigenvectors of occupation $`k`$ tensored with target $`|0\rangle`$, and those of occupation $`k-1`$ tensored with target $`|1\rangle`$. Their weights are the corresponding bath eigenvalues multiplied by $`1-r`$ and $`r`$. The projector onto output target $`|1\rangle`$ has rank $`d_{k-1}`$ in the sector.

The minimum expectation of a rank-$`d_{k-1}`$ projector is the sum of the $`d_{k-1}`$ smallest input weights. Indeed, in the input eigenbasis the projector has diagonal entries in $`[0,1]`$ whose sum is $`d_{k-1}`$. Assigning unit weight to the smallest entries minimizes this linear functional and is itself a projector. A sector unitary can assign these selected vectors to the excited-target subspace. Thus whenever any unitary gives tested excitation at most $`x`$, there is a sector sort giving at most $`x`$ whose selection is diagonal in the chosen product eigenbasis.

On bath sector $`k`$, let $`Q_k`$ select the bath eigenvectors assigned an excited output for input target $`|0\rangle`$, and let $`R_k`$ do the same for input target $`|1\rangle`$. These are commuting projectors on sector $`k`$. Set $`r_k=\mathrm{rank}Q_k`$ and $`s_k=\mathrm{rank}R_k`$. The output rank in total sector $`k+1`$ gives

```math
r_{k+1}+s_k=d_k\qquad(0\le k\le m),
\qquad r_0=r_{m+1}=0.
```

The effective bath observable for the tested excitation is $`K=\bigoplus_{k=0}^m K_k`$, with $`K_k=(1-r)Q_k+rR_k`$. In particular $`\mathrm{Tr}(\rho_B K)\le x`$ for the selected sort.

### Bound the partition function

For fugacity $`z\gt 0`$ and penalty $`v\gt 0`$, define

```math
Z=\mathrm{Tr}e^{(\ln z)N_B-vK},\qquad
a=1-e^{-(1-r)v},\qquad b=1-e^{-rv}.
```

Since $`Q_k`$ and $`R_k`$ commute, within sector $`k`$ the exponential of $`-vK_k`$ is exactly $`(I-aQ_k)(I-bR_k)`$. Let

```math
D=(1+z)^m,\qquad A=\sum_k z^k r_k,\qquad B=\sum_k z^k s_k.
```

The rank relation gives $`B=D-A/z`$. The rank of each intersection $`Q_k R_k`$ is at most the smaller of the two ranks. As both $`a`$ and $`b`$ are positive,

```math
Z\le D-aA-bB+ab\min(A,B).
```

The right-hand side is piecewise linear in $`A`$ with a junction at $`A=B=zD/(1+z)`$. Its slope on $`A\le B`$ is $`-a(1-b)+b/z`$. Its slope on $`A\ge B`$ is $`-a+b(1-a)/z`$. Consequently, it is maximized at the junction whenever

```math
\frac{1-e^{-rv}}{e^{(1-r)v}-1}\le z\le
\frac{e^{rv}-1}{1-e^{-(1-r)v}}.
```

Under these inequalities the partition function satisfies

```math
Z\le (1+z)^{m-1}(1+z e^{-v}).
```

### Choose the fugacity and penalty

For $`0\lt x\lt q`$ and $`y\lt 1`$, choose

```math
z=\frac{y}{1-y},\qquad v=\ln\frac{y}{1-y}-\ln\frac{x}{1-x}.
```

Whenever the slope conditions hold, apply the Gibbs variational bound with the normalized state $`e^{(\ln z)N_B-vK}/Z`$. Since the bath has mean number $`mq`$ and tested excitation at most $`x`$,

```math
S(\rho_B)\le \ln Z-mq\ln z+vx
\le h(x)+(m-1)h(y).
```

Subtracting this bound from $`m h(q)`$ gives the claimed cost.

### Uniform reset

Take the test occupation to be $`r=y`$. Write $`f(s)=\ln(1+ze^s)`$. The slope conditions, after multiplying their positive denominators, are equivalent to

```math
f(0)-f(-v)\le r v\le f(v)-f(0).
```

Both follow from convexity of $`f`$ because $`f'(0)=z/(1+z)=y`$. This proves the bound for every $`0\lt q\lt 1`$ when $`x\gt 0`$ and $`y\lt 1`$. At any feasible lower endpoint with $`x=0`$ or $`y=1`$, apply the bound at interior tolerances decreasing to that endpoint and use continuity. At $`x=q`$ the bound is $`C\ge0`$.

For the feasibility condition, take the target input $`|1\rangle`$. The completely filled bath sector has probability at least $`mq-(m-1)`$, since its occupation is $`m`$ and every other sector has occupation at most $`m-1`$. Together with an excited target it lies in the unique sector of total occupation $`m+1`$, where any allowed unitary acts by a phase. The output excitation is at least that probability. The construction below attains the floor.

### Cooling the Gibbs input

For $`0\lt q\le1/2`$ the cost lower bound also holds when the only test is $`r=q`$. Since $`y\ge q`$, one has $`z\ge q/(1-q)`$. Using $`1-e^{-qv}\le qv`$ and $`e^{(1-q)v}-1\ge(1-q)v`$ proves the lower inequality on $`z`$.

For the upper inequality, denote its right-hand side by $`z_0`$, and define

```math
y_0=\frac{z_0}{1+z_0},\qquad x_0=\frac{z_0e^{-v}}{1+z_0 e^{-v}}.
```

The exponential inequalities also give $`z_0\ge q/(1-q)`$, hence $`y_0\ge q`$. Direct substitution yields

```math
x_0+y_0=1-\frac{\sinh((1/2-q)v)}{\sinh(v/2)}\ge 2q.
```

The last inequality uses convexity of $`\sinh`$ on the nonnegative axis and $`0\le 1-2q\le1`$. Therefore $`x_0+(m-1)y_0\ge mq`$. At fixed $`v`$, both fractions defining $`x_0`$ and $`y_0`$ increase strictly with $`z_0`$. Their counterparts evaluated at $`z`$ equal $`x`$ and $`y`$, and $`x+(m-1)y=mq`$. This proves $`z\le z_0`$.

The same entropy inequality now applies to the fixed Gibbs input. The endpoint claims follow by the same continuity argument.

## Attainment by nearest-neighbor exchange

In the occupation description, start with one mode in $`\tau_x`$ and $`m-1`$ modes in $`\tau_y`$. Use a number-conserving fermionic mode rotation to send the first one-particle basis vector to the flat vector $`u=(1,\ldots,1)/\sqrt m`$. Its action on the orthogonal subspace can be arbitrary. The prepared bath has one-body occupation matrix

```math
F=yI+(x-y)uu^\dagger.
```

Each site has occupation $`y+(x-y)/m=q`$. The bath commutes with $`N_B`$, so each site's off-diagonal entry is zero and its state is exactly $`\tau_q`$. The bath entropy is $`h(x)+(m-1)h(y)`$ by unitarity.

On the bath chain, first rotate sites $`m-1,m`$ so the component of $`u`$ at site $`m`$ vanishes. Rotate $`m-2,m-1`$ next, and continue to sites $`1,2`$. This is $`m-1`$ Givens rotations and sends $`u`$ to the first site. The induced many-body rotations are generated by nearest-neighbor fermionic hopping terms. In the spin occupation basis, the Jordan–Wigner strings cancel on these adjacent bonds. The inverse of this sequence is also an explicit preparation circuit for the supplied bath given the independent $`x`$ and $`y`$ modes.

Place the target beside bath site 1. After extraction, this bath site is in $`\tau_x`$ and is independent of the other bath sites. An iSWAP with the target transfers each occupation label to the other site, with phases confined to the occupation basis. Because the bath mode is diagonal, tracing out the old target occupation erases every off-diagonal input term and leaves output $`\tau_x`$ for either input occupation label. With any reference $`R`$, the output on the target and reference is $`\tau_x\otimes\rho_R`$. Its distance to the vacuum replacement channel is exactly $`\tfrac12\|\tau_x-|0\rangle\langle0|\|_1=x`$ in half-diamond norm.

Extraction and the final iSWAP use at most $`m`$ nearest-neighbor two-site rotations. The bath rotation uses $`m-1`$ additional rotations if it is carried out on site after supplying the independent $`x`$ and $`y`$ modes. At $`x=q`$ the bath may be the Gibbs product and the target can be replaced with one iSWAP.
