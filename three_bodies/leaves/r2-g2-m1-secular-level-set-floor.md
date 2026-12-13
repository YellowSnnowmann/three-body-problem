# Lemma r2-g2-m1-secular-level-set-floor (serves g2-m1, kind computation)

Status: **proved-conditional, with corrections to the statement.** Every algebraic step is
shown. Two textbook joins stay as named `sorry`s (J1, J4). The statement as given has two
points that are wrong or ill-posed (section 1). The corrected statement is section 2.
Checks: `r2-g2-m1-secular-level-set-floor.chem.py` (26 theorems, 2 `sorry`).

## Joins made by reading, and sources

Joins that no program checks:

- **J1.** The model. The fixed-axis quadrupole averaged flow of
  `m1o-quadrupole-secular-classification` (its section 2) is taken as the flow. Its own
  join J1 (Kepler averaging, Delaunay equations) is not re-derived. This lemma says nothing
  about how far the real three-body flow is from it. `a` is constant only in the model.
- **J2.** The formula for `Phi` and the facts `h' = 0`, `Phi` conserved are taken from that
  note, section 2 (A). I read that note. The chemlean file re-checks the level identity, not
  the derivation of `Phi` from the tide.
- **J4.** A regular compact level curve of a one degree of freedom flow is one orbit. Named
  `sorry` `level_curve_is_one_orbit`. It is used only for sharpness (the bound is reached on
  the orbit). The floor bound itself does not use it (section 3, step 2).
- **J5.** The same-sign bookkeeping of a real quadratic (sum and product of roots, `q` is
  negative between its roots) is used as known. The steps are written out in section 3 and
  the identities are checked in chemlean.
- **J6.** A few case splits in section 4 (which of three real numbers is largest) are by hand.
  The polynomial identities behind them are checked in chemlean. The splits themselves are not.
- **J7.** Reflection `z -> -z` (same as J7 of the secular note): `h` and `-h` give the same
  `Theta`, `F`, and `e_max`. Used so that only `h > 0` is treated.

Sources.

| Source | Status |
| --- | --- |
| `m1o-quadrupole-secular-classification.md`, sections 1, 2, 5 | **read.** All formulas for `Phi`, `Phi_s`, `Phi_p`, the Kozai point `x* = sqrt(5/3) h` and `Phi_K` come from it. |
| Kozai 1962, Lidov 1962 | recalled, NOT read. Nothing rests on them. |
| `a6-parametric-family-qe.md` | read. Used only for the word "decision procedure". Here quantifier elimination is done by hand, so Tarski-Seidenberg is not used. |
| `t1-invariant-set-induction.md` | **not read** in this task. The use in "Why" is taken from the task text. |

A float run is evidence, not proof. Section 8 says which numbers are floats.

## 1. What is wrong with the request as written

1. **"Planar case: Theta = 0 reduction" mixes two cases.** `Theta = (1-e^2) cos^2 i = 0` is the
   *polar* plane (`i = pi/2`) or `e = 1`. It is not the planar problem. There every level
   has `e_max = 1` (closed form: `r_- = 0`, section 6.1), so `e_max < 1 - d/a` never holds.
   The genuinely planar case (`i = 0` or `pi`, the inner orbit in the plane of N) has
   `Theta = 1 - e^2` and sits on the lowest level `F = Phi_p = 3 Theta - 5`. Its `e_max`
   is `e` itself (section 6.2). Both closed forms are given.
2. **`e_max` is an algebraic function of `(Theta, F)` of degree 2.** The request says
   "exactly, rational/algebraic". True, and one smaller root of a quadratic gives it. No
   real closed field machinery beyond a square root is needed. The decision test is two
   *rational* inequalities, with no square root at all (section 5).
3. **"Away from the separatrix layer `S_gamma`" is not needed for the floor.** `S_gamma` was
   introduced for period bounds. The formula for `e_max` is valid on every level, the
   separatrix level included, so the floor holds there too. `S_gamma` is irrelevant for
   this lemma. (The *time* of one circuit does depend on it, and that is not claimed.)
