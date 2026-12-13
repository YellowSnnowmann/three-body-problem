"""Leaf b4-a-admission-f3-central-config (node A, residual a-admission-r32).

Exact admission to the F3 (zero-energy) branch at the **central configurations**, and the
status of Part C of `f3-cp-structure`. The hand proof is in
`b4-a-admission-f3-central-config.md`.

The leaf covers residual `a-admission-r32` (central-configuration admission) of
`B-NONH-AUDIT.md` section 2. It refines `b4-a-admission-central-start-classification`
(r25/r32) by reducing the central admission to a **finite exact rational test**, and by
adjudicating Part C and the non-homothetic rational CP case.

What is shown by the program (exact, no float):

1. The algebra of the corrected no-rational-equilateral-E = 0 result: the Gram identity
   `P = 2v - u` has `P.u = 0` and `|P|^2 = 3` at the equilateral Gram matrix, the rational
   reflection in `u - e1`, and the mod-3 residues plus a finite search behind the descent.
2. The equilateral potential `U = Sigma / sqrt(q)` as a rational multiple of `sqrt(q)`, and an
   exact interval that separates a rational kinetic energy from it.
3. The Lagrange central-configuration pull identity and `kappa = M / L^3`.
4. The Euler central configuration: the symmetric family, the Moulton quintic as a cleared
   identity, its coefficients, `P/rho^3` strictly increasing, the rational-root reduction, and
   three worked mass triples (none, rho = 2, rho = 1).
5. The **exact admission predicate** `admits_f3_euler` on rational collinear data, and its
   behaviour on accepted and rejected instances. The Lagrange branch is rejected outright by
   item 1 (no rational equilateral start has E = 0).
6. The linear block of the reduced flow at a rest point: `h > 0` gives one positive and one
   negative root, `h < 0` no non-negative root. These are the codimension counts of Part C.
7. The reduced radial law `nu' = |w|^2 / 2`, squared, in the variables of `fact_zero_push`.
8. One named `sorry` for the non-homothetic rational CP set (open) and the two textbook
   `sorry`s of `f3-no-rational-lagrange-cp`.

**What is joined by hand, by reading** (no program checks these). Each is named in the `.md`:

- J1. CC classification: every three-body central configuration is Lagrange's equilateral
  triangle or one of Euler's three collinear ones (one per ordering up to scale/reflection).
  Textbook (Lagrange, Euler); **quoted, not read**.
- J2. `sqrt(q)` is rational iff `q` is a rational square (unique factorisation). Elementary;
  **quoted, not read**. Turns "q not a square" into "U irrational", and "distance rational"
  into "q a square".
- J3. A positive rational times an irrational is irrational; the sum of positive rational
  coefficients on distinct squarefree radicals does not vanish. The latter is `a1`, held as
  the `sorry` `sqrt_independence_from_a1`.
- J4. For rational collinear data with a rational line parameter `t`, centrality is
  equivalent to the scalar equation `P_i(t) = -lambda (t_i - t_c)` with `lambda > 0`; the
  factor `|d|^-3` of the line direction is absorbed into `lambda`. Elementary hand step; it
  makes the collinear test exact rational.
- J5. Fenichel's stable-manifold theorem for a compact normally hyperbolic manifold of
  equilibria (H1 of `f3-cp-structure`). **Quoted, not read.** Needed for Part C.
- J6. Saari 1971: collisions at a fixed energy are Lebesgue-null (H4 of
  `f3-cp-structure`). **Quoted, not read.** Needed for "nowhere dense" in general.
- J7. The rest-point reduction of `f3-cp-structure` section 2: at `w = 0`, `w-dot = 0` is
  `grad_T U(s) = 0`, i.e. the CC equation. Hand derivation; only the radial law is checked.
- J8. "Analytic" is not shown: the proof gives `C^infinity`. Nothing in F3 needs analyticity.
- J9. The homothetic ansatz `x_i = S(t) a_i` solves Newton's equations iff `a` is a CC and
  `S'' = -kappa / S^2`, with `S' > 0` for the expanding branch. Hand (and
  `f3-exact-homothetic-clearance` steps 1 and 4). Used only to read the accepted set.
- J10. The rational root theorem: a rational root `p/q` in lowest terms of an integer
  polynomial satisfies `p | c_0` and `q | c_n`. The reduction identity is checked; the
  divisibility step is hand.
- J11. The limits `P(rho)/rho^3 -> -infinity` at `0` and `+infinity` at `+infinity`, and the
  intermediate value theorem, for the unique positive root. Hand; the monotonicity is checked.
- J12. Nowhere dense: the correction that a finite union of immersed submanifolds need not be
  nowhere dense (an irrational line on a torus). The true reason is the open dichotomy `HE'`
  plus H4, or the collinear BP lemma of `r2-g7-f3-rational-cp-non-homothetic` (no H4).
- J13. The non-homothetic CP set: real points exist on the stable curve through a saddle;
  rational ones are not known to exist or not. Open (Fenichel quoted).

**Sources, READ here:** `f3-no-rational-lagrange-cp.md` and `.chem.py`;
`f3-cp-structure.md` and `.chem.py`; `f3-lagrange-test-gap.md`;
`f3-allpart-fails-at-any-central-config.md`; `r2-g7-f3-rational-cp-non-homothetic.md`;
`r2-g7-f3-rational-euler-homothetic-starts.md`; `r2-g7-f3-euler-cc-existence.md`;
`r2-g7-f3-euler-cc-equation-exact.md`; `f3-exact-homothetic-clearance.md`;
`f3-verdict-semantics-cp.md`; `b4-a-admission-central-start-classification.md` and `.chem.py`;
`B-NONH-AUDIT.md`; `ROUND2.md`; `LEAF_B.md`; `CONTINUE.md`; `CORE-c1-drift.md`. The
zero-energy branch of `general_theorem.chem.py` was read.

**Sources, NOT read:** Lagrange 1772, Euler, Moulton 1910, Saari 1971, Fenichel,
Saari-Hulkower 1981, Moeckel, Wintner. Nothing rests on any of them except through a named
join above.
"""

