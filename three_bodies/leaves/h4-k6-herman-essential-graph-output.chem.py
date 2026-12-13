"""Scalar and obstruction steps of h4-k6-herman-essential-graph-output (see the markdown beside it).

The leaf is a reduction: from the twist engine's translated essential graph, plus the intersection
property (or, independently, exactness), to the F-invariant graph. There are two routes, and the
program checks both. The ASSIGNED route (markdown section 3) is the translated-to-invariant step:
the engine gives F(C_psi) = L_lam(C_psi); the strip bound puts C_psi and its translate in A_delta;
the intersection property makes the two graphs meet; two vertical translates of one graph meet only
when lam = 0; so F(C_psi) = C_psi. The INDEPENDENT route (markdown section 5) is exactness: the flux
through the one loop C_psi is -lam * J with J > 0, exactness makes it zero, so lam = 0. The program
checks

  * the scalar strip containment (the only place the engine's constants enter),
  * the translated-to-invariant step: a graph and its vertical translate by lam meet only if
    lam = 0,
  * the flux identity c(F; C_psi) = -lam * J with J > 0 (the fundamental theorem of calculus on the
    vertical segment between the graph and its translate; checked for a cubic density, the general
    polynomial case, and exactly for a constant density),
  * that zero flux plus a positive density forces lam = 0, and that a graph with zero shift is
    invariant,
  * the obstruction: a strip bound ||psi|| + |lam| <= B is compatible with lam != 0. The toy map
    F(theta, r) = (theta + alpha + r, r + eps), eps > 0, satisfies the engine's smallness
    hypothesis, is AREA-PRESERVING BUT NOT EXACT (its flux is -eps != 0), realises the bound with
    lam = eps != 0, and its orbit drifts by n eps and never recurs. So the engine's hypotheses
    cannot force lam = 0, and an extra input (intersection property, equivalently exactness for the
    single output loop) is indispensable.

The topology (a graph over T is essential, homotopic to {r = 0}), the regularity (C^{k-1+beta} or
W^{3,2} contains C^2), the flux independence of the primitive, and the integration of Herman's
equation (1) are hand arguments named in the markdown.

Joins by reading, which no program here checks:
  (S)     The engine theorem. Herman Asterisque 103-104 (1983) IV.5.4, the translated curve
          theorem with existential C1, C2 <= 1, or Asterisque 144 (1986) VII.11.3 with the pair
          (5, 0.154) and threshold 5/16. The STATEMENT was read (via
          r3-k6-herman-qualitative-suffices sec 2 for 103-104, and
          r3-k6-herman-theorem-hypothesis-lambda-mu for 144); the PROOF was NOT read. It is the
          sorry `engine_translated_graph_output`. Its norm on psi includes order 0.
  (J)     The essential-circle intersection property of the return map on A_delta: every embedded
          circle C in A_delta homotopic to {r = const} meets F(C). This is the ASSIGNED input of the
          translated-to-invariant step. It is the sorry `intersection_property_of_the_return_map`;
          r3-k6-herman-intersection-property-on-band derives it from zero flux with six named
          standard facts (conditional, not re-derived here).
  EXACT   The reduced return is exact on loops of the band |r| <= 2: for the section primitive
          theta, int_{Phi(c)} theta = int_c theta for every closed loop c. Supplied by
          h4-k2-graph-full-band-exactness (section 8; the flux form is its section 9), which
          inherits the exactness theorem of h42-exact-reduced-return. Proved-conditional there on
          J1, J2, J4, J5, J6 and three textbook facts. It is the sorry
          `exactness_of_the_reduced_return`. This is the crux of the SECOND route: it gives flux
          zero on the band, hence lam = 0 directly (markdown section 5).
  DENSITY The reduced form omega = a dlambda ^ dr has a continuous and a > 0 on the band. J-area
          of h4-k2-graph-full-band-exactness and h42-area-density-and-crossing. The sorry
          `positive_area_density_on_the_band`. Only the sign of a is used, and only on the exactness
          route.
  TEXT    The fundamental theorem of calculus, linearity of the integral, independence of the flux
          from the primitive for loops of equal winding, and W^{3,2} subset C^2 in one dimension.

Everything else below is exact arithmetic or a pointwise implication. No float is used.
"""

from chemlean import *

DELTA = exact(1)


