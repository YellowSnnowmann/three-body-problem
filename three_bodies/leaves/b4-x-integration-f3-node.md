# b4-x-integration-f3-node: node F3 assembled

x-integration leaf for node **F3 (zero-energy classification and clearance)** of
[LEAF_B.md](../../LEAF_B.md). It covers the inventory residuals **r24-r28** (F3 clearance;
Euler clearance; spin floor; U1/U2 near Euler; F3 verdict) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md), section 11.

**Status: `reduced`, not closed.** F3 is cut into a proved verdict layer, a proved
homothetic/Euler stratum, a **resolved** spin-floor residual (r26), and one open core. The
node is **not** a closed node: the clearance sorry `f3_clearance_of_parabolic_orbits` is open
new mathematics, and no second agent has sound-checked this assembly. `strict_closed = false`.

Companion program: [b4-x-integration-f3-node.totum.py](b4-x-integration-f3-node.totum.py)
(31 theorems; 4 on `sorry`, 17 on `given` hypotheses; `--sorries` lists exactly the four in
section 8).

This file supersedes the earlier pass of `b4-x-integration-f3-node` and the F3 part of
[b4-x-integration-fix-f3-node](b4-x-integration-fix-f3-node.md) in three respects: it **proves**
the `q > 0` floor is empty at E = 0 (killing the named sorry `spin_floor_for_q_positive`), it
proves the spin tail **converges** at E = 0 with an explicit bound, and it proves the
**angular-momentum split** that turns the surviving spin floor into a scattering datum. It does
not weaken any claim in those files.

## Sources, and whether they were read

| Source | Read? | Used for |
| --- | --- | --- |
| `LEAF_B.md` (F3, F1/F2, D-to-Q) | read | the F3 obligation |
| `general_theorem.totum.py` (`what_is_left_is_open`, docstring) | read | the parent sorry, the hit convention |
| `fact_what_is_left.totum.py` (F-a, F-b, F-c, docstrings) | read in part | the verdict layer |
| `for_ever_parting.totum.py` (top docstring, `never_this_near`) | read in part | the spin/energy test, the gate |
| `fact_zero_one_leaves.totum.py`, `fact_zero_all_part.totum.py` | not read; used only through `fact_what_is_left` | the escape/one-leaves facts |
| the F3 leaves listed in section 3, and the b4-x/b4-f siblings | read | their claims, keys, and `sorry`s |
| Moulton 1910; Moeckel notes; Wintner; Smale/Palmore; McGehee (1974); Marchal-Saari 1976; Saari 1971; Fenichel/HPS; GMPS; Fejoz; Zhao; Danby | **not read** | none rests on them; each is named where the leaf that uses it says so |

Nothing here rests on an unread source except where a leaf carries a `sorry`.

## 1. What F3 must supply

Node F3 is "Zero-energy classification and clearance". Read with
`general_theorem.what_is_left_is_open`, the F3 obligation is two things:

1. **Classification at E = 0.** On the residual branch (no hit, no escape with speed to
   spare) say what the motion is; and decide boundedness.
2. **Clearance at E = 0.** When an answer needs "no later hit", supply a whole-future
   certificate, not a timeout.

At E = 0 the third kind of `what_is_left_is_open` ("one swings out for ever") is replaced by
**ALLPART** (all three part), and "one leaves with no speed to spare" is the residual; the
parent sorry does not itself ask for clearance. Clearance is a second, separate obligation.

## 2. Words

Fix an exact valid start `x` with `E = 0` (G = 1, positive masses).

- HIT: some two bodies meet at a finite time, i.e. a gap is at most `d` (the repository's
  convention; a collision is the `d = 0` case). NOHIT is its negation.
- ESC: no hit, and one body leaves with a positive limit speed ("speed to spare").
- ALLPART / CP: no hit, and every distance tends to infinity. These are the same at E = 0.
- STAY: the motion exists for all time, and all distances stay below a fixed size.
- `m(x)`: the infimum over `t >= 0` of the smallest gap. On a parabolic start it is attained
  (Theorem P, [b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)).
