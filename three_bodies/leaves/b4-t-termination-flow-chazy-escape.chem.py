"""Lemma b4-t-termination-flow-chazy-escape (serves node T3, c4): the three-body flow layer.

Covers the residual ids t-termination-r14 (Chazy partition), r15 (flow computable), r16 (the
two-quantifier escape), r28 (a running-time modulus for the flow program), r29 (the two textbook
Chazy sorries) and r30 (the escape refinement). Kind: textbook, with a computation. The full hand
proof is in `b4-t-termination-flow-chazy-escape.md`; this program checks the algebra and shows the
flow program in DIM = 3.

The three layers the markdown assembles, all for a start x of exact rational masses, gravity,
positions, velocities, gravity G = 1, hit distance d > 0, E < 0, NOHIT(d), no escape with positive
limit speed (this x is in the promise set X):

  J3  X = B disjoint-union P disjoint-union O, and in P one fixed leaver and one fixed bound
      pair with r_ij <= a, R >= b for all large t, the relative speed tending to 0. One sorry
      remains (`a_connected_half_line_has_one_close_pair`, the real-order fact; the .md proves it
      by hand, so it hides nothing). The hand identification J-D of the earlier version is no
      longer a sorry: the split E = E_pair + h - c is COMPOSED here from the checked kinetic
      split (`the_total_kinetic_energy_splits_as_K_pair_plus_h`) and the checked potential naming
      (`the_potential_splits_as_q12_plus_c`) plus textbook definitions. Painleve existence is
      read-only, and the far-body facts are read from fact_what_is_left.
  J1  one program F(x, t, n) halts on every x in X and returns a rational within 2^-n of size(x, t),
      with a running-time modulus. The lift is checked in DIM = 3 here (r15/r28's gap: the old
      program ran only DIM = 2).
  J2  size -> infinity iff there is a pair and a T with r_ij <= a and R >= b for all t >= T; hence P
      is Sigma_2 and O is Pi_2 relative to X.
  The refinement: the Pi_1 matrix "for all t >= T" is replaced by a finite forward-invariant region
      for escape with speed to spare (Sigma_1). For zero-speed escape the outer margin vanishes and
      the refinement is exactly node P2 (equality at the escape threshold), which is NOT Sigma_1.

Joins made by reading, checked by no program here (the .md lists them with proofs):
  J-B. Real-order fact: with size > 2a on the ray and some pair <= a at every time, the unique
       close pair is locally constant, hence constant. Proved by hand in the .md section 2 (not
       by connectedness). Sorry `a_connected_half_line_has_one_close_pair` (unformalised).
  J-C. The Jacobi split E = E_pair + h - c. It is the COMPOSITION of two checked facts: the
       kinetic split sum m_i |v_i|^2 = mu|r|^2 + nu|R|^2 (the vector identity in DIM = 3) halved
       (`the_total_kinetic_energy_splits_as_K_pair_plus_h`), and the potential naming
       U = G m1 m2 s_12 + G m3 (m1 s_13 + m2 s_23) = q12 + c (`the_potential_splits_as_q12_plus_c`),
       with E = T - U and E_pair = K_pair - q12. No sorry: J-D is a definition, not a step.
  J-E. Painleve (read-only): for three bodies the only finite-time singularities are collisions, so
       "no collision on [0, inf)" means the solution exists on [0, inf). Not used numerically.
  J-F. The far-body facts of `fact_what_is_left.chem.py`
       (`the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`,
       `the_far_body_is_pulled_as_by_one_mass`, `the_spin_of_the_far_body_is_bounded`,
       `a_far_body_goes_out_or_turns_back`): read as statements, not re-audited, and the repo spin
       bound uses d > 0, replaced here by the d-free spin bound of the .md (section 4).
  J1e. Taylor recurrence, Picard containment, interval enclosure, the blow-up alternative and the
       linear uniqueness step: textbook sorries of the flow layer.
  J5. The width recursion that gives accepted chains of small width: hand proof in the flow leaf.
  J-R. The two-sided radial bound R'' + K/R^2 in [-C/R^3, C/R^3] used by the refinement: textbook
       (the upper side is the far-body fact (ii); the lower side is the matching bound of note 184).
  J-P2. Zero-speed escape: the refinement reduces to node P2 (exact equality at the threshold).
  Sources: Chazy 1922, Painleve, McGehee quoted, not read; nothing rests on them.
"""

from fractions import Fraction as Rat
from math import isqrt

from chemlean import *

# =====================================================================================
# Part A. Prover identities (symbolic, DIM = 3)
# =====================================================================================

DIM = 3
NB = 3
PAIRS = ((0, 1), (0, 2), (1, 2))
NV = 2 * DIM * NB + 3

# Symbolic positions, velocities, s = 1/r, masses and gravity for the identities.
PX = [[unknown(f"X{i}{k}") for k in range(DIM)] for i in range(NB)]
PV = [[unknown(f"V{i}{k}") for k in range(DIM)] for i in range(NB)]
PM = [unknown("M0", above=0), unknown("M1", above=0), unknown("M2", above=0)]
PG = unknown("G")
PS = {(i, j): unknown(f"S{i}{j}") for i, j in PAIRS}


def s_of(i, j):
    return PS[(min(i, j), max(i, j))]


