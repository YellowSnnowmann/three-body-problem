# H5. Crossing contradiction and the radius conversion

Leaf of [LEAF_B.md](../../LEAF_B.md), branch H5, kind reduction. It serves
[note 184 section 5](../notes/184-b-polar-band.md) and
[note 185 sections 5 and 6](../notes/185-b-shrinking-band.md).
Companion program: [h5-graph-crossing-contradiction.chem.py](h5-graph-crossing-contradiction.chem.py).

**Verdict: proved-conditional.** Every step from the hypotheses (Z1 to Z6
and P1 to P5 below) to the radius bound is shown. The hypotheses are
statements of notes 184 and 185 that no program checks. Two steps that
chemlean cannot state (the intermediate value theorem, the separation of a
cylinder by a circle) are `sorry` in the program and proved in words here.
The note's sentences "by section 5 and continuity" and "the correction is
small" hide five precise points. They are in section 7, and one of them (the
lower bound on M, point F1) is a missing hypothesis, not a gap in the idea.

## Joins by reading (no program checks these)

Z, the local part (note 184 s3 to s5, note 185 s3 to s5):

- **Z1 (shadow bound).** On a retained node list the actual base orbit stays
  within base error `delta` of an exact orbit of the graph map `G`, with
  `delta <= C eps^9 / p^5`, `eps = p d`, in the weighted metric of Z3.
  This is the output of
  [h5-two-sided-zero-threshold-decay](h5-two-sided-zero-threshold-decay.md),
  whose own joins J1 to J3 it inherits. I take it as a hypothesis here.
- **Z2 (tube entry).** For `d` in `[exp(-a/p^3), d0]` and a segment with `j = t/d`
  in `[2,5]`, the nodes with `j` in `[5/2, 9/2]` can be trimmed by `L` nodes at each
  end, `L <= C p^-5 log(1/eps)`, so that the rest is in the `p^M` tube. Note 185
  s5 last paragraph (angular windows, note 100) and note 184 s5 first paragraph.
- **Z3 (weighted metric).** The base is measured by `max(eps^-12 |dj|, |dlambda|)`.
  In it `G` and `G^-1` are `(1+b)`-Lipschitz with `b = C eps^9`. This is the
  reading of note 185 s5, "the base j and the normal displacement by eps^-12".
  See F2 for why the weight matters.