from fractions import Fraction as Fx  # `Fr` is francium in chemlean
from math import gcd, isqrt

from chemlean import *

# ---------------------------------------------------------------------------
# 1. No rational equilateral triangle has a rational squared side (Claim A).
#    The algebra of f3-no-rational-lagrange-cp, re-checked here for self-containment.
# ---------------------------------------------------------------------------

u1, u2, u3, v1, v2, v3 = (unknown(n) for n in ("u1", "u2", "u3", "v1", "v2", "v3"))
uu = u1 * u1 + u2 * u2 + u3 * u3
vv = v1 * v1 + v2 * v2 + v3 * v3
uv = u1 * v1 + u2 * v2 + u3 * v3
q1, q2, q3 = 2 * v1 - u1, 2 * v2 - u2, 2 * v3 - u3
qq = q1 * q1 + q2 * q2 + q3 * q3
qu = q1 * u1 + q2 * u2 + q3 * u3


@theorem
def the_equilateral_gram_matrix_gives_an_orthogonal_vector_of_norm_three():
    """P = 2v - u: P.u = 2 u.v - u.u and P.P = 4 v.v - 4 u.v + u.u. At (1, 1/2, 1): 0 and 3."""
    return (
        show(qu == 2 * uv - uu)
        and show(qq == 4 * vv - 4 * uv + uu)
        and 2 * exact("1/2") - 1 == 0
        and 4 * 1 - 4 * exact("1/2") + 1 == 3
    )


n1, n2, n3 = u1 - 1, u2, u3  # n = u - e1
nn = n1 * n1 + n2 * n2 + n3 * n3
un = u1 * n1 + u2 * n2 + u3 * n3


@theorem
def the_rational_reflection_in_u_minus_e1_sends_a_unit_u_to_e1():
    """2 u.n - n.n = u.u - 1, so u.u = 1 gives tau(u) = u - (2 u.n / n.n) n = e1."""
    return show(2 * un - nn == uu - 1)


x1, x2, x3 = (unknown(n) for n in ("x1", "x2", "x3"))
xx = x1 * x1 + x2 * x2 + x3 * x3
xn = x1 * n1 + x2 * n2 + x3 * n3
w1, w2, w3 = nn * x1 - 2 * xn * n1, nn * x2 - 2 * xn * n2, nn * x3 - 2 * xn * n3


@theorem
def the_rational_reflection_keeps_lengths():
    """|n.n x - 2 (x.n) n|^2 = (n.n)^2 x.x, so tau has |tau(x)|^2 = |x|^2."""
    return show(w1 * w1 + w2 * w2 + w3 * w3 == nn * nn * xx)


@theorem
def squares_mod_three_leave_only_zero_zero():
    """a^2 + b^2 = 0 (mod 3) only for a = b = 0 (mod 3). Checked for all residues."""
    return all((a * a + b * b) % 3 != 0 for a in range(3) for b in range(3) if (a, b) != (0, 0))


@theorem
def no_small_solution_of_a_squared_plus_b_squared_equals_three_c_squared():
    """No whole a, b and c > 0 with a^2 + b^2 = 3 c^2 and c <= 120."""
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
    """For every rational y, z: y^2 + z^2 != 3. The infinite descent is named `sorry`."""
    return (
        squares_mod_three_leave_only_zero_zero()
        and no_small_solution_of_a_squared_plus_b_squared_equals_three_c_squared()
        and sorry(
            "three_is_not_a_sum_of_two_squares: descent. a^2+b^2=3c^2 with a,b,c whole, c>0 "
            "least. Mod 3 gives 3|a and 3|b, then 3|c, a contradiction. For every c. Same "
            "descent as f3-no-rational-lagrange-cp and b4-a-admission-central-start-classification."
        )
    )


# --- The equilateral energy is a rational multiple of sqrt(q). ---