4. **"the pair gap `r_min = a (1-e)`"** is the distance of the two inner bodies at pericentre
   in the Kepler model. It is `a` at the model's `a`. In the real problem `a` drifts
   (drift lemma DR), so the "floor" `d + eta` is a floor for the model flow with the
   current `a`. See section 7.
5. **"Compact K with `e_max < 1 - d/a0`"** is already a statement about `(Theta, F)` and
   `a0`. The set where it holds is not compact (it is open on the loss side), so the margin
   `eta(K)` is a function of `K`. That is what the lemma gives (section 5).

## 2. The corrected statement

Notation as in the secular note. `x = 1 - e^2`, `Theta = (1-e^2) cos^2 i = h^2`,
`s = sin^2 omega`,

    Phi(x, s; Theta) = -5 + 6x - 3 Theta + 15 (1-x)(1 - Theta/x) s,
    Phi_p = 3 Theta - 5   (coplanar, x = Theta),
    Phi_s = 1 - 3 Theta   (circular pole, x = 1).

For a level `F` put

    S   = 10 + 12 Theta - F,
    q(x) = 9 x^2 - S x + 15 Theta,
    x_a = (F + 5 + 3 Theta) / 6,
    D   = S^2 - 540 Theta,
    r_-  = (S - sqrt D) / 18,    r_+ = (S + sqrt D) / 18.

Fix `0 < Theta < 1`. Say `(Theta, F)` is *realised* if some state has them.

**Theorem.**

**(R) Realised levels.** `(Theta, F)` is realised iff `Phi_p <= F <= F_max(Theta)` with
`F_max = F_c := 10 + 12 Theta - 6 sqrt(15 Theta)` for `Theta <= 3/5` (this is `Phi_K`, the
energy of the Kozai point) and `F_max = Phi_s` for `Theta >= 3/5`. In all realised cases
`D >= 0` and `r_- <= x_a`.

**(E) The exact maximum.** On a realised level, the largest eccentricity on the whole level
set `{Phi = F, Theta fixed}` is

    e_max(Theta, F)^2 = 1 - r_-(Theta, F) = 1 - (S - sqrt(S^2 - 540 Theta)) / 18.

The point `x = r_-`, `s = 1` (`omega = pi/2`) is on the level, and every point of the
level has `x >= r_-`. Special values: `F = Phi_p` gives `r_- = Theta`; `F = Phi_s` gives
`r_- = min(1, 5 Theta/3)`; `F = Phi_K` gives `r_- = sqrt(5 Theta / 3)`. Always
`r_- <= sqrt(5 Theta/3)` (product of roots), so `e_max^2 >= 1 - sqrt(5 Theta/3)`.

**(F) The floor.** Let `a` be the (conserved) semi-major axis, `0 < d < a`, `rho = 1 - d/a`,
`kappa = 1 - rho^2 = (d/a)(2 - d/a)`. For a realised `(Theta, F)` and any orbit of the
model flow on that level, along the whole orbit

    a (1 - e)  >=  a (1 - e_max)  =  a (1 - sqrt(1 - r_-)).

Equality holds at one point of each orbit (J4). The gap `a(1-e_max) > d` holds iff
`e_max < rho` iff `r_- > kappa`.

**(M) Membership.** For a realised `(Theta, F)`:

    r_- > kappa   iff   5 Theta > 3 kappa^2   and   F > F_low(Theta),
    F_low(Theta) = 10 - 9 kappa + (12 - 15/kappa) Theta.

So `K_d := {(Theta, F) realised : 5 Theta > 3 kappa^2 and F > F_low(Theta)}` is the set where
the floor `a(1-e) > d` holds on the whole level. Its complement in the realised set (the
loss set) is `L_d = {Theta <= Theta_d} union {F <= F_low(Theta)}`, `Theta_d := 3 kappa^2 / 5`.
For `Theta > kappa`, `F_low < Phi_p` and the whole level range is in `K_d`.

