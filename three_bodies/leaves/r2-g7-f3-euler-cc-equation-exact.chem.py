"""Leaf r2-g7-f3-euler-cc-equation-exact: the Euler central configuration, exactly.

Serves g7-f3 (the sorry `a_is_a_central_configuration` of `f3-exact-homothetic-clearance`).
The hand proof and the statement are in `r2-g7-f3-euler-cc-equation-exact.md`.

Set-up (G = 1; the side `r_pb` is 1, which is no loss: see the markdown). Three bodies on a line,
`p` left, `b` in the middle, `q` right, with masses `mp, mb, mq > 0`. Put them at
`0, 1, 1 + rho`, so `r_pb = 1`, `r_bq = rho`, `r_pq = 1 + rho`, and `rho > 0`.
`A_i` is the pull on body i (sum of `m_j (u_j - u_i) / r_ij^3`, with the sign of the axis),
`c` is the centre of mass, and `a_i = u_i - c`.

What is shown by program, for unknown masses and `rho` (so for every ordering, once the
three names are given to the three bodies in each of the six ways, which item 7 does):

1. `Q(rho)` is the cleared form of `F = rho (A_p - A_b) - (A_b - A_q)`: the Moulton quintic.
2. The equations `A_i + k a_i = 0`, with `k = A_p - A_b`, equal `c_i F` for each i: a polynomial
   identity. So they hold when `Q = 0`.
3. Conversely, for any `k`, `F` is the combination `(E_q - E_b) - rho (E_b - E_p)` of the three
   equations `E_i = A_i + k a_i`. So the three equations force `Q = 0`, and `k = A_p - A_b`.
4. `k I - U1 = mq a_q F`, and `M I = Lagrange sum`: so on `Q = 0`, `k = U1 / I`, and `k > 0`.
5. `lambda^2 = 2 U1 / I = 2 k` is the energy-0 speed constant of the leaf.
6. The equal-mass instance `a = (-1, 0, 1)`: `k = 5/4`, `U1 = 5/2`, `I = 2`, `lambda^2 = 5/2`.
7. An unequal instance (`rho = 2`, exact rational masses 1, 2, 230/19): the literal equations of
   the leaf, with `|x|^3`, in exact fractions, for each of the six ways to name the bodies.

**Joined by reading** (no program checks these; the markdown lists them too):
  - the vector equations of the leaf are the axis equations times the unit vector of the line;
  - the six namings of three bodies are the six ways to give `(mp, mb, mq)` to `(m1, m2, m3)`;
    a reflection of the line swaps `p` and `q` and sends `rho` to `1/rho` (not used);
  - `|u_j - u_i|^3 (u_j - u_i)^-1` is `+-1 / r_ij^2`, with the sign read from the order;
  - the scale: for sides `L` instead of 1, `a_i` scales by `L` and `k` by `L^-3`;
  - existence of the root (one positive root, by monotone `Q / rho^3`) is in the markdown only.

**Sources.** None was needed. Moulton (1910) is the origin of the quintic; it was not read, and
nothing here rests on it: the coefficients are derived in item 1.
"""

from fractions import Fraction as Q
from itertools import permutations

from chemlean import *

# ---------------------------------------------------------------- the general identities

mp, mb, mq = (unknown(n, "kg", above=0) for n in ("mp", "mb", "mq"))
rho = unknown("rho", "", above=0)
k = unknown("k", "kg")  # a trial constant of proportionality, any sign
M = mp + mb + mq

Ap = mb + mq / (1 + rho) ** 2
Ab = -mp + mq / rho**2
Aq = -mp / (1 + rho) ** 2 - mb / rho**2

c = (mb + mq * (1 + rho)) / M
ap, ab, aq = -c, 1 - c, 1 + rho - c

kappa = Ap - Ab
F = rho * (Ap - Ab) - (Ab - Aq)

quintic = (
    (mb + mp) * rho**5
    + (2 * mb + 3 * mp) * rho**4
    + (mb + 3 * mp) * rho**3
    - (mb + 3 * mq) * rho**2
    - (2 * mb + 3 * mq) * rho
    - (mb + mq)
)

inertia = mp * ap**2 + mb * ab**2 + mq * aq**2
u1 = mp * mb + mp * mq / (1 + rho) + mb * mq / rho


@theorem
def the_quintic_is_the_cleared_equation():
    """rho^2 (1 + rho)^2 F = Q(rho): the coefficients are those of the Moulton quintic."""
    return show(rho**2 * (1 + rho) ** 2 * F == quintic)


@theorem
def the_centre_is_at_zero():
    """mp a_p + mb a_b + mq a_q = 0."""
    return show(mp * ap + mb * ab + mq * aq == 0)


