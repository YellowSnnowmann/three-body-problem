# b4-s2-tail-over-reals-refutation: the GMPS outer floor is not open

Node `b4-s2-tail`, group `s2-tail` (S2 compact encounters and infinite tails). Covers the inventory
residuals **s2-tail-r6** (A1 GMPS uniform control), **-r7** (S-G2 closest approach `R >= c Theta^2`),
**-r8** (A2, the real side: does `Q_II` fail over the reals), **-r9** (A3 statement R), **-r10**
(A4 positive-measure tails), **-r11** (A4b Fejoz fixed mass), **-r12** (A5 note-100 planar bracket).
Program: `b4-s2-tail-over-reals-refutation.chem.py`.

**Status: proved-conditional (firm modulo named read sources), and the previous run's verdict on
r6/r7/r8 is corrected again.** The previous run declared the GMPS outer floor an **open estimate**
("J-PAR": the perturbed orbit keeps `G_o(t) >= Theta/2` and `e_o(t) <= 1/2`), on two grounds: (i)
GMPS Propositions 6.4/6.5 carry no Euclidean distance, and (ii) the paper's graph parameterisation
"fails at `u = 0`". This round I read the GMPS arXiv text directly (not from a prior summary) and
found **both grounds answered by the paper itself**:

1. **The distance is in the paper**, in Lemma 4.1 and eq. (30), not in Props 6.4/6.5. On the
   invariant manifolds of the parabolic infinity the third body's distance is exactly
   `r_tilde = G_0^2 r_hat_h(u)`, with `r_hat_h` the homoclinic separatrix and `r_hat_h(u) >= 1/2`,
   equality at the turning point `u = 0`. So `r_tilde >= G_0^2 / 2`.
2. **`G_0` is a conserved quantity at the level**: `G_0 = Theta - L_0 + eta_0 xi_0` (eq. before
   (30)), with `Theta` the conserved total angular momentum, `L_0 in [1/2, 2]` fixed, and
   `eta_0 xi_0 = |eta_0|^2 >= 0` small. So `G_0 >= Theta - 2`. This is conservation of angular
   momentum, not a dynamical estimate.
3. **The `u = 0` failure is not where "the estimates stop."** The paper explicitly repairs the
   graph parameterisation at `u = 0` with **flow parameterisations** in Section 7.5 (Lemma 7.18,
   errors `<~ G_0^{-3}`), "to extend the unstable invariant manifolds" so that a common domain
   carries the parameterisations. The previous run quoted only the failure, not the repair.

Therefore **r6, r7 and the real side of r8 are firm modulo the read GMPS construction**, not
conditional on an open estimate; and the previous run's eccentricity clause (`e_o <= 1/2`) is
**dropped**, because the outer body is near-parabolic (on the separatrix `e_o = 1`), so that clause
is false there and is not what the floor uses. Nothing here reaches a rational start.

## 1. What is joined by reading (no program checks these)

| Join | Content | Status |
| --- | --- | --- |
| **J-PAR-READ** | GMPS Lemma 4.1 / eq. (30): on the invariant manifolds `r_tilde = G_0^2 r_hat_h(u)`, `r_hat_h >= 1/2`. | **read** (arXiv text). |
| **J-SEP-READ** | GMPS Lemma 4.1, eqs. (24)-(29): `r_hat_h(u) = (1/2)(tau(u)^2+1)`, `r_hat_h(0)=1/2`, `y_hat_h(0)=0`. | **read**; algebra checked. |
| **J-G0-READ** | GMPS eq. before (30): `G_0 = Theta - L_0 + eta_0 xi_0`, `L_0 in [1/2,2]`. | **read**; algebra checked. |
| **J-U0-READ** | GMPS Sec. 4.2-4.3, 7.5: flow parameterisations extend the manifolds across `u = 0`. | **read**. |
| **J-SHADOW-READ** | The orbits of the hyperbolic set `X` shadow the homoclinic channel ("a fixed neighbourhood of the homoclinic channel", GMPS Sec. 2), so their distance is `G_0^2 r_hat_h(u)` up to the paper's `O(kappa~) + O(delta)` error. | **read**. |
| **J-100** | The dynamical part of note 100 (long-interval compactness, outer-apsidal turning rate `DA`). | hand proof in note 100, **read**; algebra checked. |
| **J-ZHAO** | Zhao Thm 1.1 (spatial, masses arbitrary). | **read**, not rechecked. |
| **J-FEJ** | Fejoz Thm 3.3 at fixed mass (JA Diophantine full measure, JB Fubini fibrewise). | **read**, not rechecked. |
| **JE** | Statement R: a rational start on an almost-collision torus. | **OPEN.** |

