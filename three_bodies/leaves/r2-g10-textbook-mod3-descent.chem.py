"""Round 2 leaf: there are no whole numbers a, b, c with c > 0 and a^2 + b^2 = 3 c^2.

Serves `g10-textbook`. Narrows the sorry `three_is_not_a_sum_of_two_squares` of
`f3-no-rational-lagrange-cp.chem.py`. The hand proof is in `r2-g10-textbook-mod3-descent.md`.

Round 2, second pass. The first pass left one sorry, "division algorithm and well-ordering".
This pass splits it. The infinite part is now shown by program, through `repeats` and
`for_each_n`, except for one induction on k that carries the word "whole". A model shows that
this induction cannot be dropped: in it every other step holds, and the claim is false.

**What is shown by program.**

1. (Rational to whole) y = a/c, z = b/c: y^2 + z^2 = 3 iff a^2 + b^2 = 3 c^2. An identity.
2. (Residues) a^2 + b^2 = 0 mod 3 only at a = b = 0 mod 3; c^2 = 0 mod 3 only at c = 0 mod 3;
   mod 9, a^2 + b^2 = 3 c^2 has 27 solutions in 729 triples, all with a, b, c = 0 mod 3.
3. (One step) (3a)^2 + (3b)^2 - 3 (3c)^2 = 9 (a^2 + b^2 - 3 c^2). An identity.
4. (k steps, `repeats`) Start at (a, b, c, P = 1), step (A, B, C, P) to (A/3, B/3, C/3, 3P).
   Then always P^2 (A^2 + B^2 - 3 C^2) = a^2 + b^2 - 3 c^2, P C = c, P >= 1, C > 0 (if c > 0).
   So P = 3^k and C = C_k = c / 3^k, and the triple stays a solution if it was one.
5. (Archimedes, `for_each_n`) If for each k there is C_k >= 1 with c = 3^k C_k, then c <= 0.
6. (A model) In the ring R of polynomials in t with coefficients in Q(sqrt 3) and a whole
   constant term, ordered with t above every number, a = sqrt(3) t, b = 0, c = t is a solution
   with c > 0, and every residue fact and the one-step lift hold. Exact checks, below.
7. (Evidence) No solution with c <= 120. A search, not a proof.

**Sorries** (`--sorries` lists them):

- `one_step_lift_by_euclidean_division`: for whole a, b, c with a^2 + b^2 = 3 c^2, the numbers
  a/3, b/3, c/3 are whole. One triple, no induction: Euclidean division by 9 puts each of a, b, c
  in one of the 9 residues, and item 2 does the rest. Textbook.
- `every_c_k_is_a_whole_number_at_least_one_by_induction_on_k`: C_k = c / 3^k is whole and at
  least 1, for every k. Induction on k, with the step above, and "whole and > 0 gives >= 1".
  `repeats` runs on real numbers and has no word for "whole", so it cannot carry this.

**What is joined by hand, by reading** (no program checks these):

- J1. The join of item 4, item 5 and the second sorry. `joined` does not take `repeats` or
  `for_each_n`, so this is read: item 4 gives c = 3^k C_k for every k, the sorry gives C_k >= 1,
  and item 5 then gives c <= 0, against c > 0.
- J2. In item 6, that R is a discretely ordered ring with Euclidean division by 3 and by 9,
  and why that means no proof from ring facts and residues alone can exist. See the .md.
- J3. Clearing denominators: rational y, z are a/c, b/c with a common whole c > 0.

**Sources, not read.** Classical infinite descent (Fermat), from memory. Shepherdson (1964),
on a model of open induction in which sqrt 2 is rational: quoted from memory, not read, and
nothing rests on it. The model in item 6 is built and checked here.
"""

from chemlean import *

# --- 1. From a rational solution to a whole one. ---

a, b, c = (unknown(n) for n in ("a", "b", "c"))


@theorem
def a_rational_solution_of_y2_plus_z2_equals_3_gives_a_whole_one_by_clearing_denominators():
    """y = a/c, z = b/c, c > 0: y^2 + z^2 = 3 holds iff a^2 + b^2 = 3 c^2 (multiply by c^2)."""
    with given(c > 0):
        y, z = a / c, b / c
        return show((y * y + z * z - 3) * (c * c) == a * a + b * b - 3 * c * c)


# --- 2. Residues. ---


@theorem
def sums_of_two_squares_mod_three_vanish_only_at_zero_zero():
    """a^2 + b^2 = 0 (mod 3) only for a = b = 0 (mod 3). All 9 residue pairs."""
    return (
        all((x * x + y * y) % 3 != 0 for x in range(3) for y in range(3) if (x, y) != (0, 0))
        and (0 * 0 + 0 * 0) % 3 == 0
    )


@theorem
def a_square_is_zero_mod_three_only_for_a_multiple_of_three():
    """c^2 = 0 (mod 3) only for c = 0 (mod 3). All 3 residues."""
    return all((x * x) % 3 != 0 for x in (1, 2))


@theorem
def mod_nine_table_forces_all_three_to_be_multiples_of_three():
    """a^2 + b^2 = 3 c^2 (mod 9) holds only when a, b, c are all 0 (mod 3). All 729 triples."""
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
def dividing_a_solution_by_three_gives_a_solution_with_a_smaller_positive_third_entry():
    """(3a1)^2 + (3b1)^2 - 3 (3c1)^2 = 9 (a1^2 + b1^2 - 3 c1^2), and 0 < c1 < 3 c1 when c1 > 0."""
    with given(c1 > 0):
        return show(
            (3 * a1) ** 2 + (3 * b1) ** 2 - 3 * (3 * c1) ** 2 == 9 * (a1**2 + b1**2 - 3 * c1**2)
        ) and show(c1 < 3 * c1)


