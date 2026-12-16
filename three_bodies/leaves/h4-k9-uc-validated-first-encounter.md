# h4-k9-uc-validated-first-encounter: a validated Taylor model up to the rational horizon

Leaf `h4-k9-uc-validated-first-encounter` (serves `k9-uc`, kind computation).
Program: [h4-k9-uc-validated-first-encounter.totum.py](h4-k9-uc-validated-first-encounter.totum.py).

**Status: reduced.** The horizon coverage is proved in the hierarchical regime and reduced to one
explicitly named estimate in the bounded-`P` regime. The validated Taylor model is stated and its
scalar remainder and cost arithmetic is checked, but the a posteriori enclosure theorem itself is a
named `sorry` (textbook, not read). The demand that the procedure "terminate under the floor
convention on every grazing/tangential contact" is **refuted** in the strong form; it survives only
on the transversal part of the contact set, and the residual is the tangential-contact exceptional
set `X_tang`, which is the same open object the round-3 near-exact-test leaf calls `X`. One further
correction is carried: the encounter constant `18` used by an earlier draft is a special-case number
valid only for `P <= 4`; for bounded `P <= P1` it is `Theta(P1^(3/2)/sqrt K)`, and the range
`P1 < P < 3*10^4` is covered by neither method. No core-closing claim is made.

This file attacks the lemma itself, not a nearby statement. It never weakens the claim; where the
claim as worded is false it says so and carries the consequence.

## Joins made by reading (no program checks them)

1. **Units and symbols of note 95 sec 1**, read through
   [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md) sec 1, not re-derived:
   `G(m1+m2) = 1`, `K = 1 + gamma` (`gamma = m3/(m1+m2)`), `B = |V|^2/2 - K/R`,
   `h^2 = |Y x V|^2 = S T`, `P = S T/K`, hit size `d = 1`, and the launch is in `Lambda`
   (all pair distances `>= 1` at `t = 0`). The exact Kepler formulas (`B = -K/(2a)`,
   `a = K S/(2K-T)`, `r_p = S T/(2K-T)`, `t_1^2 = pi^2 K^2 S^3/(2K-T)^3`) are in r2-g6b sec 1.
2. **The corrected Kepler fall**, read in full in
   [r3-k9-uc-uc-fall-tracks-kepler](r3-k9-uc-uc-fall-tracks-kepler.md). It is proved-conditional
   there (its own joins 2, 4 and its Bootstrap sorry), for `P >= 3*10^4`, and gives
   `t_1 <= 1.9 S^(3/2)/sqrt K` and the element-drift bounds used below. Imported here; nothing
   extra rests on it.
3. **The near-exact-test context**, read in full in
   [r3-k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md):
   the predicate `HIT(H)`, the windows `N = N0 + W`, the exceptional sets `X = {min d_ij = 1}` and
   `X' = {Y.V has a double zero}`, the perimeter polygon and its Gronwall bound, and the sorries
   `first_pericentre_pass_lies_inside_the_horizon`,
   `high_order_integrator_cost_is_polynomial`, `rational_launches_avoid_the_exceptional_set`.
   This leaf supplies the missing first-pericentre-in-the-horizon step only conditionally.
4. **The kick-formula leaf**, read in full in
   [r3-k9-uc-uc-kick-formula-and-sign](r3-k9-uc-uc-kick-formula-and-sign.md), and the escape leaf
   [r3-k9-uc-uc-escape-open-set-and-refutation](r3-k9-uc-uc-escape-open-set-and-refutation.md):
   used only to say what a genuine refutation of the radius bound would need (`H` there). Not used
   as proof.
5. **Textbook facts, not read:** verified Taylor integration / Taylor models (Moore, Lohner; the
   a posteriori remainder of a truncated Taylor polynomial); ODE existence, uniqueness and
   continuous dependence on finite horizons; Levi-Civita regularisation of the two-body and
   three-body collision; the Kepler problem solved in closed form. Nothing rests on a paper that was
   only quoted.

