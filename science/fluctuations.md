# What energy fluctuations buy

The [optimal finite bath](joint-reset.md) can have the same thermal marginal at every site while its energy per site takes two macroscopically different values. How much initial correlation is needed if the supply cannot sustain those fluctuations?

## A sharp cost at every variance budget

Fix $`0\lt q\lt1`$, joint half-diamond tolerance $`0\lt x\lt1`$ and $`p=1-x`$. Let $`t/m\to a`$ with $`0\lt a\lt1-q`$. This regime leaves room for perfect reset. Impose the asymptotic condition

```math
\limsup_{m\to\infty}\frac{\mathrm{Var}(N_B)}{m^2}\le V.
```

Here $`V\ge0`$ and the energy variance is $`\Delta^2\mathrm{Var}(N_B)`$. In particular, $`V=0`$ permits ordinary fluctuations of order $`\sqrt m`$ in the energy. Define

```math
d_*=\min\!\left\{\frac{a q}{1-pa},\sqrt{\frac{V}{px}}\right\},
```

```math
v=\frac{q-xd_*}{1-a},\qquad u=q+p d_*.
```

Every admissible sequence satisfies $`\liminf C/m\ge c(V)`$, and a sequence with this limiting cost exists, where

```math
c(V)=h(q)-p(1-a)h(v)-x h(u).
```

The parameter $`d_*`$ is the difference between two conditional mean bath occupations per site. The first component has $`t`$ empty orbitals. The second component can use all $`m`$ orbitals. Increasing their mean separation lets both sets of occupied orbitals approach the same effective temperature.

## Achieving the bound without a label

