# H77 degenerate apsidal cases

Leaf `h77-degenerate-apsidal-cases` (serves H774, kind new-math).
Program: [h77-degenerate-apsidal-cases.chem.py](h77-degenerate-apsidal-cases.chem.py)
(8 theorems, no `sorry`; it checks real polynomial identities only).

**Status: reduced.** Nothing here proves the orbit claims. Case (c) is closed
for the series part, case (b) is cut to a codimension-two set, case (a) is
reduced to a precise gap. Everything depends on notes 185 to 187, which are
themselves hand proposals.

## Joins made by reading (no program checks them)

1. Note 187 sec 4: the order-six fixed function has pole coefficients at
   u = +i and u = -i equal to 4[(n+il)^2 A + (n-il)^2 C] and
   4[(n-il)^2 A + (n+il)^2 C]. Taken as read, not re-derived.
2. Note 187 sec 2: G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du and AD+JC = -nl/2.
3. g_sigma = (1,-sigma i,0)/2 (note 130 sec 2), so A = (N1 - i N2)/2 and
   C = (N1 + i N2)/2 with N1, N2 the components of N along the two binary
   axes used in 187. I did not check which launch phase fixes those axes.
4. Note 185 (2): D(t) = -rho B_phys/p^2 + O(p^4 xi^3), with xi = 1/(p^2 R),
   B = |V|^2/2 - K/R (note 95), p = sqrt(K)/H + O(p^2), H^2 = S T.
5. Note 186 sec 5 and 185 sec 6: t_launch > 5 h_* gives a bound on R, and
   t_launch < -h_* gives departure. These rest on the open barrier H4.
6. The descent argument (notes 125, 126, 129 sec 6) is used only through
   the statement that adjoined quantities must be bounded, not merely of
   polynomial growth, at the constant point of an arc. That is my reading of
   "subpower growth" in 186 sec 4.

Sources: notes 183 to 187, 128, 129, 130, 181, 95, 185, LEAF_B.md section H.
Read: 185 sec 1 to 3, 186 and 187 in full, 130 sec 1 to 4, 95 definitions.
Only quoted or skimmed: 128, 129, 181 (taken through 130 and 187), 183, 184.
No outside source. Every dynamical claim below is by hand.

## 0. Coordinates for the degeneracy

Write rho^2 = n^2+l^2 = 1-(k.m)^2 and (n,l) = rho (cos th, sin th), th the
angle of the projection of k to the outer plane, measured from N. Then

    nl = rho^2 sin(2 th)/2,   n^2-l^2 = rho^2 cos(2 th),
    nl (n^2-l^2) = rho^4 sin(4 th)/4,   (n^2-l^2)^2 + (2nl)^2 = rho^4.

The last is a chemlean theorem. So |nl| and |n^2-l^2| are never small together
unless rho is small, and rho^2 >= mu is the condition (2) of note 186.
Case (a) is th near 0 or pi/2. Case (b) is th near +-pi/4. They are disjoint
regions, which lets us treat them separately.

## 1. A true arithmetic fact, and why it does not close (a) or (b)

**Lemma 1 (proved, by hand).** In the family of 186 sec 1 with Y.V = 0, the
numbers nl^2, (n^2-l^2)^2 and T are rational of height at most S^c, for a
fixed c depending on B. Hence each is either exactly 0 or at least S^(-c).

Proof. Let kt be the rational vector (r1-r2) x (v1-v2) of the inner pair
after the rational shift to the centre frame; k = kt/|kt|. Then
n^2 = (kt.Y)^2/(|kt|^2 Y^2) and l^2 = (kt.V)^2/(|kt|^2 V^2) are rational,
so are n^2 l^2 and (n^2-l^2). T = |Y x V|^2/S^2 is rational as well. Inner
data are bounded by the floor and E <= -1/4, so heights are polynomial in
S^B. A nonzero rational a/b has |a/b| >= 1/b. QED

So for a rational launch the statement "nl != 0" is an exact, checkable test
(kt.Y != 0 and kt.V != 0), and a nonzero value is at least inverse polynomial.

This does **not** replace the fixed constant mu. The descent needs the
adjoined reciprocal bounded at the constant point of the arc. A reciprocal
of size S^c is a pole on the arc. On such an arc nl -> 0 and the constant
point is the degenerate point itself. This is the whole difficulty of (a)
and (b), and the polynomial bound only says the loss is polynomial.

## 2. Case (b): n^2 - l^2 -> 0 with |nl| bounded below

