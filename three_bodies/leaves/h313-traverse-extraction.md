# h313-traverse-extraction: from unbounded diameter to a long traverse

Leaf of H31 in [LEAF_B.md](../../LEAF_B.md), kind textbook. It makes
precise the opening of [note 184](../notes/184-b-polar-band.md),
section 1. It is the sibling of [h15](h15-traverse-selection.md) and
adds the exact link between the outer binding and the inner action.

**Verdict: proved-conditional.** Every step is shown, by hand or by
totum, except the intermediate value lemma, which is proved in words
in section 4. Since 2026-12-17 the program calls leaf h15's
`traverse_exists_from_intermediate_values`, the same lemma, which in turn
calls Claim T of the h5 graph-crossing leaf, a named `sorry` there. The statement
is conditional on the joins J1 to J6 below, which no program checks.
They are facts about the three-body flow quoted from notes 95, 183
and 184. Nothing else is assumed. No step needed a correction of the
claim in the task. Points of precision, including one correction to the
claimed uniformity in d, are in section 8.

## Joins by reading (no program checks these)

- **J1 (definitions, note 95 section 1, read).** In the units of note 95,
  r = |q|, R = |Y|, s = q x u, h = Y x V,
  eps = |u|^2/2 - 1/r, B = |V|^2/2 - K/R, A = V x h/K - N with
  N = Y/R, L = s + rho h, E = eps + rho B - Psi, and
  Psi = lambda [alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R].
  E and L are conserved. The inner semimajor axis is a = -1/(2 eps),
  I = sqrt(a), and p = rho sqrt(K)/|L|, so p is constant on a prefix.
  The constants alpha, beta, gamma, K, lambda, nu, rho are positive
  and fixed.
- **J2 (safe prefix).** A safe prefix is a collision-free solution
  segment [0,T] on which the weak floor holds. It may be cut at any
  time and stays safe. All phase variables are continuous on it.
- **J3 (bounds on a safe prefix, note 184 section 1, read; note 95
  section 2, read).** With E near -1/2, pair 12 closest and all gaps
  at least one, there are constants r_max, S_max, depending only on the
  masses, with r <= r_max and |s| <= S_max on the prefix. Hence
  |h| >= sqrt(K)/p - S_max/rho. They are used at every time of the prefix, so "pair 12 closest and
  gaps at least one" must hold along it; note 184 section 1 says pair 12
  remains closest. This persistence is part of what is quoted. These are
  quoted. Their proof by the
  weak floor and the angular momentum bound is not rechecked.
- **J4 (outer Kepler identities, note 95 section 2, read).**
  1/R = K(1 + A.N)/|h|^2 and B = K^2(|A|^2 - 1)/(2|h|^2). So B < 0
  gives |A| < 1.
- **J5 (geometry).** The three gaps are |q| and |Y + beta q|,
  |Y - alpha q|, so diam <= R + r. Read off, not rechecked.
- **J6 (normal form of note 183).** The canonical change of note 183,
  section 1, moves the inner action by O(p^6). So the action of the
  normal form differs from sqrt(a) by O(p^6), and its t by O(p^4). This
  is used only in the closing remark of section 6. Not rechecked.

## Sources

- [Note 184](../notes/184-b-polar-band.md), section 1: read in this
  worktree. It is the only source of the argument.
- [Note 183](../notes/183-b-polar-torque.md), sections 1 and 2: read.
- [Note 95](../notes/95-b-forced-pair.md), sections 1 and 2: read.
- No outside paper. The intermediate value theorem and Taylor's
  formula are elementary and were not looked up.

## 1. Statement

Fix the masses and b0 > 0. H1 asserts that there are eta > 0, p0 > 0,
C0 with the following property. Every safe prefix with

    pair 12 closest,  all gaps >= 1,  0 < p < p0,
    |E + 1/2| <= eta p^2,  f(0) >= b0,        f := -rho B/p^2,

has diam <= C0/p^2 at every time. Call this (H1).

**Lemma (h313).** Suppose (H1) fails for every triple (eta, p0, C0).
Then there is a sequence of safe prefixes P_n, n = 1, 2, ..., with
constants p_n, zeta_n = (E_n + 1/2)/p_n^2 such that