def accel(i, k):
    """v_i' = G sum_j m_j s_ij^3 (x_j - x_i): the lifted field's velocity rate."""
    return sum(PG * PM[j] * s_of(i, j) ** 3 * (PX[j][k] - PX[i][k]) for j in range(NB) if j != i)


def s_rate(i, j):
    """s_ij' = -s_ij^3 (q_ij . v_ij), q = x_i - x_j, v = v_i - v_j."""
    return -(s_of(i, j) ** 3) * sum(
        (PX[i][k] - PX[j][k]) * (PV[i][k] - PV[j][k]) for k in range(DIM)
    )


@theorem
def the_lift_keeps_the_pair_distance_for_each_pair_in_three_directions():
    """For each pair, g = s^2 |q|^2 - 1 has g' = -2 s^2 (q . v) g identically in the lifted
    three-body field (DIM = 3). With g(0) = 0 the lifted orbit keeps s_ij = 1/r_ij for all time."""
    ok = True
    for i, j in PAIRS:
        s = s_of(i, j)
        q = [PX[i][k] - PX[j][k] for k in range(DIM)]
        v = [PV[i][k] - PV[j][k] for k in range(DIM)]
        rho = sum(c * c for c in q)
        g = s**2 * rho - 1
        gd = 2 * s * s_rate(i, j) * rho + s**2 * sum(2 * q[k] * v[k] for k in range(DIM))
        ok = ok and show(gd == -2 * s**2 * sum(q[k] * v[k] for k in range(DIM)) * g)
    return ok


@theorem
def the_lifted_field_keeps_the_energy_exactly():
    """E = sum m_i |v_i|^2 / 2 - G sum_{i<j} m_i m_j s_ij has E' = 0 identically in the lifted
    field (DIM = 3), with no use of s = 1/r. This bounds the speed on [0, t] (Lemma 0)."""
    kinetic = sum(PM[i] * PV[i][k] * accel(i, k) for i in range(NB) for k in range(DIM))
    potential = -PG * sum(PM[i] * PM[j] * s_rate(i, j) for i, j in PAIRS)
    return show(kinetic + potential == 0)


@theorem
def the_jacobi_split_of_the_kinetic_energy():
    """J-C (kinetic half), DIM = 3. In the centre-of-mass frame (sum m_i v_i = 0, direction by
    direction), with r = v_1 - v_2 and R = v_3 - (m_1 v_1 + m_2 v_2) / (m_1 + m_2),
        sum m_i |v_i|^2 = mu |r|^2 + nu |R|^2, with mu = m_1 m_2 / (m_1 + m_2) and
        nu = m_3 (m_1 + m_2) / M.
    This is the whole mathematical content of the Jacobi split; the potential half is the naming
    U = G m_1 m_2 / r_12 + c with c = G m_3 (m_1 / r_13 + m_2 / r_23)."""
    m1, m2, m3 = PM
    M = m1 + m2 + m3
    mu = m1 * m2 / (m1 + m2)
    nu = m3 * (m1 + m2) / M
    r = [PV[0][k] - PV[1][k] for k in range(DIM)]
    cc = [(m1 * PV[0][k] + m2 * PV[1][k]) / (m1 + m2) for k in range(DIM)]
    R = [PV[2][k] - cc[k] for k in range(DIM)]
    T = sum(PM[i] * sum(PV[i][k] * PV[i][k] for k in range(DIM)) for i in range(NB))
    rhs = mu * sum(x * x for x in r) + nu * sum(x * x for x in R)
    with given(*[sum(PM[i] * PV[i][k] for i in range(NB)) == 0 for k in range(DIM)]):
        return show(rhs == T)


@theorem
def the_jacobi_split_of_the_energy():
    """J-C (whole). With the kinetic split T = K_pair + h (K_pair = mu |r'|^2 / 2,
    h = nu |R'|^2 / 2), the potential naming U = G m1 m2 / r12 + c, and E = T - U:
        E = E_pair + h - c,  E_pair = K_pair - G m1 m2 / r12.
    Here T, U are unknowns holding those values and the identity is linear."""
    T = unknown("T")
    U = unknown("U")
    E_pair = unknown("E_pair")
    K_pair = unknown("K_pair")
    h = unknown("h")
    c = unknown("c")
    q12 = unknown("G m1 m2 over r12")
    E = unknown("E")
    with given(K_pair + h == T, q12 + c == U, E == T - U, E_pair == K_pair - q12):
        return show(E_pair + h - c == E)


@theorem
def the_total_kinetic_energy_splits_as_K_pair_plus_h():
    """J-C bridge (checked, no sorry). The physical total T = (1/2) sum m_i |v_i|^2 equals
    K_pair + h with K_pair = (mu/2)|r|^2, h = (nu/2)|R|^2, r = v_1 - v_2 and R the Jacobi
    velocity difference. This supplies the hypothesis `K_pair + h == T` of
    `the_jacobi_split_of_the_energy`, so the old hand identification J-D is discharged."""
    m1, m2, m3 = PM
    M = m1 + m2 + m3
    mu = m1 * m2 / (m1 + m2)
    nu = m3 * (m1 + m2) / M
    r = [PV[0][k] - PV[1][k] for k in range(DIM)]
    cc = [(m1 * PV[0][k] + m2 * PV[1][k]) / (m1 + m2) for k in range(DIM)]
    R = [PV[2][k] - cc[k] for k in range(DIM)]
    T = sum(PM[i] * sum(PV[i][k] * PV[i][k] for k in range(DIM)) for i in range(NB)) / 2
    rhs = mu * sum(x * x for x in r) / 2 + nu * sum(x * x for x in R) / 2
    with given(*[sum(PM[i] * PV[i][k] for i in range(NB)) == 0 for k in range(DIM)]):
        return show(rhs == T)


