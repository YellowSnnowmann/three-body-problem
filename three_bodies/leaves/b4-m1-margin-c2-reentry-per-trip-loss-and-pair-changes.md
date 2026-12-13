# b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes

Group `m1-margin`. Covers residuals **m1-margin-r20** (next-launch / re-entry),
**m1-margin-r24** (per-trip energy loss) and **m1-margin-r27** (pair changes) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6. Serves node M1 of
[LEAF_B.md](../../LEAF_B.md) outside subtree H, and the parent `what_is_left_is_open`
through node D. Program:
[b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.chem.py](b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.chem.py).

## Status

**Reduced, with three steps resolved and two obstructions pinned.** Nothing here
decides a rational start or closes node M1. `strict_closed = false`.

Resolved against the previous attempt of this leaf (and the round-2 leaves it built
on):

1. **The excursion bootstrap is proved, not imported** (Part A, join **J-A**). The
   previous leaf and its parents took Theorem A / K1-up on `J_S` as a read `sorry
   sub_excursion_drift_bounds`. Its proof is written out here (the bootstrap on
   `r <= r+`, `|I| >= |I_0|/2`, `e <= (1+e_0)/2`, of
   [m1o](m1o-reentry-same-pair-gap-floor.md) Theorem A), so that sorry
   is gone: the analytic content is now the shown hand join J-A. The constants
   `256, 2048, 2304, 4096/3` are re-derived and mechanised.
2. **The energy exponent difference is located at a barrier, not asserted sharp**
   (Part A4). The exact identity makes `I_ret - I_launch` a sum of a boundary term
   and an integral remainder. Their crude bounds are `256` and `2048`
   (`256 < 2048`). So the absolute bounds prove **neither** a lower bound
   `|Delta I| >= c S^-3` **nor** that the boundary term leads: the exponent-3
   sharpness is exactly the extra statement that the *averaged* remainder
   (Lemma AV) drops below the boundary term, and the symmetric excursion shows no
   uniform lower bound can hold. This is a precise obstruction, not a restatement.
3. **The next-launch pair identity is reduced to two named quantities** (Part C).
   The previous leaf said only that the identity "is the image of the re-entry box
   under the compact-phase flow". Part C proves the **carry lemma**: the launch pair
   `L` is strictly nearest at every compact-phase time **iff** the third body stays
   outside the annulus `R >= (1+c) r` (a proved triangle-inequality statement,
   `c = max(m_i,m_j)/kappa`), and gives the **non-plunge threshold**
   `h^2 >= 2 M0 R_c` under which that annulus is retained by the Kepler pericentre
   floor. So the identity now depends only on (i) a lower bound on the compact-phase
   angular momentum `h` and (ii) the compact-phase inner floor `r <= r_max`; neither
   follows from the re-entry box, and this is named.

Still open, named as the four `sorry`s below: the compact-phase pair identity (its
two floors); the energy sharpness barrier; the fast-phase launch-map bound; the
per-level pair-change statement `F`. Per-trip losses are proved **not summable**
(Part A5), so no "sum the losses" route is resurrected.

## What is new against the round-2 leaves

| Item | Round 2 / previous | Here |
| --- | --- | --- |
| Bootstrap on `J_S` | read `sorry sub_excursion_drift_bounds` | shown hand join **J-A**, constants mechanised |
| Energy exponent 3 | `sorry energy_loss_exponent_three_is_sharp` (sketch) | exact barrier `256 vs 2048`; lower bound conditional on Lemma AV; no uniform bound (Part B) |
| Next-launch pair identity | "the image of the box under the flow" | **carry lemma** + **non-plunge threshold**; reduces to an `h` floor and the `r_max` floor |
| Symmetric excursion | conditional on J-DR as a `sorry` | conditional only on the shown J-A (Prop B2) |
| `sorry` count | 6 | 4 |

## Joins made by reading, and sources

No program checks these; each is hand calculus, hand real analysis, or a reading.

* **J-eq.** The Jacobi equations and `J_tot = m_red s + mu_o h` are conserved.
  [m1o](m1o-reentry-same-pair-gap-floor.md) section 1. Textbook; reused.
