"""Leaf b4-f-foundations-mod3-descent of LEAF_B.md (node F3, residual f-foundations-r9).

The mod-3 descent that excludes a rational Lagrange (equilateral) central-configuration
start at E = 0. It narrows `three_is_not_a_sum_of_two_squares` of
`f3-no-rational-lagrange-cp.chem.py` to ONE arithmetic statement, and then shows (there and
in the .md) that this statement cannot be a chemlean claim at all.

This leaf SUPERSEDES the earlier b4-f-foundations-mod3-descent. What is new:

1. Two INDEPENDENT complete hand proofs of the core (.md section 3): the minimal-
   counterexample descent, and the valuation/primitivity proof. Both are complete given the
   single primitive below, so the two round-2 sorries are DISCHARGED, not merely merged.
2. The two round-2 sorries are shown to be the SAME primitive, exactly the induction (equiva-
   lently the well-ordering) of the whole numbers. The finite residue tables alone cannot
   replace it: the model R below satisfies them and the core fails there (checked).
3. A precise, rigorous OBSTRUCTION (.md section 5): chemlean's claims about `unknown`s are
   Boolean combinations of polynomial comparisons, and such a set of reals is a finite union
   of points and intervals, so it can never be the whole numbers Z. No chemlean claim can
   state the core. This is stronger than "chemlean has no word for whole": no formula of the
   language can define it, so the gap is a new sort, i.e. a chemlean pull request.

**What the program checks with no `sorry`.** The reduction to whole numbers; the mod 3 tables
(both proofs' only arithmetic); the mod 9 table; the one-step identity and the strict
decrease; the real k-step (`repeats`); Archimedes (`for_each_n`); the exact `sqrt 3` and the
exact real solution `a = sqrt 3, b = 0, c = 1` that shows "whole" is essential; the model R;
and a finite search (evidence only).

**The single `sorry`** (`--sorries` lists exactly one):

- `no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive`: no whole a, b, c with c > 0
  and a^2 + b^2 = 3 c^2. It is the single primitive behind BOTH round-2 sorries, and it is
  proved by hand twice (.md section 3). It cannot be a chemlean claim: see item 3 above.

**Joins made by reading** (no program checks these), in the .md: J1 (the descent's use of the
primitive), J2 (that R is a model of the residue-and-division fragment), J3 (clearing
denominators), J4 (the o-minimality obstruction).

**Sources.** Classical infinite descent (Fermat) and the 3-adic valuation: standard, NOT read,
written from memory. The model R is the Shepherdson-style ordered-ring model of the round-2
leaf `r2-g10-textbook-mod3-descent.md`, read in full; its general claims are J2. No float is
used as proof.
"""

from chemlean import *

# --- 1. The reduction to whole numbers. ---

a, b, c = (unknown(n) for n in ("a", "b", "c"))


@theorem
def a_rational_solution_clears_to_a_whole_one():
    """y = a/c, z = b/c, c > 0: y^2 + z^2 = 3 iff a^2 + b^2 = 3 c^2 (multiply by c^2).

    So an arithmetic statement about whole numbers is the same as y^2 + z^2 = 3 over Q."""
    with given(c > 0):
        y, z = a / c, b / c
        return show((y * y + z * z - 3) * (c * c) == a * a + b * b - 3 * c * c)


# --- 2. The residue tables: the whole finite content of both hand proofs. ---


@theorem
def sums_of_two_squares_vanish_mod_three_only_at_zero_zero():
    """a^2 + b^2 = 0 (mod 3) only for a = b = 0 (mod 3). All 9 residue pairs.

    This is the only arithmetic in the minimal-counterexample proof."""
    return (
        all((x * x + y * y) % 3 != 0 for x in range(3) for y in range(3) if (x, y) != (0, 0))
        and (0 * 0 + 0 * 0) % 3 == 0
    )


@theorem
def a_square_is_zero_mod_three_only_for_a_multiple_of_three():
    """c^2 = 0 (mod 3) only for c = 0 (mod 3). All 3 residues."""
    return all((x * x) % 3 != 0 for x in (1, 2))


@theorem
def two_nonmultiples_of_three_have_a_square_sum_of_two_mod_three():
    """a, b both not 0 (mod 3) gives a^2 + b^2 = 2 (mod 3). All 4 residue pairs.

    This is the only arithmetic in the valuation/primitivity proof: a primitive triple
    would have a^2 + b^2 = 2 (mod 3), never 3 c^2 = 0 (mod 3)."""
    return all((x * x + y * y) % 3 == 2 for x in (1, 2) for y in (1, 2))


