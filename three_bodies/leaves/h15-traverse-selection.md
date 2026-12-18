# h15-traverse-selection: pick the traverse of the band

Leaf of H1 in [LEAF_B.md](../../LEAF_B.md), kind textbook. It makes
precise the opening of [note 184](../notes/184-b-polar-band.md), section 1.
Checks: [h15-traverse-selection.totum.py](h15-traverse-selection.totum.py).

**Verdict: proved-conditional.** Every step is shown, by hand or by
totum, given the joins J1 to J6 below, which no program checks. The
one `sorry` in the totum file is the selection of the first and last
endpoint times (completeness of the reals). Section 3 proves it by hand.
Since 2026-12-17 the program calls Claim T of the h5 graph-crossing leaf,
the same lemma, which is named there.

This version corrects and sharpens the previous attempt in four ways:

1. **A gap in the previous section 4 is closed.** It applied
   |t - f| <= eps_n at time 0 and at the far point. The action t of note
   183 is defined only on the band, so that was not allowed. Here the
   traverse of t is taken *inside* the traverse of f (section 4).
2. **12 d < rho K is redundant.** The Kepler identity caps f near rho K/2
   everywhere. So along the contradiction sequence b0 <= rho K/2, and
   6d < b0 already gives 12d < rho K (section 5). For b0 > rho K/2, H1
   holds with no orbit to check, once p is small.
3. **The role of 12 d < rho K is corrected.** The outer eccentricity is
   always real, as |A|^2 >= 0 is an identity. The condition keeps |A|
   *away from zero* on the band, which note 183 needs (0 < |A|) for the
   angle phi = arg(X + i Y1). With d <= b0/12 the margin is uniform:
   |A| >= 1/2 (section 5).
4. **"Long traverse" is derived, not quoted.** From Newton's equation and
   the Taylor bound on the tide, |df/dt| <= C p^7 on the band. So a
   traverse lasts at least 5d/(C p^7) time units, and every point of it
   has half that much on one side (section 6). Note 184 and leaf h14 (its
   J4) only quoted this rate.

## 0. Joins by reading (no program checks these)

- **J1 (definitions, note 95 section 1, read).** In note 95 units,
  q, u, Y, V, r = |q|, R = |Y|, s = q x u, h = Y x V,
  eps = |u|^2/2 - 1/r, B = |V|^2/2 - K/R, A = V x h/K - Y/R,
  L = s + rho h, E = eps + rho B - Psi,
  Psi = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R],
  p = rho sqrt(K)/|L|. E and L are conserved. And the outer Kepler
  identity B = K^2 (|A|^2 - 1)/(2 |h|^2) (note 95 line 112, read; it is
  an identity in Y, V). These hold whichever pair is closest.
- **J2 (safe prefix).** A collision-free solution segment on which all
  gaps are at least one. All phase variables, hence f, are continuous on
  it. It may be cut at any time and stays safe.
- **J3 (leaf h11, read).** Under the hypotheses of H1 with p small: pair
  12 stays the nearest pair, r <= r_max, |u| <= C1 and |s| <= S on the
  whole prefix, with r_max, C1, S depending only on the masses. h11 is
  itself proved up to its own hand joins.
