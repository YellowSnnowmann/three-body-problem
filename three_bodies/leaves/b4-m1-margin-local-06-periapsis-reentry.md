# b4-m1-margin-local-06-periapsis-reentry: J-peri and the finite compact-phase handoff

Group `m1-margin`. Covers residuals **m1-margin-r2** (J-peri) and **m1-margin-r20** (the
next-launch / re-entry handoff) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6. Program:
[b4-m1-margin-local-06-periapsis-reentry.chem.py](b4-m1-margin-local-06-periapsis-reentry.chem.py).

## Status

**Reduced.** Part A (the localisation of the true periapsis over one inner period after a launch,
with explicit constants, and the step `J_n >= j_*` with no eccentricity floor) is proved by hand
and mechanised, **conditional on one named analytic step** (the true-anomaly passage, m1o Lemma PC)
and on the cited one-trip element drift of [m1o-reentry](m1o-reentry-same-pair-gap-floor.md). Part B
(the finite compact phase) is stated exactly: the C^1 next-launch map is cited from m1o section 7
(a hand proof there), the C^k closed form is a named `sorry`, and the **next-launch pair identity is
node S2's open obligation**, not a step of this lemma. Part C types the tail case. Nothing here
closes node M1, decides a rational start, or claims the compact-phase floor.

**The sharp re-entry loss `S^{-3/2}` is retained**: the pericentre error is `eps0 = 4 a0^2 DI/kappa
+ a_hi De = O(S^{-3/2})`, dominated by the eccentricity drift `De` (exponent `3/2`), exactly the
m1o / c1-a2 exponent. No `S^{-2}` is used anywhere.

**`strict_closed = false`.**

## Joins made by reading, and sources

No program checks these; the program checks scalar statements about the named quantities.

* **J-def.** A **launch** `t0` is an outward crossing `R(t0) = S`, `R'(t0) >= 0`, of the far body's
  radius `R = |Y|` about the pair centre, with the pair `{i,j}` nearest. A **trip** is a maximal
  interval `R > S`; a **compact phase** is a maximal interval `R <= S`; an **inward crossing** is
  `R = S` with `R' < 0`. From [c1-a2](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md) join 1
  and [m1o](m1o-reentry-same-pair-gap-floor.md) sections 1, 8.
* **J-oscdrift.** The one-trip element drifts `|I - I0| <= DI`, `|A - A0| <= De`, with the explicit
  constants `DI`, `De` below, are Theorem A of [m1o](m1o-reentry-same-pair-gap-floor.md) section 3.
  **Read, cited, not re-derived.** That leaf proves them by a bootstrap on `r <= r+`, `|I| >=
  |I0|/2`, `e <= (1+e0)/2`.
* **J-osc.** `sigma = kappa (r + A.q)` and `|A| = e` (the eccentricity identities `|A|^2 = 1 +
  2 I sigma/kappa^2`, `A.q = sigma/kappa - r`), from [m1o](m1o-reentry-same-pair-gap-floor.md)
  section 1 (fact G2). Used only through the bracket `q <= r <= Q`.
* **J-eq.** The Jacobi equations of motion and the energy split `E = E_pair + (mu_o/2)|Y'|^2 -
  m_k[m_i/d_i + m_j/d_j]`, from [c2-m1-a1](c2-m1-a1-margin-iff-bounded-apocentres.md) section 3.1.
  The program does not re-check the law.
* **J-pair.** On a trip the nearest pair `{i,j}` does not change when `S > P/e + d`
  ([c1-a2](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md) join 2). Used only for labels.
* **J-val.** The constants `DI`, `De`, `H_B` are m1o's; the program re-checks their arithmetic, not
  their derivation.
* **J-link.** chemlean does not link the unknowns of different theorems; the assemblies join with
  `and`.