Use the formulas with the actual ratio $`a_m=t/m`$ in place of $`a`$ for all sufficiently large sizes. In the basis before the [Fourier rotation](joint-reset.md#attainment), supply the mixture

```math
p\left(|0^t\rangle\langle0^t|\otimes\tau_v^{\otimes(m-t)}\right)
+x\tau_u^{\otimes m}.
```

After rotation every site has occupation $`p(1-a_m)v+xu=q`$. The same inverse rotation and exchange work in both components. The replacement error is $`x[1-(1-u)^t]\le x`$. Only the mixture is supplied. The controller never learns the component.

The conditional numbers are binomial and their means differ by $`m d_*`$. Total variance is $`pxm^2 d_*^2+O(m)`$. The entropy lies between the average component entropy and that average plus $`h(p)`$, by conditioning on the binary label in this diagonal basis. Dividing by $`m`$ gives the claimed limit.

## A bound for arbitrary interactions

Work at finite size, writing $`a_m=t/m\lt1-q`$ and $`V_m=\mathrm{Var}(N_B)/m^2`$. Compute $`d_*,v,u`$ using $`a_m,V_m`$. Then $`0\lt u\le v\lt1`$. Test the device with target input $`\tau_v^{\otimes t}`$. Pinch the initial bath by total number. This keeps the mean, variance and vacuum probability because the test is diagonal and the unitary conserves total number. Pinching raises or preserves bath entropy, so an upper bound after pinching suffices.

Let $`\lambda_i`$ be the pinched eigenvalues, $`k_i`$ their excitation numbers and $`A_i`$ the success probabilities on the corresponding eigenvectors. Include zero eigenvalues when counting dimensions. The weighted success probability $`P=\sum_i\lambda_i A_i`$ is at least $`p`$. Put $`b_i=pA_i/P`$. This fractional assignment gives mass exactly $`p`$ to success without changing the protocol. For $`z_r=r/(1-r)`$, Gibbs invariance gives

```math
\sum_i b_i z_v^{k_i}
\le\sum_i A_i z_v^{k_i}
=(1+z_v)^{m-t}.
```

Indeed, dividing the coefficients $`z_v^{k_i}`$ by $`(1+z_v)^m`$ gives the eigenvector probabilities of a Gibbs bath at occupation $`v`$. With the chosen target input the vacuum probability is then $`(1-v)^t`$.

Split the bath index distribution into $`P_s(i)=\lambda_i b_i/p`$ and $`P_f(i)=\lambda_i(1-b_i)/x`$. Write their means of $`k_i/m`$ as $`q_s=q-xd`$ and $`q_f=q+pd`$. Total variance gives $`pxd^2\le V_m`$. Let $`L_i=-\ln\lambda_i`$ on the positive support. Relative entropy of $`P_s`$ against normalized weights $`b_i z_v^{k_i}`$ gives

```math
\mathbb E_s L\le -\ln p
+(m-t)\ln(1+z_v)-m q_s\ln z_v.
```

To see this explicitly, write $`Z_s=\sum_i b_i z_v^{k_i}`$. On the positive support, the log ratio is $`\ln\lambda_i-\ln p+\ln Z_s-k_i\ln z_v`$. The factors $`b_i`$ cancel and $`\ln Z_s\le(m-t)\ln(1+z_v)`$. Similarly compare $`P_f`$ with weights $`(1-b_i)z_u^{k_i}`$ whose sum is at most $`(1+z_u)^m`$. This gives

```math
\mathbb E_f L\le -\ln x
+m\ln(1+z_u)-m q_f\ln z_u.
```

The pinched entropy equals $`p\mathbb E_s L+x\mathbb E_f L`$. Substituting the conditional means bounds the original entropy per site by

```math
\frac{h(p)}m +p(1-a_m)h(v)+x h(u)
+px(d-d_*)\ln(z_v/z_u).
```

If the variance term fixes $`d_*`$, then $`d\le d_*`$ and the logarithm is nonnegative. Otherwise $`v=u`$ and the correction vanishes. Passing to the limit uses continuity and the decrease of $`c(V)`$ up to saturation. Indeed the derivative of the weighted entropy with respect to the separation is $`px\ln(z_v/z_u)`$, strictly positive until the two occupations agree.

## Three distinct costs

Write $`c_{\mathrm{exact}}=h(q)-(1-a)h(q/(1-a))`$ for the [zero-error density](witnesses-and-extensions.md#cooling-several-targets-exactly).

- **Unrestricted baths.** At or above $`V_*=px[aq/(1-pa)]^2`$, the density is $`h(q)-(1-pa)h(q/(1-pa))`$. A sequence approaching this cost must have $`\liminf\mathrm{Var}(N_B)/m^2\ge V_*`$, since any smaller subsequential bound costs strictly more.
- **Baths with subquadratic number variance.** The optimum at $`V=0`$ is $`p c_{\mathrm{exact}}`$. The two components in the construction have equal mean energy but different entropies.
- **Number-conserving fermionic Gaussian baths.** The optimum is $`c_{\mathrm{exact}}`$ for every fixed $`x\lt1`$, even with arbitrary interacting control.

For the last assertion, a number-conserving fermionic Gaussian bath has density proportional to $`\exp(-\sum_{ij} K_{ij} c_i^\dagger c_j)`$ for Hermitian $`K`$, or is a limit of these states. Diagonalizing $`K`$ by a single-particle unitary factors the state into independent Bernoulli occupations in its orbital basis. Deterministic occupations are included by taking limits. Its number variance is at most $`m/4`$. The variance of $`L`$ is also $`O(m)`$, since an orbital of occupation $`r`$ contributes $`r(1-r)\ln^2 z_r`$, bounded with value zero by continuity at deterministic endpoints. No pinching is needed. Repeat the success bound with fixed test occupation $`v=q/(1-a_m)`$. For any variable $`Y`$ on the bath eigenvectors, Cauchy–Schwarz and $`\mathbb E b_i^2\le p`$ imply $`|\mathbb E_s Y-\mathbb E Y|\le\sqrt{\mathrm{Var}(Y)/p}`$. Applying this to $`k_i/m`$ and $`L_i`$ gives

```math
q_s=q+O(m^{-1/2}),\qquad
\mathbb E_s L=S(\rho_B)+O(\sqrt m).
```

Hence $`S(\rho_B)\le (m-t)h(v)+O(\sqrt m)`$. Emptying the first $`t`$ orbitals and using this $`v`$ for the rest attains the limit at zero error. The restriction concerns the **supplied bath state**. A mixture of Gaussian baths may leave this class.

For $`q=0.30`$, $`a=0.50`$ and $`x=0.25`$, the three costs in order are **0.178147, 0.205769 and 0.274358 nats per bath site**. Saturation requires $`V\ge 0.0108`$. These limits concern fixed joint error and a strictly interior ratio. At zero error the exact construction already has linear number variance. At error one the product bath suffices. The [finite theorem](joint-reset.md) covers other register sizes without an added variance constraint.