- R0: exact rational E = 0 start, no positive-speed escape, not a decided homothetic orbit.

## 3. r28. The F3 verdict, with the not-ESC hypothesis carried

**Claim A (classification).** For every exact E = 0 start, the implication

    CP(x):  if NOHIT and not ESC, then ALLPART and all limiting speeds are 0

is true. It is F-b (`what_is_left_at_zero_energy`) → ALLPART plus F-c
(`at_zero_energy_all_three_part_and_the_speeds_tend_to_0`) → speeds 0. It uses no property of
`x` beyond `E = 0`. **The F-c docstring omits the hypotheses.** Its body rests on F-b, whose
docstring states "no hit, no one leaves with speed to spare". Both are needed: ESC at E = 0
(a body leaving a bound pair) is exactly what F-b excludes. So the corrected verdict carries
`not ESC`.

**Claim B (boundedness).** At E = 0, STAY is false for every exact valid start. Case HIT: no
all-time solution. Case NOHIT: F-a (`at_zero_energy_the_size_grows_for_ever`) makes the size
unbounded. So boundedness at E = 0 needs only the sign of `E`.

**Claim C (no timeout certifies NOHIT).** For every horizon rule that is a constant or a
polynomial of degree below 3/2 in the data, there is a valid exact E = 0 start whose first
hit is later: the equal-mass collinear start at `-10 p^2, 0, 10 p^2` with speeds
`1/(2p), 0, -1/(2p)` hits at `t = 40 p^3/3`. Checked for `p = 1, 2, 10` in
[f3-verdict-semantics-cp](f3-verdict-semantics-cp.md). So "no hit found to the horizon,
therefore NOHIT" is unsound at E = 0.

**The corrected verdict.** At E = 0 a program is T-sound if it prints only: `CP`; `STAY = no`;
a HIT with a finite meeting witness; or an unconditional NOHIT *with a whole-future
certificate*. A bare NOHIT, an escape certificate alone, and an exact homothetic orbit are each
not by themselves a NOHIT certificate (an escape needs a pair floor; a homothetic orbit must be
a clearing one).

Claims A-C are the hand joins `conditional_report_is_sound` and
`no_bounded_orbit_at_zero_energy` in the program, plus the exact timeout witness.

## 4. r25. The Euler clearance law, and no rational non-collinear central configuration

**4a. The homothetic clearance law, and the collinear CC hypothesis discharged.**
[f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md) proves: if `a` is a central
configuration with centre 0, `r_ij(0) > d`, the start is `x_i(0) = a_i`, `v_i(0) = lambda a_i`,
`lambda > 0`, `E = 0`, then `x_i(t) = s(t)a_i` with `s(t) = (1 + (3/2)lambda t)^(2/3) >= 1`, so
`r_ij(t) >= r_ij(0) > d`: NOHIT, clearance, ALLPART, speeds → 0. Its one `sorry` is the
*hypothesis* `a_is_a_central_configuration`.

That hypothesis for a **collinear** `a` is discharged exactly by the program §1: the ratio
`rho = r_mid,right / r_left,mid` makes `a` central **iff** `Q(rho) = 0`, `Q` the Moulton quintic
(derived, not quoted: `the_quintic_is_the_cleared_gap`); on `Q(rho) = 0` the three
central-configuration equations hold with `kappa = A_p - A_b` and `kappa = U1/I > 0`
(`euler_data_is_a_central_configuration`, `kappa_is_positive_on_the_quintic`). The symmetric
family (equal end masses, `rho = 1`) has `Q(1) = 0` for every mass triple
(`the_symmetric_euler_family_is_central`); the explicit rational start masses `2, 1, 2` at
`-3, 0, 3`, velocities `-1, 0, 1` has `E = 0`, `lambda = 1/3`, `lambda^2 = 2 kappa = 1/9`
(`the_rational_symmetric_start`) and clears every `d < 3`.

**4b. There is no rational non-collinear central configuration.** The task asks for the Euler
law "including the non-homothetic rational central configurations". There are none.

**Theorem (no rational equilateral triangle).** No non-degenerate equilateral triangle in
`R^2` has all three vertices rational.

