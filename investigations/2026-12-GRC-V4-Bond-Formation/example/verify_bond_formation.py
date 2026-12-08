"""Follow one pair of free ports across a formation query and its next beat.

Read alongside ../2026-12-GRC-V4-Bond-Formation.md. The example uses the
variable-reference, persistent Candidate C read of November report 02-29,
§§3–4. The path, role resources and starting history here are teaching data.
All matrices, read outputs and sign decisions below use rational arithmetic.
The ordinary writer retains exp(−1) symbolically; decimals are for display.

Public derivations used in this calculation:
../../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md
../../2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md
../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md
"""

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path


# Site order is (u,w,v). Edge order is (u→w,w→v), then u→v after formation.
# Relabeling the occupied port at v changes which slots can pair without
# changing the incidence matrix or the incoming Hodge geometry.
PATH = (((0, 1), (1, 1)), ((1, 2), (2, 3)))
STOCK = [F(13, 4), F(3), F(11, 4)]
RESET_STOCK = [F(3)] * 3
DONOR = [1, 1]
ENDPOINTS = [1, 0, -1]
KAPPA = F(1, 64)
HISTORY_LIMIT = F(1, 64)
DURATION = 32


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def apply(matrix, vector):
    return [dot(row, vector) for row in matrix]


def multiply(left, right):
    columns = transpose(right)
    return [[dot(row, column) for column in columns] for row in left]


def diagonal(values):
    return [[value if i == j else F(0) for j in range(len(values))]
            for i, value in enumerate(values)]


def plus(left, right, scale=1):
    return [[a + scale * b for a, b in zip(row, other)]
            for row, other in zip(left, right)]


def outer(x, y):
    return [[a * b for b in y] for a in x]


def solve(matrix, rhs):
    """Exact elimination, as in the contact companion's contact_read.solve."""
    rows = [[F(value) for value in row] + [F(value)]
            for row, value in zip(matrix, rhs)]
    for k in range(len(rows)):
        pivot = next(i for i in range(k, len(rows)) if rows[i][k])
        rows[k], rows[pivot] = rows[pivot], rows[k]
        lead = rows[k][k]
        rows[k] = [value / lead for value in rows[k]]
        for i in range(len(rows)):
            if i != k:
                factor = rows[i][k]
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[k])]
    solution = [row[-1] for row in rows]
    assert apply(matrix, solution) == rhs
    return solution


def row_bound(matrix):
    """For a symmetric matrix the largest absolute row sum bounds its norm."""
    return max(sum(map(abs, row)) for row in matrix)


@dataclass
class State:
    ports: tuple
    resources: list
    references: list
    history: list

    def incidence(self):
        matrix = [[0] * len(self.ports) for _ in self.resources]
        for edge, ((tail, _), (head, _)) in enumerate(self.ports):
            matrix[tail][edge] = 1
            matrix[head][edge] = -1
        return matrix

    def hodge(self):
        return plus(diagonal(self.references), self.history, F(1, 2))

    def laplacian(self):
        b = self.incidence()
        return multiply(multiply(b, self.hodge()), transpose(b))


def prepared_path(history_amount=F(1, 128), outer_port=3):
    arms = (PATH[0], (PATH[1][0], (2, outer_port)))
    return State(arms, STOCK.copy(), [F(1), F(1)], diagonal([history_amount] * 2))