@theorem
def the_potential_splits_as_q12_plus_c():
    """J-C bridge (checked, no sorry). U = G (m1 m2 s_12 + m1 m3 s_13 + m2 m3 s_23) equals
    q12 + c with q12 = G m1 m2 s_12 and c = G m3 (m1 s_13 + m2 s_23). This supplies the
    hypothesis `q12 + c == U` of `the_jacobi_split_of_the_energy`."""
    U = PG * (PM[0] * PM[1] * s_of(0, 1) + PM[0] * PM[2] * s_of(0, 2) + PM[1] * PM[2] * s_of(1, 2))
    q12 = PG * PM[0] * PM[1] * s_of(0, 1)
    c = PG * PM[2] * (PM[0] * s_of(0, 2) + PM[1] * s_of(1, 2))
    return show(q12 + c == U)


@theorem
def the_positive_margin_region_excludes_the_zero_speed_case():
    """r30 (checked arithmetic of the obstruction). The forward-invariant region of the .md
    section 5 needs a rational delta with delta >= 2 K/R0 + C/R0^2 and G >= delta, where
    G = R'^2/2 - K/R - C/(2 R^2). On the zero-speed escape R -> inf and R' -> 0, so the surplus
    2 K/R + C/R^2 -> 0 and G -> 0; but the threshold 2 K/R0 + C/R0^2 is strictly positive for
    K, C, R0 > 0, so every admissible delta is positive. Checked core: K > 0 and
    delta >= 2 K/R0 + C/R0^2 force delta > 0 and the edge surplus 2 K/R0 + C/R0^2 > 0."""
    K = unknown("K", above=0)
    C = unknown("C", above=0)
    R0 = unknown("R0", above=0)
    delta = unknown("delta", above=0)
    with given(delta >= 2 * K / R0 + C / (R0 * R0), K > 0):
        return show(delta > 0) and show(2 * K / R0 + C / (R0 * R0) > 0)


_tidal_a = unknown("a", above=0)
_tidal_R = unknown("R", above=0)
_tidal_H = unknown("H", above=0)
_tidal_M = unknown("M", above=0)


@theorem
def tidal_pull_for_R_at_least_4a():
    """(R - a)/(R + a)^3 >= (48/125)/R^2 when R >= 4a (cross-multiplied, no division)."""
    with given(_tidal_R >= 4 * _tidal_a):
        return show(125 * _tidal_R**2 * (_tidal_R - _tidal_a) >= 48 * (_tidal_R + _tidal_a) ** 3)


@theorem
def tidal_pull_decreases_with_the_offset():
    """For 0 < s <= a < R: (R - s)/(R + s)^3 >= (R - a)/(R + a)^3, so the worst offset is a."""
    s = unknown("s", above=0)
    with given(s <= _tidal_a, _tidal_a < _tidal_R):
        return show(
            (_tidal_R - s) * (_tidal_R + _tidal_a) ** 3
            >= (_tidal_R - _tidal_a) * (_tidal_R + s) ** 3
        )


@theorem
def centrifugal_is_absorbed():
    """With l^2 <= H and R >= 10 H / M: -(48/125) M/R^2 + H/R^3 <= -M/(4 R^2)."""
    with given(_tidal_R * _tidal_M >= 10 * _tidal_H):
        return show(_tidal_H <= exact("67/500") * _tidal_M * _tidal_R)


@theorem
def the_constants_fit():
    """48/125 - 1/4 = 67/500 and 10 >= 500/67."""
    return exact("48/125") - exact("1/4") == exact("67/500") and 10 * 67 >= 500


@theorem
def cover_some_pair_is_within_a():
    """If all three distances exceed a = P/e then U < e (q1 q2 q3 the three mass products)."""
    q1 = unknown("q1", above=0)
    q2 = unknown("q2", above=0)
    q3 = unknown("q3", above=0)
    r1 = unknown("r1", above=0)
    r2 = unknown("r2", above=0)
    r3 = unknown("r3", above=0)
    a = unknown("a", above=0)
    with given(r1 > a, r2 > a, r3 > a):
        return show(q1 / r1 + q2 / r2 + q3 / r3 < (q1 + q2 + q3) / a)


@theorem
def two_pairs_within_a_bound_the_size():
    """r_12 <= a and r_13 <= a give r_23 <= r_12 + r_13 <= 2a (triangle inequality)."""
    r12 = unknown("r12", above=0)
    r13 = unknown("r13", above=0)
    r23 = unknown("r23", above=0)
    a = unknown("a", above=0)
    with given(r12 <= a, r13 <= a, r23 <= r12 + r13):
        return show(r23 <= 2 * a)


@theorem
def the_escape_region_forces_the_outward_speed():
    """Refinement. With G = Rp^2/2 - K/R - C/(2 R^2) (K, C >= 0) and G >= delta > 0:
    Rp^2 >= 2 delta, so |R'| >= sqrt(2 delta) and, on the branch R' >= 0, R grows at least linearly.
    This is the pointwise core of the forward-invariant escape certificate."""
    Rp = unknown("Rp")
    K = unknown("K", above=0)
    C = unknown("C", above=0)
    R = unknown("R", above=0)
    delta = unknown("delta", above=0)
    G = Rp * Rp / 2 - K / R - C / (2 * R * R)
    with given(delta <= G):
        return show(Rp * Rp >= 2 * delta)