**Sources and read status.** Read in full: r2-g6b-low-spin-plunge-Uc.md; r3-k9-uc-uc-fall-tracks-kepler.md;
r3-k9-uc-uc-near-exact-test-and-statement.md; r3-k9-uc-uc-kick-formula-and-sign.md;
r3-k9-uc-uc-escape-open-set-and-refutation.md; r3-k9-uc-uc-p0-threshold-computation.md;
H-README.md; H-ROUND3.md; LEAF_B.md sections H, H6, H7. Quoted only, nothing rests on them: notes
95, 183 to 187 (taken through the r2 and r3 leaves), ROUND2/ROUND3 tables. No outside paper was
read. A float run is evidence, not proof; the only floats named below are quoted from the p0 leaf
and marked as such.

## 1. The claim, made precise

Fix rational masses and the rational launch data of `Lambda` (join 1). Let `N0` be the least whole
number with

    N0^2 (2K - T)^3 >= 4 (22/7)^2 K^2 S^3,

and put `N = 4 N0 + 36` (the horizon this leaf computes with; the near-exact-test leaf's
`N = N0 + 18` is smaller and is discussed in sec 2). `N` is a rational function of the data, of order
`S^(3/2)/sqrt K` (`least_horizon_is_order_S_three_halves`).

**Lemma (validated first encounter).** There is a procedure on the rational launch data that returns
one of

* **HIT**, with a rational time `t* <= N` and a certificate that some `d_ij(t*) < 1`;
* **CLEAR**, together with an enclosure, as tight as asked, of the first return `z_1` to the
  apocentre section `Sigma = {Y.V = 0, d(Y.V)/dt < 0}` inside `[0,N]`;
* **CONTACT**, the exact contact state, when the least pair distance on `[0,N]` equals one;

and such that for every `P = S T/K` the first pericentre `t_1` and one inner comparison period of
length `2 pi a_in^(3/2) <= 18` lie inside `[0,N]`. The cost is a polynomial in `S`, in the input
length, and in `log(1/mu)`, where `mu` is the margin of the least pair distance from one.

The three return words match those of the near-exact-test leaf. The two additions over that leaf are
(i) the first-pericentre-in-the-horizon claim is proved in the hierarchical regime and reduced in the
bounded-`P` regime, and (ii) the termination at contacts is analysed. Both are sec 4 to sec 6.

## 2. The horizon covers the Kepler half period (proved)

**`horizon_covers_the_full_kepler_period`.** With `pp = pi < 22/7`, `N0^2 c >= 4 (22/7)^2 K^2 S^3`
where `c = (2K-T)^3 > 0`, one has `N0^2 c > 4 pp^2 K^2 S^3`, i.e. `N0 > 2 t_1^Kepler`,
`t_1^Kepler^2 = pp^2 K^2 S^3/c`. The program shows it from
`((22/7) - pp)((22/7) + pp) K^2 S^3 > 0`. So `N0` is the least whole number above twice the Kepler
apocentre-to-pericentre time (join 1 for the Kepler time).

**`kepler_half_period_is_at_most_two_S_three_halves`.** For `T <= K/2`, `(2K-T)^3 >= 27 K^3/8`, so
`t_1^Kepler^2 <= 4 S^3/K`. With `N0 > 2 t_1^Kepler`, `N0 > 2 sqrt(2) S^(3/2)/sqrt K` at least, and in
fact `N0 > 2 t_1^Kepler >= 2.2 S^(3/2)/sqrt K` (the Kepler time is between `1.11` and `1.71`
`S^(3/2)/sqrt K` for `T in [0,K/2]`).

**`inner_period_is_at_most_eighteen`.** For the inner semi-major axis `a_in <= 2` (r2-g6b sec 2a:
`a_in in [1/2,2]` on the floor), `(2 pi a_in^(3/2))^2 <= 4 (22/7)^2 8 < 324 = 18^2`. So one inner
comparison period is at most `18` in the units of join 1.

**`horizon_covers_encounter_and_one_inner_period`.** If `t_1 <= 4 S^(3/2)/sqrt K + 18` and
`N0 >= 2 S^(3/2)/sqrt K`, then `t_1 + 18 <= 4 S^(3/2)/sqrt K + 36 <= 4 N0 + 36 = N` (the program's
linear step). So the entire first-pericentre-in-the-horizon claim is exactly the **fall estimate**

    (F)   t_1 <= 4 S^(3/2)/sqrt K + 18   for every P in the family.

