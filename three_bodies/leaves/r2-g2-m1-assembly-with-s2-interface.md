# r2-g2-m1-assembly-with-s2-interface: closing the planar case, and what S2 must supply

Node M1 of `LEAF_B.md`, kind reduction. Status: **reduced.** The statement as given is
**ill-posed**. It does not follow from A1 to A5. Two of its inputs (A2 and the non-autonomous
A4) are refuted by their own leaves. A corrected assembly is proved by hand from A1, A3', A4
(one autonomous map), A5' and a new hypothesis A6 (an exact second integral). The new content
of this version is **Lemma NS** (section 3). It shows that A6 cannot be dropped on this route:
without an exact second integral, KAM tori of the planar return map bound no region. Nothing
here proves M1, S2, the spatial case or the polar band.

## Joins made by reading, and sources

Joins that no program checks:

- **J-A1.** The planar reduction, read from `r2-g2-m1-planar-slow-reduction.md` (header,
  sections 7 and 8 reread for this version). Its own hand joins and `sorry`s stay.
- **J-A2.** `r2-g2-m1-leg-is-secular-flow.md`. I read the header, sections 0 to 2, and 3.2.
  I use its F2, F3, F5, F6, C1 and C5 as stated there. I did not recheck them.
- **J-A3.** `r2-g2-m1-twist-nondegeneracy.md`. I read the header and sections 7 to 9. The planar
  twist `d Dphi/dG < 0` rests on its join J8'. `r2-g2-m1-secular-level-set-floor.md`: I read the
  header and section list. It is the fixed-axis model.
- **J-A4.** `r2-g2-m1-moser-trapping-planar.md`, read in full. I use Theorem 1, Lemma A' and the
  ratio `U/F = 3S/(1 + 2 mu)` of section 6. That ratio rests on its J4 (hand sizes).
- **J-E.** `r2-g2-m1-energy-adiabatic-defect.md`: header and sections 6 and 7 read. I use its
  dressed-margin identity (section 5 below).
- **J-REV.** `r2-g2-m1-reversibility-sign-cancellation.md`: header and sections 5 and 6 read.
- **J-SP.** `r2-g2-m1-spatial-obstruction.md`: sections 0 to 7 read. Lemma NS here proves, in the
  planar 4D form, the step that leaf holds as the `sorry`
  `invariant_two_tori_do_not_separate_four_space`. My proof still rests on recalled topology (J-TOP2).