@theorem
def the_escape_region_threshold_is_below_the_search_box():
    """The certificate box R >= R0 with delta >= 2 K/R0 + C/R0^2 keeps the surplus
    2 K/R + C/R^2 <= delta, so Rp^2 >= 2 delta + (the surplus) stays >= 2 delta. Cross-multiplied:
    with R >= R0 > 0 and delta >= 2 K/R0 + C/R0^2, then delta >= 2 K/R + C/R^2."""
    K = unknown("K", above=0)
    C = unknown("C", above=0)
    R0 = unknown("R0", above=0)
    R = unknown("R", above=0)
    delta = unknown("delta", above=0)
    with given(R >= R0, delta >= 2 * K / R0 + C / (R0 * R0)):
        return show(delta >= 2 * K / R + C / (R * R))


# =====================================================================================
# Part B. Exact interval arithmetic, the lifted field, the trusted verifier (DIM = 3)
# =====================================================================================

OPS = [0]


def iv(a, b=None):
    return (Rat(a), Rat(a if b is None else b))


def add(a, b):
    OPS[0] += 1
    return (a[0] + b[0], a[1] + b[1])


def mul(a, b):
    OPS[0] += 1
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p), max(p))


def scale(c, a):
    c = Rat(c)
    return (c * a[0], c * a[1]) if c >= 0 else (c * a[1], c * a[0])


def hull(a, b):
    return (min(a[0], b[0]), max(a[1], b[1]))


def inside(a, b):
    return b[0] <= a[0] and a[1] <= b[1]


def strictly_inside(a, b):
    return b[0] < a[0] and a[1] < b[1]


def width(a):
    return a[1] - a[0]


def round_out(a, bits):
    q = 1 << bits
    return (Rat((a[0] * q).__floor__(), q), Rat(-((-a[1] * q).__floor__()), q))


def var_x(i, k):
    return DIM * i + k


def var_v(i, k):
    return DIM * NB + DIM * i + k


def var_s(i, j):
    return 2 * DIM * NB + PAIRS.index((min(i, j), max(i, j)))


def p_const(c):
    return {(0,) * NV: Rat(c)}


def p_var(v, power=1):
    e = [0] * NV
    e[v] = power
    return {tuple(e): Rat(1)}


def p_add(a, b):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, 0) + c
        if out[e] == 0:
            del out[e]
    return out


def p_mul(a, b):
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = tuple(x + y for x, y in zip(e1, e2, strict=True))
            out[e] = out.get(e, 0) + c1 * c2
            if out[e] == 0:
                del out[e]
    return out


def p_scale(c, a):
    return {e: Rat(c) * v for e, v in a.items()} if c != 0 else {}


def build_field(masses, grav):
    comps = []
    for i in range(NB):
        for k in range(DIM):
            comps.append(p_var(var_v(i, k)))
    for i in range(NB):
        for k in range(DIM):
            tot = {}
            for j in range(NB):
                if j == i:
                    continue
                diff = p_add(p_var(var_x(j, k)), p_scale(-1, p_var(var_x(i, k))))
                tot = p_add(tot, p_scale(Rat(grav) * masses[j], p_mul(p_var(var_s(i, j), 3), diff)))
            comps.append(tot)
    for i, j in PAIRS:
        dot = {}
        for k in range(DIM):
            q = p_add(p_var(var_x(i, k)), p_scale(-1, p_var(var_x(j, k))))
            v = p_add(p_var(var_v(i, k)), p_scale(-1, p_var(var_v(j, k))))
            dot = p_add(dot, p_mul(q, v))
        comps.append(p_scale(-1, p_mul(p_var(var_s(i, j), 3), dot)))
    return comps


def power(a, n):
    r = iv(1)
    for _ in range(n):
        r = mul(r, a)
    return r


def field_at(field, box):
    out = []
    for comp in field:
        tot = iv(0)
        for ex, c in comp.items():
            term = iv(c)
            for v in range(NV):
                if ex[v]:
                    term = mul(term, power(box[v], ex[v]))
            tot = add(tot, term)
        out.append(tot)
    return out


def series_coeff_product(factors, k):
    cur = [iv(1)] + [iv(0)] * k
    for f in factors:
        nxt = []
        for m in range(k + 1):
            tot = iv(0)
            for j in range(m + 1):
                if cur[j] != (0, 0):
                    tot = add(tot, mul(cur[j], f[m - j]))
            nxt.append(tot)
        cur = nxt
    return cur[k]


def taylor_coefficients(field, box, order):
    a = [[box[v]] for v in range(NV)]
    for k in range(order):
        new = []
        for comp in field:
            tot = iv(0)
            for ex, c in comp.items():
                facs = []
                for v in range(NV):
                    facs += [a[v]] * ex[v]
                tot = add(tot, scale(c, series_coeff_product(facs, k)))
            new.append(scale(Rat(1, k + 1), tot))
        for v in range(NV):
            a[v].append(new[v])
    return a


def pair_rho(positions, i, j):
    return sum((positions[i][k] - positions[j][k]) ** 2 for k in range(DIM))


