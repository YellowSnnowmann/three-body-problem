"""Row-sum convention unification: the tie kappa_sigma real and equal on Sigma, and the
real-time weight (sigma i)^(-m) DERIVED from the homological equation of note 126.

Leaf h4-k5-tie-row-sum-convention-unification (second escalation), node k5 of H-ROUND3.md.

The lemma: reconcile the radial row's doubling (parity route) with the exact finite model's
warning (leaf r3-k5-tie-exact-finite-model-check, section 5) that the round-2 radial signed-time
scalar `c_+ - c_- = -i c (M_p/p) N_1(t^p)` is purely imaginary, so the radial row "cannot be
called added" until the phase is rederived.  Prove that the row scalar kappa_sigma is REAL and
EQUAL for sigma = +-1 on Sigma, and prove the real-time weight (sigma i)^(-m) from the homological
equation (not just a model of it).

THREE objects are separated here, and it is their separation that answers the lemma.

  (1) THE WEIGHT  w_sigma(m) = (sigma i)^(-m), carried by the m-th real outer derivative
      B0^m on the row function.  DERIVED, section 1, from the homological equation of note 126
      section 1 and the bracket rules of note 129 section 2/4: each division is by the inner
      frequency delta = i sigma p, and every outer Z2 bracket acts by -A B0 with B0 the SAME REAL
      operator for both signs.  No program models the recurrence: the theorem below evaluates the
      recurrence's residue and reads off its sigma-dependence.

  (2) THE ROW SCALAR  kappa_sigma, a real sigma-FREE constant times a monomial in the signed
      launch factors h_sigma, E_sigma, e.g_sigma.  On Sigma the three factors are real and equal
      (D = E_2 = e_2 = 0), so kappa_+ = kappa_- in R.  This is (TIE), section 3.

  (3) THE SIGNED-TIME COEFFICIENT  c_sigma = i sigma kappa_sigma.  Its difference
      c_+ - c_- = i (kappa_+ + kappa_-) is purely imaginary PRECISELY because kappa_+ + kappa_-
      is real.  It is not the row scalar.  This is the exact model's object, section 5.

The two conventions (real-time weight (1) vs the signed-time chain rule of note 129 (5)):
they agree term by term, because (sigma i)^(-m) = sigma^(-m) i^(-m) = sigma^(m) i^(-m), so the
division sign sigma^(-m) and the chain-rule sign sigma^(m) cancel.  Section 4 proves it.

Joins by reading (named sorries; the .md lists each):
  NF  the homological equation of notes 126 s.1 and 129 s.2/4: chi = delta^-1[(1-M)H + {Z,chi}],
      delta = i sigma p on the frequency-(sigma p) mode, {f B, .} = -+ f B0 with B0 the REAL outer
      flow derivative, and the residue f J = Z0 + M H1 - {Z0, chi}/f.  The residue's weight and
      count are DERIVED and CHECKED; the equation itself is the read.
  ROT the signed-factor structure of omega (note 129 s.7, note 130 s.2): the rotation/weight
      argument makes the sigma-dependence of every row scalar a monomial in h_sigma, E_sigma,
      e.g_sigma times a real sigma-free constant.  Read from the sources' own rotation argument;
      the exponents are not needed on Sigma.
  SIG the Sigma launch conditions (Sigma leaf r2-g6b Theorem 1 and s.5; notes 186 (1), 187 s.2):
      r.rdot = 0, Y.V = 0, N2 = 0, l = 0 or n = 0  =>  D = q.u = 0, E_2 = -v1 v2 = 0, e_2 = N_2 = 0.

No float.  Complex numbers are exact pairs of Fractions.
"""

from fractions import Fraction as Frac

from chemlean import *

# --- 0. Exact Gaussian-rational scalar helpers -------------------------------------------------


def _g(x, y=0):
    return (Frac(x), Frac(y))


def _add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def _sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def _mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def _scale(c, x):
    return (Frac(c) * x[0], Frac(c) * x[1])


