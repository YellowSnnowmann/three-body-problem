from chemlean import *

# Lemma r2-g6-r-note179-sec3-4-constant-point-powers: audit of note 179, sections 3 and 4
# (what the constant point forces, and the separation of powers of R), equal inner masses.
#
# JOINS BY READING (no program here checks them; the md lists them with their reasons):
#   J1. Formula (1) of note 179 (= (1) of note 127, with M_l = m 2^-l for even l, 0 for odd l)
#       is the exact residue at order N = 2p+2+3j at any point (Y, V), not only at the pole.
#       Quoted from note 127 sections 1-5. Named sorry below.
#   J2. At order N+1, at the constant point, the only surviving source is the logarithmic term (2).
#       The parity half of this is checked here (odd total tide index forces an odd tide, whose
#       moment is zero). The excess-one half (one shifted tide l = p-1, or one outer bracket of two
#       static tides) is note 177 section 3, read and not re-derived. Named sorry below.
#   J3. d0 = 0 at the origin (radial constant point). That is note 179 section 2 and the leaf
#       r2-g6-r-note179-sec1-2-two-residues. Named sorry below.
#   J4. The first-order expansion in (B, rho) of the exact central motion is the solution of
#       a linear ordinary differential equation with given data, so its truncation in a small
#       parameter is the solution of the truncated equation. Standard, by hand. The truncated
#       equation and its data are checked here.
#   J5. "No two residues S(xi), S'(xi)" (section 1 of note 179) and "the reduction holds at every
#       degree-one prime" are the other leaf. Named sorries below.
# Sources: notes 177, 127, 128, 178, 179 (read in this repo). Note 132 was not read for this lemma;
# nothing here rests on it. No outside paper is used.

# ----------------------------------------------------------------------------
# Laurent polynomials in x, as dictionaries exponent -> coefficient.
# ----------------------------------------------------------------------------


def ladd(*ps):
    out = {}
    for p in ps:
        for e, c in p.items():
            out[e] = out[e] + c if e in out else c
    return out


def lmul(p, q):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            out[e1 + e2] = out[e1 + e2] + c1 * c2 if (e1 + e2) in out else c1 * c2
    return out


def lscale(c, p):
    return {e: c * v for e, v in p.items()}


def lder(p):
    return {e - 1: e * c for e, c in p.items() if e != 0}


def lshift(p, k):
    return {e + k: c for e, c in p.items()}


def lzero(p):
    ok = True
    for c in p.values():
        ok = ok and show(c == 0)
    return ok


# ----------------------------------------------------------------------------
# Equal masses: the moments M_l = m1 A1^l + m2 A2^l, A1 = -m2/m, A2 = m1/m.
# ----------------------------------------------------------------------------


@theorem
def odd_moments_vanish_for_equal_masses_and_even_ones_are_m_over_2_to_the_l():
    """With m1 = m2 = m/2: M_l = 0 for odd l (l = 1 .. 15) and M_l = m 2^-l for even l.

    (The task text says 'even multipole terms vanish'. It is the ODD moments, so the octupole
    l = 3. The hexadecapole l = 4 survives.)  Finite range of l; for all l, M_l = (m/2) 2^-l (1 + (-1)^l).
    """
    m = unknown("m")
    ok = True
    for ell in range(1, 16):
        M = (m / 2) * (-1 / 2) ** ell + (m / 2) * (1 / 2) ** ell
        if ell % 2 == 1:
            ok = ok and show(M == 0)
        else:
            ok = ok and show(M == m * (1 / 2) ** ell)
    return ok


@theorem
def odd_moments_are_multiples_of_m1_minus_m2_in_general():
    """For m = m1 + m2: M_3 m^2 = m1 m2 (m1 - m2), M_5 m^4 = m1 m2 (m1^2 + m2^2)(m1 - m2).

    So for unequal masses the odd moments are the ones that carry the factor m1 - m2: this is
    what the proofs of notes 132 and 178 divide by. Section 3 and 4 of note 179 never meet an odd moment.
    """
    a, b = unknown("a"), unknown("b")
    with given(a > 0, b > 0):
        m = a + b
        M3 = a * (-b / m) ** 3 + b * (a / m) ** 3
        M5 = a * (-b / m) ** 5 + b * (a / m) ** 5
        return show(M3 * m**2 == a * b * (a - b)) and show(M5 * m**4 == a * b * (a * a + b * b) * (a - b))


