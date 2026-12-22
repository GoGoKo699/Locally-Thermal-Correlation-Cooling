"""Finite checks for joint reset and limiting costs, using only the standard library."""
from math import comb, fsum, isclose, log, sqrt
from random import Random


def check(a, b):
    if not isclose(a, b, abs_tol=3e-10, rel_tol=3e-10):
        raise AssertionError((a, b))


def entropy(ps):
    return -fsum(p * log(p) for p in ps if p)


def h(p):
    return entropy((p, 1 - p))


def gibbs(n, r):
    return [r**k * (1 - r)**(n - k) for k in (i.bit_count() for i in range(1 << n))]


def tilt(m, t, q, x):
    """Solve the fixed-mean equation, including the saturated endpoint."""
    low, high = q, 1.
    for _ in range(64):
        y = (low + high) / 2
        if (m-t)*y + x*t*y/(1-(1-y)**t) < m*q:
            low = y
        else:
            high = y
    return high


def sorted_vacuum(m, t, bath, r):
    """Largest test success under any sector unitary by direct rank sorting."""
    sectors = [[] for _ in range(m+t+1)]
    for j, target_prob in enumerate(gibbs(t, r)):
        for i, bath_prob in enumerate(bath):
            sectors[i.bit_count()+j.bit_count()].append(bath_prob*target_prob)
    return fsum(fsum(sorted(row, reverse=True)[:comb(m, k)])
                for k, row in enumerate(sectors) if k <= m)


def finite():
    count = 0
    for m in range(1, 8):
        for t in range(1, m+1):
            for q in (.1, .375, .5, .75, .9):
                floor = max(0, 1-m*(1-q)/t)
                free = 1-(1-q)**t
                for frac in (0, .25, .7, 1):
                    x = floor + frac*(free-floor)
                    w = q if t == m == 1 else tilt(m, t, q, x)
                    if frac == 0 and m*q >= m-t and m > 1:
                        w = 1.
                    incoming = gibbs(t, w)
                    g = incoming[0]
                    block = [1-x] + [x*z/(1-g) for z in incoming[1:]]
                    bath = [z*b for z in gibbs(m-t, w) for b in block]
                    check(fsum(bath), 1.)
                    check(fsum(i.bit_count()*b for i, b in enumerate(bath)), m*q)
                    check(sorted_vacuum(m, t, bath, w), 1-x)
                    cost = m*h(q)-entropy(bath)
                    check(cost, m*h(q)-(m-t)*h(w)-h(x)-x*(t*h(w)-h(g))/(1-g))
                    if frac == 1:
                        check(cost, 0.)
                    if 0 < g < 1 and 0 < x < 1:
                        # Independent Gibbs-relative lower bound from a binary test.
                        db = (1-x)*log((1-x)/g) + x*log(x/(1-g))
                        dq = q*log(q/w)+(1-q)*log((1-q)/(1-w))
                        check(cost, db-m*dq)
                    count += 1
    return count


def parameters(q, a, p, cap):
    x = 1-p
    gap = min(a*q/(1-p*a), sqrt(cap/(p*x)))
    v, u = (q-x*gap)/(1-a), q+p*gap
    return gap, v, u


