"""Compare keeping, releasing, and refunding the bond from the formation paper.

Run with Python 3 anywhere in a checkout of this repository. The public
bond-formation companion supplies the exact same starting state and ordinary
Candidate C beat, including its variable-reference read. The cut is a proposed
edit at the instant of birth, before any ordinary write on the triangle.

Read alongside ../2026-12-GRC-V4-Edge-Removal.md and the preceding papers:
../../2026-12-GRC-V4-Bond-Formation/2026-12-GRC-V4-Bond-Formation.md, §§2–4;
../../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md, §2.
"""

import argparse
import json
import sys
from fractions import Fraction as F
from pathlib import Path


investigations = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(investigations / "2026-12-GRC-V4-Bond-Formation" / "example"))
import verify_bond_formation as formation


def release_newborn(triangle):
    """Keep the original two bonds and their principal block of history."""
    assert triangle.ports == formation.PATH + (((0, 2), (2, 2)),)
    return formation.State(
        ports=triangle.ports[:2],
        resources=triangle.resources.copy(),
        references=triangle.references[:2],
        history=[row[:2] for row in triangle.history[:2]],
    )


def measure(state):
    """Read the three-site triangle and advance this wiring by one ordinary beat."""
    arm_u = formation.distance_squared(state, [1, -1, 0])
    arm_v = formation.distance_squared(state, [0, -1, 1])
    endpoint = formation.distance_squared(state, formation.ENDPOINTS)
    cross = (arm_u + arm_v - endpoint) / 2
    assert arm_u == arm_v and cross < arm_u   # All four drawings are isosceles.

    # Contact §2: for c<0 the supports end on the base, on opposite sides
    # of its midpoint. For equal arms they lie at ±c/sqrt(R_uv) from it.
    # With c≥0 here the supports meet. Squaring keeps the calculation rational.
    gap_squared = 4 * cross**2 / endpoint if cross < 0 else F(0)

    # Track exactly the original two-arm donor. Its third coordinate is zero
    # when the newborn is present. In these states q is an eigenvector of Z.
    # A debit t qqᵀ therefore reduces its eigenvalue by t ||q||², with no
    # effect on perpendicular directions. General donors need the range test
    # in the formation paper, Appendix A.
    q = formation.DONOR + [0] * (len(state.ports) - 2)
    q_squared = formation.dot(q, q)
    zq = formation.apply(state.history, q)
    eigenvalue = formation.dot(q, zq) / q_squared
    assert zq == [eigenvalue * value for value in q] and eigenvalue >= 0
    slots = {slot for edge in state.ports for slot in edge}

    beat = formation.ordinary_beat(state)
    return dict(arm_u=arm_u, arm_v=arm_v, cross=cross, R_uv=endpoint,
                gap_squared=gap_squared, donor_amount=eigenvalue / q_squared,
                ports_free=slots.isdisjoint({(0, 2), (2, 2)}),
                material=formation.accounts(state)["material"],
                current=beat["current"], post=beat["post"],
                writer_source=beat["writer_source"])


def parallel_edge_bound():
    """Check the separate unit-reference Candidate A example in the appendix.

    Nine parallel edges at distinct ports give nine unit contributions to
    structural conductance and an endpoint cost of 1/9. Eight remain after
    the cut. In this example we may choose their target history zI within
    the profile bound; each then contributes 1+z/2. This tests the sharp
    infimum of the structural bound, with no claim that a writer selects z.
    """
    cap = F(1, 64)
    bound = F(9, 8) / (1 + cap / 2)
    assert bound == F(48, 43)
    ratios = []
    for z in [F(0), cap / 2, cap * F(63, 64)]:
        occupied = F(1, 9)
        released = 1 / (8 * (1 + z / 2))
        ratios.append(released / occupied)
    assert ratios[0] > ratios[1] > ratios[2] > bound
    return bound, ratios