* **J-osc.** `I = |u|^2/2 - kappa/r`, `a = kappa/(2|I|)`, `|s|^2 = kappa a (1-e^2)`,
  `|A| = e`, `sigma = kappa(r + A.q)`, and `kappa r (1-e) <= sigma <= kappa r (1+e)`.
  m1o section 1. The program checks the algebra.
* **J-force.** The Taylor bound `|Y'' + M0 Y/R^3| <= 4 M0 alpha beta r/(theta R)^3`
  (m1o (E)) and `|F| <= 2 mu r/(theta R)^3`, `|W2| <= mu r^2/(theta R)^3`,
  `|grad_Y W2| <= 12 mu r^2/(theta R)^4`. m1o section 1. Hand calculus.
* **J-A (shown here).** The one-excursion bootstrap of Part A1: `R'' <= -gamma/R^2`,
  `L_T <= (16/(3 sqrt M0)) S^-3/2`, and the element drifts. The proof is written out;
  the constants are mechanised. This replaces the imported
  `sorry sub_excursion_drift_bounds`.
* **J-even.** Reversibility under `Sigma = diag(1,-1)`, `t -> -t`; the program checks
  the equivariance and the fixed point exactly; passage to the flow by uniqueness.
* **J-AV.** Lemma AV (averaging) of m1o section 5: the primitive `G` and the
  remainder `O(S^-3)`. Named sorry `energy_exponent_three_sharpness_needs_the_averaged_remainder`.
* **J-NP.** The third-body radial correction: the Kepler pericentre floor holds for
  the true arc up to the `O(a0/R_c)` correction of m1o (E). Hand join; the Kepler
  core is mechanised.
* **J-pinch.** The soft turn pinch `(2/21) c_min/R_n <= u_n <= (6/5) c_max/R_n` and
  the equivalence "margin iff bounded radius iff bounded diameter" of
  [positive-08](b4-m1-margin-positive-08-global-turn-m2.md). **Read, cited**; its own
  imports (turn sandwich, Rmax trichotomy) stand.
* **C3 standard ODE joins:** smooth flow on the gap-bounded region, the
  implicit-function theorem at a transversal crossing, the variational recursion.

| Source | Read status |
| --- | --- |
| `m1o-reentry-same-pair-gap-floor.md` and `.chem.py` | **read in full** (setting, Theorem A, Lemma L, Theorem B, sections 5 to 9) |
| `r2-g4-ledger-K1-per-trip-margin-loss-true-flow.md` and `.chem.py` | **read in full** |
| `r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md` and `.chem.py` | **read in full** |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | **read in full** |
| `b4-m1-margin-local-05-uniform-dr.md` | **read** (header, sections 1 to 8) |
| `b4-m1-margin-local-06-periapsis-reentry.md` | **read** (header, section 1) |
| `b4-m1-margin-positive-08-global-turn-m2.md` | **read in full** |
| `B-NONH-AUDIT.md` section 6, `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` | **read** |
| `CORE-c1-drift.md`, `CORE-c2-m1.md` | **read** (headers, tables) |
| chemlean `docs/specs/language.md`, `sorry.md` | **read** |
| notes 105 to 109, `s2-hysteresis-dwell-time.md`, `m2-infinite-switches-time.md` | **not read**; the dwell bound and the gate are restated from K4 |
| Chenciner-Montgomery figure-eight, Simo data | **quoted from K4, not read.** Only its existence and the 6-changes-per-period count |
| GMPS (arXiv:2207.14351), Herman, KAM | **quoted, not read.** Nothing here rests on them |

## 1. Setting

`G = 1`. Inner pair `(i,j)`, third body `k`. `kappa = m_i+m_j`, `mu = m_k`,
`M0 = kappa+mu`, `alpha = m_j/kappa`, `beta = m_i/kappa`, `mu_o = kappa mu/M0`,
`m_red = m_i m_j/kappa`. Jacobi `q = x_j - x_i`, `u = q'`, `r = |q|`;
`Y` = third body minus the pair centre, `R = |Y|`, `h = Y x Y'`. Hit distance `d`.

* **Launch:** `R = S`, `R' >= 0`, and `L = {i,j}` the nearest pair. **Excursion:**
  the maximal interval from a launch to the first return `R = S`, with `R >= S`.
