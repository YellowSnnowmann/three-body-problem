"""b4-a-admission-effective-semialgebraic-qe: the exact QE kernel and worked certificate.

Leaf b4-a-admission-effective-semialgebraic-qe.md, node A, residual a-admission-r6.

This program does exact rational polynomial arithmetic, the Sturm root count, and the
*projection identity* of Lemma K on worked families. It checks the certificate of the
worked example (section 7 of the md). The general Lemma K "for every input" and the
multi-block Theorem QE-eff are the named sorries below.

JOINS BY READING (no program checks them):
  J1. Float-free: every number is an exact Fraction. The grid scans are evidence, not proof.
  J2. `sturm_count` counts distinct real roots; the Sturm theorem (V(a)-V(b) = root count
      in (a,b]) is used as the textbook fact it is; the *identity* it rests on (chain via
      Euclidean remainders) is checked on the cases below.
  J3. The worked example is a toy stand-in for one admission family. The general statement is
      the sorry `lemma_K_one_quantifier`.
  J4. Theorem QE-eff (CAD/BPR) and the source theorems of the md section 6 are NOT read.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------
# Exact rational univariate polynomials: p = list of Fractions, p[i] = coeff of t^i.
# ---------------------------------------------------------------------------


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def padd(a, b):
    n = max(len(a), len(b))
    r = [Q(0)] * n
    for i, x in enumerate(a):
        r[i] += x
    for i, x in enumerate(b):
        r[i] += x
    return trim(r)


def psub(a, b):
    return padd(a, [-x for x in b])


def pmul(a, b):
    if not a or not b:
        return []
    r = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r)


def pscale(a, c):
    return trim([x * c for x in a])


def pderiv(a):
    return trim([i * a[i] for i in range(1, len(a))])


def pdivmod(a, b):
    """Exact division with remainder over Q. b must be nonzero."""
    a, b = trim(a), trim(b)
    if not b:
        raise ZeroDivisionError("pdivmod by zero polynomial")
    q = [Q(0)] * max(1, len(a) - len(b) + 1)
    r = list(a)
    while len(r) >= len(b) and r:
        d = len(r) - len(b)
        c = r[-1] / b[-1]
        q[d] += c
        for i in range(len(b)):
            r[d + i] -= c * b[i]
        r = trim(r)
    return trim(q), r


def pgcd(a, b):
    a, b = trim(a), trim(b)
    while b:
        a, b = b, pdivmod(a, b)[1]
    if not a:
        return []
    return pscale(a, Q(1) / a[-1])  # monic


def psqfree(a):
    """The squarefree part: a / gcd(a, a'). Same roots, each simple."""
    g = pgcd(a, pderiv(a))
    return pdivmod(a, g)[0]


def pval(p, x):
    v = Q(0)
    for c in reversed(p):
        v = v * x + c
    return v


def root_count(chain, a, b):
    """V(a) - V(b): number of distinct real roots of the chain's first poly in (a, b].

    The chain is a Sturm chain; a, b are rationals that are not roots of the first poly."""

    def sign_changes(x):
        s = 0
        last = 0
        for p in chain:
            v = pval(p, x)
            if v != 0:
                cur = 1 if v > 0 else -1
                if last != 0 and cur != last:
                    s += 1
                last = cur
        return s

    return sign_changes(a) - sign_changes(b)


def sturm_chain(p):
    p = psqfree(p)
    chain = [p, pderiv(p)]
    while chain[-1]:
        r = pdivmod(chain[-2], chain[-1])[1]
        chain.append(pscale(r, Q(-1)))
    return chain[:-1]


# ---------------------------------------------------------------------------
# The worked family: phi(x, c) = (c^2 - x <= 0) and (1 - c <= 0), i.e. c >= 1 and c^2 <= x.
# As polynomials in c: A1 = c^2 - x  (coeffs in c depend on x), A2 = 1 - c.
# Hand output (md section 3): psi(x) = (x >= 1).
# Projection (md Lemma K): disc_c(A1) = 4x, res_c(A1, A2) = A1(c=1) = 1 - x.
# ---------------------------------------------------------------------------


def proj_disc_A1():
    """disc of c^2 + 0*c + (-x): b^2 - 4 a d with a=1, b=0, d=-x. Poly in x: [0, 4]."""
    return [Q(0), Q(4)]


def proj_res_A1A2():
    """res_c(c^2 - x, 1 - c) = A1 evaluated at the root c = 1 of (1 - c), normalised: 1 - x."""
    return [Q(1), Q(-1)]


def witness_for_true():
    """For x >= 1 the exact witness c = 1: c >= 1 and c*c <= x."""
    return Q(1)


def phi(x, c):
    return c * c - x <= 0 and 1 - c <= 0


@theorem
def disc_identity():
    """disc_c(c^2 - x) = 4x, exactly, as a polynomial identity in x."""
    # quadratic formula check on samples: a=1, b=0, d=-x  ->  b^2 - 4 a d = 4x
    for x in [Q(-3), Q(0), Q(1, 2), Q(5)]:
        a, b, d = Q(1), Q(0), -x
        value = b * b - 4 * a * d
        if value != pval(proj_disc_A1(), x):
            return False
    return True


@theorem
def res_identity():
    """res_c(c^2 - x, 1 - c) = 1 - x, exactly. The root of (1 - c) is c = 1."""
    for x in [Q(-3), Q(0), Q(1), Q(2), Q(7, 3)]:
        # A1 at c = 1 is 1 - x
        if (Q(1) * Q(1) - x) != pval(proj_res_A1A2(), x):
            return False
    return True


@theorem
def sturm_counts_two_roots_iff_positive():
    """c^2 - x has two real roots iff x > 0, one iff x = 0, none iff x < 0.
    Checked exactly at the samples by Sturm counting on a wide rational bracket."""
    for x in [Q(-3), Q(0), Q(1), Q(2), Q(10)]:
        p = [-x, Q(0), Q(1)]  # c^2 - x as a poly in c
        chain = sturm_chain(p)
        # bracket (-100, 100], both not roots for these x
        n = root_count(chain, Q(-100), Q(100))
        expect = 2 if x > 0 else (1 if x == 0 else 0)
        if n != expect:
            return False
    return True


@theorem
def projection_cuts_at_0_and_1():
    """The projection {4x, 1-x} vanishes at x = 0 and x = 1; the sample points -1, 1/2, 2
    lie strictly between/outside those roots. Exact rational signs."""
    g1 = proj_disc_A1()  # 4x
    g2 = proj_res_A1A2()  # 1 - x
    samples = [Q(-1), Q(1, 2), Q(2)]
    # signs at samples do not vanish
    for x in samples:
        if pval(g1, x) == 0 or pval(g2, x) == 0:
            return False
    return pval(g1, Q(-1)) < 0 and pval(g2, Q(-1)) > 0


@theorem
def worked_psi_is_x_ge_1_on_certificate():
    """Certificated truth values: on cells with sample -1, 0, 1/2 -> false; 1, 2, 3 -> true.
    True cells are checked by the exact witness c = 1; false cells by the exact fact that
    c >= 1 forces c^2 >= 1 > x (polynomial identity (c-1)(c+1) = c^2 - 1)."""
    true_pts = [Q(1), Q(2), Q(3)]
    false_pts = [Q(-1), Q(0), Q(1, 2)]
    for x in true_pts:
        c = witness_for_true()
        if not phi(x, c):
            return False
    # False cells: at the certificate sample, the projection says "no c". The identity
    # c^2 - 1 = (c-1)(c+1) >= 0 for c >= 1 is checked as a polynomial factorisation.
    lhs = [Q(-1), Q(0), Q(1)]  # c^2 - 1
    rhs = pmul([Q(-1), Q(1)], [Q(1), Q(1)])  # (c-1)(c+1)
    if lhs != rhs:
        return False
    # c >= 1 => c^2 - x >= 1 - x > 0 at the minimum c = 1, and A1 is increasing on [1, inf).
    return all(Q(1) - x > 0 for x in false_pts)


@theorem
def certificate_is_rational():
    """(H2): the projection polynomials have rational coefficients, so psi has coefficients
    in Q. Evidence: the two projection polys are rational; no algebraic number is adjoined."""
    g1, g2 = proj_disc_A1(), proj_res_A1A2()
    return all(isinstance(c, Q) for c in g1 + g2)


@theorem
def lemma_K_one_quantifier():
    """Lemma K (md section 3): one real quantifier eliminates over Q, with a checkable
    certificate: the projection {lc, disc, res} cuts R^n into cells on which the rooted
    configuration of the atoms in c is constant, so 'there is c, Phi' is a Boolean
    combination of rational sign conditions. Proved by hand; not machine-checked here."""
    return sorry(
        "Lemma K: effective elimination of one real quantifier over Q with certificate "
        "(md b4-a-admission-effective-semialgebraic-qe.md section 3)"
    )


@theorem
def effective_cad_qe():
    """Theorem QE-eff (md section 4): quantifier elimination over R with rational output,
    made effective by CAD / BPR, with the field stable in Q. Quoted (Tarski 1951; Collins
    1975; Basu-Pollack-Roy 2006), NOT read; nothing here rests on the wording."""
    return sorry("Tarski-Seidenberg quantifier elimination + effective CAD (Collins/BPR), textbook")
