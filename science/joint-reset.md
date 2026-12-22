# The exact cost of resetting a register

A joint error allowance lets several targets fail together. One optimal bath has a block of orbitals that is completely empty with the required probability. Conditional on any excitation in that block, all its nonempty occupation strings have Gibbs weights at a common auxiliary temperature.

## Task and feasibility

Use the [supplied-bath model](assumptions-and-context.md) with $`m`$ bath sites and $`t\ge 1`$ target qubits of the same gap. The targets may be entangled with a reference. After one unitary conserving total number and discarding the bath, the channel must be within half-diamond distance $`x\in[0,1]`$ of replacing the **entire** register by vacuum. The bath has each marginal $`\tau_q=\mathrm{diag}(1-q,q)`$ and costs $`C=m h(q)-S(\rho_B)`$ nats, with $`h`$ binary entropy.

If $`t\gt m`$, a fully excited input cannot reach vacuum, so only error one is feasible. Otherwise the minimum feasible error and the first error with zero cost are

```math
x_{\min}=\max\{0,1-m(1-q)/t\},
\qquad x_0=1-(1-q)^t.
```

Indeed, on the fully excited input the final target number has mean at most $`tx`$ and the bath holds at most $`m`$ excitations. Thus $`mq+t\le m+tx`$. At zero cost the bath is a Gibbs product. Testing the targets at the same occupation leaves the whole product fixed and gives error at least $`x_0`$. Swapping with $`t`$ bath sites attains that error.

At $`q=0`$ or $`q=1`$ these bounds coincide. They also coincide for $`m=t=1`$. The remaining discussion assumes $`0\lt q\lt1`$ and $`1\le t\le m`$ with distinct bounds.

## Finite formula

For $`x_{\min}\le x\le x_0`$, set $`p=1-x`$. Choose the unique $`w\in[q,1]`$ satisfying

```math
mq=(m-t)w+x\frac{tw}{1-(1-w)^t}.
```

The fraction is the mean of a binomial count given that it is positive. It increases strictly for $`t\ge 2`$ in the interior, since its derivative with respect to log odds equals the conditional variance. For one target it is constant. The right side starts at most at $`mq`$ and ends at least there, with strict increase under the stated conditions.

Write $`G_w=\tau_w^{\otimes t}`$ and $`\nu_w`$ for its distribution conditioned on nonvacuum. The minimum initial correlation is

```math
C_*=m h(q)-(m-t)h(w)-h(x)-x S(\nu_w).
```

Evaluate the entropy from $`t h(w)=h(g)+(1-g)S(\nu_w)`$, where $`g=(1-w)^t`$. For $`t=1`$ this gives the [one-qubit cost](frontier.md). For $`x=0`$ it gives the [exact register cost](witnesses-and-extensions.md#cooling-several-targets-exactly). Above $`x_0`$ the minimum stays zero.

## Attainment

Start in an orbital basis with $`m-t`$ independent modes of occupation $`w`$. The remaining $`t`$ have joint distribution

```math
R=p|0^t\rangle\langle0^t|+x\nu_w
```

independent of the spectators. This product across blocks has entropy $`m h(q)-C_*`$ and mean number $`mq`$. Apply the number-preserving fermionic rotation induced by the single-particle Fourier matrix. Its entries have squared modulus $`1/m`$, so each diagonal entry of the rotated one-body occupation matrix is the average $`q`$. Commutation with total number makes each one-site marginal diagonal. This is the supplied bath.

Undo the rotation and exchange the block with the register. Adjacent Givens elimination of each successive column from the bottom up needs at most $`m(m-1)/2`$ two-mode rotations plus on-site phases. With the block beside the targets, at most $`t^2`$ adjacent exchanges interchange the two blocks while keeping their internal order. Ordinary qubit SWAPs conserve number. Fermionic exchanges also suffice because the incoming block is diagonal and tracing the outgoing register labels kills all terms with distinct old target strings. The output including any reference is $`R\otimes\rho_{\mathrm{ref}}`$, with exact joint error $`x`$. No preparation label, postselection or extra cold system is used. The cost counts the supplied state, with preparation work priced separately.

## Converse and equality

For interior error use target input $`G_w`$. Let $`\Pi`$ project onto output target vacuum with the bath unrestricted. Write $`\sigma=U(G_w\otimes\rho_B)U^\dagger`$ and $`p'=\mathrm{Tr}(\Pi\sigma)\ge p`$. Every allowed unitary fixes $`\Gamma=\tau_w^{\otimes(m+t)}`$. Thus

```math
D(\sigma\Vert\Gamma)
=D(\rho_B\Vert\tau_w^{\otimes m})
=C+m D(\tau_q\Vert\tau_w).
```

The last step uses only the prescribed mean because the logarithm of the Gibbs product is affine in total number. Reweight the two outcomes of the vacuum test in the comparison state,

```math
\Omega=\Gamma\left(\frac p g\Pi+
\frac{x}{1-g}(I-\Pi)\right).
```

This is $`R\otimes\tau_w^{\otimes m}`$ and is exactly the output of the construction on the chosen test. Expanding relative entropy against these two commuting references for both the actual and constructed outputs gives

```math
C-C_*=D(\sigma\Vert\Omega)
+(p'-p)\ln\frac{p(1-g)}{xg}.
```

Both terms are nonnegative since $`p\gt g`$ by $`x\lt x_0`$ and $`w\ge q`$. This proves optimality for arbitrary interacting unitaries and even for baths with initial energy coherence. At the lower endpoint take interior tolerances decreasing to it. The cost formula is continuous there, and the displayed construction still works, including when $`w=1`$.

The identity also fixes the spectrum of **every** interior optimizer. Equality forces $`\sigma=\Omega`$. Multiplying $`G_w\otimes\rho_B=U^\dagger\Omega U`$ by $`\Gamma^{-1}`$ on the left and using the distinct reweighting factors gives $`U^\dagger\Pi U=I_t\otimes P`$ for a bath projector $`P`$ commuting with bath number $`N_B`$. Here $`I_t`$ acts on the whole target register. Taking the trace weighted by $`z`$ to the total number gives, for every $`z\gt0`$,

```math
(1+z)^t\mathrm{Tr}(P z^{N_B})=(1+z)^m.
```

Consequently $`P`$ selects exactly $`\binom{m-t}{k}`$ vectors in bath sector $`k`$. Conjugating within sectors takes it to the projector onto an empty block of $`t`$ orbitals. The same conjugation takes the bath state to the product across blocks used above, because its two spectral weights relative to the Gibbs product are fixed. All optimizers thus share their total-number distribution. The physical one-site marginals remain an independent requirement on the choice of basis.

When $`t`$ grows proportionally to $`m`$, the two outcomes can differ in bath occupation by order $`m`$. The [fluctuation bound](fluctuations.md) determines the cost of limiting this difference even for protocols that only approach optimality.
