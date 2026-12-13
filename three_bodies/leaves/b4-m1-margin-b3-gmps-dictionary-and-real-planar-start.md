# b4-m1-margin-b3-gmps-dictionary-and-real-planar-start

Group `m1-margin` (M1 outside H, and c1/c2). Inventory residual covered: **m1-margin-r15**
("real planar start"). Serves the parent `c2-m1-a3-fixed-pair-oscillatory-orbit-exists` and
the c2 verdict ([CORE-c2-m1.md](CORE-c2-m1.md)). Program:
[b4-m1-margin-b3-gmps-dictionary-and-real-planar-start.chem.py](b4-m1-margin-b3-gmps-dictionary-and-real-planar-start.chem.py).

This revision re-founds the two analytic inputs on the sibling leaves that extracted them from
the source: **U** on [b4-m1-margin-b1](b4-m1-margin-b1-gmps-uniform-control-u.md) (residual
`m1-margin-r10`) and **LS** on [b4-m1-margin-b2](b4-m1-margin-b2-gmps-symbol-size-ls-and-sec.md)
(residual `m1-margin-r11`). The earlier version of this leaf carried U and LS as bare `sorry`s;
they are now GMPS reads with named residuals. U's far-body floor is b1's open residual (J-CA),
which b1 records as open at the closest approach; this leaf reads the same step as a GMPS
section 4.1/6.2 join (section 5). Either way it is not closed.

## Status

**proved-conditional, strict closure not met.** Conditional on **U** (supplied by b1), **LS**
(supplied by b2), the statements of GMPS Theorems 1.3 and 1.4, the repo trip/turn structure,
the a1 turn sandwich, planarity, and one symbol-sequence choice, this leaf proves:

* **(a)** the nearest pair is `{0, 1}` for all time;
* **(b)** the pair size is in `[c1 L0^2, c2 L0^2]` (scaled; `c1 = (27/64)/(mu1 m0 m1)`,
  `c2 = (125/64)/(mu1 m0 m1)`), so `NOHIT(d)` holds for `d <= c1 L0^2`, and scaling gives any
  prescribed `d > 0`;
* **(d)** `E < 0`, planar, outside every inclination band `Z_delta` with `delta < pi/2`, and
  outside the secular band `Z_delta = {h^2 <= delta^2}` once `4 rho^2 < (1-delta^2) Theta^3`
  (`rho` the fixed GMPS Theorem 5.4 constant; section (d));
* **(c')** (the corrected crossing statement M1 needs; the strong (c) needs the extra hypothesis
  `SEC`) an orbit of `X` with a forward-unbounded symbol has infinitely many trips beyond `S1`,
  all on the pair `{0, 1}`, and `liminf u_n = 0`;

and concludes **a real planar start** with `m0 != m1`, `E < 0`, `NOHIT(d)`, the same nearest
pair at every turn, `limsup R_n = infinity` and `liminf R_n` finite.

The two remaining conditionalities, named exactly:

1. **The GMPS reads.** U is b1's black box over its three steps: (A) the scattering-domain bound
   `the_pair_variables_stay_in_the_scattering_domain` (read from GMPS), (B) the action reset
   `the_pair_action_is_reset_at_every_return` (read from GMPS), and the open far-body floor (J-CA)
   `the_far_body_stays_beyond_theta_squared_over_sixteen`, which b1 records as open at the closest
   approach `u = 0` and this leaf reads as a GMPS §4.1/§6.2 join. LS rests on b2's reads (GMPS
   Lemma 11.1, Theorem 5.4(1) and Proposition 6.4 among them). Each is a step no program can
   check. Nothing rests on a proof text of GMPS sections 7 to 12 or the appendices that this leaf
   did not itself read.
2. **Effectiveness.** Every GMPS threshold is existential ("`Theta* >> 1`", "`rho_* << 1`",
   "`M` large enough"). No numeric `Theta*` is printed, so no exact start is decided. This is the
   `c2-m1-a5` obstruction, not a failure of the dictionary.