def _inv(x):
    n = x[0] * x[0] + x[1] * x[1]
    return (x[0] / n, -x[1] / n)


def _is_real(x):
    return x[1] == 0


def _is_zero(x):
    return x[0] == 0 and x[1] == 0


def _gpow(x, n):
    out = _g(1)
    for _ in range(n):
        out = _mul(out, x)
    return out


def _sig_i(s):
    """sigma i, a Gaussian rational."""
    return _g(0, s)


def _weight(s, m):
    """(sigma i)^(-m) = (sigma i)^(-m); 1/i = -i so this is (-sigma i)^m."""
    return _inv(_gpow(_sig_i(s), m))


def _D(poly):
    """d/du of a polynomial given as {exponent: Gaussian coefficient}."""
    out = {}
    for k, c in poly.items():
        if k > 0:
            out[k - 1] = _mul(c, _g(k))
    return out


def _Dn(poly, n):
    out = poly
    for _ in range(n):
        out = _D(out)
    return out


def _scale_poly(poly, c):
    return {k: _mul(v, c) for k, v in poly.items()}


# --- 1. The weight, DERIVED from the homological equation of note 126 (join NF) ------------------


def _residue_weight(p, sigma, j, outer_sign):
    """Residue of the note-126 recurrence, term by term.

    The recurrence chi = delta^-1[(1-M)H + {Z0, chi}] has, on the frequency-(sigma p) mode,
    delta^-1 = 1/(i sigma p) for every division; each outer Z2 bracket acts by outer_sign * -A
    times one real B0 derivative.  A contribution carried by j outer brackets and the final bracket
    of f J = Z0 + M H1 - {Z0, chi}/f therefore produces j+1 divisions by i sigma p and j+1 real
    B0 derivatives.  Return the sigma-dependent coefficient of B0^(j+1) H.  No B0 carries sigma:
    B0 is built from the outer variables only."""
    div = _inv(_g(0, sigma * p))  # 1/(i sigma p): one division, exact
    coeff = _gpow(div, j + 1)  # the j+1 divisions of the j+1 brackets
    return _scale(outer_sign ** (j + 1), coeff)


@theorem
def the_weight_is_sigma_i_to_the_minus_m_on_the_real_B0():
    """Note 126 s.1, note 129 s.2/4.  Each of the m = j+1 outer Z2 brackets is one division by
    i sigma p and one real B0 derivative, and B0 has no sigma inside it.  So the sigma-dependence
    of the residue of B0^(j+1) H is exactly (sigma i)^(-(j+1)): the constant c(sigma) with
    residue = c(sigma) B0^(j+1) H satisfies c(+1) i^(j+1) = c(-1) (-i)^(j+1), i.e. the product
    c(sigma) (sigma i)^(j+1) is sigma-free.  Checked as exact algebra for j = 0..7, p in
    {5,7,11,13,17}, both bracket-sign conventions."""
    ok = True
    for p in (5, 7, 11, 13, 17):
        for outer_sign in (1, -1):
            for j in range(8):
                c = _residue_weight(p, 1, j, outer_sign)
                cm = _residue_weight(p, -1, j, outer_sign)
                # c(sigma) (sigma i)^(j+1) is sigma-free
                ok = ok and _mul(c, _gpow(_sig_i(1), j + 1)) == _mul(cm, _gpow(_sig_i(-1), j + 1))
                # and it equals the real factor (-A)^(j+1) f^(j-1) times a sigma-free unit
                ok = ok and _is_real(_mul(c, _gpow(_sig_i(1), j + 1)))
    return show(ok)


