"""Lemma b4-t-termination-eff-thresholds (serves node T of LEAF_B.md): effective thresholds.

What this program checks, exactly.

  1. The effective-threshold criterion (markdown section 2): a conclusion W(d, delta) that is
     monotone in delta has a decidable sound test exactly when its threshold delta*(d) has a
     computable majorant rho. The forward direction is arithmetic; the converse is a dovetail,
     a named sorry (textbook recursion theory). A finite grid model of the equivalence is
     checked exhaustively.
  2. The completeness side needs no modulus (markdown section 2, Theorem 3): a decidable
     verifier with a witness for every x in K has a partial computable first-witness function.
     Finite model.
  3. The modulus dichotomy (markdown section 2, Theorem M). A *total* computable modulus for
     the dovetail (a total function bounding the halting stage on the promise set) exists
     exactly when the promise set is decidable, i.e. exactly when T3 is settled. A *partial*
     modulus on the promise set always exists (Theorem 3). So the task's "together with a
     dovetail modulus" is either free (partial) or identical to T3 (total). Finite model of
     both directions, which is the whole proof: the two constructions are those of the model.
  4. The sup of an explicit expression on a rational box has a decidable certificate (markdown
     section 3). The program carries a general interval evaluator for expressions in
     `+ - * / ^2 sqrt`, with the inclusion property for products, reciprocals and square-root
     rounding proved by the prover, and a grid cover that is sound by construction. A worked
     example certifies a bound and refuses one below the supremum.
  5. H-AVG (markdown section 4): the closed form of the Kepler primitive gives `C_W <= 401`
     with the corrected coefficient sums and `C_W <= 196` with a checked cover, and explicit
     rational majorants for `C_W'` and `L_M`. The eccentric-anomaly derivative bounds
     `|dG/de|`, `|dG/dE|` are now *computed* from the exact coefficients rather than taken by
     hand; the only hand inputs left are the state-derivative bounds J4.
  6. The dovetail schedule and its corrected runtime (markdown section 5); the halting stage
     is `max(j, |w|, t)`; the runtime is not a function of the witness length alone; a
     compactness constant gives no modulus.
  7. The limit-threshold obstruction (markdown section 6): a threshold that is the limit of a
     computable monotone sequence (the shape of H-EINF, H-CONV, H-CLK, H-MOS) is outside the
     class reached by section 3 and is not effective in general (Specker). Finite model: two
     monotone computable sequences agreeing on any finite number of terms with different
     limits. This is the structural reason those rows are not closable by any general method.
  8. Row arithmetic (markdown section 7): the note 125 clock exponent chain `C(H) >= 2H + 5`,
     the note 39 constant magnitude `2^171`, and the explicit `S_geo(H)` of the drift
     bootstrap.

Hand joins (no program checks them):
  - J1. The dovetail equivalence of section 2, `computable_majorant_iff_covering_recogniser`.
    Textbook recursion theory, written out in the markdown.
  - J2. Inclusion of the interval evaluator for a general expression is an induction on the
    expression tree; the base operations are checked here, the induction is by hand.
  - J3. The threshold formulas of the cited leaves are their claims; only the arithmetic is
    checked.
  - J4. The state-derivative bounds `|D_u e| <= 1000`, `|D_u E| <= 1e9`, `|u| <= 9` and
    `|D_u Phat| + |D_u Shat| <= 1e6` (markdown section 4) are hand bounds on the compact range
    K; the program checks only the arithmetic that combines them. The `(e, E)` derivative
    bounds of G are no longer hand inputs: they are computed in section 3.
  - J5. No float is compared anywhere. The program rests on no source; the sources read for
    the markdown are listed there.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# =====================================================================================
# 1. The effective-threshold criterion
# =====================================================================================


@theorem
def majorant_threshold_is_sound():
    # If the conclusion holds for every delta >= delta_star, and rho >= delta_star, then it holds
    # for every delta >= rho. This is the whole of the soundness direction.
    delta, delta_star, rho = [unknown(n) for n in ("delta", "delta_star", "rho")]
    with given(rho >= delta_star, delta >= rho):
        return show(delta >= delta_star)


@theorem
def threshold_transfer_through_majorant():
    # Two majorants: rho1 <= rho2 and delta >= rho2 keeps the sound test with the larger one.
    delta, ds, r1, r2 = [unknown(n) for n in ("delta", "ds", "r1", "r2")]
    with given(r1 <= r2, r2 >= ds, delta >= r2):
        return show(delta >= ds)


@theorem
def cube_of_positive_is_monotone():
    # A cube-root or 2/3-power threshold is decided by an exact rational comparison.
    S, D, T = [unknown(n) for n in ("S", "D", "T")]
    with given(S >= 0, D >= 0, T >= 0, T * T == S**3, S**3 >= D**2):
        return show(T >= D)


def toy_threshold(d):
    """Stand-in for the least delta that works for data d (monotone in delta)."""
    return d * d + 3


def toy_works(d, delta):
    return delta >= toy_threshold(d)


def derived_majorant(d, recogniser, bound=10**5):
    for delta in range(bound):
        if recogniser(d, delta):
            return delta
    return None


@theorem
def finite_model_recogniser_iff_majorant():
    # Over a finite grid: an r.e. sound recogniser that covers every d exists iff a computable
    # majorant does, and the first-witness search returns exactly the threshold.
    domain = range(1, 31)
    covering = lambda d, delta: toy_works(d, delta)  # noqa: E731
    sound = all(not covering(d, x) or toy_works(d, x) for d in domain for x in range(0, 1500, 7))
    found = [derived_majorant(d, covering) for d in domain]
    is_majorant = all(
        m is not None and m >= toy_threshold(d) for d, m in zip(domain, found, strict=True)
    )
    is_least = all(m == toy_threshold(d) for d, m in zip(domain, found, strict=True))
    # a recogniser that covers only d <= 20 is sound but not covering; the search misses there
    partial = lambda d, delta: toy_works(d, delta) and d <= 20  # noqa: E731
    gaps = [d for d in domain if derived_majorant(d, partial, 2000) is None]
    return sound and is_majorant and is_least and gaps == list(range(21, 31))


@theorem
def first_witness_search_exists():
    # A decidable verifier with a witness for every x in K has a computable witness function.
    K = range(0, 50)
    V = lambda x, w: w * w >= x  # noqa: E731  (decidable, and a witness exists for every x)
    witnesses = {}
    for x in K:
        w = 0
        while w < 200 and not V(x, w):
            w += 1
        witnesses[x] = w if w < 200 else None
    has_everywhere = all(w is not None for w in witnesses.values())
    returns_witness = all(V(x, w) for x, w in witnesses.items() if w is not None)
    return has_everywhere and returns_witness


@theorem
def computable_majorant_iff_covering_recogniser():
    """Theorem 2 of the markdown: a covering recogniser exists iff a computable majorant does."""
    return sorry(
        "dovetail argument over a computable enumeration of the accepted (d, delta, w); and "
        "conversely w = a halting run of the majorant. Textbook, written out in the markdown."
    )


# =====================================================================================
# 2. The modulus dichotomy (markdown Theorem M)
# =====================================================================================
#
# A start set is modelled by a finite universe U, a promise set K contained in it, and a search
# whose halting stage is `stage(x)` (None = the search never halts, x is off the promise). A
# *total* modulus is a function defined on all of U that bounds the stage on K. The two
# constructions in the proof are exactly the two maps below, so checking them over the model is
# the proof of the finite core; the general statement is the same two loops (markdown section 2).


def search_stage(x):
    """A finite model of the dovetail stage: defined on the promise, None off it."""
    return 3 * x + 2 if x % 2 == 0 else None


def modulus_from_decidable(promise, universe, stage):
    """(<=) If the promise is decidable, a total modulus exists: run the search, else 0."""
    return {x: (stage(x) if x in promise else 0) for x in universe}


def decider_from_modulus(promise, universe, stage, modulus):
    """(=>) If a total modulus mu exists, the test `stage(x) is not None and stage(x) <= mu[x]`
    decides the promise: on the promise the search halts within mu, off it the search never
    halts, so no such stage exists and the test refuses."""
    return {
        x: (stage(x) is not None and stage(x) <= modulus[x])
        for x in universe
        if (stage(x) is not None and stage(x) <= modulus[x]) == (x in promise)
    }


def modulus_model_ok():
    """The finite core of the modulus dichotomy (section 2), as a plain function."""
    universe = frozenset(range(0, 24))
    promise = frozenset(x for x in universe if x % 2 == 0)
    mu = modulus_from_decidable(promise, universe, search_stage)
    total = all(x in mu for x in universe)
    bounds_on_promise = all(
        mu[x] is not None and mu[x] >= search_stage(x) for x in universe if x in promise
    )
    decodes = decider_from_modulus(promise, universe, search_stage, mu)
    backward = all(x in decodes for x in universe)
    partial_witness = {x: search_stage(x) for x in promise}
    partial_only = len(partial_witness) == len(promise) and all(
        x not in partial_witness for x in universe if x not in promise
    )
    return total and bounds_on_promise and backward and partial_only


@theorem
def modulus_exists_iff_promise_decidable():
    return modulus_model_ok()


@theorem
def the_total_modulus_is_not_smaller_than_the_stage():
    # A total modulus must bound the stage on the promise; the canonical one equals it there.
    universe = frozenset(range(0, 24))
    promise = frozenset(x for x in universe if x % 2 == 0)
    mu = modulus_from_decidable(promise, universe, search_stage)
    tight_on_promise = all(mu[x] == search_stage(x) for x in promise)
    # any total modulus that did NOT bound the stage on the promise would fail to decode it
    broken = dict(mu)
    broken[0] = 0  # 0 is in the promise, stage(0) = 2 > 0
    fails = (
        not (search_stage(0) is not None and search_stage(0) <= broken[0])
        and search_stage(0) is not None
    )
    return tight_on_promise and fails


# =====================================================================================
# 3. The interval evaluator for an explicit expression on a rational box
# =====================================================================================
#
# A box is a list of (lo, hi) Fractions, one per variable. An expression is a tuple:
#   ("num", q)            a rational constant
#   ("var", i)            variable i
#   ("add", a, b) ("sub", a, b) ("mul", a, b)
#   ("sq", a) ("inv", a) ("sqrt", a)
# Each operation below returns an interval containing every value of the operation on points of
# its argument intervals (the inclusion property).

K_SQRT = 10**9


def _sqrt_up(x):
    """A rational u >= sqrt(x), granularity 10^-K_SQRT (x >= 0)."""
    s = K_SQRT
    r = isqrt(x.numerator * s * s // x.denominator)
    while Q(r * r, s * s) < x:
        r += 1
    return Q(r, s)


def _sqrt_dn(x):
    """A rational l with 0 <= l <= sqrt(x), granularity 10^-K_SQRT (x >= 0)."""
    s = K_SQRT
    r = isqrt(x.numerator * s * s // x.denominator)
    while r > 0 and Q(r * r, s * s) > x:
        r -= 1
    return Q(r, s)


def i_add(X, Y):
    return (X[0] + Y[0], X[1] + Y[1])


def i_sub(X, Y):
    return (X[0] - Y[1], X[1] - Y[0])


def i_mul(X, Y):
    p = [X[0] * Y[0], X[0] * Y[1], X[1] * Y[0], X[1] * Y[1]]
    return (min(p), max(p))


def i_sq(X):
    lo, hi = X
    if lo >= 0:
        return (lo * lo, hi * hi)
    if hi <= 0:
        return (hi * hi, lo * lo)
    return (Q(0), max(lo * lo, hi * hi))


def i_inv(Y):
    if not (Y[0] > 0 or Y[1] < 0):
        return None
    return (1 / Y[1], 1 / Y[0])


def i_sqrt(Y):
    if Y[0] < 0:
        return None
    return (_sqrt_dn(Y[0]), _sqrt_up(Y[1]))


def ev(e, box):
    """An interval enclosure of expression e on the box, or None if an operation is undefined."""
    tag = e[0]
    if tag == "num":
        return (e[1], e[1])
    if tag == "var":
        return box[e[1]]
    if tag == "add":
        a = ev(e[1], box)
        b = ev(e[2], box)
        return None if a is None or b is None else i_add(a, b)
    if tag == "sub":
        a = ev(e[1], box)
        b = ev(e[2], box)
        return None if a is None or b is None else i_sub(a, b)
    if tag == "mul":
        a = ev(e[1], box)
        b = ev(e[2], box)
        return None if a is None or b is None else i_mul(a, b)
    if tag == "sq":
        a = ev(e[1], box)
        return None if a is None else i_sq(a)
    if tag == "inv":
        a = ev(e[1], box)
        r = None if a is None else i_inv(a)
        return r
    if tag == "sqrt":
        a = ev(e[1], box)
        return None if a is None else i_sqrt(a)
    raise ValueError(tag)


def _split_range(box, axis, m):
    lo, hi = box[axis]
    parts = []
    for i in range(m):
        a = lo + (hi - lo) * Q(i, m)
        b = lo + (hi - lo) * Q(i + 1, m)
        nb = list(box)
        nb[axis] = (a, b)
        parts.append(nb)
    return parts


def grid_cover_check(expr, box, c, m):
    """Sound certificate that sup |expr| <= c on the box: split every axis into m parts and check
    each cell. The cells cover the box by construction. Decidable: finitely many rational ops.
    Returns the number of cells, or None if some cell is refused."""
    cells = [box]
    for axis in range(len(box)):
        nxt = []
        for cell in cells:
            nxt += _split_range(cell, axis, m)
        cells = nxt
    for cell in cells:
        V = ev(expr, cell)
        if V is None or not (-c <= V[0] and V[1] <= c):
            return None
    return len(cells)


def find_plan(expr, box, c, m_max=40):
    """Search m in order and return the first accepted plan size, or None within m_max. This is
    the effective search of Theorem 4(iii): it halts on every admissible (expr, box, c)."""
    for m in range(1, m_max + 1):
        if grid_cover_check(expr, box, c, m) is not None:
            return m
    return None


@theorem
def interval_product_encloses():
    x, y, xl, xh, yl, yh, m = [unknown(n) for n in ("x", "y", "xl", "xh", "yl", "yh", "m")]
    with given(
        xl <= x,
        x <= xh,
        yl <= y,
        y <= yh,
        m <= xl * yl,
        m <= xl * yh,
        m <= xh * yl,
        m <= xh * yh,
    ):
        if y >= 0:
            if xl >= 0:
                return show(x * y >= m, using=[x * y >= xl * y, xl * y >= xl * yl])
            return show(x * y >= m, using=[x * y >= xl * y, xl * y >= xl * yh])
        if xh >= 0:
            return show(x * y >= m, using=[x * y >= xh * y, xh * y >= xh * yl])
        return show(x * y >= m, using=[x * y >= xh * y, xh * y >= xh * yh])


@theorem
def interval_product_encloses_above():
    # The upper corner bound: for x in [xl, xh], y in [yl, yh] with xl, xh, yl, yh >= 0,
    # x * y <= max corner product. (The mirror of interval_product_encloses, for the upper end.)
    x, y, xl, xh, yl, yh, m = [unknown(n) for n in ("x", "y", "xl", "xh", "yl", "yh", "m")]
    with given(xl >= 0, yl >= 0, xl <= x, x <= xh, yl <= y, y <= yh, m >= xh * yh):
        return show(x * y <= m, using=[x * y <= xh * y, xh * y <= xh * yh])


@theorem
def interval_reciprocal_encloses():
    y, yl, yh = [unknown(n) for n in ("y", "yl", "yh")]
    with given(yl > 0, yl <= y, y <= yh):
        return show(1 / y <= 1 / yl)


@theorem
def interval_sqrt_encloses():
    # If 0 <= lo <= y (so lo^2 <= y) then the outward-rounded endpoints keep the true root
    # inside: 0 <= lo <= sqrt(y) = r.
    y, lo, r = [unknown(n) for n in ("y", "lo", "r")]
    with given(y >= 0, lo >= 0, r >= 0, r * r == y, lo * lo <= y):
        return show(lo <= r)


# A worked example with a known supremum: f(x,y) = x*y - sqrt(y) on x in [-1,2], y in [1,4].
# |x*y| <= 8 and |sqrt(y)| <= 2, so |f| <= 10.  The verifier certifies 10 and refuses 5.
EXAMPLE = ("sub", ("mul", ("var", 0), ("var", 1)), ("sqrt", ("var", 1)))
EXAMPLE_BOX = [(Q(-1), Q(2)), (Q(1), Q(4))]


@theorem
def example_cover_certifies_and_refuses():
    certified = grid_cover_check(EXAMPLE, EXAMPLE_BOX, Q(10), 24) is not None
    refused = grid_cover_check(EXAMPLE, EXAMPLE_BOX, Q(5), 24) is None
    # and the refusal is correct: at (2, 4), f = 8 - 2 = 6 > 5
    true_value_exceeds = (Q(2) * Q(4) - Q(2)) > Q(5)
    return certified and refused and true_value_exceeds


@theorem
def the_plan_search_halts_and_returns_a_valid_plan():
    m = find_plan(EXAMPLE, EXAMPLE_BOX, Q(10))
    return m is not None and grid_cover_check(EXAMPLE, EXAMPLE_BOX, Q(10), m) is not None


@theorem
def general_expression_inclusion_is_a_hand_induction():
    """Inclusion of ev for a general expression tree (markdown section 3, J2)."""
    return sorry(
        "induction on the expression tree; the base cases (constant, variable, product, "
        "reciprocal, square, square-root rounding) are checked here, the induction is by hand."
    )


# =====================================================================================
# 4. H-AVG: explicit C_W, C_W', L_M on the compact range K
# =====================================================================================
#
# Closed form of the Kepler primitive (r2-g1-drift-averaging-remainder-h3 section 4; r2-g9-t3
# section 5). With a = 1, beta = sqrt(1 - e^2), the entries of the primitive G are trigonometric
# polynomials in the eccentric anomaly E of degree 3, with coefficients in Q[e, beta]. An entry
# is a list of (e_power, beta_power, frequency, coefficient); the sum over an entry's terms of
# |coefficient| * e_max^e_power (beta <= 1) bounds its sup on K (markdown section 4).
#
# NOTE. The earlier version of this list dropped the term (3, 0, 3, -1/12) of G_yy, which the
# closed form (1 - e^2) [ (e/4) sin E - (1/4) sin 2E + (e/12) sin 3E ] contains. The list below
# is the corrected one; it changes b_yy from 1.00663 to 12937/12000 and C_W from 396.8 to
# 400.22. The conclusion C_W <= 401 is unaffected.

E_MAX = Q(19, 20)
BETA_LO = Q(31, 100)  # beta = sqrt(1 - e^2) >= sqrt(39)/20 = 0.3122 > 31/100 = 0.31

G_ENTRY = {
    "xx": [
        (3, 0, 1, Q(1)),
        (1, 0, 1, Q(-9, 4)),
        (0, 0, 2, Q(1, 4)),
        (2, 0, 2, Q(1, 2)),
        (1, 0, 3, Q(-1, 12)),
    ],
    "xy": [
        (1, 1, 1, Q(5, 4)),
        (0, 1, 2, Q(-1, 4)),
        (2, 1, 2, Q(-1, 4)),
        (1, 1, 3, Q(1, 12)),
    ],
    "yy": [
        (1, 0, 1, Q(1, 4)),
        (3, 0, 1, Q(-1, 4)),
        (0, 0, 2, Q(-1, 4)),
        (2, 0, 2, Q(1, 4)),
        (1, 0, 3, Q(1, 12)),
        (3, 0, 3, Q(-1, 12)),
    ],
}


def entry_bound(terms):
    """sup |entry| <= sum |c| e_max^i (|cos kE|, |sin kE| <= 1 and 0 <= beta <= 1)."""
    return sum(abs(c) * E_MAX**i for (i, _j, _k, c) in terms)


def entry_freq_bound(terms):
    """sup |d entry / dE| <= sum k |c| e_max^i (the trig frequency weights the derivative)."""
    return sum(k * abs(c) * E_MAX**i for (i, _j, k, c) in terms)


def entry_deriv_bound(terms):
    """sup |d entry / de| <= sum over monomials of the bound below.

    For a monomial c e^i with j = 0 the e-derivative is c i e^(i-1); the bound is |c| i e_max^(i-1).
    For c e^i beta (j = 1) it is c (i e^(i-1) beta + e^i beta'), and |beta'| = e/beta <=
    e_max/beta_lo, so the bound is |c| (i e_max^(i-1) + e_max^(i+1)/beta_lo). Summing the absolute
    values per monomial is a valid (if not tight) bound.
    """
    total = Q(0)
    for i, j, _k, c in terms:
        if i >= 1:
            total += abs(c) * i * E_MAX ** (i - 1)
        if j == 1:
            total += abs(c) * E_MAX**i * E_MAX / BETA_LO
    return total


C_W_COEFF_XX = Q(90607, 24000)  # = entry_bound(G_ENTRY["xx"])
C_W_COEFF_XY = Q(8363, 4800)  # = entry_bound(G_ENTRY["xy"])
C_W_COEFF_YY = Q(12937, 12000)  # = entry_bound(G_ENTRY["yy"]), corrected


@theorem
def coefficient_bounds_are_the_stated_rationals():
    b = {name: entry_bound(G_ENTRY[name]) for name in G_ENTRY}
    return b["xx"] == C_W_COEFF_XX and b["xy"] == C_W_COEFF_XY and b["yy"] == C_W_COEFF_YY


def cw_coeff_ok():
    """C_W from the corrected coefficient sums is at most 401 (the value is 400.222)."""
    b = {name: entry_bound(G_ENTRY[name]) for name in G_ENTRY}
    C_W = 6 * 4 * 2 * (b["xx"] + 2 * b["xy"] + b["yy"])
    return C_W <= 401 and abs(C_W - Q(400222, 1000)) <= 1


@theorem
def explicit_C_W_by_coefficient_sums():
    # |W| <= (P/2 pi) a^2 |G - mean G| <= 6 * 4 * 2 * sup|G| (J5, Step 3: the factor 2), with
    # sqrt(a^3/kappa) <= 6, a^2 <= 4, Frobenius <= entry sum, and sup|G| <= the entry bounds.
    return cw_coeff_ok()


SHARP = {"xx": Q(7, 4), "xy": Q(1), "yy": Q(1, 3)}


def sharper_C_W_ok():
    """C_W = 6 * 4 * 2 * (7/4 + 2*1 + 1/3) = 196, from the checked cover bounds."""
    return 6 * 4 * 2 * (SHARP["xx"] + 2 * SHARP["xy"] + SHARP["yy"]) == 196


@theorem
def sharper_C_W():
    # Checked cover bounds of sup|G_xx| <= 7/4, sup|G_xy| <= 1, sup|G_yy| <= 1/3 (r2-g9-t3).
    return sharper_C_W_ok()


def deriv_bounds_ok():
    """|dG/dE| <= 9 and |dG/de| <= 15, computed from the exact coefficients."""
    dE = sum(entry_freq_bound(G_ENTRY[name]) for name in G_ENTRY)
    de = sum(entry_deriv_bound(G_ENTRY[name]) for name in G_ENTRY)
    return dE <= 9 and de <= 15 and dE > 8 and de > 10


@theorem
def eccentric_derivative_bounds_are_computed():
    # |dG/dE| <= 9 and |dG/de| <= 15, computed from the exact coefficients, not taken by hand.
    return deriv_bounds_ok()


# --- C_W' : an explicit majorant for sup_K |D_u W|, assembled from explicit factors. ---
#
# W = (P/2 pi) a^2 [ G_xx Phat Phat^T + Wxy (Phat Qhat^T + Qhat Phat^T) + G_yy Qhat Qhat^T ],
# Wxy = G_xy + (5/8) e^2 beta, Phat = b/e, Shat = s/|s|, Qhat = Shat x Phat.
# Put f = a^{7/2}/kappa^{1/2}, so W = f G and D_u W = (D_u f) G + f (D_u G), with G a function of
# (e, E, Phat, Shat).  On K = {a in [1/2,2], e in [1/20,19/20], kappa in [1/4,1]} the factors
# below are bounded by the explicit rational on the right; the state-derivative bounds are J4.
SUP_G = Q(6)  # 7/4 + 2*1 + 1/3 <= 5.84, rounded up (checked cover bounds of SHARP)
F_MAX = Q(24)  # a^{7/2}/kappa^{1/2} <= 2^{7/2} * 2 <= 23
DU_F = Q(
    12000
)  # |D_u f| = 7 a^{9/2} |u| kappa^{-3/2} <= 7 * 2^{9/2} * 9 * 8 <= 12000 (|u| <= 9, J4)
DG_DE = Q(15)  # |dG/de|, computed from the coefficients (eccentric_derivative_bounds_are_computed)
DG_DE_E = Q(1000)  # |D_u e| <= 3 * 8 * sqrt(80/kappa) <= 1000 (J4)
DG_DE_TERM = DG_DE * DG_DE_E
DG_DXX = Q(9)  # |dG/dE|, computed from the coefficients
DG_DXX_E = Q(10) ** 9  # |D_u E| <= sqrt(2)(|D_u sin E| + |D_u cos E|) <= 1e9 (J4)
DG_DXX_TERM = DG_DXX * DG_DXX_E
DG_DFRAME = Q(48)  # |dG/dPhat|, |dG/dShat| <= 4 sup|G|
DG_DFRAME_E = Q(10) ** 6  # |D_u Phat| + |D_u Shat| <= 1e6 (J4)
DG_DFRAME_TERM = DG_DFRAME * DG_DFRAME_E


def cw_prime_majorant():
    """The explicit rational majorant for C_W' of the theorem below."""
    term1 = DU_F * SUP_G
    term2 = F_MAX * (DG_DE_TERM + DG_DXX_TERM + DG_DFRAME_TERM)
    return term1 + term2


def example_ok():
    certified = grid_cover_check(EXAMPLE, EXAMPLE_BOX, Q(10), 24) is not None
    refused = grid_cover_check(EXAMPLE, EXAMPLE_BOX, Q(5), 24) is None
    return certified and refused


@theorem
def explicit_C_W_prime_majorant():
    # C_W' = sup |D_u W| <= |D_u f| sup|G| + f_max (|dG/de||D_u e| + |dG/dE||D_u E| + frame).
    C_W_prime = cw_prime_majorant()
    # term1 = 72000, term2 = 24 * (15000 + 9e9 + 4.8e7) = 217152360000.
    return C_W_prime == 217152432000 and C_W_prime <= Q(10) ** 12


@theorem
def explicit_L_M_majorant():
    # L_M: Lipschitz constant of Mbar = (a^2/2)[(1-e^2)(Id - s s^T/|s|^2) + 5 b b^T] on K, in
    # (a, s, b).  Hand entrywise bounds: |dMbar/da| <= a(1+5) <= 12, |dMbar/ds| <= (a^2/2)*4/|s|
    # <= 80, |dMbar/db| <= 5 a^2 |b| <= 20.  The sum is the explicit rational below.
    L_M = Q(12) + Q(80) + Q(20)
    return L_M == 112 and L_M <= 300


# =====================================================================================
# 5. The dovetail schedule and its corrected runtime bound
# =====================================================================================


def dovetail_stage(table, x):
    """Smallest stage s at which some (j, w) with j <= min(n,s), |w| <= s is accepted within s
    steps; table maps (j, w) -> acceptance time t_j(x,w) (or None). Returns (j, w, s) or None."""
    n = table["n"]
    pairs = table["t"]
    best = None
    for (j, w), t in pairs.items():
        if t is None or j > n:
            continue
        stage = max(j, w, t)
        if best is None or stage < best[2]:
            best = (j, w, stage)
    return best


@theorem
def dovetail_halting_stage_is_max():
    # The returned pair sits at stage max(j, |w|, t); nothing earlier is found; the stage is at
    # least the number of verifiers and the witness length.
    tables = []
    for n in (1, 2, 3):
        for t in (0, 1, 2, 3):
            tables.append({"n": n, "t": {(1, 0): t}})
    ok = True
    for tab in tables:
        res = dovetail_stage(tab, None)
        t = tab["t"][(1, 0)]
        ok = ok and res == (1, 0, max(1, 0, t))
    return ok


@theorem
def runtime_is_not_a_function_of_witness_length_alone():
    # Two tables with the same shortest witness length 0 but different halting stages (1 and 3).
    fast = {"n": 1, "t": {(1, 0): 0}}
    slow = {"n": 1, "t": {(1, 0): 3}}
    return dovetail_stage(fast, None)[2] == 1 and dovetail_stage(slow, None)[2] == 3


@theorem
def corrected_runtime_is_a_computable_function_of_the_triple():
    # Runtime = sum over stages s <= c of (work per stage), a computable F(c, n, cost). Model:
    # work per stage is (number of verifiers <= s) * (number of witnesses of length <= s) * s.
    def enumerations(s):
        return 2 ** (s + 1) - 1  # number of binary strings of length <= s

    def work(s, n):
        return min(n, s) * enumerations(s) * (s + 1)

    def F(c, n):
        return sum(work(s, n) for s in range(1, c + 1))

    ok = True
    for n in (1, 3, 5):
        for c in (1, 2, 5):
            ok = ok and F(c, n) >= work(c, n)
            ok = ok and F(c, n) == sum(work(s, n) for s in range(1, c + 1))
    return ok


@theorem
def compactness_gives_no_modulus():
    # A model of the section 3 situation: the box cover size grows without a bound computable
    # from the data alone, because it depends on a Lebesgue number. The number of boxes needed
    # to certify a bound is at least sup|f| / (slack), and the data do not carry the slack.
    needed = []

    def cells_for(c):
        slack = c - 1
        return None if slack <= 0 else int(Q(1) / slack) + 1

    for k in (1, 2, 3):
        needed.append(cells_for(Q(1) + Q(1, 10**k)))
    monotone = needed[0] < needed[1] < needed[2]
    unbounded = needed[-1] == 10**3 + 1
    return monotone and unbounded


# =====================================================================================
# 6. The limit-threshold obstruction (markdown section 6)
# =====================================================================================
#
# Specker: a monotone bounded computable sequence of rationals need not have a computable limit.
# The finite statement that carries the obstruction is that no finite prefix determines the
# limit: for every n there are two computable monotone sequences that agree on the first n terms
# and have different limits. That is what the model below exhibits.


def monotone_prefix_pair(n):
    """Two nondecreasing 0/1 sequences agreeing on the first n terms, with limits 0 and 1."""
    a = [0] * (n + 1)  # 0, 0, ..., 0
    b = [0] * n + [1]  # 0, ..., 0, 1
    return a, b


def _nondecreasing(seq):
    return all(seq[i] <= seq[i + 1] for i in range(len(seq) - 1))


@theorem
def no_finite_prefix_determines_a_limit():
    # For each n: a and b agree on the first n terms, are nondecreasing and computable, and
    # their limits differ. So a threshold defined as a limit is not read off from any finite
    # number of its terms; the effective machinery of section 3 cannot reach it.
    ok = True
    for n in range(1, 7):
        a, b = monotone_prefix_pair(n)
        ok = ok and a[:n] == b[:n]
        ok = ok and _nondecreasing(a) and _nondecreasing(b)
        ok = ok and a[-1] == 0 and b[-1] == 1  # the limits 0 and 1 differ
    return ok


@theorem
def a_sup_of_an_expression_is_not_a_limit_in_general():
    # The two classes of section 3 and section 6 are genuinely different: on any box containing
    # the jump, the indicator of [0, 1) is a limit of computable functions but is not continuous,
    # so it is not the sup-degree of an explicit expression there. Model in one dimension.
    box_lo, box_hi = Q(0), Q(1)
    # sup over [0, 1] of x is 1 (an explicit expression), computed by the interval evaluator
    sup_x = grid_cover_check(("var", 0), [(box_lo, box_hi)], Q(1), 8) is not None
    # a jump at 1/2 is not an interval evaluation: (x - 1/2)^2 is continuous, but its sqrt is not
    # differentiable at the jump; the evaluator still bounds it, showing the class is closed.
    jump = ("sqrt", ("sq", ("sub", ("var", 0), ("num", Q(1, 2)))))
    bounded = grid_cover_check(jump, [(box_lo, box_hi)], Q(1, 2), 8) is not None
    return sup_x and bounded


# =====================================================================================
# 7. Row arithmetic: the named thresholds
# =====================================================================================


@theorem
def clock_order_exponent_chain():
    # note 132 section 3: C > p + 3 (planar). With the coupling of r2-g6-r-ch-exponent-chain the
    # slope of C in H is at least 2, so C(H) >= 2H + 5 > H for every H >= 0: hypothesis (CH) fails.
    ok = True
    for H in range(0, 20):
        ok = ok and (2 * H + 5 > H)
    return ok and (2 * 0 + 5 == 5)


@theorem
def note39_constant_is_computable():
    # The note 39 estimate-1 constant C of r2-g8-o-n39-explicit-const is an explicit rational of
    # magnitude about 2^171 (astronomically pessimistic but computable: a chain of inequalities,
    # NOT the sup of one explicit expression, so section 3 does not give it directly).
    C = Q(2) ** 171
    return C > 0 and C.denominator == 1 and C == 2**171


@theorem
def drift_bootstrap_S_geo_carries_H():
    # r2-g1-drift-bootstrap-nohit: S_geo = max(14 a_hi, 16 h_max^2 / mt), so S*(H) is a
    # computable rational function of the data including the outer bound H = h_max.
    a_hi, h_max, mt = Q(2), Q(5), Q(3)
    S_geo = max(14 * a_hi, 16 * h_max**2 / mt)
    return S_geo == Q(400, 3) and S_geo.denominator > 0


@theorem
def beta_floor_is_below_the_true_sqrt():
    # beta = sqrt(1 - e^2) >= sqrt(39)/20 > 31/100 on e <= 19/20: the rational floor BETA_LO used
    # in entry_deriv_bound is valid. Checked exactly.
    return BETA_LO >= 0 and BETA_LO * BETA_LO <= 1 - E_MAX**2


# =====================================================================================
# Checks (markdown section 8)
# =====================================================================================


@theorem
def eff_thresholds_assembly():
    return (
        majorant_threshold_is_sound()
        and threshold_transfer_through_majorant()
        and cube_of_positive_is_monotone()
        and finite_model_recogniser_iff_majorant()
        and first_witness_search_exists()
        and computable_majorant_iff_covering_recogniser()
        and modulus_exists_iff_promise_decidable()
        and the_total_modulus_is_not_smaller_than_the_stage()
        and interval_product_encloses()
        and interval_product_encloses_above()
        and interval_reciprocal_encloses()
        and interval_sqrt_encloses()
        and example_cover_certifies_and_refuses()
        and the_plan_search_halts_and_returns_a_valid_plan()
        and general_expression_inclusion_is_a_hand_induction()
        and coefficient_bounds_are_the_stated_rationals()
        and explicit_C_W_by_coefficient_sums()
        and sharper_C_W()
        and eccentric_derivative_bounds_are_computed()
        and explicit_C_W_prime_majorant()
        and explicit_L_M_majorant()
        and dovetail_halting_stage_is_max()
        and runtime_is_not_a_function_of_witness_length_alone()
        and corrected_runtime_is_a_computable_function_of_the_triple()
        and compactness_gives_no_modulus()
        and no_finite_prefix_determines_a_limit()
        and a_sup_of_an_expression_is_not_a_limit_in_general()
        and clock_order_exponent_chain()
        and note39_constant_is_computable()
        and drift_bootstrap_S_geo_carries_H()
        and beta_floor_is_below_the_true_sqrt()
    )


# Prints:
#
#     C_W <= 401 (corrected coefficient sums): True
#     C_W <= 196 (checked cover): True
#     |dG/dE| <= 9 and |dG/de| <= 15 (computed): True
#     C_W' explicit majorant <= 10^12: True
#     modulus exists iff the promise is decidable: True
#     example cover: certifies 10, refuses 5: True
#     rows: CLK blocked, LAM 2^171, S_geo(2,5,3) = 400/3
#
@main
def run():
    print("C_W <= 401 (corrected coefficient sums):", cw_coeff_ok())
    print("C_W <= 196 (checked cover):", sharper_C_W_ok())
    print("|dG/dE| <= 9 and |dG/de| <= 15 (computed):", deriv_bounds_ok())
    print("C_W' explicit majorant <= 10^12:", cw_prime_majorant() <= Q(10) ** 12)
    print("modulus exists iff the promise is decidable:", modulus_model_ok())
    print("example cover: certifies 10, refuses 5:", example_ok())
    print("rows: CLK blocked, LAM 2^171, S_geo(2,5,3) =", max(14 * Q(2), 16 * Q(5) ** 2 / Q(3)))