*Proof.* Let `A, B, C` have rational coordinates and form an equilateral triangle of side
`s > 0`. By the shoelace formula, the signed area is
`(1/2)[(x_B - x_A)(y_C - y_A) - (x_C - x_A)(y_B - y_A)]`, a polynomial with rational
coefficients in the rational coordinates, hence rational. So the area `A_area` is rational.
For an equilateral triangle `A_area = (sqrt(3)/4) s^2`. Also `s^2 = |B - A|^2` is a rational
number (rational coordinates), and `s > 0`, so `s^2 != 0`. Then
`sqrt(3) = 4 A_area / s^2` is a quotient of two rationals, hence rational — a contradiction,
since `sqrt(3)` is irrational. QED. (The shoelace formula is checked on a rational instance,
`a_rational_triangle_has_a_rational_doubled_area`; `sqrt(3)` irrational is a textbook fact,
named and not machine-checked.)

**Corollary.** For three bodies the central configurations are exactly the equilateral one
(Lagrange) and the collinear ones (Euler) — standard, cited not re-proved. A central
configuration that is Lagrange has an equilateral shape; a rational start has rational places;
by the Theorem its triangle is not equilateral unless it is degenerate (a collision, not a
valid start). So **the only central configurations with rational places are the collinear Euler
ones**, and their homothetic rational starts are exactly the family of 4a. In particular the
"non-homothetic rational central configuration" of the task does not exist, and r25 reduces to
the collinear Euler case, which is discharged.

*Remark.* This does not decide a **non-homothetic rational R0 start** (a rational point off the
homothetic family). That is the separate r38/O1 question (section 7).

## 5. r26. The spin floor: the `q > 0` branch is empty at E = 0

The earlier pass named the open piece as "a zero-energy spin floor for `q > 0`" (the sorry
`spin_floor_for_q_positive`). That is the wrong object at E = 0.

Jacobi split at E = 0, centre of mass at rest, pair `{1,2}` and leaver `3`:
`mu = m1 m2/M`, `mu3 = m3 M/(M + m3)`, `M = m1 + m2`, `h` the pair energy per unit reduced
mass, `V` the leaver speed about the pair centre, `Uc = -m3(m1/e1 + m2/e2)` the coupling:

    0 = E = mu h + mu3 V^2/2 + Uc,   Uc >= -m3 M/Lam  (e_i >= Lam).

**Claim D (the pair is bound).** With a leaver speed `V >= w` and pair-leaver distance
`Lam > 2 m3 M/(mu3 w^2)`:

    mu h <= -mu3 w^2/2 + m3 M/Lam < 0,   so h < 0.

*Proof.* `mu h = -mu3 V^2/2 - Uc <= -mu3 w^2/2 + m3 M/Lam`, using `V >= w` and `Uc >= -m3 M/Lam`;
the ceiling is negative exactly when `Lam > 2 m3 M/(mu3 w^2)`, and `mu > 0` gives `h < 0`. QED.
Checked (`the_escape_forces_a_pair_energy_ceiling`, `the_pair_ceiling_is_negative_beyond_the_threshold`,
`a_negative_ceiling_over_a_positive_is_negative`, composed in
`the_pair_energy_is_negative_at_zero_energy_escape`).

So at an E = 0 escape the never-near test's gate `q < 0` holds **automatically**, and the
`q > 0` branch never occurs at E = 0 (it is a branch of positive total energy). The named sorry
`spin_floor_for_q_positive` is therefore **empty at E = 0** and is retired; the honest open
floor is `c_inf > 0` for the bound pair (section 7). This is the same conclusion the sibling
[b4-x-integration-fix-f3-node](b4-x-integration-fix-f3-node.md) reaches by a read join; here it
is proved.

## 6. r26 (continued). The spin tail converges at E = 0; the angular-momentum split