* **Compact phase:** a maximal interval `(t_in, t_out)` with `R < S`, inward crossing
  to the next outward crossing (node S2). **Trip:** excursion then compact phase.

Data `B`, conditions (a) to (d) on `S`, and `S_0(B)` are m1o's. Elements
`I = |u|^2/2 - kappa/r`, `s = q x u`, `A = u x s/kappa - q/r`, `e = |A|`. The turn
margin is `u = I - E`. The far-gap inequality (triangle inequality; s1-far-gaps,
L4 (E1)): `r_ik, r_jk >= R - c r` with
`c = max(m_i,m_j)/kappa < 1`.

## Part A (r24). The per-trip loss

### A1. The excursion bootstrap (hand join J-A, shown)

**Theorem A.** Let a launch of pair `(i,j)` at `R = S`, `R' > 0`, have data `B` and
`S >= S_0(B)`. Let the trip end at the first return to `R = S`. Then at every time:

    |I - I_0| <= DI,   |e - e_0| <= |A - A_0| <= De,   r <= kappa(1+e)/(2|I|) < 4 a_0,

with `DI`, `De` the constants of A2.

*Proof.* Bootstrap on (B1) `r <= r+ = 4 a_0`, (B2) `|I| >= |I_0|/2`, (B3)
`e <= (1+e_0)/2`. They hold at `t = 0`. Let `T` be the last time they hold.
**Outer leg.** Under (B2), `sigma <= 2 kappa a_0`, so `mu_o h <= |J| + m_red|s|`
gives `h <= H_B`. With J-force, `eps_1 <= 32 M0 a_0`, so `R'' <= -gamma/R^2` with
`gamma = M0 - (H_B^2 + eps_1)/S >= M0/2` (condition (b)). The primitive
`phi = R'^2/2 - gamma/R` is monotone on each leg; there is a single peak `M`, and
`|R'| >= sqrt(2 gamma (1/R - 1/M))`. Substituting `R = M sin^2` gives

    L_T = int_0^T R^-3 dt <= (16/(3 sqrt M0)) S^-3/2,  int R^-4 |R'| dt <= (2/3) S^-3.

**Drifts.** By J-osc and J-force: `|A(t) - A_0| <= 4 mu sqrt(2/kappa) r+^{3/2}
theta^-3 L_T <= De`, and by the exact identity `I' = d/dt W2 - grad_Y W2 . Y'`,
`|I(t) - I_0| <= 2 mu r+^2/(theta S)^3 + 12 mu r+^2 theta^-4 ((2/3) S^-3 +
H_B S^-2 L_T) <= DI`. **Closing.** Condition (c) makes (B3) strict, (d) makes (B2)
strict, and (B1) then strict by J-osc; by continuity `T` is the end of the trip. QED
(hand join J-A; the program checks the constants).

### A2. The explicit bounds

     DI = mu a_0^2 S^-3 ( 2304 + 16384 H_B M0^{-1/2} S^{-1/2} ) = O(S^-3),
     De = (4096 sqrt2 / 3) mu a_0^{3/2} (kappa M0)^{-1/2} S^{-3/2} = O(S^-3/2).

The constants depend on `(masses, a_0, e_0, H_B)` only; **not** on the turn radius
`M`, the trip index `n`, or the number of inner revolutions. For all `t, t'` in
`J_S`: `|I(t)-I(t')| <= 2 DI`, `|A(t)-A(t')| <= 2 De`. The pericentre margin `J`
loses at most `C_J S^-3/2 = 2 s_max (2 De) + kappa d^2 (2 DI)/a_lo^2` over an
excursion: the loss exponent is `3/2`, governed by the spin term.

The program checks the constants `the_energy_boundary_term_is_256`,
`the_energy_integral_term_is_2048`, `the_energy_drift_constant_is_2304`,
`the_eccentricity_drift_constant_is_4096_thirds`,
`two_arbitrary_times_double_the_constants`,
`the_radial_time_integral_is_16_over_3_sqrt_M0`.

### A3. Why the two exponents differ

