"""Real-component checks for the complex shape products in note 119.

Read notes 117 and 118. The identification of the shape products with the
geometric quantities and the conjugation arguments are hand joins; this file
checks only the complex arithmetic. No outside sources are used.
"""

from chemlean import *


def _conjugate(value):
    """Return the real-component pair for a complex conjugate."""
    return value[0], -value[1]


def _multiply(left, right):
    """Multiply two complex numbers represented by real-component pairs."""
    return (
        left[0] * right[0] - left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
    )


@theorem
def the_real_and_imaginary_parts_recover_the_product_of_norms():
    """Expand A*conj(F) and square its real and imaginary components."""
    ar, ai, fr, fi = (unknown(name) for name in ("Ar", "Ai", "Fr", "Fi"))
    product = _multiply((ar, ai), _conjugate((fr, fi)))
    return show(product[0] ** 2 + product[1] ** 2 == (ar**2 + ai**2) * (fr**2 + fi**2))


@theorem
def the_two_conjugate_products_are_equal():
    """Check (F*conj(A))*(C*conj(B)) by real and imaginary parts."""
    ar, ai, br, bi, cr, ci, fr, fi = (
        unknown(name) for name in ("Ar", "Ai", "Br", "Bi", "Cr", "Ci", "Fr", "Fi")
    )
    A, B, C, F = (ar, ai), (br, bi), (cr, ci), (fr, fi)
    left = _multiply(_multiply(F, _conjugate(A)), _multiply(C, _conjugate(B)))
    right = _multiply(_multiply(F, _conjugate(B)), _multiply(C, _conjugate(A)))
    return show(left[0] == right[0]) and show(left[1] == right[1])


@theorem
def the_difference_product_has_the_componentwise_difference():
    """Distribute (F-F0)*conj(A) over its two real-component products."""
    ar, ai, fr, fi, f0r, f0i = (unknown(name) for name in ("Ar", "Ai", "Fr", "Fi", "F0r", "F0i"))
    difference_product = _multiply((fr - f0r, fi - f0i), _conjugate((ar, ai)))
    first = _multiply((fr, fi), _conjugate((ar, ai)))
    second = _multiply((f0r, f0i), _conjugate((ar, ai)))
    return show(difference_product[0] == first[0] - second[0]) and show(
        difference_product[1] == first[1] - second[1]
    )
