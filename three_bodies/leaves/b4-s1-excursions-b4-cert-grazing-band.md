# b4-s1-excursions-b4-cert-grazing-band: the exact band boundary, and the set node M must cover

Serves node S1 of `LEAF_B.md`, residual `s1-excursions-r11` (the grazing launch band outside the
spin margin) of `B-NONH-AUDIT.md` section 3. Group `s1-excursions`, strategy C (finite certificates
and the excursion boundary handoff). Program:
`b4-s1-excursions-b4-cert-grazing-band.chem.py`.

**Status: reduced, with the reduction sharpened and the obstruction proved.** The blanket `sorry`
`grazing_launch_band_outside_the_spin_margin` of `s1-compact-launch-set-interval-validation.md`
section 5 asks for a decision of the launches that fail the S1 launch test. The earlier leaf on this
residual reduced the band to "(M) the node-M margin, or the exact graze". This leaf sharpens that: it
finds the **exact** boundary `R_*(S)` of the band (not a collar), identifies the residual exactly
with the osculating pericentre condition, and **proves** that the band strictly contains a nonempty
set that neither the launch test nor any hit-or-graze certificate can decide. So the band is exactly

* **(shortfall)** `nu < 0`: the osculating pericentre `q < d`, a strict shortfall (a hit candidate);
* **(graze)** `nu = 0`: `q = d`, the exact graze (core c3);
* **(margin sub-band)** `0 < nu <= R_*(S)`: a nonempty set that needs the **sharp drift** (DR/H3) or
  the **node-M margin** (M). It is not a graze and not a hit-or-graze case.

The exact boundary, the nonemptiness, the periapse identification, the explicit raise of `S`, and the
reformulation of (M) as a uniform osculating clearance are all proved in the program. (M), the sharp
drift and core c3 are elsewhere, so this is **not** strict closure.

## 0. Sources, read status, and joins

| Source | Read status | Used for |
| --- | --- | --- |
| `s1-compact-launch-set-interval-validation.md` | **read in full** | the launch test T1-T3, the sorry and its two exits (section 5) |
| `s1-degenerate-torque-and-high-eccentricity.md` | **read in full** | the three-valued verdict, the order regress |
| `b4-s1-excursions-grazing-complete-triage.md` | **read in full** | the finite-order trichotomy, the mapping to the tangent set |
| `b4-a-admission-launch-chain-grazing.md` | **read in full** | the periapse identity, the typed outcomes (section 5) |
| `b4-s1-excursions-tangency-open-barrier.md` | **read in full** | the scaling law `mu(s_lam x) = lam mu(x)`, `int T_d = empty` |
| `b4-s1-excursions-window-admission.md` | **read** (header, Theorem F) | the margin route as an S2 input |
| `c1-a4-tangency-class-has-no-open-certificate.md` | **read** | the scaling law |
| `a1-sqrt-independence.md`, `a2-radical-sign-sound.md` | **read** (statements) | exact sign of a combination of radicals |
| `CORE-c3-p2.md` | **read** (sections 1, 2, 4) | the graze is core c3, open |
| `fact_what_is_left.chem.py` | **read** | `rho0, rho, vm, S1`; the speed bound `|s0| <= 2 rho0 vm` (called `om` here) |
| `B-NONH-AUDIT.md` s.3, `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` | **read** | the node, the residual, the status words |
| `notes/87`, `notes/18`, `notes/16`, `notes/183`, `notes/184`, GMPS, Herman, KAM, McGehee | **not read** | nothing rests on them |

Joins that no program checks (each used at the place named):

* **J1 (drift identity).** `Delta_s = C_s S^(-3/2)` and `Delta_eps = C_e S^(-3/2)`, from the compact
  leaf's checked identity `Delta_s^2 S^3 K = 432 (G m3)^2 rho^4` (and the same for `Delta_eps`).
  Program: `the_two_drifts_are_pure_powers_of_y`.
* **J2 (one-trip theorem).** An admitted launch keeps every gap `> d` over its whole excursion:
  the corrected theorem of the compact leaf, with its own joins J1-J6 there. Used, not re-derived.
  Program `sorry` `the_one_trip_theorem_holds_for_an_admitted_launch`.