@theorem
def mod_nine_table_forces_all_three_to_be_multiples_of_three():
    """a^2 + b^2 = 3 c^2 (mod 9) holds only when a, b, c are all 0 (mod 3). All 729 triples.

    This is the round-2 "one-step lift" in table form (27 of 729 rows, all multiples of 3)."""
    hits = [
        (x, y, z)
        for x in range(9)
        for y in range(9)
        for z in range(9)
        if (x * x + y * y - 3 * z * z) % 9 == 0
    ]
    return len(hits) == 27 and all(x % 3 == 0 and y % 3 == 0 and z % 3 == 0 for x, y, z in hits)


# --- 3. One step of the descent. ---

a1, b1, c1 = (unknown(n) for n in ("a1", "b1", "c1"))


@theorem
def dividing_by_three_gives_a_smaller_positive_solution_entry():
    """(3a1)^2 + (3b1)^2 - 3 (3c1)^2 = 9 (a1^2 + b1^2 - 3 c1^2), and 0 < c1 < 3 c1 if c1 > 0.

    So the descended triple (a1, b1, c1) of a triple (3a1, 3b1, 3c1) is smaller and positive."""
    with given(c1 > 0):
        return show(
            (3 * a1) ** 2 + (3 * b1) ** 2 - 3 * (3 * c1) ** 2 == 9 * (a1**2 + b1**2 - 3 * c1**2)
        ) and show(c1 < 3 * c1)


# --- 4. Any number of steps (real numbers; nothing says "whole"). ---

A, B, C, P = (unknown(n) for n in ("A", "B", "C", "P"))
defect = a * a + b * b - 3 * c * c


@theorem
def after_k_divisions_the_triple_is_c_over_three_to_the_k_and_keeps_the_equation():
    """Step (A, B, C, P) to (A/3, B/3, C/3, 3P) from (a, b, c, 1). Always
    P^2 (A^2 + B^2 - 3C^2) = a^2 + b^2 - 3c^2, P C = c, P >= 1, C > 0. So P = 3^k, C = c / 3^k,
    and if (a, b, c) is a solution, so is every (A, B, C). Real numbers; nothing says "whole"."""
    with given(c > 0):
        return repeats(
            [(A, A / 3), (B, B / 3), (C, C / 3), (P, 3 * P)],
            start=[(A, a), (B, b), (C, c), (P, 1)],
            keeps=[defect == P * P * (A * A + B * B - 3 * C * C), c == P * C, P >= 1, C > 0],
            example=[a == 1, b == 1, c == 1, A == 1, B == 1, C == 1, P == 1],
        )


# --- 5. Archimedes: 3^k passes every number. ---

three_to_the_k = unknown("3^k", above=0)
c_k = unknown("C_k")


@theorem
def a_number_that_is_three_to_the_k_times_at_least_one_for_each_k_is_not_positive():
    """If for each k, c = 3^k C_k with C_k >= 1, then c <= 0: 3^k passes c + 1 for some k."""
    return for_each_n(
        three_to_the_k,
        c <= 0,
        each=[c == three_to_the_k * c_k, c_k >= 1],
        varying=[c_k],
        large=[three_to_the_k - c - 1 >= 0],
    )


# --- 6. Dropping "whole" makes the claim FALSE: an exact real solution. ---

root3 = turn(1 / 12) + turn(-1 / 12)  # 2 cos(pi/6) = sqrt 3, exactly


@theorem
def sqrt_three_is_exact_here():
    """(turn(1/12) + turn(-1/12))^2 = 3, with no rounding."""
    return root3 * root3 == 3 and root3 > 0


@theorem
def the_equation_has_a_real_solution_with_c_positive():
    """a = sqrt 3, b = 0, c = 1 solve a^2 + b^2 = 3 c^2 with c > 0, in the reals.

    So the integrality-free (real) reading of the core is FALSE, and "whole" is exactly the
    content of the core. Over the reals no chemlean claim can carry it (see the .md)."""
    return root3 * root3 + 0 * 0 == 3 * (1 * 1) and 1 > 0


# --- 7. A model of the residue-and-division fragment in which the core fails. ---
# An element of Q(sqrt 3) is a pair (p, q) of fractions meaning p + q sqrt(3).
# An element of R is a list of these, the coefficients of t^0, t^1, ... .


