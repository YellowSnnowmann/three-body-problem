"""Leaf r2-g7-f3: the Euler (collinear) central configurations, derived, not quoted.

Serves node F3 of `LEAF_B.md` (the hypothesis `a_is_a_central_configuration` of
`f3-exact-homothetic-clearance`). The hand proof is in `r2-g7-f3-euler-cc-existence.md`.
Units: G = 1. Bodies in order on a line: 1 (left), 2 (middle), 3 (right) with masses m1, m2, m3.
The other two orderings are this one with the masses renamed. A = r12 > 0, B = r23 > 0.

**Shown by program (exact, for all masses and gaps A, B > 0).**

1. The pulls: acc1, acc2, acc3 (along the line, to the right) add up to 0, and
   sum m_i x_i acc_i = -U with U = m1 m2 / A + m1 m3 / (A+B) + m2 m3 / B (any origin).
2. The elimination of kappa: B (acc2 - acc1) - A (acc3 - acc2) times A^2 B^2 (A+B)^2 is minus
   Moulton's quintic Q(A, B), written out here from the pulls and not quoted.
3. With kappa defined by acc2 - acc1 = -kappa A, the third body's residual
   e3 - e2 = acc3 - acc2 + kappa B equals Q / (A^3 B^2 (A+B)^2), so Q = 0 gives it 0.
4. Q(1, r) / r^3 is strictly increasing in r > 0 (each term is), so Q has at most one root r > 0.
5. Q(1, r) < 0 for r small enough and > 0 for r large, with explicit bounds.
6. The Lagrange identity M I = sum m_i m_j r_ij^2, so I > 0 whenever the bodies are apart.

**Not shown by program (named `sorry`).** `intermediate_value_for_the_quintic`: a continuous
function that is < 0 at r0 and > 0 at r1 has a zero between them. Textbook.

**Joined by reading, no program checks these** (also in the markdown):
- the CC definition reduces to the two difference equations plus the centre (linear algebra);
- translation: acc is unchanged by moving the origin, so `x_i` may be `a_i + c`;
- reflection a -> -a swaps left and right and keeps the middle body; ratio r -> 1/r;
- three ordering classes: the middle body is a scale and reflection invariant;
- kappa = U / I > 0 once acc_i = -kappa a_i (substitution into item 1, then item 6);
- coincident positions are excluded because the CC equation has 1/|a_j - a_i|^3.

**Sources, not read.** Moulton 1910 (the quintic); Moeckel, notes on central configurations.
Nothing here rests on them: the quintic is derived in item 2. Descartes' rule is not used.
"""

from chemlean import *

m1, m2, m3 = (unknown(n, "kg", above=0) for n in ("m1", "m2", "m3"))
M = m1 + m2 + m3
A, B = unknown("A", "m", above=0), unknown("B", "m", above=0)
x1 = unknown("x1", "m")  # the origin is free
x2 = x1 + A
x3 = x1 + A + B

acc1 = m2 / A**2 + m3 / (A + B) ** 2
acc2 = -m1 / A**2 + m3 / B**2
acc3 = -m1 / (A + B) ** 2 - m2 / B**2

U = m1 * m2 / A + m1 * m3 / (A + B) + m2 * m3 / B

# Moulton's quintic, homogeneous: the ratio r = B / A gives Q(1, r).
Q = (
    (m1 + m2) * B**5
    + (3 * m1 + 2 * m2) * A * B**4
    + (3 * m1 + m2) * A**2 * B**3
    - (m2 + 3 * m3) * A**3 * B**2
    - (2 * m2 + 3 * m3) * A**4 * B
    - (m2 + m3) * A**5
)


@theorem
def the_pulls_add_up_to_zero():
    """sum m_i acc_i = 0 (Newton's third law, along the line)."""
    return show(m1 * acc1 + m2 * acc2 + m3 * acc3 == quantity("0 kg^2 m^-2"))


@theorem
def the_virial_sum_is_minus_U():
    """sum m_i x_i acc_i = -U, for every origin x1."""
    return show(m1 * x1 * acc1 + m2 * x2 * acc2 + m3 * x3 * acc3 == -U)


@theorem
def the_lagrange_identity():
    """M sum m_i (x_i - c)^2 = sum m_i m_j r_ij^2, with c the centre."""
    c = (m1 * x1 + m2 * x2 + m3 * x3) / M
    inertia = m1 * (x1 - c) ** 2 + m2 * (x2 - c) ** 2 + m3 * (x3 - c) ** 2
    pairs = m1 * m2 * A**2 + m1 * m3 * (A + B) ** 2 + m2 * m3 * B**2
    return show(M * inertia == pairs)