Everything else in the lemma's horizon part is the three program theorems above. The rest of this
leaf is about (F).

## 3. The pure Kepler fall (proved)

The four program theorems of part 2 of the `.totum.py` are the exact two-body radial fall, and they
are the skeleton of (F).

Write `u = R/S`, `t = T/K`, and let `R'` be the radial speed. Using `B = T/(2S) - K/S` and
`h^2 = S T` (join 1, the Kepler launch),

    R'^2 = 2B + 2K/R - h^2/R^2,   and   K u^2 S^2 R'^2 = K^2 S (1-u)((2-t)u - t).

This is `radial_speed_factorisation_identity` (cleared, an identity in `K, S, T, u > 0`). The
pericentre is `u_p = t/(2-t)`, the zero of the second factor, and `(1-u)(2-t)(u-u_p) >= 0` for
`u_p <= u <= 1` (`radial_speed_is_nonnegative_above_the_pericentre`), so `R'^2 >= 0` on the fall.

* **Outer zone `u in [1/2,1]`.** `(2-t)u - t >= u^2/4`, so `R'^2 >= K(1-u)/(4S) =
  K(S-R)/(4S^2)`, giving `int dR/|R'| <= 4 S sqrt(S/2)/sqrt K = 3 S^(3/2)/sqrt K`
  (`outer_zone_speed_squared_at_least_two_K_over_S_times_gap`,
  `outer_zone_time_integral_is_at_most_three_S_three_halves_over_root_K`).
* **Middle zone `u in [u_p,1/2]`.** `(1-u)(2-t) >= 3 u^2`, so `R'^2 >= 3K(u-u_p)/S`, giving
  `int_{u_p}^{1/2} du/sqrt(3(u-u_p)) = (2/sqrt 3) sqrt(1/2 - u_p) <= 1` in the same units
  (`middle_zone_speed_squared_at_least_three_times_the_distance_from_pericentre`,
  `middle_zone_time_integral_is_at_most_one_S_three_halves_over_root_K`).
* **Sum.** `t_1^Kepler <= (3 + 1) S^(3/2)/sqrt K = 4 S^(3/2)/sqrt K`
  (`total_fall_time_is_at_most_four_S_three_halves_plus_eighteen`, with the `+18` left for the
  encounter region, sec 4).

So the **pure Kepler** fall satisfies (F) with room. The whole content of (F) for the real
three-body orbit is that the real radial fall is not slower than this Kepler fall by more than the
error the two extra theorems absorb.

## 4. The fall estimate (F) for the real orbit

The real radial motion is the Kepler one plus the tidal force `F` of the pair (r2-g6b / r3
fall-tracks sec 1): with `Y` the third body about the pair centre,

    R'' = h^2/R^3 - K/R^2 + F.Y/R,   |F| <= 12 K r^2 / R^4   (r <= R/2),

and `h, B` are osculating (`h' = Y x F`, `B' = V.F`). Two regimes.

### 4a. Hierarchical regime `P >= 3*10^4` (proved-conditional, import)

Here [r3-k9-uc-uc-fall-tracks-kepler](r3-k9-uc-uc-fall-tracks-kepler.md) proves the corrected
statement: the inner pair stays tight (`eps(t) - eps(0)` bounded by `1/8`, so `r <= 8`), the elements
drift within relative `O(P^-2)`, and `t_1 in [0.24, 1.9] S^(3/2)/sqrt K`. Hence (F) holds:
`t_1 <= 1.9 S^(3/2)/sqrt K <= 4 S^(3/2)/sqrt K`. This is the import of join 2; it is
proved-conditional (its own sorries), so (F) in this regime is conditional.

### 4b. Bounded regime `P <= P1` (reduced to one named estimate)

Fix a constant `P1` (the near/mid boundary of the task; any fixed constant will do, the fields
suggest about `12`, p0 leaf sec 5). The r3 import needs `P >= 3*10^4`, so it does not apply. Here
there is no hierarchy at the encounter and the tide is not small. I prove the part of (F) that is
provable and isolate the rest.