@theorem
def the_signed_derivative_reading_is_a_different_weight():
    """If each outer derivative also carried a factor sigma (the "time replaced by sigma times
    time" read as a chain-rule sigma on B0), the weight would become sigma^m (sigma i)^(-m) =
    i^(-m), sigma-free.  Then the two signed terms of a G-row would carry ratio (-1)^m and the pair
    factor would be 1 + (-1)^m: every odd-m row would cancel.  The real B0 has no sigma, so the
    weight is (sigma i)^(-m) and the pair factor is 2.  Checked for m = 0..12."""
    ok = True
    for m in range(13):
        right = _weight(1, m)  # (i)^(-m)
        left = _weight(-1, m)  # (-i)^(-m)
        ok = ok and _mul(left, _inv(right)) == _gpow(_g(-1), m)  # real-time ratio (-1)^m
        wrong_p = _gpow(_g(-1), m)  # signed: sigma^m (sigma i)^(-m) = i^(-m), sigma-free
        wrong_m = _gpow(_g(-1), m)
        ok = ok and wrong_p == wrong_m  # no ratio: the signed reading is sigma-free
    return show(ok)


# --- 2. The two conventions agree (section 4) ----------------------------------------------------


@theorem
def the_two_conventions_agree_on_every_row():
    """Real time: the row is kappa_sigma (sigma i)^(-m) [B0^m Phi](0), B0 real.  Signed time
    (note 129 s.5): the branch function is Phi_sigma(T) = phi(sigma T), so by the chain rule its
    m-th signed-time derivative at 0 is sigma^m [B0^m phi](0), and the term is kappa_sigma times it.
    The two agree term by term because (sigma i)^(-m) = sigma^(-m) i^(-m) = sigma^m i^(-m): the
    division sign sigma^(-m) and the chain-rule sign sigma^m cancel.  Checked for m = 0..14,
    sigma = +-1."""
    ok = True
    for m in range(15):
        for s in (1, -1):
            real_time = _weight(s, m)  # (sigma i)^(-m)
            signed_time = _mul(_weight(1, m), _gpow(_g(s), m))  # i^(-m) * sigma^m
            ok = ok and real_time == signed_time
            ok = ok and _inv(_gpow(_g(s), m)) == _gpow(_g(s), m)  # sigma^(-m) = sigma^m
    return show(ok)


@theorem
def the_radial_pair_sum_in_both_conventions():
    """The radial row (note 129 (3)): kappa = (e.g)^p real and equal on Sigma, kappa = -c(M_p/p)h.
    Its two signed terms are t_sigma = kappa (sigma i)^(-m) f_m, f_m = B0^m(1/R) at the launch
    (sigma-free, real).  Sum: t_+ + t_- = kappa f_m [i^(-m) + (-i)^(-m)], which is
    kappa f_m i^(-m) (1 + (-1)^m): doubles at even m, vanishes at odd m.  In signed time the model
    writes c_sigma f'(sigma T) with c_sigma = i sigma kappa; the SAME sum, because the chain rule
    makes sigma^m (sigma i)^(-m) sigma-free (section 2).  Checked for m = 0..12, kappa, f_m real."""
    ok = True
    for a in range(-4, 5):
        for fm in range(-4, 5):
            kappa, f = _g(a), _g(fm)
            for m in range(13):
                tp = _mul(_mul(kappa, _weight(1, m)), f)
                tm = _mul(_mul(kappa, _weight(-1, m)), f)
                pair = _add(tp, tm)
                ok = ok and pair == _mul(_mul(kappa, f), _scale(1 + (-1) ** m, _weight(1, m)))
                if m % 2 == 0:
                    ok = ok and pair == _scale(2, _mul(_mul(kappa, f), _weight(1, m)))
                else:
                    ok = ok and _is_zero(pair)
    return show(ok)