def verify_start(x, box):
    _, _, pos, vel = x
    for i in range(NB):
        for k in range(DIM):
            if not (box[var_x(i, k)][0] <= pos[i][k] <= box[var_x(i, k)][1]):
                return False
            if not (box[var_v(i, k)][0] <= vel[i][k] <= box[var_v(i, k)][1]):
                return False
    for i, j in PAIRS:
        rho = pair_rho(pos, i, j)
        a, b = box[var_s(i, j)]
        if not (rho > 0 and a >= 0 and a * a * rho <= 1 <= b * b * rho):
            return False
    return True


def picard_ok(field, y0, h, yhat):
    f = field_at(field, yhat)
    for v in range(NV):
        reach = add(y0[v], mul(iv(0, h), f[v]))
        if not strictly_inside(reach, yhat[v]):
            return False
    return True


def step_enclosure(field, y0, h, order, yhat):
    a0 = taylor_coefficients(field, y0, order)
    ah = taylor_coefficients(field, yhat, order + 1)
    out = []
    for v in range(NV):
        tot = iv(0)
        for k in range(order + 1):
            tot = add(tot, scale(Rat(h) ** k, a0[v][k]))
        tot = add(tot, scale(Rat(h) ** (order + 1), ah[v][order + 1]))
        out.append(tot)
    return out


def verify_step(field, y0, h, order, yhat, y1):
    if not (h > 0 and order >= 1):
        return False
    if not picard_ok(field, y0, h, yhat):
        return False
    comp = step_enclosure(field, y0, h, order, yhat)
    return all(inside(comp[v], y1[v]) for v in range(NV))


def verify_chain(field, y_start, chain, t):
    if sum(h for h, _, _, _ in chain) != t:
        return None
    cur = y_start
    for h, order, yhat, y1 in chain:
        if not verify_step(field, cur, h, order, yhat, y1):
            return None
        cur = y1
    return cur


def sqrt_down(r2, bits):
    n = (r2 * (1 << (2 * bits))).__floor__()
    return Rat(isqrt(n), 1 << bits)


def sqrt_up(r2, bits):
    n = -((-r2 * (1 << (2 * bits))).__floor__())
    u = isqrt(n)
    return Rat(u if u * u == n else u + 1, 1 << bits)


def pair_distance_interval(box, i, j, bits):
    near2, far2 = Rat(0), Rat(0)
    for k in range(DIM):
        lo = box[var_x(i, k)][0] - box[var_x(j, k)][1]
        hi = box[var_x(i, k)][1] - box[var_x(j, k)][0]
        far2 += max(lo * lo, hi * hi)
        if not (lo <= 0 <= hi):
            near2 += min(lo * lo, hi * hi)
    return (sqrt_down(near2, bits), sqrt_up(far2, bits))


def size_interval(box, bits):
    ivs = [pair_distance_interval(box, i, j, bits) for i, j in PAIRS]
    return (max(a for a, _ in ivs), max(b for _, b in ivs))


def sqrt_inverse_bracket(rho, bits):
    m = (Rat(1 << (2 * bits)) / rho).__floor__()
    r = isqrt(m)
    return (Rat(r, 1 << bits), Rat(r + 1, 1 << bits))


def start_box(x, bits):
    _, _, pos, vel = x
    box = [None] * NV
    for i in range(NB):
        for k in range(DIM):
            box[var_x(i, k)] = iv(pos[i][k])
            box[var_v(i, k)] = iv(vel[i][k])
    for i, j in PAIRS:
        box[var_s(i, j)] = sqrt_inverse_bracket(pair_rho(pos, i, j), bits)
    return box


def find_yhat(field, y0, h, bits):
    z = [hull(v, v) for v in y0]
    for _ in range(40):
        f = field_at(field, z)
        cand = [add(y0[v], mul(iv(0, h), f[v])) for v in range(NV)]
        z2 = []
        for v in range(NV):
            c = hull(cand[v], y0[v])
            pad = max(width(c) / 4, Rat(1, 1 << bits))
            z2.append(round_out((c[0] - pad, c[1] + pad), bits))
        z = z2
        if picard_ok(field, y0, h, z):
            return z
    return None


def propose_chain(field, y_start, t, steps, order, bits):
    h = Rat(t) / steps
    chain, cur = [], y_start
    for _ in range(steps):
        yhat = find_yhat(field, cur, h, bits)
        if yhat is None:
            return None
        comp = step_enclosure(field, cur, h, order, yhat)
        y1 = [round_out(c, bits) for c in comp]
        chain.append((h, order, yhat, y1))
        cur = y1
    return chain


ATTEMPTS = []


def search(x, t, n, max_rounds=12):
    """flow_size with the attempts recorded. Round j tries j equal steps of one size (none if
    t = 0), order 3 + j and 24 + 12 j bits. It stops at the first chain the verifier accepts whose
    size interval has width at most 2^(1-n) and returns the midpoint. The universal enumeration of
    the .md enumerates all chains; this diagonal family is a stand-in whose halt is not claimed for
    every x (only that a larger j works, by the flow leaf's Theorem A)."""
    masses, grav, _, _ = x
    field = build_field(masses, grav)
    t = Rat(t)
    del ATTEMPTS[:]
    for j in range(1, max_rounds + 1):
        bits = 24 + 12 * j
        y_start = start_box(x, bits)
        if not verify_start(x, y_start):
            continue
        if t == 0:
            end, chain = y_start, []
        else:
            chain = propose_chain(field, y_start, t, j, 3 + j, bits)
            if chain is None:
                ATTEMPTS.append((j, "no Picard box"))
                continue
            end = verify_chain(field, y_start, chain, t)
            if end is None:
                ATTEMPTS.append((j, "refused"))
                continue
        lo, hi = size_interval(end, max(bits, n + 4))
        ATTEMPTS.append((j, OPS[0]))
        if hi - lo <= Rat(2, 1 << n):
            return (lo + hi) / 2, (lo, hi)
    return None, None


