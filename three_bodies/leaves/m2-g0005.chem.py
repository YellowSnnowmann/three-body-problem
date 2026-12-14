"""Leaf m2-g0005: the three kinds B, P, O partition the ten feasible level pairs.

Consumers T-M06 and T2-M12 under parent T.  The micro-obligation is the finite
order-theoretic fact behind "the kind of an orbit is a function of (liminf, limsup)".
The exact claim (m1-extract-t.md line 83, m1-extract-t2.md line 101):

    (lo, L) in {0,1,2,infinity}^2 with lo <= L;
    B: L < infinity;  P: lo = infinity;  O: L = infinity and lo < infinity.
    Exactly one of B, P, O holds for each of the ten feasible pairs; the three kinds
    partition.
    Single step: case on L < infinity; if not, case on lo = infinity.

The four levels are carried by the integers 0, 1, 2 and the sentinel 3, where 3 stands
for +infinity.  On that four-element set:
    B  is  L < 3,
    P  is  lo == 3,
    O  is  L == 3 and lo < 3.
A pair (lo, L) is feasible when lo <= L; there are exactly ten such pairs.

Two proofs are given.

1. `the_single_step_partition` runs the single step on unknowns: it takes cases on
   `L < 3`, and where that fails it takes cases on `lo == 3`.  Each path shows the three
   indicator values and that they sum to 1.  It is stated for every real `lo, L` with
   `lo <= L` and `L <= 3`.  That antecedent is weaker than the obligation's (which fixes
   both levels to the four-element set), so this is a strengthening, not a weakening: it
   covers the ten feasible pairs and more.  `L <= 3` holds on the four-element set because
   its largest level is 3.
2. Ten `@theorem`s, one for each feasible pair, each with exactly that pair's hypotheses
   `lo == l0`, `L == L0` as givens.  Together their hypotheses are exactly the obligation's
   discrete antecedent, and each shows exactly one of the literal B, P, O holds.

`the_ten_feasible_pairs_partition` is an exact enumeration used as a cross-check: it
walks the ten pairs and confirms exactly one kind each and the counts B = 6, P = 1, O = 3.

Joins made by reading, which no program checks:

- Writing +infinity as the sentinel 3 is a naming convention.  The program compares the
  four levels 0, 1, 2, 3 with Python's integer order, which is the level order.  Nothing
  else about infinity is used: no arithmetic with it is performed.
- The finite enumeration's list of levels is the same four-value set.  No orbit, sequence,
  liminf or limsup is involved; this leaf is only the finite order theory the ledger asks
  for.

No `sorry`, no source, no float, no A06 (integral), no A15 (trigonometry), no wave-integral
composition, and no dependency on another leaf.  The desired conclusion is not among the
givens: the givens fix one level pair and nothing about B, P or O.
"""

from chemlean import *

INF = 3  # the sentinel for +infinity
LEVELS = (0, 1, 2, 3)  # the four levels: 0, 1, 2 are finite, 3 is +infinity


def _kinds(lo, L):
    """Return the three truth values (B, P, O) for levels `lo`, `L`, with INF = +infinity."""
    bounded = L < INF
    escapes = lo == INF
    returns = (L == INF) and (lo < INF)
    return (bounded, escapes, returns)


def _feasible_pairs():
    """The pairs (lo, L) of levels with lo <= L.  There are ten of them."""
    return [(lo, L) for lo in LEVELS for L in LEVELS if lo <= L]


def _exactly_one(lo, L):
    """Whether exactly one of B, P, O holds at the pair (lo, L)."""
    return len([kind for kind in _kinds(lo, L) if kind]) == 1


# --- The single step, on unknowns: case on L < infinity, then case on lo = infinity. ---


@theorem
def the_single_step_partition():
    """For every lo <= L with L <= 3, exactly one of B, P, O holds.

    B = [L < 3], P = [lo == 3], O = [L == 3 and lo < 3].  The proof takes cases on L < 3.
    Where L < 3, B holds, and lo <= L < 3 makes P and O fail.  Where L is not below 3, L = 3
    because L <= 3; then either lo = 3 (P holds, B and O fail) or lo != 3, and lo <= 3 then
    gives lo < 3 (O holds, B and P fail).  Each path also shows the three indicators sum to 1.
    """
    lo = unknown("lo")
    L = unknown("L")
    with given(lo <= L, L <= INF):
        b = 1 if L < INF else 0
        p = 1 if lo == INF else 0
        o = 1 if (L == INF and lo < INF) else 0
        if L < INF:
            return show(b == 1) and show(p == 0) and show(o == 0) and show(b + p + o == 1)
        else:
            if lo == INF:
                return show(b == 0) and show(p == 1) and show(o == 0) and show(b + p + o == 1)
            else:
                return show(b == 0) and show(p == 0) and show(o == 1) and show(b + p + o == 1)


# --- One theorem for each of the ten feasible pairs. ---
#
# Each has exactly the pair's hypotheses as givens, and shows the literal B, P, O
# indicators and that they sum to 1.  The ten pairs exhaust the obligation's domain.


@theorem
def pair_l0_L0_is_B():
    """(lo, L) = (0, 0): B holds, P and O do not."""
    lo = unknown("lo")
    L = unknown("L")
    with given(lo == 0, L == 0):
        b = 1 if L < INF else 0
        p = 1 if lo == INF else 0
        o = 1 if (L == INF and lo < INF) else 0
        return show(b == 1) and show(p == 0) and show(o == 0) and show(b + p + o == 1)


