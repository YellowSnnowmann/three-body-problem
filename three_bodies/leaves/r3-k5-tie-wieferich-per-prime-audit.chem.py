"""Per-prime audit of the radial scalar in note 187 (leaf r3-k5-tie-wieferich-per-prime-audit).

Claim. The contradiction of note 187 at a selected prime p uses the radial scalar only through
the dichotomy (a) present at difference exactly 5, (b) absent below p/l. It never uses
"nonzero at all large p". So it needs one usable selected prime per arc, and no fact about
Wieferich primes.

Joins by reading, not checked here (all listed in the markdown):
  J1  The radial scalar series mod p has the shape kappa_p * psi_p(t^p) (this is (star) of leaf
      r2-g6b-cplus-minus-nonzero-A-a-B1, i.e. join 4 there; a sorry below).
  J2  The order table: A_a first at 4 + a*delta, B_a at 5 + a*delta, the radial term at 5
      (note 130 s.1, s.3; note 129 s.3).
  J3  The finite derivative list has full column rank on every subset of functions of the pole
      table, with entries algebraic numbers of the arc (note 187 s.3; note 130 s.3).
  J4  The arc does not depend on the selected prime p (quantifier order, see the markdown).
  J5  Infinitely many selected primes (Dirichlet / Chebotarev; textbook; a sorry below).
Integer checks over windows of primes are exact computations, not proofs for every prime.
"""

from itertools import combinations
from math import comb, isqrt

from chemlean import *

# ------------------------------------------------------------ 1. the sparse radial series


@theorem
def no_multiple_of_p_strictly_between_zero_and_p():
    """If k = p m with m an integer, then k in (0, p) is impossible: m <= 0 gives k <= 0,
    m >= 1 gives k >= p. This is why a series in t^p has no term below t^p except the constant."""
    p, m = unknown("p"), unknown("m")
    with given(p >= 2, m >= 1):
        show(p * m >= p * 1)
        return show(p * m >= p)


@theorem
def multiple_of_p_nonpositive_when_m_nonpositive():
    """m <= 0 and p >= 2 give p m <= 0, so p m is not in (0, p)."""
    p, m = unknown("p"), unknown("m")
    with given(p >= 2, m <= 0):
        show(p * m <= 0)
        return show(p * m <= 0)


@theorem
def radial_dichotomy_orders():
    """A radial term of the shape kappa psi(t^p) has its first term at t^0 (difference 5)
    or at t^(p m), m >= 1 (difference 5 + p m / l). With p > l the second is above 6 whenever
    5 + p/l > 6, i.e. p > l. So no radial term first appears in (5, 6]."""
    p, l = unknown("p"), unknown("l")
    with given(l > 0, p > l):
        show(p / l > 1)
        return show(5 + p / l > 6)


@theorem
def radial_scalar_has_frobenius_shape():
    """J1: kappa_p psi_p(t^p) with kappa_p = -i c (M_p/p), psi_p = e_1 reduced."""
    return sorry(
        "J1 = join 4 of leaf r2-g6b-cplus-minus-nonzero-A-a-B1: formula (3) of note 129 with "
        "the signed-time convention of note 187 s.2, then h^p = h(t^p) over F_p. Statement read, "
        "derivation quoted. Only the SHAPE kappa psi(t^p) is used here, not the value of kappa"
    )


# --------------------------------------------- 2. the first order, with and without the radial term


@theorem
def with_radial_present_the_first_order_is_at_most_five():
    """Case (a): radial scalar nonzero at difference 5. If rho is the first difference with a
    nonzero scalar, rho <= 5. So rho in (5, 6) never occurs in case (a)."""
    rho = unknown("rho")
    with given(rho <= 5):
        return show(rho < 6)


@theorem
def b_one_never_precedes_radial():
    """5 < 5 + delta for delta > 0: when the radial term is present B_1 is not first."""
    d = unknown("d")
    with given(d > 0):
        return show(5 < 5 + d)


@theorem
def a_a_precedes_radial_iff_a_delta_below_one():
    """4 + a d < 5 iff a d < 1."""
    a, d = unknown("a"), unknown("d")
    with given(4 + a * d < 5):
        return show(a * d < 1)


