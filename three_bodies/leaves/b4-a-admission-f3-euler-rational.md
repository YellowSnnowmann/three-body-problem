# b4-a-admission-f3-euler-rational

Node A / node F3 of [`LEAF_B.md`](../../LEAF_B.md). Residual **`a-admission-r25`**
("rational Euler homothetic") of [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 2.
Program: [`b4-a-admission-f3-euler-rational.chem.py`](b4-a-admission-f3-euler-rational.chem.py).

This leaf covers the r25 half of
[b4-a-admission-central-start-classification](b4-a-admission-central-start-classification.md)
and the ODE-sorry treatment in
[r2-g7-f3-rational-euler-homothetic-starts](r2-g7-f3-rational-euler-homothetic-starts.md).
It edits neither.

The statement, made exact: a rational collinear start at energy 0 is on an expanding Euler
homothetic orbit iff the exact rational **pull test**, the test `V = mu X` with `mu > 0`, and
`E = 0` all pass; such a start exists for given masses iff the Moulton quintic has a positive
rational root for some middle body; and the start clears the section at distance `d` iff its
start gap exceeds `d`. All three verdicts are exact rational tests.

## Status

**proved-conditional**, with `strict_closed = false`.

- Both old ODE `sorry`s are gone from the program. The scaling step is machine-checked in
  both directions; the positive radial speed is machine-checked by `lasts`. `--sorries`
  prints `ok` and lists **no** sorry.
- Two read joins of the previous revision are now resolved by program. **J3'** (the
  identification of the elimination residuals) is gone: the three sufficiency steps share one
  residual expression and are chained in a single theorem by `using`, so the chaining is
  machine-checked. **J5** (the integer-square test) is gone: the scale set is now the algebraic
  parametrisation `s = 2 kappa_1/lambda^2`, proved in both directions, so no square test is
  needed. The positivity inside the strict-increase identity is also machine-checked now.
- **One real input remains.** J2 is the standard existence-and-uniqueness of the Newton ODE
  (Cauchy-Lipschitz, then maximal continuation), together with the short hand assembly of the
  recogniser iff from its machine-checked algebraic cores. It is not a gap in the mathematics;
  it is a step chemlean cannot check. Section 9 says why no program in this language can close
  it. Because J2 is a join made by reading, the file is not strictly closed.
- One standard-arithmetic join remains: **J4**, the rational root theorem, used only for the
  existence word "no".
- The **generic F3 set is not covered**: a non-homothetic rational `E = 0` start, or a
  non-collinear one, is outside this lemma (section 8).

## What this revision adds

The previous version of this pair of files took three things as hand joins. This revision
closes two of them and sharpens the third; a second repair round then removed the last two
avoidable ones.

| Item | Before | Now |
| --- | --- | --- |
| J3, "central iff `P(rho) = 0`" | a hand elimination; the program checked only the cleared identity | machine-checked in both directions (identities, section 2) |
| J3', the residual identification | a read join across three theorems | machine-checked: one shared residual, chained by `using` in one theorem (section 2) |
| Recognition, both directions | checked on samples (`q = 1, 2, ...`) | machine-checked as identities in the abstract data `I, U, kappa_1, u, s, lambda` (section 4); the logical assembly from the cores is J2 |
| J1, "the axes add up" | a named join | a two-line triviality for collinear data (section 6.1); not a join |
| J5, the integer-square test | a named join | removed: the scale set is the algebraic parametrisation, no square test (section 5) |
| positivity of the rise | read off the sum | machine-checked inequality `rise > 0` (section 2) |

What remains is J2 (with the recogniser assembly) alone, plus the standard rational-root
theorem J4 used for the existence word "no".

## Sources and joins

No program checks the following. Each is named where it is used.

| Item | Status |
| --- | --- |
| Moulton 1910, the collinear quintic | **quoted from memory, not read.** The quintic is derived here; nothing rests on the quote. |
| Wintner, *Analytical Foundations of Celestial Mechanics* | **not read.** Not used. |
| Moeckel, notes on central configurations | **not read.** Not used. |
| Cauchy-Lipschitz / Picard-Lindelof; maximal continuation | textbook, **quoted** (J2). A complete hand proof of local uniqueness is in section 6.4; the continuation step is stated there. |
| Rational root theorem | standard (J4). The reduction identity is machine-checked; the divisibility step is not. |