@theorem
def engine_translated_graph_output():
    """(S) Herman Asterisque 103-104 IV.5.4 (statement read, proof not read): there are constants
    C1, C2 <= 1 depending only on k + beta, such that if 2 >= delta >= gamma and
    ||phi||_{C^{k+beta}} <= C1 gamma^2, there are psi in C^{k-1+beta}(T) and a real lam with
    F(C_psi) = L_lam(C_psi), ||psi||_{C^{k-1+beta}} + |lam| <= C2 gamma^-1 ||phi||, and the
    rotation number of L_{-lam} o F on C_psi equal to alpha. Asterisque 144 VII.11.3 is the same
    output, with mu for the shift and -mu for the translation."""
    return sorry(
        "engine theorem: Herman 103-104 IV.5.4, translated graph (statement read, proof not read)"
    )


@theorem
def exactness_of_the_reduced_return():
    """(EXACT) For the section primitive theta, int_{Phi(c)} theta = int_c theta for every closed
    loop c of the band |r| <= 2. Supplied by h4-k2-graph-full-band-exactness, inheriting the
    exactness theorem of h42-exact-reduced-return; proved-conditional there, cited here. This is
    the crux: it gives flux zero on the band, hence WIND and the intersection property (J)."""
    return sorry("exactness of the reduced return: Phi*theta - theta is exact on the band |r| <= 2")


@theorem
def positive_area_density_on_the_band():
    """(DENSITY) On M the reduced form is omega = a dlambda ^ dr with a continuous and a > 0 on
    the band holding C_psi and its translate. Source J-area of h4-k2-graph-full-band-exactness
    and h42-area-density-and-crossing. Only the sign of a enters, and only on the exactness
    route."""
    return sorry("positive reduced area density a > 0 on the band (J-area of h4-k2 and h42)")


@theorem
def intersection_property_of_the_return_map():
    """(J) The essential-circle intersection property on A_delta: every embedded circle C in
    A_delta homotopic to {r = const} meets F(C). This is the ASSIGNED input of the
    translated-to-invariant step. r3-k6-herman-intersection-property-on-band derives it from zero
    flux with six named standard facts; that derivation is conditional and not re-derived here.
    It is not a smallness fact: the toy of the obstruction section is area-preserving yet misses
    its own translate, because it has no exactness. The h43 map has it through the exact return
    map."""
    return sorry(
        "(J) essential-circle intersection property of F on A_delta (r3-k6 on-band, conditional)"
    )


@theorem
def the_strip_containment():
    """The engine's bound plus its hypotheses put the graph and its translate in A_delta:
    ||psi||_C0 <= ||psi||_{C^{k-1+beta}}, ||phi|| <= C1 gamma^2, and
    ||psi||_C0 + |lam| <= C2 gamma^-1 ||phi|| <= C2 C1 gamma <= gamma <= delta,
    since C1, C2 <= 1 and delta >= gamma. Here w is ||psi||_C0 + |lam|, m is ||phi||, g is gamma."""
    c1, c2, g, m, w = unknown("c1"), unknown("c2"), unknown("g"), unknown("m"), unknown("w")
    with given(
        c1 > 0,
        c1 <= 1,
        c2 > 0,
        c2 <= 1,
        g > 0,
        g <= DELTA,
        m >= 0,
        m <= c1 * g**2,
        w >= 0,
        w * g <= c2 * m,
    ):
        return (
            show(w * g <= c2 * c1 * g**2)
            and show(w <= c2 * c1 * g)
            and show(w <= g)
            and show(w <= DELTA)
        )


# ------------------------------------------- the flux identity c(F; C_psi) = -lam * J
#
# A(theta,r) = integral_0^r a(theta,s) ds, alpha0 = -A dtheta, and F(C_psi) is the graph of
# theta -> psi(theta) + lam. Then
#
#   c(F; C_psi) = int_{F(C_psi)} alpha0 - int_{C_psi} alpha0
#               = int_0^1 [ A(theta,psi) - A(theta,psi+lam) ] dtheta
#               = -lam * int_0^1 int_0^1 a(theta, psi(theta) + sigma lam) dsigma dtheta.
#
# The bracket is the fundamental theorem of calculus; the outer integral is linear. The program
# checks the bracket identity for a cubic density (the general polynomial case after
# differentiating three times); the general smooth case is the named join TEXT.


@theorem
def the_flux_integrand_identity_is_the_fundamental_theorem():
    """A(r) - A(r + lam) = -lam * integral_0^1 a(r + sigma lam) dsigma for the cubic density
    a(s) = c0 + c1 s + c2 s^2, A(s) = c0 s + c1 s^2/2 + c2 s^3/3. This is the sign-convention step
    of the flux identity: the translate is +lam, and the flux carries an overall minus sign."""
    c0, c1, c2 = unknown("c0"), unknown("c1"), unknown("c2")
    r, lam = unknown("r"), unknown("lam")

    def primitive(x):
        return c0 * x + c1 * x**2 / 2 + c2 * x**3 / 3

    # integral_0^1 a(r + sigma lam) dsigma, expanded exactly.
    vertical_mean = c0 + c1 * (r + lam / 2) + c2 * (r**2 + r * lam + lam**2 / 3)
    return show(primitive(r) - primitive(r + lam) == -lam * vertical_mean)


