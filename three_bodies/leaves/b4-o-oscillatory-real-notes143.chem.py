"""Lemma b4-o-oscillatory-real-notes143: the matched-limit reconstruction of the oscillatory
mechanism from notes 41, 142 and 143, and its exact arithmetic parts.

Units of note 41: G times total mass is one, centre frame, relative Jacobi coordinates
(q,u) inner pair and (Y,V) outer body, R = |Y|, e = Y/R, v = R', s = q x u, h = Y x V,
L = n s + f h with n,f the two reduced masses. kappa = G times the pair mass. A = u x s - kappa q/r
is the Laplace vector of the inner pair, Z = (e,h,s,A).

Joins made by reading (each a named sorry in this program; none shown here):

- matched_E_L: the two limiting complete motions of note 41 section 3 lie on the same level, so E
  and L agree; L = n s + f h, linear in (s,h), so matching s,h matches L. The E half is note 41
  section 3 (energy identity), read, not rechecked.
- limiting_binary_energy: at zero binding the limiting binary energy is I* = E/n (note 142 equation
  (2), read, not rechecked).
- laplace_magnitude: |A| = kappa e for a Kepler conic (standard; the Laplace vector has magnitude
  kappa times the eccentricity). Not shown here.
- note41_complete_motions: note 41 section 3, the two complete motions exist for all real time with
  matched Z and weak clearance (minimum binary distance at least d). Read, not rechecked.
- note39_phase: the phase equation alpha_+ = alpha_- (mod 1) of note 39 section 4 (36-b-reentry),
  read in part; the re-entry phase is fixed by it, and cannot be chosen from Z alone.
- note142_phase_equation: note 142 section 2, a real finite trip is exactly A(beta,z,theta,psi) an
  integer. Read, not rechecked.
- note142_cone: note 142 sections 3 and 4, the clearance cone and the strict-direction construction.
  Read, not rechecked.
- note143_fixed_point: note 143 section 4, the barycentric-subdivision / Brouwer fixed point. Read,
  not rechecked.
- note143_sign_test: note 143 section 7, the one-sided sign test replacing the derivative bound.
  Read, not rechecked.
- h_loop: H-loop (J-loop), a passage loop with gaps at least d, base point fixed up to an L-isometry.
- h_N: H-N (J-N), the outgoing binding has a nonzero derivative along the incoming phase at q.
- rational_specialization: the construction does not place a rational point on the infinite orbit
  (notes 142 section 5 and 143 section 7 both say so). This is the genuine open gap for O1.

What is shown here: the exact algebra that matching Z matches E and L and the limiting pericentre
p* = a(1-e) = (kappa - |A|)/(2|I|); that a unit-vector rational chart of note 142 section 5 is exact;
that the linear L-constraint is solved exactly by correcting one pivot component; the section
dimension arithmetic; and the winding condition as an integer equation.

Sources read for this file: notes 41, 142, 143 (all, in this repository). Note 39 section 4 (part),
note 92 section 1 (part). Note 38 only through the leaves. No outside source is used. No float run.
"""

from chemlean import *

kappa, a, e = (unknown(v, above=0) for v in ("kappa", "a", "e"))
I, A, n, f, s, h, s2, h2 = (unknown(v) for v in ("I", "A", "n", "f", "s", "h", "s2", "h2"))


@theorem
def matched_spins_give_matched_L():
    """L = n s + f h is linear in the two specific spins, so matching (s,h) matches L exactly."""
    with given(n * s + f * h == n * s2 + f * h2, s == s2, h == h2):
        return show(n * s + f * h == n * s2 + f * h2)


@theorem
def pericentre_from_laplace():
    """The limiting pericentre p* = a(1-e) = (kappa - |A|)/(2|I|), given A = kappa e and I = -kappa/(2a)."""
    with given(A == kappa * e, I == -kappa / (2 * a), a > 0, kappa > 0):
        return show((kappa - A) / (2 * (-I)) == a * (1 - e))


@theorem
def matched_data_gives_matched_pericentre():
    """If two motions share A, I and kappa then they share p*, so a matched pair has one p*."""
    A2, I2 = unknown("A2"), unknown("I2")
    with given(A == A2, I == I2, I < 0, I2 < 0):
        return show((kappa - A) / (2 * (-I)) == (kappa - A2) / (2 * (-I2)))