- **J4 (Newton's equation).** The kinetic energy is |u|^2/2 + rho|V|^2/2
  (h11 section 1 derives the weight rho, read). With the potential
  -1/r - rho K/R - Psi this gives rho Y'' = -rho K Y/R^3 + grad_Y Psi.
  Read off E; the Lagrangian form of the Jacobi reduction is not
  rederived.
- **J5 (geometry).** The gaps are |q|, |Y + beta q|, |Y - alpha q|, so
  diam <= R + r.
- **J6 (the action identity, leaves h16 and h313, read).** On the band
  d <= f <= 6d, t = f + e with |e| <= kappa_n, kappa_n -> 0 along the
  sequence (h313 item 5, with zeta_n = (E+1/2)/p^2). t is continuous.
  This is the join the task calls "E + 1/2 = o(p^2) vs f, as per h14".

## Sources

- Notes 183 (sections 1, 2), 184 (section 1), 95 (lines 36 to 115):
  read in this worktree.
- Leaves h11, h12, h14, h16, h313 in this worktree: read (statements and
  the sections cited).
- No outside paper. The completeness of the reals, Taylor's formula and
  homogeneity of derivatives are textbook facts, not looked up.

## 1. The statement being negated, and the sequence

Fix the masses and b0 > 0. Write f = -rho B/p^2. H1 asserts: there are
eta > 0, p0 > 0, C0 such that every safe prefix with

    pair 12 closest, gaps >= 1, 0 < p < p0, |E+1/2| <= eta p^2, f(0) >= b0

has diam <= C0/p^2 throughout. The negation is: for all (eta, p0, C0)
there is such a prefix and a time with diam > C0/p^2.

Take eta = p0 = 1/n and C0 = n. This gives safe prefixes P_n with

- p_n < 1/n, so p_n -> 0;
- |E_n + 1/2| <= p_n^2/n, so zeta_n = (E_n + 1/2)/p_n^2 -> 0;
- f_n(0) >= b0;
- a time s_n with diam(s_n) > n/p_n^2. Cut P_n at s_n (J2).

By J5 and J3, R(s_n) >= diam - r_max. With r_max p_n^2 <= 1 (n large)
this gives M_n := R(s_n) p_n^2 > n - 1, so M_n -> infinity
(`the_diameter_forces_a_large_scaled_radius`).

The sequence is fixed now, once. Nothing below changes it.

## 2. The far point

B = |V|^2/2 - K/R >= -K/R, by definition (J1). This needs no
knowledge of which pair is closest: B is built from the Jacobi vectors.
The task says this bound needs h12; it does not. h11/h12 are needed
only for r <= r_max in section 1. With rho > 0,

    f_n(s_n) <= rho K/(R(s_n) p_n^2) = rho K/M_n =: delta_n -> 0

(`kinetic_term_gives_the_upper_bound_on_f`). For fixed d > 0,
delta_n <= d once M_n >= rho K/d (`large_scaled_radius_puts_f_below_d`).

## 3. The traverse lemma (pure real analysis)

**Lemma.** Let g be continuous on [a, S], and l < u with g(a) > u and
g(S) <= l. Then there are a < t1 < t2 <= S with

    g(t1) = u,   g(t2) = l,   l < g(t) < u for all t in (t1, t2).

*Proof.* Z = {t in [a, S] : g(t) <= l} is closed (preimage of a closed
set under a continuous map), bounded, and contains S. By completeness it
has a least element t2. As g(a) > l, t2 > a and g > l on [a, t2).
g(t2) <= l as t2 is in Z. If g(t2) < l, continuity gives g < l on a
neighbourhood of t2, which contains points of [a, t2) (as t2 > a),
against g > l there. So g(t2) = l.

W = {t in [a, t2] : g(t) >= u} is closed, bounded and contains a. Let t1
be its greatest element. As g(t2) = l < u, t1 < t2, and g(t1) >= u.
If g(t1) > u, continuity gives g > u on a neighbourhood of t1, which
contains points of (t1, t2), against maximality. So g(t1) = u, and
t1 > a since g(a) > u. On (t1, t2): g < u by maximality of t1, and
g > l by minimality of t2. QED.

So t2 is the first time g reaches l, and t1 the last earlier time g is
at u. Every sub-interval of [t1, t2] of positive length has interior
points, and at each of them l < g < u strictly. The totum file marks
this lemma `sorry` (`traverse_exists_from_intermediate_values`), as
totum has no sets of reals. Leaf h313 uses the same lemma (section 4
there) and, since 2026-12-17, calls this one. Also since 2026-12-17 this
one calls Claim T of [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md)
(section 2 there), a named sorry: the same lemma for any continuous
function, with t(s0) >= 5d in place of g(0) > u. Read: t = g - c with
d = (u - l)/3 and c = l - 2d turns its levels 5d, 2d into u, l.

### 3a. Why the `hits` rule does not close it

`hits` (ADR 41) shows a first moment at which a level stops being below
zero. It requires a fixed `rising_by = c > 0` and, at every moment while
the level is below zero, a rate of the level of at least `c`. The lemma
here has only continuity. For the traverse of `f` the file has
`|f'| = |w| <= cap`, with no sign, so `d - f` may rise more slowly than
`cap`; totum refuses it with

    '- f + d' may rise more slowly than 'cap': its change is - w

(recorded in [the retry](h15-traverse-selection.feature-retry.md)). A
level built from `f` has a rate linear in `w`, and `w` may be either sign
in `[-cap, cap]`, so no formula in `f` can have a rate bounded below by a
positive constant. A level not built from `f` cannot see its crossing of
`d`. And `hits` gives one moment, never the pair `t1 < t2` with a strict
interior. The mean value and Taylor rules of ADR 38 give inequalities and
no point. So the sorry stays.

## 4. The two traverses

Fix d with 0 < d < b0/6. (Section 5 shows 12 d < rho K then follows.)

**Traverse of f.** Apply the lemma to g = f_n on [0, s_n] with u = 6d,
l = d. g(0) >= b0 > 6d (`initial_value_is_above_the_upper_endpoint`),
and g(s_n) <= delta_n <= d for n >= N1(d). This gives t1 < t2 with
f(t1) = 6d, f(t2) = d and d < f < 6d on (t1, t2).

**Traverse of t, inside it.** The action t = (I - 1)/p^2 is defined only
on the band; by J6 it is defined and continuous on [t1, t2], where
d <= f <= 6d, with t = f + e, |e| <= kappa_n. Take n >= N2(d) with
kappa_n < d. Then t(t1) > 5d and t(t2) < 2d
(`action_endpoints_lie_outside_the_middle_band`). The lemma on
[t1, t2] with u = 5d, l = 2d gives t1 < s1 < s2 <= t2 with t(s1) = 5d,
t(s2) = 2d and 2d < t < 5d on (s1, s2). There d < f < 6d
(`middle_of_the_action_traverse_lies_in_the_f_band`).

The previous attempt applied the lemma to t on [0, s_n], using
|t - f| <= eps_n at time 0 and at s_n. Neither point need lie in the
band: f(0) may be near rho K/2 and f(s_n) far below zero. The nested
form above uses J6 only where it holds.

## 5. A ceiling on f; why 12 d < rho K; the eccentricity margin

**Ceiling.** By J1, -B = K^2 (1 - |A|^2)/(2|h|^2) <= K^2/(2|h|^2), as
|A|^2 >= 0. So, at every time,

    f <= rho K^2/(2 p^2 |h|^2)                    (`kepler_identity_caps_f`).

From L = s + rho h, rho|h| >= |L| - |s| = rho sqrt(K)/p - |s|, so with
|s| <= S (J3), p^2|h|^2 >= K (1 - x)^2 where x = p S/(rho sqrt K), for
x < 1. Hence

    f (1 - x)^2 <= rho K/2              (`spin_floor_caps_f_near_half_rho_K`).

At time 0 this needs |s(0)| <= S, which h11 gives from r <= 3W and
|u| <= C1 at time 0.

**Consequence 1: b0 <= rho K/2 along the sequence.** f_n(0) >= b0 and
f_n(0)(1 - x_n)^2 <= rho K/2 with x_n -> 0. Letting n -> infinity,
b0 <= rho K/2. Equivalently, for b0 > rho K/2 there is no admissible
start at all once x < 1 - sqrt(rho K/(2 b0)), so H1 holds vacuously
(`a_start_above_half_rho_K_is_empty_for_small_p`).

**Consequence 2: 12 d < rho K is redundant.** 6d < b0 <= rho K/2 gives
12 d < rho K (`twelve_d_below_rho_K_follows_from_six_d_below_b0`). So
the only condition on d is 0 < d < b0/6. Note 184's extra condition is
true but follows.

**What 12 d < rho K really buys.** The task says it makes
e(t) = sqrt(1 - 2t/(rho K)) real. The physical outer eccentricity |A|
is always real. The exact relation (J1) is

    |A|^2 = 1 - 2 f P2/(rho K),     P2 = p^2|h|^2/K,

and e(t)^2 = 1 - 2t/(rho K) is its leading form (P2 -> 1, t -> f).
The leading form would reach zero at t = rho K/2. What the band needs
is |A| bounded *away from zero*: note 183 asks 0 < |A| and its band
-B/p^2 <= b1 < K/2 is exactly f <= rho b1 < rho K/2. Similarly
rho|h| <= |L| + |s| gives P2 <= (1 + x)^2. Take d <= b0/12 (still
"each small d") and x <= 1/10. With f <= 6d on the band,

    |A|^2 >= 1 - 12 d (1 + x)^2/(rho K) >= 1 - (1.1)^2/2 > 1/4

(`outer_eccentricity_stays_away_from_zero`), so |A| >= 1/2 on the
f-traverse, uniformly in d and n. And f >= d > 0 gives |A| < 1.

Remark (checked against h16). Leaf h16 states its join J1 on the wider
band d/2 <= f <= 12d, and its item 4 asks for a domain [d/4, 24d] with
d < rho K/48 (note 183 needs the band top below rho K/2). By
consequence 1, b0 <= rho K/2, so d < b0/24 gives d < rho K/48. The
diagonal choice in section 7 therefore takes d_k < b0/24, not just
d_k <= b0/12. (An earlier draft of this remark named the band as a band
in t and asked only 24 d < rho K; both were wrong.)

## 6. The rate of f and the length of a traverse

On the f-traverse, B < 0, so |A| < 1 and, by J1,
1/R = K(1 + A.N)/|h|^2 <= 2K/|h|^2. With p^2|h|^2 >= K/2 (x small),
R >= 1/(4 p^2). And |V|^2 < 2K/R <= 8 K p^2.

**Rate.** By J4, dB/dt = V.V' + K (Y.V)/R^3 = V.grad_Y Psi / rho. So

    |df/dt| = rho |dB/dt|/p^2 = |V| |grad_Y Psi|/p^2.

**Tide.** Let F(x) = grad(1/|x|). Then grad_Y Psi =
lambda [alpha F(Y + beta q) + beta F(Y - alpha q) - F(Y)]. Taylor's
formula to first order with remainder: the zeroth-order terms cancel
(alpha + beta = 1), the first-order terms cancel
(alpha beta q - beta alpha q = 0). D^2 F is homogeneous of degree -4
and continuous on the unit sphere, so |D^2 F(x)| <= c3/|x|^4 for a
fixed c3. For r <= R/2 the segments stay at |x| >= R/2, so

    |grad_Y Psi| <= lambda (alpha beta^2 + beta alpha^2) r^2 8 c3/R^4
                 = 8 c3 gamma r^2/R^4                (lambda nu = gamma).

With r <= r_max (J3) and R >= 1/(4p^2) >= 2 r_max (p small),
|grad_Y Psi| <= 256 c p^8 with c = 8 c3 gamma r_max^2
(`tide_force_is_order_p_to_the_eighth`). Hence

    |df/dt|^2 <= 8 K (256 c)^2 p^14,   i.e. |df/dt| <= C_f p^7

(`rate_of_f_is_order_p_to_the_seventh`). This is note 184's "O(p^7)".

**Length.** With |f'| <= cap on [t1, t2], f + cap (t - t1) never falls
(`f_falls_no_faster_than_its_rate_cap`, shown by totum's `lasts`,
taking |f'| <= cap as given at every moment). At t2, f = d, so
d + cap (t2 - t1) >= 6d and

    t2 - t1 >= 5d/cap = 5d/(C_f p^7)
    (`a_traverse_lasts_at_least_five_d_over_the_cap`).

The t-traverse [s1, s2] lies inside [t1, t2], where the cap holds. By
J6, t = f + e with |e| <= kappa_n < d, and t(s1) - t(s2) = 3d, so
f(s1) - f(s2) > 3d - 2 kappa_n > d. Hence s2 - s1 > d/cap, which is
also of order d/p^7. (Derived here from the f rate; no rate for t is
quoted from h16.) Every point of [t1, t2] has at least (t2 - t1)/2 time units
of the traverse on one side. For n >= N3(d), 5d/(2 C_f p_n^7) exceeds
any fixed window: 7 inner units (note 184) or 20 (h14 J4). So each
point of the traverse is the centre-side end of a safe window of that
length lying in the traverse. This is "at least one sample in every
long sub-piece": a sub-piece of length at least 2w contains a point with
a window w on both sides.

## 7. Quantifier structure and the diagonal sequence

The order is: masses, b0; then the sequence P_n (section 1); then d;
then n large in terms of d. Precisely, for each d in (0, b0/12] there is
N(d) = max(N1, N2, N3)(d) such that for all n >= N(d) the prefix P_n has
the nested traverses of sections 4 and 6, with |A| >= 1/2 on them.

It is never "first n, then d". For fixed n the f-traverse exists only
for d >= f_n(s_n), which may be as large as delta_n = rho K/M_n; so d
cannot go to zero before n goes to infinity.

The later sections of note 184 need, for each d, finitely many errors
C_j(d) p^{r_j} < d with r_j > 0. Since p_n -> 0, each holds for all
large n. So:

1. Choose d_k in (0, b0/24) with d_k -> 0 (b0/24 is what h16 item 4
   needs; |A| >= 1/2 needs only d <= b0/12).
2. Choose n_k strictly increasing with n_k >= N(d_k) and
   C_j(d_k) p_{n_k}^{r_j} < d_k for the finitely many later errors.
3. Then d_k -> 0, p_{n_k} -> 0, and each term carries a traverse.

The choice in 2 is possible because for fixed k the set of admissible n
is cofinite. If a later section adds a condition, it is a new finite
list for the same d_k, and n_k is chosen again; the sequence P_n is not
touched.

## 8. What is shown and what is not

Shown by hand: the lemma of section 3; sections 1, 2, 4 to 7 given J1
to J6. Checked by totum: every scalar step named above, and the
rate-to-length step by `lasts`. The `sorry` is the lemma of section 3.

Not shown: J1 to J6 as statements about the flow. J3 rests on h11 and
J6 on h16/h313, which carry their own hand joins (notably the normal
form of note 183, H21). The value of c3 is not computed; only its
existence is used.

Corrections to the task text: (i) the far-point bound does not need
h12; (ii) 12d < rho K is implied by 6d < b0 along the sequence;
(iii) it keeps |A| away from zero rather than making it real;
(iv) the action traverse must be nested inside the f-traverse.

## Run

    uv run totum three_bodies/leaves/h15-traverse-selection.totum.py
    uv run totum --sorries three_bodies/leaves/h15-traverse-selection.totum.py

The first reports 16 theorems, 15 resting on assumptions and one on
`sorry`. The second lists that one: the selection lemma of section 3
(since 2026-12-17, at Claim T of the h5 graph-crossing leaf).