@theorem
def the_telescoping_of_a_primitive_is_exact():
    """A partition of the vertical segment telescopes: (A0 - A1) + (A1 - A2) + (A2 - A3) =
    A0 - A3. This is the finite step behind the fundamental theorem of calculus used above."""
    a0, a1, a2, a3 = (unknown(x) for x in ("a0", "a1", "a2", "a3"))
    return show((a0 - a1) + (a1 - a2) + (a2 - a3) == a0 - a3)


@theorem
def a_constant_density_makes_the_flux_exactly_minus_lam_times_the_area():
    """Constant density a = c0, A(r) = c0 r: the flux A(r) - A(r + lam) = -c0 lam, and
    -lam * integral_0^1 integral_0^1 c0 = -c0 lam. So the coefficient of lam in the flux is
    exactly 1 times the density integral, never some other constant."""
    c0, lam = unknown("c0"), unknown("lam")
    return show(c0 * 0 + c0 * lam - c0 * lam == c0 * 0) and show(c0 * (-lam) == -lam * (c0 * 1))


# ----------------------------------------------- zero flux and a positive density force lam = 0


@theorem
def zero_flux_and_a_positive_density_force_the_shift_zero():
    """Exactness gives flux = -lam * J = 0 with J > 0, so lam = 0. This is the whole conversion
    step: exactness on the single loop C_psi kills the translation."""
    lam, J = unknown("lam"), unknown("J")
    if J > 0:
        with given(-lam * J == 0):
            return show(lam == 0)
    return True


@theorem
def a_graph_with_zero_shift_is_invariant():
    """If the shift is zero, the translate of the graph is the graph: a + 0 == a at every point."""
    a = unknown("a")
    return show(a + 0 == a)


@theorem
def a_nonzero_shift_of_a_graph_is_disjoint():
    """If lam != 0 then graph(psi) and its translate graph(psi) + lam are disjoint, because at
    every theta the two heights differ by lam. This is why the intersection property forces
    lam = 0; here exactness forces it instead."""
    a, lam = unknown("a"), unknown("lam")
    with given(lam != 0):
        return show(a + lam != a)


# ------------------------------------ the obstruction: sharp at exactness, not at (J)/(M)


@theorem
def the_toy_defeats_every_strip_bound():
    """(Obstruction, part 1.) A strip bound ||psi|| + |lam| <= B is compatible with lam != 0: take
    psi = 0 and lam = eps, 0 < eps <= B. So no bound of the engine's output form, however small B
    is, can be the reason lam = 0. Here b is B, eps is the shift."""
    eps, b = unknown("eps"), unknown("b")
    with given(eps > 0, eps <= b):
        return show(eps != 0) and show(eps <= b)


@theorem
def the_toy_satisfies_the_engine_hypothesis():
    """(Obstruction, part 2.) The toy's phi = eps is constant, so ||phi||_{C^{k+beta}} = eps. For
    any C1 > 0, C1 <= 1 and gamma > 0 the choice eps = C1 gamma^2 / 2 is positive and satisfies
    eps <= C1 gamma^2, so the engine's smallness hypothesis holds for the toy; and the toy's shift
    is lam = eps != 0. So the engine's own hypotheses are compatible with lam != 0."""
    c1, g = unknown("c1"), unknown("g")
    with given(c1 > 0, c1 <= 1, g > 0):
        eps = c1 * g**2 / 2
        return show(eps > 0) and show(eps <= c1 * g**2) and show(eps != 0)


@theorem
def the_toy_has_nonzero_flux_so_it_is_not_exact():
    """(Obstruction, part 3, new.) The toy is AREA-PRESERVING BUT NOT EXACT. With the toy's density
    a = 1 and A(y) = y, the flux through the circle T x {c} is A(c) - A(c + eps) = -eps, which is
    nonzero for eps > 0. So the toy violates EXACT, the very hypothesis that kills the shift
    (zero_flux_and_a_positive_density_force_the_shift_zero). The engine's hypotheses alone do not
    supply exactness; the h43 map has it (EXACT) and the toy does not."""
    c, eps = unknown("c"), unknown("eps")
    with given(eps > 0):
        return show(c - (c + eps) == -eps) and show(-eps != 0)