| Source | Read status |
| --- | --- |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` and `.chem.py` | read in full |
| `m1o-reentry-same-pair-gap-floor.md` and `.chem.py` | read in full (setting, Theorem A, sections 7, 8, 9) |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | read in full (the pair-at-re-entry decision, the next-launch `sorry`) |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` section 3 | read (Jacobi split, energy form) |
| `b4-s1-excursions-jperi-and-launch.md` | read in full (a sibling's J-peri, sharper position comparison) |
| `b4-m2-transfers-b5-interface-completion.md` sections 5, 6 | read (the `NB`/`ID` placement) |
| `b4-m1-margin-local-03-geometry-symmetry.chem.py` | read (format, interface) |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `CORE-c1-drift.md`, `CORE-c2-m1.md`, `B-NONH-AUDIT.md` section 6 | read |
| chemlean `docs/specs/language.md`, `orbits.md` | read |
| GMPS 2207.14351, Chazy, Herman, KAM, note 108 | quoted by the sources, **not read**; nothing here rests on them |
| Textbook Kepler identities, Volterra/Gronwall comparison, mean value inequality | recalled; the analytic steps are named `sorry`s below |

No float run is used. The program is exact.

## 1. Setting and the two statements

`G = 1`. Pair `(i,j)` is the inner pair, body `k` the far one. `kappa = m_i + m_j`,
`M0 = kappa + m_k`, `mu = m_k`, `mu_o = kappa mu/M0`, `m_red = m_i m_j/kappa`. `q = x_j - x_i`,
`r = |q|`; `Y` = third body minus the pair centre, `R = |Y|`. Hit distance `d > 0`. Fix
`a_hi` with `a <= a_hi` on every trip (m1o Theorem A item 2 with `a_hi = 2 a0`, or the c1-a2
`a_hi = G m_i m_j/e`).

At a **launch** `t0`: osculating pair state `(I0, A0)`, `a0 = kappa/(2|I0|)`, `e0 = |A0|`,
`q0 = a0(1-e0)`, `Q0 = a0(1+e0)`, `|s0|^2 = kappa a0 (1-e0^2)`, inner period
`T_in = 2 pi sqrt(a0^3/kappa)`. Launch margin `J = |s0|^2 - 2 kappa d + kappa d^2/a0`.

One-trip drift (m1o Theorem A, cited): with `S >= S_0^{(m1o)}(B)`, on `[t0, t0 + T_in]` and while
`R >= S/2`,

    |I - I0| <= DI,   |A - A0| <= De,   r <= 4 a0,
    De = (4096 sqrt2/3) mu a0^{3/2} (kappa M0)^{-1/2} S^{-3/2},
    DI = mu a0^2 S^{-3} (2304 + 16384 H_B M0^{-1/2} S^{-1/2}),
    H_B = (|J_tot| + m_red sqrt(2 kappa a0))/mu_o.

**Statement A (J-peri, localised).** Let `t0` be a launch, `S >= S_0^{A}` (defined in section 2.6),
and suppose the motion exists on `[t0, t0 + T_in]`, that `R(t) >= S/2` there, and that every pair
gap on `[t0, t0 + T_in]` is `>= d + delta` (`delta > 0`). Then

    | min_{[t0, t0+T_in]} r(t)  -  q0 |  <=  eps0,   eps0 = 4 a0^2 DI/kappa + a_hi De = O(S^{-3/2}),

and consequently the launch obeys `J(t0) >= kappa (delta/2)^2 / a_hi =: j_* > 0`. The constant
`eps0` carries **no** `1/(1-e0)`: the estimate is uniform as `e0 -> 1`. `j_*` has no eccentricity
floor.

**Statement B (finite compact phase).** If a compact phase `(t_in, t_out)` with `R(t_in) = R(t_out)
= S`, `R < S` inside, is **finite** (a launch exists at `t_out`), then the re-entry-to-launch map
`Phi` is `C^k` on an open domain, with the `C^1` bound of m1o section 7 and the `C^k` closed form
named `sorry`; the pair identity at `t_out` is node S2's (named `sorry`), not a consequence of the
re-entry box. If no such `t_out` exists, Statement C applies.

**Statement C (tail case).** If there is no outward crossing of `R = S` after `t_in`, the compact
phase is infinite, and this lemma returns the tail case (node S2 / `Q_II`), declaring no launch.

## 2. Part A: the periapsis over one inner period, with explicit constants

### 2.1 The exact periapsis identities (program A1)

With `q0 = a0(1-e0)`, `Q0 = a0(1+e0)`: `q0 + Q0 = 2 a0` and `q0 Q0 = a0^2(1-e0^2)`
(`periapsis_and_apocentre_sum_to_twice_the_axis`). With `|s0|^2 = kappa a0(1-e0^2)`,

    (kappa/a0)(q0 - d)(Q0 - d) = kappa a0(1-e0^2) - 2 kappa d + kappa d^2/a0 = J.   (F)

(`launch_margin_is_the_two_factor_periapsis_form`). Exact; no use of the flow. Since `a0 >= q0` and
`e0 >= 0`, `Q0 - d >= a0 - d >= 0` when `a0 >= d`, so `sign J = sign(q0 - d)`.

### 2.2 The osculating bracket `q <= r <= Q` (program A2)

`sigma = kappa (r + A.q)` and `|A| = e` give `-e r <= A.q <= e r` (Cauchy-Schwarz). With
`q = sigma/(kappa(1+e))`, `Q = sigma/(kappa(1-e))`:

    sigma <= kappa r (1+e)  =>  q <= r,     sigma >= kappa r (1-e)  =>  r <= Q.

(`the_true_gap_lies_between_the_osculating_periapsis_and_apocentre`). This is pure algebra; **no
Kepler flow is used**. It is the fact behind the lower half of J-peri: the true gap never comes
closer than the osculating periapsis.

### 2.3 The semi-axis drift (program A3)

`a = kappa/(2|I|)`. The bootstrap gives `|I| >= |I0|/2`, and m1o gives `| |I| - |I0| | <= DI`.
Then

    |a - a0| = (kappa/2) | 1/|I| - 1/|I0| | <= (kappa/2) DI / (|I| |I0|) <= kappa DI / |I0|^2
             = 4 a0^2 DI / kappa.

(`semi_axis_drift_is_at_most_four_a0_squared_DI_over_kappa`). Note this is the **two-sided**
constant `4 a0^2 DI/kappa`; the one-sided form in m1o (`2 a0^2 DI/kappa` for `a0 - d'`) is sharper
because `d'` uses `|I0| + DI` in the denominator, the direction that lowers `q`. Only the weaker
two-sided constant is needed here.

### 2.4 The pericentre drift (program A4)

`q = a(1-e)`, `q0 = a0(1-e0)`. Write `q - q0 = (a-a0)(1-e) + a0(e0-e)`. With `|a-a0| <= Da`,
`|e-e0| <= De`, `a <= a_hi`, `0 <= e, e0 <= 1`:

    |q - q0| <= Da + a_hi De,   Da := 4 a0^2 DI/kappa.   (D)

(`pericentre_drift_is_the_two_element_drifts_combined`). The right side has **no `e0`**: the
constant is uniform as `e0 -> 1`. This is the "proved tidal/DR error" of the lemma. It combines the
tidal/tide error (through `De`, the eccentricity drift, exponent `3/2`) with the energy drift
(through `DI`, exponent `3`), dominated by the former: `eps0 = Da + a_hi De = O(S^{-3/2})`.

**Remark (sharper by the direct comparison).** The sibling [b4-s1-excursions-jperi-and-launch](b4-s1-excursions-jperi-and-launch.md)
obtains the *position* error over one period directly by a Volterra comparison, with exponent `3`
(`eta = C_T S^{-3}`). That route needs a floor `delta` on the whole period as a hypothesis and
bounds `|q - x_K|`, not the element drifts. It is sharper for `min r`; the element-drift route here
is what c1-a2 uses and is what gives the uniform-in-`e` statement through `q = a(1-e)`. Both are
correct; neither uses `S^{-2}`.

### 2.5 The true-anomaly passage (the one analytic step)

The true anomaly `phi` of the pair satisfies `phi' = sigma/r^2 > 0`. Over one osculating period the
perturbation moves `phi` by `O(S^{-3})`, so `phi` passes a multiple of `2 pi` in `[t0, t0+T_in]`:
there is `t*` with the eccentricity vector parallel to `q`, i.e. `r(t*) = q(t*)` = the osculating
periapsis at `t*`. This is m1o's Lemma PC (`|phi_A'| = O(S^{-3})` while `phi_q' >= omega_lo > 0`).
It is **the only analytic step** Part A needs beyond the algebra, and it is the named `sorry`
`passage_of_the_true_anomaly_within_one_period`.

### 2.6 The two-sided localisation, its uniformity, and the floor-to-margin step

By 2.2, `r(t) >= q(t)` for all `t`; by 2.4, `q(t) >= q0 - eps0`. By 2.5, at `t*`, `r(t*) = q(t*) <=
q0 + eps0`. Hence

    q0 - eps0 <= min_{[t0,t0+T_in]} r <= q0 + eps0.        (J-peri)

**Uniformity in `e0`.** `eps0 = 4 a0^2 DI/kappa + a_hi De` is a fixed expression in `(masses, E,
J_tot, S)`; it contains no `e0` (`the_drift_constant_...`). Letting `e0 -> 1` leaves `eps0`
unchanged. The only place `e0 -> 1` costs anything is the bounded-axis hypothesis `a <= a_hi`,
which forces `a0 >= q0/(1-e0)` and so `1-e0 >= (d+delta/2)/a_hi` **if** a uniform `a_hi` is
assumed; that is a consequence of boundedness, not of the local estimate. Statement A is therefore
uniform in the launch eccentricity.

**Endpoint launch phases.** If the launch is exactly at periapsis (true anomaly `0` at `t0`), then
`t* = t0` and `r(t0) = q0`; if exactly at apapsis (true anomaly `pi`), then `t* = t0 + T_in/2`.
The passage argument is phase-independent, and the closed interval `[t0, t0 + T_in]` contains `t*`
in both cases. So the statement is uniform across launch phases, including the two endpoints.

**The floor becomes a fresh margin.** The floor gives `min r >= d + delta`, so `q0 >= d + delta -
eps0`. Choose `S_0^{A}` so that `eps0 <= delta/2`. Then `q0 >= d + delta/2`, and with `Q0 - d >=
q0 - d` (as `a0 >= q0`):

    J = kappa (q0-d)(Q0-d)/a0 >= kappa (q0-d)^2/a0 >= kappa (delta/2)^2 / a_hi = j_*.   (M)

(`the_strict_floor_becomes_a_fresh_launch_margin`, `the_apocentre_factor_clears_d_when_the_periapsis_does`).
**No eccentricity floor appears**: `j_* = kappa (delta/2)^2/a_hi` is a function of
`(kappa, delta, a_hi)` only. This is exactly c1-a2 section 4, `(ii) => (i-b)`, with the constants
made explicit, and it is the residual **m1-margin-r2**.

**The threshold.** Write `eps0 <= K_eps S^{-3/2}` with `K_eps = 4 a_hi^2 C_i/kappa + a_hi C_e`,
`C_e = (4096 sqrt2/3) mu a_hi^{3/2}(kappa M0)^{-1/2}`, `C_i = mu a_hi^2 (2304 + 16384 H_B
M0^{-1/2})` (using `a0 <= a_hi` and `S >= 1`). Then `eps0 <= delta/2` holds once
`S^{3/2} >= 2 K_eps/delta`, i.e.

    S_0^{A}(delta) = (2 K_eps / delta)^{2/3}.

(`S_above_two_K_over_delta_to_the_two_thirds_makes_the_drift_below_half_delta`,
`the_drift_constant_K_eps_is_the_two_m1o_constants_combined`). `K_eps` depends only on the masses,
`E`, `J_tot`, `a_hi`. `S_0^{A}` is a function of `delta` alone; it does not grow with the trip
index. **No sum over trips is used**: each launch carries a fresh `j_*` from the floor `delta` on
the following period.

## 3. Part B: the finite compact phase and the next launch

### 3.1 The one-period tide bound

Over one inner period on a trip (`R >= S/2`), m1o Theorem A gives the radial time integral
`L_T = integral R^{-3} dt <= (16/(3 sqrt M0)) S^{-3/2}` and the drift bounds `DI`, `De` of section
1 (`the_one_period_tide_integral_is_the_closed_form`, `the_element_drifts_are_the_m1o_constants_De_and_DI`).
The closed form `integral_0^M dR/sqrt(1/R - 1/M) = (pi/2) M^{3/2}` is m1o's substitution; the
program checks the scalar constant `8 sqrt2 / sqrt(M0/2) = 16/sqrt M0`. This is the tide bound that
Statement A consumes.

**On the compact phase** the tide is **not** small: all three bodies lie within `S`, and `|F|` is
bounded only by `O(d'^{-3})` with `d'` the least gap. There is no `S^{-3/2}` here. The compact-phase
element change over one inner period is bounded by an explicit function of the compact bounds
(compactness of `{gap >= d, R <= S}`), which is what enters the map of section 3.2. This is the
regime Statement A explicitly does **not** cover, and the reason the compact phase is node S2.

### 3.2 The `C^k` next-launch map on an open domain

Let `K_ret` be the re-entry box of m1o section 3 (the inbound crossings `R = S`, `R' < 0`, with the
transversality `R'(t*)^2 >= 2 gamma(1/S - 1/M)`). On a **finite** compact phase the flow
`z |-> Phi(z) = phi_tau(z)` from `K_ret` to the next outward crossing `R = S` (`tau` the compact
dwell time) is `C^k` on the open domain of transversal crossings, by the finite-time flow of a
smooth vector field and the implicit function theorem. m1o section 7 gives the explicit `C^1` bound
`|D Phi| <= exp(Lam t*) (1 + |F3| |grad R|/rho)` (`the_reentry_map_growth_factor_is_finite`), with
`t* <= pi M_max^{3/2}/sqrt(2 gamma)` (`the_trip_time_is_bounded_by_the_peak`). The **closed form of
the `C^k` recursion** is the named `sorry` `c_k_bounds_of_the_launch_to_reentry_map` (m1o section 9,
item 1). These constants are of size `exp(c d'^{-3} M_max^{3/2})`: continuity, **not** contraction.
No Kepler-shear bound (linear in `t`, in place of `exp(Lam t*)`) is shown.

### 3.3 The next-launch pair identity and L4's handoff

The nearest pair **at the re-entry crossing** is decided from a rational box `B` by exact rational
squared-gap bracketing (no square root), with a rational margin or the answer "undecided":
[r2-g4-ledger-L4](r2-g4-ledger-L4-reentry-pair-identity-handoff.md) section 2
(`the_pair_at_reentry_is_decided_by_the_box`, cited, `sorry` here since the program does not
re-check L4's interval arithmetic). L4 also proves a three-way `route` (M1 / M2 / undecided) and
that in the Theorem A regime every re-entry certifies the launch pair `L` with squared slack
`g^2 - r^2 > 4(1-c) a_0 S`.

The nearest pair **at the next outward crossing** `t_out` is a different instant: between `t_in` and
`t_out` the pair can change. This is node S2, and it is the named `sorry`
`next_launch_pair_is_the_s2_conclusion` (m1o section 9 item 2, L4 section 9 item 1). **It is not
reducible to `B`.** The handoff this lemma provides is exactly: (i) the re-entry box, its
transversality and its pair identity (L4); (ii) the `C^k` map of section 3.2; and (iii) the honest
statement that the pair at `t_out` is S2's conclusion, needing S2's H-jump hypothesis
([s2-transversal-exit-section](s2-transversal-exit-section.md)). Where M1 holds, L4's rule applies
with the corrected floor `d - C S^{-3/2}` (m1o Theorem A), never `d - C S^{-2}` (m1o Theorem B).

## 4. Part C: the tail case

The dichotomy is exact: after the re-entry `t_in`, either there is an outward crossing `R = S`
(a launch, Statement B), or there is none. In the second case `R <= S` for all `t >= t_in`, an
infinite compact phase; this lemma returns the **tail case** (node S2 / `Q_II`), and declares no
launch (`no_next_launch_returns_the_tail_case`). It does **not** hide the infinite compact tail:
that is the separate `r2-g3-s2-tail-floor-invariant` / `c5-s2tail` obligation. A launch is declared
only at an outward crossing `R' >= 0`; the inward re-entry `R' < 0` is never declared a launch
(`a_launch_is_declared_only_at_an_outward_crossing`).

## 5. Interfaces

* **To c1-a2.** Statement A is c1-a2 section 4 `(ii) => (i-b)`: it turns the strict actual floor
  `inf gap = d + delta` into the fresh launch margin `j_* = kappa (delta/2)^2/a_hi`, with the
  named steps made explicit. It supplies the "exact local equivalence" c1-a2 says is missing there.
* **To m1o.** Part A consumes m1o Theorem A's one-trip drifts (`DI`, `De`) as read; Part B states
  m1o's section 7 `C^k` map and section 8/9 next-launch `sorry` exactly.
* **To S2 (c5).** The compact-phase floor and the next-launch pair identity are S2's. This lemma
  supplies the finite re-entry box and the map; where the pair at the next launch is needed, S2's
  H-jump hypothesis is required. The infinite compact tail is not touched.
* **To H (excluded).** Nothing here uses the polar band, `Theta`, `Z_delta` or the isosceles
  family. The polar H subcase is **excluded**, as the task requires, and no hypothesis of H enters.
  Where an outside-H theorem would need H, the interface is the statement that the orbit lies
  outside `Z_delta`; that dependency is left to the H fleet.

## 6. Sorries and joins

`--sorries` lists exactly four named steps; the assembly inherits them.

1. `passage_of_the_true_anomaly_within_one_period` — m1o Lemma PC: the true anomaly of the pair
   passes `0 mod 2 pi` within one inner period (section 2.5). The only analytic step Part A needs.
2. `c_k_bounds_of_the_launch_to_reentry_map` — the closed form of the `C^k` variational recursion
   for the flow and the crossing time (section 3.2; m1o section 9 item 1).
3. `the_pair_at_reentry_is_decided_by_the_box` — L4 section 2's rational squared-gap decision
   (cited; not re-mechanised here).
4. `next_launch_pair_is_the_s2_conclusion` — the nearest pair at the next outward crossing
   (section 3.3; S2, open).

Joins by reading (no program checks them): J-def, J-oscdrift, J-osc, J-eq, J-pair, J-val, J-link
(the table above). The program checks the algebra of sections 2.1 to 2.4, 2.6 and 3, and the typing
of sections 3.2 and 4.

## 7. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-local-06-periapsis-reentry.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-local-06-periapsis-reentry.chem.py
```

Result, recorded exactly:

* `uv run chemlean`: `not finished (20 theorems; resting 4 on sorry, 8 on assumptions)`. No false
  claim. The 8 "resting on assumptions" rest on their `given` hypotheses, not on `sorry`.
* `--sorries` lists exactly the four named steps of section 6; no other step rests on one.
* `uv run ruff check` and `uv run ruff format --check`: pass on this file.
* No float run. `--sorries three_bodies/general_theorem.chem.py` was **not** run: no file there was
  changed. No node closes; **`strict_closed = false`**.

## 8. What this does not do

* It does not prove the passage lemma (m1o Lemma PC), the `C^k` closed form, or the S2 next-launch
  pair identity. J-peri is proved **conditional** on the passage lemma and the cited m1o drift.
* It does not decide any rational start, close node M1, prove the compact-phase floor, or bound the
  infinite compact tail.
* It adds no rule to chemlean and does not make the checker laxer. It edits only its two owned
  files. It does not edit `h-*`, `r3-*`, `h4-*` or `CORE-H-*`, and does not touch the main
  checkout, other worktrees, or chemlean.