1. p_n < 1/n and |zeta_n| <= 1/n;
2. each P_n ends at a time s_n with R(s_n) p_n^2 > n - 1 (for n large).

Moreover, for every fixed d with

    0 < d,   6 d < b0,   12 d < rho K,                          (D)

there is N(d) such that for every n >= N(d) the prefix P_n contains
times t1 < t2 with

3. f(t1) = 6d, f(t2) = d, and d < f < 6d on (t1, t2);
4. there are s1 < s2 in [t1, t2] with t(s1) = 5d, t(s2) = 2d and
   2d < t < 5d on (s1, s2), where t := (I - 1)/p^2;
5. on all of [t1, t2], and so on [s1, s2],

       f = t - zeta_n - Psi/p^2 - theta,    0 <= theta <= 4 p^2 X^2,
       with |zeta_n + Psi/p^2 + theta| <= kappa_n,

   where X = zeta_n + f + Psi/p^2 and kappa_n := 1/n + C1 p_n^4 + C2
   p_n^2 tends to 0. The constants C1, C2 depend only on the masses
   (C2 = 4 for d <= 1/8, and C2 = 196 d^2 for larger d). The
   formula is exact, not asymptotic;
   the three small terms are bounded by explicit expressions.

Item 5 is the statement "-rho B/p^2 = t - (E+1/2)/p^2 + O(p^2)" of
the task, with the O(p^2) made explicit. Here B is the physical outer
energy of J1 and t is built from the physical osculating a.

## 2. The sequence (negation of H1)

(H1) is "there exist eta, p0, C0 such that for all prefixes". Its
negation is "for all (eta, p0, C0) there is a safe prefix with the
hypotheses and a time where diam > C0/p^2". Take eta = p0 = 1/n and
C0 = n. This gives P_n with p_n < 1/n, |E_n + 1/2| <= p_n^2/n,
f_n(0) >= b0, and a time s_n with diam(s_n) > n/p_n^2. Cut P_n at s_n
(J2). So item 1 holds. Nothing is chosen depending on d.

By J5 and J3, R(s_n) >= diam - r_max > n/p_n^2 - r_max. Multiply by
p_n^2 and use r_max p_n^2 <= 1 for n large:
R(s_n) p_n^2 > n - 1. This is item 2
(`the_diameter_forces_a_large_scaled_radius`). Put M_n := R(s_n) p_n^2.

## 3. The far point

By J1, B = |V|^2/2 - K/R >= -K/R, and rho > 0. So at s_n

    f_n(s_n) = -rho B/p_n^2 <= rho K/(R p_n^2) = rho K/M_n.

Fix d obeying (D). Once M_n >= rho K/d, which holds for n >= N1(d) :=
ceil(rho K/d) + 1, we get f_n(s_n) <= d. This is
`far_point_has_small_binding`.

## 4. Continuity and the first traverse (items 3)

At time 0, f_n(0) >= b0 > 6d (`initial_value_is_above_the_upper_endpoint`).
The function f_n is continuous on [0, s_n]: B is a continuous function
of the phase point, R > 0 on a collision-free prefix, and the flow is
continuous (J2). Write g = f_n and u = 6d, l = d.

**Intermediate value lemma.** Let g be continuous on [0, S], with
g(0) > u > l >= g(S). Then there are 0 < t1 < t2 <= S with g(t1) = u,
g(t2) = l and l < g < u on (t1, t2).

*Proof.* The set Z = {t in [0,S] : g(t) <= l} is closed (preimage of a
closed set), contains S, so it has a least element t2. As g(0) > l,
t2 > 0 and g > l on [0, t2). Letting t increase to t2 gives g(t2) >= l,
and t2 in Z gives g(t2) <= l. So g(t2) = l.

The set W = {t in [0, t2] : g(t) >= u} is closed and contains 0. Let t1
be its greatest element. Since g(t2) = l < u, t1 < t2. Suppose
g(t1) > u. Then by continuity g > u on a neighbourhood of t1, which
contains points of (t1, t2] (as t1 < t2). These lie in W, against
maximality of t1. With g(t1) >= u this gives g(t1) = u. On (t1, t2):
g < u by maximality of t1 (the points are in [0, t2] but not in W),
and g > l by minimality of t2. QED.

