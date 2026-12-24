# Joint reset after noisy storage

How much of a register can a bath cool after each bath spin has almost forgotten its initial state? For a register of logarithmic size, the best joint reset has a Gaussian transition. The height of the transition is the fraction of the full entropy deficit available before storage.

## Model and result

Use the [joint reset model](joint-reset.md) with $`n`$ bath qubits and $`t`$ target qubits of the same positive gap. Set $`q=1/4`$, $`\tau=\mathrm{diag}(1-q,q)`$ and $`G_j=\tau^{\otimes j}`$. The supplied state $`\rho`$ is independent of the targets and their reference. Require every pair of bath sites to have state $`G_2`$. Write $`S`$ for von Neumann entropy and $`h_2`$ for binary entropy, both in bits. Fix the budget fraction $`\alpha`$ and charge the initial correlation

```math
n h_2(q)-S(\rho)\le \alpha n h_2(q),
\qquad 0\le\alpha\le1.
```

Storage acts independently on each bath spin with retention $`0\le r\le1`$. Its single-site channel and the stored state are

```math
\mathcal N_r(A)=rA+(1-r)\mathrm{Tr}(A)\tau,
\qquad \omega=\mathcal N_r^{\otimes n}(\rho).
```

The controller receives only the stored bath and the targets. It applies one total-number-preserving unitary and discards the bath. There is no intervention during storage, access to the environment, preparation label, extra auxiliary system or postselection.

For the resulting target channel $`\Lambda`$, let $`\mathcal R_0`$ denote replacement by $`|0^t\rangle`$. The half-diamond error $`\epsilon=\|\Lambda-\mathcal R_0\|_\diamond/2`$ charges a single error for the whole register, allowing any input entangled with a reference. Write $`\epsilon_n^*`$ for the minimum over admissible supplies and controllers.

Fix $`b\gt0`$ and a real $`x`$. Put

```math
t=\lfloor b\log_{4/3}n\rfloor,
\qquad u_n=\sqrt{2(1+b)\ln n}.
```

**Theorem.** If $`\sqrt n\,r-u_n\to x`$, then

```math
1-\epsilon_n^*\longrightarrow \alpha\Phi(x),
```

where $`\Phi`$ is the standard normal distribution function. A diagonal supply, one permutation within bath excitation sectors and a swap of two registers attain the limit. The permutation may be large. The resource bound concerns the supplied state and imposes no circuit size limit.

## Every controller gives a test on the stored bath

Test the channel on the thermal register $`G_t`$. Use target-first tensor order and write $`\Pi=|0^t\rangle\langle0^t|\otimes I_B`$. Pull the output vacuum test back through the controller $`U`$. With $`D=G_t^{1/2}\otimes I_B`$, the bath effect is

```math
E=\mathrm{Tr}_T(DU^\dagger\Pi U D).
```

Since $`0\le\Pi\le I`$ and $`\mathrm{Tr}_T(D^2)=I_B`$, this gives $`0\le E\le I_B`$. Its acceptance $`\mathrm{Tr}(E\omega)`$ is exactly the output vacuum probability on the thermal input. The ideal channel passes with certainty, so the definition of the error gives

```math
1-\epsilon\le\mathrm{Tr}(E\omega).
```

Number conservation fixes $`G_t\otimes G_n`$ because it is scalar on each total-number sector. Consequently

```math
\mathrm{Tr}(E G_n)=(3/4)^t
\in [n^{-b},(4/3)n^{-b}).
```