@theorem
def pair_l0_L1_is_B():
    """(lo, L) = (0, 1): B holds, P and O do not."""
    lo = unknown("lo")
    L = unknown("L")
    with given(lo == 0, L == 1):
        b = 1 if L < INF else 0
        p = 1 if lo == INF else 0
        o = 1 if (L == INF and lo < INF) else 0
        return show(b == 1) and show(p == 0) and show(o == 0) and show(b + p + o == 1)


@theorem
def pair_l0_L2_is_B():
    """(lo, L) = (0, 2): B holds, P and O do not."""
    lo = unknown("lo")
    L = unknown("L")
    with given(lo == 0, L == 2):
        b = 1 if L < INF else 0
        p = 1 if lo == INF else 0
        o = 1 if (L == INF and lo < INF) else 0
        return show(b == 1) and show(p == 0) and show(o == 0) and show(b + p + o == 1)


@theorem
def pair_l0_Linf_is_O():
    """(lo, L) = (0, infinity): O holds, B and P do not."""
    lo = unknown("lo")
    L = unknown("L")
    with given(lo == 0, L == INF):
        b = 1 if L < INF else 0
        p = 1 if lo == INF else 0
        o = 1 if (L == INF and lo < INF) else 0
        return show(b == 0) and show(p == 0) and show(o == 1) and show(b + p + o == 1)


@theorem
def pair_l1_L1_is_B():
    """(lo, L) = (1, 1): B holds, P and O do not."""
    lo = unknown("lo")
    L = unknown("L")
    with given(lo == 1, L == 1):
        b = 1 if L < INF else 0
        p = 1 if lo == INF else 0
        o = 1 if (L == INF and lo < INF) else 0
        return show(b == 1) and show(p == 0) and show(o == 0) and show(b + p + o == 1)


@theorem
def pair_l1_L2_is_B():
    """(lo, L) = (1, 2): B holds, P and O do not."""
    lo = unknown("lo")
    L = unknown("L")
    with given(lo == 1, L == 2):
        b = 1 if L < INF else 0
        p = 1 if lo == INF else 0
        o = 1 if (L == INF and lo < INF) else 0
        return show(b == 1) and show(p == 0) and show(o == 0) and show(b + p + o == 1)


@theorem
def pair_l1_Linf_is_O():
    """(lo, L) = (1, infinity): O holds, B and P do not."""
    lo = unknown("lo")
    L = unknown("L")
    with given(lo == 1, L == INF):
        b = 1 if L < INF else 0
        p = 1 if lo == INF else 0
        o = 1 if (L == INF and lo < INF) else 0
        return show(b == 0) and show(p == 0) and show(o == 1) and show(b + p + o == 1)


@theorem
def pair_l2_L2_is_B():
    """(lo, L) = (2, 2): B holds, P and O do not."""
    lo = unknown("lo")
    L = unknown("L")
    with given(lo == 2, L == 2):
        b = 1 if L < INF else 0
        p = 1 if lo == INF else 0
        o = 1 if (L == INF and lo < INF) else 0
        return show(b == 1) and show(p == 0) and show(o == 0) and show(b + p + o == 1)


@theorem
def pair_l2_Linf_is_O():
    """(lo, L) = (2, infinity): O holds, B and P do not."""
    lo = unknown("lo")
    L = unknown("L")
    with given(lo == 2, L == INF):
        b = 1 if L < INF else 0
        p = 1 if lo == INF else 0
        o = 1 if (L == INF and lo < INF) else 0
        return show(b == 0) and show(p == 0) and show(o == 1) and show(b + p + o == 1)


@theorem
def pair_linf_Linf_is_P():
    """(lo, L) = (infinity, infinity): P holds, B and O do not."""
    lo = unknown("lo")
    L = unknown("L")
    with given(lo == INF, L == INF):
        b = 1 if L < INF else 0
        p = 1 if lo == INF else 0
        o = 1 if (L == INF and lo < INF) else 0
        return show(b == 0) and show(p == 1) and show(o == 0) and show(b + p + o == 1)


# --- The ten feasible pairs, exactly enumerated. ---


@theorem
def there_are_exactly_ten_feasible_pairs():
    """The level pairs with lo <= L number ten: four over lo = 0, three over 1, two over 2, one
    over 3."""
    pairs = _feasible_pairs()
    return (
        len(pairs) == 10
        and len([1 for lo, _ in pairs if lo == 0]) == 4
        and len([1 for lo, _ in pairs if lo == 1]) == 3
        and len([1 for lo, _ in pairs if lo == 2]) == 2
        and len([1 for lo, _ in pairs if lo == 3]) == 1
    )


@theorem
def the_ten_feasible_pairs_partition():
    """Each of the ten feasible pairs has exactly one of B, P, O, and the counts are 6, 1, 3.

    The three counts add to ten, so the kinds are pairwise disjoint and cover the ten pairs:
    the partition.  This is an exact integer enumeration; every case is one of the ten."""
    pairs = _feasible_pairs()
    if len(pairs) != 10:
        return False
    counts = [0, 0, 0]
    for lo, L in pairs:
        if not _exactly_one(lo, L):
            return False
        b, p, o = _kinds(lo, L)
        if b * (1 - b) != 0 or p * (1 - p) != 0 or o * (1 - o) != 0:
            return False
        counts[0] += 1 if b else 0
        counts[1] += 1 if p else 0
        counts[2] += 1 if o else 0
    return counts == [6, 1, 3] and sum(counts) == 10