# --- 4. Any number of steps. ---

A, B, C, P = (unknown(n) for n in ("A", "B", "C", "P"))
defect = a * a + b * b - 3 * c * c


@theorem
def after_k_divisions_by_three_the_triple_is_c_over_three_to_the_k_and_keeps_the_equation():
    """Step (A, B, C, P) to (A/3, B/3, C/3, 3P) from (a, b, c, 1). Always
    P^2 (A^2 + B^2 - 3C^2) = a^2 + b^2 - 3c^2, P C = c, P >= 1, C > 0. So P = 3^k, C = c / 3^k,
    and if (a, b, c) is a solution, so is every (A, B, C). Real numbers; nothing says "whole"."""
    with given(c > 0):
        return repeats(
            [(A, A / 3), (B, B / 3), (C, C / 3), (P, 3 * P)],
            start=[(A, a), (B, b), (C, c), (P, 1)],
            keeps=[P * P * (A * A + B * B - 3 * C * C) == defect, P * C == c, P >= 1, C > 0],
            example=[a == 1, b == 1, c == 1, A == 1, B == 1, C == 1, P == 1],
        )


# --- 5. Archimedes. ---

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


# --- 6. A model where every step but the induction on k holds, and the claim is false. ---
# An element of Q(sqrt 3) is a pair (p, q) of fractions, meaning p + q sqrt(3).
# An element of R is a list of these, the coefficients of t^0, t^1, ...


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
    return _trim([_qadd(x, y) for x, y in zip(f, g)])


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


root3 = turn(1 / 12) + turn(-1 / 12)  # 2 cos(pi/6) = sqrt 3, exactly
t_ = [(0, 0), (1, 0)]
a_model = [(0, 0), (0, 1)]  # sqrt(3) t
b_model = []  # 0
c_model = t_


@theorem
def sqrt_three_is_exact_here():
    """The coefficient used in the model: (turn(1/12) + turn(-1/12))^2 = 3, with no rounding."""
    return root3 * root3 == 3 and root3 > 0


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
    """For k = 0 .. 40: (a, b, c) / 3^k lies in R, solves the equation, has C_k - 1 > 0, and each
    of its entries is 9 q + r with q in R and r = 0. A finite check; the general k is the same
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


# --- 7. Evidence only. ---


@theorem
def no_solution_with_c_up_to_120_evidence_not_proof():
    """A finite search. It says nothing about c > 120."""
    squares = {k * k for k in range(0, 250)}
    return not any(
        (3 * cc * cc - aa * aa) in squares for cc in range(1, 121) for aa in range(0, 2 * cc + 1)
    )


# --- The whole claim. ---


@theorem
def a2_plus_b2_equals_3c2_has_no_whole_solution_with_c_positive():
    """No whole a, b, c with c > 0 and a^2 + b^2 = 3 c^2. Shown above but for two named sorries,
    and the join J1 of the k-step identity, the sorry on C_k, and Archimedes."""
    return (
        sums_of_two_squares_mod_three_vanish_only_at_zero_zero()
        and a_square_is_zero_mod_three_only_for_a_multiple_of_three()
        and mod_nine_table_forces_all_three_to_be_multiples_of_three()
        and dividing_a_solution_by_three_gives_a_solution_with_a_smaller_positive_third_entry()
        and sorry(
            "one_step_lift_by_euclidean_division: if a, b, c are whole and a^2 + b^2 = 3 c^2, "
            "then a/3, b/3, c/3 are whole. Euclidean division by 9 puts each of a, b, c in a "
            "residue 0..8, and the mod 9 table then gives 3 | a, b, c. One triple; textbook."
        )
        and after_k_divisions_by_three_the_triple_is_c_over_three_to_the_k_and_keeps_the_equation()
        and sorry(
            "every_c_k_is_a_whole_number_at_least_one_by_induction_on_k: for a whole solution "
            "with c > 0, each (A, B, C) reached after k steps is whole, so C_k = c / 3^k is a "
            "whole number above 0, hence at least 1. Induction on k with the one-step lift; "
            "chemlean's repeats runs on real numbers and has no word for whole."
        )
        and a_number_that_is_three_to_the_k_times_at_least_one_for_each_k_is_not_positive()
    )


@theorem
def three_is_not_a_sum_of_two_rational_squares():
    """y^2 + z^2 = 3 has no rational solution: by clearing denominators it is the claim above."""
    return (
        a_rational_solution_of_y2_plus_z2_equals_3_gives_a_whole_one_by_clearing_denominators()
        and a2_plus_b2_equals_3c2_has_no_whole_solution_with_c_positive()
    )


@theorem
def the_model_shows_the_induction_on_k_cannot_be_dropped():
    """In R the equation has a solution with c > 0, and the residue facts, Euclidean division by 9
    and the one-step lift all hold. So they cannot prove the claim alone. What fails in R is the
    last move: C_k = t / 3^k stays >= 1 for every k, and t passes every 3^k (J2)."""
    return (
        sqrt_three_is_exact_here()
        and in_the_model_ring_a_squared_plus_b_squared_is_three_c_squared_with_c_positive()
        and in_the_model_every_descended_triple_is_in_R_is_a_solution_and_is_above_one()
        and in_the_model_every_element_has_a_residue_mod_nine()
    )