Here t2 is "the first lower endpoint" and t1 is "the last upper
endpoint before it". This proves item 3 for n >= N1(d). The lemma is
the one open step of the totum file
(`intermediate_value_selection_of_endpoints`). Since 2026-12-17 it
calls h15's `traverse_exists_from_intermediate_values`: the same
lemma with the same objects (g continuous on [0, S],
g(0) > u > l >= g(S), t2 the least time with g <= l, t1 the greatest
earlier time with g >= u). Read: g = f_n, S = s_n, u = 6d, l = d.

## 5. The segment [t1, t2] stays in a compact band

On [t1, t2] we have d <= f <= 6d. We need three facts. They use only
J1, J3, J4 and the bound zeta_n small.

**(a) The outer orbit is bound and R is large.** f >= d > 0 gives
B < 0, so |A| < 1 by J4. Then 1/R = K(1 + A.N)/|h|^2 with
|A.N| < 1, so R >= |h|^2/(2K). By J3, |h| >= sqrt(K)/p - S_max/rho,
which is at least sqrt(K)/(sqrt(2) p) for p small. So |h|^2 >= K/(2p^2)
and R >= 1/(4 p^2) (`pericentre_floor_on_the_outer_radius`). The
condition 12 d < rho K keeps the outer eccentricity real and positive
at the top of the band:
1 - |A|^2 = 2 f p^2 |h|^2/(rho K^2) by J4, and p^2 |h|^2/K -> 1, give
1 - |A|^2 -> 2 f/(rho K) <= 12d/(rho K) < 1, so |A| is bounded away from 0
(`twelve_d_below_rho_K_keeps_eccentricity_real`). This is not used
in this lemma beyond (a); it is the reason for (D) in note 184.

**(b) The tide.** Take p small enough that r_max <= R/2. Taylor's
formula for 1/|x| about Y, with Hessian norm 2/|x|^3 <= 16/R^3 on the
segment from Y to Y + y, |y| <= R/2, and the cancellation
alpha beta - beta alpha = 0 of the dipole and alpha + beta = 1 of the
monopole, give

    |Psi| <= 8 gamma r^2/R^3 <= 8 gamma r_max^2 (4p^2)^3 = C3 p^6.

(Each of the two terms contributes alpha beta^2 and beta alpha^2 times
8 r^2/R^3; they sum to 8 nu r^2/R^3, and lambda nu = gamma.)
So |Psi|/p^2 <= C3 p^4.

**(c) The inner action.** By J1, eps = E - rho B + Psi. Put
X := zeta_n + f + Psi/p^2. Then eps = -1/2 + p^2 X, so
-1/(2I^2) = eps = -1/2 + p^2 X exactly, since eps = -1/(2a). Hence

    I^{-2} = 1 - 2 y,    y := p^2 X.                           (1)

On [t1, t2], 0 < d <= f <= 6d, so X <= 1/n + 6d + C3 p^4 <= 7d... any
bound <= 1 suffices; take p small so that 0 < y <= 1/4. Then

    t = (I - 1)/p^2,    I = (1 - 2y)^{-1/2}.

Write s = 1/I, so s^2 = 1 - 2y and s >= 7/10 (`y_small_puts_s_in_the_working_range`).
Then with y = (1 - s^2)/2, exactly,

    I - 1 - y = (s - 1)^2 (s + 2)/(2 s)        (`action_identity_term_is_exact`)
              <= (s - 1)^2 (1 + s)^2 = 4 y^2,

because s + 2 <= 2 s (1 + s)^2 for s >= 7/10
(`cubic_bound_for_the_action_remainder`) and (s - 1)(s + 1) = -2y. The
left side is nonnegative. So

    t = X + theta,    0 <= theta <= 4 p^2 X^2.                 (2)

Combine (2) with the definition of X: f = t - zeta_n - Psi/p^2 - theta.
This is item 5. The bound on the three small terms is
|zeta_n| + |Psi|/p^2 + theta <= 1/n + C3 p^4 + 4 p^2 = kappa_n for
p small, since X <= 1. This needs 7d + 1/n + C3 p^4 <= 1, so for d <= 1/8 and n
large. For a larger d allowed by (D), X <= 7d for n large, and theta
<= 4 p^2 X^2 <= 196 d^2 p^2, so C2 = 196 d^2 depends on d. So C1 = C3
and C2 = 4 for d <= 1/8, and the constants do not depend on d there. kappa_n -> 0 since p_n < 1/n.