The determinant 8i nl(n^2-l^2) in 187 sec 4 is stronger than needed. The
two poles are not unknowns, they are fixed numbers. With the join 3,

    P+ = (n^2-l^2) N1 + 2 nl N2,      P- = (n^2-l^2) N1 - 2 nl N2.

These are real polynomials in the launch data, so the same polynomial
identities hold at every complex point of the Zariski closure, where C is
no longer the conjugate of A. The fifth-order pole at u = +i or u = -i
survives iff (P+, P-) != (0,0). The chemlean theorems
`order_six_pole_pair_splits_into_two_real_products` and
`both_order_six_poles_vanish_only_on_a_codimension_two_set` give

    P+ = P- = 0   <=>   (n^2-l^2) N1 = 0   and   nl N2 = 0,

and max(|P+|,|P-|) = |(n^2-l^2) N1| + 2|nl N2| (from max(|x-y|,|x+y|)
= |x|+|y|). Since N1^2+N2^2 = 1-n^2 >= l^2, N1 and N2 cannot both vanish.

**Proposition B (reduction, hand, on joins 1 to 3).** Replace the hypothesis
|n^2-l^2| >= mu in 187 by

    |n^2-l^2| |N1| + 2 |nl| |N2| >= mu.                                  (B)

Sec 4 of 187 then goes through unchanged: pass to a subsequence where
|P+| >= mu/2 or |P-| >= mu/2, adjoin the reciprocal of that one polynomial,
and the fifth-order pole at u = +i (or -i) is nonzero at every complex
constant point. (Adjoining the reciprocal of the sum of squares would not
work, since P+^2 + P-^2 can vanish at complex points with P+ != 0.)

With |nl| >= mu this leaves exactly

    U_b = { sequences with |N2| -> 0 and |n^2 - l^2| -> 0 },

that is th -> +-pi/4 and the projection of N on the binary plane tending to
the first axis. The exact set is n^2 = l^2, N2 = 0. It is codimension two,
not one. On U_b the order-six coefficient dies and the next order is needed.
I did not compute the order-seven row. This is open.

## 3. Case (a): nl -> 0

This case breaks more than sec 4. Two exact facts, both by hand and
checked in chemlean:

* `quadratics_differ_by_a_multiple_of_u_times_nl`: A F - C G = nl u.
* `quadratics_coincide_up_to_scale_when_nl_vanishes`: nl = 0 gives F = (C/A) G.

So for nl = 0 the two signed branches have the **same** zero set, not a
shared point. The disjoint poles used in 187 sec 3 and sec 4 (first order
below six) merge. For nl != 0 the zeros of G and F are apart by a distance
of order |nl|, and the functions A_a, B_1 of the plus and minus branches
are independent over the field of series in the arc parameter, but the
derivative matrix at the constant point has a rank drop that grows with
the number of merging pairs.

What a polynomial lower bound could give (hand sketch, **not proved**): the
relevant minors vanish to some finite order m in nl, so they are at least
S^(-cm) by Lemma 1, and the equation M c = O(x^k) would give c = O(x^k S^(cm))
for k as large as we like. The obstruction is that M c = O(x^k) is not a
fixed linear system: the scalars c_i are the first terms of series in the arc
parameter, and the order at which a scalar first appears mixes with the
orders in nl. At the merged limit the kernel of the rank-deficient matrix is
c_+ = -c_- (leading terms cancel), and what survives is of size |nl| c_+,
whose next-order scalar is not controlled. That is a **second-order
resonance** candidate. It is not a counterexample.

**Why exact nl = 0 is special.** Take l = 0 (V in the binary plane). The
reflection in the plane (N,k), composed with time reversal, fixes the outer
data, because V is perpendicular to that plane. It fixes the inner data iff
the inner separation lies on the line of N's projection or on the
perpendicular. The case n = 0 is the same with a half turn about N. So on
the set

    Sigma = { Y.V = 0, nl = 0, inner phase symmetric (N2 = 0 or N1 = 0) }

the orbit has a time-reversal symmetry, the odd part of every signed pair
cancels by the argument of 187 sec 2, and the ties between the plus and
minus branches are forced, not accidental. Sets of this kind cannot be
excluded by pole comparison. For nl = 0 the chemlean identity gives
P+ = P- = (n^2-l^2) N1, which vanishes exactly when N1 = 0.

