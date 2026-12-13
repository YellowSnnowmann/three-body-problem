"""Leaf b4-p-parabolic-c10 (revised): the literal nullity claim is true; the recorded
threshold is off by one; nullity cannot exclude rational points.

The hand proof is in b4-p-parabolic-c10-zero-measure-exceptional-set.md.  This program
checks the exact arithmetic of three things, and lists the named sorries:

  L  the literal claim: the resonance set R = union over (k, l) of {k . w = l} is a
     countable union of hyperplanes, hence null (hand join J2);
  S  the corrected threshold: the inhomogeneous Diophantine exceptional set is null for
     tau > n, not tau > n - 1 (the shell-exponent arithmetic below);
  N  the parent consequence: nullity never excludes rational points (hand join J4).

JOINS BY READING (no program checks them):
  J1. Note 9 (header, section 1, read) uses the KAM theorem with n = 1, tau = 1:
      |k w - l| >= gamma / k.  The verifier of note 9 is the tau = 1 case.
  J2. A hyperplane {k . w = l} in R^n with k != 0 is closed with empty interior and
      Lebesgue-null; a countable union of Lebesgue-null sets is Lebesgue-null.  Textbook.
  J3. Doubling shells: the sum over k in Z^n with k != 0 of |k|^(-tau) converges iff
      tau > n; the homogeneous condition has the same test with n - 1 (integral test).  Textbook.
  J4. r7-soft-exclusion-impossible, Lemmas 1 and 2 (read): a countable set is null, and
      nullity is unchanged by adding or removing a countable set.
  J5. p2-equality-is-stable-manifold, hypothesis H16 (read, local reading): W = {Delta = 0}
      is a C^1 hypersurface with empty interior.  Named sorry equality_set_nowhere_dense.
Sources NOT READ: Khinchin, Pila-Wilkie, Tarski-Seidenberg, Figueras-Haro-Luque (only
through note 9).  No float run is used.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Section 2.  The literal claim: R is null and consists of rational points.
# ---------------------------------------------------------------------------


@theorem
def every_rational_is_resonant():
    """k (l / k) - l = 0 for k != 0.  So the resonance set R = union of {k w = l}
    contains every rational l / k, and each point of {k w = l} is w = l / k, rational.
    Hence in dimension one R = Q cap [0, 1]."""
    k, ell = unknown("k"), unknown("l")
    with given(k != 0):
        return show(k * (ell / k) - ell == 0)


# ---------------------------------------------------------------------------
# Section 3.  The corrected threshold: tau > n, not tau > n - 1.
# ---------------------------------------------------------------------------


@theorem
def the_per_k_bad_set_has_at_most_two_k_slabs():
    """Coarse slab count from the superseded argument (valid as a slab count only when
    rho <= 1/2): for k >= 1, k + 1 <= 2 k.  The live per-k bound is the hand Fubini step
    |E_k| = min(1, 2 rho) |[0, 1]^n| <= 2 rho |[0, 1]^n|, which needs no bound on rho."""
    k = unknown("k", above=0)
    with given(k >= 1):
        return show(k + 1 <= 2 * k)


@theorem
def the_per_k_bound_folds_the_slab_count():
    """Coarse per-k bound from the superseded argument (n = 1, tau = 2): for k >= 1,
    gamma > 0, 2 gamma (k + 1) / k^3 <= 4 gamma / k^2.  Kept as a true arithmetic check;
    the live bound is |E_k| <= 2 gamma |k|^(-tau)."""
    k, g = unknown("k", above=0), unknown("g", above=0)
    with given(k >= 1, g > 0):
        return show(2 * g * (k + 1) / k**3 <= 4 * g / k**2)


@theorem
def the_inhomogeneous_shell_exponent_is_negative_above_n():
    """Inhomogeneous Diophantine condition |k . w - l| >= gamma |k|^(-tau), with the
    integer l: the per-k bad set has measure 2 gamma |k|^(-tau), and the doubling-shell
    term is |k|^(n - tau), of ratio 2^(n - tau) < 1 exactly when tau > n."""
    n, tau = unknown("n"), unknown("tau")
    with given(tau > n):
        return show(n - tau < 0)


@theorem
def the_homogeneous_shell_exponent_is_negative_above_n_minus_one():
    """Without the integer l the same test gives ratio 2^((n - 1) - tau) < 1 exactly
    when tau > n - 1.  This is where the recorded sorry's n - 1 comes from; it is not
    the threshold of the inhomogeneous condition used here."""
    n, tau = unknown("n"), unknown("tau")
    with given(tau > n - 1):
        return show(n - 1 - tau < 0)


@theorem
def at_tau_equal_n_the_inhomogeneous_exponent_is_not_negative():
    """The recorded sorry uses tau > n - 1.  At tau = n (which is > n - 1) the
    inhomogeneous shell exponent n - tau is exactly 0, so the shell sum does not decay
    there: that rung cannot give nullity.  The corrected threshold is tau > n."""
    n, tau = unknown("n"), unknown("tau")
    with given(tau == n):
        return show(n - tau == 0) and show(n - 1 - tau < 0)


@theorem
def between_n_minus_one_and_n_the_exponent_is_positive():
    """For n - 1 < tau < n the exponent n - tau is in (0, 1), so the doubling ratio
    2^(n - tau) is above 1 and the shell sum diverges: the recorded threshold tau > n - 1
    does not even suffice in this open range."""
    n, tau = unknown("n"), unknown("tau")
    with given(n - 1 < tau, tau < n):
        return show(n - tau > 0)


# ---------------------------------------------------------------------------
# Finite checks.
# ---------------------------------------------------------------------------

# The rational points l / k, for k up to 300, are resonant.
for k in range(1, 301):
    for ell in range(0, k + 1):
        assert k * (exact(str(ell)) / k) - ell == 0

# n = 1, tau = 2: the per-k bound sums, sum_{k <= K} 1 / k^2 <= 2 - 1 / K, so |B| <= 8 gamma.
partial = exact("0")
for k in range(1, 201):
    partial = partial + exact("1") / k**2
    assert partial <= 2 - exact("1") / k
assert partial < 2

# Doubling shells: at tau = n + 1 the ratio is 1 / 2, and the shell sum is bounded by 2.
shell = exact("0")
for j in range(0, 41):
    shell = shell + (exact("1") / 2) ** j
    assert shell < 2
assert shell < 2

# At tau = n the ratio is 1: the shell sum grows without bound.
boundary = exact("0")
for _ in range(1, 41):
    boundary = boundary + exact("1")
assert boundary == 40

# Lattice point counts: #{k in Z^2 : |k|_inf <= R} = (2 R + 1)^2.
for R in range(1, 31):
    count = sum(1 for a in range(-R, R + 1) for b in range(-R, R + 1))
    assert count == (2 * R + 1) ** 2

# A convergent 2D lattice partial sum: for n = 2, tau = 3 > n the sum over |k| <= 50 is
# below 6 (its limit is about 4.66), so the 2D lattice sum is finite.
latt = exact("0")
for a in range(-50, 51):
    for b in range(-50, 51):
        if a != 0 or b != 0:
            latt = latt + exact("1") / (a * a + b * b) ** 3
    assert latt < 6
assert latt < 6

# The cover example: measure zero is neither necessary nor sufficient for a cover.
eps = exact("1/2")
covered = exact("0")
for m in range(1, 41):
    covered = covered + eps / 2**m
    assert covered == eps * (1 - exact("1") / 2**m)
    assert covered < eps
assert 1 - eps == exact("1") / 2

# ---------------------------------------------------------------------------
# Named sorries: the four that the corrected statements still rest on.
# ---------------------------------------------------------------------------


@theorem
def khinchin_at_tau_at_most_n_the_exceptional_set_is_not_null():
    """Khinchin.  For the inhomogeneous condition with tau <= n the exceptional set is
    not null: at n = 1, tau = 1 it is the complement of the badly approximable numbers,
    which has full measure.  This fixes the threshold at n (the sharpness direction)."""
    return sorry(
        "Khinchin sharpness: for tau <= n the inhomogeneous exceptional set has full measure, "
        "not null; at n = 1, tau = 1 it is the complement of the null badly approximable set; "
        "NOT READ"
    )


@theorem
def semialgebraic_dimension():
    """A semialgebraic set in R^N with empty interior has proper real-algebraic Zariski
    closure, so a finite scheme of semialgebraic certificates cannot cover a Zariski-dense
    set of rational points."""
    return sorry("textbook real algebraic geometry (dimension of semialgebraic sets); NOT READ")


@theorem
def equality_set_nowhere_dense():
    """ND_P: W = {Delta = 0} of P2 has empty interior (hypothesis H16)."""
    return sorry("p2 hypothesis H16: C^1 hypersurface, local reading; global reading GL open")


@theorem
def modelling_semialgebraic_acceptance():
    """A finite exact-arithmetic witness has a semialgebraic acceptance set."""
    return sorry("modelling hypothesis (join J1 of the source leaf)")