* **J3 (periapse identity).** The osculating identity `nu = -2 eps0 (q-d)(Q-d)` of the launch-chain
  leaf section 5. Re-derived in the program (`the_undrifted_margin_factors_through_the_two_apsides`).
* **J4 (flow facts).** The scaling law `mu(s_lam x) = lam mu(x)` of `c1-a4`, so no open test decides
  a graze. Program `sorry` `no_open_test_decides_the_exact_graze`.
* **J5 (velocity bound).** `|s0| <= r12 |u| <= 2 rho0 vm = om` on the local row T1, from
  `fact_what_is_left`. Used only to state the launch-set hypotheses; not needed by the boundary.

No float run is used; every number below is an exact fraction or a chemlean root with a bound.

## 1. The launch test, the band, and the boundary

Fix the exact data, `G`, masses, hit distance `d > 0`, and a section `S >= S1`. With `M = m1 + m2`,
`kappa = G M`, `K = G(m1+m2+m3)`, `Sigma = G(m1 m2 + m1 m3 + m2 m3)`, `rho0 = Sigma/|E|`,
`rho = 2 rho0`, `vm^2 = 4 (Sigma/d)(1/m1 + 1/m2)`, put `v* = sqrt(3K/S)` and

    Delta_s   = C_s S^(-3/2),   C_s = 12 sqrt(3) G m3 rho^2 / sqrt(K),
    Delta_eps = C_e S^(-3/2),   C_e = 12 sqrt(3) G m3 rho vm / sqrt(K),
    eps_bar   = eps0 + Delta_eps,   g(x) = 2 kappa x + 2 eps_bar x^2,   g0(x) = 2 kappa x + 2 eps0 x^2.

The launch test has a local row, a bound row, and a spin row:

* **T1** (local): `E < 0`, every gap `>= d`, `r12 <= 2 rho0`, `R = S >= S1`, `R' >= 0`;
* **T2** (bound): `eps_bar < 0` and `2 |eps_bar| d <= kappa`;
* **T3** (spin): `|s0| > Delta_s` and `(|s0| - Delta_s)^2 > g(d)`.

A launch is **admitted** if T1, T2, T3 all hold; the compact leaf's theorem (J2) then keeps every
gap above `d` over the whole excursion. The **band** is the complement. On the bound row T2 the test
curve is positive, `g(d) = 2 d (kappa - |eps_bar| d) >= kappa d > 0` (from `eps_bar < 0` and
`2 |eps_bar| d <= kappa`), so `h = sqrt(g(d))` is real
and `h > 0`. This leaf's scope is the spin part: with T1 and T2 standing, the band is exactly T3
failing.

**The undrifted spin margin.** Put `nu = |s0|^2 - g0(d)`. This is the spin invariant minus the test
curve, taken with the *undrifted* energy `eps0`. Its sign is read in section 4.

## 2. The exact band boundary `R_*(S)` (new)

The earlier leaf identified the band with the collar `|s0|^2 - g0(d) < 2 om Delta_s + 2 Delta_eps d^2`
(an inequality, and loose by a factor of `om`). The sharp statement is an equality with an explicit
boundary.

**Theorem A1 (exact identity, no sign on `g(d)`).** With `nu = |s0|^2 - g0(d)` and
`g(d) = g0(d) + 2 Delta_eps d^2`,

    (|s0| - Delta_s)^2 - g(d) = nu - (2 |s0| Delta_s - Delta_s^2 + 2 Delta_eps d^2).

*Proof.* Expand `(|s0| - Delta_s)^2 = |s0|^2 - 2 |s0| Delta_s + Delta_s^2` and substitute
`|s0|^2 = nu + g0(d)`, `g(d) = g0(d) + 2 Delta_eps d^2`. The `g0(d)` cancels into `nu`; the rest is
`nu - 2 |s0| Delta_s + Delta_s^2 - 2 Delta_eps d^2`. This holds for every value of `g(d)`, positive,
zero or negative: no bound row is needed for the identity. Program:
`the_square_clause_is_the_margin_threshold`.

Hence the square clause `(|s0| - Delta_s)^2 <= g(d)` is *exactly* the threshold
`nu <= 2 |s0| Delta_s - Delta_s^2 + 2 Delta_eps d^2`.

**Theorem A2 (boundary).** On the bound row T2, put

    R_*(S) = Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2,    h = sqrt(g(d)) >= 0.