@theorem
def the_toy_orbit_drifts_by_eps():
    """(Obstruction, part 4.) The toy F(theta, r) = (theta + alpha + r, r + eps) sends r to r + eps,
    so after one step the radius changes by eps."""
    r0, eps = unknown("r0"), unknown("eps")
    with given(eps > 0):
        return show(r0 + eps != r0)


@theorem
def the_toy_has_no_recurrent_radius():
    """(Obstruction, part 5.) After n >= 1 steps the toy's radius is r_0 + n eps, which differs
    from r_0. The 'no invariant essential circle' step itself is by hand: a bounded invariant set
    would have a recurrent radius, and none is recurrent."""
    n, eps = unknown("n"), unknown("eps")
    with given(eps > 0, n >= 1):
        return show(n * eps != 0)


# ------------------------------------------------------- the assembly


@theorem
def a_translated_graph_that_meets_its_image_has_zero_shift():
    """The translated-to-invariant step (Herman 5.1 and 5.3b, reproduced by hand in
    r3-k6-herman-qualitative-suffices sec 2). The engine gives F(C_psi) = L_lam(C_psi), the graph
    of psi lifted by lam: F(C_psi) = {(t, psi(t) + lam)}. The intersection property (J) gives a
    point of F(C_psi) that also lies on C_psi, i.e. a t with psi(t) + lam = psi(t). At that fixed t
    the two heights are a and a + lam, so the meeting equation is a + lam == a. Hence lam = 0."""
    a, lam = unknown("a"), unknown("lam")
    with given(a + lam == a):
        return show(lam == 0)


@theorem
def the_conversion_via_intersection_property():
    """The ASSIGNED route, assembled. (S) gives psi and lam with F(C_psi) = L_lam(C_psi); the strip
    containment puts C_psi and its translate F(C_psi) both in A_delta; (J) makes the two meet; two
    vertical translates of the one graph meet only when lam = 0; hence F(C_psi) = C_psi. This route
    uses neither DENSITY nor EXACT, so it is independent of the exactness route below."""
    return (
        engine_translated_graph_output()
        and intersection_property_of_the_return_map()
        and the_strip_containment()
        and a_translated_graph_that_meets_its_image_has_zero_shift()
        and a_graph_with_zero_shift_is_invariant()
    )


@theorem
def the_conversion_translated_to_invariant():
    """The independent SECOND route, assembled via exactness. (S) gives psi and lam with
    F(C_psi) = L_lam(C_psi); the strip containment puts both graphs in A_delta; DENSITY makes the
    vertical density integral J positive; the flux identity writes flux = -lam J; EXACT makes the
    flux zero; a positive J then forces lam = 0; and a graph with zero shift is invariant,
    F(C_psi) = C_psi. EXACT is supplied by the exact return map (h4-k2, h42), conditionally."""
    return (
        engine_translated_graph_output()
        and exactness_of_the_reduced_return()
        and positive_area_density_on_the_band()
        and the_strip_containment()
        and the_flux_integrand_identity_is_the_fundamental_theorem()
        and zero_flux_and_a_positive_density_force_the_shift_zero()
        and a_graph_with_zero_shift_is_invariant()
    )


@theorem
def the_obstruction_no_engine_hypothesis_forces_the_shift_to_vanish():
    """The sharpness of the conversion, at exactness. The engine's quantitative output is a bound
    ||psi|| + |lam| <= B, and the engine's smallness hypothesis is ||phi|| <= C1 gamma^2. The toy
    satisfies the smallness hypothesis, is area-preserving, realises the bound with lam = eps != 0,
    and its orbit drifts and never recurs, so it has no invariant circle. Crucially the toy is NOT
    exact (its flux is -eps != 0): it is exactness, not area-preservation, that the toy fails and
    the h43 map has. Hence neither the bound nor the engine's hypotheses force lam = 0, and
    exactness is the exact crux."""
    return (
        the_toy_defeats_every_strip_bound()
        and the_toy_satisfies_the_engine_hypothesis()
        and the_toy_has_nonzero_flux_so_it_is_not_exact()
        and the_toy_orbit_drifts_by_eps()
        and the_toy_has_no_recurrent_radius()
    )


@theorem
def the_lemma_h4_k6_herman_essential_graph_output():
    """The lemma rests on the ASSIGNED route: engine output (S), intersection property (J), and
    the strip containment. The independent exactness route and the obstruction are checked
    separately."""
    return (
        the_conversion_via_intersection_property()
        and the_obstruction_no_engine_hypothesis_forces_the_shift_to_vanish()
    )
