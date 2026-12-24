# How a rare bath event becomes a reset

[30 milestones](MILESTONES.md) · [Noisy reset](../science/noisy-reset.md) · [Finite checks](../verification/README.md) · [Thermodynamics supplement](LOSTAGLIO_BRIDGE.md)

Suppose a controller can rearrange bath strings only within a fixed excitation count. Which strings should it move to the positions where the first ten spins are empty? How much does that help if the targets arrive entangled with a reference?

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), Cambridge University Press, 2018. Section numbers refer to the author's manuscript. The readings below connect a test on a single input to a guarantee on the entire reset channel.

## One input bounds every reset

Read §3.1 on distinguishing states and §§3.3.2–3.3.3 on comparing channels with a reference. The desired channel replaces all $`t`$ targets by vacuum. If the half-diamond error is $`\varepsilon`$, a vacuum measurement must succeed with probability at least $`1-\varepsilon`$ on every input.

Choose the target input to be the Gibbs product at excitation probability $`q=1/4`$. Write $`\tau=\mathrm{diag}(3/4,1/4)`$. Fix the controller and vary the stored bath. The output vacuum probability is then a binary test on the bath. Its **size** is the probability of vacuum when the bath itself is $`\tau^{\otimes n}`$. A number-preserving unitary leaves the common Gibbs product unchanged, so the size is $`(3/4)^t`$.

For ten targets this gives about **5.63%**. For $`t=\lfloor b\log_{4/3}n\rfloor`$ with fixed $`b\gt0`$, the size is of order $`n^{-b}`$. This is the point where the upper bound for [noisy reset](../science/noisy-reset.md) becomes a question about rare events.

## Count the places where a block is empty

Use §4.3 on majorization and [M04–M06](MILESTONES.md#m04-charge-sectors-and-their-dimensions). In the shell of $`k`$ excitations, $`\binom{n}{k}`$ strings are available and $`\binom{n-t}{k}`$ have an empty first block. For $`n=21`$, $`t=10`$ and $`k=5`$, these counts are 20,349 and 462. Moving the 462 largest probabilities to those positions maximizes the vacuum weight in this shell. Any pair in the wrong order can be exchanged to increase that weight.

Repeat the sorting in every shell. For a diagonal bath, exchange the first block with the targets and discard the bath. If the block was in state $`R`$, the resulting state of targets and reference is $`R\otimes\rho_{\mathrm{ref}}`$. Its trace distance from the ideal output equals the total nonvacuum probability of $`R`$. This proves the channel guarantee in [M10](MILESTONES.md#m10-reset-error-with-a-reference) even when the old target state was entangled.

## A bath with thermal pairs

Take a uniform seed in $`\mathbb F_4^3`$. Each site asks whether a particular nonzero linear form of the seed vanishes. Two forms that differ by a nonzero scalar ask the same question, so take one representative of each class. There are $`(4^3-1)/3=21`$ sites. Any two chosen forms are linearly independent. Of the 64 seeds, exactly four give two occupied sites for a specified pair. Check that the other three outcomes have counts 36, 12 and 12 for 00, 01 and 10.

Mix this projective distribution with the thermal product, giving it weight $`a`$. Both components have the same thermal pair marginals. During storage each site independently retains its value with probability $`r=3/4`$ and otherwise draws a fresh thermal bit. Hence the probability of observing a one is $`13/16`$ for an occupied input and $`1/16`$ for an empty input.

For a budget of half the thermal entropy, the [finite calculation](../verification/README.md) gives the following **attained** joint vacuum probabilities after sorting and exchanging the block.

| Projective weight $`a`$ | Vacuum probability |
| --- | --- |
| $`1/2`$ | 0.284251629869363 |
| $`37/50`$ | 0.393661925146111 |

The same ordering works for both mixtures because the thermal product gives equal probabilities within each shell. The calculation certifies these two protocols. The optimization over all baths and controllers is a separate question.

## Why the entropy budget enters the limit

Use §5.2 on entropy. Write $`S_2`$ for von Neumann entropy in bits and $`h_2`$ for binary entropy in bits. The noisy problem constrains the initial deficit by

```math
n h_2(q)-S_2(\rho_B)\le \alpha n h_2(q),
\qquad 0\le\alpha\le1.
```

Multiply both sides by $`\ln 2`$ to compare with the inventory in nats in [M12](MILESTONES.md#m12-inventory-and-formation-work). Entropy concavity certifies $`a=\alpha`$ immediately. The projective component itself has positive entropy, so checking the full mixture can allow a larger finite weight, as in the second row above.

The upper bound also allows coherent baths. A short random record of Pauli measurements is used in the proof to approximate the stored state by a mixture of products. Theorem 5.38, quantum Pinsker's inequality, turns a small relative entropy into a small trace distance, controlling every vacuum test. Retaining the mixed conditional one-site states keeps track of how much entropy each branch carries. Only almost pure branches can contribute appreciably to a rare hit in the transition window, and their total weight is at most $`\alpha+o(1)`$.

For the matching construction, search the projective list for likely words after storage. In a typical shell the fraction of empty-block positions is about $`(3/4)^t`$. The [proof](../science/noisy-reset.md) fits the hits into those positions. The true word passes with a probability governed by a normal tail. Writing $`\Phi`$ for the standard normal cumulative distribution function and $`\varepsilon_{\mathrm{opt}}`$ for the least half-diamond error gives

```math
\sqrt n\,r-\sqrt{2(1+b)\ln n}\to x
\quad\Longrightarrow\quad
1-\varepsilon_{\mathrm{opt}}\to\alpha\Phi(x).
```

At the center of the window the limit is $`\alpha/2`$. The two finite probabilities above use a specified small register and retention. The limit describes a sequence of growing registers with changing retention.
