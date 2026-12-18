"""Leaf F3: no rational start at an equilateral triangle has energy 0.

Serves node F3 of `LEAF_B.md`. The hand proof is in `f3-no-rational-lagrange-cp.md`.
Units: G = 1 in the words. Masses are positive rationals, and so are the starting places
and velocities (rational Cartesian data in Q^3).

**What is shown by program.**

1. (Identities for the proof) For rational unit u and v with u.v = 1/2: the vector P = 2v - u has
   P.u = 0 and P.P = 3 (by the Gram identity). The rational reflection in n = u - e1 sends u to
   e1 when u.u = 1, and it keeps lengths. These are polynomial identities in the components.
2. (Residues) a^2 + b^2 = 0 mod 3 forces a = b = 0 mod 3, by a check of all residues.
   A search finds no a^2 + b^2 = 3 c^2 with c up to 120.
3. (Hilbert symbols) An exact Hilbert symbol routine, and the exact criterion that a
   squarefree q is the squared side of an equilateral triangle in Q^3:
   (q, -3)_p = (3, -1)_p for every prime p, which is the same as "2q is a norm from Q(sqrt -3)".
   It agrees with an exhaustive search of Z^3 for every squarefree q below 90 that the search
   can reach (box +-7), and no search hit is outside the criterion.
4. (Witnesses) Equilateral triangles in Z^3 with squared side 2 and 6, and 14.
   The side 6 one disproves the task's sketch "q must be in 2 (Q*)^2".
5. (Energy) A family of exact E = 0 collinear homothetic starts with rational data, for any
   rational m, mu > 0: this is the Euler case, and it is not empty.
6. (An instance) The unit-vector triangle, masses 1, 1, 1: E is a rational minus 3 sqrt 2 / 2.

**What is joined by hand, by reading** (no program checks these):

- J1. Scaling a rational triangle by 1/s keeps it rational and equilateral.
- J2. A rational isometry carries orthogonal vectors to orthogonal vectors (polarization), so
  tau(P) . e1 = tau(P) . tau(u) = P . u = 0.
- J3. The descent that kills y^2 + z^2 = 3 over Q. It is the sorry `three_is_not_a_sum_of_two_squares`.
- J4. sqrt(q) is rational only if q is a square of a rational (unique factorisation).
- J5. The reduction of E = 0 to "every distance is rational" uses the independence of the square
  roots of distinct squarefree integers. It is `sqrt_independence_from_a1`, which since
  2026-12-17 calls `sqrt_independence` of a1-sqrt-independence (the same claim, for every n and
  every finite set of distinct squarefree integers, a named sorry there, a tree step of node A).
- J6. The Hasse-Minkowski step that turns the local criterion into "there is an embedding":
  it is read, and used only for the statement in the .md that the exhaustive search then checks.
  The main lemma does not use it.
- J7. In the Euler family the central configuration property is by the per-body identity below,
  which is a statement about the pull along one axis, and that the true motion is the homothetic
  one is as in `f3-exact-homothetic-clearance.md`.

**Sources, not read.** Serre, *A Course in Arithmetic*, ch. III and IV (Hilbert symbol formulas,
Hasse-Minkowski); Cassels, *Rational Quadratic Forms*. The formulas used here are quoted from
memory, and they are checked only by the exhaustive search in item 3. Nothing in the main lemma
rests on them.
"""

from totum import *

_a1 = use("a1-sqrt-independence")

# --- 1. Identities behind the proof that q is not a square. ---

u1, u2, u3, v1, v2, v3 = (unknown(n) for n in ("u1", "u2", "u3", "v1", "v2", "v3"))
uu = u1 * u1 + u2 * u2 + u3 * u3
vv = v1 * v1 + v2 * v2 + v3 * v3
uv = u1 * v1 + u2 * v2 + u3 * v3
P1, P2, P3 = 2 * v1 - u1, 2 * v2 - u2, 2 * v3 - u3
PP = P1 * P1 + P2 * P2 + P3 * P3
Pu = P1 * u1 + P2 * u2 + P3 * u3


