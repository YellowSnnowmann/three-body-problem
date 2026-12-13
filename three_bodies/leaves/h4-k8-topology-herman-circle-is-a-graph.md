# h4-k8-topology-herman-circle-is-a-graph: the Herman circle is a graph in the band

Round 4 escalation leaf of K8 (topology), kind computation (tractability 3/5).
Program:
[h4-k8-topology-herman-circle-is-a-graph.chem.py](h4-k8-topology-herman-circle-is-a-graph.chem.py).
It restates and repairs statement B of
[r2-g3-circle-location-and-graph-form](r2-g3-circle-location-and-graph-form.md)
in the scale-free form (T') of that leaf, and derives the two scale-free
bounds from the centred twist formula of
[r3-k3-twist-chart-split](r3-k3-twist-chart-split.md).

It supplies, through
[r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
R2/Q3 and
[r3-k8-topology-local-barrier](r3-k8-topology-local-barrier.md) J5:

- H-graph: the invariant circle of H4 is the graph `j = c(lambda)` of a
  continuous function, with `3.3 < c < 3.7`;
- [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) Z4
  (the location and the graph form);
- [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
  section 5 (ii).

It eliminates H-N2 (the global extension of the normal-form chart to a
homeomorphism of the whole cylinder): the argument stays on the band and never
extends the chart.

**Verdict: proved-conditional.** Every step from the two named inputs
(J-CENTRED and J-NF below) to the conclusion is shown, by hand or by the
program. The two inputs are joins made by reading; the markdown names them. No
false claim was found in the earlier leaves; this leaf does not repeat their
errors (the refuted fixed bound `|r_lambda| <= 1/20` is not used). Strict
closure is **not** met, because the two inputs are read, not derived here, and
no second agent has checked this leaf.

## Sources, and joins made by reading

**Read in full for this leaf.**

- [r2-g3-circle-location-and-graph-form](r2-g3-circle-location-and-graph-form.md)
  (the whole leaf, especially the T' correction of section 4.2 and the
  location bound of section 4.3).
- [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md) (the whole leaf).
- [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
  sections 1 to 5 (Herman 11.3 as stated, the normal-form items N1 to N4, the
  threshold and the strip bound).
- [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
  sections 3 and 4, and
  [r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md) in
  full (T1 to T3).
- [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) Z4 and
  section 3 step 4.

**Read at header or join level.**

- [h4-k6-herman-output-graph-invariance](h4-k6-herman-output-graph-invariance.md)
  (statement, joins EXIST and EXACT, and the `|psi|` bound of section 4.6),
  [H-ROUND3.md](H-ROUND3.md) section k8, [LEAF_B.md](../../LEAF_B.md)
  sections H, H6, H7, [H-README.md](H-README.md).

**Quoted, nothing rests on it here.**

- Herman, *Asterisque* 144 (1986), VII 11.3 and the second-source reading of
  its constants. **Not read by me.** It is the content of J-HERMAN below.

**Joins made by reading (no program checks them).**

- **J-CENTRED.** On the band `B`, with `omega(lambda,j) = lambda_+(lambda,j) - lambda`
  the increment in turns, the centred twist formula holds:
  `p^3 omega = P(D(t))(1 + r)`, with `||r||_{C^8(j,z)} <= C p^4`, `C` free of
  `p` and of `d`, where `t = d j` is the centred variable and `z = lambda` the
  section coordinate. This is theorem (a) of
  [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md), which is note 185 (5).
  Its own rests are its four readings N185-3, N185-4, U-A, CHG of note 185;
  [r2-g3](r2-g3-circle-location-and-graph-form.md) J1 and J2 are the same
  statement. I did **not** rederive it. Nothing below depends on its proof,
  only on the estimates it states.
- **J-NF (the normal-form chart; this is N1/N2 of h43, restricted to the
  band).** In the chart `Phi(lambda, j) = (lambda, r(lambda, j))` the reduced
  return map `f` is `F(lambda, s) = (lambda + gamma_0 + s mod 1, s + phi(lambda, s))`
  on `|s| <= 1`, with `phi` of class `C^4` and `|phi| <= 1/2`; `Phi` is a
  diffeomorphism of a neighbourhood of `B` onto its image inside the chart,
  and it conjugates `f` to `F`. This is h43 N1 with `n = 0` (the integer is
  absorbed in `gamma_0`) and N2 on the band. **Read, not rederived.**
- **J-HERMAN (the interface this leaf discharges).** The Herman existence
  theorem, applied to `F` on the chart, produces a continuous `psi : S^1 -> R`
  with `|psi| < 1/400` and `F({s = psi}) = {s = psi}`; i.e. the invariant
  circle is the chart graph `r = psi(lambda)`, and `f` of the corresponding
  band set is itself. The bound `|psi| < 1/400` is
  `C2 c Gamma / (6 sqrt 210)` with the pair `(c, C2) = (5, 0.154)` and
  `Gamma = 1/4`: `0.154 * 5 / 4 / (6 sqrt 210) < 0.1925/84 < 0.0023 < 1/400`
  (because `sqrt 210 > 14`). Read from h43 section 4 and the h4-k6 leaves;
  Herman's proof is **not read**.
- **TEXT.** Textbook facts: an `L`-Lipschitz function is continuous; the mean
  value theorem; the intermediate value theorem; a continuous strictly
  monotone function has a continuous inverse. The program `sorry`s record the
  IVT and the continuity step; the rest is scalar arithmetic. No float run is
  used as proof.

The program lists J-CENTRED and J-NF in its header. Neither is a premise of
any theorem in it; each theorem consumes only the numeric consequences in its
`given`.

## 1. Setting

`S^1 = R/Z`. On `B = [2,5] x S^1` with coordinates `(lambda, j)` let
`lambda_+(lambda, j)` be the lifted first coordinate of the return map `f`,
and

    r(lambda, j) = lambda_+(lambda, j) - lambda - n - gamma_0 = omega(lambda, j) - n - gamma_0,

the increment in turns measured from the rigid rotation by `n + gamma_0`
(`n` in `Z` chosen in section 3, `gamma_0` fixed by Herman; the lift exists
because `f` is a degree-one twist map — r2-g3 J3, read). So `r` is the chart
coordinate of J-NF, as a function on the band.

Hypotheses of the lemma (derived in section 2):

- **(S1)** `|r_j| >= m >= 10` on `B`, `m = min_B |r_j|`.
- **(S2)** `|r_lambda| <= m/200` on `B`.

The conclusion: there is a unique continuous `c : S^1 -> (2,5)` with
`r(lambda, c(lambda)) = psi(lambda)`; `3.3 < c < 3.7`; `C = graph(c)` equals
the Herman circle, `f(C) = C`, and `C` is essential.

## 2. The two scale-free bounds, from the centred twist formula (J-CENTRED)

Write `omega = lambda_+ - lambda` for the increment in turns; then `r = omega - n - gamma_0`,
so `r_j = omega_j` and `r_lambda = omega_lambda`. By J-CENTRED,
`p^3 omega = P(D(t))(1 + r_0)` with `||r_0||_{C^8(j,z)} <= C p^4`, `t = d j`,
`z = lambda`, and `P(D) = K I^{-3} (rho/(2D))^{3/2}` (r3-k3 section 0). Put
`q = C p^4`.

**The lambda-derivative.** `D = D(t)` is free of `lambda`, so
`p^3 omega_lambda = P(D) partial_lambda r_0`. Hence `|omega_lambda| <= q' omega`
with `q' = 2q` for `p` small (the factor `2` absorbs `1 + r_0`), and
`|r_lambda| <= q' omega`.

**The j-derivative.** `partial_j omega = partial_j[P(D(t))](1 + r_0) + P(D) partial_j r_0`.
Since `P proportional D^{-3/2}` and `D = t g = d j g` (`g` near `1`),
`partial_j[P(D(t))] = -3d/(2D) P(D) = -(3/(2j)) P(D)` exactly, so

    partial_j omega = -(3/(2j)) P(D) (1 + r_0) + P(D) partial_j r_0
                    = -(3/(2j)) omega + P(D) partial_j r_0.

The correction `P(D) partial_j r_0` obeys `|P(D) partial_j r_0| <= (C p^4 + C d p^4) P(D) <= q'' omega`
(r3-k3 section 0: `partial_j` gains a factor `d`, and `d <= d_0`), so

    |r_j| = |omega_j| >= (3/(2j) - q'') omega >= (3/10 - q'') omega,

because `j <= 5` gives `3/(2j) >= 3/10`. This is the `k = 3/(2j) >= 3/10`
of r2-g3 section 4.1.

**Scale-free ratio.** With `q'' <= 1/8800`, the two displays combine
pointwise: `|r_lambda| <= q' omega <= 4 q' |r_j|`. Let `B_max = max_B |r_j|`.
The leading part of `|r_j|` is `(3/(2j)) omega proportional j^{-5/2}`
(r2-g3 section 4.1, J1), so on `[2,5]`
`B_max / m <= (5/2)^{5/2}`, and `(5/2)^{5/2} < 11` because
`(5/2)^5 = 3125/32 < 121 = 11^2` (program
`the_maximum_j_slope_is_at_most_eleven_times_the_minimum`). Hence

    |r_lambda| <= 4 q' B_max <= 44 q' m <= m/200    (q' <= 1/8800),

which is (S2) (program
`the_lambda_slope_is_bounded_by_four_q_times_the_j_slope`,
`the_lambda_bound_against_the_minimum_needs_the_factor_eleven`). The ratio
`|r_lambda| / |r_j|` is free of `d` and of `omega`: it is this that makes the
estimate **d-uniform even when `omega` is enormous**. (r2-g3 section 4.2
proved the fixed bound `|r_lambda| <= 1/20` is **false** for small `d`; it is
not used here.)

**The minimum.** `m >= (3/10 - q'') min_B omega`. Since `omega = p^{-3} P(D(t))(1+r_0)/p^3`
is of order `p^{-3} d^{-3/2}` and `d <= d_0`, `min_B omega >= 34` for
`p <= p_1` uniformly in `d <= d_0` (r2-g3 section 4.1). Then
`m >= (3/10 - 1/8800) * 34 > 10` (program
`a_large_increment_puts_the_minimum_j_slope_at_least_ten`). This is (S1).

So the two scale-free hypotheses hold on the whole of `B` for `p <= p_1`,
with `p_1` an absolute constant (it only shrinks from r2-g3's `p_1`).

## 3. `r` is strictly increasing in `j` on `B`

By (S1), `r_j` is continuous on `B` (J-CENTRED: `r` is `C^1`, r2-g3 J4) and
never zero. `B` is connected, so `r_j` has one sign. By replacing `j` with
`-j` (or by reading the twist orientation) take `r_j >= m > 0`.

Fix `lambda`. For `j < j'`, the mean value theorem on `[j, j']` gives

    r(j', lambda) - r(j, lambda) >= m (j' - j) > 0.                    (M)

So `r(., lambda)` is strictly increasing, and `j != j'` forces
`r(j,lambda) != r(j',lambda)` (program
`a_definite_j_slope_gives_strict_monotonicity`).

## 4. The oscillation bound at the middle (n chosen)

`gamma_0` is fixed by Herman (J-HERMAN). Choose `n` in `Z` so that
`|r(7/2, 0)| <= 1/2`; this is possible because `n` shifts `r` by an integer
and `r(7/2, 0) = omega(7/2, 0) - n - gamma_0`.

For any `lambda`, let `v = dist(lambda, 0) <= 1/2`. Integrating `r_lambda`
from `0` to `lambda` along the shorter arc, and using (S2),

    |r(7/2, lambda)| <= |r(7/2, 0)| + (m/200)(1/2) <= 1/2 + m/400.      (O)

This is the "weaker oscillation bound" of the task: weaker than r2-g3's
hypothesis (N), `|r(7/2, lambda)| <= 1/2` for all `lambda`, because only `n`
is free when `gamma_0` is prescribed (r2-g3 section 4.4). The program checks
both directions,
`the_middle_oscillation_is_at_most_a_half_plus_m_over_four_hundred` and
`the_middle_oscillation_is_bounded_below_by_minus_the_same`.

## 5. The graph exists, is unique, located, and continuous

**Existence.** Fix `lambda`. By (M),
`r(2, lambda) <= r(7/2, lambda) - (3/2) m <= 1/2 + m/400 - (3/2) m < -1`,
and `r(5, lambda) >= r(7/2, lambda) + (3/2) m >= -1/2 - m/400 + (3/2) m > 1`,
for `m >= 10` (program `the_top_end_of_the_box_is_above_the_circle`,
`the_bottom_end_of_the_box_is_below_the_circle`). By J-HERMAN
`|psi(lambda)| < 1/400`, so `r(2,lambda) - psi(lambda) < 0 < r(5,lambda) - psi(lambda)`
(program `a_circle_value_inside_one_four_hundredth_lies_between_the_two_ends`).
The map `j -> r(j,lambda) - psi(lambda)` is continuous, so the intermediate
value theorem gives a zero `c(lambda)` in `(2,5)`.

**Uniqueness.** By (M), `r(.,lambda)` is strictly increasing, so the zero is
unique (program `the_circle_graph_exists_and_is_unique`, a named `sorry` for
the IVT).

**Location.** At `j = c(lambda)`, `r(c, lambda) = psi(lambda)`. By (M) and (O),

    m |c(lambda) - 7/2| <= |r(c,lambda) - r(7/2,lambda)|
                         <= |psi(lambda)| + |r(7/2, lambda)|
                         <= 1/400 + 1/2 + m/400.

Hence `|c(lambda) - 7/2| <= (1/400 + 1/2)/m + 1/400`; with `m >= 10` this is
`<= 201/4000 + 10/4000 = 211/4000 < 11/200 < 1/5` (program
`the_graph_lies_within_eleven_two_hundredths_of_the_middle`,
`the_graph_stays_strictly_inside_the_band`). So

    3.3 < 7/2 - 11/200 = 3.445 <= c(lambda) <= 3.555 = 7/2 + 11/200 < 3.7.

**Continuity.** Let `u = |c(lambda) - c(lambda')|`, `v = dist(lambda, lambda')`.
Take `c(lambda) >= c(lambda')` (else swap). Then

    r(c(lambda), lambda') - r(c(lambda'), lambda') = integral_{c(lambda')}^{c(lambda)} r_j(s, lambda') ds >= m u,

while the same quantity is also
`[r(c(lambda),lambda') - r(c(lambda),lambda)] + [psi(lambda) - psi(lambda')]`,
of absolute value `<= (m/200) v + |psi(lambda) - psi(lambda')|`. Hence

    m u <= (m/200) v + |psi(lambda) - psi(lambda')|,
    u <= (1/200) v + (1/m) |psi(lambda) - psi(lambda')|

(program `the_graph_function_satisfies_the_lipschitz_estimate`). Since `psi`
is continuous (J-HERMAN), `lambda' -> lambda` gives `u -> 0`: `c` is
continuous. If `psi` is `L`-Lipschitz then `c` is `(1/200 + L/m)`-Lipschitz
(same program). The continuity step is the named `sorry`
`the_graph_function_is_continuous_when_psi_is`.

## 6. `C = graph(c)`, `f(C) = C`, essential; no global N2 extension

**The graph is the Herman circle.** `C = {(lambda, c(lambda)) : lambda in S^1}`.
The chart map `Phi(lambda, j) = (lambda, r(lambda, j))` of J-NF is, by (M),
injective on `B`, with continuous inverse `(lambda, s) -> (lambda, c_s(lambda))`
(argument of section 5, uniform in the level `s`). So `Phi` is a homeomorphism
of `B` onto its image, and `Phi(C) = {s = psi(lambda)}`, the Herman chart
graph (J-HERMAN). Conversely, `{s = psi}` pulls back to `C`: the graph does not
meet the boundary of the box, since `r(2,lambda) < -1 < -1/400 < psi(lambda) < 1/400 < 1 < r(5,lambda)`,
so `Phi(C) = {s = psi}` exactly. Hence `C` **is** the Herman circle.

**Invariance.** `F({s = psi}) = {s = psi}` by J-HERMAN, and `Phi`
conjugates `f` to `F` (J-NF), so `f(C) = C`. No global object is built: the
chart is used only on the band, and (M) is the local diffeomorphism statement.
This is why H-N2 — the extension of the chart to an end-preserving
homeomorphism of the whole cylinder — is **not** needed. (H-N2 was the read
join of [r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md)
and h5 Z4/F3.)

**Essential.** `c` is continuous with values in `(3.3, 3.7) ⊂ (2,5)`, so `C`
is a compact embedded circle contained in the open sub-annulus
`(3.3, 3.7) x S^1` of `B`. The map `lambda -> (lambda, c(lambda))` has first
coordinate the identity on `S^1`, so its class in `H_1(B) = Z` is the
generator: `C` is essential (program
`a_graph_over_the_circle_is_an_essential_circle`,
`the_graph_exactness_for_the_short_strip`). This is exactly J5 of
[r3-k8-topology-local-barrier](r3-k8-topology-local-barrier.md) and R2 of
[r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md),
and it feeds h5 Z4.

## 7. What this settles, and what it does not

- **Settles (given J-CENTRED and J-NF).** H-graph: the invariant circle is a
  continuous graph `j = c(lambda)` in the band, with `3.3 < c < 3.7`, essential
  and `f`-invariant. The band bound is `d`-uniform, because the comparison of
  `|r_lambda|` with the *minimum* positive `j`-slope (S2) is scale free. The
  global chart extension H-N2 is removed from this path.
- **Does not settle.** J-CENTRED (note 185 (5) with its `C^8`
  lambda-derivatives; the four readings N185-3, N185-4, U-A, CHG of
  [r3-k3](r3-k3-twist-chart-split.md)) and J-NF (the normal-form chart, h43
  N1/N2) are joins made by reading. Herman's existence theorem (J-HERMAN) is a
  join; its proof is not read. The IVT and the continuity step are textbook and
  are the program's two `sorry`.
- **Not claimed.** Nothing about points with `j` outside `B`; the extension of
  the circle to the whole cylinder; or any curve that is essential but not a
  graph of a function of `lambda` (the barrier for those is not needed on this
  path — [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
  section 4).

## 8. Sorries and checks run

    uv run chemlean three_bodies/leaves/h4-k8-topology-herman-circle-is-a-graph.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k8-topology-herman-circle-is-a-graph.chem.py

Both report the same: `not finished (19 theorems; resting 2 on sorry, 15 on
assumptions)`. `--sorries` lists exactly two:

1. `the_circle_graph_exists_and_is_unique` — the intermediate value theorem
   plus strict monotonicity; proved in words in section 5.
2. `the_graph_function_is_continuous_when_psi_is` — continuity of the implicit
   function; proved in words in section 5.

The `15 assumptions` are the `given` hypotheses of the scalar theorems (the
scale-free bounds, the mean value gap, the oscillation, location and
Lipschitz estimates); each is proved in the sections above. The other two
theorems (`the_maximum_j_slope_is_at_most_eleven_times_the_minimum`,
`a_graph_over_the_circle_is_an_essential_circle`) are exact rational
arithmetic. The program has no other `sorry`. Not run: the full test suite,
`ruff`, and `--sorries` on `general_theorem.chem.py` (this leaf is not linked
from it; those belong to the final judge).

The hand joins of this leaf: J-CENTRED (r3-k3 theorem (a); r2-g3 J1, J2);
J-NF (h43 N1/N2 on the band); J-HERMAN (h43 section 4 and the h4-k6 leaves,
with `|psi| < 1/400`); TEXT (mean value theorem, IVT, Lipschitz-to-continuous).
No float run is used. No paper is read; Herman 11.3 is quoted through h43 and
the h4-k6 leaves, whose proof status is stated there.
