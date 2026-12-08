"""Which new socket does a current load, and which daughter inherits a later bond?

Run with Python 3. Part 1 starts at a single eligible parent's fresh current
read. Part 2 uses the recorded refills between the third satellites of A and C.
The accompanying README identifies the source of each input.
"""

from fractions import Fraction
from itertools import permutations


def port(row, column):
    """The nine-port chart is numbered along each row, starting with 1."""
    return 3 * (row - 1) + column


def column(number):
    """An old bond keeps its port number and goes to this numbered satellite."""
    return (number - 1) % 3 + 1


def spine_ports(hand):
    """Core-to-satellite ports in satellite order. See GRC9v4, Appendix A.6.1."""
    if hand not in (-1, 1):
        raise ValueError("the two hands are -1 and +1")
    return tuple(port(row, 1 + (row - 1 + hand) % 3) for row in (1, 2, 3))


def driving_current(hand, currents, *, exchange=False):
    """Total signed load on one complete wiring in common current units.

    On satellite b, new socket (b,c) feels old current (c,b) under the
    direct coupling. The exchanged coupling loads it from the other free
    mode instead. Diagonal sockets are occupied by inherited edges.
    """
    total = 0
    for satellite, socket in enumerate(spine_ports(hand), start=1):
        mode = column(socket)
        if exchange:
            mode = 6 - satellite - mode  # The three distinct indices sum to six.
        old_port = port(mode, satellite)
        total += currents.get(old_port, 0)
    return total


def decision(currents, *, exchange=False):
    """The paper's P_I is the negative hand's load minus the positive hand's.

    Supply signed currents INTO the parent by port number. A missing entry
    means exactly zero current on that occupied port. Use exact values.
    """
    score = driving_current(-1, currents, exchange=exchange)
    score -= driving_current(+1, currents, exchange=exchange)
    if score > 0:
        return score, -1
    if score < 0:
        return score, +1
    return score, None  # The chosen policy defers on a proved tie.


def refill_sockets(founder_hand):
    """Tick 8. Reconstruct the socket forced by the recorded g6 donor row."""
    # A.s3 and C.s3 each inherited the third column, including the g6 arm
    # at port 9. Their tick-4 spines occupy the same additional socket.
    inherited = {3, 6, 9}
    occupied = inherited | {spine_ports(founder_hand)[2]}
    (vacancy,) = sorted({7, 8, 9} - occupied)

    # The g2 and g4 socket pairs are observed inputs. Each tuple lists
    # the A.s3 end first. These are three births, one through each donor.
    return {"g2": (1, 1), "g6": (vacancy, vacancy), "g4": (5, 4)}


def follow_refill(founder_hand):
    """Tick 12. Apply the boundary map to the two ends of each old bond."""
    daughters = {}
    for donor, (a_port, c_port) in refill_sockets(founder_hand).items():
        daughters[donor] = (column(a_port), column(c_port))
    return daughters


def tree_pressure_drops(shift):
    """Neighbor minus parent pressure in units of (w + z/2)/64, Appendix A."""
    # Site 0 is the parent. Its nine neighbors are labelled by parent port.
    stocks = [1] * 10
    bonds = [(0, neighbor) for neighbor in range(1, 10)]
    for neighbor in (2, 3, 4, 6, 7, 8):
        middle = len(stocks)
        leaf = middle + 1
        transfer = shift if neighbor == 2 else 0
        stocks.extend([1 + transfer, 1 - transfer])
        bonds.extend([(neighbor, middle), (middle, leaf)])
    assert len(stocks) == 22 and len(bonds) == 21 and sum(stocks) == 22

    # L C sums the stock differences from a site to each of its neighbors.
    # All ten inner stocks are 1, so their on-site pressures cancel in a
    # comparison. mu_neighbor - mu_parent is proportional to LC_parent - LC_neighbor.
    laplacian = [0] * len(stocks)
    for left, right in bonds:
        contrast = stocks[left] - stocks[right]
        laplacian[left] += contrast
        laplacian[right] -= contrast
    return {p: laplacian[0] - laplacian[p] for p in range(1, 10)}


def main():
    # Each new column is used once, and each satellite's own column is
    # already occupied. Exhaust the six column permutations on three rows.
    legal = set()
    for columns in permutations((1, 2, 3)):
        if all(row != col for row, col in enumerate(columns, start=1)):
            legal.add(tuple(port(row, col) for row, col in enumerate(columns, start=1)))
    assert legal == {spine_ports(-1), spine_ports(+1)}

    # The entries below are multiples of a common small positive current.
    # The final case loads all six off-diagonal ports; each triple sums to 12.
    loaded_tie = {2: 1, 3: 3, 4: 4, 6: 2, 7: 9, 8: 5}
    cases = [
        ("In at port 2", {2: 1}, (1, -1)),
        ("Out at port 2", {2: -1}, (-1, +1)),
        ("Zero current", {}, (0, None)),
        ("Six unequal inward currents", loaded_tie, (0, None)),
    ]
    for label, currents, expected in cases:
        score, hand = decision(currents)
        assert (score, hand) == expected
        outcome = "defer" if hand is None else f"hand {hand:+d}, spine {spine_ports(hand)}"
        print(f"{label}: score {score:+d}, {outcome}")
    score, hand = decision({2: 1}, exchange=True)
    assert (score, hand) == (-1, +1)
    print(f"In at port 2, exchanged coupling: hand {hand:+d}, satellite 2 uses port {spine_ports(hand)[1]}")

    print("\nParent's nine pressure drops on the 22-site tree, scaled by 64/(w + z/2):")
    for shift in (Fraction(1, 64), Fraction(-1, 64)):
        drops = tree_pressure_drops(shift)
        assert drops == {p: shift if p == 2 else 0 for p in range(1, 10)}
        print(f"  stock transfer {shift}: " + ", ".join(str(drop) for drop in drops.values()))

    for label, hand, expected_pairs in (("fixed", -1, 111), ("signed-current", +1, 112)):
        sockets = refill_sockets(hand)
        daughters = follow_refill(hand)
        print(f"\n{label}, founder hand {hand:+d}:")
        for donor, (a, c) in daughters.items():
            print(f"  via {donor}: sockets {sockets[donor]} -> A.s3.s{a} and C.s3.s{c}")
        local_duplicates = len(daughters) - len(set(daughters.values()))
        # Across the saved graph, 114 bonds and two other double bonds are
        # archived observations. One copy beyond the first counts as a duplicate.
        site_pairs = 114 - 2 - local_duplicates
        assert site_pairs == expected_pairs
        print(f"  {local_duplicates} duplicate here, {site_pairs} distinct pairs on the graph")


if __name__ == "__main__":
    main()