mA, mB, mC = (unknown(n, above=0) for n in ("mA", "mB", "mC"))
q = unknown("q", above=0)
sigma = mA * mB + mA * mC + mB * mC


@theorem
def the_equilateral_potential_is_a_rational_multiple_of_sqrt_q():
    """All sides sqrt q: U = Sigma / sqrt q = (Sigma / q) sqrt q, and Sigma / q is not 0."""
    return show(sigma / q * q == sigma) and show(sigma > 0) and show(q > 0)


U_UNIT = exact("3/2") * sqrt(exact("2"))  # masses 1,1,1, side^2 = 2


@theorem
def a_rational_kinetic_energy_is_decided_against_the_equilateral_potential():
    """T = 2121/1000 is below U = 3 sqrt 2 / 2, and T = 2122/1000 is above. Never equal."""
    return exact("2121/1000") < U_UNIT and exact("2122/1000") > U_UNIT


@theorem
def the_unit_side_squared_two_triangle_has_an_irrational_potential():
    """Masses 1,1,1 at (1,0,0), (0,1,0), (0,0,1): U = 3 / sqrt 2 = (3/2) sqrt 2, irrational."""
    X = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    sides = [sum((X[i][k] - X[j][k]) ** 2 for k in range(3)) for i, j in ((0, 1), (0, 2), (1, 2))]
    return sides == [2, 2, 2] and exact("2121/1000") < U_UNIT and exact("2122/1000") > U_UNIT


# --- Corollary B: E = 0 forces rational distances (uses a1). ---

rm1, rm2, rm3 = (unknown(n, above=0) for n in ("rm1", "rm2", "rm3"))


@theorem
def sqrt_independence_from_a1():
    """Square roots of distinct squarefree integers are Q-independent: a1-sqrt-independence.md."""
    return sorry(
        "sqrt_independence_from_a1: hand proof in a1-sqrt-independence.md, for every n. Used only "
        "to turn 'some squared distance is not a rational square' into 'U is irrational'."
    )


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


def potential_classes(dist_sq, masses):
    """U = sum m_i m_j / sqrt(q_ij) as {squarefree s: coefficient of sqrt s}. Whole q's only."""
    out = {}
    for (i, j), qq_ij in dist_sq.items():
        s = squarefree_part(qq_ij)
        k = 1
        while k * k * s != qq_ij:
            k += 1
        out[s] = out.get(s, 0) + masses[i] * masses[j] / (k * s)
    return out


@theorem
def energy_zero_forces_rational_distances_on_the_examples():
    """(2,2,2): class {2}. (1,4,9) in a line: class {1}. (2,3,6): three positive classes.
    So a non-square squared distance leaves a positive irrational term in U (Corollary B)."""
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


# ---------------------------------------------------------------------------
# 2. Lagrange (equilateral) central configurations: pull and kappa = M / L^3.
# ---------------------------------------------------------------------------

m1, m2, m3 = (unknown(n, above=0) for n in ("m1", "m2", "m3"))
M = m1 + m2 + m3
p1, p2, p3 = (unknown(n, "m") for n in ("p1", "p2", "p3"))
cc = (m1 * p1 + m2 * p2 + m3 * p3) / M
L = unknown("L", "m", above=0)


@theorem
def equal_sides_make_the_pull_proportional_to_the_place():
    """Every pair at distance L: pull_i = -(M / L^3)(p_i - c), so kappa = M / L^3 (G = 1).
    Checked coordinate by coordinate; a vector identity is its three coordinates."""
    pull1 = (m2 * (p2 - p1) + m3 * (p3 - p1)) / L**3
    pull2 = (m1 * (p1 - p2) + m3 * (p3 - p2)) / L**3
    pull3 = (m1 * (p1 - p3) + m2 * (p2 - p3)) / L**3
    k = M / L**3
    return (
        show(pull1 == -k * (p1 - cc))
        and show(pull2 == -k * (p2 - cc))
        and show(pull3 == -k * (p3 - cc))
    )


@theorem
def the_symmetric_euler_family_is_a_central_configuration():
    """Masses m, mu, m at -a, 0, a: the end pull is -(mu/a^2 + m/(2a)^2) = -kappa a, the
    middle pull is 0. A central configuration for every m, mu, a > 0 (G = 1)."""
    mm, mu, ra = (unknown(n, above=0) for n in ("mm", "mu", "ra"))
    k = mu / ra**3 + mm / (4 * ra**3)
    p_end = mu * (0 - (-ra)) / ra**3 + mm * (ra - (-ra)) / (2 * ra) ** 3
    p_mid = mm * ((-ra) - 0) / ra**3 + mm * (ra - 0) / ra**3
    return show(p_end == -k * (-ra)) and show(p_mid == 0)


# ---------------------------------------------------------------------------
# 3. Euler (collinear) central configurations: the Moulton quintic and its rational roots.
# ---------------------------------------------------------------------------