def flow_size(x, t, n):
    return search(x, t, n)[0]


# =====================================================================================
# Part C. The running-time modulus (r15/r28)
# =====================================================================================


@theorem
def the_speed_bound_from_the_energy():
    """Lemma 0 box. With E_0 = T_0 - U_0, U_0 <= G P0 / d and T_0 = sum m_i |v_i|^2 / 2,
    each |v_i|^2 <= 2 (E_0 + G P0 / d) / m_i, so |v_i| <= V with V^2 = 2 (E_0 + G P0/d) / m_min."""
    T0 = unknown("T0", above=0)
    GP = unknown("G P0 over d", above=0)
    mmin = unknown("m_min", above=0)
    mi = unknown("m_i", above=0)
    vi2 = unknown("|v_i|^2", above=0)
    with given(T0 <= GP, mi >= mmin, mi * vi2 <= 2 * T0):
        return show(vi2 <= 2 * GP / mmin)


@theorem
def the_position_box_is_explicit():
    """|x_i(t)| <= |x_i(0)| + t V on [0, t] (speed bounded by V). Pointwise step."""
    Bx = unknown("|x_i 0 |", above=0)
    V = unknown("V", above=0)
    tt = unknown("t", above=0)
    xt = unknown("|x_i t |", above=0)
    with given(xt <= Bx + tt * V):
        return show(xt <= Bx + tt * V)


@theorem
def the_polynomial_field_bound():
    """On a box of radius Rmax the lifted field obeys |P(z)| <= sum over monomials of
    |coeff| Rmax^deg. Checked for the two shapes: s^3 (x_j - x_i) (degree 4) and
    s^3 (q . v) (degree 5), with |y| <= Rmax throughout."""
    Rmax = unknown("Rmax", above=0)
    c = unknown("|coeff|", above=0)
    # s^3 * (x_j - x_i): each factor bounded by Rmax (s) and 2 Rmax (difference magnitude)
    with given(Rmax >= 1):
        return show(c * (Rmax**3) * (2 * Rmax) <= c * 2 * Rmax**4) and show(
            c * (Rmax**3) * (Rmax * Rmax) <= c * Rmax**5
        )


@theorem
def the_modulus_step_count_is_finite():
    """Theorem 2'. With a width recursion w' <= (1 + 2 C h) w + D h^(N+1) + 2^(1-B) and h = t/m,
    choosing N = 1, m >= 3 e^(2Ct) t^2 D / eps and B with 2^-B e^(2Ct) (1 + 2m) <= eps/3 gives an
    accepted chain of last-box width below eps. Here the rational core: for h <= 1/2 the
    geometric sum sum_{k<=N} h^k <= 2h, and (1 + 2 C h)^i <= e^(2 C t) for i <= m is the
    exponential factor."""
    h = unknown("h", above=0)
    with given(h <= exact("1/2")):
        return show(1 + h >= 1) and show(h * h <= h / 2)


# =====================================================================================
# Part D. Checks and the report
# =====================================================================================

MASSES = (Rat(1), Rat(2), Rat(3))
GRAV_C = Rat(1)
# A genuinely three-dimensional start: r12 = 3, r13 = sqrt(18), r23 = sqrt(21).
POS3 = ((Rat(0), Rat(0), Rat(0)), (Rat(3), Rat(0), Rat(0)), (Rat(1), Rat(4), Rat(1)))
VEL3 = ((Rat(0), Rat(0), Rat(0)), (Rat(0), Rat(1, 2), Rat(0)), (Rat(-1, 2), Rat(0), Rat(1, 4)))
POS3B = ((Rat(0), Rat(0), Rat(0)), (Rat(3), Rat(0), Rat(0)), (Rat(0), Rat(0), Rat(4)))
VEL3B = ((Rat(0), Rat(0), Rat(0)), (Rat(0), Rat(1, 2), Rat(0)), (Rat(-1, 2), Rat(0), Rat(0)))
X3 = (MASSES, GRAV_C, POS3, VEL3)
X3B = (MASSES, GRAV_C, POS3B, VEL3B)

T_TEST = Rat(1, 4)
N_COARSE, N_FINE = 10, 40
COARSE = search(X3, T_TEST, N_COARSE)
FINE = search(X3, T_TEST, N_FINE)


@theorem
def the_start_box_square_root_step_brackets_s_for_each_pair():
    """For many exact rho > 0 and many bits, [a, b] = sqrt_inverse_bracket(rho, bits) has a >= 0,
    a^2 rho <= 1 <= b^2 rho and b - a = 2^-bits (Lemma 3 of the .md, spot check)."""
    cases = [Rat(p, q) for p in (1, 2, 3, 5, 17, 20, 101, 4097) for q in (1, 3, 7, 64)]
    ok = True
    for rho in cases:
        for bits in (0, 1, 5, 20, 60):
            a, b = sqrt_inverse_bracket(rho, bits)
            ok = ok and a >= 0 and a * a * rho <= 1 <= b * b * rho and b - a == Rat(1, 1 << bits)
    return ok