@theorem
def p_is_orthogonal_to_u_and_has_norm_three_when_the_gram_matrix_is_1_half_1():
    """P = 2v - u: P.P = 4 v.v - 4 u.v + u.u and P.u = 2 u.v - u.u. At (1, 1/2, 1) these are 3 and 0."""
    return (
        show(PP == 4 * vv - 4 * uv + uu)
        and show(Pu == 2 * uv - uu)
        and 4 * 1 - 4 * exact("1/2") + 1 == 3
        and 2 * exact("1/2") - 1 == 0
    )


n1, n2, n3 = u1 - 1, u2, u3  # n = u - e1
nn = n1 * n1 + n2 * n2 + n3 * n3
un = u1 * n1 + u2 * n2 + u3 * n3


@theorem
def the_reflection_in_u_minus_e1_sends_a_unit_u_to_e1():
    """2 u.n - n.n = u.u - 1, so u.u = 1 gives tau(u) = u - (2 u.n / n.n) n = u - n = e1."""
    return show(2 * un - nn == uu - 1)


x1, x2, x3 = (unknown(n) for n in ("x1", "x2", "x3"))
xx = x1 * x1 + x2 * x2 + x3 * x3
xn = x1 * n1 + x2 * n2 + x3 * n3
w1, w2, w3 = nn * x1 - 2 * xn * n1, nn * x2 - 2 * xn * n2, nn * x3 - 2 * xn * n3


@theorem
def the_reflection_keeps_lengths():
    """|n.n x - 2 (x.n) n|^2 = (n.n)^2 x.x, so tau(x) = x - (2 x.n / n.n) n has |tau(x)|^2 = x.x."""
    return show(w1 * w1 + w2 * w2 + w3 * w3 == nn * nn * xx)


# --- 2. Three is not a sum of two rational squares. ---


@theorem
def squares_mod_three_leave_only_zero_zero():
    """a^2 + b^2 = 0 (mod 3) only for a = b = 0 (mod 3). Checked for all residues."""
    return all((a * a + b * b) % 3 != 0 for a in range(3) for b in range(3) if (a, b) != (0, 0))


@theorem
def no_small_solution_of_a2_plus_b2_equals_3c2():
    """No whole numbers a, b, c > 0 with a^2 + b^2 = 3 c^2 and c <= 120."""
    for c in range(1, 121):
        for a in range(0, 2 * c + 1):
            r = 3 * c * c - a * a
            if r >= 0:
                b = 0
                while b * b < r:
                    b += 1
                if b * b == r:
                    return False
    return True


@theorem
def three_is_not_a_sum_of_two_squares():
    """For every rational y, z: y^2 + z^2 != 3. The descent is read; see the .md, section 2."""
    return (
        squares_mod_three_leave_only_zero_zero()
        and no_small_solution_of_a2_plus_b2_equals_3c2()
        and sorry(
            "three_is_not_a_sum_of_two_squares: descent. a^2+b^2=3c^2 with a,b,c whole, c>0 "
            "least. Mod 3 gives 3|a and 3|b, then 3|c, a contradiction. For every c."
        )
    )


# --- 3. Hilbert symbols and the criterion. ---