r1m, r2m, r3m, rho = (unknown(n, above=0) for n in ("r1m", "r2m", "r3m", "rho"))

# Bodies at 0, 1, 1 + rho in line order (end i, middle k, end j). Pull along the line.
A1 = r2m / 1 + r3m / (1 + rho) ** 2
A2 = -r1m / 1 + r3m / rho**2
A3 = -r1m / (1 + rho) ** 2 - r2m / rho**2
P = (
    r1m * rho**3 * (rho**2 + 3 * rho + 3)
    + r2m * (rho + 1) ** 2 * (rho**3 - 1)
    - r3m * (3 * rho**2 + 3 * rho + 1)
)


@theorem
def the_cleared_elimination_is_the_moulton_quintic():
    """rho^2 (1 + rho)^2 [ rho (A1 - A2) - (A2 - A3) ] = P(rho), identically."""
    return show(rho**2 * (1 + rho) ** 2 * (rho * (A1 - A2) - (A2 - A3)) == P)


@theorem
def the_coefficients_of_the_quintic():
    """P = (m1+m2) rho^5 + (3m1+2m2) rho^4 + (3m1+m2) rho^3 - (m2+3m3) rho^2
    - (2m2+3m3) rho - (m2+m3), with (m1,m2,m3) the line-order masses."""
    expanded = (
        (r1m + r2m) * rho**5
        + (3 * r1m + 2 * r2m) * rho**4
        + (3 * r1m + r2m) * rho**3
        - (r2m + 3 * r3m) * rho**2
        - (2 * r2m + 3 * r3m) * rho
        - (r2m + r3m)
    )
    return show(expanded == P)


c5, c4, c3, d2, d1, d0 = (unknown(n, above=0) for n in ("c5", "c4", "c3", "d2", "d1", "d0"))
hstep = unknown("hstep", above=0)


def f_poly(t):
    return c5 * t**2 + c4 * t + c3 - d2 / t - d1 / t**2 - d0 / t**3


@theorem
def p_over_rho_cubed_goes_up_strictly():
    """P/rho^3 = f(rho) with the positive coefficients below, and f(rho + h) - f(rho) is a sum
    of positive terms for every h > 0. So P has at most one positive root per ordering."""
    t = rho + hstep
    rise = (
        c5 * hstep * (rho + t)
        + c4 * hstep
        + d2 * hstep / (rho * t)
        + d1 * hstep * (rho + t) / (rho**2 * t**2)
        + d0 * hstep * (rho**2 + rho * t + t**2) / (rho**3 * t**3)
    )
    return show(f_poly(t) - f_poly(rho) == rise) and show(rise > 0)


rc0, rc1, rc2, rc3, rc4, rc5 = (unknown(n) for n in ("rc0", "rc1", "rc2", "rc3", "rc4", "rc5"))
pp, qq = unknown("pp"), unknown("qq")


def P5(co, x):
    return co[5] * x**5 + co[4] * x**4 + co[3] * x**3 + co[2] * x**2 + co[1] * x + co[0]


@theorem
def q_fifth_times_p_of_p_over_q_is_the_integral_form():
    """q^5 P(p/q) = rc5 p^5 + rc4 p^4 q + ... + rc0 q^5. The reduction behind the rational
    root theorem (J10); the divisibility step is hand."""
    co = [rc0, rc1, rc2, rc3, rc4, rc5]
    integral = (
        rc5 * pp**5 + rc4 * pp**4 * qq + rc3 * pp**3 * qq**2
        + rc2 * pp**2 * qq**3 + rc1 * pp * qq**4 + rc0 * qq**5
    )
    with given(qq > 0):
        return show(qq**5 * P5(co, pp / qq) == integral)


# --- exact integer tools for the three worked mass triples ---


def centre_scalar(m, x):
    total = sum(m)
    c = sum(a * b for a, b in zip(m, x, strict=True)) / total
    return [a - c for a in x]


def quintic_coeffs(a, b, c):
    """Integer coefficients, highest power first, of P for masses in line order (a, b, c)."""
    den = 1
    for t in (Fx(a), Fx(b), Fx(c)):
        den = den * t.denominator // gcd(den, t.denominator)
    ai, bi, ci = (int(Fx(t) * den) for t in (a, b, c))
    return [ai + bi, 3 * ai + 2 * bi, 3 * ai + bi, -(bi + 3 * ci), -(2 * bi + 3 * ci), -(bi + ci)]


def eval_poly(co, t):
    out = Fx(0)
    for k in co:
        out = out * t + k
    return out


def divisors(n):
    n = abs(n)
    return [d for d in range(1, n + 1) if n % d == 0]


def positive_rational_roots(co):
    """Rational root test: p | constant term, q | leading coefficient. Finite (J10)."""
    lead, const = co[0], co[-1]
    found = set()
    for a in divisors(const):
        for b in divisors(lead):
            t = Fx(a, b)
            if eval_poly(co, t) == 0:
                found.add(t)
    return sorted(found)