def path_query(source):
    """Complete query on this three-site path. Its only absent pair is u,v.

    Contact §2 gives the two arm lengths and their cross term as entries of
    H⁻¹, with the second arm read backwards; §3 gives the port rule. The
    formation paper adds directional preparation, contrast and conflict.
    Here Z=zI, so its two eigenvalues after debiting a qqᵀ are z and z−2a.
    """
    assert source.ports[0] == PATH[0] and source.ports[1][0] == (1, 2)
    assert source.ports[1][1][0] == 2
    assert apply(source.incidence(), DONOR) == ENDPOINTS

    h = source.hodge()
    first = solve(h, [1, 0])
    second = solve(h, [0, 1])
    cross = -second[0]
    contact = 0 <= cross <= min(first[0], second[1])

    # The donor arms are in row 1 at each outer site. Intersect their free
    # slots to enforce both the same-row and the same-label requirements.
    u_port = source.ports[0][0][1]
    v_port = source.ports[1][1][1]
    assert 1 <= u_port <= 3 and 1 <= v_port <= 3
    labels = sorted((set(range(1, 4)) - {u_port}) & (set(range(1, 4)) - {v_port}))

    z = source.history[0][0]
    assert z >= 0 and source.history == diagonal([z, z])
    amount = z / dot(DONOR, DONOR)
    contrast = dot(ENDPOINTS, source.resources)
    affinity = KAPPA * contrast**2 / 4
    active = labels if contact and amount > 0 and affinity > 0 else []
    # All records propose the same first adjacency. If two labels are active
    # they inhibit each other even though their actual port pairs differ.
    selected = active[0] if len(active) == 1 else None
    return dict(gram=[first[0], second[1], cross], contact=contact, labels=labels,
                amount=amount, affinity=affinity, active=active, selected=selected)


def build_target(source, query):
    """Use the funded path direction once. Keep the two old edge identities."""
    label = query["selected"]
    assert label is not None
    amount = query["amount"]
    residual = plus(source.history, outer(DONOR, DONOR), -amount)
    # This explicit Gram representation certifies that the residual is PSD.
    assert residual == [[amount, -amount], [-amount, amount]]
    assert apply(residual, DONOR) == [0, 0]
    history = [row + [F(0)] for row in residual] + [[F(0)] * 3]
    target = State(source.ports + (((0, label), (2, label)),), source.resources.copy(),
                   source.references + [amount], history)
    assert target.laplacian() == plus(source.laplacian(), outer(ENDPOINTS, ENDPOINTS),
                                      amount / 2)
    return target


def check_state(state):
    """Check the report 02-29 domain on our path or triangle, given PSD history.

    PSD follows from the separate Gram identities for the source, residual
    and writer. Both old unit references survive, so L dominates the unit
    path Laplacian: its nonconstant eigenvalues 1 and 3 exceed the cutoff.
    """
    assert len(state.history) == len(state.references) == len(state.ports)
    assert state.history == transpose(state.history)
    assert state.references[:2] == [1, 1]
    assert all(0 < d <= 1 for d in state.references)
    assert all(0 <= c <= 4 for c in state.resources) and sum(state.resources) == 9
    assert row_bound(state.history) < HISTORY_LIMIT
    slots = [slot for edge in state.ports for slot in edge]
    assert len(slots) == len(set(slots)) and all(1 <= p <= 9 for _, p in slots)
    endpoints = [tuple(sorted((u, v))) for ((u, _), (v, _)) in state.ports]
    assert endpoints[:2] == [(0, 1), (1, 2)] and len(endpoints) == len(set(endpoints))
    assert all(u != v for u, v in endpoints)
    # Each edge shares a site with each other edge here, so all carrier entries
    # are on the permitted star support. H = D+Z/2 is positive as D>0, Z≥0.


def distance_squared(state, difference):
    """Solve Lp = e_i−e_j with v grounded. The potential drop is R_ij."""
    laplacian = state.laplacian()
    potential = solve([row[:2] for row in laplacian[:2]], difference[:2]) + [0]
    assert apply(laplacian, potential) == difference
    return dot(difference, potential)


def accounts(state):
    """Compute each quantity from the complete state, before using event identities."""
    material = sum(state.hodge()[i][i] for i in range(len(state.ports)))
    c = state.resources
    scalar_energy = dot(c, apply(state.laplacian(), c)) / 2
    # dU/dc = (c−2)³−(c−2). The sign of the curvature term corresponds to
    # μ = U'(C)−κLC in this profile. Additive constants cancel at fixed sites.
    site_potential = sum((x-2)**4 / 4 - (x-2)**2 / 2 for x in c)
    return dict(material=material, scalar_energy=scalar_energy,
                formation_energy=site_potential - KAPPA * scalar_energy + material,
                R_uv=distance_squared(state, ENDPOINTS))