Joins made by reading (no program checks them):

- **J2.** The explicit homothetic curve is the true motion, and it lives for all `t >= 0`
  (section 6.4). This join also carries the logical **assembly** of the recogniser iff from
  its machine-checked algebraic cores: the forward direction of section 4 uses J2 to pass
  from "the homothetic curve solves Newton" to "it is the true motion".
- **J4.** If `p/q` in lowest terms is a root of an integer polynomial, then `p | c_0` and
  `q | c_n`. The program checks `q^5 P(p/q) = ...`; the divisibility is standard.

Read in full as context: the four leaves named at the top, plus
[f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md),
[r2-g7-f3-euler-cc-existence](r2-g7-f3-euler-cc-existence.md),
[f3-allpart-fails-at-any-central-config](f3-allpart-fails-at-any-central-config.md),
[r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md),
and `B-NONH-AUDIT.md` section 2. No float is used; every number below is exact.

## 1. The statement, made precise

Fix rational masses `m_i > 0`, `G = 1`, and a rational hit distance `d > 0`. A **collinear
start** is `(X, V)` with `X_i, V_i` in `Q` on a line, `sum m_i X_i = 0`, `sum m_i V_i = 0`, the
`X_i` distinct. Write `E = (1/2) sum m_i V_i^2 - sum_{i<j} m_i m_j / |X_i - X_j|`.

Call the start **expanding Euler homothetic at `E = 0`** if the true motion is `x_i(t) = S(t) a_i`
for a collinear central configuration `a`, with `S(0) > 0`, `S'(0) > 0`, and `E = 0`.

**Lemma (Euler rational admission).**

(a) *Recognition.* The exact rational predicate
`R(X, V) := [X distinct, sum m X = 0, sum m V = 0, X is central, V = mu X for some mu > 0 in Q,
E = 0]`
holds iff `(X, V)` is an expanding Euler homothetic `E = 0` start.

(b) *Existence.* Such a start exists for the given masses iff, for some middle body `k`, the
Moulton quintic `P_k` of section 2 has a positive rational root. Stated exactly, with the
middle body `k` fixed and the line ordered `(i, k, j)`: the **gap ratio** `rho = gB/gA` of
that ordering is a rational positive root of `P_k`, and over each root the starts form a
one-parameter family (section 5). This is per ordering: reversing the line sends the ratio
`rho` to `1/rho` and swaps the ends; it is the same shape read from the other end, and it is
the mirror `-a` of section 5. The test runs over all three choices of middle body, so every
rational Euler shape appears as a root of one of the three quintics, with the mirror counted
as its reversed ordering when that ordering is distinct. The task's phrase "starts are the
roots" compresses "ratio" into "start"; corrected here.

(c) *Clearance.* If `R(X, V)` holds then every pair distance strictly increases,
`r_ij(t) = (S(t)/S(0)) |X_i - X_j|`, and NOHIT at distance `d` holds iff
`min_{i<j} |X_i - X_j| > d`, an exact rational inequality.

## 2. The Moulton quintic, and the elimination equivalence

Number the bodies by the middle one `k`, ends `i, j`. Put them at `0, 1, 1 + rho` in line order
`(i, k, j)`, `rho > 0`. With `(M_1, M_2, M_3) = (m_i, m_k, m_j)` the pulls along the line are

    A_1 = M_2 + M_3/(1+rho)^2,   A_2 = -M_1 + M_3/rho^2,   A_3 = -M_1/(1+rho)^2 - M_2/rho^2.

The configuration is central iff `A_i = -kappa (y_i - c)` for all `i`, with `c` the centre. The
program now machine-checks both directions of the elimination **against the gap relation**
`rho (A_1 - A_2) = A_2 - A_3` (E), which is what the quintic clears.

*Necessity.* `a_central_configuration_satisfies_the_gap_relation`: given `A_i = -kappa (y_i - c)`
and `rho = y_3 - y_2`, `1 = y_2 - y_1`, the identity `rho (A_1 - A_2) = A_2 - A_3` is shown.