def run():
    path = formation.prepared_path()
    query = formation.path_query(path)
    triangle = formation.build_target(path, query)
    cut = release_newborn(triangle)

    # For the refund comparison we know exactly what was spent in this
    # single-route birth. Return that debit to its two actual arms.
    q = formation.DONOR
    amount = query["amount"]
    restored_history = formation.plus(cut.history, formation.outer(q, q), amount)
    refund = formation.State(cut.ports, cut.resources.copy(),
                             cut.references.copy(), restored_history)
    assert refund == path and cut.ports == path.ports
    assert cut.resources == path.resources and cut.references == path.references
    assert cut.history == [[amount, -amount], [-amount, amount]]

    rows = {name: measure(state) for name, state in
            [("original", path), ("formed", triangle), ("bare_cut", cut), ("refund", refund)]}
    old, born, bare = rows["original"], rows["formed"], rows["bare_cut"]
    assert rows["refund"] == old
    assert old["ports_free"] and not born["ports_free"] and bare["ports_free"]
    assert [r["R_uv"] for r in (old, born, bare)] == [F(512, 257), F(256, 129), 2]
    assert [r["arm_u"] for r in (old, born, bare)] == [F(256, 257), F(32960, 33153), F(513, 514)]
    assert [r["cross"] for r in (old, born, bare)] == [0, F(64, 33153), -F(1, 514)]
    assert old["gap_squared"] == born["gap_squared"] == 0
    assert bare["gap_squared"] == F(1, 132098)
    assert old["donor_amount"] == amount == F(1, 256)
    assert bare["donor_amount"] == born["donor_amount"] == 0
    assert old["material"] == born["material"] == F(257, 128)
    assert bare["material"] == born["material"] - amount
    assert old["post"][2] < bare["post"][2] < born["post"][2]
    assert bare["post"] == [F(7421587, 2300928), F(247555, 82176), F(6355225, 2300928)]

    # The held reset was uniform with zero history before formation. Its
    # target acquired the new reference but had no donor debit of its own.
    # Restriction alone thus restores the old reset path in both comparisons.
    reset_triangle = formation.State(triangle.ports, formation.RESET_STOCK.copy(),
                                     triangle.references.copy(), formation.diagonal([F(0)] * 3))
    reset_path = release_newborn(reset_triangle)
    assert reset_path.history == formation.diagonal([F(0)] * 2)
    reset_beat = formation.ordinary_beat(reset_path)
    assert reset_beat["post"] == formation.RESET_STOCK and reset_beat["current"] == [0, 0]

    bound, ratios = parallel_edge_bound()
    # The newborn in Candidate C has reference 1/256. The unit-reference
    # lower bound belongs to a different profile.
    assert bare["R_uv"] / born["R_uv"] == F(129, 128) < bound
    return dict(comparisons=rows, reset_post=reset_beat["post"],
                unit_reference_bound=bound, parallel_example_ratios=ratios)


def show(result):
    print("Candidate C, u–w–v: four readings before the next ordinary beat.")
    print("Wiring         Free #2     R_uv         c           gap²      donor      C(v) after h=32")
    for name, row in result["comparisons"].items():
        free = "yes" if row["ports_free"] else "no"
        print(f"{name:<15}{free:<12}{row['R_uv']!s:<13}{row['cross']!s:<12}"
              f"{row['gap_squared']!s:<10}{row['donor_amount']!s:<10}{float(row['post'][2]):.10f}")
    print("A bare cut frees both ports, spends no stock, and drops 1/256 in tr(H).")
    print("A refund also restores the debit on the two arms and recovers the original beat.")
    print("Separate unit-reference Candidate A bound on the squared endpoint distance ratio:",
          result["unit_reference_bound"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, help="save the exact comparisons as JSON")
    options = parser.parse_args()
    result = run()
    show(result)
    if options.output:
        options.output.write_text(json.dumps(result, default=str, indent=2) + "\n", encoding="utf-8")
