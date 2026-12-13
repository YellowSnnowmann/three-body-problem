"""Leaf c3-p2-s2-l4-relativization-barrier: scalar checks and named sorries.

Joins by reading (no program checks them); the hand proof is in the .md file:
  1. H16 of note 16, here replaced by the abstract class C (axioms A1 to A4 in the .md).
     Nothing here shows that the real three-body field is in C, or that C has a member
     with a rational start on Sigma.
  2. Strict monotonicity of eps -> v*(d0; eps) (axiom A3) and its computability (A2).
  3. Recursion theory and the Goedel step are textbook and not formalised.
Sources: p2-no-algebraic-certificate N3 (read). Graca-Zhong-Buescu 1201.0164 and
Graca-Zhong 2015: abstract and an excerpt seen; analogy only, nothing rests on them.
No float run is used.
"""

from chemlean import *


@theorem
def halting_shift_stays_in_the_allowed_window():
    """t_M = kappa * 2^-n with n >= 1 satisfies 0 < t_M <= kappa/2, so eps0 + t_M stays
    inside [eps0 - kappa, eps0 + kappa] and the constants of A1 are unchanged."""
    kappa, m = unknown("kappa", above=0), unknown("m", above=0)
    with given(m <= 1 / 2):
        return show(kappa * m <= kappa / 2) and show(kappa * m > 0)


@theorem
def a_strict_increase_moves_the_exact_speed():
    """Linear model of A3: v*(eps) = v0 + s (eps - eps0), s > 0 the least slope. A halted
    machine gives eps = eps0 + t with t > 0, hence v* > v0: the rational start is off Sigma."""
    s, t, v0, e0 = unknown("s", above=0), unknown("t", above=0), unknown("v0"), unknown("e0")
    return show((v0 + s * ((e0 + t) - e0)) - v0 > 0)


@theorem
def non_halting_keeps_the_start_on_sigma():
    """If M never halts then t_M = 0, eps = eps0, and v*(eps0) = v0 exactly (definition of eps0)."""
    s, v0, e0 = unknown("s", above=0), unknown("v0"), unknown("e0")
    return show((v0 + s * (e0 - e0)) - v0 == 0)


@theorem
def class_c_axioms_and_eps0():
    """A1 (H16 with fixed constants on the window), A2 (v* computable uniformly), A3 (strictly
    increasing in eps) give a computable eps0 by trisection with v*(eps0) = v0 rational."""
    return sorry("axioms A1 to A3 of the .md; trisection on a strictly monotone computable function (plain bisection would need equality tests), textbook")


@theorem
def membership_is_pi_one_hard_over_c():
    """M never halts iff (d0, v0) on Sigma(U_M); the map M -> U_M is computable in the Type-2 sense."""
    return sorry("uniform computability of M -> t_M and halting Pi^0_1-completeness, textbook")


@theorem
def sound_theory_misses_a_nonhalting_machine():
    """For consistent r.e. T proving the equivalence, M_T (searches for a T-proof of 0=1) never halts,
    and T proves x0 on Sigma(U_{M_T}) only if T proves Con(T)."""
    return sorry("second incompleteness theorem, textbook; assumes T proves the reduction (hand join J3)")


@theorem
def the_real_three_body_field_lies_in_c():
    """Not claimed. Whether the Newtonian family satisfies A1 to A4 with a rational start on Sigma is Z_Q."""
    return sorry("open: Z_Q of p2-no-algebraic-certificate")


@main
def show_the_state():
    print("barrier holds over class C; the Newtonian field with rational data is not shown to be in C")