def ordinary_beat(state):
    """Read → carry resource → write history, in the order of GRC-v4 §H.5.

    Report 02-29 §3.1 extends the read to variable references d_e. The
    newborn's d_e multiplies the baseline current. Both the return solve
    and the lowering to the flat still use the full edge form H.
    """
    check_state(state)
    c, h, b = state.resources, state.hodge(), state.incidence()
    bt = transpose(b)
    mu = [(x-2)**3 - (x-2) - KAPPA * lc
          for x, lc in zip(c, apply(state.laplacian(), c))]
    baseline = [d * difference / 1024
                for d, difference in zip(state.references, apply(bt, mu))]
    response = plus(multiply(h, multiply(bt, b)), diagonal([F(3, 4)] * len(baseline)))
    returned = solve(response, baseline)
    current = [base + y/4 for base, y in zip(baseline, returned)]
    flat = [value/2 for value in solve(h, returned)]
    outflow = apply(b, current)
    post = [x - DURATION * flow for x, flow in zip(c, outflow)]
    assert sum(post) == sum(c) and all(0 <= x <= 4 for x in post)

    # Per-site Gram vectors are |B_ve| f_e/2. Their Gram matrix S is PSD.
    # Actual Z_next = ρ Z + (1−ρ) S, ρ=exp(−1). Both terms are PSD and
    # within the carrier chart. Convexity certifies the exact next history,
    # including the cutoff and positive H, without rounding the exponential.
    signals = [[abs(entry)*f/2 for entry, f in zip(row, flat)] for row in b]
    writer = multiply(transpose(signals), signals)
    assert row_bound(writer) < HISTORY_LIMIT
    return dict(current=current, flat=flat, post=post, outflow=outflow,
                writer_source=writer, retained_history=state.history)