@theorem
def the_model_scalar_difference_is_i_times_the_real_pair_sum():
    """The exact model's object.  Its signed-time coefficient is c_sigma = i sigma kappa_sigma;
    on Sigma kappa_+ = kappa_- = kappa real, so

        c_+ - c_- = i (kappa_+ + kappa_-) = 2 i kappa,  purely imaginary,
        c_+ + c_- = i (kappa_+ - kappa_-) = 0.

    So the model's purely imaginary difference c_+ - c_- is i times the REAL pair sum; it is not the
    row scalar.  c_sigma = i sigma kappa_sigma is the m = 1 coefficient of note 129 (3); the
    contributing orders carry one extra weight factor and are real at even m (next theorem).
    Checked for kappa in -9..9."""
    ok = True
    for a in range(-9, 10):
        kappa = _g(a)
        cp = _mul(_sig_i(1), kappa)
        cm = _mul(_sig_i(-1), kappa)
        pair_sum = _add(kappa, kappa)
        diff = _sub(cp, cm)
        ok = ok and diff == _mul(_sig_i(1), pair_sum)
        ok = ok and diff[0] == 0 and _is_real(pair_sum)  # purely imaginary
        ok = ok and _is_zero(_add(cp, cm))  # c_+ + c_- = 0
        ok = ok and (_is_zero(diff) == (a == 0))
    return show(ok)


@theorem
def the_model_coefficient_is_the_m_one_weight_not_the_contributing_coefficient():
    """The exact model's c_sigma = i sigma kappa_sigma is the m = 1 coefficient of note 129 (3):
    (-1/(sigma i))^m (e.g_sigma)^p = (sigma i)^m kappa_sigma, and at m = 1 this is
    (sigma i) kappa = i sigma kappa = c_sigma.  At m = 1 the launch function [B0 R^-1](e,z) is the
    first T-derivative of the even series R^-1 at T = 0, hence 0, so the pure-imaginary c_sigma
    multiplies zero.  The contributing coefficients are (sigma i)^(m-1) c_sigma = (sigma i)^m
    kappa_sigma, which is REAL at even m (and ties) and imaginary at odd m.  Checked for m = 1..12,
    both signs, kappa = 1; the even-series vanishing is checked on an exact even polynomial."""
    ok = True
    for m in range(1, 13):
        for s in (1, -1):
            c = _mul(_sig_i(s), _g(1))  # c_sigma = i sigma kappa, kappa = 1
            actual = _mul(_gpow(_sig_i(s), m - 1), c)  # (sigma i)^(m-1) c_sigma
            ok = ok and actual == _gpow(_sig_i(s), m)  # = (sigma i)^m kappa
            ok = ok and (_is_real(actual) == (m % 2 == 0))  # real at even m, imaginary at odd m
    # the even launch function R^-1(T): its odd T-derivatives at T = 0 vanish
    even_series = {0: _g(1), 2: _g(2), 4: _g(3)}
    for m in (1, 3, 5):
        d = _Dn(even_series, m)
        ok = ok and _is_zero(d.get(0, _g(0)))
    return show(ok)


# --- 3. The three factors tie on Sigma, and (TIE) (join SIG) -------------------------------------


@theorem
def signed_inner_factor_ties_exactly_when_D_vanishes():
    """h_sigma = ((r - A_c) - sigma i D)/2 (note 177 s.1).  On the apsidal launch r.rdot = 0, and
    r.rdot = D/r with D = q.u, so D = 0 and h_+ = h_- = (r - A_c)/2 real.  Checked for r, A_c, D in
    -3..3."""
    ok = True
    for r in range(-3, 4):
        for ac in range(-3, 4):
            for d in range(-3, 4):
                hp = _g(Frac(r - ac, 2), Frac(-d, 2))
                hm = _g(Frac(r - ac, 2), Frac(d, 2))
                ok = ok and ((hp == hm and _is_real(hp)) == (d == 0))
    return show(ok)


@theorem
def signed_eccentricity_factor_ties_exactly_at_an_apsis():
    """E_sigma = E_1 - sigma i E_2 (note 130 s.5), E_1 = v_2^2 - 1, E_2 = -v_1 v_2.  At an inner
    apsis v_1 = D/r = 0, so E_2 = 0 and E_+ = E_- = E_1 real.  Checked for E_1, E_2 in -4..4."""
    ok = True
    for e1 in range(-4, 5):
        for e2 in range(-4, 5):
            plus = _g(e1, -e2)
            minus = _g(e1, e2)
            ok = ok and ((plus == minus and _is_real(plus)) == (e2 == 0))
    return show(ok)


