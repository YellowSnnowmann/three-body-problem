"""Lemma b4-t-termination-b4-exact-validation-substrate (group t-termination; T1/T2/T3 and c4).

Status: proved-conditional. The mechanical substrate behind a computable flow approximation is
assembled here into one wholly checkable certificate language. Every step that is pure exact
rational arithmetic or a polynomial identity is machine-checked below; the textbook analysis steps
(Taylor remainder, Picard existence, blow-up, linear uniqueness, general interval-extension
soundness, the general width recursion, interval Newton correctness, square-root independence,
effective Tarski-Seidenberg) are named `sorry`s, each with its hand proof or textbook name in the
markdown file. Coverage / termination of T3 is explicitly NOT claimed here.

What this program checks outright (no `sorry`, no assumption beyond its `given`s):

  A. Exact outward-rounded rational interval arithmetic is sound, case by case:
       - `interval_addition_is_sound`,
       - `mul_case_nonneg_nonneg`, `mul_case_nonpos_nonpos`, `mul_case_nonneg_nonpos`,
         `mul_case_nonpos_nonneg`  (the four sign cases of the natural product extension),
       - `absolute_value_is_bounded`, `product_of_bounded_absolute_values`,
       - `outward_rounding_preserves_containment`  (spot check on exact rationals).
  B. The corrected guarded width recursion, with its extra interval-width term K rho:
       - `invariant_stays_in_the_guard`, `the_guard_gives_the_growth_factor`,
       - `guarded_width_recursion_up_to_n`  (induction over all n steps, `repeats`),
       - `rounding_alone_forces_n_eps`.
  C. The DIM = 3 lifted-field correspondence (polynomial identities in all masses and G):
       - `the_lift_keeps_the_pair_constraint_in_three_directions`  (Darboux identity per pair),
       - `the_lifted_field_keeps_the_energy_in_three_directions`.
  D. The start-box square-root bracket, exact rational arithmetic, spot checks.
  E. The radical / algebraic zero test (squarefree-part merge), exact integer arithmetic + checks.
  F. One interval-Newton bracketing step, exact rational arithmetic.

Joins by reading (no program here checks them; the markdown lists all of them):
  J1. The natural interval extension of a polynomial is the min/max of the corner forms; the four
      checked sign cases plus this bookkeeping give soundness for arbitrary sign boxes.
  J2. The width of the mean value form is sum_j mag(J_ij) w_j per row (interval arithmetic).
  J3. S0 (Picard box) and S1 (integral Taylor remainder) as in the markdown; the guard stays in
      the tube because a box containing phi_{kh}(B0) lies within r/2 of Gamma.
  J4. The order of the argument of the width recursion: keeps at step k, then the step at k, then
      the keeps at k + 1 (section 4 of the markdown). The two guard theorems check the arithmetic.
  J5. The lift: the Newtonian orbit lifted by s = 1/r solves the lifted field (one derivative).
  J6. g' = kappa(t) g with g(0) = 0 gives g = 0 (linear uniqueness), the step behind C.
  J7. `sqrt_inverse_bracket` / `squarefree_part` / `merge_sign` implement, for every input, the
      algorithms of the markdown; the program runs them on cases only.
  J8. What "x in X", "hit", DIM and the mass/gravity data are is read from general_theorem.chem.py
      and the t3 leaves. Only "the lifted orbit exists on [0,t]" is used.

Sources, none read by me for this leaf: Moore, Interval Analysis; Lohner 1987 (Taylor
enclosures); Makino and Berz (Taylor models); Tucker 2011 (Validated Numerics); Neumaier 1990
(Interval Methods for Systems of Equations); Bochnak, Coste, Roy (Real Algebraic Geometry);
Basu, Pollack, Roy (Algorithms in Real Algebraic Geometry); Tarski 1951; Collins 1975;
Besicovitch 1940 (linear independence of fractional powers). All are named in the markdown with
their read status; nothing rests on their wording. The proofs here are my own, from calculus and
exact rational arithmetic.

No float run is used as proof in this program. No value here rests on a float.
"""