def rational_euler_shapes(m):
    """All (middle body k, rho) with rho > 0 rational and P = 0, ends in index order."""
    out = []
    for k in range(3):
        i, j = [t for t in range(3) if t != k]
        for rr in positive_rational_roots(quintic_coeffs(m[i], m[k], m[j])):
            out.append((k, rr))
    return out


def shape(m, k, rr):
    """Centred shape with gaps 1 (end i to middle k) and rr (middle k to end j)."""
    i, j = [t for t in range(3) if t != k]
    pos = {i: Fx(0), k: Fx(1), j: 1 + rr}
    return centre_scalar(m, [pos[t] for t in range(3)])


@theorem
def masses_1_2_3_have_no_rational_euler_shape():
    """The three orderings all fail the rational root test for masses (1, 2, 3)."""
    return rational_euler_shapes([Fx(1), Fx(2), Fx(3)]) == []


@theorem
def masses_19_19_167_have_the_rational_shape_rho_two():
    """P(2) = 0, and the root test finds (middle body 1, rho = 2)."""
    return eval_poly(quintic_coeffs(19, 19, 167), Fx(2)) == 0 and (
        (1, Fx(2)) in rational_euler_shapes([Fx(19), Fx(19), Fx(167)])
    )


@theorem
def equal_masses_have_rho_one_for_every_ordering():
    """m1 = m3 gives P(1) = 0 for every middle mass: an identity in m1, m2."""
    return show(r1m * 1**3 * (1 + 3 + 3) + r2m * 2**2 * (1 - 1) - r1m * (3 + 3 + 1) == 0)


@theorem
def at_most_one_positive_root_per_ordering():
    """P/rho^3 strictly increases (theorem above), so each middle body gives at most one shape.
    Equal masses: three shapes rho = 1. (1,2,3): none. (19,19,167): three, one per middle body."""
    eq = rational_euler_shapes([Fx(1), Fx(1), Fx(1)])
    m3s = rational_euler_shapes([Fx(19), Fx(19), Fx(167)])
    return (
        eq == [(0, Fx(1)), (1, Fx(1)), (2, Fx(1))]
        and rational_euler_shapes([Fx(1), Fx(2), Fx(3)]) == []
        and sorted(k for k, _ in m3s) == [0, 1, 2]
        and len({k for k, _ in m3s}) == len(m3s)
    )


# ---------------------------------------------------------------------------
# 4. The exact admission predicate for the F3 branch at central configurations.
#
# A start is (m, X, V) with rational m > 0, X, V rational, CM at rest. For the Euler
# (collinear) branch X and V are given as a rational scalar parameter along the line (J4).
# The Lagrange (equilateral) branch is rejected outright by section 1.
# ---------------------------------------------------------------------------


def is_rational_square(t):
    t = Fx(t)
    return (
        t > 0
        and isqrt(t.numerator) ** 2 == t.numerator
        and isqrt(t.denominator) ** 2 == t.denominator
    )


def mass_dot(m, z):
    return sum(Fx(a) * Fx(b) for a, b in zip(m, z, strict=True))


def is_central_collinear(m, z):
    """Exact centrality test for collinear rational data in a rational line parameter (J4).

    CM at 0 is required; the pull is sum_j m_j sign(z_j - z_i) / (z_j - z_i)^2, and it must
    equal -kappa z_i for one kappa > 0. Exact rational arithmetic."""
    m = [Fx(t) for t in m]
    z = [Fx(t) for t in z]
    if len(set(z)) != 3 or mass_dot(m, z) != 0:
        return False
    kappa = None
    for i in range(3):
        pull = sum(
            m[j] * (z[j] - z[i]) / abs(z[j] - z[i]) ** 3 for j in range(3) if j != i
        )
        if z[i] == 0:
            if pull != 0:
                return False
        else:
            k = -pull / z[i]
            if kappa is None:
                kappa = k
            elif k != kappa:
                return False
    return kappa is not None and kappa > 0


def energy_collinear(m, z, v):
    """E = T - U for collinear rational data with rational distances (caller ensures)."""
    m = [Fx(t) for t in m]
    z = [Fx(t) for t in z]
    v = [Fx(t) for t in v]
    kinetic = Fx(1, 2) * sum(m[i] * v[i] ** 2 for i in range(3))
    potential = sum(
        m[i] * m[j] / abs(z[i] - z[j]) for i in range(3) for j in range(i + 1, 3)
    )
    return kinetic - potential


def admits_f3_euler(m, z, v):
    """Exact and complete test: is (m, z, v) an expanding homothetic E = 0 start at an Euler
    central configuration? Sound by exact arithmetic; complete because on collinear rational
    data every squared distance (z_i - z_j)^2 is a rational square, so the is_rational_square
    filter never rejects a valid start (no a1 and no descent are needed here)."""
    m = [Fx(t) for t in m]
    z = [Fx(t) for t in z]
    v = [Fx(t) for t in v]
    if mass_dot(m, z) != 0 or mass_dot(m, v) != 0:
        return False
    if not is_central_collinear(m, z):
        return False
    mu = None
    for i in range(3):
        if z[i] != 0:
            s = v[i] / z[i]
            if mu is None:
                mu = s
            elif s != mu:
                return False
        elif v[i] != 0:
            return False
    if mu is None or mu <= 0:
        return False
    for i in range(3):
        for j in range(i + 1, 3):
            if not is_rational_square((z[i] - z[j]) ** 2):
                return False
    return energy_collinear(m, z, v) == 0