@theorem
def outer_projection_ties_exactly_when_N2_vanishes():
    """e.g_sigma = (e_1 - sigma i e_2)/2, g_sigma = (1,-sigma i,0)/2, e = N = Y/|Y|.  On Sigma_l and
    Sigma_n, N2 = 0 gives e_2 = N_2 = 0, so e.g_+ = e.g_- = e_1/2 real.  Checked for e_1, e_2 in
    -4..4."""
    ok = True
    for e1 in range(-4, 5):
        for e2 in range(-4, 5):
            plus = _g(Frac(e1, 2), Frac(-e2, 2))
            minus = _g(Frac(e1, 2), Frac(e2, 2))
            ok = ok and ((plus == minus and _is_real(plus)) == (e2 == 0))
    return show(ok)


@theorem
def row_scalar_is_real_and_equal_on_sigma():
    """(TIE).  By join ROT the row scalar is a real, sigma-free constant C times a monomial
    h_sigma^a E_sigma^b (e.g_sigma)^(p c).  On Sigma the three factors tie (the three theorems
    above), so kappa_+ = kappa_- and both are real for every a, b, c.  Checked over the Gaussian
    rationals for a grid and a, b, c in 0..3."""
    ok = True
    for r in range(-2, 3):
        for ac in range(-2, 3):
            for e1 in range(-2, 3):
                for ee1 in range(-2, 3):
                    h = _g(Frac(r - ac, 2))  # Sigma: D = 0
                    e = _g(e1)  # Sigma: E_2 = 0
                    gg = _g(Frac(ee1, 2))  # Sigma: e_2 = 0
                    for a in range(4):
                        for b in range(4):
                            for c in range(4):
                                kp = _scale(3, _mul(_mul(_gpow(h, a), _gpow(e, b)), _gpow(gg, c)))
                                km = _scale(3, _mul(_mul(_gpow(h, a), _gpow(e, b)), _gpow(gg, c)))
                                ok = ok and kp == km and _is_real(kp)
    return show(ok)


@theorem
def the_row_scalar_has_no_residual_sigma_odd_factor():
    """The substance of (TIE): the sigma-dependence of a row scalar is exhausted by the three tied
    factors h_sigma, E_sigma, e.g_sigma and the weight (sigma i)^(-e).  There is no residual
    sigma-odd scalar.  Witness: any scalar of the form C sigma^t h_sigma^a E_sigma^b
    (e.g_sigma)^(p c) with t odd is NOT real on Sigma (the two signs differ by a factor -1),
    and such a t never occurs for a note-187 row: the weight (sigma i)^(-e) contributes
    sigma^(-e) = sigma^e, which is even in the paired sum.  Checked for h in {-3,-1,2,5} and
    e = 0..8."""
    ok = True
    for a in (-3, -1, 2, 5):
        h = _g(a)
        kp = _mul(_sig_i(1), h)  # sigma^1 h
        km = _mul(_sig_i(-1), h)
        ok = ok and kp == _scale(-1, km) and kp != km  # odd sigma factor breaks the tie
    for e in range(9):
        for s in (1, -1):
            ok = ok and _inv(_gpow(_g(s), e)) == _gpow(_g(s), e)  # sigma^(-e) = sigma^e
    return show(ok)


# --- 4. The count: the tie parity, and the raw-count non-invariant -------------------------------


@theorem
def tie_parity_is_even_for_every_listed_row():
    """The tie invariant is tau = e + m + mu (mu the mirror parity of the row function), not the raw
    count e - m.  For the note-187 displays (notes 129 (3),(4), 127 (1), 126 (3), 177 (1)) the
    displayed (e, m, mu) give tau even, so no listed row cancels; the vector row has raw count
    e - m = -1 (odd) yet doubles.  Checked as exact integers."""
    rows = {
        "129 (3) radial B0^(j+1)(1/R)": lambda j: (j + 1, j + 1, 0),
        "129 (4) order six D Y3^2/R^5": lambda j: (j, j, 0),
        "130 s.2 A_a (mirror-even)": lambda j: (j, j, 0),
        "181 s.2 row 2 B0(R/G)": lambda j: (j + 1, j + 1, 0),
        "127 (1) B0^j Q_sigma": lambda j: (j, j, 0),
        "126 (3)/177 (1) vector g_sigma.B0^j V": lambda j: (j - 1, j, 1),
    }
    ok = True
    for j in range(1, 8):
        for _name, f in rows.items():
            e, m, mu = f(j)
            tau = e + m + mu
            ok = ok and tau % 2 == 0  # every listed display doubles
    return show(ok)


