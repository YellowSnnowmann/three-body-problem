# b4-x-integration-fix-f3-node (revised): node F3, corrected

Node **F3** of [LEAF_B.md](../../LEAF_B.md) (zero-energy classification and clearance). Covers the
x-integration residuals **r24 to r28**: F3 clearance; the Euler clearance law; the spin floor;
U1/U2 near Euler; and the F3 verdict.

Program: [`b4-x-integration-fix-f3-node.chem.py`](b4-x-integration-fix-f3-node.chem.py) (44 theorems,
9 named sorries, chemlean passes; `--sorries` lists the 9 below).

This revision **supersedes** the earlier leaf of the same name. It keeps its negative layer (a
timeout is not clearance) and its reads, and makes four corrections:

1. **U2c is REFUTED, not open.** The earlier leaf carried "small total angular momentum gives a
   small pair spin" as an open step. It is **false** (the fleet's
   [b4-f-foundations-e0-gate-and-u2](b4-f-foundations-e0-gate-and-u2.md), section B.4): the pair and
   the leaver can carry opposite spins. Corrected here.
2. **The Euler clearance law no longer rests on an IVT `sorry`.** The earlier leaf spliced the Euler
   central-configuration existence through a textbook intermediate-value `sorry`. The fleet's
   [b4-f-foundations-euler-cc-and-homothetic-clearance](b4-f-foundations-euler-cc-and-homothetic-clearance.md)
   replaced it by chemlean's own `happens` crossing (no `sorry`), so that step is now a **read**
   no-`sorry` result (item 9 below).
3. **The residual-verdict theorem (Theorem R) is stated with the correct case split.** The fleet's
   proof of Theorem R splits on `noCOLL` / collision and, inside `noCOLL`, invokes F-b — but F-b's
   hypothesis is the stronger **NOHIT(d)** ("no gap within `d`"), which `noCOLL` does not give
   (a bound pair with periapse in `(0, d)` is `noCOLL` but not `NOHIT(d)`). The proof is repaired
   below by splitting on `NOHIT(d)` (= `CLEAR(d)`) instead. The theorem itself is true.
4. **The E = 0 escape branch has an EXACT clearance criterion** (`c_inf^2` versus
   `Theta(d) = 2 g d + 2 h_inf d^2`), sharper than the earlier "sign gate". Adopted here.

The node is still **reduced, not closed**: the residual verdict `m(x) > d` is open. That open core
is pinned to two named open problems (r38/O1 and r37) in the open core below.

## Status