**Proposition A (reduction, hand).** On the family of 187 with |nl| >= mu,
sections 2 to 4 hold (with B). For nl -> 0 the missing input is a
quantitative independence statement for two near-coincident quadratics:

  (A') for functions phi_G = R^(2a-2)/G^a and phi_F = R^(2a-2)/F^a with
  F = (C/A) G + (nl/A) u, the Taylor-derivative matrix of the pair at u = 0
  has a nonzero minor of order |nl|^m with explicit m, and the scalars
  attached to the two signs have the relation c_- = -c_+ (1+O(nl)) with the
  O(nl) term not freely chosen.

I did not prove A'. The last clause needs the explicit scalars of 130 sec 2.

## 4. Case (c): T -> 0

In the apsidal family w = 0, so T = |z|^2 - w^2 = |z|^2 (hand, exact). The
hard region of 186 sec 4 is the near-parabolic one, z^2 = 2K, hence T = 2K.
So T is **not** small there. The small-T launches are not in the hard region
at all, because of the sign test. Using join 4 with R = S, xi = T/K:

    K * D(t_launch) = rho T (K - T/2) + O(p^4 T^3).

Two chemlean theorems record the algebra: `apsidal_binding_is_positive_
when_transverse_speed_is_small` (K D >= rho K T/2 for 0 < T <= K) and
`apsidal_binding_vanishes_only_at_zero_or_parabolic_speed` (zero only at
T = 0 or T = 2K).

**Proposition C (reduction, hand, conditional on H6 of note 185).**
For an apsidal launch of the family (1) with 0 < T <= K and
S T >= C0 (ln S)^(2/3):

* t_launch >= c T, with c fixed. The error O(p^4 T^3) is smaller than T
  since p^2 = K/(ST) is small.
* c T / 5 >= exp(-a/p^3), because p^(-3) = (ST/K)^(3/2) grows faster than
  ln(1/T) <= ln S. So 185's barrier applies with d = t_launch/5 and gives
  R <= C/(p^2 d) = O(S) for every later time under NOHIT.
* No pole comparison and no lower bound on T is used. The 187 claim for
  these launches is a Kepler-like bound, not a hard case.

For T in [K, 2K - eps] and T >= 2K + eps the same formula has a sign and a
size independent of S, so 186 sec 5 applies directly. Only |T - 2K| <= eps is
a series case, and there T >= K, so the hypothesis mu <= T is automatic.

**What stays open in (c)** is the low angular momentum plunge:

    U_c = { Y.V = 0, S T <= C0 (ln S)^(2/3) },

that is |Y x V|^2 = ST of order at most (ln S)^(2/3). The third body starts
at rest-like speed at an apocentre S and has pericentre of order
ST/(2K) = O((ln S)^(2/3)). It returns to the binary after about S^(3/2) time.
The tidal barrier needs p -> 0 and a hierarchy at pericentre, neither
holds. It is a near-radial free-fall family. The floor and E <= -1/4 do not
exclude it. D must treat it by another route (for a given rational launch
the test Y.V = 0 and the size of |Y x V|^2 is exact).

## 5. What remains uncovered for D

For a fixed mu > 0, notes 186 and 187 with (B) cover Y.V = 0 launches with
|nl| >= mu, max(|P+|,|P-|) >= mu and S >= S0(mu) (ineffective). The rest is:

| set | exact description | status |
|---|---|---|
| U_a | nl -> 0, includes exact kt.Y = 0 or kt.V = 0 | open, A' missing |
| Sigma | exact nl = 0 with symmetric inner phase | open, symmetry set |
| U_b | |nl| >= mu, N2 -> 0, n^2 - l^2 -> 0 (exact: n^2 = l^2, N2 = 0) | open, order seven |
| U_c | Y.V = 0, ST <= C0 (ln S)^(2/3) | open, no perturbative regime |
| T small, ST large | covered by sign test | Prop C, conditional on H6 |

For a given rational launch D can decide exactly whether nl = 0 and whether
n^2 = l^2 and N2 = 0, because they are rational tests (Lemma 1). Near the
sets the thresholds S0 are not effective, so a finite search cannot tell
which side of a threshold a particular launch is on.

## 6. What is not claimed

* No counterexample family. The symmetric set Sigma is a place where the
  method cannot work, not a place where a result is false.
* The conditions N1, N2 depend on the unread phase convention (join 3).
* The sign test of Prop C uses the barrier H4 of note 184, still open.
* I did not re-derive the order-six coefficient or the pole counts of 187.
