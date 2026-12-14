"""Leaf m2-g2926: the sign of Omega0'.

Consumer H43NF-04 (child h43-herman-normal-form).  Ledger entry: undefined.

The micro-obligation g2926 has exactly three antecedents:

    w > 0,   |a1 + w| <= w/4,   |bt| <= w/4,

and exactly two conclusions:

    a1 + bt <= -w/2   and   |a1 + bt| >= w/2.

Single step: |a1 + w| <= w/4 gives -5w/4 <= a1 <= -3w/4; adding
-w/4 <= bt <= w/4 gives -3w/2 <= a1 + bt <= -w/2.  The upper bound is the
first conclusion; the lower bound plus a1 + bt <= -w/2 < 0 makes
|a1 + bt| = -(a1 + bt) >= w/2, the second conclusion.

Joins made by reading (no program checks them): none.  Every step is exact
rational algebra on the unknowns below, checked by chemlean's proof search.
No source is used.  No float is used.
"""

from chemlean import *

# The literal implication: plain unknowns and exactly the three antecedents
# in `given`.  Nothing else is assumed.
w = unknown("w")
a1 = unknown("a1")
bt = unknown("bt")


@theorem
def the_sign_of_omega0_prime():
    """w > 0, |a1 + w| <= w/4, |bt| <= w/4 imply a1 + bt <= -w/2 and
    |a1 + bt| >= w/2.

    |a1 + w| <= w/4 folds to a1 <= -3w/4; |bt| <= w/4 folds to bt <= w/4;
    adding gives a1 + bt <= -w/2.  The same bounds with the lower side
    a1 >= -5w/4 and bt >= -w/4 give a1 + bt >= -3w/2; together with
    a1 + bt <= -w/2 < 0 this makes |a1 + bt| = -(a1 + bt) >= w/2.
    """
    with given(w > 0, abs(a1 + w) <= w / 4, abs(bt) <= w / 4):
        return show(a1 + bt <= -w / 2, using=[a1 <= -3 * w / 4, bt <= w / 4]) and show(
            abs(a1 + bt) >= w / 2, using=[a1 <= -3 * w / 4, bt <= w / 4]
        )


# The same claim with w > 0 carried in the domain and only the two absolute
# bounds in `given`.  This is a cross-check on the encoding, not a different
# or weaker claim: the three antecedents are the same.
w2 = unknown("w2", above=0)
a1_ = unknown("a1_")
bt_ = unknown("bt_")


@theorem
def the_sign_of_omega0_prime_with_positive_w_in_the_domain():
    """The same two conclusions from the same three antecedents, w > 0 in the domain."""
    with given(abs(a1_ + w2) <= w2 / 4, abs(bt_) <= w2 / 4):
        return show(a1_ + bt_ <= -w2 / 2, using=[a1_ <= -3 * w2 / 4, bt_ <= w2 / 4]) and show(
            abs(a1_ + bt_) >= w2 / 2, using=[a1_ <= -3 * w2 / 4, bt_ <= w2 / 4]
        )