*Sufficiency.* The three steps below use one shared residual
`e_i = A_i + k (y_i - c)`, `k = (A_1 - A_2)/gA` (here `gA = 1`), defined once as `_residual(i)`.
They are then chained in one theorem,
`the_gap_relation_and_the_centre_condition_give_a_central_configuration`, by `using`, so the
identification of their residuals is machine-checked, not read. The three steps are:

- `the_gap_relation_has_equal_pull_residuals`: (E) gives `e_1 = e_2` and `e_2 = e_3`.
- `a_centred_configuration_has_zero_weighted_pull_residual`: `sum M_i A_i = 0` and
  `sum M_i (y_i - c) = 0` give `M_1 e_1 + M_2 e_2 + M_3 e_3 = 0`. The two inputs are themselves
  machine-checked: `the_pulls_sum_to_zero` (`M_1 A_1 + M_2 A_2 + M_3 A_3 = 0`, pairs cancel) and
  `the_centre_vanishes_the_weighted_positions` (`c = sum M_i y_i / M` gives the centre condition).
- `equal_pull_residuals_with_zero_weighted_sum_vanish`: a common value `e` of three equal
  residuals with `M e = 0` and `M > 0` is zero.

The combined theorem shows `e_i = 0` for all `i`, and then `A_i = -k (y_i - c)` for all `i`:
the configuration is central. Hence central iff (E), machine-checked.

*Clearing.* `the_cleared_elimination_is_the_moulton_quintic` shows, as an identity in the masses
and `rho`,

    rho^2 (1+rho)^2 [ rho (A_1 - A_2) - (A_2 - A_3) ] = P(rho),
    P(rho) = M_1 rho^3 (rho^2+3rho+3) + M_2 (rho+1)^2 (rho^3-1) - M_3 (3rho^2+3rho+1)
           = (M_1+M_2) rho^5 + (3M_1+2M_2) rho^4 + (3M_1+M_2) rho^3
             - (M_2+3M_3) rho^2 - (2M_2+3M_3) rho - (M_2+M_3).

`the_coefficients_of_the_quintic` rearranges `P`. Since `rho > 0`, (E) holds iff `P(rho) = 0`.
This is derived here, not read from Moulton.

*At most one positive root.* `P(rho)/rho^3 = f(rho) = c5 rho^2 + c4 rho + c3 - d2/rho - d1/rho^2
- d0/rho^3` with all six coefficients positive (`p_over_rho_cubed_is_the_mass_form`). For
`t > rho > 0`, `p_over_rho_cubed_goes_up_strictly` shows both that `f(t) - f(rho)` equals a sum
of positive terms and that this rise is `> 0`, as a machine-checked inequality (no longer read
off). So `f` strictly increases on `(0, infinity)`, and `P = rho^3 f` has **at most one** positive
root. Existence for every ordering is a separate question (the IVT; a `sorry` in
[r2-g7-f3-euler-cc-existence](r2-g7-f3-euler-cc-existence.md)). Here the rational test decides.

## 3. The rational root test, and existence

Different middle bodies give different orderings. Reversing the line swaps `i, j` and sends the
**gap ratio** `rho -> 1/rho`, rational iff `rho` is; the reversed line is the mirror shape `-a`
read from the other end. So there are at most three shape classes, one per middle body, and the
three quintic tests cover each.

For given rational masses, clear denominators to get an integer quintic. By J4 a rational root is
`p/q` with `p` the constant term and `q` the leading coefficient; the finite search is
`positive_rational_roots`. The program also checks the reduction identity
`q_fifth_times_p_of_p_over_q_is_the_integral_form`. Worked cases
(`worked_mass_triples_have_the_recorded_rational_roots`, all exact):

- masses `(1,1,1)`: only positive rational root `1`, for all three orderings;
- masses `(19,19,167)`: orderings `0` and `1` give `rho = 2`, ordering `2` gives `rho = 1`
  (`masses_19_19_167_have_the_rational_shape_rho_2`);
- masses `(1,2,3)`: no ordering has a rational root, so **no** rational homothetic start
  (`masses_1_2_3_have_no_rational_euler_shape_so_no_rational_start`);
- `M_1 = M_3` gives `rho = 1` always, an identity in the masses
  (`symmetric_end_masses_always_give_rho_1`).

So existence for given masses is decidable by three finite tests. The word "no" (for `(1,2,3)`)
rests on J4.

## 4. Recognition is sound and complete