One inner period is `T_in = 2 pi kappa (-2I)^{-3/2}`, independent of `S`. The tide
is `O(S^-3)` per period. The excursion lasts `>= S^{3/2}/sqrt(2 Gamma)` (Lemma L),
so it holds order `S^{3/2}` inner periods. Then:

* **Spin `s`, eccentricity `A`.** `s' = q x F` has no identity; the increments add,
  `|Delta s|, |Delta A| = O(S^-3 * S^{3/2}) = O(S^-3/2)`.
* **Energy `I`.** The exact identity `I' = d/dt W2 - grad_Y W2 . Y'` cancels the
  accumulation: `|Delta I| = O(S^-3)`.

So the one-period tide is `S^-3` for both elements, but the per-excursion loss is
`S^-3` for the energy and `S^-3/2` for the spin. The difference is the cancellation.

### A4. The exponent-3 barrier (precise obstruction)

The exact identity over the excursion reads `Delta I = [W2(ret) - W2(launch)] -
int grad_Y W2 . Y' dt`. Call the first term the **boundary term** and the second the
**integral remainder**. By J-force and Lemma L their crude bounds are

    |boundary| <= 256 mu a_0^2 S^-3,   |remainder| <= 2048 mu a_0^2 S^-3,

and `256 < 2048` (`the_crude_bounds_do_not_make_the_boundary_lead`; `8 * 256 =
2048`). Two consequences, both exact:

* The absolute bounds prove **no** lower bound `|Delta I| >= c S^-3`: the remainder
  could cancel a boundary term of size up to `256`.
* They do **not** show the boundary term leads. So the claim "the exponent 3 is
  sharp" is *strictly more* than the upper bound: it is the extra statement that the
  averaged remainder (Lemma AV, J-AV) drops below `256`. This is the named sorry
  `energy_exponent_three_sharpness_needs_the_averaged_remainder` (r24).
* No **uniform** lower bound `|Delta I| >= c S^-3` can hold at all: the symmetric
  excursion (Part B) attains `Delta I = 0` exactly.

The upper bound `|Delta I| <= 2 DI = O(S^-3)`, uniform in the turn radius, stands.
That is the sense in which "the per-trip energy loss is `C S^-3` and not
`C R_n^{-p}`, `p > 0`": the bound is proportional to `S^-3`, not to a power of the
turn radius `R_n = M`.

### A5. The spin exponent `3/2` is attained; the sum diverges

**Proposition A5 (proved; m1o Theorem B, K1-sharp).** In the family of m1o Theorem B
(pair at pericentre, `P.N0 = 3/5`, `Q.N0 = -4/5`, radial outer launch
`R'(0)^2 = 2 Gamma (1/S - 1/B)`, any `B >= 2S`),

    |Delta s| >= c_* S^-3/2,   c_* = (9 sqrt2/20) mu a_0^2 e_0^2 / sqrt(Gamma),