@theorem
def eliminating_kappa_gives_the_quintic():
    """B (acc2 - acc1) - A (acc3 - acc2) = -Q / (A^2 B^2 (A+B)^2)."""
    lhs = B * (acc2 - acc1) - A * (acc3 - acc2)
    return show(lhs * A**2 * B**2 * (A + B) ** 2 == -Q)


@theorem
def the_third_residual_is_the_quintic_over_a_positive_factor():
    """With kappa = -(acc2 - acc1) / A, the residuals e_i = acc_i + kappa x_i satisfy
    e2 - e1 = 0 and e3 - e2 = +Q / (A^3 B^2 (A+B)^2)."""
    kappa = -(acc2 - acc1) / A
    e1 = acc1 + kappa * x1
    e2 = acc2 + kappa * x2
    e3 = acc3 + kappa * x3
    return show(e2 - e1 == quantity("0 kg m^-2")) and show(
        (e3 - e2) * A**3 * B**2 * (A + B) ** 2 == Q
    )


# --- one root: the ratio r = B / A, set A = 1 ---

r, d = unknown("r", above=0), unknown("d", above=0)


def q_over_r3(t):
    """Q(1, t) / t^3."""
    return (
        (m1 + m2) * t**2
        + (3 * m1 + 2 * m2) * t
        + (3 * m1 + m2)
        - (m2 + 3 * m3) / t
        - (2 * m2 + 3 * m3) / t**2
        - (m2 + m3) / t**3
    )


@theorem
def the_quintic_over_r_cubed_is_strictly_increasing():
    """For r > 0 and d > 0: Q(1, r+d)/(r+d)^3 > Q(1, r)/r^3. Each of the six terms is monotone."""
    return show(q_over_r3(r + d) > q_over_r3(r))


@theorem
def the_quintic_over_r_cubed_is_the_quintic_over_r_cubed():
    """Q(1, t) = t^3 q_over_r3(t): the rewriting used above is an identity."""
    t = r
    q1 = (
        (m1 + m2) * t**5
        + (3 * m1 + 2 * m2) * t**4
        + (3 * m1 + m2) * t**3
        - (m2 + 3 * m3) * t**2
        - (2 * m2 + 3 * m3) * t
        - (m2 + m3)
    )
    return show(q1 == t**3 * q_over_r3(t))


@theorem
def the_quintic_is_negative_at_zero():
    """Q(1, 0) = -(m2+m3) < 0. The IVT is applied on [0, R], with Q continuous at 0."""
    return show(-(m2 + m3) < quantity("0 kg"))


@theorem
def the_quintic_is_positive_for_large_r():
    """Q(1, R) > 0 at R = 1 + (4 m2 + 7 m3) / (m1 + m2), for all masses."""
    R = 1 + (4 * m2 + 7 * m3) / (m1 + m2)
    q = (
        (m1 + m2) * R**5
        + (3 * m1 + 2 * m2) * R**4
        + (3 * m1 + m2) * R**3
        - (m2 + 3 * m3) * R**2
        - (2 * m2 + 3 * m3) * R
        - (m2 + m3)
    )
    return show(q > quantity("0 kg"))


@theorem
def intermediate_value_for_the_quintic():
    """A polynomial with Q(0) < 0 and Q(R) > 0 has a zero in (0, R)."""
    return sorry("the intermediate value theorem for a continuous function on [0, R]")


@theorem
def exactly_one_positive_root():
    """Existence by the sign change and the IVT, uniqueness by strict monotonicity."""
    return (
        the_quintic_is_negative_at_zero()
        and the_quintic_is_positive_for_large_r()
        and intermediate_value_for_the_quintic()
        and the_quintic_over_r_cubed_is_strictly_increasing()
        and the_quintic_over_r_cubed_is_the_quintic_over_r_cubed()
    )


@theorem
def euler_collinear_central_configurations_exist_and_are_unique_per_ordering():
    """The whole chain for one ordering (middle body 2): the two CC conditions reduce to Q = 0
    (the residuals above), Q = 0 has one positive root, and the centre fixes the origin."""
    return (
        eliminating_kappa_gives_the_quintic()
        and the_third_residual_is_the_quintic_over_a_positive_factor()
        and the_pulls_add_up_to_zero()
        and the_virial_sum_is_minus_U()
        and the_lagrange_identity()
        and exactly_one_positive_root()
    )


@main
def say():
    print("Euler CC: one positive root of Moulton's quintic per ordering; see the markdown.")