*Soundness.* Suppose `R(X,V)`. The pull test says `X` is a collinear central configuration. Take
`a = X` (scale `s = 1`), so `a` is central. Let `V = mu X`, `mu > 0`. `E = 0` reads
`(1/2) mu^2 I(a) = U(a)`, i.e. `mu^2 = 2 kappa(a)` with `kappa(a) = U(a)/I(a)`
(`a_centred_central_start_at_zero_energy_has_mu_squared_two_kappa`). The homothetic curve with
`S(0) = 1`, `S'(0) = mu` has that energy and starts at `(X, V)`, and `S'' = -kappa/S^2` makes it
solve Newton (`the_scaling_step_on_one_axis`). By J2 it is the true motion. So the start is
expanding Euler homothetic at `E = 0`.

*Completeness.* If the motion is `x_i = S a_i`, `a` central, `S'(0) = lambda > 0`, then
`X = S(0) a`, `V = S'(0) a = (lambda/S(0)) X = mu X` with `mu > 0`
(`a_homothetic_start_satisfies_the_recogniser_velocity_condition`), and `E = 0`. A homothetic
motion forces `a` central (section 6.1, converse). So `R` holds. Both directions are shown as
identities in the abstract data, not on samples.

**What is checked and what is read.** The program checks the algebraic cores: the pull test,
`mu^2 = 2 kappa`, the scaling step, and the velocity relation. Assembling those cores into the
semantic iff stated above is a short hand argument: soundness uses J2 to identify the
homothetic curve with the true motion, completeness uses the converse scaling step. That
logical assembly is part of the read join J2 (section 9), not a separate machine check.

The lemma is stated for **collinear** starts, and `R` is exact on that class. The program models
the collinear class (positions are scalars), which is the Euler class; a non-collinear start never
reaches `R`.

The program implements `R` as `recognise` (centre at rest, `is_central_configuration` with
`kappa = U/I`, `V = mu X`, `mu > 0`, `E = 0`), all in exact rational arithmetic. Positive cases
pass and wrong-speed / wrong-scale / wrong-shape cases fail:

- `equal_masses_starts_are_recognised_for_many_q` (`q = 1, 2, 3/2, 7/5, 10`);
- `unequal_masses_19_19_167_starts_are_recognised` (`u = 1, 1/2, 3/7`);
- `wrong_speed_or_wrong_scale_is_not_recognised`.

## 5. The start family over one rational shape

Let `a` be the centred rational shape `(0, 1, 1+rho_k)` with `rho_k` a rational root, and
`kappa_1 = U(a)/I(a) > 0` rational. A start `(s a, lambda a)` has
`E = (1/2) lambda^2 I(a) - U(a)/s`. So `E = 0` iff `lambda^2 = 2 kappa_1 / s`. Put
`s = 2 kappa_1 u^2`, `u = 1/lambda` rational `> 0`; then `lambda = 1/u`. The set of starts for
this shape is `{(2 kappa_1 u^2) a, (1/u) a : u in Q_{>0}}`, and its mirror `-a`. The set of
scales is exactly `2 kappa_1 (Q_{>0})^2`, never empty. The start data meet the radial ODE
hypotheses: `s > 0`, `lambda > 0`, `lambda^2/2 - kappa_1/s = 0`
(`the_start_data_meet_the_radial_hypotheses`).

Both directions of the parametrisation are machine-checked identities.
`the_constructed_family_start_has_energy_zero` and
`the_constructed_family_start_has_v_equal_mu_times_x` go from `(s, lambda)` to `E = 0` and
`V = mu X`; conversely `a_zero_energy_start_has_the_family_scale` shows that any `E = 0` start
with `U = kappa_1 I` and speed `lambda > 0` has `s = 2 kappa_1/lambda^2`. So the scales are the
parametrised set by algebra, with **no** integer-square or unique-factorisation test. Scaling
preserves centrality (`scaling_keeps_a_centred_configuration`,
`scaling_carries_the_pull_and_the_kappa`).

- Equal masses: `a = (-1,0,1)`, `kappa_1 = 5/4`; with `u = 2/q`, `s = 10/q^2`, `lambda = q/2`, and
  `E = 0` (`equal_masses_start_s_equals_10_over_q2_v_equals_q_over_2_has_energy_zero`). The scale
  identity `2 (5/4) w^2 = 10 (w/2)^2` is machine-checked
  (`equal_masses_scale_is_ten_times_a_square`).