**(H) Margin.** For `(Theta, F) in K_d` the margin `eta := a(1 - e_max) - d` is

    eta = a (rho - sqrt(1 - r_-))  >=  a kappa (F - F_low) / ( 2 rho (15 + 9 Theta - 18 kappa) ).

The set where the gap stays `>= d + eta` is `K_{d + eta}` (same test with `d + eta`).
For a compact `K` inside `K_d`, `eta(K) = min_K [a(1 - e_max) - d] > 0`, and
`eta(K) >= a kappa Delta_F(K) / (2 rho (24 - 18 kappa))` with `Delta_F(K) = min_K (F - F_low)`.

**(D) Distance to the loss set.** `K_d` touches `L_d`, so the infimum of the distance is 0.
For compact `K inside K_d`, with `m = 12 - 15/kappa`:

    dist(K, L_d)  >=  min( Delta_F(K) / sqrt(1 + m^2),  Delta_Theta(K) ),
    Delta_Theta(K) = min_K (Theta - Theta_d) > 0.

**(P) Planar and polar.** `Theta = 0`: `e_max = 1` for every `F`; `K_d` has no point with
`Theta = 0`. Coplanar: `F = 3 Theta - 5`, `e_max^2 = 1 - Theta`, and `(Theta, F) in K_d` iff
`e < rho`.

## 3. Proof of (E) and (F)

**Step 1. The level equation.** Multiply `Phi = F` by `x > 0`:

    x (Phi - F) = s B - A,   B = 15 (1-x)(x - Theta),   A = x (F + 5 + 3 Theta - 6x).

(chemlean `level_equation_is_s_B_minus_A`.) And `B - A = -q(x)` (`B_minus_A_is_minus_q`).

**Step 2. Every point of a level has `x >= r_-`.** Let `(x, s)` be on the level with
`0 <= s <= 1`, `Theta < x < 1`, so `B > 0`. Then `A = s B`, hence `B - A = (1 - s) B >= 0`, so
`q(x) <= 0` (`point_on_level_forces_q_nonpositive`). A real quadratic with positive leading
coefficient is `<= 0` only between its roots, so `D >= 0` and `r_- <= x <= r_+`.

The two pole points (`B = 0`) are treated apart, since there `s` is not fixed by the level.
At `x = Theta` the level is `F = Phi_p` and `q(Theta) = 0` (`coplanar_level_roots`). The other
root is `5/3`, since the product of roots is `5 Theta/3`. As `Theta < 1 < 5/3`, the smaller root
is `Theta`: `r_- = Theta = x`. At `x = 1` the level is `F = Phi_s` and
`q = 9 (x - 1)(x - 5 Theta/3)` (`separatrix_roots`), so `r_- = min(1, 5 Theta/3) <= 1 = x`.
So `x >= r_-` holds at the poles too.

Consequence: `e^2 = 1 - x <= 1 - r_-` for every point of the level. The orbit lies in the
level (`Phi` is conserved, J2). So `a(1-e) >= a(1 - sqrt(1-r_-))`. This is the floor in (F). It
uses no J4.