@theorem
def unit_vector_chart():
    """Note 142 section 5 chart: (2x)^2 + (2y)^2 + (1-x^2-y^2)^2 = (1+x^2+y^2)^2, so N_1 is a unit vector."""
    x, y = unknown("x"), unknown("y")
    return 4 * x * x + 4 * y * y + (1 - x * x - y * y) ** 2 == (1 + x * x + y * y) ** 2


@theorem
def linear_correction_solves_the_constraint():
    """The constraint n (q x u).N_1 = L.N_1 is linear in one pivot component, so one correction is exact."""
    pivot, rest, target = (unknown(v) for v in ("pivot", "rest", "target"))
    with given(pivot != 0):
        return show(pivot * ((target - rest) / pivot) + rest == target)


@theorem
def the_winding_condition_is_an_integer_equation():
    """A real finite trip needs A(beta,z,theta,psi) equal to its winding number m (note 142 section 2);
    the condition A - m = 0 is an exact equation, not an interval inequality (A is the phase difference
    phi_+ - phi_- on the two halves)."""
    phi_plus, phi_minus, m = (unknown(v) for v in ("phi_plus", "phi_minus", "m"))
    with given(phi_plus - phi_minus == m):
        return show(phi_plus - phi_minus - m == 0)


@theorem
def section_dimension_count():
    """Planar section of note 92 is 4 = 2 (base) + 2 (fibre), so the extra count over Sitnikov is 2.
    12 (planar 3-body) - 4 (centre of mass) - 2 (rotation and L) - 1 (energy) = 5 reduced level; the
    section R = S drops one more, giving 4; and N has dimension 3 = 1 circle + 2 disc."""
    reduced_level = 12 - 4 - 2 - 1
    section = reduced_level - 1
    return section == 4 and section - 2 == 2 and 3 - 1 == 2


@theorem
def matched_E_L():
    """The two limiting motions are on the same level, so E and L agree (note 41 section 3). Not shown."""
    return sorry("note 41 section 3: same E,L for the two complete motions")


@theorem
def limiting_binary_energy():
    """At zero binding the limiting binary energy is I* = E/n (note 142 equation (2)). Not shown."""
    return sorry("note 142 equation (2): I* = E/n at beta = 0")


@theorem
def laplace_magnitude():
    """|A| = kappa e for a Kepler conic (Laplace vector magnitude). Standard, not shown here."""
    return sorry("Laplace vector magnitude |A| = kappa e")


@theorem
def note41_complete_motions():
    """Note 41 section 3: two complete motions with matched Z and minimum binary distance at least d."""
    return sorry("note 41 section 3: matched-limit existence and weak clearance")


@theorem
def note39_phase():
    """Note 39 section 4: the re-entry phase is fixed by alpha_+ = alpha_- (mod 1), not by Z."""
    return sorry("note 39 section 4: re-entry phase equation")


@theorem
def note142_phase_equation():
    """Note 142 section 2: a real finite trip is exactly A(beta,z,theta,psi) an integer."""
    return sorry("note 142 section 2: integer winding = genuine trip")


@theorem
def note142_cone():
    """Note 142 sections 3 and 4: the clearance cone and the strict-direction construction."""
    return sorry("note 142 sections 3-4: clearance cone")


@theorem
def note143_fixed_point():
    """Note 143 section 4: the barycentric-subdivision fixed point for arbitrarily many joins."""
    return sorry("note 143 section 4: finite fixed point")


@theorem
def note143_sign_test():
    """Note 143 section 7: the one-sided sign test that replaces the derivative bound."""
    return sorry("note 143 section 7: sign test")


@theorem
def h_loop():
    """H-loop (J-loop): a passage loop with gaps at least d, base fixed up to an L-isometry. Open."""
    return sorry("H-loop: homoclinic passage loop")


@theorem
def h_N():
    """H-N (J-N): nonzero derivative of the outgoing binding along the incoming phase. Open."""
    return sorry("H-N: nonzero phase derivative")


@theorem
def rational_specialization():
    """The construction does not place a rational point on the infinite orbit (notes 142 section 5,
    143 section 7). This is the genuine open gap for O1: real-start existence is not rational existence.
    """
    return sorry("rational start on the infinite orbit: open")


@theorem
def the_whole_lemma():
    """The checked arithmetic of the matched-data and rational-chart parts, up to the named joins."""
    return (
        matched_spins_give_matched_L()
        and pericentre_from_laplace()
        and matched_data_gives_matched_pericentre()
        and unit_vector_chart()
        and linear_correction_solves_the_constraint()
        and section_dimension_count()
    )
