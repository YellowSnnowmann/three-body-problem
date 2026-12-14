"""Lemma m2-turn-margin-formula: the margin at a turn is B_k / R up to named small terms.

Joined by reading (no program checks these):
- the energy of three bodies splits as E = E_pair + (1/2) f |Y'|^2 - G m_k m_i / d_i - G m_k m_j / d_j
  in the centre frame (Jacobi variables, note 41 section 1). This is `jacobi_split`, a sorry.
- at R' = 0 the far body's speed is h / R, so its motion is f h^2 / (2 R^2).
- the tide remainder bound (second-order Taylor of 1 / |x|, Hessian norm 2 / |x|^3). A sorry.
- the numbers below are the exact claims written in `m2-turn-margin-formula.md`, section 3.

What is shown here: from those, the margin steps are linear and exact in B / R.
"""

from chemlean import *

_joule = "kg m^2 s^-2"

w = unknown("B_k over R", _joule, above=0)  # the Kepler term of the far body at the turn
motion = unknown("f h^2 over 2 R^2", _joule)
tide = unknown("tide", _joule)
u = unknown("u_k equals E_pair minus E", _joule)


@theorem
def jacobi_split():
    """At a turn, u_k = B_k / R - f h^2 / (2 R^2) + tide, with tide the exact remainder.

    Exact algebra of the three-body energy in the centre frame. Not shown here.
    """
    return sorry("the energy of three bodies in Jacobi variables, and R' = 0 gives |Y'| = h / R")


@theorem
def tide_is_small():
    """|tide| <= G m_k n r^2 / (R - max(alpha, beta) r)^3, n = m_i m_j / (m_i + m_j).

    The first-order terms cancel because beta alpha - alpha beta = 0. The remainder uses that the
    Hessian of 1 / |x| has norm 2 / |x|^3. Not shown here.
    """
    return sorry("Taylor remainder of 1 / |x| along the pair segment, Hessian norm 2 / |x|^3")


@theorem
def with_the_stated_hypotheses_u_is_between_two_multiples_of_the_kepler_term():
    """Given R >= 8 r and R >= 2 h^2 / (G M): 0.74 w <= u <= 1.01 w, with w = B_k / R.

    The numbers: motion <= w / 4 (that is `a_far_body_has_little_motion_at_a_turn` of
    `leaves_a_and_c`), motion >= 0, and |tide| <= (2 / 343) w <= w / 100 (hand, md section 3).
    """
    with given(
        u == w - motion + tide,
        motion <= w / 4,
        motion >= 0 * motion,
        tide <= w / 100,
        tide >= -w / 100,
    ):
        return show(u >= 74 * w / 100) and show(u <= 101 * w / 100)


@theorem
def the_sandwich_fixes_the_size_to_a_factor():
    """u <= 101 w / 100 and u >= e give e <= 101 w / 100, so R <= 101 B_k / (100 e)."""
    e = unknown("e", _joule, above=0)
    with given(u <= 101 * w / 100, u >= e):
        return show(e <= 101 * w / 100)


@theorem
def a_size_bound_gives_the_margin():
    """u >= 74 w / 100 and 74 w / 100 >= e give u >= e, that is R <= 74 B_k / (100 e) gives u >= e."""
    e = unknown("e", _joule, above=0)
    with given(u >= 74 * w / 100, 74 * w / 100 >= e):
        return show(u >= e)


@theorem
def size_form_of_the_margin():
    """With w R = B_k: e R <= 74 B_k / 100 gives 74 w / 100 >= e (divide by R > 0)."""
    e = unknown("e", _joule, above=0)
    far = unknown("R", "m", above=0)
    big = unknown("B_k", "kg m^3 s^-2", above=0)
    with given(w * far == big, e * far <= 74 * big / 100):
        return show(74 * w / 100 >= e, using=[74 * w * far / 100 >= e * far])
