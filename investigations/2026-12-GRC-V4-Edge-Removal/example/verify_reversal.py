"""Follow a middle bond through two four-tick writes of the closed A_PC profile.

Read alongside ../2026-12-GRC-V4-Edge-Removal.md. The ordinary equations
are in ../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md,
H.4.2 and H.5, with h=4. The reversal rule is Series 06-00, §§4–5. This example
covers the four-site path and the two pairs left by its middle cut. It uses
the Python standard library. Run without -O so the scientific checks execute.
"""

from dataclasses import dataclass
from fractions import Fraction
from math import ceil, floor
from typing import NamedTuple


class Bounds:
    """Closed rational enclosure rounded outward to a 512-bit binary grid.

    The first writer multiplies two very small flats. Six decimal places
    would lose even the *sign* used to exclude contact at the next query.
    """

    scale = 2**512

    def __init__(self, lo, hi=None):
        hi = lo if hi is None else hi
        assert lo <= hi
        self.lo = Fraction(floor(lo * self.scale), self.scale)
        self.hi = Fraction(ceil(hi * self.scale), self.scale)

    @staticmethod
    def of(x):
        return x if isinstance(x, Bounds) else Bounds(x)

    def __add__(self, other):
        y = self.of(other)
        return Bounds(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __neg__(self):
        return Bounds(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -self.of(other)

    def __rsub__(self, other):
        return self.of(other) + -self

    def __mul__(self, other):
        y = self.of(other)
        ends = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return Bounds(min(ends), max(ends))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = self.of(other)
        assert y.lo > 0 or y.hi < 0
        return self * Bounds(1 / y.hi, 1 / y.lo)

    def square(self):
        ends = (self.lo**2, self.hi**2)
        return Bounds(0 if self.contains(0) else min(ends), max(ends))

    def contains(self, value):
        return self.lo <= value <= self.hi

    def midpoint(self):
        return float((self.lo + self.hi) / 2)  # Only for displaying a result.


def exp_negative(x):
    """Enclose exp(x) for -1 ≤ x ≤ 0 by consecutive alternating partial sums."""
    x = Bounds.of(x)
    assert -1 <= x.lo <= x.hi <= 0
    term = total = Bounds(1)
    for k in range(1, 150):
        term = term * x / k
        previous = total
        total = total + term
        if k % 2 and max(abs(term.lo), abs(term.hi)) <= Fraction(2, Bounds.scale):
            return Bounds(total.lo, previous.hi)
    raise ArithmeticError("could not bound the exponential at this precision")


class Edge(NamedTuple):
    tail: int
    head: int
    tail_port: int
    head_port: int


# Site numbers in the paper start at 1. In these lists they start at 0.
PATH = (Edge(1, 0, 1, 1), Edge(1, 2, 4, 1), Edge(3, 2, 1, 4))
PAIRS = (PATH[0], PATH[2])
EPSILON = Fraction(1, 2**64)
CHARGE = 258 * EPSILON
TICKS = 4
RHO = exp_negative(Fraction(-TICKS, 32))


@dataclass
class State:
    edges: tuple
    stock: list
    log_w: list
    history: list


def cold_state(units):
    return State(PATH, [Bounds(n * EPSILON) for n in units],
                 [Bounds(0) for _ in PATH], [[Bounds(0) for _ in PATH] for _ in PATH])


def difference(stock, edges):
    return [stock[e.tail] - stock[e.head] for e in edges]


def divergence(current, edges):
    """B J with a positive sign at the tail: subtract this from stock per tick."""
    out = [Bounds(0) for _ in range(4)]
    for flow, e in zip(current, edges):
        out[e.tail] += flow
        out[e.head] -= flow
    return out


def dot(row, vector):
    return sum(a * b for a, b in zip(row, vector))


def solve(matrix, rhs):
    """Small positive-definite Hodge solve by ordinary elimination."""
    rows = [r[:] + [x] for r, x in zip(matrix, rhs)]
    for i, row in enumerate(rows):
        pivot = row[i]
        assert pivot.lo > 0
        rows[i] = [value / pivot for value in row]
        for j in range(len(rows)):
            if j != i:
                factor = rows[j][i]
                rows[j] = [a-factor*b for a, b in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def hodge(state):
    return [[int(i == j) + z/2 for j, z in enumerate(row)]
            for i, row in enumerate(state.history)]


def check_state(state):
    """Unit references, exclusive ports, stock, positive mobility and bounded Z.

    PSD follows from construction: Z starts at zero, each writer is a
    positive mixture with a Gram matrix, and the cut takes a principal block.
    Consequently H = I + Z/2 is positive definite on both wirings.
    """
    assert state.edges in (PATH, PAIRS)
    slots = [(e.tail, e.tail_port) for e in state.edges]
    slots += [(e.head, e.head_port) for e in state.edges]
    assert len(set(slots)) == len(slots) and all(1 <= p <= 9 for _, p in slots)
    assert all(0 <= c.lo <= c.hi <= 4 for c in state.stock) and sum(state.stock).contains(CHARGE)
    # W = exp(log_w) by definition. Every writer below gives log_w ≤ 0.
    assert all(w.hi <= 0 and w.lo >= Fraction(-1, 100) for w in state.log_w)
    for i, row in enumerate(state.history):
        assert sum(max(abs(z.lo), abs(z.hi)) for z in row) < Fraction(1, 64)
        for j, z in enumerate(row):
            mirror = state.history[j][i]
            assert (z.lo, z.hi) == (mirror.lo, mirror.hi)
            if set(state.edges[i][:2]).isdisjoint(state.edges[j][:2]):
                assert z.lo == z.hi == 0


def loads(stock, currents, edges):
    """Each occupied port row here contains one bond, so its W cancels out
    of the weighted mean. Empty rows contribute zero, as in Appendix H.4.2.
    """
    rows = [[Bounds(0) for _ in range(3)] for _ in stock]
    used_rows = set()
    for e in edges:
        for i, j, port in ((e.tail, e.head, e.tail_port), (e.head, e.tail, e.head_port)):
            r = (port - 1) // 3
            assert (i, r) not in used_rows
            used_rows.add((i, r))
            rows[i][r] = stock[j] - stock[i]
    result = []
    for e, current in zip(edges, currents):
        contrasts = sum((x-y).square() for x, y in zip(rows[e.tail], rows[e.head]))
        load = (stock[e.tail] + stock[e.head] + contrasts + current.square()) / 65536
        assert 0 <= load.lo <= load.hi < Fraction(1, 100)  # The 1/2 mobility floor is inactive.
        result.append(load)
    return result


@dataclass
class Read:
    current: list
    flat: list


def read(state):
    """Use H for geometry, and diag(W)+Z/2 for the resource pressure."""
    check_state(state)
    w = [exp_negative(value) for value in state.log_w]
    drops = difference(state.stock, state.edges)
    pressure_flux = [mobility*d + dot(row, drops)/2
                     for mobility, d, row in zip(w, drops, state.history)]
    neighbor = divergence(pressure_flux, state.edges)
    # s(c)=−6+11c−6c²+c³. The constant −6 cancels on every edge.
    pressure = [c*(11+c*(c-6))-n/64 for c, n in zip(state.stock, neighbor)]
    baseline = [mobility*g/1024 for mobility, g in zip(w, difference(pressure, state.edges))]
    target = [exp_negative(-x) for x in loads(state.stock, baseline, state.edges)]
    theta = [(old-new)/(old+new) for old, new in zip(w, target)]
    current = [base/(1-th/4) for base, th in zip(baseline, theta)]
    flat = solve(hodge(state), [th*j/2 for th, j in zip(theta, current)])
    return Read(current, flat)


def ordinary(state, incoming):
    """Use one incoming current for continuity. Mobility uses the post-write
    stock and the same current. Persistent history uses the incoming flat.
    """
    outflow = divergence(incoming.current, state.edges)
    stock = [c - TICKS*d for c, d in zip(state.stock, outflow)]
    driver = loads(stock, incoming.current, state.edges)
    logs = [RHO*old - (1-RHO)*load for old, load in zip(state.log_w, driver)]
    history = []
    for i, edge in enumerate(state.edges):
        row = []
        for j, other in enumerate(state.edges):
            shared = len(set(edge[:2]) & set(other[:2]))  # |B|ᵀ|B| counts common endpoints.
            source = incoming.flat[i] * incoming.flat[j] * shared / 4
            row.append(RHO*state.history[i][j] + (1-RHO)*source)
        history.append(row)
    result = State(state.edges, stock, logs, history)
    check_state(result)
    return result


def exclude_growth(state):
    """On a tree the two arm-flow inner products are entries of H⁻¹. Each
    pair here points both toward or both away from its common site, so the
    cross term is the adjacent inverse entry itself. Negative excludes contact
    for *every* port pair on those arms. See the interface-contact paper §2.
    """
    if state.edges == PAIRS:
        return  # Two one-bond components have no two-arm route.
    assert state.edges == PATH  # Degrees 1,2,2,1 also exclude all nine-port sparks.
    unit_middle = [Bounds(0), Bounds(1), Bounds(0)]
    column = solve(hodge(state), unit_middle)
    assert column[0].hi < 0 and column[2].hi < 0


def cut_middle(state):
    """Restrict the edge data in this role. Every site keeps its full stock."""
    keep = (0, 2)
    result = State(PAIRS, state.stock[:], [state.log_w[i] for i in keep],
                   [[state.history[i][j] for j in keep] for i in keep])
    check_state(result)
    return result


def reverses(old, fresh):
    product = old * fresh
    if product.hi < 0:
        return True
    if product.lo >= 0:
        return False  # Includes an exactly zero read at either end of the write.
    raise ArithmeticError("the current bounds do not decide reversal")


def decide(state, reset, incoming, fresh):
    """After empty growth, mark strict reversals across the completed write.

    Our only possible mark is the middle edge. Both endpoints retain another
    arm; no site can retire. More general marked sets need the full rule.
    """
    exclude_growth(state)
    marked = [e for e, old, new in zip(state.edges, incoming.current, fresh.current)
              if reverses(old, new)]
    if not marked:
        return state, reset, "hold"
    assert state.edges == PATH and marked == [PATH[1]]
    live_cut, reset_cut = cut_middle(state), cut_middle(reset)
    assert live_cut.stock == state.stock and reset_cut.stock == reset.stock
    read(live_cut)
    reset_read = read(reset_cut)
    assert all(j.lo == j.hi == 0 for j in reset_read.current)
    return live_cut, reset_cut, "cut"


def cross_transfer(state, incoming):
    """Net amount entering sites 1 and 2, as a sum over crossing bonds only.
    Contributions within either pair cancel exactly by incidence.
    """
    left = {0, 1}
    return sum((TICKS * (int(e.head in left) - int(e.tail in left)) * j
                for e, j in zip(state.edges, incoming.current)), Bounds(0))


def matched_write(held, released):
    """Start at the tick-4 query and change only whether its cut commits."""
    amounts = []
    for state in (held, released):
        incoming = read(state)
        after = ordinary(state, incoming)
        read(after)
        amount = cross_transfer(state, incoming)
        direct = sum(after.stock[:2]) - sum(state.stock[:2])
        assert (direct - amount).contains(0)
        amounts.append(amount / EPSILON)
    kept, cut = amounts
    assert Fraction("0.20227630436420") < kept.lo <= kept.hi < Fraction("0.20227630436421")
    assert cut.lo == cut.hi == 0
    return kept, cut


def trajectory(units, expected):
    live = cold_state(units)
    reset = cold_state([Fraction(258, 4)]*4)
    check_state(reset)
    middle = PATH[1]
    incoming = read(live)
    signs = [incoming.current[1] * 1024 / EPSILON]
    print(f"Starting stock / ε: {units}")
    print(f"  tick 0: middle current × 1024/ε = {signs[0].midpoint():+.9f}")
    for tick, prediction in zip((4, 8), expected):
        before_query = ordinary(live, incoming)
        fresh = read(before_query)
        live, reset, action = decide(before_query, reset, incoming, fresh)
        assert action == prediction
        if middle in before_query.edges:
            value = fresh.current[before_query.edges.index(middle)] * 1024 / EPSILON
            signs.append(value)
            print(f"  tick {tick}: middle current × 1024/ε = {value.midpoint():+.9f}, {action}")
        else:
            print(f"  tick {tick}: middle bond absent, {action}")
        if tick == 4 and action == "cut":
            kept, cut = matched_write(before_query, live)
            print(f"  next four ticks: left-pair gain / ε = {kept.midpoint():.13f} held, {cut.midpoint():g} cut")
        incoming = read(live) if action == "cut" else fresh
    assert live.edges == reset.edges == PAIRS
    return signs


def main():
    early = trajectory([1, 65, 64, 128], ("cut", "hold"))
    later = trajectory([5, 69, 60, 124], ("hold", "cut"))
    # Independently recorded native reads rounded to 9 decimals. All arithmetic
    # above used enclosures, including the much smaller signs deciding contact.
    for values, expected in ((early, ("8.968750000", "-51.782733917")),
                             (later, ("96.718750000", "28.469066620", "-28.455308455"))):
        for value, reference in zip(values, expected):
            half_last_place = Fraction(1, 2 * 10**9)
            assert value.lo > Fraction(reference) - half_last_place
            assert value.hi < Fraction(reference) + half_last_place


if __name__ == "__main__":
    main()
