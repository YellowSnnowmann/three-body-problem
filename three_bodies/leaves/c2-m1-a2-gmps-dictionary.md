# c2-m1-a2: a dictionary from the GMPS regime to S1, turns, margins and NOHIT(d)

Node M1 of `LEAF_B.md`, strategy A (pin the planar counterexample for unequal inner masses).
Program: [c2-m1-a2-gmps-dictionary.totum.py](c2-m1-a2-gmps-dictionary.totum.py). It checks 15 claims of exact
algebra and lists 5 named `sorry`s (run `uv run totum --sorries` on it).

## Status

**proved-conditional for (a), (b), (d). (c) is split: the part M1 needs is proved-conditional, the part as
worded is reduced to one named statement that GMPS do not give.**

| Part | Verdict |
| --- | --- |
| (a) nearest pair is {0,1} for all time | proved-conditional on the uniform control `U` below |
| (b) `|q0 - q1|` in `[c1 L0^2, c2 L0^2]`, so NOHIT(d) for `d <= c1 L0^2` | proved-conditional on `U` (the upper end needs less, but still `|W| <= w`, `G >= Theta - L` and continuity in time; see section 3) |
| (c) both crossings of S1 between consecutive apocentres | **not established as worded: it needs a new hypothesis (SEC) that GMPS do not give, and no proof or refutation of it is offered.** Corrected form (c') below is proved-conditional. The strong form (c) is reduced to `SEC`. |
| (d) `E < 0`, planar, outside every polar band | proved (the sign and planarity are read from the statement; the band arithmetic is checked) |

The corrected statement (c') is enough for strategy A. It says that the orbits of `X` with an unbounded
symbol have infinitely many trips beyond S1, all with the same inner pair, and that `u_n` goes to 0 along a
subsequence of them.

## Joins made by reading, and sources

Source: Guardia, Martin, Paradela, Seara, *Hyperbolic dynamics and oscillatory motions in the 3 body problem*,
arXiv:2207.14351v1 (called GMPS). I downloaded the PDF and read its text in this task.

| Part of GMPS | Status |
| --- | --- |
| Abstract, section 1 (Theorems 1.1, 1.3, 1.4), section 2 (outline) | **read** |
| Section 3 (coordinates, Hamiltonians (5) to (20), Remark 3.1) | **read, all** |
| Section 4.1 (Lemma 4.1, the unperturbed homoclinic) | **read** |
| Section 4.2 (Prop 4.2, Theorem 4.3) and 4.3 (Theorem 4.5, Prop 4.6, Theorem 4.7) | **statements read.** Proofs (sections 7 to 9, appendix C) **not read** |
| Section 5.1 (McGehee coordinates), 5.2 (Theorems 5.2, 5.4) | **statements read.** Proofs (sections 10, 11) **not read**, except the statement of Lemma 11.1 and the head of section 10.2 |
| Section 6 (return maps, Theorems 6.1, 6.3, Props 6.4, 6.5) | **read, all.** Proofs of 6.4, 6.5 (section 12) **not read** |
| Sections 7 to 12, appendices A to C | **not read** |

Repo files: `LEAF_B.md`, `leaves/ROUND2.md` (rank list), `fact_what_is_left.totum.py` (lines 1 to 40 and 190 to
470: S1, C, the spin lemma), `m2-turn-margin-formula.md` (read), the corrected K6 in
`r2-g4-ledger-K6-...md` section 8 (read), `m1o-quadrupole-secular-classification.md` item (G) (read),
`c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.totum.py` (head read), `notes/5-...md` section 2c (read).
No literature other than GMPS was used. No float is used anywhere.

Joins that no program checks:

* **U (uniform control).** For every orbit of `X`, for all time: `|eta|, |xi| <= rho Theta^(-3/2) + C Theta^(-3) ln Theta`,
  `|L - L0| <= eps L0`, and the scaled far radius `r_tilde >= G^2/4` with `G = Theta - L + eta xi >= Theta - 3`.
  Reading: Theorem 4.3 (36) gives the closeness of the manifolds to the unperturbed ones on `u` in a fixed
  interval. Section 5.1 gives `L - L0 = (x^2 - y^2)/(2 nu) + ...` near infinity. Section 6 builds `X` from
  points of `Q_delta` whose whole orbit returns near the homoclinic channels. That the whole flow orbit between
  two sections stays that close is "continuity on a compact stretch, `delta` small". It is the standard step. The
  paper's proof of it (sections 7 to 12) was **not read**. Named `sorry` `x_orbits_stay_uniformly_in_the_regime`.
* **LS (large symbol).** An orbit of `X` whose symbol is large at some return has a far excursion
  (`R_max >= B` for any `B`, once the symbol is large enough). By Theorem 5.4 and Prop 6.4 (`H_n -> {p = 0}`),
  and the continuity of the flow along an orbit of `W^s(E_inf)`, where `R -> infinity`. Named `sorry`
  `a_large_symbol_means_a_far_excursion`.
* **SEC (section beyond S1).** `Sigma_1` can be put at a radius beyond the repo's S1. **Not in GMPS.** Section 4.
* **REPO.** The `R''` sandwich beyond S1, the jacobi split and the tide bound are used as stated in the repo
  files above (read, joined by reference). Named `sorry` `repo_far_body_lemmas`.
* **THM.** GMPS Theorems 1.3 and 1.4 as stated (read). Named `sorry`.
* **Scaling.** `x -> s x`, `t -> s^(3/2) t` takes solutions to solutions and sends `E -> E/s`. Used to move to
  the repo's `d`.

## 1. The regime in plain words

Bodies `q0, q1` (masses `m0 != m1`) form the inner pair. Body `q2` (mass `m2`, any) is far. In units with
`G = 1`, the Jacobi coordinates are `Q1 = q1 - q0` and `Q2 = q2 - (m0 q0 + m1 q1)/(m0 + m1)`
(GMPS section 3.1). Then, with `sigma0 = m1/(m0 + m1)` and `sigma1 = m0/(m0 + m1)`:

    q2 - q0 = Q2 + sigma0 Q1,        q2 - q1 = Q2 - sigma1 Q1.

Write `rho = |Q1|` (the pair distance) and `r = |Q2|` (the far distance, called `R` in the repo). GMPS rescale
(section 3.1, after (6)):

    rho_tilde = mu1 m0 m1 rho,     r_tilde = kappa r,     kappa = mu2 m2 (m0 + m1),
    1/mu1 = 1/m0 + 1/m1,           1/mu2 = 1/(m0 + m1) + 1/m2.

The pair has Delaunay actions `L` (the square root of the axis in these units) and `Gamma`. The Poincare
variables are `eta = sqrt(L - Gamma) e^(i phi)`, `xi = conj(eta)` (15). The far body has angular momentum `G`
and the total angular momentum `Theta = G + Gamma` is conserved. The eccentricity is `e^2 = 1 - Gamma^2/L^2`
and `Gamma = L - |eta|^2`.

GMPS fix the energy `-nu/(2 L0^2) < 0` with `L0` in `[1/2, 2]`, and take `Theta >= Theta*` large. Then
`eta0 = xi0-bar` is in the disc `|eta0| <= rho_* Theta^(-3/2)` (Prop 4.2, Theorems 4.3, 4.5, 4.7). The far body
moves on a near-parabola with pericentre `G^2/2` in `r_tilde` (Lemma 4.1: `r_hat_h(0) = 1/2`, `r_tilde = G0^2 r_hat`,
`G0 = Theta - L0 + eta0 xi0`).

The invariant set `X` of Theorem 1.4 is homeomorphic to `N^Z x T`, with the shift on `N^Z`. Theorem 1.3 puts
`OS` and `B` (and `PE3`, `HE3`) in `X`-type sets for all past/future combinations. The proof (end of section
6.2): a bounded symbol sequence gives a bounded orbit, and an unbounded one gives `limsup R = infinity`
because "the larger the symbol, the closer to infinity". The orbit visits a fixed neighbourhood of the
homoclinic channel at every return, so `liminf` stays finite.

**Mass hypothesis.** Everything needs `m0 != m1`. The constant `N3` in (35) is proportional to `m1 - m0`
(it is the octupole term). The abstract and Theorem 1.3 state `m0 != m1`. For `m0 = m1` GMPS say nothing.
So nothing here covers an equal inner pair.

## 2. (d) first: energy, plane, polar band

**(d1) `E < 0`.** The energy is fixed at `-nu/(2 L0^2)` in the scaled Hamiltonian (16). The map to the real
Hamiltonian is a symplectic scaling and a positive factor on time (section 3.1), so the sign is kept. GMPS say the
motions of Theorem 1.3 have negative energy (section 1.1). Read.

**(d2) Planar.** The problem of GMPS is the planar 3-body problem (abstract). Every orbit of `X` is a coplanar
solution of the spatial problem. Both spins point along the same axis: `Gamma = L - |eta|^2 > 0` (as `L >= 1/2`
and `|eta|` is tiny) and `G = Theta - Gamma > 0`. So the mutual inclination is 0 and `cos i = 1`.

**(d3) Outside the band.** Two readings of `Z_delta`.

* By inclination: `Z_delta` is `{cos^2 i <= sin^2 delta}`. A planar orbit has `cos^2 i = 1`. It is outside
  iff `sin^2 delta < 1`, that is for every `delta < pi/2`. Checked:
  `a_planar_orbit_is_outside_every_inclination_band_below_a_right_angle`.
* By the secular constant `h` of `m1o-quadrupole-secular-classification` (G): `Z_delta = {h^2 <= delta^2}` with
  `h = sqrt(1 - e^2) cos i`. In the plane `h^2 = 1 - e^2`. Using `e^2 <= 4 |eta|^2` (checked, section 3 below)
  and `|eta|^2 Theta^3 <= rho^2` (here `rho` stands for `rho_* + C Theta^(-3/2) ln Theta` under `U`, not `rho_*` alone; review fix) it is outside when `Theta^3 (1 - delta^2) > 4 rho^2`. Checked:
  `outside_the_polar_band_when_eta_is_small_enough`. This needs `U` for `|eta|` along the orbit.

**(d4)** `Z_delta` and H's polar band are the same thing only by a hand join (said already in that leaf).
Here the orbit is at `cos i = 1`, far from `i = pi/2`, so it is outside any reasonable band.

## 3. (a) and (b): the nearest pair and the size of the pair

**Eccentricity.** `e^2 L^2 = 2 L N - N^2` with `N = |eta|^2`. For `L >= 1/2` and `N <= 2L` this gives
`e^2 <= 4 N`. Checked. So `e <= 2 |eta|`, and along `X` (under `U`) `e <= 2 rho_* Theta^(-3/2) + O(Theta^(-3) ln Theta)`.

**(b) The pair distance.** The Kepler formula (11) gives `rho_tilde = L^2 (1 - e cos E)`, so
`L^2 (1 - e) <= rho_tilde <= L^2 (1 + e)` (checked). With `L0 (1 - eps) <= L <= L0 (1 + eps)` (part of `U`):

    c1 L0^2 <= |q0 - q1| <= c2 L0^2,
    c1 = (1 - eps)^2 (1 - e_max) / (mu1 m0 m1),     c2 = (1 + eps)^2 (1 + e_max) / (mu1 m0 m1),

and `mu1 m0 m1 = m0^2 m1^2/(m0 + m1)`. Checked: `the_radius_interval_in_units_of_L0_squared`.

*What needs less than `U` (not nothing).* Review fix: the bound below uses a bound `|W| <= w` on the coupling (which is itself a no-close-approach statement, i.e. part of (a)), `G >= Theta - L` (so the bound on `L` is implicit in `L`, closed by continuity of `L(t)` from `L ~ L0`), and it is an upper bound only where the right side is positive. It is not unconditional.  The energy relation (16) at the fixed level reads `nu/(2 L^2) = nu/(2 L0^2) + h + W`,
with `h` the far body's own energy and `W` the coupling. At fixed `G`, `h >= -1/(2 G^2)`. With `W >= -w` this
gives `1/L^2 >= 1/L0^2 - (1/G^2 + 2 w)/nu`, an upper bound for `L`, by energy conservation alone. Checked:
`the_pair_energy_alone_bounds_L_from_above`. So the upper end `c2` holds for every orbit on the level. The
lower end needs `h` not large and positive. That is what `U` supplies (Theorem 4.3 gives `|Lambda*| <= C Theta^(-6)`
on the global legs, and `L - L0 = (x^2 - y^2)/(2 nu)` near infinity).

**(a) Nearest pair.** By the triangle inequality each of the two other distances is at least `r - sigma rho`
with `sigma < 1`. If `r > 2 rho` it is above `rho`. Checked: `the_pair_is_nearest_when_the_far_body_is_twice_the_pair_size_away`.

In GMPS units `r > 2 rho` reads `r_tilde A > 2 rho_tilde` with `A = mu1 m0 m1/kappa`. Under `U`
(`r_tilde >= G^2/4`, `G >= Theta - 3`, `rho_tilde <= P`) it holds as soon as `(Theta - 3)^2 A > 8 P`. Checked:
`the_far_body_is_twice_the_pair_size_away_for_large_Theta`. With `P = L0^2 (1 + eps)^2 (1 + e_max) <= 5 L0^2 <= 20`
the threshold is `Theta > 3 + sqrt(160/A)`, which depends only on the masses.

**NOHIT(d).** The three distances are the pair distance (at least `c1 L0^2`) and two distances above it. So every
distance is at least `c1 L0^2` for all time, and NOHIT(d) holds for every `d <= c1 L0^2`. The repo's `d` is
met by the scaling symmetry. `STAY` and `NOHIT` are consistent: GMPS orbits have no collision, as `r` stays
large and the pair is near circular (the orbit is in the compact set where Theorem 6.3 is built).

Also from the repo: the repo's `rho` (the bound on the pair distance, `2 rho0`, `rho0 = G (sum m_i m_j)/|E|`) is
above the real pair distance. With the pair near circular, `|E| ~ m0 m1/(2 rho)` and `rho0 ~ 2 rho (sum m m)/(m0 m1) >= 2 rho`.
So the repo's `rho` is at least `|q0 - q1|`. This is a size check, not a theorem here.

## 4. (c) The crossings of S1

### 4.1 What S1 is in GMPS units

The repo (`fact_what_is_left.totum.py`, section 2): `S1 = max(8 rho, 2 C/K)`, `C = 6 K rho + jm^2`, `K = G M`
(with `G = 1`, `K = M = m0 + m1 + m2`). The spin lemma: `jm^2 = (2 Lam^2 + 4 mu12 rho^2 T_bar)/mu2^2`, with `Lam`
the **total** spin, which is `Theta`. So `jm^2 mu2^2 >= 2 Theta^2`.

The unit change: `kappa = mu2 m2 (m0 + m1)` and `mu2 = m2 (m0 + m1)/M` give `kappa = mu2^2 M` (checked). Then

    kappa S1 >= 2 mu2^2 C >= 2 mu2^2 jm^2 >= 4 Theta^2.

Checked: `S1_in_GMPS_units_is_at_least_four_Theta_squared`. The pericentre of the far body is `G^2/2 <= Theta^2/2`
in these units. So **the repo's S1 is at least 8 pericentres out**
(`S1_is_more_than_eight_times_the_parabolic_pericentre`), of order `Theta^2`, as the task said. The reason is
that the repo's `C` uses the total spin with a factor 2, not the instantaneous outer spin.

So the far body always dips below S1 once per cycle: its pericentre `<= Theta^2/2 < S1`.

### 4.2 Where the sections of GMPS sit

`Sigma_1` is `{p = a}` and `Sigma_2` is `{q = a}` in the normal form `(q, p)` of Theorem 5.2, with
`0 < a <= rho`, `delta < a/2` (Theorem 5.4, (59)). Near infinity `x = q + p` to first order (the change
`(q, p) = ((x - y)/2, (x + y)/2)` of (181)), and `r_tilde = 2/x^2`, with `x` rescaled by `K0^(1/3)`,
`K0 = L0^3/(4 nu)` (section 5.1). So the section radius is

    r_Sigma = 2 K0^(2/3) / a^2 (1 + O(a)).

Review fix: the first draft had `K0^(-2/3)` here, which is the wrong way round. Scaling `x = K0^(-1/3) x_s` makes `x' = -K0 x^3 y` into `x_s' = -x_s^3 y_s`, and `r_tilde = 2/x^2 = 2 K0^(2/3)/x_s^2`. `K0 = L0^3/(4 nu)` is of order 1 for fixed masses, so only the constant moves, not the comparison with S1. Also `A` in (53) is the unscaled constant; the scaled one is `A K0^(-2/3)`, again an order-1 factor.

On `Sigma_1` one has `y > 0`, so `x' < 0` and `R` is growing: the orbit leaves the neighbourhood of infinity
outward. On `Sigma_2` it is coming in. Between them the local passage keeps `q + p <= a (1 + small)`, so
**`R >= r_Sigma` along every local passage, and `R_max >= r_Sigma`**. The global leg from `Sigma_2` to `Sigma_1`
passes the pericentre region (`R` near `G^2/2`) and so dips below S1.

### 4.3 What the paper gives and does not give

The normal form has the term `4 A x^2` with `A = Theta^2/8` (equations (53), (54), (181)). The domain of
Theorem 5.2 is `||(q, p)|| < rho`. The paper says "there exists `rho`" and does not track it in `Theta`. The size
that the term `4 A x^2 < 1` allows is `x ~ 1/Theta`, that is `r_Sigma >~ Theta^2`. The same order as `S1 >= 4 Theta^2`.
So the comparison of `r_Sigma` with `S1` is a comparison of two constants of order `Theta^2`, and **the paper
does not decide it**.

Theorem 5.4 holds for any `0 < a <= rho`, so a smaller `a` pushes `r_Sigma` out. But Theorem 6.3 is stated for
"`kappa_tilde` and `delta` small enough" with `a` fixed, and the paper does not say that the set `X` is the
same for another `a`. Whether the construction repeats for a smaller `a` is not read.

**Named statement SEC.** For `Theta >= Theta*` (masses, `L0`), the section `Sigma_1` of Theorem 6.3 can be
chosen with `r_Sigma >= S1(orbit) + 2 rho`. It is the same as `a <= a*(Theta)` with `a*(Theta) ~ c(L0, nu)/Theta`
in the scaling above. Not shown. Named `sorry` `section_radius_exceeds_S1`.

### 4.4 The corrected statement (c')

(c) as worded says: between consecutive apocentres the far body crosses `R = S1` both ways. The pericentre is
below S1 (4.1). So (c) holds iff **both** neighbouring apocentres are above S1. Under SEC it holds for every
excursion, because `R_max >= r_Sigma >= S1`. Without SEC it fails for an excursion with a small symbol.

**(c').** Assume `U`, `LS` and the repo lemmas. For an orbit of `X` with a symbol sequence that is unbounded
as `k -> +infinity`:

1. The orbit has infinitely many excursions with apocentre above any `B`, in particular above `S1`.
2. Each maximal interval on which `R > S1` is one trip. In it `R'' <= -K/(2 R^2) < 0` (repo lemma), so `R` is
   strictly concave there and has exactly one apocentre. A trip ends in a turn.
3. At every turn beyond S1, `R >= S1 >= 2C/K >= 2 h^2/K`, so the motion term is at most `B/(4R)` (checked:
   `at_a_turn_beyond_S1_the_motion_term_is_a_quarter_of_the_kepler_term`) and the tide is at most
   `B/(100 R)` for `R >= 8 rho` (m2-turn-margin-formula, section 3). So
   `0.74 B/R_n <= u_n <= 1.01 B/R_n` (checked: `the_turn_margin_is_between_74_and_101_hundredths_of_the_kepler_term`).
4. Hence `u_n` has `liminf 0` along the trips with `R_n -> infinity` (checked:
   `a_turn_margin_below_e_forces_the_size_above_one_over_e`, which is the K6 sandwich). No common positive margin exists.
5. Trips are separated by stretches that stay in the compact part and keep the pair `{0,1}` nearest, by (a).
   So the "same inner pair on consecutive trips" hypothesis of M1 holds.

For a bounded symbol sequence (the `B+` orbits of Theorem 1.3) `sup R_n < infinity`, so `inf u_n > 0`
(Corollary E of K6). They are consistent with M1 and show nothing against it.

**If SEC fails.** Then some excursions of `X` have apocentre below S1. They make no trip. They sit in node
**S2** (compact stretch between launches, gaps `>= c1 L0^2` by (b)). An orbit all of whose excursions are of this
kind never passes S1 again: node **M0** (no later passage beyond S1). The orbits with a symbol sequence
unbounded forward keep infinitely many trips whatever SEC says, so (c') is not affected.

## 5. What this gives to strategy A, and what it does not

Gives, under `U`, `LS`, REPO, THM, for every unequal inner pair `m0 != m1` and every `m2 > 0`, `Theta >= Theta*`:

* An orbit of `X` with `m0 != m1`, planar, `E < 0`, no hit, nearest pair `{0,1}` for all time, outside every
  polar band, with infinitely many trips beyond S1 on the same pair and `inf u_n = 0`. So **M1 read as "a common
  positive margin follows from the same pair on consecutive trips" is false for every unequal inner pair
  (outside the band, in the plane).** That is the content of the dictionary for the margin.
* The orbit is of kind O (`limsup = infinity`, `liminf < infinity`), the third kind of the classification. So it is
  no counterexample to the existence of a decision for D. It says that M1 needs "bounded" as a hypothesis.
  Under "bounded" the margin is automatic (K6), and M1 is then the question of whether bounded orbits
  stay bounded: the radius bound R, which is open.
* Bounded orbits `B+` in the same set also exist (Theorem 1.3, `B`). They have a common margin. Nothing here
  separates them from the oscillatory ones near the horseshoe. That separation (every open set meeting `X`
  contains both fates) is the next lemma of strategy A and is not proved here.

Does not give:

* Nothing for equal inner masses. The octupole constant `N3 ~ (m1 - m0)` vanishes and GMPS's construction needs it.
* No rational start. `X` is a Cantor-type set. Whether it contains a rational point is not shown (see `notes/5`).
* No quantitative `Theta*`. The paper says "large" and the proof constants are not given.

## 6. Where the task's text needed a correction

1. (c) as worded is not a theorem of GMPS. It needs SEC (section 4.3). The weaker (c') is what M1 needs.
2. "S1 computed from the orbit's own C (which contains the outer angular momentum)": `C` contains the total
   spin `Theta` through the spin lemma, with the crude factor 2. It is not the instantaneous outer spin.
   Even so `S1 >= 4 Theta^2` in GMPS units. The conclusion "order `Theta^2`" is right.
3. "`|eta0|, |xi0| <= rho Theta^(-3/2)`" is the domain of the base orbit. Along the orbit `eta` moves by
   `O(Theta^(-3) ln Theta)` on the global leg (Theorem 4.3 (36)). So `U` has the extra term.
4. The set `X` is for `P^M`, the `M`-th iterate. The flow orbit passes `M + 1` local passages per period of the
   shift. Only the last one carries the free symbol. The others stay in strips near the channel.

## 7. Sorries listed by the program

* `x_orbits_stay_uniformly_in_the_regime` (`U`): proof in sections 7 to 12 of GMPS, not read.
* `a_large_symbol_means_a_far_excursion` (`LS`): follows from continuity. Not written out.
* `section_radius_exceeds_S1` (`SEC`): not in GMPS. The one real gap in (c).
* `repo_far_body_lemmas`: joined by reference to the repo files.
* `the_theorems_one_three_and_one_four_of_gmps`: the statements of GMPS, read.