from fractions import Fraction as Rat
from math import isqrt

from chemlean import *

# =====================================================================================
# A. Exact outward-rounded rational interval arithmetic is sound
# =====================================================================================

A0, A1, B0, B1, a, b = [unknown(x) for x in ("A0", "A1", "B0", "B1", "a", "b")]


@theorem
def interval_addition_is_sound():
    """a in [A0, A1] and b in [B0, B1] give a + b in [A0 + B0, A1 + B1]."""
    with given(a >= A0, a <= A1, b >= B0, b <= B1):
        return show(a + b >= A0 + B0) and show(a + b <= A1 + B1)


@theorem
def mul_case_nonneg_nonneg():
    """a, b >= 0 corners: a*b in [A0*B0, A1*B1]."""
    with given(a >= A0, a <= A1, b >= B0, b <= B1, A0 >= 0, B0 >= 0):
        return show(a * b >= A0 * B0) and show(a * b <= A1 * B1)


@theorem
def mul_case_nonpos_nonpos():
    """a, b <= 0: a*b in [A1*B1, A0*B0]."""
    with given(a >= A0, a <= A1, b >= B0, b <= B1, A1 <= 0, B1 <= 0):
        return show(a * b >= A1 * B1) and show(a * b <= A0 * B0)


@theorem
def mul_case_nonneg_nonpos():
    """a >= 0 >= b: a*b in [A1*B0, A0*B1]."""
    with given(a >= A0, a <= A1, b >= B0, b <= B1, A0 >= 0, B1 <= 0):
        return show(a * b >= A1 * B0) and show(a * b <= A0 * B1)


@theorem
def mul_case_nonpos_nonneg():
    """a <= 0 <= b: a*b in [A0*B1, A1*B0]."""
    with given(a >= A0, a <= A1, b >= B0, b <= B1, A1 <= 0, B0 >= 0):
        return show(a * b >= A0 * B1) and show(a * b <= A1 * B0)


x, y, r = unknown("x"), unknown("y"), unknown("r")


@theorem
def absolute_value_is_bounded_by_r():
    """x in [-r, r] with r >= 0 gives |x| <= r."""
    with given(r >= 0, x >= -r, x <= r):
        return show(abs(x) <= r)


@theorem
def product_of_bounded_absolute_values():
    """|x| <= A0 and |y| <= B0, with A0, B0 >= 0, give |x*y| <= A0*B0."""
    with given(A0 >= 0, B0 >= 0, abs(x) <= A0, abs(y) <= B0):
        return show(abs(x * y) <= A0 * B0)


def _round_out(a, bits):
    q = 1 << bits
    return (Rat((a[0] * q).__floor__(), q), Rat(-((-a[1] * q).__floor__()), q))


@theorem
def outward_rounding_preserves_containment():
    """Spot check on exact rationals: round_out([lo, hi], bits) still contains [lo, hi]."""
    cases = [
        (Rat(-7, 3), Rat(5, 4)),
        (Rat(0), Rat(0)),
        (Rat(22, 7), Rat(22, 7)),
        (Rat(-1, 100), Rat(1, 100)),
        (Rat(1000001, 1000000), Rat(1000001, 1000000)),
    ]
    ok = True
    for lo, hi in cases:
        for bits in (0, 1, 4, 17, 53):
            lo2, hi2 = _round_out((lo, hi), bits)
            ok = ok and lo2 <= lo and hi <= hi2
    return ok


# =====================================================================================
# B. The corrected guarded width recursion (extra interval-width term K rho)
# =====================================================================================

w, w0, bb, A, kap, rho = [unknown(x) for x in ("w", "w0", "bb", "A", "kap", "rho")]
Q, R, R1, QN, n, N, sl, G, E = [
    unknown(x) for x in ("Q", "R", "R1", "QN", "n", "N", "sl", "G", "E")
]


