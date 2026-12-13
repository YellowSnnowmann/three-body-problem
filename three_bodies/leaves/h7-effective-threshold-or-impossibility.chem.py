"""Exponent bookkeeping for the thresholds of H7 (leaf h7-effective-threshold-or-impossibility).

Joins by reading (also listed in the markdown file of the same name): that the order-j term
of the clock or physical series has size s^j with s = S^(-1/2), and height at least (j/2) log S;
that J_j has total degree at most gamma*(j+1) in the lifted coordinates; that each lifted
coordinate has height at most c_h log S + c_h' (note 125 section 1, note 126 section 4);
that the descent of note 125 section 6 can be run on any irreducible Q-variety A in place of
the minimal variety A0 of the sequence (the new step, by hand, section 4 of the markdown);
the no-algebraic-arc claims of notes 124, 126, 129, 130, 181 (not read in full, quoted).
This file checks only the exponent arithmetic. Liouville: for algebraic a != 0 of degree
at most D, |a| >= exp(-D h(a)). Write L = log(1/s), so log S = 2L.
"""

from chemlean import *


@theorem
def liouville_alone_misses_the_truncation_exponent():
    """The term s^K alone has height (K/2) log S = K L, so Liouville gives exp(-D K L) at best.
    The truncation error is s^(K-2) = exp(-(K-2) L). With D >= 1 the first is smaller."""
    K, D = unknown("K"), unknown("D")
    with given(K >= 3, D >= 1):
        show(D * K >= K)
        show(K > K - 2)
        return show(D * K > K - 2)


@theorem
def liouville_exponent_per_order_is_at_least_the_series_exponent():
    """Per order: the Liouville exponent D*(1/2 + gamma*cH) in units of log S, against the
    series exponent 1/2 in the same units. Any gamma*cH >= 0 and D >= 1 give no room."""
    D, g, c = unknown("D"), unknown("gamma"), unknown("cH")
    with given(D >= 1, g >= 0, c >= 0):
        show(D * g * c >= 0)
        return show(D * (1 / 2) + D * g * c >= 1 / 2)


@theorem
def the_descent_polynomial_beats_liouville_by_one_order_per_degree():
    """With k = (C+1) l + 1 the error s^k is smaller than the Liouville bound s^(C l) by l+1 orders."""
    C, l = unknown("C"), unknown("l")
    k = (C + 1) * l + 1
    with given(l >= 1, C >= 0):
        show(k - C * l == l + 1)
        return show(k > C * l)


@theorem
def exponent_C_is_linear_in_the_height_exponent_B():
    """C = c0 B + c1 with c0 = 2 D c_h >= 0: C and the order k = (C+1) l + 1 increase with B."""
    c0, c1, B1, B2, l = (unknown(x) for x in ("c0", "c1", "B1", "B2", "l"))
    with given(c0 > 0, l >= 1, B2 > B1):
        k1 = (c0 * B1 + c1 + 1) * l + 1
        k2 = (c0 * B2 + c1 + 1) * l + 1
        show(k2 - k1 == c0 * (B2 - B1) * l)
        return show(k2 > k1)


@theorem
def dimension_three_count_closes_above_a_threshold_linear_in_the_ratio():
    """Dimension d = 3. Monomials mod I(A): at least a l^3. Conditions: k remainders each of
    dimension at most r (l + C1 k), with k <= (C+2) l. If l > b/a, with
    b = r (C+2)(1 + C1 (C+2)), the monomials outnumber the conditions."""
    a, l, r, C, C1 = (unknown(x) for x in ("a", "l", "r", "C", "C1"))
    with given(a > 0, l >= 1, r > 0, C >= 0, C1 >= 0):
        b = r * (C + 2) * (1 + C1 * (C + 2))
        with given(a * l > b):
            show(a * l * l * l > b * l * l)
            show(b * l * l >= r * ((C + 2) * l) * (l + C1 * (C + 2) * l))
            return show(a * l * l * l > r * ((C + 2) * l) * (l + C1 * (C + 2) * l))


@theorem
def threshold_in_b_is_quadratic_in_C_when_dimension_is_three():
    """b(C) = r (C+2)(1 + C1 (C+2)) has degree 2 in C, and C is linear in B: l0 ~ B^2, k ~ B^3."""
    r, C, C1 = unknown("r"), unknown("C"), unknown("C1")
    with given(r > 0, C >= 0, C1 > 0):
        b = r * (C + 2) * (1 + C1 * (C + 2))
        return show(b >= r * C1 * C * C)


@theorem
def bezout_lowers_dimension_and_multiplies_degree():
    """One step of the induction: A of degree delta meets V(P), P of degree l not in I(A), in
    components of dimension at most d-1 with total degree at most delta*l (Bezout)."""
    return sorry(
        "Bezout for the intersection of an irreducible variety with a hypersurface not containing "
        "it; textbook, not in chemlean"
    )


@theorem
def descent_runs_on_every_irreducible_subvariety():
    """The argument of note 125 sections 2 to 6, with the minimal set A0 replaced by any
    irreducible Q-variety A inside the adjoined variety. NEW, by hand."""
    return sorry(
        "sections 3 to 5 of note 125 use only that A is irreducible, defined over Q, and that no "
        "algebraic arc of A has F = 0 (notes 124, 126, 129, 130, 181); section 6 uses minimality "
        "only to say a nonzero P vanishes at finitely many sequence points, which the tree "
        "replaces by 'P(x) = 0 for s below an explicit s_A, so x lies in a component of A and V(P)'"
    )


@theorem
def no_algebraic_arc_of_the_series_with_all_orders_vanishing():
    """Notes 124, 126, 129, 130, 181, as in notes 186 sections 3 and 4."""
    return sorry(
        "formal series F has no algebraic arc on which it vanishes to all orders, under the "
        "stated nonvanishing conditions; hand proofs, quoted here, not read in full"
    )


@theorem
def dynamical_constants_are_explicit():
    """What the arithmetic tree needs from the dynamics: |series_<k(x)| <= E_k s^k for k <= K."""
    return sorry(
        "explicit E_k, explicit exponential cutoff in note 185 section 3, explicit M and "
        "invariant-circle thresholds in notes 184, 185 section 5; notes give none; this is "
        "statement D1 to D3 of the markdown"
    )