- `(19,19,167)`, `rho = 2`: `a = (-104/41, -63/41, 19/41)`, `kappa_1 = 533/36`.

The **decision** `recognise` does not use the scale description at all: membership is decided by
the pull test, `V = mu X` and `E = 0`.

## 6. The ODE: scaling, positive speed, uniqueness, closed form

### 6.1 Scaling (machine-checked, both directions)

Let `a` be collinear with `pull_i(a) = -kappa a_i`, and let `S` satisfy `S'' = -kappa/S^2`. The
program shows, per body, `S'' a_i = pull_i(a) / S^2` (`the_scaling_step_on_one_axis`). So
`x_i(t) = S(t) a_i` solves Newton's equations. Conversely, if `x_i = S a_i` solves Newton with
`S != 0`, then `pull_i(a) = (S^2 S'') a_i` for every `i`, a common multiple of `a_i`, so `a` is
central (`a_homothetic_motion_forces_a_central_configuration`).

This is genuinely the whole statement for collinear data, so **J1 is not a join**: a collinear
configuration is `x_i = S a_i` with all positions along one direction `e`, the pull `(a_j - a_i)`
lies along `e`, and both sides of the vector equation are `(scalar) e`. The perpendicular
components are `0 = 0`, and the parallel component is the machine-checked identity above.

### 6.2 Positive radial speed (machine-checked)

Write `w = S'`. Along `S'' = -kappa/S^2` the program shows

    (w^2/2 - kappa/S)' = 0                 (the_radial_energy_is_kept),
    (S w^2 - 2 kappa)' = (w/S)(S w^2 - 2 kappa)   (the_radial_push_changes_as_w_over_s_times_its_gap).

From the start values `S >= S0 > 0`, `w > 0`, and energy `0`, `lasts` shows that `S >= S0`, `w > 0`,
and the energy stays `0` (`the_radial_speed_never_vanishes`). The reason: `w = 0` would give
energy `-kappa/S < 0`, against energy `>= 0`; so `w` never vanishes, and being continuous from
`w(0) > 0` it stays positive. This replaces the old `radial_speed_stays_positive` sorry. Its start
values are the initial data of the IVP, not a gap.

### 6.3 The closed form (machine-checked)

Put `z = S^(1/2)`, `S = z^2`, `S' = B/z` with `B^2 = 2 kappa`, and `z' = B/(2 z^2)`. Then
`S' = 2 z z' = B/z` and

    S'' = d(B/z)/dt = -B^2/(2 z^4) = -kappa/S^2     (the_closed_form_solves_the_radial_equation),
    S'^2 S = (B/z)^2 z^2 = B^2 = 2 kappa            (the_closed_form_keeps_the_radial_identity).

Also `z > 0`, `B > 0` give `S' = B/z > 0` (`the_closed_form_speed_is_positive`). So the explicit
curve `S(t) = (s^(3/2) + (3/2) sqrt(2 kappa) t)^(2/3)` solves the radial ODE, keeps `S'^2 S = 2 kappa`,
starts at `S(0) = s`, `S'(0) = lambda`, and expands.

### 6.4 Uniqueness (hand proof, J2)

This is the one standard-analysis input. Write Newton's equations as the first-order system on
`(x, v)` in `(R^3)^3 x (R^3)^3`:

    x_i' = v_i,    v_i' = F_i(x) = sum_{j != i} m_j (x_j - x_i) / |x_j - x_i|^3.

On the open set where every `|x_i - x_j| > delta`, `F` is `C^1` (indeed analytic), so on any
compact subset it is Lipschitz with some constant `L`.

**Local uniqueness.** Let `(x, v)` and `(y, u)` be two solutions on `[0,T]` with the same initial
data and staying in that compact set. Put `G(t) = |x(t) - y(t)| + |v(t) - u(t)|`. Then

    G(t) <= integral_0^t (|v-u| + |F(x)-F(y)|) ds <= integral_0^t L' G(s) ds