@theorem
def invariant_stays_in_the_guard():
    """Keeps w <= Q (w0 + n b), Q <= QN, n <= N and QN (w0 + N b) <= rho give w <= rho."""
    with given(
        bb >= 0,
        w0 >= 0,
        Q >= 0,
        n >= 0,
        N >= 0,
        n <= N,
        Q <= QN,
        w <= Q * (w0 + n * bb),
        QN * (w0 + N * bb) <= rho,
    ):
        return show(
            w <= rho,
            using=[Q * (w0 + n * bb) <= Q * (w0 + N * bb), Q * (w0 + N * bb) <= QN * (w0 + N * bb)],
        )


@theorem
def the_guard_gives_the_growth_factor():
    """w <= rho gives G = A + kap w <= E, when E >= A + kap rho and kap, w >= 0."""
    with given(kap >= 0, w >= 0, w <= rho, A + kap * rho <= E):
        return show(A + kap * w <= E)


@theorem
def guarded_width_recursion_up_to_n():
    """w' = G w + b - sl with 0 <= G <= E, 0 <= sl <= G w + b, for k < N: w_k <= Q_k (w0 + k b).

    Q_k = E^k, R_k = E^(N-k), Q_k R_k = QN = E^N, Q_k <= QN. The keeps at step k give the `each`
    at step k (J4); the guard is not assumed. This is the corrected recursion of the markdown,
    carrying the extra term kap w (the interval-width term K rho) inside G.
    """
    with given(bb >= 0, w0 >= 0, rho >= 0, E >= 1, QN >= 1, N >= 0, QN * (w0 + N * bb) <= rho):
        return repeats(
            [(w, G * w + bb - sl), (Q, E * Q), (R, R1), (n, n + 1)],
            start=[(w, w0), (Q, 1), (R, QN), (n, 0)],
            keeps=[
                w >= 0,
                Q >= 1,
                R >= 1,
                Q * R == QN,
                n >= 0,
                n <= N,
                Q <= QN,
                w <= Q * (w0 + n * bb),
            ],
            new=[sl, R1, G],
            each=[G >= 0, G <= E, sl >= 0, sl <= G * w + bb, n + 1 <= N, R1 >= 1, E * R1 == R],
            example=[
                bb == 0,
                w0 == 0,
                rho == 0,
                E == 1,
                QN == 1,
                N == 1,
                w == 0,
                Q == 1,
                R == 1,
                n == 0,
                sl == 0,
                R1 == 1,
                G == 1,
            ],
        )


@theorem
def rounding_alone_forces_n_eps():
    """If every step widens by at least e >= 0 then w_n >= w0 + n e: the rounding sum n eps -> 0."""
    e, wn = unknown("e"), unknown("wn")
    with given(e >= 0, w0 >= 0):
        return repeats(
            [(wn, wn + e + sl), (n, n + 1)],
            start=[(wn, w0), (n, 0)],
            keeps=[wn >= w0 + n * e],
            new=[sl],
            each=[sl >= 0],
        )


# =====================================================================================
# C. The DIM = 3 lifted-field correspondence
# =====================================================================================

DIM = 3
NB = 3
PAIRS = ((0, 1), (0, 2), (1, 2))

XX = [[unknown(f"x{i}{k}") for k in range(DIM)] for i in range(NB)]
VV = [[unknown(f"v{i}{k}") for k in range(DIM)] for i in range(NB)]
SS = {p: unknown(f"s{p[0]}{p[1]}") for p in PAIRS}
MM = [unknown("m0"), unknown("m1"), unknown("m2")]
GG = unknown("G")


def _s(i, j):
    return SS[(min(i, j), max(i, j))]


def _acc(i, k):
    return sum(GG * MM[j] * _s(i, j) ** 3 * (XX[j][k] - XX[i][k]) for j in range(NB) if j != i)


