"""Finite checks of the calibrated qutrit arguments. Run with Python 3.11+."""

from decimal import Decimal as D, getcontext
from itertools import product
from math import ceil, exp, floor, log, prod, sqrt

getcontext().prec = 65


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def cycle(m, c):
    """Compare edge sums from integer types with the two-path work identity."""
    q = 10**8
    p = 2 * q + 1
    alpha = D(p) / q + D(1) / (2 * q * q)
    delta = D(1) / (q * q)
    actual = alpha + c * delta
    # d = (-p, q), e = (-2, 1). Choose enough sites for all 2m types.
    n = 10 * q
    x = [(5 * q - 2 * i, 1 + i) for i in range(m)]
    y = [(i - 2 * p, j + 2 * q) for i, j in x]
    states = x + y[::-1]
    require(len(set(states)) == 2 * m, "repeated cycle type")
    require(all(min(i, j, n - i - j) >= 0 for i, j in states), "invalid type")
    energy = [i + actual * j for i, j in states]
    logp = [-en + delta * k[1] for en, k in zip(energy, states)]
    weight = [(val - logp[0]).exp() for val in logp]

    def work(destination):
        return sum(w * (energy[i] - energy[destination(i)]) for i, w in enumerate(weight))

    raw = work(lambda i: (i + 1) % (2 * m))
    pairs = work(lambda i: 2 * m - 1 - i)
    t = delta * q
    h = 2 * (actual * q - p)
    step = actual - 2
    score, along = 2 * t - h, delta - step
    formula = (step * ((score + along).exp() - 1)
               * sum((i * along).exp() for i in range(m - 1))
               + h * (score.exp() - ((m - 1) * along).exp()))
    require(abs(raw - formula) < D("1e-50"), "edge totals")
    normalized = raw / (m * t**2)
    swapped = pairs / (m * t**2)
    require(abs(normalized - (1 - 4 * c * c / m)) < D("3e-6"), "cycle coefficient")
    require(abs(swapped - (1 - 4 * c * c)) < D("3e-6"), "pair coefficient")
    return normalized, swapped


def paths():
    """Count full tiles by their bases and independently by point assignment."""
    m, j, qp, pp = 5, 3, 2, 3
    region = set(product(range(-110, 101), range(-40, 61)))
    tiles = []
    for a, b in region:
        if b % (m * j * qp) < j * qp:
            tile = {(a - i * j * pp, b + i * j * qp) for i in range(m)}
            if tile <= region:
                tiles.append(tile)
    covered = set().union(*tiles)
    require(len(covered) == m * len(tiles) > 0, "tile overlap")
    for a, b in region:
        offset = (b // (j * qp)) % m
        full = all((a - s * j * pp, b + s * j * qp) in region
                   for s in range(-offset, m - offset))
        require(full == ((a, b) in covered), "tile membership")
    return len(tiles)


def entropy_extension():
    """Check central agreement and spectral order on the entire type grid."""
    n, alpha, delta = 48, (1 + sqrt(5)) / 2, .01
    center = n * exp(-alpha + delta) / (1 + exp(-1) + exp(-alpha + delta))
    t = sqrt(1 / (24 * delta))
    grid = [(i + alpha * j, j) for j in range(n + 1) for i in range(n - j + 1)]
    central = [(en, j) for en, j in grid if abs(j - center) <= t]
    last = float("-inf")
    for en, j in sorted(grid):
        f = min(delta * (k - center) + abs(en - ref) / 2 for ref, k in central)
        f = max(-delta * t, min(delta * t, f))
        if abs(j - center) <= t:
            require(abs(f - delta * (j - center)) < 1e-12, "central fit")
        require(en / 2 - f >= last - 1e-12, "order")
        last = en / 2 - f
    return len(grid)


def transport(c):
    """Check exact integer multiplicity slack for a rounded mean source."""
    delta, m, target = .025, 24, .65
    z = 1 + exp(-1) + exp(-2)
    p0, p1, p2 = 1 / z, exp(-1) / z, exp(-2) / z
    residual = 1 / (1 / p0 + 4 / p1 + 1 / p2)
    covariance = p2 * (2 - p1 - 2 * p2)
    n = ceil(m * m / (residual * delta**2))
    q = round(m * m / delta)
    w = exp(-2 + (1 - c) * delta)
    zc = 1 + exp(-1) + w
    i, j = round(n * exp(-1) / zc), round(n * w / zc)
    estimate = 1 - (i + 2 * j - n * (p1 + 2 * p2)) / (n * delta * covariance)
    ell = ceil(2 * q - m * m * (target / 2 - estimate))
    source = n - i - j, i, j
    destination = n - i - j - ell + q, i + ell, j - q
    require(min(destination) >= 0 and sum(destination) == n, "invalid target")
    # g(destination)/g(source), evaluated with cancellation before multiplying.
    num = den = 1
    for a, b in zip(source, destination):
        if a > b:
            num *= prod(range(b + 1, a + 1))
        else:
            den *= prod(range(a + 1, b + 1))
    require(num > den * (4 * m * m + 2), "capacity margin")
    drop = (2 + c * delta) * q - ell
    require(drop > m * m / 4, "actual drop")
    return log(num) - log(den), drop


def run():
    for m in (1, 8, 80):
        for c in map(D, ("-1", "-0.5", "0", "0.25", "0.5", "1")):
            val, pair = cycle(m, c)
            if m == 80 and abs(c) == 1:
                print(f"c={int(c):+d}, rescaled cycle {val:.8f}, pairs {pair:.8f}")
    print("Whole paths:", paths())
    print("Ordered types:", entropy_extension())
    for c in (-1, 0, 1):
        slack, drop = transport(c)
        print(f"c={c:+d}, log multiplicity ratio {slack:.4f}, drop {drop:.4f}")
    print("Calibrated work checks passed.")


if __name__ == "__main__":
    run()