So the honest output is `(N)` for **real** unequal-mass starts, not for rational ones.
`strict_closed = false`.

## The lemma, stated exactly

Data. Rational masses `m0 != m1`, `m2 > 0`, `G = 1`, energies fixed at
`K = -nu/(2 L0^2)` with `L0 in [1/2, 2]`, total angular momentum `Theta >= Theta*` large, and
the planar problem. `q = q1 - q0`, `Q = q2 - (m0 q0 + m1 q1)/(m0 + m1)`, `R = |Q|`.
`X` is the invariant set of GMPS Theorem 1.4 (a hyperbolic set conjugate to `N^Z x T`).
Scaled pair radius `rho~ = mu1 m0 m1 |q|`, `1/mu1 = 1/m0 + 1/m1`; scaled far radius
`r~ = kappa R`, `kappa = mu2 m2 (m0+m1)`. Repo side: `S1` is the section of `fact_what_is_left`,
`u_n = I(t_n) - E` the margin at turn `n`, `R_n` the turn radius.

**U** (b1). There are `0 < c1 <= c2` and `Theta_U` such that for every orbit of `X` and all real
`t`: `c1 L0^2 <= rho~(t) <= c2 L0^2` and `r~(t) >= 2 kappa rho~(t)/ (mu1 m0 m1)`, i.e.
`|Q(t)| >= 2 |q(t)|`, with `c1 = (27/64)/(mu1 m0 m1)`, `c2 = (125/64)/(mu1 m0 m1)`.

**LS** (b2). There are increasing `r_-, r_+ : N -> (0, inf)` with `r_-(n) -> infinity`, and the
apocentre on the `n`-th return of an orbit of `X` with symbol sequence `omega` lies in
`[r_-(omega_n), r_+(omega_n)]`.

## Sources, and whether they were read

Read directly for this leaf, from the local `pdftotext` copy of arXiv:2207.14351v1 at
`/home/ubuntu/gmps-src/gmps.txt` (7597 lines):

| Part of GMPS | Status |
| --- | --- |
| Section 2.2 to 2.6 (the outline; the two time scales; the isolating block) | **read** |
| Section 3.1 (Jacobi coordinates, eq (5)), 3.2 (Poincare, the Hamiltonian (16), `G = Theta - L + eta xi`) | **read** |
| Section 4.1 (Lemma 4.1, the homoclinic parameterization (23), `r~ = G0^2 rhat_h(u)`, eq (22) radial equation) | **read, all** |
| Section 5.1 (McGehee `r~ = 2/x^2`, `L = L0 + (x^2-y^2)/(2 nu)+O2`, `A > Theta^2/16`), 5.2 (Theorem 5.2, Theorem 5.4(1) `q^{1+Ca} <= p1 <= q^{1-Ca}`) | **read, all** |
| Section 6.1 (the return map), 6.2 (Theorem 6.1, Theorem 6.3, Propositions 6.4 and 6.5, the paragraph after Proposition 6.5 on bounded and unbounded symbols) | **read** |
| Sections 7 to 12 and Appendices A to C | **not read** |