Then the spin band is exactly the single interval `|s0| <= Delta_s + h`, and

    |s0| <= Delta_s + h   iff   nu <= R_*(S).

So the band is **exactly** `{nu <= R_*(S)}`, and its complement (T3) is **exactly** `{nu > R_*(S)}`.

*Proof.* The spin row T3 forces `|s0| > Delta_s + h`: `(|s0| - Delta_s)^2 > h^2` gives
`|s0| - Delta_s > h`, the other root `|s0| - Delta_s < -h` being excluded by `|s0| > Delta_s >= 0`
(program `the_test_row_is_the_magnitude_beyond_the_interval`). Conversely `|s0| > Delta_s + h` gives
`|s0| > Delta_s` and `(|s0| - Delta_s)^2 > h^2 = g(d)`
(`the_magnitude_beyond_the_interval_is_a_test_pass`). So T3 holds iff `|s0| > Delta_s + h`. For the
second row, `|s0| <= Delta_s + h` with both sides non-negative squares to

    |s0|^2 - (Delta_s + h)^2 <= 0   i.e.   (|s0|^2 - g0(d)) - (Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2) <= 0,

using `h^2 = g(d) = g0(d) + 2 Delta_eps d^2`. The left side is `nu - R_*`. The two directions are the
program's `below_the_boundary_interval_the_margin_is_at_most_the_boundary` and
`above_the_boundary_interval_the_margin_is_above_the_boundary`, and the converse `nu > R_* => T3` is
`a_value_beyond_the_boundary_is_a_test_pass`. The band and T3 are complementary by the total order
(`the_band_is_the_axis_or_the_square_clause`). ∎

**Theorem A3 (positive width).** `R_*(S) = Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2 > 0`, since
`Delta_eps = C_e y^3 > 0` (as `G m3 > 0`, `y = S^(-1/2) > 0`) and `d > 0`
(`the_band_boundary_is_positive`). So the band has positive width at every section. This also shows
the two clauses of the lemma's parenthetical are one condition, with the drift widening the threshold
by exactly `Delta_s + h` rather than by a fitted collar.

## 3. The drifts are pure powers, and an explicit envelope raises `S` (Theorem B, the raise)

**Theorem B1 (pure powers, J1).** With `y = S^(-1/2)`, the drifts are `Delta_s = C_s y^3` and
`Delta_eps = C_e y^3`, with `C_s, C_e` independent of `S`. Program:
`the_two_drifts_are_pure_powers_of_y`.

**Theorem B2 (boundary collar).** With `h <= H` and `0 < y <= 1`
(`y^6 <= y^3` and `h <= H`),

    R_*(S) = Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2 <= C_rho y^3,   C_rho = C_s^2 + 2 C_s H + 2 C_e d^2.

Program: `the_exact_boundary_is_at_most_a_constant_times_y_cubed`. So the exact boundary is a pure
power collar, and the constant is explicit and section-free.

**Theorem B3 (explicit raise).** Let `Y = min(1, m/(2 C_rho))`. Then `Y > 0`, `Y <= 1`,
`2 C_rho Y <= m`, and for every `0 < y <= Y` one has `R_*(S) <= C_rho y^3 <= C_rho Y <= m/2 < m`. So
the single section threshold `S_* = Y^(-2)` puts the exact boundary below the margin `m`, built from
the data and the margin only, never from the orbit history (program
`an_envelope_makes_the_boundary_fall_below_a_margin`, `a_positive_envelope_exists`,
`the_envelope_worked_through_a_concrete_section`). This is the lemma's "`S` can be raised"; it is
proved, not assumed.

## 4. The margin route, and what (M) really is (Theorem C)

**Node-M launch margin (ME).** There is a launch family `(x_S)`, one state at each section
`S >= S1`, each satisfying the local row T1 at its section, and each carrying margins uniform in `S`:

    nu = |s0|^2 - g0(d) >= m > 0,   eps0 <= -e < 0,   2 |eps0| d <= kappa - kappa_2.

**Theorem C1 (energy row).** `eps0 <= -e` and `Delta_eps < e` give `eps_bar = eps0 + Delta_eps < 0`;
and `2 |eps0| d <= kappa - kappa_2` with `2 Delta_eps d <= kappa_2` gives
`2 |eps_bar| d = -2 (eps0 + Delta_eps) d <= kappa`. Program: `the_margin_keeps_the_energy_row`.