@theorem
def b_one_scalar_does_not_contain_the_mass_quotient():
    """The B_1 multiplier is M_(p-1) * (binom(2p-2,p-1)/p) / 2^(p-1) * (p-1)/2, with
    M_(p-1) = 1 mod p by Fermat. It never contains M_p/p. Checked here at every prime
    p = 1 mod 4 below 3000 with alpha = 1/3 (the value is 1/2 mod p), including p = 1093."""
    ok = True
    n = 0
    for p in range(5, 3000):
        if p % 4 != 1 or any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            continue
        a3 = pow(3, p - 2, p)
        g3 = 2 * a3 % p
        m = (a3 * pow(-g3, p - 1, p) + g3 * pow(a3, p - 1, p)) % p
        b = (comb(2 * p - 2, p - 1) // p) % p
        mult = m * b * pow(pow(2, p - 1, p), p - 2, p) * (p - 1) * pow(2, p - 2, p) % p
        ok = ok and m == 1 and mult == pow(2, p - 2, p)
        n += 1
    return show(ok and n > 100)


@theorem
def mass_quotient_cases_in_a_window():
    """alpha = 1/3. Among primes p = 1 mod 4 below 3000, M_p/p = 0 mod p exactly at p = 1093
    (case (b)); every other one is case (a) if N1 != 0. Evidence only: whether the list of
    case (b) primes is finite is the open Wieferich question, and nothing here depends on it."""
    bad = []
    for p in range(5, 3000):
        if p % 4 != 1 or any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            continue
        if ((-2) ** p + 2) % (p * p) == 0:
            bad.append(p)
    return show(bad == [1093])


# ------------------------------------- 3. independence of any present subset, by peeling poles

# points: "I" (u = +-i), "Zp", "Zm" (zeros of G, F). Pole orders. B_1 at +-i is at most simple and may have
# zero residue, so it is modelled as order 0 there (conservative: no use is made of that pole).


def _orders(a_plus, a_minus):
    funcs = {"rad": {"I": 3, "Zp": 0, "Zm": 0}, "B1p": {"I": 0, "Zp": 2, "Zm": 0}, "B1m": {"I": 0, "Zp": 0, "Zm": 2}}
    if a_plus:
        funcs["Ap"] = {"I": 0, "Zp": a_plus, "Zm": 0}
    if a_minus:
        funcs["Am"] = {"I": 0, "Zp": 0, "Zm": a_minus}
    return funcs


def _peels(funcs, present):
    """True if the present functions can be removed one by one, each having at some point a
    pole order strictly above that of every other remaining function and above 0."""
    left = set(present)
    while left:
        hit = None
        for q in ("I", "Zp", "Zm"):
            top = max(funcs[f][q] for f in left)
            if top >= 1:
                who = [f for f in left if funcs[f][q] == top]
                if len(who) == 1:
                    hit = who[0]
                    break
        if hit is None:
            return False
        left.remove(hit)
    return True


@theorem
def every_present_subset_below_six_peels():
    """For a, a' in 1..8 (or absent) and every subset of the present functions, the poles
    separate them, EXCEPT a tie A_2 with B_1 for the same sign (both order 2), which is the
    order-six tie and excluded below six. The radial function is allowed in or out freely."""
    ok = True
    for a_plus in [0] + list(range(1, 9)):
        for a_minus in [0] + list(range(1, 9)):
            funcs = _orders(a_plus, a_minus)
            names = list(funcs)
            for r in range(1, len(names) + 1):
                for sub in combinations(names, r):
                    tie = ("Ap" in sub and "B1p" in sub and a_plus == 2) or (
                        "Am" in sub and "B1m" in sub and a_minus == 2
                    )
                    if tie:
                        ok = ok and not _peels(funcs, sub)
                    else:
                        ok = ok and _peels(funcs, sub)
    return show(ok)


@theorem
def radial_function_is_free_in_the_independence():
    """The peeling works with the radial function in the subset or not, so the argument does not
    need to know which case (a) or (b) holds. Checked as: for every subset S not containing
    a tie, S peels iff S minus {rad} peels (or S = {rad})."""
    ok = True
    for a_plus in [0] + list(range(1, 9)):
        for a_minus in [0] + list(range(1, 9)):
            funcs = _orders(a_plus, a_minus)
            names = [f for f in funcs if f != "rad"]
            for r in range(0, len(names) + 1):
                for sub in combinations(names, r):
                    tie = ("Ap" in sub and "B1p" in sub and a_plus == 2) or (
                        "Am" in sub and "B1m" in sub and a_minus == 2
                    )
                    if tie:
                        continue
                    ok = ok and _peels(funcs, list(sub) + ["rad"]) and _peels(funcs, list(sub) or ["rad"])
    return show(ok)


@theorem
def independence_table_is_the_function_list_of_note_187():
    """J2, J3: the pole orders used (3 at +-i for the radial function, a for A_a and 2 for B_1
    at the zeros, at most 1 for B_1 at +-i) are those recomputed in leaf r2-g6b-cplus-minus-...
    section 4. Read, not rederived here. Full column rank of a finite derivative list on each
    such subset follows from independence (leaf r3-k5-tie-pole-comparison-on-G-eq-F S2)."""
    return sorry(
        "J2, J3: the order table and pole orders from notes 130, 187 (read); the step from "
        "independence modulo constants to full column rank of a finite derivative list "
        "(textbook linear algebra over the arc's number field, then reduction at p >= p0)"
    )


# ------------------------------------------------ 4. the quantifier structure


@theorem
def one_usable_prime_gives_the_contradiction():
    """Logic. Let U(p) mean: p selected and p >= p0. Let L(p) mean the finite derivative
    equations lift to F_p. Let X(p) mean: at p the equations are inconsistent (the audit).
    From (U(p) implies X(p)) and L(p) implies not X(p), and U(p), L(p) for one p, get False.
    Checked by exhaustive truth table."""
    ok = True
    for u in (False, True):
        for lift in (False, True):
            for x in (False, True):
                if (not u or x) and (not lift or not x) and u and lift:
                    ok = False
    return show(ok)


@theorem
def selected_primes_are_infinite():
    """J5: primes p = 1 mod 4 that reduce the arc's number field to F_p are infinite
    (Dirichlet and Chebotarev for K(i)/Q, textbook). So {selected p >= p0} is nonempty."""
    return sorry("J5: Chebotarev density theorem, textbook; not formalised here")


@theorem
def arc_is_fixed_before_the_prime_is_chosen():
    """J4: the arc, its finite derivative list and p0 are fixed before p_j is chosen."""
    return sorry(
        "J4: quantifier order. In notes 129 s.6 and 186 s.8 the truncation order, and so the "
        "arc of the descent, may depend on p through the degree 2p + ... of the coefficient. "
        "If it does, p0(arc) is circular. Not decided here; see the markdown, section 5"
    )