def run():
    source = prepared_path()
    query = path_query(source)
    assert query["gram"] == [F(256, 257), F(256, 257), 0]
    assert query["selected"] == 2 and query["amount"] == F(1, 256)
    target = build_target(source, query)
    before, after = accounts(source), accounts(target)
    assert before["material"] == after["material"] == F(257, 128)
    assert before["R_uv"] == F(512, 257) and after["R_uv"] == F(256, 129)
    # Read the contact triangle again on the proposed graph before using it.
    # The free pair will be occupied at commit, but its donor faces persist.
    arm_u = distance_squared(target, [1, -1, 0])
    arm_v = distance_squared(target, [0, -1, 1])
    cross = (arm_u + arm_v - after["R_uv"]) / 2
    assert 0 < cross < min(arm_u, arm_v)
    assert after["scalar_energy"] - before["scalar_energy"] == F(1, 4096)
    delta_f = after["formation_energy"] - before["formation_energy"]
    assert delta_f == -query["amount"] * query["affinity"] == -F(1, 262144)

    # Both branches get the same incoming C and the same duration. The
    # open path is a matched intervention that skips this formation query.
    hold = ordinary_beat(source)
    born = ordinary_beat(target)
    assert born["current"][2] > 0 and born["writer_source"][2][2] > 0
    assert 0 < born["current"][0] < hold["current"][0]
    assert 0 < born["current"][1] < hold["current"][1]
    assert born["outflow"][0] > hold["outflow"][0]
    assert born["post"][0] < hold["post"][0] and born["post"][2] > hold["post"][2]
    assert born["post"][1] == hold["post"][1] == F(247555, 82176)

    # Reset is a distinct lifecycle role. Restore its own resource vector
    # on the same target graph/references with a zero whole carrier.
    reset = State(target.ports, RESET_STOCK.copy(), target.references, diagonal([F(0)] * 3))
    restored = ordinary_beat(reset)
    assert restored["current"] == [0, 0, 0] and restored["post"] == RESET_STOCK
    assert restored["writer_source"] == reset.history

    # At zero history both interfaces still meet, but the query has no
    # preparation. Can an ordinary beat on this very path create some?
    empty = prepared_path(history_amount=F(0))
    empty_query = path_query(empty)
    assert empty_query["contact"] and empty_query["affinity"] > 0
    assert empty_query["selected"] is None and empty_query["amount"] == 0
    renewal = ordinary_beat(empty)
    f, g = renewal["flat"]
    s = renewal["writer_source"]
    assert f > 0 and g > 0 and s[0][1] == f*g/4
    assert s[0][0] == f*f/2 and s[1][1] == g*g/2
    det_s = s[0][0]*s[1][1] - s[0][1]**2
    assert det_s == 3*f*f*g*g/16 > 0
    # Z_next=(1−ρ)S, with 0<1−ρ<1. The next Hodge has a positive
    # off-diagonal entry below either diagonal, hence strict path contact.
    # The short is (1−ρ) / (qᵀS⁻¹q); compute its exact rational coefficient.
    assert 0 < s[0][1]/2 < 1 and renewal["post"][0] != renewal["post"][2]
    short_coefficient = 1 / dot(DONOR, solve(s, DONOR))
    assert short_coefficient > 0

    # Hold the preparation and contacts fixed while removing the force.
    level = prepared_path()
    level.resources = RESET_STOCK.copy()
    level_query = path_query(level)
    assert level_query["contact"] and level_query["amount"] == query["amount"]
    assert level_query["affinity"] == 0 and level_query["selected"] is None

    # Putting v's old bond back into port 1 leaves the reading and the
    # amount intact but admits two labels for the very same absent pair.
    tied = path_query(prepared_path(outer_port=1))
    assert tied["gram"] == query["gram"] and tied["amount"] == query["amount"]
    assert tied["active"] == [2, 3] and tied["selected"] is None

    return dict(query=query, before=before, after=after, hold=hold, formed=born,
                reset=restored, unfunded_query=empty_query, unfunded_beat=renewal,
                renewed_short_coefficient=short_coefficient,
                uniform_query=level_query, conflict_query=tied)


def show(result):
    print("Port pair (u,2) and (v,2): contact, one active proposal.")
    print("Available amount:", result["query"]["amount"])
    print("Squared endpoint distance:", result["before"]["R_uv"], "→", result["after"]["R_uv"])
    print("Event change in F:", result["after"]["formation_energy"] - result["before"]["formation_energy"])
    print("One beat, h = 32             Hold           Form")
    hold, formed = result["hold"], result["formed"]
    for i, name in enumerate(("J(u→w)", "J(w→v)")):
        print(f"{name:<21}{float(hold['current'][i]):15.10f}{float(formed['current'][i]):15.10f}")
    print(f"{'J(u→v)':<21}{'absent':>15}{float(formed['current'][2]):15.10f}")
    for i, name in enumerate(("C(u) after", "C(w) after", "C(v) after")):
        print(f"{name:<21}{float(hold['post'][i]):15.10f}{float(formed['post'][i]):15.10f}")
    print(f"Writer on the newborn, S[2,2] = {float(formed['writer_source'][2][2]):.10e}")
    print("Reset role: uniform resource, zero current and zero writer.")
    print("Empty carrier: contact with zero available amount. After one beat:")
    print(f"  short = (1−exp(−1)) × {float(result['renewed_short_coefficient']):.10e}, interior contact.")
    print("Two-label control: labels 2 and 3 both activate; their common adjacency is withheld.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, help="write the exact readings and writer terms as JSON")
    args = parser.parse_args()
    readings = run()
    show(readings)
    if args.output:
        args.output.write_text(json.dumps(readings, default=str, indent=2) + "\n", encoding="utf-8")