**Theorem C2 (spin row).** With `nu >= m`, `R_*(S) < m` and `|s0| <= om` bounded (J5), Theorem A2
gives `nu > R_*`, hence `|s0| > Delta_s + h`, hence T3. Program:
`a_value_beyond_the_boundary_is_a_test_pass`, `the_margin_route_admits_the_launch`.

**Theorem C3 (margin route).** At a section where the exact boundary is below the margin,
`R_*(S) < m`, the launch `x_S` satisfies T2 and T3, hence is admitted. With J2 it is certified over
the whole excursion. By Theorem B3 this holds for every `S >= S_*`, so **the band contains no launch
of the set M produces once the section passes `S_*`**. S1 consumes (ME); it does not prove it.

**Correction carried from the compact leaf.** The compact leaf's route 1 names only `m` and `e`. The
energy row T2 additionally needs `eps0` bounded below in magnitude, `2 |eps0| d <= kappa - kappa_2`;
the missing margin `kappa_2` is part of (ME) here. This does not weaken the claim; it adds a
hypothesis M must in any case supply.

**Theorem C4 ((M) is a uniform pericentre clearance).** From J3, `nu = 2 (-eps0)(q-d)(Q-d)`. With
`eps0 < 0` and `d < Q`, the condition `nu >= m` is *equivalent* to

    q - d >= m / (2 (-eps0)(Q - d)).

So the node-M margin is exactly a uniform lower bound on the **osculating pericentre clearance**
`q - d` (program `the_margin_is_a_uniform_osculating_clearance`). This is the geometric form of (M),
and the one an M/S2 argument can aim at.

## 5. The residual is the osculating pericentre condition, and it is decided (Theorem D)

**Theorem D1 (periapse identity, J3).** For a bound inner pair (`eps0 < 0`) with osculating pericentre
`q`, apocentre `Q`, spin `|s0|`: `|s0|^2 = -2 eps0 q Q` and `kappa = -eps0 (q + Q)`, so

    nu = |s0|^2 - g0(d) = -2 eps0 (q - d)(Q - d).

Program: `the_undrifted_margin_factors_through_the_two_apsides` (a re-derivation, exact).

**Theorem D2 (sign = clearance).** With `eps0 < 0` and `d < Q`, `-2 eps0 > 0` and `Q - d > 0`, so the
sign of `nu` is the sign of `q - d`:

* `nu < 0` iff `q < d` — a **strict shortfall**: the undrifted spin row fails at zero drift and the
  osculating pericentre is inside the floor (`a_negative_margin_is_a_strict_shortfall`);
* `nu = 0` iff `q = d` — the **exact graze**, a closed equality
  (`a_vanishing_margin_is_the_exact_graze`);
* `nu > 0` iff `q > d` — an osculating clearance
  (`a_positive_margin_is_an_osculating_clearance`).

So the residual `{nu <= 0}` is **exactly** the osculating pericentre condition `q <= d`, with no
error term beyond the drift. And because `nu` is a rational combination of square-free radicals of
the exact launch data, its sign and its vanishing are decided exactly by the multiquadratic sign
characters (a1, a2): the residual is a **decided** set, not an interval test. This is why the exact
graze `nu = 0` is the only genuinely undecidable value (program `sorry`
`the_exact_graze_is_decided_by_the_multiquadratic_sign`, and J4 for the empty interior).

## 6. The obstruction: the margin sub-band is nonempty (Theorem E, new)

**Theorem E1 (nonempty).** For every section with `R_*(S) > 0` (Theorem A3) and `g0(d) >= 0`, there
is a launch with `0 < nu <= R_*(S)`: take `|s0|^2 = g0(d) + R_*(S)/2`, so `nu = R_*(S)/2`. It fails
the spin row (it is in the band, `nu <= R_*`) but carries a strictly positive undrifted margin
(`nu > 0`). Program: `the_margin_sub_band_is_nonempty`.

