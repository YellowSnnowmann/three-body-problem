"""Leaf m2-g3888: the spin-length equation from the scaled definition of C.

Micro-obligation g3888, serving consumer H21R-04 in the child
`h21-return-map-differentiated` (a leaf under H21).  Ledger entry: undefined.

Exact hypotheses:

    rho > 0, k > 0, p > 0, rk > 0, rk**2 = k;
    rho**2 hh**2 + 2 rho c hh = rho**2 k / p**2 - 1;

and the three definitions

    eta = p hh / rk,   t = p c / (rho rk),   q = p**2 / (rho**2 k).

Exact conclusion:  eta**2 + 2 t eta = 1 - q.

The single step is pure algebra: put the three definitions into both sides and
divide the given equality by rho**2 k.  The positive hypotheses are exactly
what makes those divisions legal; no bound, sign or order is added beyond them.

Joins made by reading (no program checks them): the read-only meaning of the
names in the consumer, namely that `hh` is the outer spin component `H`, `c` is
the constant `C`, `k` is `K`, `rk` is `sqrt(K)`, and that `rho` is the radius
used in `C = (|L|^2 - 1 - rho^2 H^2) / (2 rho H)` with `|L|^2 = rho^2 K/p^2`.
None of that is used by the proof below; the theorem is the polynomial identity
under the antecedents exactly as stated.  No source is read or quoted, no float
is used, and nothing is composed with another leaf.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication, and nothing else.  The
# three defined quantities are built below from these, so they enter as
# definitions and not as further hypotheses.
rho = unknown("rho")
hh = unknown("hh")
c = unknown("c")
k = unknown("k")
p = unknown("p")
rk = unknown("rk")


@theorem
def g3888_spin_length_equation_from_scaled_c():
    """rho**2 hh**2 + 2 rho c hh = rho**2 k / p**2 - 1, with eta = p hh/rk,
    t = p c/(rho rk), q = p**2/(rho**2 k) and rk**2 = k, gives
    eta**2 + 2 t eta = 1 - q.

    Substitute the three definitions and divide the given equality by
    rho**2 k.  The left side becomes

        (p hh/rk)**2 + 2 (p c/(rho rk)) (p hh/rk)
        = p**2 hh**2/k + 2 p**2 c hh/(rho k)
        = (p**2/(rho**2 k)) (rho**2 hh**2 + 2 rho c hh),

    using rk**2 = k.  The right side becomes

        (rho**2 k/p**2 - 1) * p**2/(rho**2 k) = 1 - p**2/(rho**2 k) = 1 - q.

    The two sides of the given equality are equal, so the substituted forms are
    equal after multiplication by the same nonzero factor p**2/(rho**2 k).  The
    hypotheses rho > 0, k > 0 and p > 0 make that factor and the divisions by
    rho**2 k, p**2 and rk legal; rk > 0 and rk**2 = k make the divisions by rk
    legal and turn 1/rk**2 into 1/k.  Nothing else is assumed.
    """
    # Two blocks on purpose: `p > 0` must be in scope while the next fact is
    # built, since it contains a division by p.  A single `given` builds all
    # its facts before assuming any of them.
    with given(rho > 0, k > 0, p > 0, rk > 0, rk**2 == k):  # noqa: SIM117
        with given(rho**2 * hh**2 + 2 * rho * c * hh == rho**2 * k / p**2 - 1):
            eta = p * hh / rk
            t = p * c / (rho * rk)
            q = p**2 / (rho**2 * k)
            return show(eta**2 + 2 * t * eta == 1 - q)