- **Z4 (the circle).** `G` extends to a homeomorphism `G~` of the whole cylinder
  `R x S^1` that preserves each end, and `G~` has an invariant circle that is
  the graph `j = c(lambda)` of a continuous function, with `3.3 < c < 3.7`.
  Note 184 s4 (the Herman type theorem on `|r| <= 1`, "the extended base map
  preserves the two ends"); note 185 s5 last lines ("the circle lies near 7/2").
  The location follows from `|r| <= 1`, `r = 0` near the middle and a twist
  `|d omega / dj| >= 10` (note 185 (5): of order `p^-3 d^(-3/2)`).
- **Z5 (step size).** The change of the canonical `t` over one circuit is
  `<= C p^-5 exp(-b0/p^3)`. Without the term F the slow map keeps `t` exactly.
  Note 185 s3, "a circuit changes t by O(p^-5 exp(-b0/p^3)) from the sole term F".
  The step in `j = t/d` is `s <= C p^-5 exp(-(b0-a)/p^3)` for `d >= exp(-a/p^3)`.
- **Z6 (choice of a).** `a` is fixed small enough that `(L+1) s <= 1/2`, `s <= 1/8`.
  This holds because `L` is a power of `1/p` times `log(1/eps) <= a/p^3 + C log(1/p)`, and `s` is a power of `1/p` times
  `exp(-(b0-a)/p^3)`, and `a (B+J+10) < b0` (note 185 s5).

P, the physical part (note 185 s2 and s6):

- **P1 (confinement of the prefix).** On a safe prefix of length at least 80,
  `R >= c0 p^-2`, `xi_ph = 1/(p^2 R) <= xi_max`, the inner separation and the
  offset are `O(1)`, so the binary diameter is at most `C_b`. Note 185 s2.
- **P2 (relation (2)).** `D(t) = -rho B_ph / p^2 + O(p^4 xi_ph^3)` at every point
  of the prefix, with `D(t) = t g`, `g = (I+I_inf)/(2 I^2 I_inf^2)`, and `g` between
  two positive constants. Note 185 (2); `g` from its definition.
- **P3 (monopole).** `B_ph = |V|^2/2 - K/R >= -K/R`, `K > 0`, `rho > 0`.
- **P4 (outer equation).** The outer vector `R` from the barycentre of the pair
  has `R'' = H^2/R^3 - K/R^2 + a_r` with `|a_r| <= c_Q R^-4`; proved in
  section 5 below from the vanishing dipole.
- **P5 (hypothesis of the lemma).** The family of note 185 s1: `0 < p < p0`,
  `|E + 1/2| <= eta p^2`, pair 12 closest, unequal inner masses.

## Sources

- Note 184 s5: **read** (whole section). Note 184 s1, s3, s4: **read in part**, as
  needed for Z4.
- Note 185 s1 to s6: **read**. Note 183: **not read in full**; only its use
  in 184 and 185 is quoted.
- `b_shrinking_band.chem.py`, theorem
  `a_remote_maximum_has_binding_proportional_to_inverse_radius`: **read, not
  run**. Its scalar content is redone here in the program.
- [h5-two-sided-zero-threshold-decay](h5-two-sided-zero-threshold-decay.md):
  **read the header only**. Z1 is its conclusion.
- The invariant curve theorem is used as cited in note 184 (source status
  there): **quoted, not read here**. Nothing here adds to it.
- Jordan type separation and the intermediate value theorem: textbook, proved
  below in the cases needed. No paper is looked up.

## 1. Statement

**Lemma.** Assume Z1 to Z6, P1 to P5. There are constants `C`, `c2`, `d0`, `p1`
and `a > 0` such that for `0 < p < p1`, the following holds for every safe
prefix of length at least 80 that satisfies P5.

1. (Exclusion, 185 s1.) With `h_* = exp(-a/p^3)` and `h_* <= d <= d0`, no segment
   of the prefix has `t(start) = 5d` and `t(end) = 2d`, nor the reverse.
2. (Conversion, 185 s6.) If the prefix has a radial maximum of radius `M`
   with `1/(p^2 M) >= C h_*`, then every point has `R <= C M`, so
   `diam <= C M + C_b`.

Part 1 is section 3 to 4 (the crossing contradiction). Part 2 is sections 5 and
6 and uses part 1 only through `d >= h_*`.

## 2. The segment, and the choice that makes it a traverse

Let `t(s)` be continuous on the prefix. This holds by P1, since the chart of
note 185 s2 is smooth on the domain that contains the whole prefix.

**Claim T.** If `t(s_0) >= 5d` at some time and `t(s_1) <= 2d` at another, then
there are two times between them with `t = 5d` at the first and `t = 2d` at
the second, and `2d < t < 5d` strictly in between, in either order.

Proof. Take `s_0 < s_1`. The set `{s in [s_0, s_1] : t(s) <= 2d}` is closed and not
empty. Let `s*` be its least element. Then `t > 2d` on `[s_0, s*)`. Let `s' = sup {s in [s_0, s*] : t(s) >= 5d}`.
This set is closed and contains `s_0`, so `t(s') >= 5d`. Since `t(s*) = 2d < 5d`
we have `s' < s*`, and `t < 5d` on `(s', s*]`. Continuity at `s'` from the
right gives `t(s') <= 5d`, so `t(s') = 5d`. On `(s', s*)` we have
`2 d < t < 5 d`. If `s_1 < s_0`, apply the same to the reversed
order; the lemma excludes both directions. QED

(This is the `sorry` `a_traverse_with_t_between_2d_and_5d_exists_if_t_turns_below_2d`.
Only the intermediate value theorem is used, and only that.)

The traverse is a segment of a safe prefix of length at least 80. Each point of
the traverse has at least 40 units of safe time in one direction (take the
longer side: `max(s, T-s) >= T/2 >= 40`). So the hypothesis "long enough for the
binary test in one direction" of note 185 s1 holds on it. This is where length
80 comes from (F5).

## 3. The crossing contradiction (part 1)

Suppose a traverse exists. Write `j = t/d`. So `2 < j < 5` on it, and `j` is
`5` at the start and `2` at the end. Number the section nodes (the returns to the
chosen section, near periapsis) in time order.

**Step 1. Nodes sample j finely.** By Z5 and Z6 one circuit changes `j` by at
most `s <= 1/8`. So the first node has `j` in `[5 - s, 5]` and the last has `j` in
`[2, 2 + s]`. In particular the node list is not empty and has many nodes.

**Step 2. Trim.** Let `k_a` be the first node with `j <= 9/2` and `k_b` the last
node with `j >= 5/2`. Then `j(k_a) >= 9/2 - s` and `j(k_b) <= 5/2 + s`. By Z2 the
nodes `k_a + L` to `k_b - L` are in the `p^M` tube.

- *Not empty.* The drop of `j` from `k_a` to `k_b` is at least `2 - 2s`. If
  `k_b - k_a <= 2L` the drop is at most `2 L s`. With `(L+1) s <= 1/2` (Z6)
  this is `2Ls = 2(L+1)s - 2s <= 1 - 2s < 2 - 2s`, a contradiction. So `k_b - k_a > 2L`. (Program: `a_short_segment_cannot_drop_by_two`.)
- *Ends.* The retained first node has `j >= 9/2 - s - L s >= 4`, the retained last
  node has `j <= 5/2 + s + L s <= 3`. (Program:
  `trimmed_ends_still_start_above_four_and_end_below_three`.)

**Step 3. The graph orbit.** On the retained list `0..n` Z1 gives a graph orbit
`g_0..g_n` of `G~` with base distance `delta` from the actual nodes. Z1 gives
this for every `n`, however long. Here is where the argument needs **no prior
confinement of the comparison orbit**: `g_l` is defined by applying `G~`
forwards and backwards from the middle node, and `G~` is a homeomorphism of the
whole cylinder (Z4), so every iterate exists. It is only afterwards shown that
the iterates stay near the band.

In `j` the base error is `delta_j <= eps^12 * delta` (Z3) which is tiny. Reading
`delta` as a plain `j` error instead (a weaker reading, since `eps^12 <= 1`) still gives `delta <= C eps^9/p^5 = C p^4 d^9 << 1/10` for `p < p1`.
So `g_0` has `j >= 4 - 1/10 > 3.7` and `g_n` has `j <= 3 + 1/10 < 3.3`.
(Program: `graph_orbit_starts_above_and_ends_below_the_circle`.)

**Step 4. The circle is a barrier on the extended cylinder.** Let `C` be the
invariant circle of Z4, `U+ = {j > c(lambda)}`, `U- = {j < c(lambda)}`.

- The two sets are open, connected, disjoint, and `A \ C = U+ u U-` where `A = R x S^1`.
  Connected because each is the region over or under the graph of a continuous
  function on the circle.
- `G~` is a homeomorphism of `A` and `G~(C) = C`. So `G~(A \ C) = A \ C`,
  and `G~(U+)` is connected, so it lies in one of `U+`, `U-`.
- `G~` preserves the `+` end: for each `J` there is `J'` with
  `G~({j > J'}) subset {j > J}`. Take `J = 3.7` and a point `x` of `U+` with
  `j(x) > J'`. Then `j(G~ x) > 3.7 > c`, so `G~(x)` is in `U+`. Thus
  `G~(U+) subset U+`, and the same for the `-` end gives `G~(U-) subset U-`.
- `G~^-1` is also an end preserving homeomorphism, so the inclusions are equalities.

Hence an orbit of `G~` that is in `U+` at one node is in `U+` at every
node. That includes backward nodes. The graph orbit has `g_0` in `U+` and
`g_n` in `U-`. This is a contradiction. QED part 1.

The topology step is the `sorry`
`the_circle_separates_the_two_ends_of_the_extended_cylinder`.

### Check (a) in one line

The circle is a barrier **on the extended cylinder** because `G~` is a
global end preserving homeomorphism there, and the argument above uses no
bound on where the orbit goes. Nothing is assumed about the comparison orbit
except that it is an orbit of `G~`. What would break this: if the extension were
only a map of a strip, the orbit could leave the strip before reaching `g_n`.
In our case it cannot (it stays within `delta` of an orbit that is in `[2,5]`),
but the clean barrier needs Z4 as stated. Z4 is the least checked join here
(F3).

**Reverse direction.** If the traverse runs from `j = 2` up to `j = 5` (the earlier
side of the turn in 5.6), number the nodes in reverse time order, or apply the
same steps to `G~^-1`, which is also an end preserving homeomorphism
fixing the circle. Steps 1 to 4 are unchanged with `U+` and `U-` exchanged. The
program proves only the scalar steps, so this symmetry is by reading.

**Z2 reading.** Steps 2 to 4 use Z2 for the whole segment: the retained nodes lie in
the tube and within the strip `2 < j < 5`; they need not have `j` in `[5/2, 9/2]`
(a node between `k_a` and `k_b` may leave that range). The trim count only uses the step
bound `s`, not monotonicity of `j`.

## 4. Why the shadow bound is of the right size

Z1 is a hypothesis, but three consistency checks are cheap.

- **Shear in the weighted metric.** The twist `d omega/dj` is of size
  `p^-3 d^(-3/2)`. With `j` weighted by `eps^12` the shear is
  `eps^12 p^-3 d^(-3/2)`, which is `<= eps^9` since `d <= 1`. Written with `d = u^2`:
  `p^9 u^21 <= p^9 u^18`. (Program:
  `the_weighted_shear_is_below_the_base_error_scale`.) So `b = C eps^9` is the
  right Lipschitz size in the weighted metric (Z3). In the plain metric the
  Lipschitz constant is about `1 + p^-3 d^(-3/2)`, and a recursion with
  `(1+b)^l` would blow up (F2).
- **The recursion closes.** With `r = (1+b)/(1+a)` and `a = kappa p^5 > b`, the normalized
  error obeys `e' <= r e + b`, and `(1 - r) e <= b` is kept by one step.
  (Program: `the_normalized_error_recursion_is_closed_by_the_scalar_invariant`.)
  Then `e (a - b) <= b (1 + a)`, so `e <= C b / p^5 = C eps^9/p^5`.
  (Program: `the_error_at_a_node_is_at_most_the_geometric_sum_bound`.)
- **Direction of the sum.** The error made at node `m` is carried only outward,
  to nodes nearer an end. A node at distance `s_l` from the end gets the
  factor `(1+b)^(s_m - s_l)` times `|w_m| <= C exp(-kappa_2 p^5 s_m)`, and this sum
  converges. If it were carried from the middle across the whole length
  there would be a factor `(1+b)^(n/2)`. The text of note 184 s5 says this, in
  the words "propagated at most its distance to the nearer endpoint".

## 5. The conversion (part 2), step by step

Let `M` be a physical radial maximum, so `R(s_M) = M`, `R'(s_M) = 0`,
`R''(s_M) <= 0`. By P1, `M >= c0 p^-2`.

**5.1 The acceleration (check b).** Put the barycentre of the pair at the
origin, the pair at `x_1, x_2` with `m_1 x_1 + m_2 x_2 = 0`, `m_b = m_1 + m_2`, and
the third body at `R`. The relative acceleration of `R` is

    a_R = -G (m_b + m_3)/m_b * sum_i m_i f(R - x_i),     f(y) = y/|y|^3.

(The acceleration of the barycentre of the pair is the same sum with the
factor `G m_3/m_b`, and the mutual force cancels in it.) Expand `f` at `R`.
The linear term is `-(sum m_i x_i)` `Df(R)` and it is zero. So

    a_R = -K R/|R|^3 + a_r,      K = G (m_b + m_3),
    |a_r| <= (K/2) max|x_i|^2 sup |D^2 f| <= c_Q R^-4,

for `|R| >= 2 max |x_i|`, where `D^2 f` is `O(|y|^-4)`. The binary diameter
is at most `C_b` (P1), so `max|x_i| <= C_b`, and `c_Q` is fixed. The
**dipole is zero** because of the barycentre; the first term is the
quadrupole. I did not compute a sharp value of `c_Q`. Only existence is used.
The radial equation is `R'' = H^2/R^3 + R^ . a_R`, with `H = |R x R'|`, so

    R'' = H^2/R^3 - K/R^2 + a_r^radial,       |a_r^radial| <= c_Q R^-4.

**5.2 The spin ratio at the maximum.** `R'' <= 0` at `R = M` gives
`H^2/M^3 - K/M^2 + a <= 0` with `a = a_r^radial`, so

    H^2/(K M) <= 1 - a M^2/K <= 1 + c_Q/(K M^2).

(Program: `second_derivative_sign_bounds_the_spin_ratio`.) If
`M^2 K >= 3 c_Q` the right side is `<= 4/3`. (Program:
`quadrupole_size_makes_the_spin_ratio_at_most_four_thirds`.) Since
`M >= c0 p^-2`, this holds for `p < p1`. **Check (c), first constant:**
`H_ph^2/(K M) <= 1 + O(M^-2)` is true, and the `O` is `c_Q/K`.

**5.3 The binding.** At the maximum `R' = 0`, so `|V| = H/M` and

    B_ph = H^2/(2 M^2) - K/M = -(K/M) (1 - H^2/(2 K M)).

(Program: `binding_at_a_radial_maximum_is_the_exact_central_formula`.) With
the ratio `<= 4/3`,

    -B_ph >= K/(3M).

(Program: `a_spin_ratio_at_most_four_thirds_leaves_a_third_of_K_over_M`.)
**Check (c), second constant:** `-B >= K/(3M)` is true, and the `1/3` is
`1 - (4/3)/2`. The note's `K/(3M)` is not sharp; with the ratio near 1 it is `K/(2M)`.
Note that `B_ph` is the monopole binding of P3. The quadrupole
enters only through the ratio, not through `B_ph`.

**5.4 The action at the turn.** Write `xi = 1/(p^2 M)`. By P2 at the turn,

    D(t_turn) >= rho K xi/3 - E,       E = c_E p^4 xi^3.

Since `xi <= xi_max` the error is relatively small: `E <= rho K xi/12` as soon as
`c_E p^4 xi_max^2 <= rho K/12`, true for `p < p1`. (Program:
`tidal_error_is_small_relative_to_xi_when_xi_is_bounded`.) So
`D >= rho K xi/4` (program: `binding_term_dominates_the_tidal_error_at_the_turn`),
and `t_turn = D/g >= rho K xi/(4 g_max) =: c1 xi` (program:
`turn_action_is_at_least_a_fixed_multiple_of_xi`; `g > 0` by
`action_binding_has_the_sign_and_size_of_t`). So `t_turn >= c1/(p^2 M)`.
This is the sentence in the note "equation (2) now gives t_turn >= c1/(p^2 M)".

The note says the error in (2) "can be much larger than d at a general point".
That is true and harmless: at the turn the error is `O(p^4 xi^3)`, which is a
small fraction of `xi`, while `d` is chosen of size `xi`, not `h_*`.

**5.5 Choose d.** Put `d = min(d0, t_turn/5)`. Then `d <= d0` and `5 d <= t_turn`.
Also `d >= c2 xi` with `c2 = min(d0/xi_max, c1/5)`, because both
`d0 >= (d0/xi_max) xi` and `t_turn/5 >= (c1/5) xi`. (Program:
`the_chosen_d_is_below_the_turn_and_above_a_multiple_of_xi_in_both_cases`.)
If `xi >= C h_*` and `c2 C >= 1`, then `d >= c2 xi >= h_*`. (Program:
`the_chosen_d_is_at_least_the_exponential_floor`.) So `C = max(1/c2, ...)` makes
`d` admissible for part 1.

**5.6 t stays above 2d.** Suppose some time of the prefix has `t <= 2d`. Then
Claim T gives a traverse, and part 1 excludes it. So `t > 2d` on the whole
prefix, on both sides of the turn and not only near it. The words "by section 5 and
continuity" in the note are Claim T plus part 1.

**5.7 The radius bound.** By P2 and P3, at every point `D(t) <= rho K xi_ph + O(p^4 xi_ph^3)`,
so for `t > 0`: `t <= C1 xi_ph`. (Here `D >= t g_min`, and `xi_ph <= xi_max`
absorbs the cubic term.) With `t > 2d` and `d >= c2/(p^2 M)`:

    1/(p^2 R) = xi_ph >= t/C1 > 2d/C1 >= 2 c2/(C1 p^2 M),    so   R < C1 M/(2 c2).

(Program: `a_time_above_2d_everywhere_bounds_the_radius_by_the_turn_radius`.)
Add `C_b` for the binary diameter. `C = max(C1/(2 c2), 1/c2, ...)` plus `C_b`
absorbed since `M >= c0 p^-2 >= 1`. QED part 2.

## 6. What the lemma proves, and what it does not

It proves that the note's reduction is correct: given Z1 to Z6 and P1 to P5,
one physical radial maximum of radius `M` with `1/(p^2 M) >= C h_*` bounds the
prefix diameter by `C M`. The constants are ineffective, since Z2 and the
invariant curve theorem give no numbers.

It does not prove Z1 to Z6. Z4 (the circle, its location, the extension)
is the join that has the least support in the text: 184 s4 says the extended map
"preserves the two ends" in one sentence. Z2 (the tube entry for a segment
of any length) is the deepest.

It does not give a bound for `M` with `1/(p^2 M) < C h_*`. Those radii are
too large for the hypothesis, and for them the lemma is silent. That is
consistent with note 185 s7: a survivor needs radial maxima of at least
`p^-2 exp(a/p^3)/C`.

## 7. Points the note leaves implicit, found while checking

- **F1. A lower bound on M is needed.** The note's hypothesis
  `1/(p^2 M) >= C h_*` is an **upper** bound on `M`. The step "`H^2/(K M) <= 1 + O(M^-2)`
  is `<= 4/3`" needs `M` **large**. It comes from P1, `R >= c0 p^-2`, which is
  valid on the prefix (note 185 s2, "R >= const p^-2"), not from the stated
  hypothesis. So P1 is part of the lemma and I state it in section 1.
  Without it a prefix could have a small turn at which the ratio bound fails
  (the quadrupole could be as large as the monopole). No claim is made there.
- **F2. The Lipschitz bound `1 + O(p^9)` is true only in the weighted metric.**
  In the plain `(j, lambda)` metric the shear is `p^-3 d^(-3/2)`. The note's wording
  "base j and normal displacement by eps^-12" is easy to read as the weights
  of the normal part only. It must be the weight of `j`. The final error in
  `j` is then smaller than the plain bound, so the conclusion is not weaker.
  This is a point for the author of 185 s5 to confirm.
- **F3. Z4 is stated for a strip, and used on the cylinder.** The invariant
  curve theorem is applied on `|r| <= 1` (184 s4). The barrier argument of
  section 3 step 4 needs an end preserving homeomorphism of the whole cylinder.
  The note says one exists. I did not construct it. A symplectic extension of a
  twist map from a strip is standard but not trivial. If one prefers not to
  use it, one can instead note that the graph orbit stays in the strip, and
  show a barrier inside the strip; that needs the one-step images to
  stay within the strip, which holds with margin, but the side-preservation
  argument is then not purely topological. I did not do this.
- **F4. The discarded ends have to be shown not to eat the traverse.**
  Z2 trims `L` nodes at each end, and the argument needs `n > 0` after the
  trim and the ends still on the two sides of the circle. Section 3 step 2 does
  this with `(L+1) s <= 1/2`, which is Z6. The note says "the loss in t is
  negligible" without a count.
- **F5. The prefix length.** Section 2: length at least 80 gives 40 units in one
  direction at every point. Note 185 s1 says "a fixed length 40 suffices for small
  p", which is the one-sided length. A prefix from launch of length less than 80
  is not covered by this lemma.
- **F6. Continuity of t.** `t` is continuous on the prefix only because the
  chart (1) is defined on the whole prefix (P1). It is not continuous as a
  function on phase space away from the domain. This matters for Claim T.

## 8. Unshown steps, named

- `sorry` in the program (2): the intermediate value theorem, which is Claim T,
  proved above in words; and the Jordan type separation by a graph, proved
  in section 3 step 4 in words, which uses invariance of the circle and end
  preservation only. Run `uv run chemlean --sorries` on the program: it lists exactly these two.
- Hand joins: Z1 to Z6, P1 to P5, F2 and F3. The notes 183 to 185 are the
  place to settle them.
- Not done: no float run. No number in this file is a float result.
- `general_theorem.chem.py` was not run for `--sorries`: this leaf touches no
  file it uses.