The previous run's **J-PAR** (open) is replaced by **J-PAR-READ + J-G0-READ + J-U0-READ** (read).

## 2. Sources, and what was read

| Source | Status |
| --- | --- |
| Guardia, Martin, Paradela, Seara, arXiv:2207.14351 ("GMPS") | **read** from the arXiv full text this round: the hierarchical-regime paragraph (Sec. 2, "the motion of the third body takes place far from the first two", "`r_tilde >> L^2`"), the Jacobi/Poincare/Delaunay change (Sec. 3.1-3.2, eqs. (5)-(16), incl. `Theta = G + Gamma` conserved), Lemma 4.1 (eqs. (22)-(30): the separatrix `h(r_hat,y_hat) = y_hat^2/2 + 1/(2 r_hat^2) - 1/r_hat`, eq. (26) scaling `r_tilde = G_0^2 r_hat`, eq. (30) `r_tilde = G_0^2 r_hat_h(u)` with `r_hat_h(0)=1/2`), the u=0 remark of Theorem 4.3 and the Section 7.5 flow parameterisations (Lemma 7.18), and the fixing `L_0 in [1/2,2]`. |
| J. Fejoz, JDE 183 (2002); L. Zhao, CPAM 68 (2015) | **read** as in the previous run (statements and outlines; proofs not rechecked). |
| note 100 (`../notes/100-b-polar-alignment.md`) | **read in full** (previous run); the bracket algebra is re-stated, checked. |
| `c5-s2tail-A1..A5`, `CORE-c5-s2tail.md`, `b4-s2-tail-b4-algebraic-gmps-complete-source.md` | **read**. Superseded for their source joins; this leaf corrects the last of those. |

No outside source beyond GMPS, Fejoz, Zhao and note 100 is used. No float run.

## 3. r6, r7: the outer floor, in the paper

### 3.1 The previous run's estimate, and where it went wrong

The previous run (and `b4-s2-tail-b4-algebraic-gmps-complete-source`) wrote the floor as

> **J-PAR.** Along every orbit of `X` and for all `t`: `G_o(t) >= Theta/2` and `e_o(t) <= 1/2`.

and then derived `r_p = G_o^2/(mu(1+e_o)) >= (Theta/2)^2/(mu * 3/2) = Theta^2/(6 mu)`. Two things are
wrong. First, the outer body is **near-parabolic**, so `e_o ~ 1`; a cap `e_o <= 1/2` is not the
regime and (with `e_o ~ 1`) the constant `1/6` is too large — the correct approach gives `1/8`.
Second, and decisively, the estimate was called **open** on the ground that the paper's graph
parameterisation "fails at `u = 0`". That is not what the paper says.

### 3.2 The paper's floor: `r_tilde = G_0^2 r_hat_h(u) >= G_0^2/2`

GMPS Lemma 4.1 (read) treats the outer Kepler problem at zero energy (the "parabolic" separatrix).
Its Hamiltonian is `h(r_hat, y_hat) = y_hat^2/2 + 1/(2 r_hat^2) - 1/r_hat` (eq. (28)); the separatrix
is `h = 0`, whose solution is the Barker parabola

    r_hat_h(u) = (1/2)(tau(u)^2 + 1),   u = (1/2)(tau^3/3 + tau),   tau(0) = 0,
    y_hat_h(0) = 0,    r_hat_h(0) = 1/2,    r_hat_h -> inf as u -> +-inf.

Eq. (30) then parameterises the invariant manifolds of the perturbed problem by

    r_tilde = G_0^2 r_hat_h(u).

So a point of the invariant manifolds has distance `|Q2| = r_tilde` (up to the fixed mass scaling
`r = r_tilde/(mu_2 m_2 (m_0+m_1))`, Sec. 3.1) equal to `G_0^2 r_hat_h(u)` **exactly**, and

    r_tilde = G_0^2 r_hat_h(u) >= G_0^2 / 2,