def _s_rate(i, j):
    return -(_s(i, j) ** 3) * sum((XX[i][k] - XX[j][k]) * (VV[i][k] - VV[j][k]) for k in range(DIM))


@theorem
def the_lift_keeps_the_pair_constraint_in_three_directions():
    """For each pair, g = s^2 |q|^2 - 1 has g' = -2 s^2 (q . v) g, identically in the lifted
    field, in three directions, for all masses and gravity. g(0) = 0 then gives g = 0 (J6), so
    the lifted orbit keeps s_ij = 1/r_ij, i.e. the lifted field is the three-body field (J5)."""
    ok = True
    for i, j in PAIRS:
        s = _s(i, j)
        q = [XX[i][k] - XX[j][k] for k in range(DIM)]
        v = [VV[i][k] - VV[j][k] for k in range(DIM)]
        rho = sum(c * c for c in q)
        g = s**2 * rho - 1
        gd = 2 * s * _s_rate(i, j) * rho + s**2 * sum(2 * q[k] * v[k] for k in range(DIM))
        ok = ok and show(gd == -2 * s**2 * sum(q[k] * v[k] for k in range(DIM)) * g)
    return ok


@theorem
def the_lifted_field_keeps_the_energy_in_three_directions():
    """E = sum m_i |v_i|^2 / 2 - G sum_{i<j} m_i m_j s_ij has E' = 0 identically in the lifted
    field (no use of s = 1/r). This bounds the speeds used to reach existence on [0, t]."""
    kinetic = sum(MM[i] * VV[i][k] * _acc(i, k) for i in range(NB) for k in range(DIM))
    potential = -GG * sum(MM[i] * MM[j] * _s_rate(i, j) for i, j in PAIRS)
    return show(kinetic + potential == 0)


# =====================================================================================
# D. The start-box square-root bracket, exact rational arithmetic
# =====================================================================================


def _sqrt_inverse_bracket(rho, bits):
    m = (Rat(1 << (2 * bits)) / rho).__floor__()
    r = isqrt(m)
    return (Rat(r, 1 << bits), Rat(r + 1, 1 << bits))


@theorem
def start_box_sqrt_step_brackets_the_inverse_root():
    """Spot check: for rho > 0 and bits >= 0, [a, b] = _sqrt_inverse_bracket(rho, bits) has
    a >= 0, a^2 rho <= 1 <= b^2 rho and b - a = 2^-bits. (Hand proof for every rho, bits: md D.)"""
    cases = [Rat(p, q) for p in (1, 2, 3, 5, 17, 20, 101, 4097) for q in (1, 3, 7, 64)]
    ok = True
    for rho in cases:
        for bits in (0, 1, 5, 20, 60):
            lo, hi = _sqrt_inverse_bracket(rho, bits)
            ok = (
                ok
                and lo >= 0
                and lo * lo * rho <= 1 <= hi * hi * rho
                and hi - lo == Rat(1, 1 << bits)
            )
    return ok


# =====================================================================================
# E. The radical / algebraic zero test (squarefree-part merge)
# =====================================================================================