@theorem
def the_equations_are_a_multiple_of_F():
    """With k = A_p - A_b: A_p + k a_p = A_b + k a_b = -(mq / M) F and A_q + k a_q = ((mp + mb) / M) F.

    So `Q = 0` (that is `F = 0`) gives all three central configuration equations.
    """
    return (
        show(Ap + kappa * ap == -(mq / M) * F)
        and show(Ab + kappa * ab == -(mq / M) * F)
        and show(Aq + kappa * aq == ((mp + mb) / M) * F)
    )


@theorem
def the_equations_force_the_quintic():
    """For any k, F = (E_q - E_b) - rho (E_b - E_p), and k = A_p - A_b = E_b - E_p taken off.

    E_i = A_i + k a_i. So E_p = E_b = E_q = 0 gives F = 0, and k - (A_p - A_b) = E_b - E_p = 0.
    """
    ep, eb, eq = Ap + k * ap, Ab + k * ab, Aq + k * aq
    return show(F == (eq - eb) - rho * (eb - ep)) and show(k - kappa == eb - ep)


@theorem
def the_lagrange_identity_for_the_line():
    """M I = mp mb (1)^2 + mp mq (1 + rho)^2 + mb mq rho^2, so I > 0."""
    return show(M * inertia == mp * mb + mp * mq * (1 + rho) ** 2 + mb * mq * rho**2) and show(
        M * inertia > 0
    )


@theorem
def the_equations_hold_when_the_quintic_vanishes():
    """Given Q(rho) = 0 directly: all three equations A_i + kappa a_i = 0 hold, kappa = A_p - A_b.

    This feeds the hypothesis straight into the rational identity, with no join by reading.
    """
    with given(quintic == 0):
        return (
            show(Ap + kappa * ap == 0)
            and show(Ab + kappa * ab == 0)
            and show(Aq + kappa * aq == 0)
        )


@theorem
def u1_is_positive():
    """U1 = mp mb / 1 + mp mq / (1 + rho) + mb mq / rho > 0."""
    return show(u1 > 0)


@theorem
def kappa_times_inertia_minus_u1_is_a_multiple_of_F():
    """k I - U1 = mq a_q F, with k = A_p - A_b. So F = 0 gives k = U1 / I."""
    return show(kappa * inertia - u1 == mq * aq * F)


@theorem
def a_multiple_of_zero_is_zero():
    """Abstract step: z = 0 and y = w z give y = 0. Used with y = k I - U1, w = mq a_q, z = F.

    JOIN BY READING: the program does not feed the line above into this one. (A run that
    substituted F == 0 into the rational identity itself did not finish in 30 s.)
    """
    w, z = unknown("w", "kg"), unknown("z", "kg")
    with given(z == 0):
        return show(w * z == 0)


@theorem
def a_positive_product_has_a_positive_factor():
    """Abstract step: k I = U with I > 0 and U > 0 gives k > 0. Used with k = kappa, U = U1."""
    ka = unknown("ka", "kg")
    ii, uu = unknown("ii", "kg", above=0), unknown("uu", "kg^2", above=0)
    with given(ka * ii == uu):
        return show(ka > 0)


@theorem
def kappa_is_positive_on_the_quintic():
    """On Q = 0: k I - U1 = mq a_q F = 0, so k I = U1, and k = U1 / I > 0."""
    return (
        kappa_times_inertia_minus_u1_is_a_multiple_of_F()
        and a_multiple_of_zero_is_zero()
        and the_lagrange_identity_for_the_line()
        and u1_is_positive()
        and a_positive_product_has_a_positive_factor()
    )


# ---------------------------------------------------------------- all six namings


def pulls(mp_, mb_, mq_, r):
    """Exact A_i, the centre, k, and a_i for fractions."""
    ap_ = mb_ + mq_ / (1 + r) ** 2
    ab_ = -mp_ + mq_ / r**2
    aq_ = -mp_ / (1 + r) ** 2 - mb_ / r**2
    m_ = mp_ + mb_ + mq_
    c_ = (mb_ + mq_ * (1 + r)) / m_
    return (ap_, ab_, aq_), (-c_, 1 - c_, 1 + r - c_), ap_ - ab_


def quintic_at(mp_, mb_, mq_, r):
    return (
        (mb_ + mp_) * r**5
        + (2 * mb_ + 3 * mp_) * r**4
        + (mb_ + 3 * mp_) * r**3
        - (mb_ + 3 * mq_) * r**2
        - (2 * mb_ + 3 * mq_) * r
        - (mb_ + mq_)
    )


