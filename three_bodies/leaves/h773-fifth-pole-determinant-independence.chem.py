"""Fifth-pole determinant for order six (leaf h773, note 187 section 4).

Joins by reading (also listed in h773-fifth-pole-determinant-independence.md):
the form F6 = [A P+^2 + C P-^2]/R^5 with P+- = n(1-u^2) +- 2lu and R = 1+u^2;
that A, C are complex numbers not both zero; that every other function that can
occur at order six has pole order at most 3 at u = +-i; and the passage from
"not in the span" to Taylor data at u = 0 and to large primes. This file checks
only the real arithmetic. Write x = n^2-l^2 and y = 2nl. The coefficients of
(u-i)^-5 and (u+i)^-5 are 4(x+iy)A+4(x-iy)C and 4(x-iy)A+4(x+iy)C. Here A and
C are split as a1+i a2 and c1+i c2 with real parts. Complex numbers are not a
chemlean type, so the four real equations stand in for the two complex ones.
"""

from chemlean import *


@theorem
def determinant_is_eight_i_nl_times_n2_minus_l2():
    """With x=n^2-l^2, y=2nl: the imaginary part 4xy of (x+iy)^2-(x-iy)^2 is 8nl(n^2-l^2)."""
    n, l = unknown("n"), unknown("l")
    x = n**2 - l**2
    y = 2 * n * l
    # (x+iy)^2 - (x-iy)^2 = 4ixy, and (n+il)^2 = x+iy by n^2-l^2 + 2inl.
    return show(4 * x * y == 8 * n * l * (n**2 - l**2)) and show((x**2 - y**2) - (x**2 - y**2) == 0)


@theorem
def the_two_pole_coefficients_split_into_sum_and_difference():
    """Q(i)+Q(-i) = 2x(A+C) and Q(i)-Q(-i) = 2iy(A-C), in real and imaginary parts."""
    x, y, a1, a2, c1, c2 = (unknown(k) for k in ("x", "y", "a1", "a2", "c1", "c2"))
    # Q(i)  = (x+iy)(a1+i a2) + (x-iy)(c1+i c2)
    qi_re = x * a1 - y * a2 + x * c1 + y * c2
    qi_im = x * a2 + y * a1 + x * c2 - y * c1
    # Q(-i) = (x-iy)(a1+i a2) + (x+iy)(c1+i c2)
    qm_re = x * a1 + y * a2 + x * c1 - y * c2
    qm_im = x * a2 - y * a1 + x * c2 + y * c1
    return (
        show(qi_re + qm_re == 2 * x * (a1 + c1))
        and show(qi_im + qm_im == 2 * x * (a2 + c2))
        and show(qm_re - qi_re == 2 * y * (a2 - c2))
        and show(qi_im - qm_im == 2 * y * (a1 - c1))
    )


@theorem
def both_fifth_order_poles_vanish_only_if_A_and_C_vanish():
    """x != 0, y != 0 and Q(i) = Q(-i) = 0 give a1=a2=c1=c2=0."""
    x, y, a1, a2, c1, c2 = (unknown(k) for k in ("x", "y", "a1", "a2", "c1", "c2"))
    with given(
        x**2 > 0,
        y**2 > 0,
        x * a1 - y * a2 + x * c1 + y * c2 == 0,
        x * a2 + y * a1 + x * c2 - y * c1 == 0,
        x * a1 + y * a2 + x * c1 - y * c2 == 0,
        x * a2 - y * a1 + x * c2 + y * c1 == 0,
    ):
        # sums and differences of the four equations
        show(x * (a1 + c1) == 0)
        show(x * (a2 + c2) == 0)
        show(y * (a2 - c2) == 0)
        show(y * (a1 - c1) == 0)
        show(a1 + c1 == 0)
        show(a2 + c2 == 0)
        show(a2 - c2 == 0)
        show(a1 - c1 == 0)
        with given(a1 + c1 == 0, a1 - c1 == 0):
            show(a1 == 0)
            show(c1 == 0)
        with given(a2 + c2 == 0, a2 - c2 == 0):
            show(a2 == 0)
            show(c2 == 0)
        return True


@theorem
def quadratic_zero_is_at_i_only_if_discriminant_vanishes():
    """G(w)G(-w) = A^2(1-s)^2 - 4J^2 s with s = w^2; at s = -1 it is 4(A^2+J^2)."""
    A, J, s = unknown("A"), unknown("J"), unknown("s")
    with given(s == -1):
        return show(A**2 * (1 - s) ** 2 - 4 * J**2 * s == 4 * (A**2 + J**2))


# FEATURE RETRY (chemlean ba63d6b4; vectors, integers, series, explicit finite sets): the sorry
# below still cannot be written as a chemlean claim. Vectors and `det` state the real 4 by 4
# determinant of the two-pole conditions and prove it is 16*x^2*y^2, positive when x^2, y^2 > 0,
# for every x, y; that is Claim D over the real family and it is not the span step. The span step
# needs rational functions, pole orders at i, a basis of symbolic length r, a Taylor matrix of size
# r+1 (det stops at 6 by 6 and a matrix size cannot be an unknown), and reduction modulo primes.
# `integer` gives no whole arithmetic in the prover; `power_series_tail` bounds a tail but gives no
# exact Taylor coefficients and cannot be used by `show`; `least`/`greatest` take one written-out
# list of fixed length. Nothing here removes the sorry. See
# h773-fifth-pole-determinant-independence.ba63d6b4-retry.md for the probes and exact outputs.
@theorem
def taylor_functionals_separate_span_from_F6():
    """From F6 outside a finite-dimensional span to a finite Taylor family, and mod p."""
    return sorry(
        "F6 is not in the span S; so for N large the Taylor map to degree N is injective on "
        "S + F6, a nonzero (r+1)-minor exists, and it stays nonzero modulo all but finitely "
        "many primes; chemlean has no rational-function or reduction-mod-p step"
    )