def val(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e, n


def hilbert(a, b, p):
    """The Hilbert symbol (a, b)_p of two nonzero whole numbers, p prime. Quoted, then tested."""
    al, u = val(a, p)
    be, v = val(b, p)
    if p == 2:
        eps = lambda x: ((x - 1) // 2) % 2  # noqa: E731
        om = lambda x: ((x * x - 1) // 8) % 2  # noqa: E731
        return (-1) ** ((eps(u) * eps(v) + al * om(v) + be * om(u)) % 2)
    leg = lambda x: 1 if pow(x % p, (p - 1) // 2, p) == 1 else -1  # noqa: E731
    return (-1) ** ((al * be * ((p - 1) // 2)) % 2) * leg(u) ** be * leg(v) ** al


def prime_divisors(n):
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def squarefree_part(n):
    s, p = 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2 == 1:
            s *= p
        p += 1
    return s * n


def lagrange_shape_criterion(q):
    """q a positive whole number: (q, -3)_p = (3, -1)_p for p = 2, 3 and every p dividing q."""
    return all(hilbert(q, -3, p) == hilbert(3, -1, p) for p in set(prime_divisors(6 * q)))


def lagrange_shape_by_search(box):
    """The set of squarefree parts of q = squared side of an equilateral triangle in Z^3 box."""
    by_norm = {}
    r = range(-box, box + 1)
    for x in r:
        for y in r:
            for z in r:
                n = x * x + y * y + z * z
                if n > 0 and n % 2 == 0:
                    by_norm.setdefault(n, []).append((x, y, z))
    found = {}
    for n, vs in by_norm.items():
        s = squarefree_part(n)
        if s in found:
            continue
        for a in vs:
            hit = [b for b in vs if a[0] * b[0] + a[1] * b[1] + a[2] * b[2] == n // 2]
            if hit:
                found[s] = (a, hit[0], n)
                break
    return found


FOUND = lagrange_shape_by_search(7)


@theorem
def the_two_adic_and_three_adic_symbols_of_the_unit_cube_triangle():
    """q = 2: (2, -3)_2 = -1 = (3, -1)_2 and (2, -3)_3 = -1 = (3, -1)_3. The criterion holds."""
    return (
        hilbert(2, -3, 2) == -1
        and hilbert(3, -1, 2) == -1
        and hilbert(2, -3, 3) == -1
        and hilbert(3, -1, 3) == -1
        and lagrange_shape_criterion(2)
    )


@theorem
def squares_are_excluded_by_the_criterion():
    """q = k^2 for k up to 12 (not all listed): the criterion rejects each, as the main lemma says."""
    return all(not lagrange_shape_criterion(k * k) for k in (1, 2, 3, 4, 5, 6, 7, 10, 12))


@theorem
def every_triangle_the_search_finds_meets_the_criterion():
    """Soundness on data: each squarefree part found in the box is accepted by the criterion."""
    return len(FOUND) >= 8 and all(lagrange_shape_criterion(s) for s in FOUND)


@theorem
def every_squarefree_class_the_criterion_accepts_below_90_is_found():
    """Completeness on data, for squarefree q < 90 (the box reaches them)."""
    accepted = [d for d in range(1, 90) if squarefree_part(d) == d and lagrange_shape_criterion(d)]
    return accepted == sorted(d for d in FOUND if d < 90) and 2 in accepted and 6 in accepted


def triangle_witness(d):
    a, b, n = FOUND[d]
    c = tuple(b[i] - a[i] for i in range(3))
    return a, b, n, sum(t * t for t in c)


@theorem
def a_side_squared_six_triangle_disproves_the_two_k_squared_claim():
    """(2,1,1), (1,-1,2) and 0: all sides squared are 6, and 6 is not 2 k^2 for rational k."""
    A, B, C = (0, 0, 0), (2, 1, 1), (1, -1, 2)
    sq = lambda X, Y: sum((X[i] - Y[i]) ** 2 for i in range(3))  # noqa: E731
    return sq(A, B) == 6 and sq(A, C) == 6 and sq(B, C) == 6 and squarefree_part(6 // 2) == 3


@theorem
def squared_sides_found_are_never_squares_of_rationals():
    """The main lemma on every found triangle: the squarefree part of n is not 1."""
    return all(squarefree_part(n) != 1 for (_, _, n) in FOUND.values())


# --- 4. The energy of a rational equilateral start. ---

mA, mB, mC = (unknown(n, above=0) for n in ("mA", "mB", "mC"))


@theorem
def the_potential_is_a_rational_multiple_of_sqrt_q():
    """Sides all sqrt q: U = Sigma / sqrt q = (Sigma / q) sqrt q. The coefficient Sigma/q is not 0."""
    q = unknown("q", above=0)
    sigma = mA * mB + mA * mC + mB * mC
    return show(sigma / q * q == sigma)


# Masses 1, 1, 1 at (1,0,0), (0,1,0), (0,0,1), side^2 = 2: U = 3 / sqrt 2 = (3/2) sqrt 2.
U_UNIT = exact("3/2") * sqrt(exact("2"))


@theorem
def a_rational_kinetic_energy_next_to_the_potential_is_decided_exactly():
    """T = 2121/1000 is below U = 2.1213..., and T = 2122/1000 is above. Never equal."""
    return exact("2121/1000") < U_UNIT and U_UNIT < exact("2122/1000")


# --- 5. Which distances can E = 0 allow? (needs the independence theorem) ---


@theorem
def sqrt_independence_from_a1():
    """Square roots of distinct squarefree integers are Q-independent: a1-sqrt-independence.md.
    Since 2026-12-17 this calls a1's `sqrt_independence`, which states the same, for every n and
    every finite set of distinct squarefree integers (its hand proof N(n) is in its .md)."""
    return _a1.sqrt_independence()


def potential_classes(dist_sq, masses):
    """U = sum m_i m_j / sqrt(q_ij) as {squarefree s: coefficient of sqrt s}. Whole q's only."""
    out = {}
    for (i, j), q in dist_sq.items():
        s = squarefree_part(q)
        k = 1
        while k * k * s != q:
            k += 1
        # 1/sqrt(q) = 1/(k sqrt s) = sqrt s / (k s)
        out[s] = out.get(s, 0) + masses[i] * masses[j] / (k * s)
    return out


@theorem
def energy_zero_needs_every_distance_rational_on_examples():
    """Distances squared (2,2,2): class {2}. (1,4,9) in a line: class {1}. (2,3,6): three classes."""
    m = (1, 2, 3)
    a = potential_classes({(0, 1): 2, (0, 2): 2, (1, 2): 2}, m)
    b = potential_classes({(0, 1): 1, (1, 2): 4, (0, 2): 9}, m)
    c = potential_classes({(0, 1): 2, (1, 2): 3, (0, 2): 6}, m)
    return (
        list(a) == [2]
        and a[2] != 0
        and list(b) == [1]
        and sorted(c) == [2, 3, 6]
        and all(x > 0 for x in c.values())
        and sqrt_independence_from_a1()
    )


# --- 6. The Euler case is not empty. ---

m, mu, a = (unknown(n, above=0) for n in ("m", "mu", "a"))


@theorem
def the_symmetric_collinear_start_is_a_central_configuration():
    """Masses m, mu, m at -a, 0, a. Pull on the body at +a is -(mu + m/4)/a^2 = -omega^2 a."""
    pull_on_third = -(mu / a**2) - m / (2 * a) ** 2
    omega2 = (mu + m / 4) / a**3
    pull_on_middle = m / a**2 - m / a**2
    return show(pull_on_third == -omega2 * a) and show(pull_on_middle == 0)


@theorem
def rational_collinear_start_with_energy_exactly_zero():
    """Scale a = 2 mu + m/2 and velocities (-1, 0, 1): T = m and U = m, so E = 0."""
    side = 2 * mu + m / 2
    U = m * mu / side + mu * m / side + m * m / (2 * side)
    T = m * 1 / 2 + m * 1 / 2  # two bodies of mass m at speed 1
    return show(U == T) and show(side > 0)


@theorem
def instance_masses_2_1_2_at_minus_3_0_3_have_energy_zero():
    """The numbers: U = 2/3 + 2/3 + 4/6 = 2 and T = 2, and the velocity is x/3, kappa^2 = 2U/I = 1/9."""
    U = exact("2") * 1 / 3 + 1 * 2 / 3 + 2 * 2 / 6
    I = 2 * 9 + 0 + 2 * 9
    return U == 2 and 2 * 1 * 1 / 2 + 2 * 1 * 1 / 2 == 2 and exact("2") * U / I == exact("1/9")


@theorem
def lagrange_start_with_rational_data_never_has_energy_zero():
    """Main lemma: rational data, three equal sides => the squared side is not a rational square,
    so U is an irrational multiple of sqrt q's class, T is rational, E != 0."""
    return (
        p_is_orthogonal_to_u_and_has_norm_three_when_the_gram_matrix_is_1_half_1()
        and the_reflection_in_u_minus_e1_sends_a_unit_u_to_e1()
        and the_reflection_keeps_lengths()
        and three_is_not_a_sum_of_two_squares()
        and squared_sides_found_are_never_squares_of_rationals()
        and the_potential_is_a_rational_multiple_of_sqrt_q()
    )


@main
def show_the_classes():
    print("squarefree classes of equilateral triangles in Z^3 (box 7):", sorted(FOUND))
    for d in sorted(FOUND)[:3]:
        print(d, triangle_witness(d))