def is_equilateral_rational(X):
    """Three rational points in Q^n with equal pairwise squared distances (> 0)."""
    X = [[Fx(t) for t in point] for point in X]
    n = len(X[0])
    dsq = [
        sum((X[i][k] - X[j][k]) ** 2 for k in range(n))
        for i in range(3)
        for j in range(i + 1, 3)
    ]
    return dsq[0] == dsq[1] == dsq[2] and dsq[0] > 0


@theorem
def the_side_squared_six_triangle_disproves_the_two_k_squared_claim():
    """(0,0,0), (2,1,1), (1,-1,2): all squared sides 6. The sketch's 'q in 2 (Q*)^2' is false."""
    X = [(0, 0, 0), (2, 1, 1), (1, -1, 2)]
    dsq = [sum((X[i][k] - X[j][k]) ** 2 for k in range(3)) for i, j in ((0, 1), (0, 2), (1, 2))]
    return dsq == [6, 6, 6] and is_equilateral_rational(X)


@theorem
def a_side_squared_six_equilateral_start_is_never_admitted():
    """A rational equilateral start (masses 1,1,1, side^2 6) is central (Lagrange) but has
    U = (1/2) sqrt 6 irrational, so E != 0 and the F3 predicate rejects it. Same for any
    equilateral rational triangle by three_is_not_a_sum_of_two_squares."""
    X = [(0, 0, 0), (2, 1, 1), (1, -1, 2)]
    U6 = exact("1") / 2 * sqrt(exact("6"))
    return (
        is_equilateral_rational(X)
        and exact("1224/1000") < U6
        and exact("1225/1000") > U6
        and three_is_not_a_sum_of_two_squares()
    )


EQ = [Fx(2), Fx(1), Fx(2)]
X_EQ = [Fx(-3), Fx(0), Fx(3)]
V_EQ = [Fx(-1), Fx(0), Fx(1)]


@theorem
def the_symmetric_euler_start_is_admitted():
    """Masses 2,1,2 at -3,0,3 with velocities -1,0,1: central, V = X/3, U = 2 = T, E = 0."""
    return (
        admits_f3_euler(EQ, X_EQ, V_EQ)
        and is_central_collinear(EQ, X_EQ)
        and energy_collinear(EQ, X_EQ, V_EQ) == 0
    )


@theorem
def wrong_speed_or_non_central_data_is_rejected():
    """Wrong speed (centre of mass at rest but not radial: (1, 2, -2)), contracting speed
    (radial with mu = -1/3 < 0: (1, 0, -1)), and a non-central collinear shape (masses 1, 2, 3
    at 3, -3, 1, centre of mass at 0 but the pulls are not proportional to the places) are all
    rejected."""
    return (
        not admits_f3_euler(EQ, X_EQ, [Fx(1), Fx(2), Fx(-2)])
        and not admits_f3_euler(EQ, X_EQ, [Fx(1), Fx(0), Fx(-1)])
        and not admits_f3_euler(
            [Fx(1), Fx(2), Fx(3)], [Fx(3), Fx(-3), Fx(1)], [Fx(2), Fx(-1), Fx(0)]
        )
    )


M319 = [Fx(19), Fx(19), Fx(167)]


def potential(m, z):
    m = [Fx(t) for t in m]
    z = [Fx(t) for t in z]
    return sum(m[i] * m[j] / abs(z[i] - z[j]) for i in range(3) for j in range(i + 1, 3))


def inertia(m, z):
    m = [Fx(t) for t in m]
    z = [Fx(t) for t in z]
    return sum(m[i] * z[i] ** 2 for i in range(3))


@theorem
def the_quintic_euler_family_is_admitted():
    """Masses 19,19,167, rho = 2 shape a. With s = 2 kappa(a) and X = s a, V = a, the start
    is central, V = (1/s) X, and E = 0. So the predicate accepts it."""
    a = shape(M319, 1, Fx(2))
    k1 = potential(M319, a) / inertia(M319, a)
    s = 2 * k1
    X = [s * t for t in a]
    V = list(a)
    return (
        is_central_collinear(M319, a)
        and admits_f3_euler(M319, X, V)
        and energy_collinear(M319, X, V) == 0
        and k1 == Fx(533, 36)
    )


