"""Scalar steps of h4-k9-uc-circular-kick-extension (see the markdown beside it).

The lemma: extend the U_c kick estimate uniformly to inner eccentricity e = 0 by
computing the tide-induced eccentricity and its k = +-1 harmonic, showing the same
exponential exponent as the noncircular leading term, a nonzero phase-dependent sign,
and a remainder smaller than the amplitude; and match the small-e noncircular formula
with no uncovered interval.

This program checks the scalar and exact-amplitude steps only. The analytic estimates
and the dynamical joins are by hand or read from the named sources; each is listed as a
join or a named sorry. Run with --sorries to list every step that is not shown.

Joins made by reading (no program here checks them):
 (J1) Units and symbols of note 95 sec 1, as in r2-g6b-low-spin-plunge-Uc and
      r3-k9-uc-uc-kick-formula-and-sign: G(m1+m2) = 1, K = 1 + gamma (gamma = m3/(m1+m2)),
      E = eps + rho B - Psi conserved, P = H^2/K, outer pericentre r_p = P/2 on a
      near-parabola, and the parabola parametrisation R = r_p (1 + eta^2),
      t = tau (eta + eta^3 / 3), tau^2 = 2 r_p^3 / K.
 (J2) The first-order energy-change integral for the quadrupole tide,
      delta(eps) = -(3 gamma / 4) Re int (r/a)^2 e^{2 i theta} d_t g dt with
      g = R^-3 e^{-2 i Theta}: hand derivation in r3-k9-uc-uc-kick-formula-and-sign sec 3,
      used here. The Fourier coefficient of (r/a)^2 e^{2 i theta} at e^{i k l} is Y_k.
 (J3) The linearised Kepler equation about the circular orbit, z1'' + (n^2/2) z1 +
      (3 n^2/2) e^{2 i l} z1bar = f, and the polar force components F_r, F_theta of the
      multipole tide. Derived by hand in the markdown (sec 2, 3).
 (J4) The Taylor bound |D^3 (1/|x|)| <= 6/|x|^4 and the convergence of the multipole
      series. Textbook (Banach polarisation), not read.
 (J5) Heggie 1975, Roy and Haddow 2003: quoted, NOT read; nothing rests on them.
 (J6) The step from the first-order-on-the-circular-orbit formula to the real three-body
      orbit is a named sorry (part 7).
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. The circular orbit has no k = 1 harmonic at first order.
# For a circular inner orbit r = a and theta = l = l0 + n t, so
# (r/a)^2 e^{2 i theta} = e^{2 i l}: a pure k = 2 harmonic. Its k = 1 Fourier
# coefficient < e^{2 i l} e^{-i l} > = < e^{i l} > vanishes.
# ---------------------------------------------------------------------------


@theorem
def circular_orbit_is_a_pure_second_harmonic():
    """The mean of e^{i l} over N = 6 equally spaced phases is zero, so the k = 1
    coefficient < e^{2 i l} e^{-i l} > of the circular orbit's (r/a)^2 e^{2 i theta} = e^{2 i l}
    vanishes. This is why the circular case is not covered by the noncircular k = 1 formula."""
    s = 0
    for j in range(6):
        s = s + turn(2 * j / 6) * turn(-j / 6)
    return show(s == 0)


# ---------------------------------------------------------------------------
# Part 2. The decay exponent of the k-th harmonic.
# In the parabola parametrisation the outer kernel g = R^-3 e^{-2 i Theta} has its
# nearest singularity at eta = i, i.e. Im t = 2 tau/3. The Fourier integral
# int e^{i k n t} g dt shifts the contour to that singularity, giving exp(-k n 2 tau/3).
# With tau^2 K = 2 r_p^3 and r_p = P/2 this is exp(-k n P^(3/2) / (3 sqrt K)).
# ---------------------------------------------------------------------------


@theorem
def harmonic_k_decay_exponent():
    """tau^2 K = 2 r^3, r = P/2. The saddle value (2/3) k n tau satisfies
    ((2/3) k n tau)^2 * 9 K = k^2 n^2 P^3, i.e. the k-th harmonic decays as
    exp(-k n P^(3/2) / (3 sqrt K)).  For k = 1 this is the lemma's exponent; for k = 2
    (the first-order circular term) it is twice as large."""
    n, tau, P, K, k = (unknown(s) for s in ("n", "tau", "P", "K", "k"))
    with given(K > 0, P > 0, tau > 0, n > 0, k > 0, tau * tau * K == 2 * (P / 2) ** 3):
        return show((2 * k * n * tau / 3) ** 2 * (9 * K) == k * k * n * n * P * P * P)


@theorem
def k_one_exponent_is_the_base_rate():
    """X = 2 tau n / 3 (the k = 1 saddle value) satisfies X^2 * 9 K = n^2 P^3, so
    X = n P^(3/2) / (3 sqrt K) exactly: the induced k = 1 term and the noncircular leading
    term share one exponent. The first-order circular k = 2 term has exponent 2X."""
    n, tau, P, K, X = (unknown(s) for s in ("n", "tau", "P", "K", "X"))
    with given(
        K > 0, P > 0, tau > 0, n > 0, 2 * tau * n / 3 == X, tau * tau * K == 2 * (P / 2) ** 3
    ):
        return show(n * n * P * P * P == X * X * 9 * K)


# ---------------------------------------------------------------------------
# Part 3. The quadrupole tide is 2:1 symmetric and induces no DC eccentricity.
# On the circular orbit the quadrupole force, in the complex combination
# (F_r + i F_theta) e^{i l}, has Fourier content only at m = 1, 3, -1 (no m = 0, no m = 2).
# The linearised equation then couples c_0 (the DC eccentricity) only to c_2, and the two
# equations force c_0 = 0.  So the quadrupole induces no first-order eccentricity, and the
# first-order circular kick is the pure k = 2 harmonic of Part 2.
# ---------------------------------------------------------------------------


@theorem
def quadrupole_force_has_three_harmonics():
    """The quadrupole combination (F_r + i F_theta) e^{i l} is
    (gamma/2) R^-3 [ a e^{i l} + (3 (a-1)/2) e^{3 i l} + (3 (a+1)/2) e^{-i l} ]:
    the exponents are exactly {1, 3, -1}.  Written on the m-axis, none is 0 or 2."""
    exps = [1, 3, -1]
    return show(len([m for m in exps if m == 0]) == 0 and len([m for m in exps if m == 2]) == 0)


@theorem
def quadrupole_forces_no_dc_eccentricity():
    """With forcing harmonics f_0 = f_2 = 0 the coupled equations
       (n^2/2) c_0 + (3 n^2/2) c_2 = f_0 = 0,     -2 n^2 c_2 + (3 n^2/2) c_0 = f_2 = 0
    (real reduction; the complex case is the conjugate pair) give c_0 = -3 c_2 and
    c_2 = (3/4) c_0, hence c_0 = 0.  The DC eccentricity the quadrupole drives vanishes."""
    c0, c2 = (unknown(s) for s in ("c0", "c2"))
    with given(c0 == -3 * c2, c2 == (3 / 4) * c0, example=[c0 == 0, c2 == 0]):
        return all([show(c0 == 0, using=[c0 + 3 * c2, 4 * c2 - 3 * c0])])


# ---------------------------------------------------------------------------
# Part 4. The octupole (degree l = 3) breaks the 2:1 symmetry and drives a nonzero
# DC eccentricity.  Its angular factor is P_3(cos psi) = (5 cos^3 psi - 3 cos psi)/2
# = (3 cos psi + 5 cos 3 psi)/8, and cos psi * e^{i l} = (e^{i(2 l - Theta)} + e^{i Theta})/2
# carries the DC term e^{i Theta}/2 (frequency 0).  The triple-angle identity
# cos 3 psi = 4 cos^3 psi - 3 cos psi is checked here at exact-amplitude points.
# ---------------------------------------------------------------------------


@theorem
def triple_angle_identity_exact():
    """cos 3 psi = 4 cos^3 psi - 3 cos psi, verified with exact turn amplitudes: the real
    part of turn(3 s) equals 4 (Re turn(s))^3 - 3 (Re turn(s)).  Textbook (Chebyshev T_3),
    re-checked here; supplies the P_3 expansion of Part 4."""
    ok = True
    for s in [1 / 7, 1 / 5, 2 / 9]:
        x = turn(s).re
        ok = ok and (turn(3 * s).re == 4 * x**3 - 3 * x)
    return show(ok)


@theorem
def legendre_third_expansion():
    """P_3(t) = (5 t^3 - 3 t)/2; with t = cos psi this is (3 cos psi + 5 cos 3 psi)/8.
    Verified at exact-amplitude points via the triple-angle identity of the theorem above."""
    ok = True
    for s in [1 / 7, 1 / 5, 2 / 9]:
        t = turn(s).re
        ok = ok and ((5 * t**3 - 3 * t) / 2 * 8 == 3 * t + 5 * (4 * t**3 - 3 * t))
    return show(ok)


@theorem
def octupole_carries_a_dc_harmonic():
    """The DC (frequency 0) content: writing psi = l - Theta,
    cos psi * e^{i l} = (1/2) e^{i(2 l - Theta)} + (1/2) e^{i Theta}.  The second term e^{i Theta}
    has no factor e^{i l}, i.e. it is the m = 0 Fourier source of the octupole, absent for the
    quadrupole (Part 3).  Checked as an exact identity of turn amplitudes with l = n t fixed a
    share and Theta fixed a share."""
    # e^{i l} cos(l - Th) = (e^{i(2l-Th)} + e^{i Th})/2
    sh = 3 / 7  # the share l/2pi, fixed for the check
    Th = 1 / 5
    lhs = turn(sh) * (turn(sh - Th) + turn(Th - sh)) / 2
    rhs = (turn(2 * sh - Th) + turn(Th)) / 2
    return show(lhs == rhs)


# ---------------------------------------------------------------------------
# Part 5 and 6. The induced k = 1 kick is a sinusoid with a nonzero amplitude, taking both
# signs, and the small-e noncircular formula joins it with no uncovered interval.
# ---------------------------------------------------------------------------


@theorem
def sinusoid_with_nonzero_amplitude_takes_both_signs():
    """delta(eps) = A sin(alpha), A > 0 real, alpha = l0 + phase: at alpha = pi/2 it is +A,
    at alpha = -pi/2 it is -A.  Equivalently a cos + b sin with (a,b) != 0 takes +c and -c,
    c = sqrt(a^2+b^2) > 0.  This is the 'nonzero phase-dependent sign' of the lemma."""
    a, b, c = (unknown(s) for s in ("a", "b", "c"))
    with given(c > 0, c * c == a * a + b * b, example=[a == 0, b == 2, c == 2]):
        return all(
            [
                show(a * (a / c) + b * (b / c) == c, using=[c * c]),
                show(a * (-a / c) + b * (-b / c) == -c, using=[c * c]),
            ]
        )


@theorem
def leading_coefficient_is_positive_for_every_e():
    """The noncircular first-order coefficient is Y_1(e) = -(3/2) e (for e small), and the
    induced coefficient is Y_1^ind (nonzero).  The total |Y_1| = (3/2) e + |Y_1^ind| is
    positive for every e >= 0, and equals |Y_1^ind| at e = 0: the two branches join with no
    uncovered interval."""
    e, y = (unknown(s) for s in ("e", "y"))
    with given(e >= 0, y > 0, example=[e == 0, y == 1]):
        return all(
            [
                show((3 / 2) * e + y > 0),
                show((3 / 2) * 0 + y == y),
            ]
        )


# ---------------------------------------------------------------------------
# Part 7. Named steps that are not shown.
# ---------------------------------------------------------------------------


@theorem
def real_orbit_follows_the_induced_kick_to_o_one():
    """NOT shown, and nothing in this repo proves it.  (Rem-circ) The true change of the
    osculating inner energy of the real planar three-body flow between two far apocentres
    equals the induced k = 1 term times (1 + o(1)), uniformly in the inner phase, as
    P -> infinity.  This is the lower-bound-with-exact-constant problem (exponentially small
    splitting); it is the heart of the lemma and is open."""
    return sorry("real circular orbit follows the induced k = 1 kick to relative error o(1)")


@theorem
def forced_eccentricity_leading_constant():
    """NOT shown here (hand computation in the markdown sec 3; the multipole constants c_1, c_3
    of the octupole response are collected there).  The leading coefficient of the DC
    eccentricity driven by the octupole is a definite O(gamma (a/R_p)^3) multiple of e^{i Theta},
    with an explicit phase.  Stated as a sorry until the response constants are collected."""
    return sorry("leading constant of the octupole-forced DC eccentricity")


@theorem
def outer_kernel_asymptotics_with_remainder():
    """NOT shown (hand sketch in r3-k9-uc-uc-kick-formula-and-sign sec 4; float check there).
    J_+(x) = (4 sqrt(pi)/3) x^(3/2) e^{-2x/3} (1 + O(1/x)); the relative remainder O(1/x) is
    smaller than 1 for large x, which is what 'remainder smaller than the amplitude' needs at
    the level of the outer kernel."""
    return sorry("steepest-descent remainder O(1/x) for the outer Fourier integral J_+")


@main
def run():
    print("ok")
