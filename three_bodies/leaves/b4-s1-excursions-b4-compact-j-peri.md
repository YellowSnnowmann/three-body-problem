# b4-s1-excursions-b4-compact-j-peri: the actual gap reaches the osculating pericentre in one period

Group `s1-excursions`, strategy B (compactness and exact rational instances). Covers residual
**s1-excursions-r26** of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 3: the named `sorry`
`actual_gap_reaches_the_osculating_periapsis` of
[c1-a2-uniform-margin-iff-bounded-with-strict-floor](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md)
and of [b4-s1-excursions-fresh-common-margin](b4-s1-excursions-fresh-common-margin.md) (their join 7).

Program: [b4-s1-excursions-b4-compact-j-peri.chem.py](b4-s1-excursions-b4-compact-j-peri.chem.py).

## Status

**proved-conditional.** The lemma is proved in full by hand in sections 2 to 7 with explicit
constants; every algebraic step (the constant bookkeeping, the scalar reductions, the segment,
cone and min/floor steps) is checked by the program. Three analytic steps are named `sorry`s
(section 8); each is standard and is given a complete hand proof here. Nothing here uses subtree H.
**`strict_closed = false`.**

This version changes three things from the previous one. All three are corrections or strengthenings,
not a restatement of the same reduction:

* **(a) The lemma is now two-sided.** The previous version proved only
  `min r <= q_p + C S^-3`. Section 2 and 5 prove the honest reading of "reaches the osculating
  pericentre": there is `t_p in [t0, t0 + T_in]` with `|r(t_p) - q_p| <= C S^-3`. The one-sided form
  (and the a2 use, `q_p >= d - C S^-3`) is a corollary.
* **(b) The operator-norm input is mechanised.** The previous version listed
  `operator_norm_of_the_force_gradient` (`||DF(z)|| = 2/|z|^3`) as a named `sorry`. It is now three
  mechanised theorems (`cauchy_schwarz_from_a_unit_vector`, `df_direction_norm_at_most_two`,
  `operator_norm_reduces_to_the_direction_bound`), the same route the sibling
  [b4-s1-excursions-b4-compact-launch-j-from-floor](b4-s1-excursions-b4-compact-launch-j-from-floor.md)
  takes. What remains is only the length-one interval integral and the cone (section 4a).
* **(c) The Volterra comparison proof is corrected.** The previous version's monotone-iteration
  argument started from `U_0 = 0` and assumed `w <= U_0`, which is false; the induction had no base
  case. Section 4d gives the correct iterated-kernel proof (the difference `d = w - u` with
  `d <= Phi_lin(d)` and the `(t-t0)^{2n}/(2n)!` estimate). The statement is unchanged and standard.
* **(c2) The segment theorem is no longer vacuous.** The previous `the_segment_stays_at_least_half_d_from_the_origin`
  took `_z >= _d/2` as a `given` and returned it. It is now the real implication
  `|z_s| >= d - err`, `err <= d/2` gives `|z_s| >= d/2`.

## What this leaf is, and what it changes