**Step 3. The bound is reached.** Suppose `r_-` is real and `r_- <= x_a`. Put `x = r_-`, `s = 1`.
Then `A(r_-) >= 0` (because `r_- <= x_a` and `x_a`'s factor is `F + 5 + 3 Theta - 6x = 6 (x_a - x)`),
and `B - A = -q(r_-) = 0`, so `B = A >= 0`. Hence `r_- in [Theta, 1]` and `s = A / B = 1` (if
`B = 0` then `x` is a pole and the point is already on the level). So `(r_-, s = 1)` is on the
level: the set `{x >= r_-}` is sharp. If the orbit is the whole level curve (J4) the
maximum is reached on the orbit. In libration there are two lobes, `omega -> omega + pi`
swaps them, and both contain a copy of this point. In circulation the curve is connected.
The separatrix and polar levels contain an equilibrium too, and the orbit through the
equilibrium has `e = 0` (not `e_max`). That does not change the floor bound, which is for the
level. (It is a point of sharpness for the *orbit* only; stated as such.)

**Step 4. Which `x` occur.** From Step 2 `x in [r_-, r_+]`. Also `s >= 0` needs `A >= 0` i.e.
`x <= x_a`. So the level lies over the single interval `[r_-, min(r_+, x_a)]`. This is the
claim (E).

## 4. Proof of (R)

Write `F = 6 x_a - 5 - 3 Theta`. Then `S = 15 + 15 Theta - 6 x_a` and (`q_at_xa_factors`)

    q(x_a) = 15 (x_a - 1)(x_a - Theta).

The level is realised iff `r_-` is real and `r_- <= x_a` (Steps 2 and 3, together with `r_- >= Theta`
from `x >= Theta`). Three ranges of `x_a`:

1. `Theta <= x_a <= 1`, that is `Phi_p <= F <= Phi_s`. Then `q(x_a) <= 0`
   (`circulating_levels_have_rminus_below_xa`), so `x_a` is between the roots: `D >= 0` and
   `r_- <= x_a`. Realised.
2. `x_a < Theta`, that is `F < Phi_p`. Then `q(x_a) > 0` (both factors negative). Also
   `x_a < Theta < 5 (1 + Theta)/8` (true as `Theta < 5/3`), so `x_a` is below the vertex
   (criterion in range 3): if the roots are real then `x_a < r_-`. Not realised.
3. `x_a > 1`, that is `F > Phi_s`. Then `q(x_a) > 0`, so `x_a` is below `r_-` or above `r_+`
   (or the roots are not real, then no point). It is above `r_+` iff it is above the
   vertex `S/18`, iff `24 x_a > 15 (1 + Theta)` (`xa_above_one_is_above_vertex_iff`).
   * `Theta < 3/5`: `x_a > 1 > 5 (1+Theta)/8`, so above the vertex. Realised iff the roots are real,
     iff `D >= 0` iff `F <= F_c` (the smaller root of `D = 0` as a function of `F`). Here `F_c >= Phi_s`
     since `F_c - Phi_s = (sqrt(15 Theta) - 3)^2`.
   * `Theta >= 3/5`: `F_c - Phi_s = (u - 3)^2` with `u = sqrt(15 Theta)`. Since `x_a` increases with `F`,
     `x_a <= x_a(F_c)`. And
     `x_a(F_c) - 5 (1 + Theta)/8 = (u - 3)(u - 5)/8 < 0` for `3 < u < 5`
     (`top_of_range_above_threshold_is_empty_when_T_big`, `top_of_range_below_threshold_sign`;
     `Theta < 1` gives `u < sqrt 15 < 5`). So `x_a` is below the vertex: `x_a < r_-`. Not realised.

That gives (R). At `Theta = 3/5` the two formulas for `F_max` agree. Checked against a float
grid in section 8.

## 5. Proof of (M), (H), (D) and the decision procedure

**(M).** Given realised, so `r_- <= r_+` are real, `S = 9 (r_- + r_+)`, `3 r_- r_+ = 5 Theta`
(`difference_of_q_values_splits`, `product_of_roots`, `q_factors_with_its_roots`). Also
`q(kappa) = kappa (F - F_low)` (`q_at_kappa_is_kappa_times_F_minus_Flow`), and
`q(kappa) = 9 (kappa - r_-)(kappa - r_+)` (`margin_identity`).

* (=>) `r_- > kappa`. Then `kappa < r_- <= r_+`, both factors negative, `q(kappa) > 0`, so
  `F > F_low`. Also `S/18 = (r_- + r_+)/2 >= r_- > kappa`, so `18 kappa < S`. From
  `q(kappa) > 0` and `18 kappa < S` we get `5 Theta > 3 kappa^2` (`membership_necessity`).
* (<=) `F > F_low` gives `q(kappa) > 0`: `kappa < r_-` or `kappa > r_+`. If `kappa > r_+ >= r_- > 0`
  then `3 kappa^2 > 3 r_- r_+ = 5 Theta` (`kappa_above_larger_root_forces_5T_below_3kappa_squared`),
  contradicting `5 Theta > 3 kappa^2`. So `kappa < r_-`. (`r_- > 0` since `r_- r_+ = 5 Theta/3 > 0`
  and `S > 0`.)

The set `F > F_low` is a half-plane in `(Theta, F)` (it is linear). `Theta > Theta_d` is a
half-plane. So `K_d` is the realised set cut by two half-planes. The realised set's upper
boundary is `Phi_K` or `Phi_s`. At `Theta = Theta_d` the line `F_low` meets `Phi_K` and is tangent to
it: `kappa (Phi_K - F_low) = 9 (sqrt(5 Theta/3) - kappa)^2` (`kozai_level_double_root` plus `q(kappa)`).
So `K_d` starts as a thin sliver at the single point `(Theta_d, Phi_K(Theta_d))` and widens.

**Decision procedure (output: the set `K_d`).** Input exact rationals `a > 0`, `d` with `0 < d < a`,
and a state with `Theta`, `F` rational (see below for how they come from a state).

1. `kappa := (d/a)(2 - d/a)`. Rational.
2. Accept iff `5 Theta > 3 kappa^2` and `F > 10 - 9 kappa + (12 - 15/kappa) Theta`.
3. For the margin `eta`: replace `d` by `d + eta` and test again. The largest `eta` is
   `a (rho - e_max) - ...`, where `e_max` needs one square root (E).

No square root and no quantifier elimination enters the membership test. The "set of
admissible `(Theta, F)`" is the explicit semialgebraic set `K_d` above. It is the quantifier-free
form of `exists (x, s): Phi = F and x <= kappa` (the loss set), obtained by hand. No Tarski-
Seidenberg is used.

How `(Theta, F)` come from a state. The exact state gives `x_0 = 1 - e_0^2`, `h_0 = eta_0 cos i_0`,
`s_0 = sin^2 omega_0`, all rational if the state is (they are rational functions of the Jacobi
position and velocity and of `a`, which is rational by the energy of the pair; no square root of a
non-square appears in `e^2`, `cos^2 i`, `sin^2 omega`). Then `Theta = h_0^2` and `F = Phi(x_0, s_0; Theta)`
are rational. This is by reading and J1 (the join from the exact state to model elements). It is
not checked.

**(H).** `rho - e_max = (rho^2 - e_max^2)/(rho + e_max) = (r_- - kappa)/(rho + e_max) >= (r_- - kappa)/(2 rho)`
since `e_max < rho`. And for `kappa < r_- <= r_+`: `9 (r_+ - kappa) < S - 18 kappa` (`margin_lower_bound`),
so by `margin_identity` `r_- - kappa = q(kappa) / (9 (r_+ - kappa)) > kappa (F - F_low)/(S - 18 kappa)`.
Since `F >= Phi_p`, `S <= 15 + 9 Theta <= 24`. This gives (H). The set `{gap >= d + eta}` is `K_{d+eta}`
because `a (1 - e_max) >= d + eta` iff `e_max <= 1 - (d + eta)/a`; (M) is the strict version, with the
non-strict one by the same proof using `>=`.
Compactness: `a(1 - e_max(Theta, F))` is a continuous function on the realised set (`r_-` is continuous
since `D >= 0` there), so its minimum over a compact `K inside K_d` is attained and is `> d`.

**(D).** `L_d = realised ∩ ({Theta <= Theta_d} ∪ {F <= F_low})`. The distance from a point
to the half-plane `{F <= F_low(Theta)}` is `(F - F_low)/sqrt(1 + m^2)` (slope `m = 12 - 15/kappa`). The distance
to `{Theta <= Theta_d}` is `Theta - Theta_d`. The distance to a union is the minimum.

## 6. The two special cases

**6.1 Polar plane, `Theta = 0`.** `q = 9x^2 - (10 - F) x = x (9x - 10 + F)`. `r_- = 0`. So
`e_max = 1` for every `F`, matching (F) of the secular note (every orbit reaches `e = 1`). The test
fails: `5 Theta = 0 < 3 kappa^2` (`polar_plane_is_never_admissible`). There is no `K_d` point.
For `Theta` small the necessary condition is `Theta > 3 kappa^2/5`, about `(12/5) (d/a)^2`:
the floor needs `cos^2 i (1 - e^2)` above that.

**6.2 Coplanar, `i = 0`.** `Theta = 1 - e^2`, `F = Phi_p`, the level is one point per `omega`
(a circle in the plane, rotating). `q(Theta) = 0` with the other root `5/3`, so `r_- = Theta`,
`e_max = e`, and `r_min = a (1 - e)`. The test says `kappa < Theta` iff `e < rho` (all
`e` on a grid of 19 by 19 rationals, `planar_level_agrees_with_eccentricity`). That is the
trivial case: in the planar model, `e` is constant.

## 7. What this does and does not give M1 and T1

* **Given.** For the model flow, the floor `a(1-e) > d` on the whole forward and backward
  orbit is a membership test of `(Theta, F)` in `K_d`, two rational inequalities. `K_d` is
  invariant under the model flow trivially, since `Theta`, `F`, `a` are conserved. A common margin
  `eta` over many returns is the same test with `d + eta`: it needs a compact set `K inside K_{d+eta}`.
* **Not given.** (a) How the real flow moves `(Theta, F, a)` from one excursion to the next.
  That is the drift lemma DR and the re-entry lemma. This lemma supplies the *target set*
  for such a drift, not the drift. (b) Whether `K_d` is non-empty for the family M1 uses.
  `K_d` contains the whole `Theta > kappa` strip, so a generic non-polar inner orbit is
  in it. It excludes any orbit that reaches the polar band `Theta <= Theta_d`. Whether `Theta_d`
  matches H's polar band is a join for H and is not claimed. (c) The step from `a(1 - e)` in the
  Kepler model to the true inner gap is the model join J1 (the true gap is at least the model gap
  minus a tidal correction of order `eps`). Not shown here.
* **Fixed axis.** N is the direction fixed in the model. In the real problem it moves slowly
  (leaf 4). So `(Theta, F)` are only adiabatic invariants. The lemma uses frozen N.

## 8. What each number is

Exact (chemlean or by hand): every identity, the roots at `F = Phi_p, Phi_s, Phi_K`, the sum and
product of roots, the tests on the 10 rational levels, the worked example below, the planar grid.

Float, evidence only (one run in the scratch area, not saved in the repo):

* For 300 random `Theta in (0.01, 0.99)`: a grid in `(x, s)` gave `min Phi = Phi_p` to `1e-9` and
  `max Phi = F_max` of (R) to `1e-3` (grid resolution).
* For 1500 random realised levels: the smallest `x` on a fine grid of 200001 points with `0 <= s = A/B <= 1`
  agreed with `r_-` to `5e-6`, the grid step.

These are evidence for (R) and (E). The proofs above do not use them.

**Worked example (exact).** `a = 1`, `d = 1/10`: `kappa = 19/100`, `Theta_d = 1083/50000`. At
`Theta = 1/10`: `F_low = 3031/1900 ~ 1.595`, `F_max ~ 3.85`. So `F in (3031/1900, F_max]` is admissible.
The separatrix level `F = 7/10` is lost (`r_- = 5 Theta/3 = 1/6 < 19/100`, `e_max = sqrt(5/6) ~ 0.913 > 0.9`). `F = 2` is
admissible. All checked by `worked_example_a_1_d_one_tenth` (with a squared inequality instead of a root).

## 9. What stays open (smaller exact statements)

1. `level_curve_is_one_orbit` (J4): sharpness only.
2. `averaged_flow_is_the_model` (J1): the model join. With it, everything is exact.
3. Move of `(Theta, F, a)` along real returns: lemma DR, not here.
4. Match of `Theta_d` to H's band, and of `K_d` to the launch family (leaf H and T1).
5. Hand case splits in section 4 (J6) as chemlean case proofs. Optional.

`--sorries` on this file lists exactly the two `sorry`s of items 1 and 2. I did not run
`--sorries` on `general_theorem.chem.py` (not asked; I edit no other file).