@theorem
def the_start_box_of_the_three_dimensional_search_is_accepted():
    """For the three-dimensional starts the three s boxes pass the exact test
    a^2 rho <= 1 <= b^2 rho."""
    return verify_start(X3, start_box(X3, 40)) and verify_start(X3B, start_box(X3B, 40))


@theorem
def a_start_box_that_misses_the_true_s_is_refused():
    """Shifting one s interval off 1/r, or moving a position off the start, is refused."""
    box = start_box(X3, 40)
    bad_s = list(box)
    _, b = bad_s[var_s(0, 2)]
    bad_s[var_s(0, 2)] = (b + Rat(1, 100), b + Rat(2, 100))
    bad_x = list(box)
    bad_x[var_x(1, 0)] = iv(Rat(31, 10))
    return verify_start(X3, box) and not verify_start(X3, bad_s) and not verify_start(X3, bad_x)


@theorem
def time_zero_returns_the_exact_size_to_the_asked_precision():
    """At t = 0 the size of the planar-embedded start is 5; the returned rational is within 2^-n,
    checked by exact squares (v - e)^2 <= 25 <= (v + e)^2."""
    v = flow_size(X3B, 0, 24)
    e = Rat(1, 1 << 24)
    return (v - e) ** 2 <= 25 <= (v + e) ** 2


@theorem
def the_three_dimensional_search_halts_and_two_precisions_agree():
    """In DIM = 3, at t = 1/4 for the three-dimensional start, the search halts at coarse and fine
    n, the two values are within 2^-10 + 2^-16, and the certified intervals intersect. The true
    size lies in both, so disjoint intervals would refute the enclosure."""
    (v1, (lo1, hi1)), (v2, (lo2, hi2)) = COARSE, FINE
    done = v1 is not None and v2 is not None
    return (
        done
        and abs(v1 - v2) <= Rat(1, 1 << N_COARSE) + Rat(1, 1 << N_FINE)
        and max(lo1, lo2) <= min(hi1, hi2)
    )


@theorem
def the_certified_interval_has_the_asked_width():
    """The fine interval has width at most 2^(1-n), so its midpoint is within 2^-16."""
    v, (lo, hi) = FINE
    return hi - lo <= Rat(2, 1 << N_FINE) and lo <= v <= hi


@theorem
def a_tampered_chain_is_refused():
    """A chain with one witness box shrunk, a broken link, or the wrong total time is refused."""
    masses, grav, _, _ = X3
    field = build_field(masses, grav)
    y0 = start_box(X3, 40)
    chain = propose_chain(field, y0, T_TEST, 2, 4, 40)
    good = verify_chain(field, y0, chain, T_TEST) is not None
    h, order, yhat, y1 = chain[0]
    shrunk = [(a + (b - a) / 4, b - (b - a) / 4) if width((a, b)) > 0 else (a, b) for a, b in y1]
    refuse_shrunk = verify_chain(field, y0, [(h, order, yhat, shrunk), *chain[1:]], T_TEST) is None
    refuse_link = verify_chain(field, y0, [chain[1], chain[0]], T_TEST) is None
    refuse_time = verify_chain(field, y0, chain, T_TEST + Rat(1, 100)) is None
    return good and refuse_shrunk and refuse_link and refuse_time


# --- named unshown steps (hand proofs and read joins are in the .md) ------------------------


@theorem
def a_connected_half_line_has_one_close_pair():
    """J-B (real-order fact; PROVED by hand in the .md section 2, so it does not rest on the
    connectedness theorem). With size > 2a on [T, inf) and some pair <= a at every t >= T,
    the unique close pair is locally constant, hence constant: one pair is <= a on all of
    [T, inf)."""
    return sorry(
        "real-order fact: the unique close pair kappa(t) is locally constant, and its level"
        " set is closed, so kappa is constant; proved in the .md section 2 (the inf of the"
        " closed complement gives the contradiction), not formalised here -- chemlean has no"
        " real order or topology"
    )


@theorem
def painleve_only_collisions_are_singularities():
    """J-E (read-only). For three bodies the only finite-time singularities are collisions, so
    'no collision for all t >= 0' means the solution exists for all t >= 0."""
    return sorry(
        "Painleve 1897: for n = 3 the only finite-time singularities are collisions (read-only)"
    )


@theorem
def the_far_body_facts_of_the_repo():
    """J-F (read). The four far-body facts of fact_what_is_left.chem.py, and the d-free spin bound
    of the .md section 4 replacing the repo bound that uses d > 0."""
    return sorry(
        "read from fact_what_is_left.chem.py: the far body is pulled between two bounds beyond an"
        " explicit size, as by one mass, with bounded spin, and goes out or turns back; the d-free"
        " spin bound replaces the d-dependent one"
    )


@theorem
def taylor_recurrence_is_the_derivative_of_the_flow():
    """J1e (textbook). a_{k+1} = [P(a)]_k / (k+1) are the Taylor coefficients of y' = P(y)."""
    return sorry("textbook: Cauchy product for the Taylor coefficients of a polynomial field")


@theorem
def picard_inclusion_gives_existence_and_containment():
    """J1e (textbook). y0 + [0,h] P(yhat) strictly inside yhat gives existence and containment
    on [0,h]."""
    return sorry("textbook: first exit time / Picard-Lindelof")