PRIMES = (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101)


@theorem
def moments_at_the_orders_used_reduce_to_m_modulo_p():
    """For p = 1 mod 4 and m1 = m2 = m/2, M_l = m 2^-l (even l): M_(p-1) = m, M_l M_(p-1-l) = m^2,
    M_l M_(p-3-l) = 4 m^2 modulo p, and M_(p-2) = 0 (odd). Checked for p in PRIMES and m = 1..p-1.

    These are the numbers used in notes 127 section 4 and in (2) of note 179 (M_(p-1) = m).
    """
    ok = True
    for p in PRIMES:
        inv2 = pow(2, -1, p)
        for m in range(1, p):
            for ell in range(2, p - 3, 2):
                Ml = m * pow(inv2, ell, p) % p
                ok = ok and Ml * (m * pow(inv2, p - 1 - ell, p)) % p == m * m % p
                if ell <= p - 5:
                    ok = ok and Ml * (m * pow(inv2, p - 3 - ell, p)) % p == 4 * m * m % p
            ok = ok and m * pow(inv2, p - 1, p) % p == m
    return ok


# ----------------------------------------------------------------------------
# Order N+1 = 2p+3+3j: which sources survive.  Parity of the total tide index.
# ----------------------------------------------------------------------------


@theorem
def odd_total_tide_index_is_exactly_delta_plus_k_mod_2():
    """For a source at order 2p+2+k (k = 0, 1) with inner degree D0 = p + delta, delta in {0, 1}
    (the frequency p needs D0 >= p, the excess needs D0 <= p+1), and non-negative d0, h, I, O with
    excess e = d0 + 2h + 2I + O = 2+k-2 delta, the total tide index is S = D0 - 1 - O - d0.

    Then S is odd iff delta + k is odd, whatever the split of e.  Odd S needs a tide of odd index,
    whose moment is zero for equal masses, so such terms are zero in every direction.
    Order 2p+2 (k = 0): delta = 0 survives (S even), delta = 1 (static l = p) is zero.
    Order 2p+3 (k = 1): delta = 0 (excess three) is zero, delta = 1 (excess one) survives.
    Checked for p in PRIMES and all splits.  (The formulas for D0, excess, S are those of note 177
    section 3, read: join J2.)
    """
    ok = True
    survivors = {}
    for p in PRIMES:
        for k in (0, 1):
            for delta in (0, 1):
                e = 2 + k - 2 * delta
                if e < 0:
                    continue
                for d0 in range(e + 1):
                    for h in range(e // 2 + 1):
                        for I in range(e // 2 + 1):
                            O = e - d0 - 2 * h - 2 * I
                            if O < 0:
                                continue
                            S = p + delta - 1 - O - d0
                            if S < 0:
                                continue
                            ok = ok and (S % 2 == 1) == ((delta + k) % 2 == 1)
                            if S % 2 == 0:
                                survivors.setdefault((k, delta), set()).add((d0, h, I, O))
    ok = ok and survivors[(1, 1)] == {(1, 0, 0, 0), (0, 0, 0, 1)}
    ok = ok and (1, 0) not in survivors and (0, 1) not in survivors
    return ok


# ----------------------------------------------------------------------------
# Section 3: the central motion to first order in B and rho.
# Parameters: B = eps b, rho = eps r.  x = R^-1/2 runs from 1.  K = W^2/2.
# x' = -(x^4/2) sqrt(W^2 - rho x^2) = -(W/2) x^4 + eps r x^6/(4 W) + O(eps^2).
# u = a.Y = x^-2 f, f = a.Y/R.  Y'' = -K Y/R^3 gives u'' = -K x^6 u.  Time derivative D = x' d/dx.
# ----------------------------------------------------------------------------


def central_pair(W, xi, b, r):
    f0 = {0: xi}
    f1 = {
        0: 2 * b / W - 2 * xi * r / W**2,
        1: -2 * b / W + 4 * xi * r / W**2,
        2: -2 * xi * r / W**2,
    }
    return lshift(f0, -2), lshift(f1, -2)


def Dpair(W, r, pair):
    xd0, xd1 = {4: -W / 2}, {6: r / (4 * W)}
    a0, a1 = pair
    return lmul(xd0, lder(a0)), ladd(lmul(xd0, lder(a1)), lmul(xd1, lder(a0)))


@theorem
def the_first_order_arguments_solve_the_linear_equation_with_the_right_data():
    """a.Y = R (xi + 2B(1-x)/W - 2 xi rho (1-x)^2/W^2) solves u'' = -K u/R^3 to first order in
    (B, rho), with u(x=1) = xi and u'(x=1) = xi W + B - xi rho/(2W) (= xi w + B, w^2 = W^2 - rho).
    Also a.V = u' equals W xi x + B(2x - x^2) - xi rho (2x - 2x^2 + x^3/2)/W.  This is note 179 section 3.
    Exact in the unknowns W > 0, xi, b, r; zeroth and first order in eps.
    """
    W, xi, b, r = [unknown(n) for n in ("W", "xi", "b", "r")]
    with given(W > 0):
        K = W**2 / 2
        u = central_pair(W, xi, b, r)
        du = Dpair(W, r, u)
        ddu = Dpair(W, r, du)
        ode = lzero(ladd(ddu[0], lscale(K, lshift(u[0], 6)))) and lzero(
            ladd(ddu[1], lscale(K, lshift(u[1], 6)))
        )
        one = lambda p: sum(p.values(), 0 * xi) if p else 0 * xi
        data = (
            show(one(u[0]) == xi)
            and show(one(u[1]) == 0)
            and show(one(du[0]) == xi * W)
            and show(one(du[1]) == b - xi * r / (2 * W))
        )
        # b(2x - x^2) - xi r (2x - 2x^2 + x^3/2)/W, collected by powers of x:
        av1 = {1: 2 * b - 2 * xi * r / W, 2: -b + 2 * xi * r / W, 3: -xi * r / (2 * W)}
        stated = {1: W * xi}
        velocity = lzero(ladd(du[0], lscale(-1, stated))) and lzero(ladd(du[1], lscale(-1, av1)))
        return ode and data and velocity


@theorem
def energy_and_angular_momentum_give_the_radial_rate_used():
    """With R = x^-2 and R'^2 = x^2 (W^2 - rho x^2): R'^2 + rho/R^2 - 2K/R = x^2 (W^2 - 2K).  So W^2 = 2K is
    zero energy for the outer motion (up to O(s^2) on the arc), and at x = 1 the radial speed squared is
    w^2 = W^2 - rho, i.e. z^2 = w^2 + rho.  This is why the note may use W (not w) in the formulas."""
    W, K, rho, x = [unknown(n) for n in ("W", "K", "rho", "x")]
    Rdot2 = x**2 * (W**2 - rho * x**2)
    return show(Rdot2 + rho * x**4 - 2 * K * x**2 == x**2 * (W**2 - 2 * K))


@theorem
def the_coefficients_of_x2_x3_x4_in_Q_are_as_in_note_179_equation_4():
    """First order part of Q = -m S(xi + delta) x^2 + (3/2)(a.V)^2, with S(xi+delta) = S + S' delta,
    delta = 2B(1-x)/W - 2 xi rho (1-x)^2/W^2, a.V = W xi x + u1, u1 = B(2x-x^2) - xi rho(...)/W.
    First order: Q1 = -m S' delta x^2 + 3 W xi x u1.  Then
        x^3:  B (2 m S'/W - 3 W xi) + rho (-4 m xi S'/W^2 + 6 xi^2)
        x^4:  rho (2 m xi S'/W^2 - 3 xi^2/2)
        x^2:  2 (rho xi - B W)(m S' - 3 W^2 xi)/W^2
    and x^k for k outside 2..4 do not occur.  Zeroth order: Q0 = x^2 (3K xi^2 - m S) with K = W^2/2.
    Equal masses enter only through m (and K = m + c): no m1 - m2.
    """
    W, xi, B, rho, m, S, S1 = [unknown(n) for n in ("W", "xi", "B", "rho", "m", "S", "S1")]
    with given(W > 0):
        delta = {0: 2 * B / W - 2 * xi * rho / W**2, 1: -2 * B / W + 4 * xi * rho / W**2, 2: -2 * xi * rho / W**2}
        u1 = {1: 2 * B - 2 * xi * rho / W, 2: -B + 2 * xi * rho / W, 3: -xi * rho / (2 * W)}
        Q1 = ladd(lscale(-m * S1, lshift(delta, 2)), lscale(3 * W * xi, lmul({1: 1}, u1)))
        want = {
            2: 2 * (rho * xi - B * W) * (m * S1 - 3 * W**2 * xi) / W**2,
            3: B * (2 * m * S1 / W - 3 * W * xi) + rho * (-4 * m * xi * S1 / W**2 + 6 * xi**2),
            4: rho * (2 * m * xi * S1 / W**2 - 3 * xi**2 / 2),
        }
        diff = ladd(Q1, lscale(-1, want))
        Q0 = ladd({2: -m * S}, {2: (3 / 2) * (W * xi) ** 2})
        zero_order = show(Q0[2] == (3 * (W**2 / 2) * xi**2 - m * S))
        return lzero(diff) and zero_order and set(Q1) == {2, 3, 4}


@theorem
def the_x3_and_x4_coefficients_factor_so_a_zero_forces_a_fixed_value_of_S_prime():
    """x^4: rho xi (4 m S' - 3 W^2 xi)/(2 W^2).   x^3 at rho = 0: B (2 m S' - 3 W^2 xi)/W.
    With W^2 = 2K these vanish (xi != 0, rho != 0, resp. B != 0) only if
        S' = 3 K xi/(2 m)     (x^4 line),        S' = 3 K xi/m     (x^3 line),
    and with (3), m S = 3 K xi^2, these read xi S' = S/2 and xi S' = S.  Both are values in k, fixed by
    data at t = 0, so section 1 of note 179 applies.  The factorisations are exact; no division by m1 - m2.
    """
    W, xi, B, rho, m, S1 = [unknown(n) for n in ("W", "xi", "B", "rho", "m", "S1")]
    with given(W > 0, m > 0):
        c4 = rho * (2 * m * xi * S1 / W**2 - 3 * xi**2 / 2)
        c3_rho0 = B * (2 * m * S1 / W - 3 * W * xi)
        K = W**2 / 2
        return (
            show(c4 == rho * xi * (4 * m * S1 - 3 * W**2 * xi) / (2 * W**2))
            and show(c4 == rho * xi * 2 * m * (S1 - 3 * K * xi / (2 * m)) / W**2)
            and show(c3_rho0 == B * 2 * (m * S1 - 3 * K * xi) / W)
        )


@theorem
def the_log_term_forces_a_nonzero_x3_coefficient():
    """At degree b with rho_b = 0 the x^3 equation of the note is
        B (2 m S'/W - 3 W xi) = A W/(4 sigma i),  A = m, W != 0, so the right side is not zero.
    Hence B != 0 and 2 m S' != 3 W^2 xi; solving, S' = (W/(2m)) (A W/(4 sigma i B) + 3 W xi), a
    fixed element of k.  Check that this value solves the equation: exact identity."""
    W, xi, B, m, S1, i, sg = [unknown(n) for n in ("W", "xi", "B", "m", "S1", "i", "sg")]
    with given(W > 0, m > 0, B > 0, sg > 0, i > 0):
        Sval = (W / (2 * m)) * (m * W / (4 * sg * i * B) + 3 * W * xi)
        return show(B * (2 * m * Sval / W - 3 * W * xi) == m * W / (4 * sg * i))


# ----------------------------------------------------------------------------
# Section 4: separation of the powers.
# ----------------------------------------------------------------------------


def germ_row(j, ks=(2, 3, 4)):
    """(-1)^j prod_{l<j} (k + 3 l) for k in ks: the jth derivative of X^k at 0, divided by (W/2)^j."""
    out = []
    for k in ks:
        v = 1
        for l in range(j):
            v *= k + 3 * l
        out.append((-1) ** j * v)
    return out


def det_int(rows):
    """Exact determinant by fraction-free elimination (Bareiss)."""
    a = [list(r) for r in rows]
    n = len(a)
    sign, prev = 1, 1
    for kk in range(n - 1):
        if a[kk][kk] == 0:
            sw = next((i for i in range(kk + 1, n) if a[i][kk] != 0), None)
            if sw is None:
                return 0
            a[kk], a[sw] = a[sw], a[kk]
            sign = -sign
        for i in range(kk + 1, n):
            for j in range(kk + 1, n):
                a[i][j] = (a[i][j] * a[kk][kk] - a[i][kk] * a[kk][j]) // prev
        prev = a[kk][kk]
    return sign * a[n - 1][n - 1]


def prime_factors(n):
    n, out, q = abs(n), {}, 2
    while q * q <= n:
        while n % q == 0:
            out[q] = out.get(q, 0) + 1
            n //= q
        q += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


@theorem
def the_derivatives_of_X_powers_are_integers_times_W_over_2_to_the_j():
    """X = (1 + 3WT/2)^(-1/3).  d^j/dT^j X^k at 0 = (-1)^j (W/2)^j prod_(l<j) (k + 3l).  Checked against the
    binomial series: coefficient c_n of s^n in (1+s)^(-k/3) by exact recursion, times j! (3W/2)^j."""
    ok = True
    for k in (2, 3, 4):
        c = 1
        fact = 1
        for j in range(0, 9):
            if j > 0:
                c = c * (-k / 3 - (j - 1)) / j
                fact *= j
            # j-th derivative / (W/2)^j = j! c_j 3^j
            lhs = fact * c * 3**j
            v = 1
            for l in range(j):
                v *= k + 3 * l
            ok = ok and lhs == (-1) ** j * v
    return ok


@theorem
def six_rows_separate_the_six_germs_and_two_rows_separate_the_two_signs():
    """Rows j = 1..6, columns (sigma, k) = (+,2),(+,3),(+,4),(-,2),(-,3),(-,4), entries sigma^j (-1)^j prod(k+3l):
    the determinant is 276406566912000 = 2^18 3^7 5^3 7 19 29, so it is nonzero modulo every prime p > 29.
    For the single germ X^2 with rows j = 1, 2 and signs +,-: entries sigma^j [X^2]_j/(W/2)^j, determinant
    -40 in units of (W/2)^3, that is -5 W^3 (so p != 5 and W a unit are all that is needed).
    Together these give independent germs modulo constants for the finite rows used, without the singularity
    argument of the note (which is therefore not needed for the finite rank claim)."""
    rows6 = []
    for j in range(1, 7):
        base = germ_row(j)
        rows6.append(base + [(-1) ** j * v for v in base])
    d6 = det_int(rows6)
    rows2 = []
    for j in (1, 2):
        v = germ_row(j, (2,))[0]
        rows2.append([v, (-1) ** j * v])
    d2 = det_int(rows2)
    fac = prime_factors(d6)
    return d6 == 276406566912000 and set(fac) <= {2, 3, 5, 7, 19, 29} and d2 == -40


@theorem
def exact_values_of_S_at_zero_and_plus_minus_one():
    """S(0) = 1/2, S(+-1) = 3/4 modulo p (p = 1 mod 4), S(xi) = 1 - (F(xi^2) + 2 xi^2 F'(xi^2))/2.
    Used in section 3 to exclude xi = 0 (m S(0) = m/2 is not 0) and xi^2 = 1 (m S = 3 m/4 = 3 K needs
    4K = m).  Finite check at PRIMES; F(1) = binom(2d,d) = 1 and F'(1) = -F(1)/4 mod p for p = 1 mod 4 by hand."""
    from math import comb

    ok = True
    for p in PRIMES:
        if p % 4 != 1:
            continue
        d = (p - 1) // 2
        f = [comb(d, j) ** 2 % p for j in range(d + 1)]
        inv2 = pow(2, -1, p)
        S0 = (1 - f[0] * inv2) % p
        F1 = sum(f) % p
        dF1 = sum(j * f[j] for j in range(1, d + 1)) % p
        S1 = (1 - (F1 + 2 * dF1) * inv2) % p
        ok = ok and S0 == inv2 and F1 == 1 and dF1 == (-pow(4, -1, p)) % p and S1 == 3 * pow(4, -1, p) % p
    return ok


@theorem
def the_two_signs_separate_from_rows_one_and_two():
    """At degree 0 the sum is sum_sigma sigma^j h_sigma C_sigma [X^2]_j = 0 for j = 1, 2, with
    [X^2]_1 = -W and [X^2]_2 = 5 W^2/2.  Put c_sigma = h_sigma C_sigma.  Then 5 W^3 c_- is a combination of the two
    rows, and likewise 5 W^3 c_+, so both vanish when W is a unit and p != 5.  Here C_sigma = 3 K xi^2 - m S(xi)."""
    W, cp, cm = [unknown(n) for n in ("W", "cp", "cm")]
    with given(W > 0, -W * cp + W * cm == 0, (5 * W**2 / 2) * (cp + cm) == 0):
        return show(5 * W**3 * cm == 0) and show(5 * W**3 * cp == 0)


# ----------------------------------------------------------------------------
# The joins that are not shown here.
# ----------------------------------------------------------------------------


@theorem
def formula_1_is_the_exact_residue_at_every_point_for_equal_masses():
    """J1: note 127 (1): p^j J_N = -4cm(-A)^j/(fm) sum_sigma h_sigma^p (sigma i)^-j B0^j Q_sigma (e, z)
    with Q_sigma = -m S(x)/R + (3/2)(a.V)^2, any (Y, V), any p large for j."""
    return sorry(
        "note 127 sections 1 to 5: the residue formula at order 2p+2+3j for m1 = m2, at an arbitrary "
        "point (e, z); read, the derivation of (3), (4) and S_0 + S_2 = (1+3x^2)/2 was not re-derived"
    )


@theorem
def the_order_N_plus_1_residue_at_the_radial_point_is_only_the_log_term():
    """J2: at t = 0, d0 = 0, the order 2p+3+3j residue is (2) alone."""
    return sorry(
        "note 177 sections 2 and 3, with equal masses: the D0 = p+1, excess-one terms (one shifted tide "
        "l = p-1 via P_(p-1) = 1 mod p; one outer bracket of two static tides, and Z_2 with a tide) vanish "
        "at the constant point; the parity half is checked above, the excess-one half is read only"
    )


@theorem
def the_constant_point_is_radial_d0_zero():
    """J3: d0 = 0 at the origin of the arc, from note 128 (rho != 0) and note 179 section 2 (isotropic)."""
    return sorry(
        "note 179 section 2 and note 128 sections 1-5: rho(0) != 0 and isotropic d0(0) != 0 are excluded; "
        "see the leaf r2-g6-r-note179-sec1-2-two-residues"
    )


@theorem
def no_two_residues_can_both_be_prescribed_at_all_large_degree_one_primes():
    """J5: section 1 of note 179. Hasse, Frobenius on torsion, Chebotarev are quoted there, and the
    reduction at every degree-one prime is the join J6 of that leaf."""
    return sorry(
        "leaf r2-g6-r-note179-sec1-2-two-residues: S(xi), S'(xi) cannot be fixed elements of k at all large "
        "degree-one primes (Hasse, torsion action, Chebotarev; proofs unread)"
    )


@theorem
def ode_solution_expansion_commutes_with_truncation():
    """J4: the solution of u'' = -K x^6 u with data analytic in eps is analytic in eps, so its first
    order part solves the first order equation (checked above) with the first order data."""
    return sorry("standard analytic dependence of a linear ordinary differential equation on a parameter")


@theorem
def sections_3_and_4_given_their_inputs():
    """Sections 3 and 4 of note 179 hold, for equal inner masses and any direction of the outgoing leg,
    if J1, J2, J3, J4, J5 hold.  Nothing in them divides by m1 - m2."""
    return (
        odd_moments_vanish_for_equal_masses_and_even_ones_are_m_over_2_to_the_l()
        and moments_at_the_orders_used_reduce_to_m_modulo_p()
        and odd_total_tide_index_is_exactly_delta_plus_k_mod_2()
        and the_first_order_arguments_solve_the_linear_equation_with_the_right_data()
        and the_coefficients_of_x2_x3_x4_in_Q_are_as_in_note_179_equation_4()
        and the_x3_and_x4_coefficients_factor_so_a_zero_forces_a_fixed_value_of_S_prime()
        and the_log_term_forces_a_nonzero_x3_coefficient()
        and the_two_signs_separate_from_rows_one_and_two()
        and six_rows_separate_the_six_germs_and_two_rows_separate_the_two_signs()
        and exact_values_of_S_at_zero_and_plus_minus_one()
        and formula_1_is_the_exact_residue_at_every_point_for_equal_masses()
        and the_order_N_plus_1_residue_at_the_radial_point_is_only_the_log_term()
        and the_constant_point_is_radial_d0_zero()
        and no_two_residues_can_both_be_prescribed_at_all_large_degree_one_primes()
        and ode_solution_expansion_commutes_with_truncation()
    )