**Step 1 (outer fall is at most the Kepler bound).** Pick `R_mid = max(2 P1, 64)` (a fixed
constant). On `R >= R_mid` we have `R >= 2P = 2 h^2/K`, so `h^2/R <= K/2`, hence

    R'' <= -K/(2R^2) + |F|/R <= -K/(2R^2) + 12 K r^2/R^5.

While the inner pair is tight (`r <= 8`, sec 5 step 1 below), `|F|/R <= 768 K/R^5 <= K/(4R^2)`
once `R^3 >= 3072`, i.e. `R >= 14.6`; the choice `R_mid >= 64` gives this with room. So
`R'' <= -K/(4R^2) < 0` on `R >= R_mid`. So `|R'(t)|` is strictly increasing on the region
`R >= R_mid`, and its square obeys `d/dt(|R'|^2/2) >= K/(4R^2)`. Comparing with the free fall
`v^2 = (K/2)(1/R - 1/S)` from rest at `R = S` and integrating,

    t(R = R_mid) <= (pi / sqrt 2) S^(3/2)/sqrt K,

which is at most `3 S^(3/2)/sqrt K` for `S` large (the program's outer+middle zone bound is the same
number; the constant `4` in (F) leaves the slack). **This step is proved**, up to the join that
`r <= 8` on the fall (Step 1 of sec 5, and the bootstrap in sec 5 below).

**Step 2 (the encounter region `R <= R_mid`).** This is the genuinely non-hierarchical part. Here
`R = O(P1)` is bounded independently of `S`, so the fall time in it is `O(1)` in `S`; but the
estimate of (F) needs an *explicit* constant. The elementary bound is: on `R <= R_mid` the third body
moves in a compact configuration space while all pair distances stay `>= 1` (NOHIT), so its speed is
at most `sqrt(2(E - U_min)) = O(1)` and the time is at most `R_mid` divided by the least radial speed
on the traverse; the least radial speed is attained at the first apse `r_p` where it is zero, and the
Kepler tail `int_{r_p}^{R_mid} dR/|R'|` with `|R'| ~ sqrt(R - r_p)` converges, giving

    t_enc <= (pi/2) R_mid^(3/2)/sqrt K = Theta(P1^(3/2)/sqrt K).                       (ENC)

`(ENC)` is stated, but its proof needs the tide controlled on the whole compact region --- the very
place where the r3 element bounds do not reach --- and first variations of the osculating binding of
order `r^2/R^3` are not small there. I have not written a proof of `(ENC)` with an explicit
constant. It is the named sorry `encounter_time_is_bounded_independent_of_P`.

**Correction (R1).** An earlier draft of the program folds this region into "`R <= 8` takes at most
`16/sqrt K <= 18`". That is a *special-case* number valid only for `P <= 4` (`R_mid = 2P <= 8`).
For a general bounded `P <= P1` the constant is `Theta(P1^(3/2)/sqrt K)` by `(ENC)`, e.g. `~90/√K`
at `P1 = 12`. The literal `18` in (F) is therefore **false** for bounded `P` unless `P <= 4`; the
horizon `N = 4 N0 + 36` must absorb `Theta(P1^(3/2)/sqrt K)`, which it does easily since
`N0 = Theta(S^(3/2)/sqrt K)` and `P1` is a constant. So (F) with its constant corrected survives;
(F) with `18` does not.

**Correction (R2): the mid gap.** For `P1 < P < 3*10^4` neither method applies: the r3 import needs
`P >= 3*10^4` and the bounded argument needs `P <= P1` (its constant blows up like `P^(3/2)`). This
interval is not covered by the lemma as worded. On the fields it is non-empty whenever
`C0 (ln S)^(2/3)/K > P1` (the mid regime is not empty). I record it as an open obligation, not as
proved.

**Result for sec 4.** (F) is proved in the hierarchical regime (conditional on join 2), reduced in
the bounded regime to `(ENC)`, and not established on `P1 < P < 3*10^4`.