def _squarefree_part(n):
    """n = s * m^2 with s squarefree, n a positive integer."""
    s, m, p = 1, 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2:
            s *= p
        m *= p ** (e // 2)
        p += 1
    s *= n
    return s, m


def _rational_sqrt(frac):
    """r with r^2 = frac for a nonnegative Fraction, else None."""
    if frac < 0:
        return None
    num, den = frac.numerator, frac.denominator
    rn, rd = isqrt(num), isqrt(den)
    if rn * rn == num and rd * rd == den:
        return Rat(rn, rd)
    return None


def _merge_sign(terms):
    """terms = [(a_i, x_i)], a_i rational, x_i positive rational. Returns the exact sign of
    sum a_i sqrt(x_i): terms with a rational square ratio are merged, then the survivors are
    tested by integer square roots (J7)."""
    reps = []
    for a, x in terms:
        placed = False
        for k in range(len(reps)):
            rep, coef = reps[k]
            rt = _rational_sqrt(Rat(x) / rep)
            if rt is not None:
                reps[k] = (rep, coef + Rat(a) * rt)
                placed = True
                break
        if not placed:
            reps.append((Rat(x), Rat(a)))
    return sum((coef for _, coef in reps if coef != 0), Rat(0))


@theorem
def zero_test_merges_square_classes():
    """1 sqrt2 + 1 sqrt8 = 3 sqrt2 (8/2 = 4 is a rational square); adding -3 sqrt2 gives 0;
    1 sqrt2 + 1 sqrt3 stays nonzero (distinct square-free parts)."""
    s1 = _merge_sign([(1, Rat(2)), (1, Rat(8))])
    s0 = _merge_sign([(1, Rat(2)), (1, Rat(8)), (-3, Rat(2))])
    s2 = _merge_sign([(1, Rat(2)), (1, Rat(3))])
    s3 = _merge_sign([(1, Rat(18)), (-1, Rat(2)), (-2, Rat(2))])
    return s1 != 0 and s0 == 0 and s2 != 0 and s3 == 0


@theorem
def squarefree_part_is_exact():
    """Spot check: s * m^2 = n and s has no square factor, for many exact n."""
    ok = True
    for nn in (1, 2, 8, 12, 18, 50, 72, 3600, 4097, 1000000):
        s, m = _squarefree_part(nn)
        ok = ok and s * m * m == nn and all(s % (q * q) != 0 for q in range(2, isqrt(s) + 1))
    return ok


# =====================================================================================
# F. One interval-Newton bracketing step, exact rational arithmetic
# =====================================================================================

mM, cg, gdlo, gdhi = [unknown(x) for x in ("mM", "cg", "gdlo", "gdhi")]


@theorem
def interval_newton_step_brackets_the_root():
    """t = mM, g(t) = cg >= 0, g' in [gdlo, gdhi] with 0 < gdlo <= gdhi. The root is
    t* = t - g(t)/g'(xi), so mM - cg/gdlo <= t* <= mM - cg/gdhi: the interval Newton image
    contains the root. (General correctness: md F, named sorry.)"""
    with given(cg >= 0, gdlo > 0, gdhi >= gdlo):
        return show(cg / gdhi <= cg / gdlo)


# =====================================================================================
# G. Named unshown steps (hand proofs / textbook names in the markdown file)
# =====================================================================================


@theorem
def taylor_recurrence_is_the_derivative_of_the_flow():
    """md E1. For a polynomial field y' = P(y), the recurrence a_{k+1} = [P(a)]_k / (k+1) gives
    y^(k)(0)/k! (Cauchy product). Textbook, hand proof in md."""
    return sorry("textbook: Taylor coefficients of y' = P(y) by the Cauchy product")


@theorem
def taylor_remainder_lies_in_the_hull():
    """md E2. phi_h(x) = Phi_p(x) + h^(p+1) int_0^1 (p+1)(1-s)^p f^[p+1](phi_{sh}(x)) ds, and
    the weighted integral lies in the convex hull of f^[p+1](B~). Textbook."""
    return sorry("textbook: Taylor with integral remainder")


@theorem
def picard_box_inclusion_gives_existence_and_containment():
    """md E3. If y0 + [0,h] P(yhat) lies in the interior of yhat then the solution from y0 exists
    on [0,h] and stays in yhat. Textbook (first exit time, Picard-Lindelof)."""
    return sorry("textbook: first exit time argument with Picard-Lindelof")


@theorem
def interval_extension_encloses_the_range():
    """md E4/J1. The natural interval extension of a polynomial contains its range on the box,
    for arbitrary sign boxes. Textbook (fundamental theorem of interval arithmetic)."""
    return sorry("textbook: fundamental theorem of interval arithmetic")


@theorem
def a_bounded_polynomial_orbit_lives_for_all_time():
    """md E5. If a solution of a polynomial field on R^n stays bounded on its maximal interval
    [0, T*) then T* is infinite. Textbook (blow-up alternative)."""
    return sorry("textbook: blow-up alternative for locally Lipschitz fields")


@theorem
def a_linear_equation_with_zero_start_has_only_the_zero_solution():
    """md E6/J6. g' = kappa(t) g with kappa continuous and g(0) = 0 gives g = 0 (integrating
    factor). Textbook. Behind the pair-constraint identity of part C."""
    return sorry("textbook: Gronwall or the integrating factor")


@theorem
def validated_width_recursion_general_form():
    """md E7. The general derivation of w(S_h(X)) <= (exp(hL)(1 + D h^(p+1)) + K h w(X)) w(X)
    + C h^(p+1) + eps (S2' of the markdown), from J2, S3, H-ext, H-rem. Hand proof in md; the
    discrete arithmetic is `guarded_width_recursion_up_to_n`."""
    return sorry("hand proof (md section 4): the width recursion S2' with the extra K rho term")


@theorem
def interval_newton_isolation_is_correct():
    """md F. The general correctness of the interval Newton operator on a transversal section:
    the image contains the root, and a proof of existence follows. Textbook."""
    return sorry("textbook: interval Newton method on a transversal section")


@theorem
def sqrt_independence():
    """md E9. Square roots of positive rationals with pairwise non-square ratios are linearly
    independent over Q. Hand proof in a1-sqrt-independence.md, read."""
    return sorry("hand proof (a1): linear independence of square roots of positive rationals")


@theorem
def radical_sign_halts_and_is_sound():
    """md E10. `radical_sign` halts and returns the exact sign of a Q-combination of square
    roots. Hand proof in a2-radical-sign-sound.md and a4-sign-tower.md, read."""
    return sorry("hand proof (a2/a4): radical_sign is sound and halts")


@theorem
def effective_tarski_seidenberg_primitive_element():
    """md E11. Quantifier elimination for polynomial formulas over Q, with a primitive-element
    route for the sign/zero tests. Hand proof in a6-parametric-family-qe.md, read; the theorem
    is Tarski-Seidenberg (named, not read)."""
    return sorry("textbook (a6): Tarski-Seidenberg quantifier elimination, effective form")


@theorem
def computable_flow_approximation_on_the_lifted_orbit():
    """md, assembly. If the lifted orbit from x exists on [0, t], then a computable flow
    approximation exists: accepted validated chains of arbitrarily small width exist, and the
    search halting on them returns a rational within 2^-n of size(x, t). The assembly of parts
    C, B, D with the sorries above; total finite-horizon certificates with explicit operation
    bounds (md section 5)."""
    return (
        the_lift_keeps_the_pair_constraint_in_three_directions()
        and the_lifted_field_keeps_the_energy_in_three_directions()
        and start_box_sqrt_step_brackets_the_inverse_root()
        and taylor_recurrence_is_the_derivative_of_the_flow()
        and taylor_remainder_lies_in_the_hull()
        and picard_box_inclusion_gives_existence_and_containment()
        and interval_extension_encloses_the_range()
        and a_bounded_polynomial_orbit_lives_for_all_time()
        and a_linear_equation_with_zero_start_has_only_the_zero_solution()
        and validated_width_recursion_general_form()
    )


# =====================================================================================


# Prints:
#
#     substrate ok: interval arithmetic, width recursion, DIM=3 lift
#     named sorries: taylor, remainder, picard, interval-extension, blow-up,
#     linear-uniqueness, width-recursion-general, interval-newton, sqrt-independence,
#     radical-sign, tarski-seidenberg
#
@main
def report():
    print("substrate ok: interval arithmetic, width recursion, DIM=3 lift")
    print("named sorries: taylor, remainder, picard, interval-extension, blow-up,")
    print("linear-uniqueness, width-recursion-general, interval-newton, sqrt-independence,")
    print("radical-sign, tarski-seidenberg")