for a constant `L'` (absorb `L` and the velocity block). Let `Phi(t) = integral_0^t L' G(s) ds`.
Then `Phi' = L' G <= L' Phi`, `Phi(0) = 0`, so `(e^{-L' t} Phi)' <= 0` and `Phi <= 0`; hence
`Phi = 0` and `G = 0`. This is Gronwall's inequality, proved in one line by the integrating factor.
So the two solutions coincide on `[0,T]`.

**Continuation.** Local existence gives at least one solution through `(X, V)`. Local uniqueness
makes the maximal solution unique (the set of times of agreement with a given solution is open and
closed), and its maximal interval is where it first leaves every compact subset of the
collision-free set, i.e. a collision.

**Application.** The explicit homothetic curve of section 6.3 is a solution on `[0, infinity)`
whose distances are `S(t) |a_i - a_j| >= S(0) |a_i - a_j|`, bounded below by `delta > 0`. It
starts at `(X, V)` by construction. It never reaches the boundary of the collision-free set, so by
continuation it is the maximal solution, and it is the true motion for all `t >= 0`. This is
exactly what removes the old `homothetic_motion_is_the_true_motion` sorry.

The mathematics of section 6.4 is complete. The reason it is a join and not a proof is that
chemlean has no rule for it; see section 9.

## 7. Clearance

Since `S(t) >= S(0) > 0` (section 6.2), each distance satisfies
`r_ij(t) = S(t) |a_i - a_j| = (S(t)/S(0)) |X_i - X_j| >= |X_i - X_j|`, and the minimum over
`t >= 0` is the start minimum `min_{i<j} |X_i - X_j|`, attained at `t = 0`. The program checks the
ratio inequality with a free gap symbol (`the_clearance_ratio`), so it holds for each of the three
pairs; the minimum over them is a fixed finite minimum. It also checks the normalised gaps
(`rho_2_shape_gaps_are_one_two_three`).

So NOHIT at distance `d` holds iff `min_{i<j} |X_i - X_j| > d`. This is an exact rational
inequality on the input. For the `(19,19,167)`, `rho = 2` shape the smallest gap is `S(0)`, so the
test is `S(0) > d`, i.e. `u^2 > d/(2 kappa_1)` (`exact_clearance_is_a_rational_inequality`). If the
inequality fails, the start itself has a pair within `d`, so there is a hit at `t = 0`.

There is no open-set certificate here: the verdict is exact at the point. Whether a nearby start
clears is a different question (see [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md)).

## 8. What is not covered: the generic F3 set

The lemma above is the **thin Euler family only**: zero angular momentum, at most three shapes per
mass triple, one rational parameter `u` each. It does not cover:

1. **Non-homothetic rational `E = 0` starts.** Whether a rational start lies on a stable manifold
   `W^s(N)` other than the rest point is open in both directions; see
   [r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md) item (i). No
   finite exact membership certificate is known for that set. The r32 side is carried by
   [b4-a-admission-f3-central-config](b4-a-admission-f3-central-config.md); this leaf assumes none
   of it.
2. **Non-collinear (Lagrange) homothetic rational starts.** These do not exist at `E = 0`: a
   rational equilateral triangle has irrational `U`, and `E = 0` would force `U` rational (see
   [f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md), conditional on a1's square-root
   independence). Excluding them is read from that leaf; it is not needed for the Euler claim,
   since a Lagrange start is not a collinear start.
3. **Non-collinear Euler-limit starts.** A rational start with a non-collinear Euler limit shape
   is neither found nor excluded.

So the parent F3 admission is **not** closed: this leaf decides the Euler family and names the
rest as open. The task's ALLPART test plays no role; it is refuted at every central configuration
by a factor two ([f3-allpart-fails-at-any-central-config](f3-allpart-fails-at-any-central-config.md)).

## 9. The remaining read-only inputs, and why strict closure is impossible here

The only unshown mathematical step is J2: local existence-uniqueness of the Newton ODE and
maximal continuation, together with the short hand assembly of the recogniser iff from its
machine-checked cores (section 4). J2 cannot be discharged inside chemlean, and this is a
property of the language, not of this statement. One standard-arithmetic fact, J4 (the rational
root theorem), is also read, used only for the existence word "no".

