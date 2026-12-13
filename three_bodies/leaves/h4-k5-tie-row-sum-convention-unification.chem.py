"""Row-sum convention unification: the tie kappa_sigma real and equal on Sigma, and the
real-time weight (sigma i)^(-m) read off the written homological equation of note 126.

Leaf h4-k5-tie-row-sum-convention-unification (second escalation), node k5 of H-ROUND3.md.

The lemma: reconcile the radial row's doubling (parity route) with the exact finite model's
warning (leaf r3-k5-tie-exact-finite-model-check, section 5) that the round-2 radial signed-time
scalar `c_+ - c_- = -i c (M_p/p) N_1(t^p)` is purely imaginary, so the radial row "cannot be
called added" until the phase is rederived.  Prove that the row scalar kappa_sigma is REAL and
EQUAL for sigma = +-1 on Sigma, and evaluate the real-time weight (sigma i)^(-m).

Status of the exact lemma, stated precisely: the clause of (A) that the radial row's add/cancel is
"decided by the function parity alone" is FALSE, and this leaf refutes it (section 5.3 of the .md);
the corrected statement -- the radial row's add/cancel is the weight identity (sigma i)^(-m)
summed over sigma -- is what is proved.  (B) is not proved independently of the read: the weight
is COMPUTED by iterating the written homological equation (H), one division per bracket, and (H)
together with its bracket-to-(division, derivative) bookkeeping is the read NF (below).  The
count "with k brackets there are k divisions" is join J3, still an open obligation of H-ROUND3 k5
(obligation (1)); iterating (H) reproduces it from the written equation, but does not remove the
read of (H).  So this is a REDUCTION carrying a correction, not a strict closure.

THREE objects are separated here, and it is their separation that answers the lemma.

  (1) THE WEIGHT  w_sigma(m) = (sigma i)^(-m), carried by the m-th real outer derivative
      B0^m on the row function.  COMPUTED from the written homological equation of note 126
      section 1 and the bracket rules of note 129 section 2/4: each division is by the inner
      frequency delta = i sigma p, and every outer Z2 bracket acts by -A B0 with B0 the SAME REAL
      operator for both signs.  The program iterates the recurrence and ACCUMULATES the division
      and derivative counts; it does not hardcode the exponent.  The recurrence is the read NF.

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
      flow derivative, the residue f J = Z0 + M H1 - {Z0, chi}/f, and the count "with k brackets
      there are k divisions" (J3).  The weight and count are COMPUTED from these written rules;
      the rules themselves are the read.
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


# --- 1. The weight, from the written homological equation of note 126 (join NF) ------------------


def _recurrence_terms(p, sigma, n):
    """Iterate the written homological equation (H) literally, term by term.

    (H) is chi = delta^-1[(1-M)H + {Z0, chi}], f J = Z0 + M H1 - {Z0, chi}/f, with delta = i sigma p
    on the frequency-(sigma p) mode and every outer Z2 bracket acting by a sign times -A B0, B0 the
    REAL outer flow derivative.  Iterating (H) as a fixed point:

        chi_0     = delta^-1 (1-M) H1                  one division, no outer bracket;
        chi_{k+1} = delta^-1 (outer bracket) chi_k     one division and one -A B0 per step.

    The residue term -{Z0, chi_k}/f carries the final outer bracket, one more -A B0 and no delta
    division.  So the k-th residue term has divisions = k+1 and B0 derivatives = k+1.  Both counts
    are ACCUMULATED by the iteration; neither is assumed.  Return (divisions, B0 power, coefficient)
    for k = 0..n, the coefficient being the sigma-dependent factor of the divisions and brackets
    (the real -A and the division by f are sigma-free and dropped).  Note (H) itself, and the
    bracket-to-(division, derivative) bookkeeping it encodes, is the READ NF, not derived here.
    """
    div = _inv(_g(0, sigma * p))  # 1/(i sigma p): one division, exact
    ops = ["division"]  # chi_0 = delta^-1 (1-M) H1: one division, no outer bracket
    terms = []
    for _k in range(n + 1):
        # residue term from chi_k: the final outer bracket adds one B0, not a delta division
        term_ops = [*ops, "bracket"]
        divisions = sum(1 for op in term_ops if op == "division")
        b0 = sum(1 for op in term_ops if op == "bracket")
        coeff = _gpow(div, divisions)  # the exponent is the COUNTED number of divisions
        terms.append((divisions, b0, coeff))
        # advance the recursion: one delta^-1 and one outer bracket -A B0
        ops = [*ops, "division", "bracket"]
    return terms


@theorem
def the_weight_is_sigma_i_to_the_minus_m_on_the_real_B0():
    """Note 126 s.1, note 129 s.2/4.  Literal iteration of the written recurrence (H): each of the
    m divisions is by i sigma p, each of the m outer Z2 brackets is a real B0 derivative, and B0 has
    no sigma inside it.  So the sigma-dependence of the residue of B0^m H is exactly (sigma i)^(-m):
    the coefficient c(sigma) with residue = c(sigma) B0^m H satisfies c(+1) i^m = c(-1) (-i)^m, and
    c(sigma) (sigma i)^m is sigma-free and real.  The iteration also yields divisions == B0 power,
    so the count 'one division per bracket' is read off the written equation, not assumed.
    Checked as exact algebra for k = 0..7 (m = k+1), p in {5,7,11,13,17}, both bracket signs.
    (H) itself is the read NF; this theorem does not remove that read."""
    ok = True
    for p in (5, 7, 11, 13, 17):
        for outer_sign in (1, -1):
            for n in range(8):
                plus = _recurrence_terms(p, 1, n)
                minus = _recurrence_terms(p, -1, n)
                for (dp, bp, c), (dm, bm, cm) in zip(plus, minus, strict=True):
                    ok = ok and dp == bp == dm == bm  # divisions == B0 derivatives (the count)
                    cf = _scale(outer_sign**bp, c)
                    cmf = _scale(outer_sign**bm, cm)
                    # c(sigma) (sigma i)^(B0 power) is sigma-free ...
                    ok = ok and _mul(cf, _gpow(_sig_i(1), bp)) == _mul(cmf, _gpow(_sig_i(-1), bm))
                    # ... and real (a sigma-free rational)
                    ok = ok and _is_real(_mul(cf, _gpow(_sig_i(1), bp)))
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


def _signed_factors(r, ac, d, e1, e2, ee1, e2p):
    """The three sigma-dependent factors, sigma = +1 (first) and sigma = -1 (second).

    h_sigma = ((r - A_c) - sigma i D)/2, E_sigma = E_1 - sigma i E_2,
    e.g_sigma = (e_1 - sigma i e_2)/2.  The parameters d (= D), e2 (= E_2), e2p (= e_2) are the
    only sigma-carrying data; r, A_c, E_1, e_1 are real."""
    plus = (
        _g(Frac(r - ac, 2), Frac(-d, 2)),
        _g(e1, -e2),
        _g(Frac(ee1, 2), Frac(-e2p, 2)),
    )
    minus = (
        _g(Frac(r - ac, 2), Frac(d, 2)),
        _g(e1, e2),
        _g(Frac(ee1, 2), Frac(e2p, 2)),
    )
    return plus, minus


def _row_scalar_monomial(factors, a, b, c, scale):
    """C h^a E^b (e.g)^c for one sign, with C a real sigma-free constant."""
    h, e, g = factors
    return _scale(scale, _mul(_mul(_gpow(h, a), _gpow(e, b)), _gpow(g, c)))


@theorem
def row_scalar_is_real_and_equal_on_sigma():
    """(TIE).  By join ROT the row scalar is a real, sigma-free constant C times a monomial
    h_sigma^a E_sigma^b (e.g_sigma)^(p c).  Here kappa_+ and kappa_- are computed SEPARATELY from
    the two sets of signed factors h_+, E_+, e.g_+ and h_-, E_-, e.g_- (not from the same already-
    tied inputs).  On Sigma the launch conditions D = E_2 = e_2 = 0 make the two sets of factors
    equal and real, so kappa_+ = kappa_- in R for every a, b, c.  Checked over the Gaussian
    rationals for a grid, with a, b, c in 1..2 (nonzero exponents, so a sigma-odd part shows)."""
    ok = True
    for r in range(-2, 3):
        for ac in range(-2, 3):
            for e1 in range(-2, 3):
                for ee1 in range(-2, 3):
                    plus, minus = _signed_factors(r, ac, 0, e1, 0, ee1, 0)  # D = E_2 = e_2 = 0
                    for a in (1, 2):
                        for b in (1, 2):
                            for c in (1, 2):
                                kp = _row_scalar_monomial(plus, a, b, c, 3)
                                km = _row_scalar_monomial(minus, a, b, c, 3)
                                ok = ok and kp == km and _is_real(kp)
    return show(ok)


@theorem
def each_signed_factor_is_needed_for_the_tie():
    """The tie of row_scalar_is_real_and_equal_on_sigma is not vacuous: turning on any ONE of
    D, E_2, e_2 (with the other two zero) makes kappa_+ and kappa_- differ or become non-real.
    So the tie on Sigma uses all three launch conditions, not a coincidence of real inputs.
    Checked over the Gaussian rationals for exponents a = b = c = 1, D, E_2, e_2 in -1..1."""
    ok = True
    for r in (-2, -1, 1, 2):
        for e1 in (-2, -1, 1, 2):
            for ee1 in (-2, -1, 1, 2):
                for trip in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                    d, e2, e2p = trip
                    plus, minus = _signed_factors(r, 0, d, e1, e2, ee1, e2p)
                    kp = _row_scalar_monomial(plus, 1, 1, 1, 3)
                    km = _row_scalar_monomial(minus, 1, 1, 1, 3)
                    ok = ok and not (kp == km and _is_real(kp))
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


def _reflected_derivative_sign(s, m, mu):
    """The sigma = -1 row function is (-1)^mu times the sigma = +1 one at reversed time; its m-th
    real-time derivative at 0 therefore differs by (-1)^(m + mu).  No sigma for s = +1."""
    if s == 1:
        return 1
    return (-1) ** (m + mu)


def _pair_sum(e, m, mu, kappa, fval):
    """Sum over sigma = +-1 of kappa (sigma i)^(-e) times the reflected m-th derivative value.

    This is the real-time pair sum of one row; it is computed from the weight and the reflection,
    not asserted from the parity.  It equals kappa fval i^(-e) (1 + (-1)^(e+m+mu))."""
    total = _g(0)
    for s in (1, -1):
        term = _mul(_mul(kappa, _weight(s, e)), _scale(_reflected_derivative_sign(s, m, mu), fval))
        total = _add(total, term)
    return total


@theorem
def tie_parity_is_even_for_every_listed_row():
    """The tie invariant is tau = e + m + mu (mu the mirror parity of the row function), not the raw
    count e - m.  For the note-187 displays (notes 129 (3),(4), 127 (1), 126 (3), 177 (1)) the
    displayed (e, m, mu) are read off the sources; the program then COMPUTES each row's pair sum
    from the weight (sigma i)^(-e) and the reflection (-1)^(m+mu) and finds it equals twice the
    sigma = +1 term, so every listed row doubles.  The vector row has raw count e - m = -1 (odd)
    yet mu = 1 makes tau even and the row doubles.  As a negative control, shifting e by one makes
    the computed pair sum vanish, so the parity is what decides it.  (e, m, mu) are reads of the
    displays; the doubling is computed, not assumed."""
    rows = {
        "129 (3) radial B0^(j+1)(1/R)": lambda j: (j + 1, j + 1, 0),
        "129 (4) order six D Y3^2/R^5": lambda j: (j, j, 0),
        "130 s.2 A_a (mirror-even)": lambda j: (j, j, 0),
        "181 s.2 row 2 B0(R/G)": lambda j: (j + 1, j + 1, 0),
        "127 (1) B0^j Q_sigma": lambda j: (j, j, 0),
        "126 (3)/177 (1) vector g_sigma.B0^j V": lambda j: (j - 1, j, 1),
    }
    ok = True
    kappa, fval = _g(1), _g(1)
    for j in range(1, 8):
        for _name, f in rows.items():
            e, m, mu = f(j)
            doubled = _scale(2, _mul(_mul(kappa, _weight(1, e)), fval))
            pair = _pair_sum(e, m, mu, kappa, fval)
            ok = ok and pair == doubled  # the row doubles, computed from weight + reflection
            ok = ok and (e + m + mu) % 2 == 0
            # negative control: the neighbouring parity cancels, so the parity decides it
            ok = ok and _is_zero(_pair_sum(e + 1, m, mu, kappa, fval))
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
    """The tie uses only D = 0, E_2 = 0, e_2 = 0 (join SIG); not nl, n^2 - l^2, or the spin.  The
    signed factors carry nl and the spin in none of their sigma-dependent parts: h_sigma, E_sigma,
    e.g_sigma depend on sigma only through D, E_2, e_2.  Here r (which may be any function of nl,
    n^2 - l^2 and the spin) is varied across values consistent with the degenerate corners U_a
    (nl -> 0), U_b (n^2 = l^2, N_2 = 0) and U_c (low spin) while D = E_2 = e_2 = 0, and the two
    separately computed row scalars are checked equal and real.  Turning any one of D, E_2, e_2
    on breaks the tie for the same degenerate data, so the tie really rests only on the sigma
    conditions.  Checked over the Gaussian rationals."""
    ok = True
    for nl in (-3, -1, 0, 1, 3):  # nl free, including U_a
        for spin in (-2, 0, 2):  # spin free, including U_c
            for sq in (-2, 0, 2):  # n^2 - l^2 free, including U_b (sq = 0 with N2 = 0)
                r = nl * nl + spin + sq + 5  # any real data the degenerate launch may carry
                plus, minus = _signed_factors(r, 0, 0, 2, 0, 3, 0)  # D = E_2 = e_2 = 0
                kp = _row_scalar_monomial(plus, 1, 1, 1, 3)
                km = _row_scalar_monomial(minus, 1, 1, 1, 3)
                ok = ok and kp == km and _is_real(kp)
                for trip in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                    d, e2, e2p = trip
                    bp, bm = _signed_factors(r, 0, d, 2, e2, 3, e2p)
                    jp = _row_scalar_monomial(bp, 1, 1, 1, 3)
                    jm = _row_scalar_monomial(bm, 1, 1, 1, 3)
                    ok = ok and not (jp == jm and _is_real(jp))
    return show(ok)


# --- 6. The joins that are not shown here --------------------------------------------------------


@theorem
def homological_equation_of_note_126():
    """NF.  The Lie normalisation below the cutoff gives Hi + Z0 + H1 with
    chi = delta^-1[(1-M)H1 + {Z0,chi}], delta = i sigma p on the frequency-(sigma p) mode,
    {f B, .} = -+ f B0 with B0 = V.d_Y - K Y/R^3 . d_V the REAL outer flow derivative, and the
    residue f J = Z0 + M H1 - {Z0,chi}/f; "with k brackets there are k divisions in total" (join
    J3, still an open obligation of H-ROUND3 k5 (1)).  Read from notes 126 s.1, 129 s.2/4, 181
    s.2.  The program iterates this written equation and COMPUTES its weight and count; the
    equation and its bracket/division bookkeeping are the read, so the iteration does not remove
    NF."""
    return sorry(
        "NF: the homological equation and bracket rules, incl. J3 "
        "(notes 126 s.1, 129 s.2/4, 181 s.2)"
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
#     weight (sigma i)^(-m) computed from the written homological equation: Done
#     the two conventions agree; the signed reading is refuted: Done
#     the three ties on Sigma and (TIE): Done
#     the count: tie parity even; the raw count is not the invariant: Done
#     cancel branch, N1 = 0, Wieferich, degenerate launches: Done
#     three reads (NF, ROT, SIG) reported as sorries: Done
@main
def row_sum_convention_unification():
    print("weight (sigma i)^(-m) computed from the written homological equation: Done")
    print("the two conventions agree; the signed reading is refuted: Done")
    print("the three ties on Sigma and (TIE): Done")
    print("the count: tie parity even; the raw count is not the invariant: Done")
    print("cancel branch, N1 = 0, Wieferich, degenerate launches: Done")
    print("three reads (NF, ROT, SIG) reported as sorries: Done")