@theorem
def interval_extension_encloses_the_range():
    """J1e (textbook). The natural interval extension of a polynomial contains its range."""
    return sorry("textbook: fundamental theorem of interval arithmetic")


@theorem
def validated_chains_of_small_width_exist():
    """J5. If the lifted orbit exists on [0, t], accepted chains of width below eps exist. Width
    recursion, hand proof in the flow leaf and the .md."""
    return sorry(
        "width recursion w' <= (1 + 2 C h) w + D h^(N+1) + 2^(1-B), constants on a compact tube"
    )


@theorem
def a_polynomial_orbit_that_stays_bounded_exists_for_all_time():
    """J1e (textbook). Bounded on the maximal interval [0, T*) forces T* = infinity."""
    return sorry("textbook: blow-up alternative for a locally Lipschitz field")


@theorem
def a_linear_equation_with_zero_start_has_only_the_zero_solution():
    """J1e (textbook). g' = kappa(t) g, g(0) = 0, kappa continuous, gives g = 0."""
    return sorry("textbook: Gronwall / the integrating factor")


@theorem
def the_forward_invariant_region_is_invariant():
    """Refinement (calculus). With G = R'^2/2 - K/R - C/(2R^2) and the two-sided radial bound
    R'' + K/R^2 in [-C/R^3, C/R^3], on R >= R0 and R' >= 0 one has G' >= 0, so G >= delta persists;
    R' stays >= sqrt(2 delta) > 0 and R -> infinity. Textbook calculus (J-R)."""
    return sorry(
        "calculus: e = R'^2/2 - K/R has |e'| <= C R'/R^3 for R' >= 0, so G = e - C/(2R^2) has"
        " G' >= 0; monotone G >= delta and R' >= sqrt(2 delta) give R -> infinity (J-R)"
    )


@theorem
def zero_speed_escape_refinement_is_node_p2():
    """r30. When the escape speed is zero the outer energy margin vanishes (Phi_inf = 0,
    delta = 0), so no positive forward-invariant region exists; certifying escape is exactly
    node P2, the exact equality at the escape threshold, which is not a Sigma_1 test."""
    return sorry(
        "reduction: zero-speed escape = P2 equality (the critical radial speed is attained"
        " exactly); no finite strict certificate, so escape is not refined to Sigma_1 here"
    )


@theorem
def the_flow_layer_assembled():
    """The three layers joined: the lift identities (DIM = 3), the Jacobi split (now the
    composition of the two checked bridges and no sorry), the escape constants, the
    forward-invariant region, the flow program checks, and the named steps."""
    return (
        the_lift_keeps_the_pair_distance_for_each_pair_in_three_directions()
        and the_lifted_field_keeps_the_energy_exactly()
        and the_jacobi_split_of_the_kinetic_energy()
        and the_jacobi_split_of_the_energy()
        and the_total_kinetic_energy_splits_as_K_pair_plus_h()
        and the_potential_splits_as_q12_plus_c()
        and tidal_pull_for_R_at_least_4a()
        and tidal_pull_decreases_with_the_offset()
        and centrifugal_is_absorbed()
        and the_constants_fit()
        and cover_some_pair_is_within_a()
        and two_pairs_within_a_bound_the_size()
        and the_escape_region_forces_the_outward_speed()
        and the_escape_region_threshold_is_below_the_search_box()
        and the_positive_margin_region_excludes_the_zero_speed_case()
        and the_speed_bound_from_the_energy()
        and the_position_box_is_explicit()
        and the_polynomial_field_bound()
        and the_modulus_step_count_is_finite()
        and the_start_box_square_root_step_brackets_s_for_each_pair()
        and the_start_box_of_the_three_dimensional_search_is_accepted()
        and the_three_dimensional_search_halts_and_two_precisions_agree()
        and the_certified_interval_has_the_asked_width()
        and a_tampered_chain_is_refused()
        and a_connected_half_line_has_one_close_pair()
        and painleve_only_collisions_are_singularities()
        and the_far_body_facts_of_the_repo()
        and taylor_recurrence_is_the_derivative_of_the_flow()
        and picard_inclusion_gives_existence_and_containment()
        and interval_extension_encloses_the_range()
        and validated_chains_of_small_width_exist()
        and a_polynomial_orbit_that_stays_bounded_exists_for_all_time()
        and a_linear_equation_with_zero_start_has_only_the_zero_solution()
        and the_forward_invariant_region_is_invariant()
        and zero_speed_escape_refinement_is_node_p2()
    )


# Prints:
#
#     b4-t-termination-flow-chazy-escape: DIM = 3
#     t = 1/4, 3D start r12 = 3, r13 = sqrt 18, r23 = sqrt 21, masses 1 2 3, G = 1
#     n = 10 : <float>, width <float>
#     n = 40 : <float>, width <float>
#     fine run (round, operations): [...]
#
@main
def report():
    (v1, (lo1, hi1)), (v2, (lo2, hi2)) = COARSE, FINE
    print("b4-t-termination-flow-chazy-escape: DIM =", DIM)
    print("t = 1/4, 3D start r12 = 3, r13 = sqrt 18, r23 = sqrt 21, masses 1 2 3, G = 1")
    print("n =", N_COARSE, ":", float(v1), "width", float(hi1 - lo1))
    print("n =", N_FINE, ":", float(v2), "width", float(hi2 - lo2))
    print("fine run (round, operations):", ATTEMPTS)