## 5. The bootstrap that keeps the inner pair tight on the fall

Steps 1 and 4b use `r <= 8` (indeed `r <= R/2`) on `[0,t_1]`. The r3 fall-tracks proof supplies this
only for `P >= 3*10^4` (its closing (c)). For bounded `P` it is not available, and I state it as a
named hypothesis rather than prove it:

**Hypothesis (TIGHT).** On `[0, t_1]` the inner semi-major axis satisfies `a_in(t) in [4/9, 4]`, so
`r <= 8 <= R/2` while `R >= 16`.

(TIGHT) is exactly the small-tide hypothesis at the two ends of the fall; near the encounter
(`R = O(P1)`) it is the statement that the pair is not disrupted before the first apse, which is true
on NOHIT launches with `E <= -1/4` but is a dynamical claim I do not prove here. It is the named
sorry `inner_pair_stays_tight_on_the_bounded_fall`. Together with `encounter_time_is_bounded...`,
it is the whole of what is missing from (F) in the bounded regime.

## 6. The validated Taylor model (the computation)

The procedure of sec 1 is the Taylor-model integration of the three-body flow on `[0,N]`.

**Step model.** Write `z = (x1,x2,x3, v1,v2,v3)`, `z' = F(z)`, `|z| = max_i max(|x_i|,|v_i|)`. On a
step `[t_k, t_k + h]` form the degree-`q` Taylor polynomial `p_k` of the flow at `z_k` (coefficients
from the elementary differentials of `F`, or from automatic differentiation). Let `T_k = p_k([0,h])`
be its range (a rational box, in interval arithmetic).

**A posteriori remainder.** `taylor_model_remainder_theorem` (named sorry, join 5): if the field is
analytic on a tube around `T_k` with pair distances `>= d/2` and `|z^(q+1)| <= M_q` there, then the
true flow `z(t_k + tau)` lies in `p_k(tau) + [-r, r]` with `r = M_q h^(q+1)/(q+1)!`, and the
derivative is bounded likewise. The scalar consequence is the geometric decay checked in the program:

* `taylor_remainder_halves_with_each_order`: with `M_q <= A (q+1)! B^(q+1)` and `h <= 1/(2B)`, the
  remainder is `<= A rho^(q+1)` with `rho = B h <= 1/2`, so each extra order halves it
  (the program shows `r <= A` and `2 r' <= r`).
* `taylor_order_grows_like_the_logarithm_of_the_inverse_error`: reaching `rem <= eps` needs
  `2^q >= A/eps`, i.e. `q = O(log(A/eps)) = O(log(1/eps))`.
* `derivative_growth_rate_is_polynomial_in_the_inverse_floor`: on a tube with pair distances `>= d/2`
  the analytic rate is `B <= x d^-3` for fixed data `x`, so `h = 1/(2B) >= d^3/(2x)`.

**Cost.** `steps_to_cover_the_horizon`: with `h >= 1/(4B')` the number of steps is at most
`4 B' N + 1`; `total_cost_is_polynomial_in_horizon_bits_and_length`: the total work is
`(4B'N + 1) q^2`, a polynomial in `N = O(S^(3/2))`, in `B' = O(d^-3)`, in the bits
`q = O(log(A/eps))` and in the input length. This is the polynomial cost the task asks for, and it
rests on the sorry `high_order_integrator_cost_is_polynomial` already recorded in the near-exact-test
leaf (join 3, join 5).

**Why a Taylor model and not the polygon.** The near-exact-test leaf's perimeter polygon decides
`HIT1` with a cost finite but exponential in `L H = O(M S^(3/2))` (its sec 3.6). The Taylor model
replaces the exponential by the polynomial above. This is the only content of sec 6; the *soundness*
of the enclosure is the same textbook join, not a new theorem, and it is a sorry here.

## 7. Regularisation: the `T = 0` radial fall

`T = 0` means `h = 0` (the section degenerates: `|Y x V| = 0`), the third body falls along a line
through the pair centre. The program's `radial_fall_is_the_T_zero_case` checks the algebra: at
`t = 0`, `u_p = 0` and `phi(u) = (1-u) * 2 * u / u^2 = 2(1-u)/u`, so

    R'^2 = (K/S) * 2 (1-u)/u = 2K(1/R - 1/S),