J-peri is the step that turns the osculating launch margin `J` into the actual gap floor (the
`(ii) => (i-b)` direction of the a2 equivalence). It supersedes the J-peri part of
[b4-s1-excursions-jperi-and-launch](b4-s1-excursions-jperi-and-launch.md) (that leaf's section 4) by
using **NOHIT** (`r >= d`) instead of a strict floor `r >= d + delta`, so the Lipschitz constant is
`L = 16 kappa/d^3` and the error constant is `C = 24 m_k a_hi d^3 (cosh z - 1)/kappa` with
`z = 8 pi (a_hi/d)^(3/2)`. (The older leaf had `L = 2 kappa/d^3` and `C_T` valid only under a strict
floor.) Neither constant is claimed sharp; only `eta(S) -> 0` matters. Nothing here closes node S1.

## Joins made by reading, and sources

No program checks these; the program checks scalar statements about the named quantities.

* **J-set.** `q'' = -kappa q/r^3 + T`, `T = m_k [F(Y - l_2 q) - F(Y + l_1 q)]`,
  `F(z) = z/|z|^3 = -grad(1/|z|)`, `kappa = m_i + m_j`, `m_k` the far mass; `Y` = far body minus
  the pair centre, `R = |Y|`. [s1-tidal-force-and-potential-bounds-general](s1-tidal-force-and-potential-bounds-general.md) section 1.
* **J-op.** `DF(z) = (Id - 3 n n^T)/|z|^3`, eigenvalues `1, 1, -2` over `|z|^3`, so
  `||DF(z)|| = 2/|z|^3`; `||Df(x)|| = 2 kappa/|x|^3`, `f = -kappa F`.
  [s1-tidal](s1-tidal-force-and-potential-bounds-general.md) section 2. (The direction bound is
  mechanised here; the identification of the three numbers with the operator norm is read.)
* **J-kepler.** Textbook Kepler facts for the osculating ellipse of the inner pair: axis `a`,
  eccentricity `e`, `r_K` between `q_p = a(1-e)` and `Q = a(1+e)`, period `T_in = 2 pi sqrt(a^3/kappa)`,
  and `T_in <= T_m = 2 pi sqrt(a_hi^3/kappa)`. Recall [s1-far-gaps-and-pair-identity](s1-far-gaps-and-pair-identity.md).
* **J-osc.** The instantaneous pair radius lies on its osculating ellipse: `r >= a(t)(1-e(t))`,
  `r <= Q(t) < 2 a_hi`. Textbook.
* **J-pair.** On a trip the nearest pair is constant when `S > P/e + d`
  ([c1-a2](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md) join 2); used only to fix labels.
* **J-inst.** chemlean does not link the unknowns of different theorems; the assemblies join with `and`.

| Source | Read status |
| --- | --- |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` sections 1, 2, 4 | **read** |
| `b4-s1-excursions-jperi-and-launch.md` and its `.chem.py` | **read in full** |
| `b4-s1-excursions-b4-compact-launch-j-from-floor.md` and its `.chem.py` | **read in full** (the mechanised direction bound is taken from it) |
| `s1-tidal-force-and-potential-bounds-general.md` sections 1 and 2 | **read** |
| `s1-far-gaps-and-pair-identity.md` part (a) | **read** |
| `CORE-c1-drift.md` sections 2 (strategy A), 3 (corrections) | **read** |
| `B-NONH-AUDIT.md` section 3 (s1-excursions residual index) | **read** |
| `b4-x-integration-excursion-estimates.md` section 6 | **read** (the earlier scalar formalisation of J-peri) |
| `m2-turn-margin-formula.md`, GMPS, Chazy, Moser, Herman | **not read**; quoted by the sources; nothing here rests on them |

No float run. No outside paper. The program is exact rational/symbolic (`cosh z` and `pi` are symbols).

## 1. Setting

`G` absorbed into the masses. The inner pair is `(i, j)`, the far body `k`; any labelling, so all
three far-body choices are covered. `kappa = m_i + m_j`, `m_k > 0`, hit distance `d > 0`. Fix
`a_lo, a_hi` with `d <= a_lo <= a_hi`.

At a **launch** `t0`: `R(t0) = S`, `R'(t0) >= 0`. Osculating elements of the pair at `t0`:
`a in [a_lo, a_hi]`, `e in [0, 1)`, pericentre `q_p = a(1-e)`, apocentre `Q = a(1+e)`,
`|s|^2 = kappa a (1-e^2)`, inner period `T_in = 2 pi sqrt(a^3/kappa) <= T_m = 2 pi sqrt(a_hi^3/kappa)`.

Constants (fixed once, independent of the trip index):

    tau_0 = 384 m_k a_hi / S^3,     L = 16 kappa / d^3,
    C     = 24 m_k a_hi d^3 (cosh z - 1) / kappa,     z = 8 pi (a_hi/d)^(3/2),
    V     = 2 sqrt( m_i m_j / (mu_o d) ),   mu_o = kappa m_k / (kappa + m_k),
    S_0   = max( 12 a_hi, (4 C / d)^(1/3), 2 V T_in ).

`C` depends on `m_k, kappa, a_hi, d` only: not on `a_lo`, the angular momentum, the turn radius, or
the trip index.

## 2. The lemma

**Lemma (J-peri).** Let `t0` be a launch with the data of section 1. Suppose

* **(H1)** the motion exists on `[t0, t0 + T_in]`;
* **(H2)** every pair gap on `[t0, t0 + T_in]` is `>= d` (NOHIT on the period);
* **(H3)** `R(t) >= S/2` on `[t0, t0 + T_in]`;
* **(H4)** `S >= S_0`.

Then there is `t_p in [t0, t0 + T_in]` with

    |r(t_p) - q_p|  <=  C S^-3.                                            (two-sided)

Consequently

    min_{[t0, t0+T_in]} r(t)  <=  q_p + C S^-3       and        q_p  >=  d - C S^-3.

`C` and `z` are those of section 1. The two-sided form is stronger than the previous version's
one-sided `min r <= q_p + eta`: the true gap passes within `eta(S) = C S^-3` of the osculating
pericentre, above or below. The direction a2 uses is only the second corollary, `q_p >= d - C S^-3`
(from NOHIT, `min r >= d`). **(H3)** is discharged by `S >= 2 V T_in` (section 6). **(H2)** is the
node-S1 hypothesis; the strict-floor case `r >= d + delta` is the corollary of section 7.

**Why (H2) and not a strict floor.** The comparison needs the segment from the Kepler arc to the
true position to stay at positive distance from the origin. NOHIT gives `r(t) >= d`, and the
running error gives the segment distance `>= d - err >= d/2` once `err <= d/2`; no strict floor is
needed.

## 3. The osculating Kepler arc (sorry K3)

Let `x_K(t)` solve `x'' = -kappa x/|x|^3` with `x_K(t0) = q(t0)`, `x_K'(t0) = q'(t0)`. Its elements
are exactly `(a, e)`. Since `a > 0` and `0 <= e < 1`, `x_K` is a closed Kepler ellipse defined for
all real time, with `q_p = a(1-e) > 0` (no collision) and `r_K` between `q_p` and `Q = a(1+e)`; its
period is `T_in <= T_m`, and it passes through its pericentre once in every interval of length
`T_in`. Hence some `t_p in [t0, t0 + T_in]` has `r_K(t_p) = q_p`. Existence of the true motion on
the period is (H1). This is the named `sorry` **`the_osculating_kepler_arc_reaches_the_pericentre`**.
It is textbook. A complete hand proof is Kepler's equation: with the eccentric anomaly `E`,
`M = E - e sin E` is strictly increasing from `-inf` to `+inf`, so `M` takes the value `0` (pericentre)
exactly once per `2 pi`; the radial distance there is `a(1-e) = q_p`. No step of this leaf reads an
outside source; the arc is used only through section 5.

## 4. The one-period error bound

Write `E(t) = q(t) - x_K(t)`, `err(t) = |E(t)|`, and `T` for the tidal force of J-set.

### (a) The tidal bound (mechanised direction bound + sorry K1)

`T = -m_k int_{-l_2}^{l_1} DF(Y + s q) q ds`, an interval of length `l_1 + l_2 = 1`. By J-op and
the mechanised direction bound,
`|DF(z) h| <= 2 |h| / |z|^3`. On the interval `|Y + s q| >= R - r >= R/2` (section 4b geometry).
Hence

    |T|  <=  m_k * 2 * r / (R/2)^3  =  16 m_k r / R^3  <=  tau_0 = 384 m_k a_hi / S^3

(mechanised: `tide_bound_scalar_chain`, `the_tide_constant_at_half_S`, `the_pair_stays_inside_the_cone`).
The remaining analytic input is the named `sorry` **`tide_bound_from_s1`**: the identification of the
interval integral `T = -m_k int DF(Y+s q) q ds` and the cone geometry `|Y + s q| >= R/2`. Its
operator-norm core is mechanised (Part 0a of the program).

### (b) The segment stays at distance >= d/2 (mechanised)

Suppose `err <= eps := d/2` on `[t0, t]`. A point of the segment from `x_K(t)` to `q(t)` is
`z_s = x_K(t) + s(q(t) - x_K(t))`, `s in [0,1]`. Then

    |z_s| >= |q(t)|  - (1-s) err(t) >= d - err(t)      (NOHIT, H2),
    |z_s| >= |x_K(t)| - s err(t)    >= q_p - err(t),

so `|z_s| >= max(d, q_p) - err(t) >= d - eps = d/2 > 0` (mechanised:
`the_segment_stays_at_least_half_d_from_the_origin`). Thus `||Df|| <= 2 kappa/(d/2)^3 = L` on every
such segment (mechanised: `the_lipschitz_constant_on_the_period`). The mean value inequality gives
`|f(q) - f(x_K)| <= L |E|`. Here J-op gives `||Df|| = 2 kappa/|x|^3`, whose direction-bound core is
the same mechanised direction bound.

### (c) The comparison error constant (mechanised)

At `t - t0 <= T_m`, `sqrt(L) T_m = z` with `z = 8 pi (a_hi/d)^(3/2)`, and
`tau_0 (cosh z - 1)/L = C S^-3` (mechanised: `the_hyperbolic_argument_of_cosh`,
`the_comparison_error_constant`).

### (d) The Volterra comparison (sorry K2) -- corrected

`E'' = f(q) - f(x_K) + T`, `E(t0) = E'(t0) = 0`, and `|E''| <= L |E| + tau_0` by (a) and (b). The
named `sorry` **`volterra_comparison`** gives

    err(t) = |E(t)| <= tau_0 (cosh(sqrt L (t - t0)) - 1) / L.

**The previous version's proof of this step was incomplete.** It set `U_0 = 0`,
`U_{n+1} = Phi(U_n)` with `Phi(w) = int_{t0}^t (t-s)(L w + tau_0) ds`, noted the sequence increases,
and claimed `w <= U_n` by induction. The step is valid, but the base case `w <= U_0 = 0` is false,
so the induction never starts. The correct proof:

By `E(t) = int_{t0}^t (t-s) E''(s) ds`, `w := err` obeys `w <= Phi(w)`. Let `u` solve
`u = Phi(u)`, i.e. `u'' = L u + tau_0`, `u(t0) = u'(t0) = 0`, so `u = tau_0 (cosh(sqrt L (t-t0)) - 1)/L`.
Both `w` and `u` are continuous with `w(t0) = u(t0) = 0`. Put `d = w - u`. Then

    d = w - u <= Phi(w) - Phi(u) = Phi_lin(d),    Phi_lin(d)(t) = int_{t0}^t (t-s) L d(s) ds.

`Phi_lin` is monotone and linear, so `d <= Phi_lin(d) <= Phi_lin^2(d) <= ... <= Phi_lin^n(d)` for
every `n`. On `[t0, T]`, `T <= t0 + T_m`, the iterated kernel is

    Phi_lin^n(d)(t) = L^n int_{t0}^t (t-s)^{2n-1}/(2n-1)! d(s) ds,

so with `M = sup_{[t0,T]} d_+` and `d_+ = max(d, 0)`,

    d_+(t) <= L^n M int_{t0}^t (t-s)^{2n-1}/(2n-1)! ds
            = M L^n (t-t0)^{2n}/(2n)! <= M L^n T_m^{2n}/(2n)! -> 0.

Hence `d_+ = 0` on `[t0, T]`, i.e. `w <= u`; `T = t0 + T_in` is allowed. (At `t - t0 <= T_m`,
`sqrt(L) T_m = z`.) This is textbook (the Volterra integral inequality); the previous writeup's error
is corrected here, the estimate itself is unchanged.

### (e) Closing the bootstrap

Let `I = { t in [t0, t0+T_in] : err(s) <= d/2 for all s in [t0, t] }`. `I` is a closed interval
`[t0, b]` (continuity). If `b < t0 + T_in`, then on `[t0, b]` sections (a)-(d) apply and give
`err(b) <= tau_0 (cosh z - 1)/L = C S^-3`. With **(H4)**, `S^3 >= 4 C/d`, so `C S^-3 <= d/4 < d/2`
(mechanised: `the_error_at_S0_is_below_a_quarter_d`); by continuity `err < d/2` on a
right-neighbourhood of `b`, contradicting the maximality of `b`. Hence `b = t0 + T_in`:
`err <= C S^-3` on the whole period.

## 5. The gap meets the pericentre (two-sided)

At `t_p in [t0, t0+T_in]`, `r_K(t_p) = q_p`; and `|r(t_p) - q_p| = ||q(t_p)| - |x_K(t_p)|| <= |q(t_p) - x_K(t_p)| = err(t_p) <= C S^-3`
by the reverse triangle inequality (mechanised: `the_true_gap_meets_the_osculating_pericentre`).
Hence `|r(t_p) - q_p| <= C S^-3`, the two-sided form. Dropping the lower half and using
`min r <= r(t_p)` (mechanised:
`the_period_minimum_is_at_most_the_osculating_pericentre_plus_the_error`),

    min_{[t0,t0+T_in]} r <= q_p + C S^-3,

and NOHIT gives `min r >= d`, so `q_p >= d - C S^-3`
(mechanised: `the_nohit_floor_becomes_a_pericentre_gap`). `eta(S) = C S^-3 -> 0`
(mechanised: `the_error_tends_to_zero`). QED.

## 6. Discharging `R >= S/2` (the `S >= 2 V T_in` route)

Route a, a speed bound. The Jacobi split at any time with the floor `r >= d` reads
`(mu_o/2)|Y'|^2 = E - E_pair + m_k[m_i/d_i + m_j/d_j]`, and `E_pair = (1/2)m_red|q'|^2 - m_i m_j/r >= -m_i m_j/d`,
while `E = -e < 0`. With `R >= S/2`, `r <= 2 a_hi`, `S >= 8 a_hi`: `d_i, d_j >= R - r >= S/2 - 2 a_hi >= S/4`.
So `(mu_o/2)|Y'|^2 <= -e + m_i m_j/d + 4 m_k kappa/S <= 2 m_i m_j/d` once
`S >= S_1 = 4 m_k kappa d/(m_i m_j)`. Hence `|Y'| <= V = 2 sqrt(m_i m_j/(mu_o d))`
(mechanised: `the_speed_bound_reduces_to_two_pair_terms`, `the_speed_constant`). Energy conservation
makes the same bound hold at every time of the window, so `R(t) >= S - V(t - t0) >= S - V T_in >= S/2`
once `S >= 2 V T_in` (mechanised: `the_far_body_stays_at_half_S_from_the_launch_speed`). The
bootstrap of section 4e then closes it. This is the route the task names. (Route b, the outer
acceleration `|Y''| <= 16 m_tot/S^2`, gives `R >= 3S/4` once `S^3 >= 32 m_tot T_m^2`; recorded in
the older leaf's section 5, not re-mechanised here.)

## 7. What the lemma supplies to the a2 equivalence

Let the excursion floor on `[t0, t0 + T_in]` be the **strict** `r >= d + delta`, `delta > 0` (this is
a2's hypothesis). By section 5 with `d - C S^-3` replaced by `d + delta - C S^-3`,

    q_p >= d + delta - C S^-3 >= d + delta/2

once `S >= (2 C/delta)^{1/3}` (mechanised: `the_strict_floor_becomes_a_pericentre_gap`,
`the_osculating_pericentre_gap_above_half_delta`). With `q_p = a(1-e)`, `Q = a(1+e)`,
`d <= a <= a_hi` and `Q - d >= q_p - d`,

    J = kappa (q_p - d)(Q - d)/a >= kappa (delta/2)^2 / a_hi > 0

(mechanised: `the_pericentre_gap_gives_the_launch_margin`). This is exactly a2's `(ii) => (i-b)`:
a fresh osculating launch margin `j_* = kappa (delta/2)^2/a_hi` from the actual compact-phase floor.
The reverse direction (a launch margin gives the floor) uses the older leaf's section 3; unchanged.

## 8. Sorries and joins

`--sorries` lists exactly three named steps; two assemblies inherit them.

1. `tide_bound_from_s1` — the length-one interval integral `T = -m_k int DF(Y + s q) q ds` and the
   cone `|Y + s q| >= R/2`, giving `|T| <= 16 m_k r/R^3` (section 4a). Its operator-norm direction
   bound is **mechanised**. Hand proof in section 4a.
2. `volterra_comparison` — the second-order comparison `err <= tau_0 (cosh(sqrt L (t-t0)) - 1)/L`
   (section 4d). Hand proof in section 4d (corrected). Chemlean's `gronwall` handles only a scalar
   first-order `g' <= K g + c`, refuses the zero initial datum (its bound is strict), and is written
   for a concrete rate system, not an abstract continuous function, so this comparison is not
   mechanisable here.
3. `the_osculating_kepler_arc_reaches_the_pericentre` — the Kepler arc exists with the stated
   elements and reaches `q_p` within one period (section 3). Textbook Kepler.

Everything else is mechanised: the operator-norm direction bound (three theorems), the tide scalar
chain, the segment and cone bounds, the Lipschitz constant, the constant bookkeeping, the S0 and
`eta -> 0` steps, the min/floor triangulations, the two-sided pericentre step, the speed-bound
reductions, and the launch-margin corollary.

Joins by reading (no program checks them): J-set, J-op, J-kepler, J-osc, J-pair, J-inst (section
"Joins"). The program checks only scalar statements about the named quantities.

**A precise obstruction to `strict_closed`.** The three sorries cannot be discharged inside
chemlean as this leaf uses it: (i) the tide bound needs a length-one integral of a vector field,
which the scalar prover cannot form; (ii) the comparison is a second-order Volterra inequality for
an arbitrary continuous function (no rate system), and the first-order Gronwall mechanism refuses
the zero initial datum; (iii) Kepler existence and pericentre passage are facts about a different
flow whose rate system would need the full two-body coordinates and an eccentricity in `[0,1)`. A
new proof rule for any of the three belongs in chemlean as a separate pull request.

## 9. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run ruff check three_bodies/leaves/b4-s1-excursions-b4-compact-j-peri.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-b4-compact-j-peri.chem.py
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-compact-j-peri.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-compact-j-peri.chem.py
```

Result, recorded exactly:

* `ruff check` and `ruff format --check`: **clean**.
* `chemlean`: **`not finished (28 theorems; resting 6 on sorry, 25 on assumptions)`**.
* `--sorries`: lists exactly the three named steps of section 8; no other step rests on one, and no
  false claim is reported.
* No float run. The general-theorem `--sorries` check was not run: no file outside this leaf's two
  owned files was changed. **`strict_closed = false`.**

## 10. What this leaf does not do

* It does not decide any rational start and does not close node S1: the compact-phase floor is node
  S2, and the uniform-in-`n` margin is node M1.
* It does not make the three named analytic steps machine-checked; they are standard and are given
  complete hand proofs, which is not strict closure. Section 8 states why each resists mechanisation.
* It adds no rule to chemlean, does not make the checker laxer, and edits only its two owned files.
  It does not touch subtree H; the `R >= S/2` hypothesis and the central `S_0` carry no H input.