Also read: the sibling leaves [b4-m1-margin-b1](b4-m1-margin-b1-gmps-uniform-control-u.md),
[b4-m1-margin-b2](b4-m1-margin-b2-gmps-symbol-size-ls-and-sec.md),
[b4-s2-tail-b4-algebraic-gmps-complete-source](b4-s2-tail-b4-algebraic-gmps-complete-source.md)
(the leaf that calls U's outer half open), [b4-m1-margin-local-08](b4-m1-margin-local-08-gmps-control.md),
[c2-m1-a2](c2-m1-a2-gmps-dictionary.md), [c2-m1-a3](c2-m1-a3-fixed-pair-oscillatory-orbit-exists.md),
[CORE-c2-m1.md](CORE-c2-m1.md), `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`.

Quote-only sources: Wig90 (inside GMPS Theorem 6.1) and the GMPS-cited parabolic-manifold and KAM
references. Nothing here rests on an unread proof. No float decides anything.

## (d) Energy, plane, and the polar band

**`E < 0` (read).** The scaled Hamiltonian fixes the level `K = -nu/(2 L0^2) < 0` (GMPS (16)).
The symplectic scaling back to the real variables is positive on time and does not change the
sign, so every orbit of `X` has negative energy (GMPS, after Theorem 1.3, read).

**Planar (read + join).** GMPS work in the planar problem (section 3: `q_i in R^2`). The planar
subset is the zero set of the `3 x 3` minors of the centred `6 x 3` data; it is flow-invariant
because every acceleration `sum_j G m_j (q_j-q_i)/|q_j-q_i|^3` of coplanar data lies in the same
plane. So `X` is planar; the ODE half is the named join `planarity_is_flow_invariant`.

**Outside every polar band.** Inclination reading `Z_delta = {cos^2 i <= sin^2 delta}`: a planar
orbit has `cos^2 i = 1`, outside for every `delta < pi/2` (checked:
`a_planar_orbit_is_outside_every_inclination_band_below_a_right_angle`). Secular reading
`Z_delta = {h^2 <= delta^2}` with `h = sqrt(1-e^2) cos i`: in the plane `h^2 = 1 - e^2`, and from
`e^2 L^2 = 2 L N - N^2` with `L >= 1/2`, `0 <= N <= 2L` one gets `e^2 <= 4N` (checked:
`the_eccentricity_is_at_most_twice_the_poincare_modulus`); with U's `N Theta^3 <= rho^2` (the
fixed GMPS Theorem 5.4 small constant `rho`, not the pair radius), this
gives `e^2 <= 4 rho^2 / Theta^3 < 1 - delta^2` once `4 rho^2 < (1 - delta^2) Theta^3` (checked:
`outside_the_polar_band_when_the_poincare_modulus_is_small`). The two readings coincide only by a
hand join already recorded in a2; either way the orbit is far from `i = pi/2`.

## (a) The nearest pair for all time

The two outer gaps are `q2 - q0 = Q + sigma0 q` and `q2 - q1 = Q - sigma1 q`, with
`sigma0 = m1/(m0+m1)`, `sigma1 = m0/(m0+m1)`, `sigma0 + sigma1 = 1`, `sigma0, sigma1 in (0,1)`.
If `R >= 2 r`, `r = |q| > 0`, then by the triangle inequality
`|q2-q0| >= R - sigma0 r > r` and likewise `|q2-q1| > r` (checked:
`the_other_gap_exceeds_the_pair_when_the_far_body_is_twice_as_far`). Under U, `R >= 2 r` for all
`t`, so `{0, 1}` is the nearest pair **for all time**.