the exact radial free fall; the outer-zone and middle-zone estimates of sec 3 hold with `u_p = 0`. The
pericentre is `r_p = 0`: the third body reaches the pair centre. NOHIT forbids a pair distance `<= 1`,
so such a launch either hits (and leaves the family) or is excluded; but the *time* bound (F) is the
**smallest** here (radial fall is the fastest), so `T = 0` never strengthens the estimate. So `T = 0`
is regularised by the estimate itself: the formulas of sec 3 are polynomial in `T` and extend to
`T = 0`, and no division by `T` or by `h` is used. The only place a `1/T` could appear is the Kepler
eccentricity `e_0 = (K-T)/K`, which is `1` at `T = 0` (parabolic) and is not used numerically. The
procedure's test for `T = 0` is the rational test `|Y x V|^2 = 0`.

## 8. Termination at contacts, and the refutation of "terminate on every grazing launch"

The floor convention gives a distance predicate: `HIT` if some `d_ij < 1`, `CLEAR` if all
`d_ij > 1`. The near-exact-test leaf (its sec 1 item 1, sec 3.5) shows `a_grazing_distance_has_no_
certificate`: at a launch whose least pair distance over the window is exactly one, every enclosure
of radius `eps` leaves both `d < 1` and `d > 1` open, so **no finite computation decides the
predicate**. The lemma as worded asks instead to "regularise ... so the procedure terminates under the
actual floor convention; do not merely run forever on them". That demand is **refuted**:

**Refutation (R3).** Let `X = { launches : min_{[0,N]} min_ij d_ij = 1 }`. On `X` the HIT search and
the CLEAR search both fail to terminate, because their certificates are sound (`clear_and_hit_certifi
cates` of the near-exact-test leaf) and mutually exclusive; the third output CONTACT can only report
an enclosure that brackets one, never the value `d = 1` exactly, since the minimum over the window is
the value of an ODE solution at an interior time and no zero test for such values is known. So the
procedure does not terminate with a decided output on `X`. This is not a defect of the Taylor model;
it is the difference between an open and a closed condition, and it is unavoidable.

What survives, and is sharper than the round-3 statement:

**Transversality saves all but `X_tang`.** Split `X` by the contact type at the first least-distance
time `t*`:

* If the first contact is **transversal** (`d/dt d_ij != 0` at `t*`), then `d_ij` crosses one and the
  orbit has values `d_ij < 1` at nearby rational times, so the HIT search terminates (finds a
  rational `t` with computed `d + 2 eps < 1`). Transversal contacts are HIT-decidable.
* If the contact is **tangential** (`d_ij = 1` and `d/dt d_ij = 0` at `t*`, a double zero of
  `d_ij - 1`), then the two-sided sign test does not end. This is the true exceptional set
  `X_tang = { min d_ij = 1 and the minimum is attained tangentially }`, a closed condition of one
  more equation than `X`. It is the same object the near-exact-test leaf writes as its `X'` for the
  section `Y.V` and as the open sorry `rational_launches_avoid_the_exceptional_set`.

So the correct statement is: **the procedure terminates on `X \ X_tang`, and on `X_tang` it runs for
ever; deciding `X_tang` is the open obligation `tangential_contact_set_is_decided_or_avoided`.** The
task's hope that regularisation removes the non-termination is not met.

**The `T = 0` and tangential cases are already regularised as far as they can be.** `T = 0` is a
degenerate *initial* event, decidable exactly by a rational test at `t = 0` (sec 7). A tangential
contact at an *interior* time is the irreducible obstruction of `(R3)`. The near-exact-test leaf's
`X'` (double zero of `Y.V`) is a tangential contact of the section, handled by the same split.

## 9. Cost statement (as the task requires)

The cost of the procedure of sec 1 is, by sec 6:

    polynomial in  S,  the input length,  and  log(1/mu),