- **J-TOP1.** Lemma T (section 4) is a hand proof. The chem file holds it as a `sorry`.
- **J-TOP2.** Lemma NS uses two recalled theorems, **not read**. (i) A closed set of covering
  dimension `<= n - 2` does not separate a connected `n`-manifold (Hurewicz-Wallman). (ii) The
  KAM conjugacy of a nondegenerate near-integrable map is a homeomorphism of `T^2 x A`
  (Poschel's Whitney-smooth form). Named `sorry`.
- **J-PI.** `pi < 22/7` (Archimedes), recalled. It is used only for `2 pi < 7`.

Sources.

| Source | Status |
| --- | --- |
| `LEAF_B.md` node M1 and the M table | **read** |
| `leaves/README.md` | **read** |
| `m1o-no-summable-shortcut.md` | **read** in full, not rechecked |
| `m1o-quadrupole-secular-classification.md` part (F) | read (statement and section 5.5) |
| leaves named in the joins above | read as stated there |
| Moser twist theorem, Xia's KAM for volume-preserving maps | recalled, **not read**. Hypothesis A4 only. |
| Poschel (Whitney-smooth KAM), Hurewicz-Wallman (dimension theory) | recalled, **not read**. J-TOP2. |
| Arnold's isoenergetic stability for 2 degrees of freedom | recalled, **not read**. Only motivates section 2.3. |

A float run is evidence, not proof. This file uses none. Every number in the chem file is an
exact fraction. The chem file has 20 theorems: 15 pass on exact arithmetic, and 5 rest on named
`sorry`s (Lemma T, Lemma NS, A4, A6, A5').

## 0. Verdict

1. **A5 as written cannot hold in the M1 box.** There the outer pericentre is `O(1)`, and the
   compact passage is not near the identity (section 2.1). Corrected interface: A5'.
2. **"Commuting with the reversing symmetry" is wrong.** The right condition is
   `rho Psi rho = Psi^-1` (section 2.2).
3. **The planar reduced problem has three degrees of freedom, not two.** Its section is 4D,
   `(L, l, G, g')`. A1 to A5 give no confinement for all `n` (section 2.3).
4. **A2 and the non-autonomous A4 are refuted by their own leaves.** The frozen-axis planar
   flow reaches `e = 1`. An adversarial family of exact near-twist maps escapes (section 2.4).
5. **New. Lemma NS.** Non-resonant invariant 2-tori of the 4D return map do not separate it. So
   invariant tori alone trap no open set of launches. An exact second integral (A6) is
   **necessary for this route**, not only sufficient (section 3).
6. With A1, A3', A4 (autonomous), A5' and A6, the planar claim is proved by hand (section 4).
7. A6 reduces, via the dressed margin, to a bound on the compact-phase jumps. That weaker form
   still does not trap the shape (section 5).
8. Without A4 there are two patterns: P1 (`S^-3/2` per trip, `~ S^(3/2)` trips) and P2 (`S^-3`
   per trip, `~ S^3` trips). P2 is realised by an explicit family in the near-twist class. P1 is
   realised in the frozen-axis polar model (section 6).

## 1. The assembly as stated

Planar. The task's hypotheses are:

- **(A1)** the planar slow reduction;
- **(A2)** the leg is a time-`tau` secular flow, `tau_n` uniform in unbounded peaks `M_n`;
- **(A3)** the twist and level-set floor leaves;
- **(A4)** Moser trapping in non-autonomous form;
- **(A5)** `Psi` (inbound crossing to the next outward crossing, same pair) is exact
  area-preserving, `O(S^-3)`-close to the identity in `C^l`, and commutes with the reversing
  symmetry.

The claim is this. For `S >= S_*` and launches between the two invariant circles bounding `K_d`,
the orbit stays in `K_d`, so `sup e_n <= 1 - d/a0 - eta`, and the common margin of M1 holds for
all returns.

## 2. What is wrong

### 2.1 A5 in the M1 box

The planar leaf (section 7) gives an outer pericentre of order `h^2/M0 = O(1)` for launches in the
box of Theorem A. There the third body passes through the compact phase. "C is not near the
identity," and `L` is not kept. The tide at an `O(1)` pericentre exceeds the tide at the section
by `(S/r_p)^3` (`tide_at_a_pericentre_of_order_one_is_far_above_the_tide_at_the_section`). So an
`S^-3` closeness of `Psi` to the identity is false in that box. It can hold only in the
hierarchical regime, where the outer orbit never comes within a fraction of `S`. That is not the
regime of M1 launches.

**A5' (corrected interface, what S2 must supply).** The compact passage `C` (inbound crossing to
the next outbound crossing, same pair nearest) satisfies all of the following:

- (i) it is defined on the admissible set, so every such launch comes back to the section;
- (ii) it is injective and continuous;
- (iii) it is reversible: `rho C rho = C^-1`;
- (iv) it keeps the integral `L~` of A6.

It is **not** asked to be near the identity. That is the point of the correction.

### 2.2 The reversing symmetry

The excursion map has `rho P rho = P^-1`. So does the compact half-step `Psi`
(`r2-g2-m1-reversibility-sign-cancellation`, part (a)). If `Psi` commuted with `rho`, then
`Psi = rho Psi rho = Psi^-1`, so `Psi^2 = id`. An involution near the identity is the identity.
The chem file checks `rho Psi rho = Psi^-1` and `rho Psi != Psi rho` for a rotation with
`cos = 3/5` and `sin = 4/5`.

### 2.3 The dimension (why A6 is needed)

Planar three bodies: 8 dimensions after the centre of mass. Fixing `J` and dividing by rotations
leaves 6, which is 3 degrees of freedom. The energy level has 5 dimensions and the section has 4,
namely `(L, l, G, g')` (`planar_reduced_problem_has_three_degrees_of_freedom`). The
2-dimensional map `Phi_{N,L}` of A1 exists only at fixed `L`, for the normal form. On the true map:

- `L` drifts by `O(S^-3)` per excursion (first order, a coboundary by J-E);
- the compact passage changes `L` by an amount nobody has bounded (planar leaf section 7).

The gap is `a(1 - e)`. With `a` depending on `L`, a drift of `L` moves the floor
(`gap_floor_follows_from_the_eccentricity_bound_with_a_fixed`). So "between two invariant circles
for all `n`" has content only if `L` is held by something. Section 3 shows that the invariant
tori themselves cannot hold it.

### 2.4 The inputs as stated are refuted by their own leaves

- **A2.** `r2-g2-m1-leg-is-secular-flow` refutes it as stated. Points F2 and C5 there: in the plane
  `j.N = 0`. This is the polar slice, and every non-circular orbit of the frozen-axis flow reaches
  `e = 1` in finite secular time (CLASS (F)). Point F3: for unequal masses the octupole makes the
  error `S^-5/2`, not `S^-3`. Point F6: composing trips is one flow only if `C` acts as the
  identity in relative coordinates, which is S2. What survives is C1: the leg time
  `tau = c_* f(rho) S^-3/2`, with `f -> 1` as `M -> infinity`. So "uniform in unbounded `M_n`" is
  fine at the large-`M` end. It fails as `M -> S`.
- **A3.** The fixed-axis level-set floor is **empty in the plane**: the plane is the polar
  slice. The planar invariant curves come from a different mechanism. The swept angle
  `Dphi ~ S^-1/2` per trip rotates `g'` much faster than the kick `~ S^-3/2` changes `G`. The
  twist is `d Dphi/dG < 0` (twist leaf section 7, conditional on J8'). Corrected **A3'**: the
  leading generator is `A = U(mu) v(G) + F(mu) w(G, g')` with `|v'| >= V0 > 0` and
  `U/F = 3S/(1 + 2 mu)` (Moser leaf section 6, J4).
- **A4, non-autonomous.** `r2-g2-m1-moser-trapping-planar`, Theorem 1, refutes it. There is a
  family `T_n` of exact area-preserving maps, each `C^l`-close (order `S^-3`) to the time-`tau`
  map of a twist Hamiltonian. Yet an orbit leaves any strip of width `1/2` after about `S^3`
  steps. Only the **autonomous** form, one map, survives. Under A6, `mu = S/M` is a function of
  the state (with `E`, `J` and `L~` fixed, `M` is fixed by the outer energy and `ell = J - G`).
  So the family collapses to one map, and the counterexample class does not apply.

## 3. Lemma NS: invariant tori do not trap without a second integral (new)

**Setting.** Let `A` be an open connected set in the plane of actions `(I1, I2)` (for example
`(L, G)`). Let `U = h(T^2 x A)` be a region of the 4D section, with `h` a homeomorphism. Let the
invariant tori be `h(T^2 x {I})` for `I` in a compact set `Lambda` inside `A`. Let the frequency
map `omega: A -> R^2` be continuous and injective (nondegenerate twist). Let every `omega(I)`,
`I` in `Lambda`, be non-resonant for a map: `k.omega - 2 pi m != 0` for all integer `k != 0` and
all integers `m`. Diophantine tori are non-resonant. That KAM gives exactly this structure, with
`h` a homeomorphism, is J-TOP2.

**Lemma NS.** `U` minus the union of these tori is connected. So no union of them is the
boundary of an invariant region with launches inside and exits outside.

*Proof.*

1. *Each component of `Lambda` is one point.* Let `C` be a component with two points `I_a != I_b`.
   Then `omega(C)` is connected and contains `omega_a != omega_b`, which differ in some
   coordinate by `delta != 0`.
2. Take `k = N e_i` with `N = ceil(7/|delta|)`. Then `|k.(omega_b - omega_a)| >= 7 > 2 pi`
   (`a_long_enough_integer_vector_stretches_any_difference_past_two_pi`; J-PI). The continuous
   function `k.omega` on the connected set `omega(C)` takes every value in an interval of length
   at least 7. So it takes a value `2 pi m`. That point is resonant, a contradiction.
3. So `Lambda` is compact and totally disconnected. It has covering dimension 0, which is
   `2 - 2`. By J-TOP2 (i), `A \ Lambda` is connected.
4. `T^2` is connected, so `T^2 x (A \ Lambda)` is connected. Its image under `h` is `U` minus the
   tori. []

**Why this is the key point.** In the 2D annulus the action set is an interval, and one point
separates an interval. That is why the 2D argument works. In the 4D section the action set is a
plane, and a totally disconnected set does not separate a plane. The task's argument therefore
works only after one action is removed by an exact integral (A6). Then the level of that integral
is 3D, and an invariant 2-torus that is a graph over `T^2_(l, g')` separates it.

**What Lemma NS does not say.** It does not say that orbits escape. Orbits **on** the tori stay
there forever, and this is a set of large measure. It does not exclude invariant sets of other
kinds, such as a non-perturbative trap. It does not decide Arnold diffusion. It says only that
"invariant circles bounding `K_d`" is not available as a closure in the true planar map, without A6.
The spatial leaf reaches the same limit in the spatial case.

## 4. The corrected assembly, proved from A1, A3', A4, A5', A6

**Hypotheses.**

- **A1** as in the planar leaf: the excursion map `P` exists, is reversible, and equals its
  normal form up to `S^(-3(N+1)/2)`.
- **A6 (exact second integral).** There is a continuous function `L~` on the section with
  `|L~ - L| <= C S^-3`. Both `P` and `C` keep it. Each level `Sigma_c = {L~ = c}`, for `c` in the
  launch range, is homeomorphic to `T^2 x [G_1, G_2]` with coordinates `(l, g', G)`.
- **A5'** as in section 2.1. So `F = C P` maps `Sigma_c` to itself, injectively.
- **A3'** as in section 2.4.
- **A4 (one autonomous map).** For each `c` there are continuous functions
  `gamma_-^c < gamma_+^c` on `T^2`. Their graphs `Gamma_pm` are invariant: `F(Gamma_pm) = Gamma_pm`.
  The closed region `B_c` between them lies in
  `A_d = {a0 (1 - e) >= d + 2 eta}`, where `a0 = a(c)` and `e` is read from `(c, G)`.
  `B_c` contains the launches.

**Lemma T (hand; J-TOP1).** Let `F` be continuous and injective on `B_c`, with
`F(Gamma_pm) = Gamma_pm`. Then `F(B_c)` lies inside `B_c`.

*Proof.* Because `gamma_- < gamma_+` are graphs, the complement of `Gamma_- u Gamma_+` in
`Sigma_c` has three components: below, between and above. The closure of "below" meets `Gamma_-`
only, and the closure of "above" meets `Gamma_+` only.

Let `O` be the interior of `B_c` (the "between" component). Then `F(O)` is connected. It misses
`Gamma_pm`: if `F(x)` lay in `Gamma_pm = F(Gamma_pm)`, injectivity would put `x` in `Gamma_pm`.
So `F(O)` lies in one component.

`B_c` is the closure of `O` and is compact, so `F(B_c)` is the closure of `F(O)`. It contains
`F(Gamma_-) u F(Gamma_+) = Gamma_- u Gamma_+`. The only component whose closure meets both
curves is "between". So `F(O)` is inside `O`, and `F(B_c)` is inside `B_c`. []

**Theorem (conditional).** Under these hypotheses, for every launch in `B_c` and every `n >= 0`,
`F^n(x)` lies in `B_c`. For `S^3 >= C'/eta`, the true gap satisfies `a_n (1 - e_n) >= d + eta`.

*Proof.*

1. By A6 and A5', `F` maps `Sigma_c` to itself, injectively and continuously.
2. By Lemma T and induction, `F^n(x)` lies in `B_c` for every `n`.
3. On `B_c`, the dressed gap `a0 (1 - e) >= d + 2 eta`.
4. The true `L` differs from `c` by `O(S^-3)`, so the true gap differs by at most `C' S^-3`.
   For `S^3 >= C'/eta` the true gap is at least `d + eta`
   (`gap_floor_survives_a_dressing_of_size_S_minus_3`). []

**Where A3' enters (Lemma W, proved).** On a level curve of the leading generator `A`:
`U v(G_1) + F w_1 = U v(G_2) + F w_2`. With `|w| <= W` and `|v'| >= V0`, this gives
`|G_1 - G_2| <= 2 F W/(U V0)`
(`level_curve_of_twist_plus_small_term_is_thin_in_G`, exact grid; the proof is one line, the
mean value step). With `U/F = 3S/(1 + 2 mu)` the width is at most
`2 W (1 + 2 mu)/(3 S V0)`. That is below `eta` once `S > 5W/(3 V0 eta)`, for `mu <= 3/4`
(`with_the_planar_ratio_the_level_curve_width_is_order_one_over_S`). So the model curves are
graphs over `g'`, of width `O(S^-1)`. They lie in `A_d` when the launch `G` has a margin `eta`.
This is why A4 is plausible. It is **not** a proof of A4: Moser's theorem still needs the true
map's closeness and the constants (J-A4).

**Bounded peaks.** `B_c` is compact and lies where the excursion map is defined, so
`c = S R'^2 <= c_max < 2 gamma` on it. The peaks are bounded:
`M_n <= S/(1 - c_max/(2 gamma))`. An orbit with unbounded peaks is never in `B_c`. The theorem
does not cover the O side.

**Hand joins of the theorem.** Lemma T (J-TOP1) is one. Every other step is the hypotheses
themselves. The content is A4, A5' and A6.

## 5. A6, reduced as far as the leaves allow

By J-E (energy-adiabatic-defect, section 6), at re-entries

    u_N - u_0 = (g_N - g_0) + sum_{n<N} kappa_n + sum_{n<N} r_n,

with `|g_n| <= C S^-3`. Here `kappa_n` is the dressed jump over the compact phase (not
controlled), and `|r_n| <= C S^-9/2` is the leg residual. By the exact integral `E`, a bound on
`u` is a bound on `L`. So:

- **A6-weak** (`L` stays in a compact interval for all trips) follows from (a) and (b):
  - (a) `sup_N |sum_{n<N} kappa_n| <= K` (a statement about S2);
  - (b) the residuals are a coboundary. That is the `sorry`
    `higher_order_averaging_gives_leg_residual_as_a_boundary_difference` there.
- **A6-weak is not enough for Section 4.** With `L` only confined, the shape map changes from
  trip to trip. This is the non-autonomous class, which the Moser leaf's Theorem 1 refutes.
  Lemma NS shows that the 4D tori do not close the gap either. So this route needs **A6 exact**.
  A6-weak plus a mechanism that is not perturbative would be a different route. I found none.

A6 exact asks for an extra exact integral of the planar three-body return map. No leaf supplies
one. Non-integrability of this reduced map is not proved either (the spatial leaf, section 6
item 4, says the same). So A6 is **open, not refuted**. It is at least as strong as the M1 margin.

## 6. Dropping A4: the divergent patterns

**Class B(rho).** Sequences `u_{n+1} = u_n + d_n` with `|d_n| <= rho_n`. If
`sum rho_n < infinity`, then `|u_n - u_0| <= sum rho_n`. If the sum is infinite, `d_n = -rho_n` is
in the class and `u_n -> -infinity`. The proof is the triangle inequality, as in
`m1o-no-summable-shortcut` section 3. The chem file checks the summable side and the constant
case. For a fixed `S` and a per-trip bound `rho > 0`, the sum always diverges
(`loss_is_not_summable_for_any_fixed_S`). This is stronger than the shortcut lemma's setting,
which needed `R_n -> infinity`.

**Pattern P1 (orientation-independent loss `-C S^-3/2` each trip).** The pattern is
`d_n = -C S^-3/2` for every `n`, so `gap_n = gap_0 - n C S^-3/2`. The first trip with
`gap_n <= d + eta` is

    n_* = ceil( (gap_0 - d - eta) S^(3/2) / C ),

which is checked for `S^(3/2) = 8, 125, 1000` and `C = 1, 3/2`
(`constant_loss_pattern_crosses_the_floor_at_the_predicted_trip`).

*Where it is realised.* It is realised in the frozen-axis polar model, which is the planar case
of A2 when the compact phase returns the same relative orientation each trip (leg leaf 3.2, F6).
There the cubic `R3 = x(F + 5 - 6x)(10 - F - 9x)` is positive below its first root
(`polar_plane_cubic_is_positive_below_its_first_root`). So `x = 1 - e^2` runs to 0 in a finite
secular time `T_coll(F)`, for **every** non-circular start and either orientation (CLASS (F)).
Per trip the gap moves by `tau` times an `O(1)` rate, which is `Theta(S^-3/2)`. After at most one
turning point the sign is fixed. The floor is lost after about `T_coll/tau ~ S^(3/2)` trips.

This is the "orientation-independent" pattern. The sign of a single trip is the sign of
`(P.N0)(Q.N0)` (J-REV). The polar flow reaches `e = 1` whatever that sign is at the start.

*What it needs.* It needs the compact phase to cancel the swept angle `Dphi ~ S^-1/2` each trip.
Without that, `g'` rotates and the kick averages out (Lemma W picture). So P1 is excluded by A4
plus A6 (the autonomous map with twist). Without A4 it is allowed by every proved bound,
including the one-trip sharpness `S^-3/2` of `m1o-reentry` Theorem B.

**Pattern P2 (the leg is exact; only the residual moves, `|d_n| = C S^-3`).**
`n_* = ceil((gap_0 - d - eta) S^3/C)`
(`even_the_best_case_S3_per_trip_crosses_after_order_S3_trips`).

*Where it is realised.* It is realised **exactly** in the class "exact, area-preserving,
`O(S^-3)`-close to a twist flow". The Moser leaf's Theorem 1 gives `G_n = G_0 - n tau^2`, with
`tau^2 = c_*^2 S^-3`, after flipping the phase. At fixed `L`, `e^2 = 1 - G^2/L^2` then rises at
every step (`in_the_moser_counterexample_the_eccentricity_rises_every_step`). So the gap falls by
a fixed-sign `Theta(S^-3)` per step.

**What is not claimed.** I do not claim that the real planar flow realises P1 or P2. That is the
`sorry` `a_real_orbit_realises_a_divergent_member` of the shortcut lemma. The point is the
converse. Bounds on per-trip size, together with reversibility (which pairs trips across
*different* orbits only, J-REV section 6), cannot exclude P1 or P2. A4 is the only hypothesis that
couples the signs across trips. **A4 is necessary for this route.**

## 7. What this assembly does NOT prove

1. **S2.** A5' is a hypothesis. In the M1 box the near-identity A5 is false. The compact passage,
   the infinite compact tail and the switches are untouched.
2. **A6.** It is open and as strong as the margin. Lemma NS shows that it cannot be replaced by
   invariant tori.
3. **The spatial case.** The whole argument is planar. The spatial slow space is 4D even at fixed
   `L` (spatial leaf section 2). There Lemma NS applies already **with** A6, so even an exact `L~`
   does not close it.
4. **The polar band** (subtree H). Not touched.
5. **Unbounded peaks.** `B_c` forces bounded peaks (section 4). The O side is excluded, not covered.
6. **A4 itself.** Moser or Xia, with constants, for the true map. Not shown. The twist rests on J8'.
7. **A given rational start.** Even if A4 and A6 hold, a launch must lie in `B_c`. Off A6, KAM
   tori are a measure statement, and a null set can hold every rational point (T3 of `LEAF_B.md`).

## 8. Which hypotheses are hand joins

| Hyp. | Status |
| --- | --- |
| A1 | **Hand joins** of the planar leaf, with its named `sorry`s. Covers `P` only. Read. |
| A2 | **Refuted as stated** by its leaf (F2, F3, F5, F6). C1 and C5 used, read, hand joins there. |
| A3 | Fixed-axis floor: **empty in the plane**. Replaced by A3' (swept-angle twist), conditional on J8' and J4. Hand join. |
| A4 | Non-autonomous: **refuted** (Moser leaf Theorem 1). Autonomous: **hypothesis**, Moser or Xia recalled, not read. Named `sorry`. |
| A5 | **False in the M1 box** as stated. A5' is a hypothesis on S2. Named `sorry`. |
| A6 | **New and open.** Necessary for this route by Lemma NS. Named `sorry`. |
| Lemma T | Hand proof, section 4. Named `sorry` (J-TOP1). |
| Lemma NS | Hand proof, section 3, on recalled topology (J-TOP2). Named `sorry`. |
| Lemma W | Proved (one line). Grid-checked. |

## 9. Strictly smaller open statements

1. **(S2-box)** In the M1 box, the compact passage `C` satisfies A5' (i) to (iv). It must keep
   `L~` without being near the identity.
2. **(S2-sum)** `sup_N |sum_{n<N} kappa_n| <= K`: the compact-phase dressed jumps have bounded
   partial sums. With the J-E coboundary `sorry`, this gives A6-weak.
3. **(A6)** An exact integral `L~ = L + O(S^-3)` of the planar return map, or a proof that none
   exists. The second would close this route in the negative.
4. **(A4)** Invariant graphs for one autonomous map on each level, with the regularity `l` and
   the constants. Inputs: twist `d Dphi/dG` (J8') and the `C^l` size of the remainder.
5. **(J8', J4)** The swept-angle twist and the ratio `U/F` of the two excursion integrals, proved
   to the order Moser needs.
6. **(J-TOP2)** References for the two recalled theorems behind Lemma NS, read and checked.

## 10. Checks run

- `uv run chemlean three_bodies/leaves/r2-g2-m1-assembly-with-s2-interface.chem.py`:
  "not finished (20 theorems; resting 5 on sorry)". 15 theorems pass on exact arithmetic.
- `--sorries` on the same file lists exactly five: Lemma T, Lemma NS, A4, A6 and A5'.
- I did not run `--sorries` on `general_theorem.chem.py`, the full tests or ruff. The task said
  not to run the full tests or ruff. This file changes no other file.