@theorem
def the_lagrange_branch_has_no_admitted_rational_start():
    """The Lagrange branch is central but E = 0 is impossible for rational data (section 1).
    So the F3-central admission predicate is: Euler branch only, by the quintic test."""
    return (
        is_equilateral_rational([(1, 0, 0), (0, 1, 0), (0, 0, 1)])
        and three_is_not_a_sum_of_two_squares()
        and the_equilateral_potential_is_a_rational_multiple_of_sqrt_q()
    )


# ---------------------------------------------------------------------------
# 5. Part C of f3-cp-structure: the linear block at a rest point at infinity.
# ---------------------------------------------------------------------------

nu_blk, h_pos = unknown("nu_blk", above=0), unknown("h_pos", above=0)
h_neg, x_blk = unknown("h_neg"), unknown("x_blk")


def block_pos(x):
    return x**2 + nu_blk / 2 * x - h_pos


def block_neg(x):
    return x**2 + nu_blk / 2 * x - h_neg


@theorem
def positive_h_gives_one_unstable_and_one_stable_root():
    """h > 0: the block is -h < 0 at 0 and > 0 at x = 1 + h, so one root is above 0.
    With nu > 0 the product of the roots is -h < 0: the roots have opposite signs."""
    return show(block_pos(0) < 0) and show(block_pos(1 + h_pos) > 0)


@theorem
def negative_h_gives_no_nonnegative_root():
    """h < 0 and x >= 0: x^2 + (nu/2) x - h > 0, so both roots of the block have negative
    real part. These are the stable directions of the bending modes at an Euler CC."""
    with given(x_blk >= 0, h_neg < 0):
        return show(block_neg(x_blk) > 0)


@theorem
def the_lagrange_hessian_is_positive_on_both_shape_directions():
    """Equilateral side r, kappa = M/r^3. In distance coordinates each second derivative is
    3 m_ij / r^3 > 0; so both shape directions are unstable (codimension 2)."""
    r, mij = unknown("r", above=0), unknown("mij", above=0)
    kappa = M / r**3
    return (
        show(mij * (-1 / r**2 + kappa * r / M) == 0)
        and show(mij * (2 / r**3 + kappa / M) == 3 * mij / r**3)
        and show(3 * mij / r**3 > 0)
    )


@theorem
def the_euler_line_hessian_is_positive():
    """Along the line the Hessian is 2 z.Lz + kappa |z|^2 > 0 for z.Lz > 0: one unstable
    direction (codimension 1)."""
    zlz, kappa, z2 = unknown("zLz", above=0), unknown("kappa", above=0), unknown("z2", above=0)
    return show(2 * zlz + kappa * z2 > 0)


# --- the reduced radial law, squared (rest-point reduction J7) ---

rho_f, u_f, W_f = unknown("rho_f", above=0), unknown("u_f"), unknown("W_f", above=0)
k_f = unknown("k_f", above=0)


@theorem
def the_reduced_radial_law_is_nu_prime_equals_half_mod_w_squared():
    """rho' = u and rho u' = W - u^2 give (rho u^2)' = u (2W - u^2). With nu^2 = k rho u^2,
    |w|^2 = k rho (2W - u^2), and d/dtau = k^(1/2) rho^(3/2) d/dt, this is nu' = |w|^2/2
    squared. (Only the squared identity is checked; the derivation is J7.)"""
    moves = [(rho_f, u_f), (u_f, (W_f - u_f**2) / rho_f)]
    dP = change(rho_f * u_f**2, moves)
    lhs = (k_f * dP) ** 2 * k_f * rho_f**3
    nu2 = k_f * rho_f * u_f**2
    w2 = k_f * rho_f * (2 * W_f - u_f**2)
    return show(dP == u_f * (2 * W_f - u_f**2)) and show(lhs == nu2 * w2**2)


# ---------------------------------------------------------------------------
# 6. The non-homothetic rational completely-parabolic set: OPEN.
# ---------------------------------------------------------------------------


@theorem
def non_homothetic_rational_cp_membership_is_open():
    """E = 0, no collision, all r_ij -> infinity. The set is union_N W^s(N) x (0, inf):
    codim 1 at Euler, 2 at Lagrange (J5). Whether a rational point of W^s(N) minus the rest
    point exists is not known in either direction. Real points exist; rational membership and
    non-membership are both unproved. NOT separate from central admission: a start whose
    configuration IS an Euler central configuration but whose velocity is not radial is
    non-homothetic (section 7), so it is a central-configuration start this predicate rejects,
    and deciding it is this open question."""
    return sorry(
        "non_homothetic_rational_cp_membership_is_open: a rational E = 0 start that is completely "
        "parabolic and not homothetic lies on some W^s(N), a null set of codimension >= 1 with no "
        "known algebraic description; no finite exact membership certificate is known and "
        "non-membership is not proved. See r2-g7-f3-rational-cp-non-homothetic (i)."
    )


# ---------------------------------------------------------------------------
# 7. The homothetic predicate is a PROPER sub-family. A rational E = 0 start at an Euler
#    central configuration can be non-homothetic, so its clearance is the open question of
#    section 6, NOT a case the predicate decides. This corrects the earlier 'the two
#    questions are separate'.
# ---------------------------------------------------------------------------