**reduced.** `strict_closed = false`. There is an open reduction (the core) and read joins. Proved
here: the verdict layer carrying `not ESC`; `STAY` false at `E = 0`; a timeout is not clearance; the
residual verdict is the gap comparison `m(x)` vs `d` (Theorem R, corrected); the `q > 0` spin floor
is **empty** at `E = 0` (so the task's phrase is vacuous — the honest floor is `c_inf > 0`); the
gate-free `never-near` inequality; **U2c refuted**; U1 in the collinear slice; the exact criterion
`Theta(d)`; the Euler clearance law (read no-`sorry`). Open: deciding `m(x) > d` (= r38/O1 + r37),
the limiting spin `c_inf > 0`, planar U1 (a quoted theorem), U2b.

## The node's obligations (r24 to r28)

| ID | Part | State here |
| --- | --- | --- |
| r24 | timeout / clearance semantics | negative half **proved** (Claim 3); positive half **open** (the core below) |
| r25 | Euler clearance law | **proved-conditional**, read no-`sorry` splice (Claim 9) |
| r26 | zero-energy spin floor, `q > 0` | `q > 0` **empty** at `E = 0` (Claim 5); open floor `c_inf > 0` |
| r27 | U1 / U2 near Euler | U1 collinear **proved**; **U2c refuted** (Claim 8); U1 planar, U2b **open** |
| r28 | F3 verdict, `not ESC` | **proved** (Claims 1, 3, 4) |

## Words

Fix an exact valid start `x`: masses `m_i > 0`, `G = 1`, rational places and speeds, centre of mass
at rest, `E = 0`. Let `r_ij` be the pair gaps, and `m(x) = inf_{t>=0} min_{ij} r_ij(t)`.

- **HIT(d)**: some gap is at most `d` at a finite time (the repository's convention, "two bodies
  within `d`", `general_theorem.chem.py` top). **CLEAR(d)** is its negation: every gap `> d` at
  every finite time. **NOHIT(d)** = CLEAR(d). A collision is `d = 0`.
- **noCOLL**: every gap stays `> 0` for all time. (Stronger than existence; note `noCOLL` is
  **weaker** than NOHIT(d).)
- **ESC**: NOHIT and one body leaves with a positive limit speed ("speed to spare").
- **ALLPART** (= **CP**): NOHIT and every gap tends to infinity.
- **STAY**: the motion exists for all time and every gap stays below a fixed size.

The repository facts, all `.chem.py` theorems with **no `sorry`** ([fact_what_is_left.chem.py](../fact_what_is_left.chem.py),
read):

- **F-a** `at_zero_energy_the_size_grows_for_ever`: `E = 0` and NOHIT give SIZE (unbounded).
- **F-b** `what_is_left_at_zero_energy`: `E = 0`, **NOHIT** and **not ESC** give ALLPART.
- **F-c** `at_zero_energy_all_speeds_shrink_with_the_distances` (with F-b, the composite
  `at_zero_energy_all_three_part_and_the_speeds_tend_to_0`): the speeds from the centre tend to `0`.

**The `not ESC` fix (r28).** The docstring of F-c reads "`E = 0`: all three part" and **omits** "no
hit, no one leaves with speed to spare". F-b states both, and both are needed. ESC at `E = 0` is not
excluded by F-a to F-c. The only correct report is

> **CP(x):** if NOHIT and not ESC, then ALLPART and every limiting speed is `0`.

**Claim 1.** `CP(x)` is true for every exact `E = 0` start.

Proof. It is F-b, then F-c. F-b gives ALLPART under the antecedent; F-c adds the speeds. QED. (Read
join **J1**: that the report carries F-b's hypotheses, including `not ESC`, is read, not checked;
the program's `conditional_report_is_sound` is the matching `sorry`.) Two consequences: `CP` is true
whatever a program did (a timeout or a found hit cannot falsify an implication whose antecedent then
fails), and `CP` is **not** a claim that `x` does not hit. This is the whole content of the fix.

**Claim 2.** At `E = 0`, `STAY` is false for every exact valid start.

Proof. Case HIT: no all-time solution, so not `STAY`. Case noCOLL: F-a gives SIZE, so not bounded,
so not `STAY`. QED. (Read join **J2**; `no_bounded_orbit_at_zero_energy`.) The sign of `E` alone
settles the boundedness question at `E = 0`; no NOHIT certificate is needed, because the two cases
agree.

## A timeout is not clearance (Claim 3, r24 negative)

Equal masses `1, 1, 1`, `G = 1`, on a line at `-a, 0, a` with speeds `+v, 0, -v`, `v^2 = 5/(2a)`.
The program checks, exactly:

- **Energy zero.** At `a = 10`, `v = 1/2`: `T = 1/4` and `U = 1/4`, so `E = 0`
  (`timeout_witness_is_at_zero_energy`).
- **Parabolic law.** `v^2 = 5/(2a)` at `a = 10` is `1/4` (`timeout_witness_speed_matches_the_parabolic_law`).
- **Hit time.** `(3T/2)^2 (5/2) = a^3` holds at `T = 40/3`
  (`timeout_witness_hits_at_forty_thirds`); the three bodies meet at the origin at `40/3`, not before.
- **Scaling.** `x -> mu^2 x`, `v -> v/mu`, `t -> mu^3 t` keeps `E = 0` and rationality, and the hit
  time is `(40/3) mu^3` (`scaled_witness_stays_at_zero_energy`, `scaled_witness_hit_time_is_cubic`).
- **Unbounded.** `(40/3) mu^3` grows in `mu` (`the_scaling_family_hit_time_grows_with_the_scale`).
  (Read join **J3**: the homothetic ansatz `x_i = s_i a(t)` and the scaling law are standard;
  [f3-verdict-semantics-cp](f3-verdict-semantics-cp.md) section 4.)

**Claim 3.** For every finite horizon `H` there is an exact rational `E = 0` start whose first hit is
after `H`. So "no hit found to the horizon" never certifies NOHIT at `E = 0`.

Proof. Take `mu` a rational with `(40/3) mu^3 > H`; the scaled witness has `E = 0` and first hit
`(40/3) mu^3`. QED (one Archimedean step). This is the negative half of the named sorry; the positive
half (a certificate for every start) is the open core below.

## The residual verdict is the gap comparison (Claim 4, the corrected Theorem R)

**Claim 4 (Theorem R, corrected).** For every exact `E = 0` start `x` with **not ESC**, and every
`d > 0`: `CLEAR(d)` **iff** `m(x) > d`.

Proof.

- (⇐) If `m(x) > d`, then at every finite time every gap is `>= m(x) > d`, so `CLEAR(d)` holds. (In
  particular no gap ever reaches `0`, so `x` does not collide.) Machine-checked pointwise:
  `a_gap_above_the_minimum_clears_the_distance`.
- (⇒) Suppose `CLEAR(d)`. Then `NOHIT(d)` holds, so F-b applies (with `E = 0` and not ESC) and gives
  ALLPART: `x` is completely parabolic. By **Theorem P** (the parabolic minimum gap `m(x)` is
  attained, a hand-analytic step, `the_parabolic_minimum_gap_is_attained`), `m(x)` is attained at a
  finite time `t*` by a gap equal to `m(x)`. Since every gap is `> d` (CLEAR) and this gap equals
  `m(x)`, we get `m(x) > d`. Machine-checked pointwise: `the_attaining_time_gives_a_finite_hit`.

Both directions hold; the case split covers every start. QED. (Read join **J4**: that F-b's
hypothesis is `NOHIT(d)`. `clearance_on_the_residual_branch_is_the_gap_comparison`.)

**The correction.** The fleet's proof of Theorem R
([b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md),
Theorem R) splits on `noCOLL` / collision and inside `noCOLL` invokes F-b directly. But F-b needs
`NOHIT(d)` (no gap within `d`), which `noCOLL` does **not** imply: a bound pair with a periapse in
`(0, d)` is `noCOLL` but not `NOHIT(d)`, so F-b gives nothing there. That sub-case is still decided
correctly — if a gap is within `d` then `CLEAR(d)` fails and `m(x) <= d`, so both sides of the iff
are false — but the fleet's proof does not say so. Splitting on `NOHIT(d)` (= `CLEAR(d)`) repairs it:
the F-b invocation is legal exactly when `CLEAR(d)` is assumed. The theorem is unchanged.

So on the residual branch the verdict is a **single comparison**: `CLEAR(d)` iff `m(x) > d`. If
`CLEAR(d)` fails, the failing gap is within `d` at a finite time (a finite HIT witness).

## The `q > 0` spin floor is empty; the exact criterion (Claims 5, 6; r26)

Jacobi split (`0 = E = mu h + mu3 V^2/2 + U`, `mu = m_1 m_2/M`, `mu3 = m_3 M/(M+m_3)`, `h` the pair
energy per reduced mass, `V` the leaver's speed, `U` the leaver-pair potential):

**Claim 5 (the ceiling and the gate).** At `E = 0`, if the leaver has speed `V >= w > 0` and its
distance to the pair's centre is at least `Lam`, then `mu h <= -mu3 w^2/2 + m3 M/Lam`. With
`Lam > 2 m3 M/(mu3 w^2)` this ceiling is **strictly negative**, so the pair-energy bound `q` satisfies
`q < 0`. Machine-checked: `the_energy_split_gives_a_ceiling`, `the_ceiling_is_negative_beyond_the_threshold`,
`zero_energy_escape_forces_a_negative_pair_energy_bound`. (Read join **J5**: the split and
`U >= -m3 M/Lam`.)

**Consequence.** A bound pair at `E = 0` with a leaver of speed to spare has **negative** pair energy
(the ceiling is strictly negative). So `q > 0` **cannot occur** at `E = 0` on this branch. The task's
"zero-energy spin floor for `q > 0`" is therefore **empty**: it is a branch of positive total energy,
where `h_inf > 0` is possible ([f3-never-near-without-negative-pair-energy](f3-never-near-without-negative-pair-energy.md),
S-a/S-b, and [r2-g7-f3-gate-holds-at-E0-escape](r2-g7-f3-gate-holds-at-E0-escape.md) section 5, read).
The honest open floor is `c_inf > 0` (Claim 7).

**Claim 6 (the gate-free inequality).** Let `p > 0`, `q` any real, `p^2 > 2 q d^2 + 2 g d`, and on
`[t0, T)` let `r > 0`, `c >= p`, `h <= q` with `r(t0) > d`. Then `r > d` on all of `[t0, T)`.

Proof. Suppose `r(t1) <= d`; by continuity there is `t*` with `r(t*) = d`. At `t*`, the polar split
`2 h d^2 = d^2 r'^2 + c^2 - 2 g d >= p^2 - 2 g d`, against `h <= q`, gives `p^2 <= 2 q d^2 + 2 g d`,
contradicting the test. QED. Program: `at_distance_d_the_inequality_would_fail`,
`the_test_says_the_opposite`. **No sign of `q` is used.** For `q < 0` the test collapses to the
cheaper `p^2 > g^2/(-2q)` for every `d` at once, from `(g + 2 q d)^2 >= 0`
(`a_negative_ceiling_makes_the_distance_test_cheap`). (Read join **J6**: the polar split and the
continuity of `r`.)

**Claim 7 (the exact criterion).** On the `E = 0` escape branch the limiting spin decides. With
`h_inf < 0`, `c_inf = lim c`, and `Theta(d) = 2 g d + 2 h_inf d^2`:

    the pair clears d   <=>   c_inf^2 > Theta(d),

`Theta(d)` being both a sufficient and a sharp necessary threshold. Program:
`a_pericentre_above_d_forces_the_sharp_spin_bound` (at a radial minimum `c^2 = 2 r(g + h r)`;
monotonicity in `r` up to the semi-major axis gives `c_inf^2 >= Theta(d)`), `the_threshold_is_below_twice_g_d`,
`sharp_gate_example`. Read from [b4-f-foundations-e0-gate-and-u2](b4-f-foundations-e0-gate-and-u2.md)
section A.5 (its J-asym, J-kepler-limit). The **input** not derived is the number `c_inf` for the
orbit at hand; `c_inf = 0` is not excluded (that is `zero_energy_spin_floor_c_inf_positive`, open). In
the **collinear** slice the pair spin is `0` exactly, so the criterion reads `0 > Theta(d) >= 0`,
impossible: a collinear `E = 0` bound pair never clears (`a_collinear_escape_never_clears_by_the_exact_criterion`),
consistent with the collinear bound-pair lemma (BP) of
[r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md).

## U2c is refuted, U1 collinear proved, U2b and planar U1 open (Claim 8, r27)

**U2c (refuted).** The implication "small total angular momentum `L_tot` gives a small pair spin
`c_0`" is **false**. In the plane `L_tot = mu_r c_0 + mu_k c_k` (scalars). Masses `1,1,1`:
`mu_r = 1/2`, `mu_k = 2/3`; `c_0 = 4`, `c_k = -3` give `L_tot = 2 - 2 = 0` with `c_0 = 4` large.
Machine-checked: `u2c_small_total_angular_momentum_does_not_give_a_small_pair_spin`. So the transfer
hypothesis is small **pair spin**. (This corrects the earlier leaf, which listed U2c as open; the
refutation is the fleet's, [b4-f-foundations-e0-gate-and-u2](b4-f-foundations-e0-gate-and-u2.md)
section B.4, read.)

**U1 collinear (proved).** In the collinear McGehee chart (`v = r^(1/2) r'`, `w = r^(3/2) theta'`) the
`E = 0` relation gives `v' = w^2/2 >= 0`, so `v` never falls and the Euler point is a hyperbolic
saddle (linearisation `x^2 + a x - k`, `a = v*/2 > 0`, `k = U~''(theta*) > 0`). Program:
`the_blowup_speed_never_falls`, `the_collinear_block_polynomial_rises_on_the_positive_axis`,
`the_collinear_block_polynomial_is_negative_at_zero`, `the_positive_root_is_simple`. Hence the no-hit
collinear `E = 0` starts lie in the single immersed stable curve of codimension 1. (Read join **J7**:
the chart and the linearisation.) This closes the **collinear** U1; the full no-open-clearance result
(that no neighbourhood of the Euler CP state certifies clearance) follows by the collinear dichotomy,
proved in [b4-f-foundations-e0-gate-and-u2](b4-f-foundations-e0-gate-and-u2.md) Corollary D (read).

**Open.** U1 **planar** / spatial needs the normally hyperbolic stable-manifold theorem (Fenichel;
Hirsch-Pugh-Shub), **quoted, not read** (`planar_euler_stable_set_has_empty_interior`). **U2b** (the
departure from the Euler neighbourhood to a bound pair with a far leaver and small pair spin) is open
(`u2b_reaches_a_bound_pair`); the collinear half is the dichotomy above, the planar half is the
lambda-lemma exit P2 of [b4-f-foundations-e0-gate-and-u2](b4-f-foundations-e0-gate-and-u2.md)
section C.6, open.

## The Euler clearance law (Claim 9, r25)

**Claim 9.** Let `a_1, a_2, a_3` be a central configuration with centre `0`, `kappa > 0`,
`r_ij > 0`; let `x_i(0) = a_i`, `v_i(0) = lambda a_i`, `lambda > 0`, `E = 0`. Then
`kappa = U_1/I`, `lambda^2 = 2 kappa`, and `x_i(t) = s(t) a_i` with `s(t)^(3/2) = 1 + (3/2) lambda t`,
`s' > 0`, `s >= 1`; every gap `r_ij(t) = s(t) r_ij(0) >= r_ij(0)`, so the start clears `d` iff
`min_{ij} r_ij(0) > d`, all three part, and every speed tends to `0`.

Proof. Dot the CC equation with `m_i a_i` and sum: the pair identity gives `-U_1 = -kappa I`, so
`kappa = U_1/I`. The scaling `x_i = s a_i` solves Newton iff `s'' = -kappa/s^2`; the radial energy
`w^2/2 - kappa/s` and the push `s w^2` are kept at `0` from `E = 0`, so `w > 0` never vanishes and
`s` rises; the closed form follows from `(s^(3/2))' = (3/2) lambda`. QED. Program:
`the_radial_energy_is_kept`, `the_radial_push_changes_as_w_over_s_times_its_gap`,
`the_radial_motion_at_zero_energy_never_turns_and_never_falls_in`, `s_cubed_goes_up_at_a_fixed_rate`,
`so_s_passes_every_length_in_time`, `so_the_speed_tends_to_0`, and the clearance criterion
`a_growing_gap_is_at_least_the_starting_gap`, `a_growing_gap_stays_clear_if_it_starts_clear`.

**The `a_is_a_central_configuration` sorry, discharged for Euler (read no-`sorry`).** The Euler
collinear configuration exists for every mass triple: the central-configuration equation clears to
the Moulton quintic `Q(rho) = 0`, whose `Q(1,rho)/rho^3` is strictly increasing, so there is exactly
one positive root — and the root's existence is chemlean's own `happens` crossing, **not** a declared
`IVT` `sorry`. This is [b4-f-foundations-euler-cc-and-homothetic-clearance](b4-f-foundations-euler-cc-and-homothetic-clearance.md)
(read; its `--sorries` is empty). So `a_is_a_central_configuration` is discharged for the Euler data
(the program's `euler_cc_exists_and_is_exact` is this read join). The **exact instance** is checked
here: equal masses, shape `(-1, 0, 1)`, `kappa = 5/4`, `lambda^2 = 5/2`; gaps `1, 1, 2`.

**Boundary.** A homographic parabolic orbit that **turns** (nonzero angular momentum) is not of this
form; and a non-`homothetic` rational central configuration at `E = 0` is collinear
([f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md), read), so the live exact stratum is the
collinear Euler one, which is this claim.

## The open core (r24 positive): `m(x) > d`

By Claim 4 the residual class R0 (exact rational `E = 0` start, no ESC certificate, not a decided
homothetic orbit) has the verdict **`m(x) > d`**, and nothing else to decide.

> **`f3_clearance_of_parabolic_orbits` (corrected).** Decide `m(x) > d` for every exact rational
> `E = 0` start in R0.

**This is open, and it is exactly two named open questions** (read from
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
section 8):

- **r38/O1.** Decide `m(x) > 0`: is there a rational `E = 0` start on a stable manifold `W^s(N) \ N`
  (`f3-cp-structure` section 6, [CORE-c3-p2](CORE-c3-p2.md))? The CP set is a countable union of
  codimension-1 or -2 immersed submanifolds, hence Lebesgue-null; rationals are countable and dense;
  a rational point of `W^s(N) \ N` is neither found nor excluded.
- **r37.** Decide `m(x)` vs `d` given `m(x) > 0` (the tie `m(x) = d`, a codimension-one arithmetic
  condition; in the homothetic case a rational-square condition, otherwise a transcendental condition
  on the limiting periapse).

Conversely, `m(x) > 0` together with an exact gap comparison would decide the residual. So the
residual is **equivalent** to `(r38/O1 decidable)` and `(r37 decidable)`, not to an easier nearby
statement. `what_is_left_is_open` does **not** cover it: that parent asks about the three kinds
**below `E = 0`** and says nothing about the `m(x)`-comparison at `E = 0`.

**Interface for node T1.** Carry **HYP-F3**: on R0 the program returns `CP(x)` and `UNKNOWN` for
clearance, and never returns NOHIT without a whole-future certificate (`m(x) > d`). With HYP-F3, T1
holds at `E = 0`. (Program: `effective_clearance_on_the_residual_branch`.)

## Residual map

| ID | Part | State after this file |
| --- | --- | --- |
| r24 | timeout / clearance semantics | **proved** (negative, Claim 3); positive = the open core below |
| r25 | Euler clearance law | **proved-conditional** on read joins; no `sorry` (Claim 9) |
| r26 | zero-energy spin floor, `q > 0` | `q > 0` **empty** at `E = 0` (Claim 5); open floor `c_inf > 0` |
| r27 | U1 / U2 near Euler | U1 collinear **proved**; **U2c refuted**; U1 planar, U2b **open** |
| r28 | F3 verdict, `not ESC` | **proved** (Claims 1, 3, 4) |

F3 is **reduced**, not closed; no rational R0 start is decided either way.

## Sources, with read status

**Read in this session (repo).** `LEAF_B.md` (F3, T1); `CONTINUE.md`;
[README.md](README.md); [ROUND2.md](ROUND2.md) (the g7-f3 table); [B-NONH-AUDIT.md](B-NONH-AUDIT.md)
section 1; [fact_what_is_left.chem.py](../fact_what_is_left.chem.py) (F-a, F-b, F-c and their
docstrings); [f3-verdict-semantics-cp](f3-verdict-semantics-cp.md);
[f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md);
[f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md);
[f3-never-near-without-negative-pair-energy](f3-never-near-without-negative-pair-energy.md);
[r2-g7-f3-gate-holds-at-E0-escape](r2-g7-f3-gate-holds-at-E0-escape.md);
[r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md);
[r2-g7-f3-U1-stable-set-nowhere-dense](r2-g7-f3-U1-stable-set-nowhere-dense.md);
[r2-g7-f3-U2-small-spin-tidal-transfer](r2-g7-f3-U2-small-spin-tidal-transfer.md);
and the fleet siblings
[b4-f-foundations-euler-cc-and-homothetic-clearance](b4-f-foundations-euler-cc-and-homothetic-clearance.md)
(no `sorry`), [b4-f-foundations-euler-clearance-and-u1](b4-f-foundations-euler-clearance-and-u1.md),
[b4-f-foundations-e0-gate-and-u2](b4-f-foundations-e0-gate-and-u2.md),
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md).

**Read only through the leaves that quote them (not opened).** `fact_zero_one_leaves.chem.py`,
`fact_zero_all_part.chem.py`, `fact_zero_push.chem.py`; `for_ever_parting.chem.py` (the test table);
`general_theorem.chem.py` (top, the parent `sorry`); [f3-cp-structure](f3-cp-structure.md),
[f3-pair-tail-integrals](f3-pair-tail-integrals.md),
[f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md), [CORE-c3-p2](CORE-c3-p2.md),
[CORE-c5-s2tail](CORE-c5-s2tail.md).

**Quoted, NOT read (external).** Marchal and Saari 1976 and Chazy 1922 (named in
`fact_what_is_left`; nothing here rests on them); Fenichel 1971 and Hirsch-Pugh-Shub (the normally
hyperbolic stable-manifold theorem — the gap in planar U1); McGehee 1974; Moulton 1910 (the collinear
quintic is re-derived by the sibling, so nothing rests on it); Wintner and Moeckel (homographic
solutions); Danby (the Kepler pericentre). No float is used; every printed number is exact.

## Joins made by reading (no program checks them)

- **J1.** The report carries F-b's hypotheses, including `not ESC` (Claim 1).
- **J2.** The HIT / noCOLL case split of Claim 2.
- **J3.** The homothetic ansatz and the scaling law (Claim 3, Claim 9).
- **J4.** F-b's hypothesis is `NOHIT(d)` (not `noCOLL`); used in Claim 4 and Theorem R's repair.
- **J5.** The Jacobi split and `U >= -m3 M/Lam` (Claim 5).
- **J6.** The polar split `|x'|^2 = r'^2 + c^2/r^2` and the continuity of `r` (Claim 6).
- **J7.** The collinear McGehee chart and its linearisation (U1 collinear).
- **J8.** Theorem P's attainment and its use in Claim 4 (`the_parabolic_minimum_gap_is_attained`).
- **J9.** The Euler existence (the `happens` crossing) and the sharp criterion `Theta(d)`, read from
  the fleet siblings, not re-derived here.

## Program results (exact)

    $ uv run chemlean three_bodies/leaves/b4-x-integration-fix-f3-node.chem.py
    -> prints the @main line, then: not finished (44 theorems; resting 9 on sorry, 18 on assumptions)
    $ uv run chemlean --sorries ...   -> lists exactly the 9 steps:
      conditional_report_is_sound, no_bounded_orbit_at_zero_energy, euler_cc_exists_and_is_exact,
      the_parabolic_minimum_gap_is_attained, clearance_on_the_residual_branch_is_the_gap_comparison,
      effective_clearance_on_the_residual_branch, zero_energy_spin_floor_c_inf_positive,
      planar_euler_stable_set_has_empty_interior, u2b_reaches_a_bound_pair
    $ uv run chemlean --evidence ...  -> the pure-arithmetic theorems rest on nothing but their own
      numbers (the three Euler pulls, the Euler constants, the two radial identities, the two
      clearance-criterion steps, the timeout-witness and scaling checks, the exact-criterion example,
      the U2c refutation, the three collinear U1 sign checks, the collinear-no-clearance check). The
      18 "resting on assumptions" are the `given`-conditional implications, met by the actual data.
    $ uv run ruff check ...   -> All checks passed!
    $ uv run ruff format --check ... -> 1 file already formatted

Not run here (left to the final judge): `pytest`, and `--sorries` on `general_theorem.chem.py`. I
edited no chemlean file and no other leaf.

## Summary

- **Proved:** the `not ESC` verdict layer (Claims 1, 2); a timeout is not clearance (Claim 3); the
  residual verdict is the gap comparison `m(x) > d` (Claim 4 = Theorem R, with the case split
  repaired); the gate-free `never-near` inequality (Claim 6); U2c **refuted**; U1 in the collinear
  slice; the Euler clearance law with `a_is_a_central_configuration` discharged for Euler and the
  IVT `sorry` removed (Claim 9, read no-`sorry` splice).
- **The `q > 0` spin floor is empty at `E = 0`** (Claim 5): the pair-energy bound is `q < 0`, so the
  task's phrase names an empty branch; the honest open floor is `c_inf > 0`.
- **Open (the core, named):** `m(x) > d` = r38/O1 + r37; the limiting spin `c_inf`; planar / spatial
  U1 (quoted theorem); U2b; Theorem P's attainment (hand analysis); the read joins J1 to J9.
- **strict_closed = false.** There is an open reduction and read joins. F3 is **reduced**, not
  closed.