where `mu` is the margin `|min_ij d_ij - 1|` (the quantity that `log(1/margin)` in the task means).
It is **not** polynomial in `S` alone: `mu` is not bounded below in terms of `S` and tends to zero at
`X` (near-exact-test leaf sec 1 item 3, sec 3.6). The horizon is `N = O(S^(3/2)/sqrt K)`, and the
step count and per-step order are as in sec 6. No claim is made that the cost is uniform in the
data; the constants carry `P1`, the masses and the floor.

## 10. What is shown, what is open

**Shown (hand, with the scalar arithmetic in the `.totum.py`):**

* H1. The horizon covers twice the Kepler half period plus 18 (`N0 > 2 t_1^Kepler`, `N = 4N0 + 36`).
* H2. The pure Kepler radial fall from `S` to `r_p` is at most `4 S^(3/2)/sqrt K` (four zone pieces,
  cleared identities).
* H3. `T = 0` is the radial specialisation, polynomial in `T`, no division by `T`.
* H4. Taylor-model remainder geometric decay and the polynomial cost count.
* H5. The stop-rule trichotomy and transversality of contacts.
* H6. `(ENC)`'s order `Theta(P1^(3/2)/sqrt K)` as the correct encounter constant (the `18` is
  special to `P <= 4`).

**Open (named sorries):**

1. `taylor_model_remainder_theorem`: the a posteriori Taylor enclosure and the derivative bound on a
   floor tube (textbook Moore/Lohner, join 5). Carries the soundness of sec 6.
2. `encounter_time_is_bounded_independent_of_P`: `(ENC)` with an explicit constant, i.e. the
   encounter-region fall time in the bounded regime (sec 4b).
3. `inner_pair_stays_tight_on_the_bounded_fall`: hypothesis (TIGHT) for the bounded regime (sec 5).
4. `mid_range_covers_P1_to_three_ten_four`: the gap `P1 < P < 3*10^4` (sec 4b, correction R2).
5. `tangential_contact_set_is_decided_or_avoided`: `X_tang` (sec 8, refutation R3).

**Refutations carried forward.** (R1) The encounter constant `18` is false for bounded `P`; the
correct order is `Theta(P1^(3/2)/sqrt K)`. (R2) `P1 < P < 3*10^4` is covered by neither the Kepler
import nor the bounded argument. (R3) The procedure does not terminate on the tangential-contact set
`X_tang`; regularisation cannot remove this, and the correct statement is termination on
`X \ X_tang`.

**Consequence for the parent.** k9-uc still needs the exact `U_c` test (near-exact-test leaf), the
kick remainder and a certified `P0`. This leaf supplies the horizon coverage *mechanism* and the
Taylor-model cost, removes the unsupported first-pericentre-horizon assumption in the hierarchical
regime, and shows the first-pericentre claim in the bounded regime is exactly `(ENC)` + `(TIGHT)`.
It does **not** close k9-uc, and it does not make the radius bound `R <= S^c` true or false; that is
the `U1'` dichotomy of the escape leaf, still open.

## 11. Sources read and joins, restated

Read (full text): r2-g6b-low-spin-plunge-Uc; r3-k9-uc-uc-fall-tracks-kepler;
r3-k9-uc-uc-near-exact-test-and-statement; r3-k9-uc-uc-kick-formula-and-sign;
r3-k9-uc-uc-escape-open-set-and-refutation; r3-k9-uc-uc-p0-threshold-computation; H-README;
H-ROUND3; LEAF_B sections H, H6, H7. Quoted only (through the leaves), not read directly: notes 95,
183 to 187. Not read: textbook Taylor integration, ODE existence, Levi-Civita regularisation, the
Kepler proof of the p0 leaf (join 1). No outside paper was read; nothing rests on a quoted source.

Joins made by reading, not by program: join 1 (units and Kepler formulas), join 2 (the r3 fall
tracks import), join 3 (the near-exact-test context and its sorries), join 5 (textbook Taylor
integration, ODE existence, Levi-Civita). Every unshown step is a named sorry in sec 10. A float run
is evidence, not proof; the only float numbers (the p0 leaf's `P0 ~ 12`) are quoted as evidence and
support only the choice of the constant `P1`, on which nothing rests.