def split_checks():
    """Test the two conditional entropy bounds on independent sector permutations."""
    rng = Random(8101)
    count = 0
    for m in range(2, 7):
        for t in range(1, m):
            a = t/m
            pairs = [[] for _ in range(m+1)]
            for i in range(1 << m):
                for j in range(1 << t):
                    k = i.bit_count()+j.bit_count()
                    if k <= m:
                        pairs[k].append((i, j))
            for _ in range(24):
                # Tilt a random full-support orbital spectrum towards low filling.
                raw = [b*(.5+rng.random()) for b in gibbs(m, (1-a)/2)]
                lam = [b/fsum(raw) for b in raw]
                q = fsum(b*i.bit_count()/m for i, b in enumerate(lam))
                if q >= 1-a:
                    continue
                var = fsum(b*(i.bit_count()/m-q)**2 for i, b in enumerate(lam))
                wins = [ij for k, row in enumerate(pairs)
                        for ij in rng.sample(row, comb(m, k))]
                by_input = [0.] * (1 << t)
                for i, j in wins:
                    by_input[j] += lam[i]
                # Every diagonal input must have this success for the test.
                p = .9*min(by_input)
                if p == 0:
                    continue
                x = 1-p
                gap, v, u = parameters(q, a, p, var)
                scores = [0.] * len(lam)
                target = gibbs(t, v)
                for i, j in wins:
                    scores[i] += target[j]
                check(fsum(b*s for b, s in zip(gibbs(m, v), scores)), (1-v)**t)
                norm = fsum(b*s for b, s in zip(lam, scores))
                ps = [b*s/norm for b, s in zip(lam, scores)]
                pf = [(b-p*y)/x for b, y in zip(lam, ps)]
                means = []
                for dist, mass, r, n in ((ps, p, v, m-t), (pf, x, u, m)):
                    mean = fsum(i.bit_count()*b for i, b in enumerate(dist))
                    means.append(mean/m)
                    surprise = -fsum(z*log(b) for z, b in zip(dist, lam))
                    bound = -log(mass)-n*log(1-r)-mean*log(r/(1-r))
                    assert surprise <= bound+1e-10
                d = means[1]-means[0]
                assert p*x*d*d <= var+1e-10
                extra = p*x*(d-gap)*log(v*(1-u)/(u*(1-v)))
                assert extra <= 1e-10
                assert entropy(lam)/m <= h(p)/m+p*(1-a)*h(v)+x*h(u)+extra+1e-10
                count += 1
    assert count > 200
    return count


def supply_checks():
    """Enumerate the variable-variance mixtures and Gaussian surprisal variance."""
    cases = 0
    for m in (4, 6, 8, 10):
        t = m//2
        a = t/m
        q, p, x = .3, .75, .25
        for cap in (0, .0027, .0108, .02):
            gap, v, u = parameters(q, a, p, cap)
            empty = gibbs(m-t, v) + [0.] * (2**m-2**(m-t))
            full = gibbs(m, u)
            mix = [p*s+x*f for s, f in zip(empty, full)]
            check(fsum(mix), 1.)
            check(fsum(i.bit_count()*b for i, b in enumerate(mix)), m*q)
            check(fsum(mix[1 << (m-t):]), x*(1-(1-u)**t))
            var = fsum(b*(i.bit_count()-m*q)**2 for i, b in enumerate(mix))
            check(var, p*(m-t)*v*(1-v)+x*m*u*(1-u)+p*x*(m*gap)**2)
            average = p*entropy(empty)+x*entropy(full)
            assert average-1e-10 <= entropy(mix) <= average+h(p)+1e-10
            for distribution, r, n in ((empty, v, m-t), (full, u, m)):
                mean = entropy(distribution)
                variance = fsum(b*(log(b)+mean)**2 for b in distribution if b)
                check(variance, n*r*(1-r)*log(r/(1-r))**2)
            cases += 1
    return cases


def example():
    q, a, p = .3, .5, .75
    x = 1-p
    threshold = p*x*(a*q/(1-p*a))**2
    check(threshold, .0108)
    costs = []
    for j in range(33):
        cap = threshold*j/16
        gap, v, u = parameters(q, a, p, cap)
        check(p*(1-a)*v + x*u, q)
        check(p*x*gap**2, min(cap, threshold))
        costs.append(h(q)-p*(1-a)*h(v)-x*h(u))
    assert all(c >= d-1e-12 for c, d in zip(costs, costs[1:]))
    check(costs[-1], h(q)-(1-p*a)*h(q/(1-p*a)))
    exact = h(q)-(1-a)*h(q/(1-a))
    check(costs[0], p*exact)
    assert costs[-1] < costs[0] < exact
    return f"{costs[-1]:.6f}, {costs[0]:.6f}, {exact:.6f}"


if __name__ == "__main__":
    print(f"{finite()} finite frontiers, {split_checks()} sector permutation tests")
    print(f"{supply_checks()} mixtures and their Gaussian components")
    print(f"Costs per bath site in nats (unrestricted, concentrated, Gaussian): {example()}")