M_EQ = [Fx(1), Fx(1), Fx(1)]
X_EQ10 = [Fx(-10), Fx(0), Fx(10)]        # masses 1,1,1: a collinear central configuration
V_EQ10 = [Fx(3, 14), Fx(-4, 7), Fx(5, 14)]   # CM 0, E = 0, not radial


@theorem
def the_nonradial_euler_central_start_is_valid_but_not_admitted():
    """masses 1,1,1 at -10,0,10 is an Euler central configuration (kappa = 1/800); V =
    (3/14, -4/7, 5/14) has centre of mass 0 and E = T - U = 1/4 - 1/4 = 0; V is not a
    multiple of X (the checked cross term is nonzero), so admits_f3_euler rejects it. So the
    homothetic predicate is NOT complete for E = 0 starts at central configurations. The first
    pass's headline 'F3 membership is decidable at the central configurations' is therefore not
    established: its decision procedure is provably incomplete. (Decidability itself is not
    refuted; on these starts it is the open non-homothetic question of section 6.)"""
    return (
        mass_dot(M_EQ, X_EQ10) == 0
        and mass_dot(M_EQ, V_EQ10) == 0
        and is_central_collinear(M_EQ, X_EQ10)
        and energy_collinear(M_EQ, X_EQ10, V_EQ10) == 0
        and V_EQ10[0] * X_EQ10[1] - V_EQ10[1] * X_EQ10[0] != 0   # not parallel to X
        and not admits_f3_euler(M_EQ, X_EQ10, V_EQ10)
    )


tc = unknown("tc")
den_c = 2 * (tc * tc + tc + 1)
ac = (tc * tc - 1) / den_c
bc = -tc * (tc + 2) / den_c


@theorem
def the_energy_zero_slice_is_a_rational_conic():
    """At the equal-mass Euler central configuration with distances 10, 10, 20, E = 0 is
    T = U = 1/4, i.e. a^2 + a b + b^2 = 1/4 in the relative velocities (a, b, -a-b). This
    holds identically for a = (t^2-1)/(2(t^2+t+1)), b = -t(t+2)/(2(t^2+t+1)). The conic has
    the rational point (a, b) = (1/2, 0), and a rational conic with a rational point has
    infinitely many rational points. So the non-homothetic central E = 0 starts form an
    infinite (positive-dimensional) rational family, not a finite list."""
    return (
        show(ac * ac + ac * bc + bc * bc == exact("1/4"))
        and exact("1/4") + 0 + 0 == exact("1/4")   # the point (1/2, 0)
    )


SQRT3 = turn(1 / 12) + turn(-1 / 12)   # 2 cos(pi/6) = sqrt 3, exact


@theorem
def three_is_a_sum_of_two_real_squares():
    """3 = (sqrt 3)^2 + 0^2 over the reals, with sqrt 3 exact. So 'no y^2 + z^2 = 3' is FALSE
    without integrality: chemlean's real-arithmetic prover cannot state or prove the rational
    version at all. The integer statement needs a proof rule chemlean lacks (well-ordering),
    which is the obstruction named in section 2, not a gap of this leaf."""
    return show(SQRT3 * SQRT3 + 0 * 0 == 3) and show(SQRT3 > 0)


@theorem
def rational_collinear_squared_distances_are_rational_squares():
    """For distinct rationals z_i, z_j the squared difference (z_i - z_j)^2 is a rational
    square, since it is |z_i - z_j|^2. Checked on a grid; marked evidence, not proof of the
    general statement. So the energy filter of admits_f3_euler is vacuous on collinear
    rational data: the Euler admission is decided by exact rational arithmetic alone, with
    no a1 and no descent."""
    zs = [Fx(0), Fx(1), Fx(2), Fx(3), Fx(-1), Fx(5, 7), Fx(-11, 3)]
    return all(is_rational_square((a - b) ** 2) for a in zs for b in zs if a != b)


# ---------------------------------------------------------------------------


@main
def show_the_cases():
    print("equal-mass rational Euler shapes:", rational_euler_shapes([Fx(1), Fx(1), Fx(1)]))
    print("masses 19,19,167 rational Euler shapes:", rational_euler_shapes(M319))
    print("masses 1,2,3 rational Euler shapes:", rational_euler_shapes([Fx(1), Fx(2), Fx(3)]))
    a = shape(M319, 1, Fx(2))
    print("rho = 2 centred shape:", a, "kappa_1 =", potential(M319, a) / inertia(M319, a))
    print("non-homothetic central E=0 start at (-10,0,10):", (X_EQ10, V_EQ10),
          "admitted:", admits_f3_euler(M_EQ, X_EQ10, V_EQ10))
    print("E of that start:", energy_collinear(M_EQ, X_EQ10, V_EQ10))
    print("symmetric Euler start admitted:", admits_f3_euler(EQ, X_EQ, V_EQ))