- chemlean reasons about a motion only through algebraic differential **invariants**: `change`
  gives the exact derivative of a polynomial (or rational) formula along a rate law, `kept`,
  `rising` and `lasts` then decide which polynomial inequalities persist, and `gronwall` handles
  one linear differential inequality. Every one of these is a statement about the **values** of a
  formula and its derivative at a moment, checked by polynomial arithmetic.
- None of them can assert or use the **existence** of a solution, its **uniqueness**, or its
  **continuation** past a time where the right-hand side is smooth. There is no rule with the
  force of "the Cauchy-Lipschitz theorem" or "the maximal solution is unique".
- `lasts` gets the closest: it proves that a set of inequalities persists along **every** motion
  obeying a rate law. Applied to `S'' = -kappa/S^2`, it proves the radial positivity for every such
  motion (section 6.2). It does not identify the true motion with the homothetic one, which is the
  step J2 supplies.

Adding such a rule would be a new rule of proof. By the repository rules that means a chemlean
pull request with its part in `certificates.py`, its tests, and an ADR, and it must not make the
checker laxer. Until then, an honest file must carry J2 as a named, read-only join. Hence
`strict_closed = false`. The rest of the file is machine-checked, and the mathematics of J2 is
complete in section 6.4.

## 10. Program results (exact)

```sh
uv run chemlean           three_bodies/leaves/b4-a-admission-f3-euler-rational.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-f3-euler-rational.chem.py
uv run chemlean --evidence three_bodies/leaves/b4-a-admission-f3-euler-rational.chem.py
```

Recorded exactly:

- `chemlean`: `ok (40 theorems; resting 21 on assumptions)`. No false claim.
- `--sorries`: prints `ok (40 theorems; resting 21 on assumptions)` and **lists no sorry**.
- `--evidence`: every theorem rests on nothing but its own numbers, except twenty-one. Of these,
  twenty take their hypotheses as `given` (the elementary number-theory `q > 0`; the central
  configuration equations in both scaling directions; `B^2 = 2 kappa`; `z > 0`, `B > 0`; the
  centre and gap definitions; `U = kappa_1 I`; the scale and speed positivity; `S >= S0 > 0` and
  `gap > 0`; the residual equalities of the elimination, including the shared-residual chain),
  and `the_radial_speed_never_vanishes` takes its `lasts` start values, which are the initial
  data. These are hypotheses, not gaps. The strict increase `p_over_rho_cubed_goes_up_strictly`
  rests on nothing.
- Printed output, exactly:

```
equal masses rational shapes: [(0, Fraction(1, 1)), (1, Fraction(1, 1)), (2, Fraction(1, 1))]
masses 19,19,167 rational shapes: [(0, Fraction(2, 1)), (1, Fraction(2, 1)), (2, Fraction(1, 1))]
masses 1,2,3 rational shapes: []
rho = 2 shape centred: [Fraction(-104, 41), Fraction(-63, 41), Fraction(19, 41)]  kappa_1 = 533/36
```

Run here: `ruff check` and `ruff format --check` on the program, both clean (All checks passed;
already formatted); `chemlean`, `--sorries` and `--evidence` as above. Not run here: `pytest`,
and `--sorries` on `general_theorem.chem.py`; the deferred full check belongs to the final
judge. This leaf wrote only its two files; no old leaf was edited, and no file in
`three_bodies/` outside them was changed.

## 11. What this closes and what it does not

- **Machine-checked now:** the Moulton quintic and its single positive root per ordering (the
  strict increase and its positivity are both inequalities/identities); the elimination
  equivalence central iff `P(rho) = 0`, in both directions, with the residual identification
  chained by `using`; the rational root tests and the worked mass triples; both directions of the
  recogniser, as identities in the abstract data; the one-parameter start family, its energy and
  velocity, and the converse scale relation `s = 2 kappa_1/lambda^2` with no square test; the
  scaling step in both directions; the radial invariants and the positive radial speed (`lasts`);
  the closed form; the clearance ratio and the exact rational clearance inequality.
- **Still a read-only input:** J2 (Cauchy-Lipschitz and continuation), proved by hand in section
  6.4, not machine-checkable in chemlean (section 9), together with the hand assembly of the
  recogniser iff from its cores. Plus the standard rational-root theorem J4, used only for the
  existence word "no".
- **Open, and named:** the generic F3 set (section 8). The independent second-agent check.
  `strict_closed = false`.