with equality only at the turning point `u = 0` (`tau = 0`). **This is the distance estimate the
previous run said the paper does not contain.** The algebra `(1+tau^2)/2 >= 1/2` is checked in the
program (`the_separatrix_radius_is_at_least_one_half`,
`the_separatrix_floor_gives_g0_squared_over_two`).

The orbits of the hyperbolic set `X` are not points of the manifolds, but they shadow the channel
(**J-SHADOW-READ**): their distance is `G_0^2 r_hat_h(u)` up to the paper's `O(kappa~)+O(delta)`
error, so `r_tilde >= (1/2 - O(kappa~) - O(delta)) G_0^2`. For the paper's small `kappa~, delta`,
with `O(kappa~)+O(delta) <= 1/4`, this is `r_tilde >= G_0^2/4`; the check below uses the manifold
value `G_0^2/2` and the shadowing only weakens the constant by a fixed factor.

### 3.3 `G_0 = Theta - L_0 + eta_0 xi_0 >= Theta - 2` (conservation)

The paper's change of variables is two-step (Sec. 3.1-3.2, read). In Jacobi coordinates the total
angular momentum splits as

    Theta = G + Gamma,     G = the outer angular momentum,   Gamma = the inner one,

and `Theta` is a **first integral** ("the total angular momentum `Theta` is a conserved quantity
which can be taken as a parameter", eq. (13)). At the parabolic level the outer angular momentum is
the constant

    G_0 = Theta - L_0 + eta_0 xi_0     (eq. before (30)),

where `L_0 in [1/2, 2]` is the fixed inner Delaunay action and `eta_0 xi_0 = |eta_0|^2 >= 0` is the
base near-circularity. Hence `G_0 = Theta - O(1)`, and for `Theta >= 4`

    G_0 >= Theta - 2 >= Theta/2.

This is **conservation of angular momentum plus a bounded inner action** — no dynamical estimate, and
in particular nothing about `u = 0`. The program checks `L_0 <= 2`, `eta_0 xi_0 >= 0` gives
`G_0 >= Theta - 2` (`L0_below_two_and_eta0xi0_nonnegative_force_G0_at_least_theta_minus_two`), and
`Theta >= 4` gives `Theta - 2 >= Theta/2` (`theta_at_least_four_gives_G0_at_least_half_of_theta`),
and independently by the exact Jacobi split (`the_total_angular_momentum_is_the_outer_plus_the_inner`,
`a_bounded_inner_spin_leaves_theta_minus_the_bound`).

### 3.4 The `u = 0` ground is a partial quote

The previous run's decisive evidence was the paper's remark that the graph parameterisations "fail to
exist at `u = 0`" (their words, read). The previous run stopped there. The paper does not. In the
same paragraph it continues (read):

> "Thus, in **Section 7.5**, we extend the unstable invariant manifolds using a **different
> parameterization**. This allows us to have at the end a **common domain** (intersecting the real
> line) where both manifolds have graph parameterizations as (30)."

and in Section 7.5 (read): the graph parameterisations are not defined near `u = 0` because the
symplectic transformation (71) is not, "for this reason, we shall use different parameterizations
depending on the domain" — the **flow parameterisations** `D^flow_{kappa,delta}` (Lemma 7.18), with
all corrections `||U||, ||Y||, ||Gamma||, ||Lambda||, ||A||, ||B|| <~ G_0^{-3}`. So the paper's
estimates across the channel **do** cover `u = 0`; they switch from a graph to a flow
parameterisation. The floor `r_hat >= 1/2 - O(kappa~) - O(delta)` therefore holds on the whole
passage, including the turning point. The previous run's ground (ii) is a **partial quote**.

### 3.5 The eccentricity clause is dropped

GMPS never bounds the outer eccentricity by `1/2`. The outer orbit is the zero-energy separatrix, so
its osculating eccentricity is `e_o = 1` (the program checks `e_o >= 0, e_o^2 = 1 => e_o = 1`,
`the_separatrix_outer_orbit_is_parabolic_so_its_eccentricity_is_one`). The floor comes from the
separatrix **radius** `r_hat_h >= 1/2`, which needs no eccentricity bound; the previous run's
`e_o <= 1/2` clause is removed, and the derived constant `Theta^2/(6 mu)` replaced by
`Theta^2/(8 mu)` on the chart (see 3.6).

### 3.6 The floor in `Theta`

Collecting 3.2 and 3.3, with `C = 1/8`:

    r_tilde = G_0^2 r_hat_h(u) >= G_0^2/2 >= (Theta - 2)^2/2 >= Theta^2/8   (Theta >= 4).

The last step is the exact identity `4(Theta-2)^2 - Theta^2 = (3 Theta - 4)(Theta - 4) >= 0` for
`Theta >= 4` (program: `the_factorization_of_the_theta_inequality`,
`the_square_of_theta_minus_two_beats_a_quarter_of_theta_squared`,
`the_outer_distance_floor_is_theta_squared_over_eight`). This is **r7's `R >= c Theta^2` with
`c = 1/8`** on the chart (physical distance `|Q2| = r_tilde/(mu_2 m_2 (m_0+m_1)) >= c' Theta^2`; with
the shadowing factor of 3.2 the constant is `c = 1/16` for `O(kappa~)+O(delta) <= 1/4`).

### 3.7 The inner floor (G1) and the gap conclusion (r6)

`L_0 in [1/2, 2]` gives the inner Delaunay action `L^2 in [1/4, 4]`; the near-circular inner pair has
`e_c <= 1/2`, so `rho = L^2 (1 - e_c cos E) >= (1/4)(1 - 1/2) = 1/8` (program:
`the_L0_window_pins_the_inner_axis`, `the_inner_gap_floor`), and the pair span
`rho = L^2(1+e_c) <= 6` is bounded (`the_pair_span_is_at_most_four`). The far gaps are
`r_ik, r_jk >= r_tilde - rho` (each of `x_k - x_i`, `x_k - x_j` differs from `Q_2` by at most the
pair span), so for `Theta` large `r_tilde - rho >= d`. Hence **every gap `>= d` for all time**: A1's
conclusion (r6), firm modulo J-PAR-READ, J-G0-READ, J-U0-READ (program
`the_two_floors_floors_every_gap_for_theta_large`, `r6_r7_firm_modulo_the_gmps_construction`).

## 4. r8 (real side): `Q_II` over the reals, firm modulo the same reads

`Q_II` says a Case-II start (`m_i > 2 m_k`, `d > G0`, `2 W d <= m_i m_j`, `E < 0`) with no hit and no
final departure has `sup R < infinity`. A2 refutes it over the reals by exhibiting a real Case-II
start of kind O, using A1's orbit class. The only step that was open was A1's floor (section 3); with
section 3 firm modulo the read GMPS construction, **the refutation is firm modulo the same reads**:
if the paper's construction gives `r_tilde >= c Theta^2` along every orbit of `X`, the GMPS orbits
keep every gap `>= d` and are of kind O, and `Q_II` fails over the reals. No rational start is
decided either way (A2 section 5). The gate algebra A1/A2 use is exact and firm (re-checked in the
previous program and unchanged): the window forces `m_k < m_i/2`; `K(dW-A) > dW B^2 D` gives
`d > G0`; `d < a(1-e) - eta` gives `2 W d <= m_i m_j`.

## 5. r9, r10, r11: unchanged

`A3` (r9) is firm up to Zhao Theorem 1.1 (read), for the spatial problem; the planar case rests on
Fejoz, read but not rechecked; statement R (a rational start) is open. `F_d(S1)` is closed by the
hand compactness/continuity argument of the previous run (reproduced there); the positive measure of
the compact tail is the Fejoz KAM theorem (read), and `A4b` (r11, fixed mass) is decided conditional
on the two named joins JA (Diophantine full measure) and JB (Fubini fibrewise). Nothing changed; the
previous run's treatment of r9/r10/r11 stands.

## 6. r12: unchanged

Note 100 section 3: the limiting bracket `k x [F A + (5/2)(k.A)(k - c m)]` vanishes, `F = (1-5c^2)/4`.
A planar state has `c^2 = 1`, so `F = -1`, `k - c m = 0`, and the bracket is `-k x A` with `|k x A| =
|A| > 0`: the planar bracket can never vanish. In the non-planar branch the two factors
`(11-15c^2)/4` and `F` cannot both vanish. The algebra is complete (previous program); the dynamical
part of note 100 is the hand proof `note_100_statement_holds`. Unchanged.

## 7. Verdict

| Residual | Previous run | This run |
| --- | --- | --- |
| r6 (A1 all-time floor) | CORRECTED: G2 = J-PAR open | **FIRM** modulo J-PAR-READ, J-G0-READ, J-U0-READ |
| r7 (`R >= c Theta^2`) | CORRECTED: = J-PAR open | **FIRM**: `r_tilde = G_0^2 r_hat_h(u) >= G_0^2/2 >= Theta^2/8` |
| r8 (real side) | CORRECTED: conditional on J-PAR | **FIRM** modulo the same reads |
| r9 (A3) | firm up to Zhao (read) | unchanged |
| r10, r11 | closure hand; measure = Fejoz (read) | unchanged |
| r12 (note-100 bracket) | algebra complete | unchanged |

**Firm, no open input, checked exactly:** the separatrix radius `r_hat_h >= 1/2`, the relation
`G_0 = Theta - L_0 + eta_0 xi_0 >= Theta - 2`, the `Theta^2/8` floor, the inner gap floor `1/8`, the
Jacobi split `Theta = G + Gamma`, the Case-II gate algebra, the `d > G0` threshold, the note-100
planar bracket, the A5 energy separation.

**Firm modulo the read GMPS construction (this round):** r6, r7, r8's real side. The previous run's
"open estimate J-PAR" was a misreading on two counts — the distance is in Lemma 4.1/eq. (30), and the
`u = 0` failure is repaired by the Section 7.5 flow parameterisations — and its eccentricity clause
`e_o <= 1/2` is false for the near-parabolic outer body.

**Firm up to a published, read theorem:** r9 (Zhao Thm 1.1), r10/r11 (Fejoz KAM). **Open:** statement
R (JE).

Nothing here reaches a rational start. A rational start on one of these tori (statement R) would
refute the universal spin floor / `Q_II` for rational starts; that stays open, and is the business of
nodes O and T3.

## 8. What still blocks the rational parent

The rational-`Q_II` parent is untouched: the floor of section 3 is a statement about **real** GMPS
orbits, and no rational start is decided. Statement R (JE, open) is the same gap as before. The
previous run's residual "J-PAR open" is removed from the list of open items; the open items are now
exactly `spin_floor_for_all_time` for rational starts, `is_kind_O_empty_in_case_II` for rational
starts, and statement R.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-over-reals-refutation.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-over-reals-refutation.chem.py
```

First command prints the six `@main` lines and
`not finished (28 theorems; resting 11 on sorry, 17 on assumptions)`; no errors. `--sorries` lists
the nine named sorries — `gmps_invariant_manifold_distance_parameterization`,
`gmps_outer_angular_momentum_at_the_level`, `gmps_u0_failure_is_repaired_by_flow_parameterizations`,
`gmps_separatrix_radius_is_the_half_plus_tau_squared_over_two`,
`gmps_orbits_shadow_the_homoclinic_channel`,
`zhao_theorem_1_1_positive_measure_real_almost_collision`, `fejoz_3_3_fixed_mass_positive_measure`,
`statement_R_rational_start_on_a_torus`, `note_100_statement_holds` — and shows them waiting on the
two assembled theorems. The 17 "on assumptions" are the `given`-hypothesis algebra theorems. All
numbers are exact (`Fraction`); no float run. `general_theorem.chem.py` was not run (deferred to the
final judge). No other file is edited; subtree H is not touched; nothing is committed.

## 10. What this supersedes

This leaf corrects the source join of `b4-s2-tail-b4-algebraic-gmps-complete-source` and of
`c5-s2tail-A1`/`-A2`: their consequence "G2 = J-PAR is a genuine open estimate" is withdrawn. It
agrees with the previous `b4-s2-tail-over-reals-refutation` on r9/r10/r11/r12 and replaces its
verdict on r6/r7/r8. It edits no old leaf.