The quantitative version (b1's route): in GMPS units `|Q| = r~/kappa`,
`|q| = rho~/(mu1 m0 m1)`, the far-body pericentre gives `r~ >= G^2/2 - O(Theta^{-2}) >=
Theta^2/16`, and `rho~ <= (125/64) L0^2`; then `R >= 2|q|` follows once
`Theta^2/16 >= 2 kappa (125/64) L0^2/(mu1 m0 m1)` (checked:
`the_pericentre_threshold_gives_the_ratio`).
The threshold depends only on the masses and `L0`; it is uniform in `t` and in the symbol.

## (b) The pair size and NOHIT

Kepler's formula (GMPS (11)) in scaled units is `rho~ = L^2 (1 - e cos E)`. On `X`, U gives
`L in [L0(1-eps), L0(1+eps)]` with `eps = 1/4` (the normal form `L = L0 + (x^2-y^2)/(2 nu) + O_2`
on the fixed neighbourhood, GMPS 5.1) and `e <= e_max = 1/4` (from `e^2 <= 4N` above). Then

    (27/64) L0^2 <= rho~ <= (125/64) L0^2

checked by `the_pair_distance_lies_between_the_two_ends` and, in exact fractions,
`the_pair_size_constants_are_27_and_125_over_64`. Dividing by `mu1 m0 m1` gives a2's `c1, c2`;
they depend on the masses, `L0` and the section data, not on `t` and not on the symbol.

**NOHIT.** By (a) each outer gap exceeds `|q|`, so all three gaps are at least `c1 L0^2 > 0` for
all time. Hence `NOHIT(d)` holds for every `d <= c1 L0^2`. For an arbitrary prescribed `d > 0`,
apply the scaling `x -> s x`, `t -> s^{3/2} t` with `s = d/(c1 L0^2)`: gaps scale by `s`, energy
scales as `E -> E/s`, so the sign of `E` is kept (checked: `the_scaled_energy_keeps_its_sign`,
`the_floor_scales_to_the_hit_distance`). So the quantifiers read: **for every `d > 0` and every
unequal inner pair there is such a start.**

## (c') The crossings, corrected

The strong (c) ("both crossings of `S1` between consecutive apocentres") needs the extra
hypothesis `SEC`, a section radius beyond `S1` that GMPS do not state (a2 section 4). It is not
used here. The corrected statement M1 needs is:

> **(c').** Assume U, LS, the GMPS statements, and the repo trip/turn structure. For an orbit of
> `X` whose symbol sequence is unbounded forward:
> 1. infinitely many excursions have apocentre above any `B`, in particular above `S1`;
> 2. each maximal interval with `R > S1` is one trip, `R'' <= -K/(2R^2) < 0` there, so it has
>    exactly one apocentre, a turn;
> 3. at every turn beyond `S1`, `R >= 8r`, and the a1 sandwich gives
>    `(275/686) B <= u_n R_n <= (345/343) B`;
> 4. hence `liminf u_n = 0` along the trips with `R_n -> infinity`; no common positive margin
>    exists.

*Proof of 1.* By LS, the apocentre on the `n`-th return is at least `r_-(omega_n)`, and
`r_-(n) -> infinity`; choose `omega_n` unbounded. *Proof of 2.* Repo lemma. *Proof of 3.*
`S1 >= 8 rho~ >= 8 r`; the sandwich is a1. *Proof of 4.* Take `R_n -> infinity` and apply
`a_far_turn_margin_below_e_for_a_large_turn_radius`: `u_n <= (345/343) B/R_n <= m` for any `m > 0`
once `R_n` is large.

**What is lost without `SEC`.** Only the claim that *every* excursion of `X` crosses `S1`.
Unbounded-symbol orbits still do, so (c') and the M1 counterexample are unaffected (a2 section
4.4, local-08 section 4).

## 5. U's outer half: the b1-versus-b4-s2-tail disagreement, discussed

The earlier version of this leaf and
[b4-s2-tail-b4-algebraic-gmps-complete-source](b4-s2-tail-b4-algebraic-gmps-complete-source.md)
both call the outer half of U (there named **J-PAR**: `G_o(t) >= Theta/2`, `e_o(t) <= 1/2` for
all `t`) an **open** estimate, on the ground that GMPS Propositions 6.4 and 6.5 are statements
about the return map on a section and carry no Euclidean inter-body distance. That ground is
**correct**: Props 6.4 and 6.5 constrain `Psi~` as a map of `(p, tau, z)` and yield nothing about
`R`.

*What b1 actually carries.* b1 does **not** carry a join named
`pair_variables_are_uniform_over_all_time` (nor `J-leg`); those names are this leaf's. b1's floor
residual is the named `sorry` `the_far_body_stays_beyond_theta_squared_over_sixteen`, its **(J-CA)**,
and b1 states that this is a **genuine open estimate**, *not* a reading of a published theorem: the
invariant-manifold graph parameterization of GMPS Theorem 4.3 is stated only for `u in (u1, u2)`,
`u1 > u2 > 0`, and, by the paper's own remark, fails at `u = 0`, which is exactly the far body's
closest approach (`rhat_h` is minimal at `u = 0`). b1's own words: the published estimates "stop
exactly at the one place where a pericentre bound must be read", and "this is a gap in effectiveness
and at `u = 0`, not in time". So b1 and this leaf agree on the **substance** -- the outer half of U
is not closed -- and disagree only on the label: b1 calls the missing step an open estimate at the
closest approach, while this leaf has read the same step as the channel bound plus the section-6.2
shadowing paragraph. The residual is one and the same open step; it is not discharged here.

*What GMPS sections 4.1 and 6.2 do and do not give.* Lemma 4.1 gives the unperturbed homoclinic
manifold explicitly (GMPS (23)):

    r~ = G0^2 rhat_h(u),   rhat_h(u) = r0(tau(u)) = (1/2)(tau(u)^2 + 1) >= 1/2,   G0 = Theta - L0 + eta0 xi0,

and the perturbed parameterizations (30) keep `r~ = G0^2 rhat_h(u)` *exactly*, with the perturbation
in the other components; so the **manifold** lies at `r~ >= G0^2/2 >= Theta^2/8` for `L0 <= 2` and
`|eta0 xi0|` small. The paragraph after **Proposition 6.5** (GMPS section 6.2, read) says an orbit
whose symbol sequence is unbounded both ways "keeps visiting for all forward and backward times a
fixed neighborhood of the homoclinic channel"; a bounded symbol gives a bounded orbit. This bounds
the **orbit** only up to an *unspecified* neighborhood of the manifold, so it does not by itself give
a numeric floor `r~ >= c Theta^2` (b1's `c` is `1/16`) at every real `t`: that step is the join. The
outer half of U is therefore a **read of GMPS §4.1/§6.2 conditional on one join**, and the honest
status is unchanged: not strict closure. This leaf uses U as b1 supplies it; it does not re-derive
the join and it does not claim that §4.1/§6.2 close b1's (J-CA).

## The real planar start, and the two limits

Take `omega in N^Z` whose forward part is unbounded and also repeats one fixed symbol `c`
infinitely often, with `c` chosen so that `r_-(c) > S1` (possible because `r_-(n) -> infinity`).
The shift `N^Z` contains every sequence (Theorem 1.4), so the corresponding orbit `x(omega)` of
`X` exists. It is:

* **real** (a point of the invariant set of a real flow, not shown rational);
* **planar** (`X` is planar, section (d));
* **`E < 0`** (section (d));
* **`NOHIT(d)`** after the scaling of section (b);
* with **the same nearest pair `{0,1}` at every turn** (section (a));
* **`limsup R_n = infinity`**: unbounded symbols give apocentres `>= r_-(omega_n) -> infinity`;
* **`liminf R_n` finite**: the repeated symbol `c` gives turns with apocentre
  `<= r_+(c) < infinity` infinitely often; and `r_-(c) > S1` makes each of them a real turn.

The two limits are one named join, `the_symbol_sequence_choice_realises_both_limits`. Note that a
finite `liminf R_n` genuinely needs LS: without knowing that a bounded symbol reaches beyond `S1`,
all turns could belong to large symbols (a3 section 4).

## What this gives to M1

Since `limsup R_n = infinity`, item 4 of (c') gives `liminf u_n = 0`: the start has the same inner
pair at every time, lies outside the polar band, has `E < 0` and `NOHIT(d)`, and there is no
common positive margin. So **M1 read as "same pair on consecutive trips outside the band implies a
common positive margin" is false over the reals, for every unequal inner pair** (GMPS requires
`m0 != m1`; the octupole `N3` in (35) vanishes otherwise). The start is *not* a counterexample to
a decision for `D`: it is not rational and is of kind `O`.

What remains open on this route, exactly: (i) U's outer-half floor, b1's open estimate (J-CA)
`the_far_body_stays_beyond_theta_squared_over_sixteen` (the closest-approach gap at `u = 0`, which
this leaf reads as a §4.1/§6.2 join); (ii) no rational start; (iii) equal inner
masses (outside GMPS); (iv) the effective `Theta*`; (v) `SEC`, needed only for the strong (c).

## Joins made by reading (no program checks them)

| Join | Content | Where | Sorry |
| --- | --- | --- | --- |
| `U` | the pair annulus and the far ratio, all `t` | b1 (`gmps-uniform-control-u`): GMPS Thm 4.5 (44), 4.7 (51), sec 5.1, Lemma 4.1, (20), (23), Thm 4.3; b1's open floor residual (J-CA) `the_far_body_stays_beyond_theta_squared_over_sixteen` | `U_from_b1_uniform_control` |
| `LS` | symbol size to apocentre size, `r_-(n) -> infinity` | b2 (`gmps-symbol-size-ls-and-sec`): GMPS Lemma 11.1, Thm 5.2 + 10.2, Thm 5.4(1), Prop 6.4 | `LS_from_b2_symbol_size` |
| `THM` | GMPS Theorems 1.3 and 1.4 | GMPS section 1 | `gmps_theorems_one_three_and_one_four` |
| `TRIP` | `R'' < 0` beyond `S1`; one apocentre per trip; `R >= 8r` | `fact_what_is_left`, `the_end_state` | `the_trip_and_turn_structure_of_the_repo` |
| `SAND` | `(275/686) B <= u R <= (345/343) B` at a far turn | b4-m1-margin-a1 | `the_turn_sandwich_of_a1` |
| `PLAN` | coplanar data stay coplanar | ODE half of the planar subset | `planarity_is_flow_invariant` |
| `SYM` | one sequence gives both limits | shift `N^Z` plus LS | `the_symbol_sequence_choice_realises_both_limits` |

The program checks the exact arithmetic of (a), (b), (d), the scaling and the margin limit. It
does **not** check any of the seven joins. U's row is the one a reader should look at: b1 supplies
it from GMPS §4.1/§5/§6 except for the floor residual (J-CA), which b1 records as an open estimate at
the far body's closest approach and this leaf reads as a §4.1/§6.2 join; either way it is the leaf's
one genuine open step (section 5).

## What is *not* claimed

* No rational start. `X` is a Cantor-type set; membership of a rational point is open both ways
  (negative-01, c2-m1-a5).
* No effective `Theta*`. Every GMPS threshold is existential, so no exact start is decided.
* No equal inner masses: `m0 != m1` is required by GMPS (`N3 = 0` at equality).
* No strong (c): it needs `SEC`, which GMPS do not supply.
* No closure of M1. This leaf closes the *dictionary-to-start* assembly conditional on U and LS;
  it does not discharge them, and it does not claim U's outer-half floor.

## Checks

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-b3-gmps-dictionary-and-real-planar-start.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-b3-gmps-dictionary-and-real-planar-start.chem.py
```

Both print `done`, then:

```
three_bodies/leaves/b4-m1-margin-b3-gmps-dictionary-and-real-planar-start.chem.py: not finished
  (18 theorems; resting 8 on sorry, 10 on assumptions)
```

`--sorries` lists the seven named steps of the table above (`U_from_b1_uniform_control`,
`LS_from_b2_symbol_size`, `gmps_theorems_one_three_and_one_four`,
`the_trip_and_turn_structure_of_the_repo`, `the_turn_sandwich_of_a1`, `planarity_is_flow_invariant`,
`the_symbol_sequence_choice_realises_both_limits`), all waiting on the single assembly theorem
`the_gmps_dictionary_and_a_real_planar_start`. Exit code 0 for both. The ten theorems resting on
assumptions are the nine `given`/`example` arithmetic checks and the assembly;
`the_pair_size_constants_are_27_and_125_over_64` rests on nothing but its own numbers. `uv run ruff
check` and `uv run ruff format --check` pass on the program. No theorem is false; no float literal
appears; nothing here modifies `general_theorem.chem.py` or chemlean.