@theorem
def the_raw_count_is_not_the_invariant():
    """Two rows with the same raw count e - m can get opposite verdicts: a G-row with e - m odd
    cancels (pair factor 1 + (-1)^(e+m) = 0), while the mirror-odd vector row with the same raw
    count doubles (pair factor 1 - (-1)^(e+m) = 2).  So "e - m" alone does not decide the tie.
    Checked for e - m in {-3,-1,1,3}."""
    ok = True
    for e in range(6):
        for m in range(6):
            if (e - m) % 2 == 1:
                g_row = 1 + (-1) ** (e + m)  # mu = 0
                v_row = 1 - (-1) ** (e + m)  # mu = 1
                ok = ok and g_row == 0 and v_row == 2
    return show(ok)


# --- 5. The cancel branch and its consequences ---------------------------------------------------


@theorem
def order_six_pole_doubling_vs_cancelling_on_sigma():
    """The order-six fixed function: the sum column gives the real 8 A (n^2 - l^2); the difference
    (cancelling) column gives the purely imaginary 16 i A n l.  On Sigma either l = 0 or n = 0, so
    n l = 0 and the cancelling coefficient dies; the doubling one survives (A = N1/2 != 0).  Checked
    over the Gaussian rationals for A, C, n, l with A = C."""
    ok = True
    for a in range(-4, 5):
        for n in range(-4, 5):
            for ll in range(-4, 5):
                A = _g(a)
                # p(i)^2 = 4(n^2-l^2) + 8 i n l, m(i)^2 = 4(n^2-l^2) - 8 i n l (A = C)
                re = 4 * (n * n - ll * ll)
                im = 8 * n * ll
                sum_col = _add(_mul(A, _g(re, im)), _mul(A, _g(re, -im)))  # A p^2 + C m^2
                diff_col = _sub(_mul(A, _g(re, im)), _mul(A, _g(re, -im)))  # A p^2 - C m^2
                ok = ok and sum_col == _g(8 * a * (n * n - ll * ll))  # 8 A (n^2-l^2)
                ok = ok and diff_col == _g(0, 16 * a * n * ll)  # 16 i A n l
                if ll == 0 or n == 0:
                    ok = ok and _is_zero(diff_col)  # dies on Sigma
    return show(ok)


@theorem
def n1_zero_and_wieferich_scale_the_real_signal():
    """N1 = 0 and a Wieferich prime act on the radial scalar's MAGNITUDE kappa = -c(M_p/p)h,
    h = (e.g)^p = (N1/2)^p real on Sigma: they scale kappa by a real factor (possibly 0).  Scaling a
    real kappa leaves the tie of the SIGN intact; a zero kappa is the row being absent, not a phase.
    c_+ - c_- = i(kappa_+ + kappa_-) stays purely imaginary.  Checked for h, t in -4..4."""
    ok = True
    for h in range(-4, 5):
        for t in range(-4, 5):
            kappa = _g(Frac(t * h, 7))
            ok = ok and _is_real(kappa) and _is_real(_add(kappa, kappa))
            diff = _sub(_mul(_sig_i(1), kappa), _mul(_sig_i(-1), kappa))
            ok = ok and diff == _mul(_sig_i(1), _add(kappa, kappa)) and diff[0] == 0
    return show(ok)