**6a. The spin tail is finite (not log-divergent).** In the earlier pass the crude bound
`c' >= -r|f|` was said to diverge like `log T` "when the pair grows linearly (q > 0)". At E = 0
the pair is **bound** (Claim D), so its size is bounded, and the leaver recedes, so the tail
**converges**. Quantitatively: a bound pair with `h <= h_inf < 0` has size `r <= mu/(-h_inf)`
(its osculating apocentre), since `r'^2/2 = h + mu/r - c^2/(2r^2) <= h_inf + mu/r` forces
`mu/r >= -h_inf` at `r' = 0` (checked, `the_bound_pair_size_is_at_most_mu_over_abs_h`). With the
tidal spin rate `|c'| <= kappa r^2 / L^3`, `r <= r_max`, and `L >= L0 + v t` (`v > 0`):

    |c(t) - c(T)| <= kappa r_max^2 * integral_T^inf dt/(L0 + v t)^3
                  = kappa r_max^2 / (2 v (L0 + v T)^2).

The antiderivative is checked exactly (`the_spin_tail_has_the_closed_form`); the total
`k2/(2 v L0^2) = kappa r_max^2/(2 v L0^2)` is finite and positive
(`the_spin_tail_integral_is_finite_and_positive`). So `c_inf = lim c` **exists** with an
explicit bound; the crude mechanism is not the obstruction.

**6b. The angular-momentum split (the obstruction).** The pair spin `c` is not a function of the
conserved quantities. Total angular momentum about the system centre splits exactly:

**Theorem (split).** With the centre of mass at rest, `L_tot = c + mu_R (R x R')`, where
`c = mu_ab (rho x rho')` is the pair spin about the pair centre, `mu_ab = m1 m2/M`,
`mu_R = m3 M/(M + m3)`, `R` the leaver position relative to the pair centre, `R'` its velocity.
Checked symbolically under the four centre-of-mass conditions
(`the_angular_momentum_splits`) and on an exact rational instance
(`the_split_holds_on_an_exact_instance`: masses 1,1,1; `L_tot = 2`, `c = 1/2`, `mu_R R x R' = 3/2`).

*Proof.* Write `x_i = X + r_i` (pair, `sum m_i r_i = 0`), `v_i = X' + u_i`, `R = x3 - X`. Then
`sum_{pair} m_i x_i x v_i = M X x X' + c` and `m3 x3 x v3 = m3 X x X' + m3(X x R' + R x X' + R x R')`.
Centre of mass at rest gives `X = -m3 R/M_tot`, `X' = -m3 R'/M_tot`, with total mass
`M_tot = M + m3`. Substituting, the `X x X'`, `X x R'`, `R x X'` terms combine to
`(m3 - m3^2/M_tot) R x R' = mu_R R x R'`, leaving `L_tot = c + mu_R (R x R')`. QED.

**Corollary (the obstruction).** `c_inf = L_tot - mu_R b_inf`, where `b_inf = lim (R x R')` is
the leaver's asymptotic angular momentum about the pair centre — the impact parameter times the
speed. So `c_inf > 0` is a **scattering datum**: it is not determined by `(E, L_tot, masses, d)`
(the impact parameter is free), nor by the finite-time state (it is a limit). In particular the
split does not constrain `c_inf` when `L_tot = 0`: `b_inf` is free, so a start with `L_tot = 0`
is consistent with any `c_inf = -mu_R b_inf`. Checked (`c_inf_is_the_total_minus_the_leaver`).
This is the precise obstruction: the surviving spin floor is a scattering/limit condition, so
the whole E = 0 clearance verdict on the ESC branch is one comparison against a limit.

## 7. r24. The residual, and its precise obstruction

**7a. The ESC branch clearance criterion.** Combining Claim D, 6a and the gate-free inequality
(section 3 under `q = h_inf < 0`): if the bound pair has a uniform spin floor `c >= p` on its
whole future with

    p^2 > 2 h_inf d^2 + 2 g d,   g = G(m1 + m2),

then the pair clears `d`. Checked (`a_spin_floor_above_the_threshold_clears_d`). This is a
**sufficient** condition; the matching necessary condition is the Kepler pericentre comparison
`q_peri = c_inf^2/(mu(1 + e_inf)) > d` (the pericentre formula is textbook, the step that the
pair reaches its osculating pericentre is a hand join). Since `c_inf = L_tot - mu_R b_inf`, the
criterion is a comparison against a scattering datum. So an escape certificate plus this single
comparison is a NOHIT certificate; without the comparison, an escape certificate is not one.