*The hypothesis `g0(d) >= 0` is the S1 regime.* `g0(d) = 2 d (kappa - |eps0| d)`, so `g0(d) >= 0`
iff `d <= kappa/|eps0| = 2 a`, where `a` is the osculating semi-major axis. The S1 floor already holds
`d <= a` (the corrected pair identity, `s1-far-gaps-and-pair-identity`; `CONTINUE.md`), so `g0(d) >= 0`
holds with room. (If `g0(d) < 0` and `R_* < -g0(d)` the margin sub-band can be empty; that case is
outside the S1 floor and is not claimed here.)

**Theorem E2 (not a graze).** A launch of the margin sub-band has `nu > 0`, so `nu != 0`: it is not
the graze. Program: `the_margin_sub_band_is_not_a_graze`. By Theorem D2 it has `q > d`, so it is not
the strict shortfall either.

**Theorem E3 (exactly the crude-bound set).** The launches that pass the undrifted spin row
(`nu > 0`) and fail the drifted row (`nu <= R_*`) are exactly the margin sub-band `{0 < nu <= R_*}`
(program `the_crude_drift_is_exactly_what_leaves_the_margin_sub_band_uncertified`). So the crude
drift bound `Delta_s`, which *defines* `R_*`, is exactly what leaves them uncertified: nothing else
about them is wrong.

**Theorem E4 (the obstruction).** At every section the band strictly contains the nonempty set
`{0 < nu <= R_*}` of launches that are neither grazes nor strict shortfalls, and that the launch test
cannot admit (they are the band). Therefore **the band cannot be closed by any hit-or-graze
certificate alone**: a launch of the margin sub-band is decided only by

* the **sharp drift** (DR/H3/Corollary C) — a bound `|s(t) - s0| <= delta` with `delta < nu` over the
  excursion, sharper than the crude `Delta_s`, after which the compact leaf's Step 6 keeps every gap
  `> d`; or
* the **node-M margin** (M), when the launch's margin is above the boundary at the section used.

The earlier leaf treated a positive margin as automatically covered by (M). It is not: (M) is a
*uniform* margin, and the margin sub-band is exactly the set of launches whose margin is positive but
below the boundary. That is the sharpening, and it is the reason the band is a `sorry` and not a
dropped case: `undecided` here is a real, nonempty output.

## 7. The corrected verdict

**Theorem F (the cover).** For every launch in the spin band (T1 and T2 hold, T3 fails), exactly one
of the three disjoint cases holds, by the sign of `nu = |s0|^2 - g0(d)`:

* **(shortfall)** `nu < 0`: `q < d`. A strict shortfall, a hit candidate, decided by a finite hit
  witness when it breaches (t2, program `sorry` `a_hit_is_a_finite_witness`); soundness only, a
  timeout certifies nothing.
* **(graze)** `nu = 0`: `q = d`. The exact graze, a closed equality: the single open reduction, handed
  to core c3.
* **(margin sub-band)** `0 < nu <= R_*(S)`: the set Theorem E proves nonempty, decided by the sharp
  drift (DR/H3) or the node-M margin (M).

Program: `the_band_is_the_shortfall_or_the_graze_or_the_margin_sub_band`, assembled with the boundary
(section 2), the raise (section 3), the margin route (section 4) and the periapse split (section 5)
into `the_grazing_band_is_boundary_shortfall_graze_or_margin_set`. No failing case is dropped, and
`undecided` is not treated as closure.

**Why the band is not a case to drop.** (a) It is nonempty at every section (it contains
`|s0| <= Delta_s`, e.g. `|s0| = 0`, where `nu = -g0(d) <= 0 <= R_*`). (b) It is not always a hit:
the graze `nu = 0` is a closed equality and no open
test is sound there (J4). (c) It is not always a margin: the margin sub-band is a genuine nonempty
set (Theorem E4). The three parts are exactly the shortfall, the graze and the margin sub-band.

## 8. What changed from the earlier leaf on this residual

* The boundary is now the exact `R_*(S) = Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2`, and the band is
  the equality `{nu <= R_*}`; the earlier collar `2 om Delta_s + 2 Delta_eps d^2` is replaced.
* The `(M)` requirement is now **necessary**, not just sufficient: the margin sub-band `{0 < nu <= R_*}`
  is proved nonempty and disjoint from the graze (Theorem E). The earlier leaf treated positive
  margin as automatically (M).