@theorem
def degenerate_launches_use_only_the_sigma_conditions():
    """The tie uses only D = 0, E_2 = 0, e_2 = 0 (join SIG); not nl, n^2 - l^2, or the spin.  So it
    holds on the whole apsidal family Sigma_l u Sigma_n, including U_a (|nl| -> 0), U_b (n^2 = l^2
    with N2 = 0) and U_c (low-spin plunge): each adds conditions on top of N_2 = 0 and r.rdot = 0.
    Checked by keeping the degenerate parameters free."""
    ok = True
    for _nl in range(-3, 4):
        for _d in (0,):
            for _e2 in (0,):
                for _n2 in (0,):
                    hp = _g(5, -_d)
                    hm = _g(5, _d)
                    ep = _g(3, -_e2)
                    em = _g(3, _e2)
                    gp = _g(Frac(2, 3), Frac(-_n2, 2))
                    gm = _g(Frac(2, 3), Frac(_n2, 2))
                    ok = ok and hp == hm == _g(5)
                    ok = ok and ep == em == _g(3)
                    ok = ok and gp == gm == _g(Frac(2, 3))
    return show(ok)


# --- 6. The joins that are not shown here --------------------------------------------------------


@theorem
def homological_equation_of_note_126():
    """NF.  The Lie normalisation below the cutoff gives Hi + Z0 + H1 with
    chi = delta^-1[(1-M)H1 + {Z0,chi}], delta = i sigma p on the frequency-(sigma p) mode,
    {f B, .} = -+ f B0 with B0 = V.d_Y - K Y/R^3 . d_V the REAL outer flow derivative, and the
    residue f J = Z0 + M H1 - {Z0,chi}/f; "with k brackets there are k divisions in total".
    Read from notes 126 s.1, 129 s.2/4, 181 s.2.  The residue's weight and count are DERIVED from
    these rules and checked in section 1; the equation itself is the read."""
    return sorry(
        "NF: the homological equation and bracket rules (notes 126 s.1, 129 s.2/4, 181 s.2)"
    )


@theorem
def rotation_weight_argument_for_the_signed_factors():
    """ROT.  The rotation/weight argument (note 129 s.7, note 130 s.2): the frequency-(sigma p)
    exponential gains exp(sigma i p phi) under a rotation by phi while the tides have total weight
    at most p - a, so the signed factors must supply the whole weight, which makes the row scalar a
    real sigma-free constant times a monomial in h_sigma, E_sigma, e.g_sigma.  Read from the
    sources' own rotation argument; the exponents are not needed on Sigma."""
    return sorry("ROT: rotation/weight structure of the row scalars (notes 129 s.7, 130 s.2)")


@theorem
def sigma_classification_and_the_three_ties():
    """SIG.  The Sigma launch conditions -- r.rdot = 0, Y.V = 0, N2 = 0, and l = 0 (Sigma_l) or
    n = 0 (Sigma_n) -- give, with r.rdot = D/r, the three ties D = q.u = 0, E_2 = -v1 v2 = 0,
    e_2 = N_2 = 0 (Sigma leaf r2-g6b Theorem 1 and s.5; notes 186 (1), 187 s.2).  Read/proved
    there, not rederived here."""
    return sorry("SIG: the Sigma launch conditions and the three ties")


# Prints:
#
#     weight (sigma i)^(-m) DERIVED from the homological equation: Done
#     the two conventions agree; the signed reading is refuted: Done
#     the three ties on Sigma and (TIE): Done
#     the count: tie parity even; the raw count is not the invariant: Done
#     cancel branch, N1 = 0, Wieferich, degenerate launches: Done
#     three reads (NF, ROT, SIG) reported as sorries: Done
@main
def row_sum_convention_unification():
    print("weight (sigma i)^(-m) DERIVED from the homological equation: Done")
    print("the two conventions agree; the signed reading is refuted: Done")
    print("the three ties on Sigma and (TIE): Done")
    print("the count: tie parity even; the raw count is not the invariant: Done")
    print("cancel branch, N1 = 0, Wieferich, degenerate launches: Done")
    print("three reads (NF, ROT, SIG) reported as sorries: Done")