**7b. The R0 residual.** For an R0 start (no positive-speed escape), by Claim A the repository
gives `CP`, and by
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
Theorem P/R the whole verdict is the comparison `m(x)` vs `d` (with `m(x)` attained on the
parabolic set). So:

> **`f3_clearance_of_parabolic_orbits` (open).** For every exact rational E = 0 start with not
> ESC, decide `m(x) > d`.

This is exactly two known-open questions: **(r38/O1)** decide `m(x) > 0`, i.e. rational
parabolic membership (is there a rational point on a stable manifold `W^s(N) \ N`?), and
**(r37)** the boundary tie `m(x) = d`. It is not a finite search: `m(x)` is a limit infimum
whose value is a limit of the motion, and by [f3-cp-structure](f3-cp-structure.md) the CP set
is a countable union of codimension-1 pieces, hence null and nowhere dense. No **open-set**
certificate exists at a CP start
([f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md),
[r2-g7-f3-U2-unstable-branch-near-binary](r2-g7-f3-U2-unstable-branch-near-binary.md) Corollary D),
and the speed test has margin 0 there. Only a **closed** certificate (an exact equation) could
do it, and for a non-homothetic point that means membership in a curve with no known algebraic
description. So R0 is the E = 0 analogue of the c3/c5 cores; it depends on no subtree of H.

**7c. The collinear slice is complete up to thin-set membership.** In the collinear slice the
proved dichotomy ([r2-g7-f3-U2-unstable-branch-near-binary](r2-g7-f3-U2-unstable-branch-near-binary.md)
Theorems A and B; equivalently Lemma BP of
[r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md)) says: at E = 0 a
collinear start is either in `W^s(e*)` (shape → Euler; NOHIT, clearance) or ends in a binary
collision (HIT). So on the collinear slice the only undecided input is membership in the single
1-D stable curve `W^s(e*)` — the thin-set question. There is no third fate. This is the
sharpest known statement of the collinear residual; it is not new here (it is the sibling's
theorem) and is quoted, not re-proved.

## 8. The open steps, named

Four `sorry`s in the program (exact `--sorries` output in section 10):

1. **`f3_clearance_of_parabolic_orbits`** (r24). Deciding `m(x) > d` for every rational R0
   start; equivalent to r38/O1 + r37 (section 7b). Open new mathematics.
2. **`c_inf_positive_at_zero_energy_escape`** (r26, corrected). The surviving spin floor
   `p^2 > 2 h_inf d^2 + 2 g d` at an E = 0 escape (section 7a). By section 6b it is a
   scattering datum; open. (The old `spin_floor_for_q_positive` is retired: the `q > 0` branch
   is empty at E = 0, section 5.)
3. **`conditional_report_is_sound`** (r28). The read join that the report carries F-b's
   hypotheses, including not ESC.
4. **`no_bounded_orbit_at_zero_energy`** (r28). The read join of F-a with the HIT/NOHIT case
   split.

## 9. Joins made by reading (no program checks them)

- The three axes add up (the CC and clearance checks are per axis).
- The scaling step `x_i = s a_i` resolves Newton's equations when `s'' = -kappa/s^2`, and the
  true motion is that one by Picard-Lindelof ([f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md)
  steps 1, 4); the closed form `s^(3/2) = 1 + (3/2) lambda t` lives for all `t >= 0`.
- The Jacobi energy split `E = mu h + mu3 V^2/2 + Uc` and `Uc >= -m3 M/Lam` (section 5; from
  [r2-g7-f3-gate-holds-at-E0-escape](r2-g7-f3-gate-holds-at-E0-escape.md) J1, J2).
- The tidal spin rate `|c'| <= r |f|` and the tidal bound `|f| <= kappa r/L^3`
  ([f3-pair-tail-integrals](f3-pair-tail-integrals.md) J1, J2).