## 6. The second traverse (item 4) and the closing remarks

Fix d obeying (D) and take n so large that item 5 holds, p is small as
in section 5 and kappa_n < d. Let g = t restricted to [t1, t2], with
u = 5d, l = 2d.

- g(t1) = f(t1) + kappa-sum = 6d + k1 with |k1| <= kappa_n < d, so
  g(t1) > 5d.
- g(t2) = d + k2 with |k2| <= kappa_n < d, so g(t2) < 2d.

(`traverse_endpoints_of_the_action`). The function t is continuous
on [t1, t2], being a continuous function of (a), which is continuous
by J2 and eps < 0. The intermediate value lemma, applied on [t1, t2],
gives s1 < s2 in [t1, t2] with t(s1) = 5d, t(s2) = 2d and 2d < t < 5d
between. This is item 4.

On [s1, s2], f = t - kappa-sum lies in (2d - kappa_n, 5d + kappa_n),
which is inside (d, 6d)
(`middle_of_the_action_traverse_lies_in_the_f_band`). So the t-traverse
sits inside the f-traverse, as the task states.

Quantifier order. First the sequence P_n (section 2), then d, then
n >= N(d) := max(N1(d), N2(d)), where N2(d) is the least n after which
p is small enough for section 5 and kappa_n < d. The prefixes never
depend on d. For fixed n the traverse exists only when d >= f_n(s_n)
(roughly), so d cannot be sent to 0 before n is sent to infinity.
Later sections of note 184 take a diagonal d_k -> 0, n_k >= N(d_k).

Relation to the normal form of note 183. The t above is built from the
physical osculating semimajor axis. Note 183 uses the action of its
canonical change. By J6 they differ by O(p^4) in t, which is below
kappa_n. This is where "O_d(p^2)" in the task statement is used. We do
not recheck J6. Likewise B in note 183's coordinates differs from the
physical B by O(p^7) in scaled outer variables (note 184 states it);
we use the physical B throughout, so this is not needed here.

## 7. What is shown and what is not

Shown by hand: sections 2 to 6, given J1 to J6.
Checked by totum: the scalar steps cited by name. The run is

    uv run totum three_bodies/leaves/h313-traverse-extraction.totum.py
    uv run totum --sorries three_bodies/leaves/h313-traverse-extraction.totum.py

The first reports 11 theorems, 10 resting on assumptions and one on
`sorry`. The second lists that one sorry: the intermediate value
lemma (section 4), which is proved in words above. Since 2026-12-17
it is listed at Claim T of the h5 graph-crossing leaf, through h15.

Not shown: J1 to J6 as statements about the flow. In particular the
bounds r <= r_max, |s| <= S_max of J3 are quoted, and the
domain of note 183 (that |A| > 0 and the inner ellipse is near
circular on the traverse) is not claimed here; it belongs to the
leaves that apply note 183 on the traverse. This lemma gives the
traverse of t in [2d, 5d] and the exact formula (item 5) only.

## 8. Corrections and remarks on note 184

- Item 5 holds with O(p^2) uniform in d for d <= 1/8 (the small d
  that note 184 uses). For larger d under (D) the constant is
  proportional to d^2, as in section 5. The earlier wording "uniform in
  all d" was too strong. Note 184 writes O_d(p^2).
  This is weaker but correct.
- The text says the traverse is of "-rho B/p^2" in [d, 6d] and then of
  t in [2d, 5d]. The second traverse is obtained from the first
  by a second use of the intermediate value lemma, as in section 6, with
  kappa_n < d. It is not enough that f traverses [d, 6d]; the
  smallness of E + 1/2 = o(p^2) is used for the second step.
  h15 section 5 raised a margin point about 13d versus rho K at the
  shifted top end. It does not arise here, since the band for t is
  [2d, 5d] and the band for f is read only on [t1, t2] with
  f <= 6d. In (a) only f <= 6d is used. The condition 12d < rho K
  suffices.