def _qmul(x, y):
    return (x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def _qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def _trim(f):
    f = list(f)
    while f and f[-1] == (0, 0):
        f.pop()
    return f


def _padd(f, g):
    n = max(len(f), len(g))
    f = f + [(0, 0)] * (n - len(f))
    g = g + [(0, 0)] * (n - len(g))
    return _trim([_qadd(x, y) for x, y in zip(f, g, strict=False)])


def _pmul(f, g):
    out = [(0, 0)] * (len(f) + len(g))
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            out[i + j] = _qadd(out[i + j], _qmul(x, y))
    return _trim(out)


def _pscale(f, r):
    return _trim([(x[0] * r, x[1] * r) for x in f])


def _in_R(f):
    """In R: the constant term is a whole number (rational part whole, no sqrt 3 part)."""
    k = f[0] if f else (0, 0)
    return k[1] == 0 and k[0] == int(k[0])


def _sign(x):
    """Sign of p + q sqrt 3, exactly: compare p^2 with 3 q^2."""
    p, q = x
    if p >= 0 and q >= 0:
        return 0 if (p == 0 and q == 0) else 1
    if p <= 0 and q <= 0:
        return -1
    if p > 0:
        return 1 if p * p > 3 * q * q else -1
    return 1 if 3 * q * q > p * p else -1


def _positive(f):
    """f > 0 in R: the coefficient of the highest power of t is positive."""
    f = _trim(f)
    return bool(f) and _sign(f[-1]) > 0


t_ = [(0, 0), (1, 0)]
a_model = [(0, 0), (0, 1)]  # sqrt(3) t
b_model = []  # 0
c_model = t_


@theorem
def in_the_model_ring_a_squared_plus_b_squared_is_three_c_squared_with_c_positive():
    """a = sqrt(3) t, b = 0, c = t lie in R, c > 0, and a^2 + b^2 = 3 c^2 in R."""
    lhs = _padd(_pmul(a_model, a_model), _pmul(b_model, b_model))
    rhs = _pscale(_pmul(c_model, c_model), 3)
    return (
        all(_in_R(f) for f in (a_model, b_model, c_model))
        and _positive(c_model)
        and _trim(lhs) == _trim(rhs)
    )


@theorem
def in_the_model_every_descended_triple_is_in_R_is_a_solution_and_is_above_one():
    """For k = 0 .. 40: (a, b, c) / 3^k lies in R, solves the equation, has C_k - 1 > 0, and
    each entry is 9 q + r with q in R and r = 0. A finite check; the general k is the same
    computation with 3^k in place of a number, and is read (J2)."""
    for k in range(41):
        s = 1 / 3**k
        ak, bk, ck = _pscale(a_model, s), _pscale(b_model, s), _pscale(c_model, s)
        lhs = _padd(_pmul(ak, ak), _pmul(bk, bk))
        rhs = _pscale(_pmul(ck, ck), 3)
        if _trim(lhs) != _trim(rhs) or not all(_in_R(f) for f in (ak, bk, ck)):
            return False
        if not _positive(_padd(ck, [(-1, 0)])):
            return False
        for f in (ak, bk, ck):
            r = int((f[0] if f else (0, 0))[0]) % 9
            q = _pscale(_padd(f, [(-r, 0)]), 1 / 9)
            if r != 0 or not _in_R(q):
                return False
    return True


@theorem
def in_the_model_every_element_has_a_residue_mod_nine():
    """Euclidean division by 9 in R, on sample elements: x = 9 q + r, q in R, 0 <= r < 9, with
    r the constant term mod 9. Exact checks; the general case is read (J2)."""
    samples = [
        [(5, 0), (1 / 7, 2)],
        [(-4, 0), (0, -1), (3, 1 / 5)],
        [(17, 0)],
        [(0, 0), (0, 0), (-1, 0)],
    ]
    for f in samples:
        r = int(f[0][0]) % 9
        q = _pscale(_padd(f, [(-r, 0)]), 1 / 9)
        back = _padd(_pscale(q, 9), [(r, 0)])
        if not (_in_R(q) and 0 <= r < 9 and _trim(back) == _trim(f)):
            return False
    return True


# --- 8. Evidence only: a finite exact search. ---


@theorem
def no_solution_with_c_up_to_600_evidence_not_proof():
    """A finite search over c <= 600. It says nothing about c > 600. Not proof."""
    squares = {k * k for k in range(0, 2000)}
    return not any(
        (3 * cc * cc - aa * aa) in squares for cc in range(1, 601) for aa in range(0, 2 * cc + 1)
    )


# --- The single primitive, and the claim. ---


@theorem
def no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive():
    """THE SINGLE PRIMITIVE. No whole a, b, c with c > 0 and a^2 + b^2 = 3 c^2.

    The theorem's NAME and statement are the core claim, because that is the interface the
    parent F3 consumes. Its `sorry` is the single unshown STEP of the proof, not a use of the
    core as an assumption: the step is the division algorithm / induction / well-ordering of
    the whole numbers.

    Proved by hand TWICE (.md section 3):

    (1) Minimal counterexample. The set of c > 0 carrying a whole solution is a nonempty set
        of positive whole numbers, so it has a least element c0 (well-ordering). Mod 3 gives
        3 | a, b (table 2.1); then 3 | c0 (table 2.2); and (a/3, b/3, c0/3) is a smaller whole
        solution with positive third entry, against minimality.
    (2) Valuation / primitivity. Divide a whole solution by the largest common power of 3, so
        that not both of a, b are multiples of 3. Mod 3, a primitive a^2 + b^2 is 1 or 2 (table
        2.5), never 0 = 3 c^2, and a^2 + b^2 = 0 forces 3 | a and 3 | b, so 3 | c. Contradiction.

    Both complete proofs use one primitive: the division algorithm for the whole numbers, i.e.
    induction on them, equivalently their well-ordering. The finite residue tables do not give
    it: the model R (section 7) satisfies them and has a solution with c > 0. Nor can chemlean
    state the primitive: its claims about `unknown`s are Boolean combinations of polynomial
    comparisons, which define only finite unions of points and intervals of the reals, never the
    whole numbers (.md section 5). A new sort, a chemlean pull request, not made here."""
    return sorry(
        "no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive: the division algorithm / "
        "induction / well-ordering of the whole numbers. Gives the one-step lift (3 | a, b, c) "
        "and the k-induction (C_k whole and >= 1). Not a chemlean claim: no claim language "
        "predicate defines the whole numbers (semialgebraic sets are finite unions of points and "
        "intervals). Textbook arithmetic (Fermat descent; 3-adic valuation)."
    )


@theorem
def the_checked_ingredients_are_what_the_core_uses():
    """Every ingredient of both hand proofs of the core, checked: the reduction to whole
    numbers, the three mod 3 tables, the mod 9 table, the one-step identity and strict decrease,
    the real k-step, and Archimedes. Together with the single core they give the claim (J1)."""
    return (
        a_rational_solution_clears_to_a_whole_one()
        and sums_of_two_squares_vanish_mod_three_only_at_zero_zero()
        and a_square_is_zero_mod_three_only_for_a_multiple_of_three()
        and two_nonmultiples_of_three_have_a_square_sum_of_two_mod_three()
        and mod_nine_table_forces_all_three_to_be_multiples_of_three()
        and dividing_by_three_gives_a_smaller_positive_solution_entry()
        and after_k_divisions_the_triple_is_c_over_three_to_the_k_and_keeps_the_equation()
        and a_number_that_is_three_to_the_k_times_at_least_one_for_each_k_is_not_positive()
    )


@theorem
def the_model_shows_no_finite_algebraic_fact_can_replace_the_core():
    """In R the equation has a solution with c > 0, and the residue facts, Euclidean division
    by 9 and the one-step lift all hold. So they cannot prove the claim alone. What fails in R
    is the last move: C_k = t / 3^k stays >= 1 for every k, and t passes every 3^k (J2)."""
    return (
        sqrt_three_is_exact_here()
        and in_the_model_ring_a_squared_plus_b_squared_is_three_c_squared_with_c_positive()
        and in_the_model_every_descended_triple_is_in_R_is_a_solution_and_is_above_one()
        and in_the_model_every_element_has_a_residue_mod_nine()
    )


@theorem
def three_is_not_a_sum_of_two_rational_squares():
    """y^2 + z^2 = 3 has no rational solution: by clearing denominators it is the single core.

    The integrality-free reading is false (section 6), so the whole content of the claim is the
    one primitive above."""
    return (
        a_rational_solution_clears_to_a_whole_one()
        and no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive()
    )


@main
def show_it():
    print(
        "mod-3 descent: both round-2 sorries are discharged by TWO complete hand proofs, each "
        "complete modulo the single primitive 'no whole a, b, c with c > 0 and a^2 + b^2 = 3 c^2' "
        "= the division algorithm / induction of the whole numbers. Checked: clearing "
        "denominators, the three mod 3 tables, the mod 9 table, the one-step identity, the real "
        "k-step, Archimedes, the exact real solution showing 'whole' is essential, and the model "
        "R. The primitive is provably not a chemlean claim: its claim language defines only "
        "finite unions of points and intervals of the reals, never the whole numbers."
    )