* `(M)` is reformulated as a uniform osculating pericentre clearance `q - d >= m/(2(-eps0)(Q-d))`
  (Theorem C4).
* The residual `{nu <= 0}` is identified exactly with the osculating condition `q <= d` and decided by
  the multiquadratic sign (Theorem D2).
* The raise is now driven by the exact boundary (Theorem B3), with `C_rho` explicit.

## 9. Interfaces (stated, not used)

* **(M) node M/S2.** The uniform margin (ME) on the set of launches M produces — an M1 / ledger-K
  obligation. S1 consumes it and does not prove it. `CORE-c1-drift.md` records that, on M1, c1 is
  B-certification plus the c5 floor; (M) is exactly the uniform clearance such a floor would give.
* **(DR/H3) the sharp drift.** The bound `|s(t) - s0| <= delta < nu` on the excursion
  (`s1-spin-and-energy-drift-whole-excursion`, `b4-s1-excursions-sharp-drift-constants`, the c1 hard
  core). This is the alternative to (M) on the margin sub-band.
* **(c3) the exact graze.** `nu = 0` / `q = d`. Core problem c3 (`CORE-c3-p2.md`), open; no rational
  start is decided. Decidable exactly by the multiquadratic sign, but not by any open test.
* **(H).** If the launch lies on the polar band, the whole excursion is subtree H's problem and the
  identification of the S1 graze with a tangency class of the M1 problem is H's. Outside the polar
  band nothing here depends on H; the dependency is left to the separate H fleet.

## 10. Named sorries (as `--sorries` lists them)

1. `the_sharp_drift_decides_the_margin_sub_band` — DR / H3 / Corollary C: the sharp drift below `nu`.
2. `no_open_test_decides_the_exact_graze` — c1-a4 scaling `mu(s_lam x) = lam mu(x)`.
3. `the_exact_graze_is_decided_by_the_multiquadratic_sign` — a1/a2 exact sign of radicals.
4. `a_hit_is_a_finite_witness` — t2: finite checkability of a hit witness.
5. `the_one_trip_theorem_holds_for_an_admitted_launch` — the compact leaf's corrected theorem (J2),
   with its own joins J1-J6 there.

Joins by reading: J1 (drift identity), J3 (periapse identity, re-derived), J4 (flow scaling), J5
(velocity bound). J2 is a `sorry` above rather than a bare join, because it carries the compact
leaf's own conditional joins.

## 11. Program and checks

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-cert-grazing-band.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-cert-grazing-band.chem.py
```

Recorded exactly:

* `uv run chemlean`: `not finished (30 theorems; resting 5 on sorry, 23 on assumptions)`, no false
  claim, exit 0.
* `--sorries` lists exactly the five named in section 10.
* `uv run ruff check` and `uv run ruff format --check`: clean.
* `--sorries` on `general_theorem.chem.py` was not run: no file there changed. No float run.

## Not claimed

* Nothing decides a rational start; nothing closes S1, M, P2, P3 or c3.
* The margin sub-band is not claimed safe or hit; only that it is nonempty, not a graze, and needs
  DR/H3 or (M).
* The nonemptiness theorem assumes the S1 regime `g0(d) >= 0` (`d <= a`); the case `g0(d) < 0` is
  outside the S1 floor and is not claimed.
* The constants are not optimised. `R_*` is exact; `C_rho` is one explicit sufficient collar.

## Verdict

The `grazing_launch_band_outside_the_spin_margin` `sorry` is replaced by a proved exact cover. The
band is exactly `{nu <= R_*(S)}` with `R_*(S) = Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2`, positive,
falling like a pure power, and driven below any margin by an explicit envelope `Y` (hence a finite
`S_* = Y^(-2)`). A launch carrying the node-M margin is admitted past `S_*` (with the corrected
magnitude margin `kappa_2`). The residual is the osculating pericentre condition `q <= d`, decided
exactly. The margin sub-band `{0 < nu <= R_*}` is proved nonempty and disjoint from the graze, so the
band cannot be closed by any hit-or-graze certificate: it needs the sharp drift (DR/H3) or the node-M
margin. What remains is exactly (M), DR/H3 and the exact graze (c3). Status **reduced**: the cover is
proved and the obstruction is proved, but (M), DR/H3 and c3 are elsewhere, so this is not strict
closure. **`strict_closed = false`.**