for all large `S` and **every** turn radius `B` (both legs spend time
`>= S^{3/2}/sqrt(2 Gamma)` in `[S,2S]`, so `L = int R^-3 dt >= S^-3/2/(4 sqrt(2 Gamma))`,
the rational part `1/4` checked in
`the_sharpness_coefficient_is_independent_of_the_turn_radius`). The coefficient is m1o
step 4's `Delta s = -(18/5) mu a_0^2 e_0^2 L` at this `L`, `(18/5)/(4 sqrt2) = 9 sqrt2/20`.
It is **not** K1's pericentre coefficient `(9 sqrt2/40) mu a_0^2 e_0 |s_0|/(kappa sqrt Gamma)`
(the safe half of `|Delta p|`'s `9 sqrt2/20 mu a_0^2 e_0 |s_0|/(kappa sqrt Gamma)`); that
one bounds `|Delta p|` and differs from `c_*` by the factor `|s_0|/(kappa e_0)`, which can
exceed `1`, so it is not a valid bound for `|Delta s|` in general. Consequences, exact:

* a bound `|Delta s| <= C R_n^{-p}`, `p > 0`, in the turn radius is **false** — the
  loss is `Theta(S^-3/2)` regardless of `M`;
* `|Delta p| <= C S^-2` is **false**: `S^-3/2` beats every `S^-2` for large `S`
  (`the_spin_exponent_three_halves_beats_every_square`).

**Divergence.** The per-trip bound is a **constant** in `n`. Its sum over `N` trips
is `2 N DI`, which exceeds any margin `u_0` once `N > u_0 S^3/(2 D_0)` with
`DI = D_0 S^-3`. The program checks the first excess for `u_0 = 1`, `S = 30`,
`mu a_0^2 = 1` at `N = 13501` (`a_constant_per_trip_bound_has_a_divergent_sum`).
**This leaf does not resurrect a summable per-trip bound**; the route is closed.

## Part B. The symmetric excursion at the zero of the drift

### B1. Parity (exact; join J-even)

**Proposition B1.** Let the state at a time `t_a` be collinear and perpendicular to
the velocities, `Y = (R_a,0)`, `V = (0,V_y)`, `q = (q_1,0)`, `u = (0,u_2)`. Then the
motion is even about `t_a` and `I, |s|, |A|, R` are even, so launch and return have
`I_ret - I_launch = 0`, `|s|_ret = |s|_launch`, `|A|_ret = |A|_launch`. *Proof.*
`Sigma = diag(1,-1)` is an isometry with `g(Sigma w) = Sigma g(w)`, so the field is
equivariant (`the_force_law_commutes_with_the_reflection`), and the data is a fixed
point of `(x,v) -> (Sigma x, -Sigma v)`
(`the_apocentre_state_is_a_fixed_point_of_reversal`). If `x(t)` solves, so does
`x~(t) = (Sigma x(-t), -Sigma v(-t))`, and they share their data at `t_a`; `x~ = x`
by uniqueness (J-even). Every scalar is invariant, so each is even. QED

### B2. Existence of an admitted member (now unconditional given J-A)

The previous leaf and local-05 left as a `sorry` that the symmetric state is an
**admitted** launch. That step is not independent: it is Theorem A.

**Construction.** Choose `a_0 > 0`, `e_0 in (0,1)`, `q_1 = a_0(1+e_0)`,
`u_2^2 = kappa(1-e_0)/(a_0(1+e_0))` (pair at apocentre, `I_0 = -kappa/(2 a_0)`),
outer apocentre `R_a = 2S`, `V_y > 0` with `h = R_a V_y`, `h^2 <= M0 S/16`; pair
centre at rest. This is the state of B1 at `t_a = 0`.

**Outer arc falls.** At `R >= S`, J-force gives `N.Y'' <= -M0/R^2 + 32 M0 a_0/R^3`,
and the centrifugal term is `<= M0/(16 R^2)`, so
`R'' <= -(15/16) M0/R^2 + 32 M0 a_0/R^3 < 0` for `R > 64 a_0`
(`the_outer_radial_acceleration_is_negative_above_the_section`). With `R'(0) = 0`,
`R` falls monotonically from `R_a` and reaches `S` at a finite `T` with `R'(T) < 0`.
By B1, `R(-T) = S`, `R'(-T) > 0`: the time `-T` is a genuine outward launch, `R_a`
the unique peak, and `[-T,T]` is the excursion `J_S`.

**Bootstrap closes.** `S >= S_0(B)`, so Theorem A applies to the launch at `-T`: on
`[-T,T]`, `|I - I_0| <= 2 DI`, `|A - A_0| <= 2 De`. Choosing `S` so that
`2 De <= (1-e_0)/2` and `2 DI <= |I_0|/2` gives `e <= (1+e_0)/2`, `|I| >= |I_0|/2`,
and `r <= (3+e_0) a_0 < 4 a_0` (`the_reversed_time_bootstrap_closes`), with inner
gap `>= a_0(1-e_0)/2 >= d` (`the_osculating_bracket_gives_the_gap_floor`) and far
gaps `>= S - 4 a_0 >= d`. So `{i,j}` is the strict nearest pair on `J_S`.

**Conclusion.** For every `S` above an explicit `S_1(masses, a_0, e_0, d, H_B)` there
is an exact solution whose excursion is the symmetric one, admitted, with all gaps
`>= d`. On it `Delta s = Delta I = Delta A = 0`. So the `sorry symmetric_excursion_exists`
of K1/local-05 is discharged by Theorem A; the only input is the hand join J-A.

**Consequence.** The drift `d(phi)` is smooth in the inner phase and vanishes at
`phi = 0`, so no lower bound `|d| >= c R_n^{-p}` holds on an open set of admitted
launches (this is the sense in which Part A4's uniform lower bound fails).

## Part C (r20). The pair carry and the launch map

### C1. The compact phase is not reached by the excursion estimates

The excursion estimates end at the inward crossing `R = S`, `R' < 0`. On the compact
phase the third body is inside `S`, the tide is `O(1)`, and the pair can change. No
power of `S` bounds that phase from the excursion data (m1o section 8; K1 section 7).

### C2. The carry lemma (proved, rigorous)

**Lemma C2 (carry).** Let the compact phase keep `R >= R_c` and `r <= r_max`, and let
`R_c - c r_max > r_max` with `c = max(m_i,m_j)/kappa`. Then the far gaps satisfy
`r_ik, r_jk >= R - c r >= R_c - c r_max > r_max >= r = r_ij`, so the launch pair `L`
is strictly nearest at **every** time of the compact phase, hence also at the next
launch. *Proof.* The triangle inequality (far-gap inequality, s1-far-gaps / L4 (E1))
applied to
`r_ik = |Y + alpha q|`, `r_jk = |Y - beta q|`. QED (`the_pair_carry_triangle_inequality`,
with `m = (1,3/5,2)`, `c = 5/8`, `r_max = 4`, `R_c = 7`, gap `>= 9/2 > 4`).

So the pair identity **follows from** the retained annulus `R >= (1+c) r_max`
together with the inner floor `r <= r_max`; these are the two quantities that must
be supplied. The re-entry box gives the pair identity
at `t_in` but neither quantity on `(t_in, t_out)`.

### C3. The non-plunge threshold (proved, with join J-NP)

**Lemma C3 (Kepler pericentre floor).** For a bound Kepler third-body arc of mass
`M0` with angular momentum `h` and energy `E_3 <= 0`, the pericentre is
`R_min = a(1-e)` with `a = M0/(2|E_3|)`, `e = sqrt(1-x)`, `x = 2|E_3| h^2/M0^2 in
[0,1]`, and `1 - e >= x/2` because `(1 - x/2)^2 - (1-x) = x^2/4 >= 0`. Hence

    R_min >= h^2 / (2 M0).

*Proof.* `1 - e >= x/2` is equivalent, both sides positive, to `1 - x/2 >= sqrt(1-x)`,
i.e. `(1-x/2)^2 >= 1-x`, true. Then `R_min = a(1-e) >= (M0/(2|E_3|))(x/2) =
h^2/(2M0)`. QED (`the_kepler_pericenter_floor`).

**Corollary C3' (non-plunge).** If the third body is bound on the compact phase and
`h^2 >= 2 M0 R_c`, then `R >= R_c` on the compact phase
(`the_non_plunge_threshold`). For the **true** arc the radial potential is
`-M0/R` up to the correction J-NP of size `O(a_0/R_c)`; the threshold then reads
`h^2 >= 2 M0 (R_c + O(a_0))`.

Combining C2 and C3': **the launch pair carries if the compact-phase angular momentum
satisfies `h^2 >= 2 M0((1+c) r_max + O(a_0))`.**

### C4. The launch map is `C^k` (the formula, not the uniform bound)

**Theorem C4.** Let `Omega` be an open set of states with all pairwise distances
`>= 2 delta > 0`, whose flow stays in a compact set with distances `>= delta` until
the next outward crossing `R = S`, transversal with `R'(z_out) >= v_min > 0`. Then
the compact-phase map `Psi: z_in -> z_out` is `C^k` on a neighbourhood, with

    D tau = -(R'(z_out))^{-1} DR . D phi_tau,   D Psi = D phi_tau + X(z_out) (x) D tau,

and the `k`-th derivative the `k`-th variational recursion. *Proof.* Smoothness of
the flow on `Omega`, the implicit-function theorem at the transversal crossing, and
the variational equations (C3 standard joins). The program checks the scalar factor
`1/v_min` (`the_implicit_function_derivative_of_the_launch_map`). QED

**The slow part of the excursion map is polynomial.** The launch-to-re-entry map
`Phi_exc` has slow variables `(I, A, h)`; by Theorem A they change by `2 DI = O(S^-3)`,
`2 De = O(S^-3/2)`, `O(S^-1)`, uniformly in the trip index and the turn radius, with
no exponential. So the slow part of `Phi_exc` is bounded by a polynomial in `S`
(`the_launch_map_slow_part_has_a_uniform_polynomial_bound`). Only the **fast** Kepler
phase keeps the constant `exp(Lam T)`, `T ~ S^{3/2}`: this is the named sorry
`launch_map_uniform_polynomial_bound` (m1o section 7's request for a Kepler-shear
bound). The compact-phase map `Psi` has no small parameter in its slow part (the
compact phase is `O(1)`), so for `Psi` the `C^k` formula of C4 is all that is
available; this is why C5 keeps the `r_max` floor open.

### C5. What remains for the pair identity

By C2 to C4 the next-launch pair identity (S2, `next_launch_pair_is_the_s2_conclusion`)
needs exactly two quantities, neither a consequence of the re-entry box:

* **(i)** a lower bound on the compact-phase angular momentum `h` (equivalently the
  non-plunge threshold of C3'); this is the polar / subtree-H interface and is
  excluded to the H fleet;
* **(ii)** the compact-phase inner floor `r <= r_max` (the S2 gap floor); the tide is
  `O(1)` there, so no power of `S` gives it.

Named sorry `the_compact_phase_pair_identity`. The identity is open; it is not the
re-entry box.

## Part D (r27). Pair changes on the 188 levels

Counts: 195 levels; 7 fully gated; 5 one-gated; 183 ungated. "The 188 levels" = 195
minus the 7 (`the_level_count_is_195`).

### D1. The universal computable bound is false (refutation; figure-eight quoted)

**Proposition D1.** There is no map `x -> N_ch(x)`, computable from
`(E<0, NOHIT(x,d), positive masses)`, bounding the number of nearest-pair changes.
The figure-eight of Chenciner and Montgomery (**quoted from K4, not read**) is a
**periodic** planar orbit with `E < 0` and no collision; at each collinear moment the
middle body passes from nearer one body to nearer the other, so the nearest pair
changes six times a period and infinitely often. It is **bounded** and periodic, so
the failure is not only on unbounded orbits. `L = 0` there, so the m2 gate fails,
consistently.

### D2. What is proved; what is open

* **Dwell (proved, from K4 section 2).** For a hysteresis switch with ratio `h > 1`,
  `t_n >= (n-1) tau`, `tau = (h-1) d/(2V)`, and `N_ch(T) <= 1 + T/tau`
  (`the_dwell_count_is_computable_but_grows_with_T`: `2001` for `V=1, h=2, d=1/10,
  T=100`). Computable for each finite `T`, but linear in `T`, so **not** a total
  bound.
* **Jump (proved, from K4 section 5).** At a change `P -> Q` the margin jumps by
  `J_i = E_P - E_Q` with `|J_i| < 2S/d`, a fixed `O(1)` bound
  (`a_change_jump_is_not_small`). Nothing makes it decay in `i`.
* **The 188 not-fully-gated levels:** the per-level statement **F** — finitely many
  changes on the orbit of each rational start — is **open** (named sorry). It is not
  refuted for the levels (the figure-eight has irrational data).

### D3. The turn-margin floor from a diameter bound (and what it does not settle)

**Proposition D3 (from J-pinch; read from positive-08).** At a far turn
`u_n >= (2/21) c_min/R_n`; so if `sup_n R_n <= D` then `u_n >= (2/21) c_min/D > 0`
for every turn (`a_diameter_bound_gives_a_margin_floor`: `(2/21)/7 = 2/147 > 0`).
The turn margin is a function of `D`, not a sum of per-change losses.

**What this does not settle.** The changes of `D2` are not turns. So the margin at a
*change* is not read off by D3, and the summable-loss obligation **B6** of K4 (a loss
sequence `eps_i` at the changes with `sum eps_i < u_0`) is **not** discharged by D3.
It stays open. It is also **unnecessary on the path of D**: the global-turn theorem of
[positive-08](b4-m1-margin-positive-08-global-turn-m2.md) proves, for all masses,
planar or spatial, equal or unequal inner masses, with the inner pair free to change,
that a common margin, bounded turn radii and bounded diameter are equivalent — with
**no gate and no finite switch count**. So the 188-level obligation `F` and B6 are
**retired, not solved**, on D's path.

### D4. No summable per-trip bound (kept)

Part A5 proved the per-trip loss is a constant in `n` whose sum diverges. This leaf
does **not** resurrect a summable per-trip route. Any proof of M1 must use a
cancellation across trips, a monotone quantity, or the bounded-diameter alternative;
none is proved here.

## 2. Assembly: what this leaf gives the parent

| Residual | Statement | Status here |
| --- | --- | --- |
| r24 | per-trip `I` loss `2 DI = O(S^-3)`, `s,A` loss `2 De = O(S^-3/2)`, uniform in the turn radius; exponent `3/2` sharp; sum diverges | **proved** (hand join J-A; constants mechanised); energy **lower** bound blocked at the A4 barrier |
| r20 | next-launch pair identity; launch-map regularity | carry lemma **proved**; `C^k` **proved**, slow part of `Phi_exc` polynomial **proved**; identity reduced to an `h` floor and the `r_max` floor (**open**), named sorry |
| r27 | pair changes on the 188 levels | universal bound **refuted** (quoted); `F` and B6 **open**; the turn-margin floor from a diameter bound **proved** (D3); retired on D's path by positive-08 |

For node M1 the ledger may use: the per-trip loss with exponent `3/2`, its
non-summability, the symmetric excursion as a zero-drift witness, the `C^k` launch
map, the carry lemma, and the global-turn equivalence. It may **not** conclude M1:
the same-pair carry needs the `h`/`r_max` floors or the bounded-diameter alternative,
both open.

## 3. Checks

~~~sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.chem.py
uv run ruff check three_bodies/leaves/b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.chem.py
~~~

Results:

* `chemlean`: `not finished (28 theorems; resting 4 on sorry)`; prints
  `per-trip loss constants, pair carry and pinch reduction checked exactly`.
* `--sorries`: the four sorries of section 4.
* `ruff check`: `All checks passed!`; `ruff format --check`: already formatted.

The second repair round verified the two fixes of the independent verdict (the A5
coefficient `(9 sqrt2/20) mu a_0^2 e_0^2/sqrt(Gamma)` and the `512 a_0/15` radial
threshold in the program docstring). It also made two exact checks faithful to their
statements: the apocentre test now uses the exact apocentre speed
(`a_0 = 4`, `kappa = 3`, `u_2 = 1/2`, `u_2^2 = 1/4`, `I_0 = -3/8`) and checks the
spin `q x u` is preserved, and the doubling test now doubles `De`'s coefficient
`4096/3` explicitly. No claim, bound, or case was changed.

No float run is used anywhere. Every number is exact (`Fraction`).

## 4. Named sorries

1. `the_compact_phase_pair_identity` (r20, S2): the compact-phase inner floor
   `r <= r_max` and a lower bound on `h`. The pair carry itself is proved (C2, C3').
2. `energy_exponent_three_sharpness_needs_the_averaged_remainder` (r24): the averaged
   remainder (Lemma AV, J-AV) below the boundary term, whence a lower bound
   `|Delta I| >= c S^-3`. The barrier `256 < 2048` (A4) and the zero-drift symmetric
   excursion show neither the crude route nor a uniform bound suffices.
3. `launch_map_uniform_polynomial_bound` (r20): the fast Kepler phase's `exp(Lam T)`
   replaced by a Kepler-shear bound, uniform over trips. The slow part of the
   excursion map `Phi_exc` is proved (C4).
4. `finite_changes_on_ungated_levels` (r27): F, per-level finiteness on the 188
   ungated levels.

## 5. What this leaf does not do

* It does not prove the next-launch pair identity; it reduces it to the `h` and
  `r_max` floors (C5) and proves the carry given them (C2, C3').
* It does not prove the exponent-3 energy sharpness; it pins the barrier (A4).
* It does not solve F or B6; it retires them on D's path via positive-08 (D3).
* It does not decide a rational start, close node M1, or touch subtree H, H1 to H7
  or H771 to H774.