The [thermal testing theorem in Locally Thermal Memory](https://github.com/GoGoKo699/Locally-Thermal-Memory/blob/065cc574b71ac0a8bd7d5993f39a6ea1f34c21c1/science/rare-events.md) applies to every quantum supply with the pair marginals and initial entropy bound above. In this window any sequence of effects with $`\mathrm{Tr}(E G_n)=O(n^{-b})`$ has acceptance at most $`\alpha\Phi(x)+o(1)`$ on the stored states. Applying it to the pulled-back effects proves the upper bound, including for coherent baths and interacting controllers. The argument needs only the thermal weight of the effect. The sector ranks below belong to a particular construction.

## A supply with only linearly many possible words

Take the least $`d`$ with $`(4^d-1)/3\ge n`$. Choose $`n`$ distinct one-dimensional subspaces of $`\mathbb F_4^d`$, each represented by a vector $`v_i`$ whose first nonzero entry is one. For a uniform seed $`s\in\mathbb F_4^d`$ form the binary word

```math
Z_i(s)=\mathbf 1\{s\cdot v_i=0\}.
```

Any two chosen vectors are linearly independent. Their two dot products are uniform on $`\mathbb F_4^2`$, so each pair of bits has the required independent Bernoulli law. The number of seeds is $`4^d\lt 4(3n+1)`$. Repeated words retain their multiplicities.

Let $`P`$ denote the diagonal state of this word. Supply $`\rho=(1-\alpha)G_n+\alpha P`$. Both components have the prescribed pairs, and entropy concavity gives $`S(\rho)\ge(1-\alpha)n h_2(q)`$. The controller will use the same permutation for every seed and both components.

## Which strings should go to vacuum?

For a stored string $`y`$ write $`K(y)=\sum_i y_i`$ and $`v=q(1-q)`$. In sector $`K=k`$ exactly $`\binom{n-t}{k}`$ strings have their first $`t`$ bits zero. Sorting the sector by descending stored probability and sending this many leading strings to those positions maximizes the mass captured by such a permutation. Fix any tie order and complete each permutation bijectively.

We exhibit a set of strings that fits these counts and has large stored mass. Define

```math
a(c)=\frac{c-q}{\sqrt v},
\qquad T_z(y)=\frac{1}{\sqrt n}\sum_i a(z_i)a(y_i).
```

Call $`z`$ good when $`|K(z)-nq|\le n^{3/4}`$. Pair independence gives $`\mathrm{Var}(K(Z))=nv`$, so the probability of a bad seed is $`O(n^{-1/2})`$. Uniformly for good words,

```math
A_z=\frac1n\sum_i a(z_i)^2=1+O(n^{-1/4}).
```

Use the threshold $`h=u_n+(\ln n)^{-1/4}`$. Let $`F`$ be the event that $`T_z(Y)\ge h`$ for at least one good seed word. Conditional on the actual word $`z`$, the stored bits are independent with probabilities $`q+r(z_i-q)`$. Thus, for good $`z`$,

```math
\mathbb E[T_z\mid z]=\sqrt n\,r A_z=u_n+x+o(1),
```

```math
\mathrm{Var}(T_z\mid z)=A_z+O(r)=1+o(1).
```

The centered summands are bounded by $`C/\sqrt n`$. Their summed third absolute moments are $`O(n^{-1/2})`$, so the Berry–Esseen bound gives a uniform normal approximation. The actual word passes with probability $`\Phi(x)+o(1)`$. This alone gives a lower bound on the union event $`F`$.

Restrict to central sectors $`|k-nq|\le L\sqrt n`$ with $`L=\sqrt{\ln\ln n}`$ for large $`n`$. The independent noise preserves all thermal pairs. Under the stored projective component the discarded probability is at most $`v/L^2`$ by Chebyshev's inequality. Hence the central part of $`F`$ has probability at least $`\Phi(x)-o(1)`$ in that component.

## Why the strings fit in each central sector

Write $`Q`$ for the product law of $`G_n`$. It is uniform conditional on $`K=k`$. We need the fraction of a sector occupied by $`F`$, since a global probability bound alone could allow an overfilled sector.

For each good $`z`$, tilt $`Q`$ by the density $`e^{hT_z}/M_z`$, where $`M_z=\mathbb E_Q e^{hT_z}`$. Call the resulting law $`Q_z`$. Under $`Q`$ the terms of $`T_z`$ are independent, centered and bounded by $`C/\sqrt n`$. A third-order remainder bound on the log moment generating functions gives

```math
\ln M_z=\tfrac12 h^2 A_z+O(h^3/\sqrt n)
=\tfrac12 h^2+o(1).
```

Under $`Q_z`$ the bits remain independent. Their log odds shift by $`h a(z_i)/\sqrt{nv}`$, so their probabilities $`p_i`$ stay bounded away from zero and one. Fourier inversion for the integer count yields, uniformly in $`k,z`$,

```math
Q_z(K=k)\le\frac1{2\pi}\int_{-\pi}^{\pi}
\prod_i |1-p_i+p_i e^{iu}|\,du.
```

The square of each factor equals $`1-4p_i(1-p_i)\sin^2(u/2)`$. On this interval the product is bounded by $`e^{-cnu^2}`$ for a constant $`c\gt0`$. Thus the point mass is $`O(n^{-1/2})`$. On $`T_z\ge h`$ the reverse density is bounded by $`M_z e^{-h^2}`$, giving

```math
Q(T_z\ge h,K=k)
\le C n^{-1/2}e^{-h^2/2+o(1)}.
```

For a central $`k`$, Stirling's formula for the binomial mass gives

```math
Q(K=k)\ge c n^{-1/2}\exp(-C L^2).
```

Indeed, the exponent in Stirling's formula is minus $`n`$ times the Bernoulli relative entropy of $`k/n`$ against $`q`$ in nats. This divergence is $`O((k/n-q)^2)`$ near $`q`$. The two factors $`n^{-1/2}`$ cancel. Summing over the $`O(n)`$ seeds gives

```math
Q(F\mid K=k)\le C n\exp(-h^2/2+C L^2)=o(n^{-b}).
```

Here $`u_n^2/2=(1+b)\ln n`$, and the extra exponent $`u_n(\ln n)^{-1/4}`$ dominates $`L^2`$. This accounts for both parts of the threshold. The seed count costs a factor of order $`n`$ and the vacuum block occupies a fraction of order $`n^{-b}`$.

To see the latter directly, the available fraction in each central sector is

```math
\frac{\binom{n-t}{k}}{\binom nk}
=\prod_{j=0}^{t-1}\left(1-\frac{k}{n-j}\right)
=(3/4)^t(1+o(1)).
```

The log error is $`O(tL/\sqrt n+t^2/n)=o(1)`$ uniformly. Thus the central part of $`F`$ fits for all sufficiently large $`n`$. Sorting captures at least its probability, which is at least $`\alpha\Phi(x)-o(1)`$ under the full stored mixture.

Finally swap the first $`t`$ bath qubits with the targets. The permutation followed by these swaps is one allowed unitary. For every target-reference input, the output after discarding the bath is the diagonal block state tensored with the original reference marginal. If the block has vacuum mass $`p`$, its trace distance to vacuum is $`1-p`$, also the exact half-diamond error of this replacement channel. This proves the lower bound on $`1-\epsilon_n^*`$ and completes the theorem.

## A finite check with 21 bath spins

Take $`n=21`$, $`t=10`$, $`r=3/4`$ and a budget fraction $`\alpha=1/2`$. Use all 21 projective points in dimension three. The zero seed gives the all-ones word. Each of the 21 projective lines has five points and occurs for three nonzero seeds. For this finite example let $`a`$ be the actual mixing weight of $`P`$, leaving $`1-a`$ for $`G_{21}`$.

For an output set $`W`$ of $`k`$ excited spins write $`j_L=|W\cap L|`$. With common denominator $`64\cdot16^{21}`$, the numerator of its probability in the stored projective component is

```math
13^k3^{21-k}
+3\sum_L 13^{j_L}3^{5-j_L}15^{16-k+j_L}.
```

The transition numerators from input one to outputs one and zero are 13 and 3. From input zero they are 1 and 15. The thermal component stays constant within each sector. Take the largest $`\binom{11}{k}`$ numerators in each sector and call their total divided by the denominator $`p_P`$. The swap gives vacuum mass $`(1-a)(3/4)^{10}+a p_P`$.

The entropy floor is $`21 h_2(1/4)/2\approx8.51842031`$ bits. To calculate the input entropy start from the product weights scaled by $`1-a`$, then add $`3a/64`$ to each line and $`a/64`$ to the all-ones word. The [standalone verifier](../verification/check_storage.py) checks all 210 pairs, the total probability, the sector counts and the following values.

| Projective weight | Initial entropy in bits | Attained joint vacuum mass |
| --- | --- | --- |
| $`1/2`$ | 11.73691686 | 0.284251629869363 |
| $`37/50`$ | 8.54096772 | 0.393661925146111 |
| $`3/4`$ | 8.39955639 | Exceeds the correlation budget |

The first two rows give lower bounds on the finite optimum over all supplies and controllers. Both rely on the precise choice of seeds and points. Deleting the zero seed would change each occupation in the projective component to $`15/63`$. Repeating a ray would give that pair joint excitation probability $`1/4`$ in the same component, where independence requires $`1/16`$.