def central_everywhere(mp_, mb_, mq_, r):
    """The quintic is 0, and every one of A_i + k a_i = 0 holds, in exact fractions."""
    (a1, a2, a3), (x1, x2, x3), k_ = pulls(mp_, mb_, mq_, r)
    return (
        quintic_at(mp_, mb_, mq_, r) == 0
        and a1 + k_ * x1 == 0
        and a2 + k_ * x2 == 0
        and a3 + k_ * x3 == 0
        and k_ > 0
    )


# ---------------------------------------------------------------- the equal-mass instance


@theorem
def equal_mass_instance():
    """Masses 1, 1, 1 and rho = 1: a = (-1, 0, 1), k = 5/4, U1 = 5/2, I = 2, lambda^2 = 5/2."""
    (a1, a2, a3), xs, k_ = pulls(Q(1), Q(1), Q(1), Q(1))
    i_ = sum(x * x for x in xs)
    u_ = Q(1) + Q(1) + Q(1, 2)
    lam2 = 2 * u_ / i_
    return (
        quintic_at(Q(1), Q(1), Q(1), Q(1)) == 0
        and xs == (Q(-1), Q(0), Q(1))
        and (a1, a2, a3) == (Q(5, 4), Q(0), Q(-5, 4))
        and k_ == Q(5, 4)
        and u_ == Q(5, 2)
        and i_ == 2
        and k_ * i_ == u_
        and lam2 == Q(5, 2)
        and lam2 == 2 * k_
        and central_everywhere(Q(1), Q(1), Q(1), Q(1))
    )


# ---------------------------------------------------------------- an unequal instance, six namings

# rho = 2: Q(2) = 63 mb + 104 mp - 19 mq. With mp = 1, mb = 2: mq = 230 / 19. Then rho = 2 is the root
# for the naming (p, b, q). The other five namings are the six ways to put these three masses on
# the indices 1, 2, 3, and the line is read with the literal equation of the leaf (cubes of |.|).
ROLE_MASS = {"p": Q(1), "b": Q(2), "q": Q(230, 19)}
ROLE_PLACE = {"p": Q(0), "b": Q(1), "q": Q(3)}  # 0, 1, 1 + rho with rho = 2


def literal_cc(masses, places):
    """sum_j m_j (x_j - x_i) / |x_j - x_i|^3 = -k a_i, for each i, with k = U1 / I, centre 0."""
    n = len(masses)
    tot = sum(masses)
    centre = sum(m * x for m, x in zip(masses, places)) / tot
    a = [x - centre for x in places]
    pull = [
        sum(masses[j] * (places[j] - places[i]) / abs(places[j] - places[i]) ** 3 for j in range(n) if j != i)
        for i in range(n)
    ]
    inertia_ = sum(m * x * x for m, x in zip(masses, a))
    u_ = sum(
        masses[i] * masses[j] / abs(places[i] - places[j]) for i in range(n) for j in range(i + 1, n)
    )
    k_ = u_ / inertia_
    return k_ > 0 and all(pull[i] == -k_ * a[i] for i in range(n)) and sum(m * x for m, x in zip(masses, a)) == 0


@theorem
def unequal_instance_in_every_naming():
    """For (mp, mb, mq) = (1, 2, 230/19) and rho = 2: the literal equations of the leaf, with
    k = U1 / I, for every one of the six ways to give the roles p, b, q to the indices 1, 2, 3."""
    roles = ("p", "b", "q")
    namings = list(permutations(roles))
    return len(namings) == 6 and quintic_at(Q(1), Q(2), Q(230, 19), Q(2)) == 0 and all(
        literal_cc([ROLE_MASS[r] for r in nm], [ROLE_PLACE[r] for r in nm]) for nm in namings
    )


@theorem
def the_instance_is_not_central_with_a_wrong_rho():
    """A guard: with rho = 3 instead of 2 the literal equations fail (the test can fail)."""
    return not literal_cc([ROLE_MASS[r] for r in "pbq"], [Q(0), Q(1), Q(4)])


@theorem
def a_is_a_central_configuration_for_the_euler_data():
    """The replacement for the sorry: for every masses and every root of Q, the equations hold
    with k = U1 / I > 0. By the identities, this holds for every naming (joined by reading)."""
    return (
        the_quintic_is_the_cleared_equation()
        and the_centre_is_at_zero()
        and the_equations_are_a_multiple_of_F()
        and the_equations_hold_when_the_quintic_vanishes()
        and the_equations_force_the_quintic()
        and kappa_is_positive_on_the_quintic()
        and equal_mass_instance()
        and unequal_instance_in_every_naming()
        and the_instance_is_not_central_with_a_wrong_rho()
    )