- The polar split `|x'|^2 = r'^2 + c^2/r^2` and the intermediate-value step
  ([f3-never-near-without-negative-pair-energy](f3-never-near-without-negative-pair-energy.md) J1, J2).
- That the report's hypotheses are F-a/F-b/F-c's hypotheses, and STAY = all-time bounded
  ([f3-verdict-semantics-cp](f3-verdict-semantics-cp.md) J2, J4).
- `sqrt(3)` is irrational (section 4b).
- The asymptotic-Kepler step turning `c_inf` into a limiting pericentre (section 7a); the
  bound-pair size bound is checked, the Kepler pericentre formula is textbook.

## 10. Checks run (today, in `worktrees/leaf-b-leaves`)

`uv run totum <file>` and `uv run totum --sorries <file>`:

- `b4-x-integration-f3-node.totum.py` — **31 theorems; resting 4 on `sorry`, 17 on assumptions**.
  Prints: `Euler CC discharged; q>0 floor empty at E=0; spin tail converges; angular momentum
  splits; clearance criterion checked; three open steps named as sorries` (the print names three
  but there are four sorries: the two read joins plus the two open). `--sorries` lists exactly
  `conditional_report_is_sound`, `no_bounded_orbit_at_zero_energy`,
  `c_inf_positive_at_zero_energy_escape`, `f3_clearance_of_parabolic_orbits`.
- `--evidence`: the pure-arithmetic theorems rest on nothing but their own numbers
  (`the_quintic_is_the_cleared_gap`, the two Euler identities, `the_symmetric_euler_family_is_central`,
  `the_rational_symmetric_start`, `a_rational_triangle_has_a_rational_doubled_area`,
  `the_spin_tail_has_the_closed_form`, `the_spin_tail_integral_is_finite_and_positive`,
  `the_split_holds_on_an_exact_instance`, the two gate-free inequality steps). The 17 "resting
  on assumptions" are `given`-conditional implications, met by the actual data — not gaps.
- `uv run ruff check` and `uv run ruff format --check` on the program: pass.

Not run here (belongs to the final judge): `ruff` over the tree, `pytest`, and `--sorries` on
`general_theorem.totum.py`. Only the two owned files were written; no other leaf, totum file,
or H file was touched.

## 11. Residual map

| ID | Part | State after this file |
| --- | --- | --- |
| r24 | F3 clearance | reduced: timeout-is-not-clearance proved; residual = `m(x) > d` = r38/O1 + r37, open |
| r25 | Euler clearance | proved-conditional: collinear CC discharged exactly; **no rational non-collinear CC** (section 4b); homothetic clearance exact |
| r26 | spin floor | **resolved for `q > 0`** (empty at E = 0, proved); the corrected floor `c_inf > 0` is a scattering datum (split, proved) and stays open |
| r27 | U1 / U2 near Euler | U1 essentially proved (saddle, `W^s` nowhere dense; conditional H1/H3/cp Part B); U2 proved in the collinear slice, planar `L = 0` reduced to P1/P2 plus U2c (sibling leaves) |
| r28 | F3 verdict | proved-conditional: `not ESC` restored; Claims A-C |

## 12. Status of node F3

**Reduced, not closed.** Proved and joined: the verdict layer with the not-ESC fix (Claims A-C);
the collinear Euler clearance with `a_is_a_central_configuration` discharged exactly, and the
absence of rational non-collinear central configurations; the `q > 0` floor is empty at E = 0;
the spin tail converges with an explicit bound; the angular-momentum split `L_tot = c + mu_R R x R'`,
so the surviving floor `c_inf > 0` is a scattering datum; the ESC clearance criterion; the
gate-free clearance inequality. Open, blocking a closure: `f3_clearance_of_parabolic_orbits`
on R0 (= r38/O1 + r37), the corrected floor `c_inf > 0`, and (in the sibling leaves) U2 in the
planar `L = 0` case. Strict closure is not claimed: there is no second-agent sound check, and
named open statements remain. F3 depends on no subtree of H; its clearance is the E = 0 analogue
of the c3/c5 cores.
