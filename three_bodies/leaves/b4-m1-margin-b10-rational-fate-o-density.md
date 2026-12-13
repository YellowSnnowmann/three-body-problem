# b4-m1-margin-b10-rational-fate-o-density: S-Q, the rational invariants, and a new obstruction

Group `m1-margin` (node M1 outside H, hard cores c1/c2). Inventory residual **m1-margin-r43**
("rational fate O") of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6. Program:
[b4-m1-margin-b10-rational-fate-o-density.chem.py](b4-m1-margin-b10-rational-fate-o-density.chem.py).
Excludes the polar H subcase, which is the separate H fleet's.

**Status: reduced, with a new obstruction on a different axis.** This file **supersedes its own
earlier version** and [b4-m1-margin-negative-02-rational-o-density.md](b4-m1-margin-negative-02-rational-o-density.md)
(same residual r43). It does **not** repeat that leaf's two reductions (S-Q implies a decided
rational start; S-Q implies rational density in `X`). It attacks S-Q on the **conserved invariants**,
which no earlier leaf used, and the result is sharp:

1. **Rational invariants (new, exact).** A rational start has **rational** total angular momentum
   `Theta`, and algebraic energy in a multiquadratic field `Q(root s_1,...,root s_k)`, `k <= 3`.
2. **The horseshoe sits in one integral level (join, from GMPS).** `X` lies in one level
   `{H = E_0} cap {Theta = Theta_0}` of the reduced problem.
3. **Exclusion (unconditional on S-Q; uses the J-level join).** If `Theta_0` is irrational, then `X`
   holds **no** rational point at all. (Sections 3, 4.)
4. **Conditional refutation of S-Q.** Under the join `J-OX` (introduced here, not used by any
   earlier leaf: an O-point in a cell meeting `X` lies in `X`), S-Q is
   **false** for every GMPS set at an irrational `Theta_0`. Equivalently: **S-Q forces `Theta_0`
   rational.** (Section 4.)
5. **A strictly stronger (fix') refutation.** In the reduced-integral-level reading (the cell cut to
   `{H = E_0} cap {Theta = Theta_0}`, what a rule reading the invariants first would use), S-Q is
   false for every irrational `Theta_0`. The earlier leaf's (fix) refutation needed a **transcendental
   energy**; for rational `L0 >= 1/2` the energy `-nu/(2 L0^2)` is rational, so that one does not
   bite, while the angular-momentum one does. (Section 5.)

The **density joins H1, H2, H3, E** are supplied in section 6, with the source status upgraded: the
GMPS **statements** behind them are now read here (the hypotheses on `Theta`, `L0`, `m0 != m1` are
verbatim), and `c2-m1-a2` supplies the uniform control `U` and the symbol size `LS`.

`strict_closed = false`: H1, H2, H3, E, J5, J-OX, J-level, S-Q are named, and X4's general density
is named; O-density in `X` is a join by reading. No theorem is weakened, no bound widened, no case
dropped.

## 1. Sources, and whether they were read

| Source | Status |
| --- | --- |
| GMPS, arXiv:2207.14351 (Guardia, Martin, Paradela, Seara) | **read this pass** (arXiv abstract page and the ar5iv HTML full text, fetched). Verbatim fragments: "We assume `Theta >> 1`"; "take the total angular momentum `Theta` large"; "fix the energy level `K = -nu/(2 L0^2)`" with "`L0` in `[1/2, 2]`"; Prop 4.2: "there exists `Theta* >> 1` ... such that for `Theta >= Theta*`"; Thm 1.3, 1.4 need "`m0 != m1`"; section 6.2: "the larger the symbol the closer the strip is to the invariant manifolds", "if one considers a bounded sequence ... the corresponding orbit is bounded". Sections 7 to 12 (the proofs), Appendices A to C: **not obtained**. |
| [c2-m1-a2-gmps-dictionary.md](c2-m1-a2-gmps-dictionary.md) | **read in full.** Source of the reduced level, of `U` (uniform control: pair size in `[c1 L0^2, c2 L0^2]`, `G >= Theta - L`), and of `LS` (large symbol = far excursion). Read GMPS sections 1 to 4.1, 6, and the statements of 4.2, 4.3, 5.1, 5.2. |
| [c2-m1-a3-fixed-pair-oscillatory-orbit-exists.md](c2-m1-a3-fixed-pair-oscillatory-orbit-exists.md) | **read in full.** The fixed-pair OS+ orbit; section 6(d) "does X ... contain a rational start? Nothing here decides it." |
| [c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe.md](c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe.md) | **read in full.** Theorem F (A, B, C), the use principle, the window step, H1, H2, H3, E, S-Q. |
| [b4-m1-margin-negative-02-rational-o-density.md](b4-m1-margin-negative-02-rational-o-density.md) | **read in full.** Superseded here; its energy arithmetic, blindness model and `(R*)` obstruction are kept. Its two reductions are **not** repeated. |
| [b4-a-admission-effective-gmps-rational-membership.md](b4-a-admission-effective-gmps-rational-membership.md) | **read in full.** Names the first non-effective GMPS constant `C(i,j)` of Prop 4.2; records that `U`, `LS`, `J5` are unmatched. |
| [c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts.md](c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts.md) | **read.** J5; section 5.2 (bounded symbols meagre, unbounded symbols dense `G_delta`). |
| [CORE-c1-drift.md](CORE-c1-drift.md), [CORE-c2-m1.md](CORE-c2-m1.md) | **read.** Verdicts: no rational start decided either way. |
| Chazy 1922; Arnold-Kozlov-Neishtadt; Alekseev; Moser; McGehee | **quoted only**, through the leaves above. Nothing is proved from them; E is named. |
| Middle-thirds Cantor set: base-3 digit characterisation | textbook, **recalled**, not read from a text; the two series identities used are checked exactly in the program. |

No float run is used. Every program number is an exact rational or symbolic identity.

**Joins made by reading, no program checks them** (each a named step): **H1, H2, H3, E, J5, J-OX,
J-level, X4's level-density, S-Q.** O-density is `J-top` plus `J-sym-u` of c1-c2: the O-set is a
dense `G_delta` in `X`.

## 2. The statement S-Q, exact

Fix rational masses `m_i > 0`, `G = 1`, hit distance `d > 0`, energy sign `E < 0`. Let
`X = X_{E_0, Theta_0}` be the GMPS hyperbolic set (Thm 1.4): a section `Pi`, an `M`, and
`X subset Pi` with `P^M | X` conjugate to `(omega, theta) -> (sigma omega, theta + f(omega))` on
`N^Z x T`. A **start** is a point of phase space with centre of mass fixed. A **cell** `C(z)` is the
open neighbourhood on which a finite-horizon rule reads the same data (c1-c2 section 2); it is open
in **full-dimensional** phase space. Fate O is the Chazy class `OS^+` with a fixed inner pair:
`sup_n R_n = infinity`, equivalently (a1 sandwich) `inf_n u_n = 0`.

> **S-Q.** Every cell `C` with `C cap X != empty` contains an exact rational start of fate O.

Two readings of "the cell", kept apart because the earlier leaf's refutation turned on it:

* **(dim)** the repo's cell, open in full phase space;
* **(fix')** the cell cut to the reduced integral level `{H = E_0} cap {Theta = Theta_0}`, which is
  what GMPS's reduced problem and any rule that reads the invariants first would see.

Sections 4 and 5 separate them.

## 3. New theorem: the invariants of a rational start

**Theorem R (rational invariants).** A rational start `x = (q, v)`, `q_i, v_i` in `Q^2` (planar) or
`Q^3` (spatial), rational masses, has (i) **rational** total angular momentum
`Theta = sum_i m_i (q_i x v_i)`, and (ii) energy `H = (1/2) sum m_i |v_i|^2 - sum_{i<j} G m_i m_j / |q_i - q_j|`
in `Q(root s_1, ..., root s_k)`, `k <= 3`.

*Proof.* (i) Each `q_i x v_i` is a polynomial with rational coefficients in the rational `q_i, v_i`,
with rational masses; so `Theta` is rational in each component. Program:
`a_rational_start_has_rational_total_angular_momentum` (exact: masses `1,2,3`; positions
`(0,0),(1,0),(0,1)`; velocities `(1/2,0),(0,1/3),(-1/4,1/5)`; the z-component is `17/12`).
(ii) The squared distances `|q_i - q_j|^2` are rational, so `|q_i - q_j| = root(q_ij)` lies in
`Q` adjoined at most three square roots, and `H` is a rational combination of these. Program:
`a_rational_start_has_energy_in_a_multiquadratic_field` (exact: squared distances `1,1,2`, so
`H = T - 5 - 3 root 2`, field coefficient `-3 != 0`). []

Part (i) is the new content; part (ii) is kept from the superseded leaf.

**Join J-level.** `X` lies in one level `{H = E_0} cap {Theta = Theta_0}`. GMPS reduce the three-body
problem by its classical first integrals and construct `X` at a fixed energy `E_0 = -nu/(2 L0^2)`
and a fixed total angular momentum `Theta_0 >= Theta*` (the total angular momentum is conserved;
`c2-m1-a2` section 1 reads the same). **Not re-proved here**; a named join. Its two hypotheses on the
parameters (`Theta_0 >= Theta* > 0` large; `E_0 = -nu/(2 L0^2)`, `L0` in `[1/2, 2]`) are read, not
quoted.

## 4. New obstruction: X holds no rational point when Theta_0 is irrational

**Theorem X1 (unconditional on S-Q; it uses the J-level join).** If `Theta_0` is irrational, then
`X cap Q^{2n}` is empty: `X` holds no exact rational point.

*Proof.* Let `x` in `X`. By J-level, `Theta(x) = Theta_0`. If `x` were rational, Theorem R(i) would
make `Theta(x)` rational, so `Theta_0` rational, contradiction. []

**Theorem X2 (conditional refutation of S-Q).** Assume J-OX (an O-point in a cell meeting `X` lies in
`X`). If `Theta_0` is irrational, then no cell meeting `X` holds a rational O-point, so **S-Q is
false for that `X`**. Equivalently, with J-OX, **S-Q forces `Theta_0` to be rational.**

*Proof.* An S-Q witness `y` is an O-point in a cell meeting `X`; by J-OX, `y` in `X`; by Theorem X1,
`y` is not rational, contradicting that `y` is rational. []

Program: `irrational_angular_momentum_excludes_every_rational_point` (exact irrationality of `root 2`
by the `p^2 = 2 q^2` grid and the algebraic identity `turn(1/8)+turn(-1/8)` squares to `2`),
`s_q_forces_the_angular_momentum_of_x_to_be_rational` (the boolean model of X2, using the J-OX and
J-level sorries).

**Why this is new and not the earlier reduction.** The earlier leaf reduced S-Q to node D and to
rational density in `X`; both are about `X`'s own rational points. Theorem X1 is a **positive
exclusion** that does not need S-Q at all: it says the horseshoe owns no rational point when its
angular momentum is irrational. Before this leaf no leaf used `Theta`; a2 reads it but draws no
arithmetic conclusion from it. The consequence is a statement about a **parameter** (`Theta_0`),
not about a start: S-Q can only be true for rational `Theta_0`.

**What is left after X2.** For rational `Theta_0` (the only case S-Q can survive, given J-OX), `X`
lives in the rational level `{H = E_0} cap {Theta = Theta_0}` (with `E_0` rational for rational
`L0`), and the rational points of that level are dense (section 5). Whether any of them lies in `X`
is the arithmetic of `h` — the same core the earlier leaf isolated, now shown to be unavoidable by
the invariants and to live entirely in the rational level. The rational-`Theta_0` case stays open.

## 5. The reduced-integral-level reading, and the density of a rational level

**Theorem X3 (fix'), stronger than the earlier (fix) refutation.** In the reading **(fix')**, the cell
is cut to `{H = E_0} cap {Theta = Theta_0}`. If `Theta_0` is irrational, the level holds no rational
start, so S-Q is **false for every irrational `Theta_0`**.

*Proof.* Same as Theorem X1 applied to the level, which is contained in `{Theta = Theta_0}`. []

The earlier leaf refuted (fix) only at a **transcendental energy** `E_0`. For GMPS data with rational
`L0` in `[1/2, 2]`, `E_0 = -nu/(2 L0^2)` is **rational**, hence algebraic, so that refutation does not
touch `X` at all. The angular-momentum constraint replaces it and is strictly wider: it kills every
irrational `Theta_0`, of which there are generically many in the interval `[Theta*, infinity)`.
Program: `the_reduced_integral_level_reading_has_no_rational_point`.

**X4 (rational levels are rational-rich; a join, not proved here).** For rational `(E_0, Theta_0)`,
the level `{H = E_0} cap {Theta = Theta_0}` is expected to have rational points dense in it. This is
**not proved**; it is a named step (`rational_points_are_dense_in_the_integral_level`). A real
algebraic set defined over `Q` need not have dense rational points (`{x^2 = 2}` has none), so the
general claim is a join, and only a **model** is checked: on the rational hyperbola `{x w = 1}` the
rational parametrisation `p -> (p, 1/p)` hits within `1/10` of the real point `(root 2, 1/root 2)` at
`p = 3/2`, since `(3/2)(2/3) = 1`, `(3/2)^2 = 9/4 > 2` and `(3/2 - 1/10)^2 = 49/25 < 2`. Program:
`rational_points_are_dense_in_the_integral_level` (the join),
`rational_points_are_dense_in_a_rational_integral_level` (the model). []

If the join holds, the (fix') refutation does not propagate to rational `Theta_0`, and the
full-dimensional cell (dim) holds rational starts near `X` at every rational `Theta` close to
`Theta_0` and every energy close to `E_0` attained by rational starts (multiquadratic, by Theorem R).

So the obstruction for the repo's **(dim)** cell is not the invariants; it is, exactly, the question
"does the level's dense rational set meet `X`", i.e. the arithmetic of `h` on the rational integral
level.

## 6. The density joins H1, H2, H3, E, supplied

Stated as in c1-c2 section 5. The GMPS statements behind H1 to H3 are now read (section 1); the
quantitative forms are joins that GMPS do not print (the same gap `c2-m1-a2`, `b4-a-admission-...`
name as `U`/`LS`).

* **H1.** For points of `X` with symbols at indices `0..j-1` at most `B`: the time to reach `P^(Mj)`
  is at most `T(B, j)`; the orbit up to then stays in a compact set `K` free of collisions; its
  crossings of `Pi` are uniformly transverse. **Join.** Supported by `U` (`c2-m1-a2`: the pair size
  is pinned in `[c1 L0^2, c2 L0^2]` and the far body stays `>= 2` pair-sizes away on all of `X`).
* **H2.** The time from `P^(Mj)(x)` to the next return tends to infinity as the symbol at index `j`
  does (a large symbol is a long excursion). **Join**, `LS` of `c2-m1-a2`; GMPS section 6.2 states
  the qualitative half ("the larger the symbol the closer ... to infinity"), and GMPS print no
  increasing functions `r_-, r_+ : N -> (0, inf)`.
* **H3.** If `w_n -> w` and the return times of `w_n` tend to infinity, then `w` has final motion
  `HE^+` or `PE^+` (Chazy's negative-energy list leaves only PE, HE once OS and B are excluded).
  **Join**, using GMPS section 6.2 and Thm 1.1.
* **E (Chazy-type escape criterion).** There is an open `G` (third body far and moving out, outer
  two-body energy above zero, inner pair bound with room) with `G subset HE^+`; every `HE^+` motion
  enters `G` at late times and every `PE^+` motion comes within any distance of `G`. Hence `HE^+` is
  open and `PE^+ subset cl(HE^+)`. **Openness half proved** here by the outer-leg estimate below.
  **Reachability half quoted** (Chazy 1922).

**E, openness half (proved).** On `G` write `Y = x_k - c_ij`, outer osculating energy
`E_out = (1/2) f |Y'|^2 - G m_k M_p / R`, `f = m_k M_p / M`. By a1 / local-01 section 4 the tidal
acceleration is `|a_tide| <= C_0 r / R^3` with `C_0 = 4 G M /(8/7)^3` on `r < R/8`, so
`|dE_out/dt| <= f |Y'| C_0 r / R^3`. While `R` grows and `E_out > 0`, `|Y'|` is bounded by
`(2 E_out/f)^(1/2) + 1`, so `dE_out/dt` is integrable on the outer leg and `E_out(t) >= E_out(0) -
C_1/R_* > 0` for `R_*` large (Gronwall). Positive outer energy with `|Y'| > 0` keeps `R` monotone
increasing, so `R -> infinity` and the inner pair, bounded away from the third body, stays bound.
Hence `G subset HE^+`, and `G` open and flow-invariant makes `HE^+` open. Named
`chazy_escape_criterion_E`.

**The new interface (stated, not used).** GMPS construct `X` only for `Theta >= Theta*` (large
angular momentum). `c2-m1-a2` section 2 checks that such an orbit is planar and outside every polar
band, and says `Z_delta` = H's polar band only by a hand join. The question whether `X`'s large
`Theta` places it inside the H band is the H fleet's; **no statement here uses H**, and the polar
subcase `H`, `H1`-`H7`, `H771`-`H774` and the `h-*`, `r3-*`, `h4-*`, `CORE-H-*` files are untouched.

## 7. Retained from the superseded leaf

Kept, since they are correct and part of the picture, each marked as retained (not new).

* **Window step.** One cylinder holds both a real O-point and a real B-point, so density of O in `X`
  does not make a cell all O. Program `a_window_admits_an_unbounded_symbol_extension`,
  `a_bounded_extension_stays_below_a_common_bound`.
* **Blindness model.** In the middle-thirds Cantor set `K`, the rationals `K cap Q` are dense and
  `K minus Q` is a dense `G_delta` with no rational point: no density/Baire/measure combination
  supplies S-Q. Program `a_dense_g_delta_can_miss_the_dense_rationals` (exact: `1/4` and `1/9` in
  `K`). This is the model the earlier leaf built; the present leaf adds the arithmetic reason
  (the invariants) that `X`'s own rational points can be absent.
* **The surviving finite-horizon rule `(R*)`.** By the a1 sandwich, `margin >= m` iff
  `R_n <= (345/343) B / m`, so a rational start with `sup_n R_n = infinity` refutes `(R*)` and only
  such a start does. Program `the_margin_vanishes_exactly_when_the_turn_radii_are_unbounded`,
  `an_escaping_orbit_has_only_finitely_many_far_turns`,
  `the_surviving_obstruction_is_exactly_s_q_or_node_P`. So the fallback is exact: the obstruction is
  about **real starts (A) and named-margin rational starts (B)**; `(R*)` needs a rational O-start,
  which is S-Q (or a rational node-P start).

## 8. What was tried on S-Q itself, and why each attempt stops

* **Prove by density + Baire.** Fails; section 7 gives a dense countable set disjoint from a dense
  `G_delta` on `X`. No topological route.
* **Prove by shadowing.** Hyperbolic sets shadow, but a pseudo-orbit shadowed by a true orbit does not
  preserve rationality of the start.
* **Refute by energy.** Refutes (fix) only at transcendental energy; for rational `L0` the energy is
  rational, so it does not bite. Superseded here by the angular-momentum route (Theorem X3).
* **Refute by the invariants (this leaf).** Theorem X1 is sharp (given the J-level join): `X` owns no
  rational point for irrational `Theta_0`. But a cell's rational O-point need not lie in `X`; J-OX is
  what closes the gap, and J-OX is a join. Without J-OX the off-`X` rational O-points are not excluded.
* **Refute by measure.** Both the O-set and `Q^{2n}` are measure zero; measure decides nothing.
* **Refute by constructing a cell of bounded-only rationals.** Would need every rational point near
  `X` to have bounded symbols, a statement as hard as S-Q; no such construction exists.

No attempt proves or unconditionally refutes S-Q. What is left is exactly the arithmetic of `h` at
the **rational** integral level: which rational phase points in the level lie in `X`, and whether the
unbounded-symbol ones meet every cell.

## 9. Status, sorries, joins

**Status: reduced, with a new obstruction.** Proved here: Theorem R (rational angular momentum;
retained-algebraic energy), Theorem X1 (`X` has no rational point for irrational `Theta_0`, given
J-level), Theorem X2 (conditional refutation; S-Q forces rational `Theta_0`), Theorem X3 (stronger
(fix) refutation), and the retained window, blindness, sandwich and `(R*)` facts. X4's general
density is a named join (only its model is checked). H1 to H3 remain joins; E's openness half is
proved, its reachability half quoted; J-OX and J-level are joins. **S-Q is neither proved nor
refuted in the (dim) reading.**

Named sorries (program `--sorries`):

1. `gmps_block_structure_H1_H2_H3` (H1, H2, H3; GMPS sections 7 to 12 unread; `U`, `LS` joins).
2. `chazy_escape_criterion_E` (E; openness half proved in section 6, reachability half quoted).
3. `gmps_conjugacy_is_computable_J5` (J5; c2-m1-c3).
4. `O_points_near_X_lie_in_X_J_OX` (J-OX; section 4).
5. `x_lies_in_one_integral_level_of_the_reduced_problem` (J-level; GMPS Thm 1.4, c2-m1-a2).
6. `rational_points_are_dense_in_the_integral_level` (X4's general density; section 5).
7. `rational_fate_O_in_every_cell_S_Q` (S-Q; carries nothing).

Program result: `not finished (21 theorems; resting 11 on sorry)`. The seven named sorries above,
plus four theorems that use them: `s_q_forces_the_angular_momentum_of_x_to_be_rational`,
`the_reduced_integral_level_reading_has_no_rational_point`,
`every_cell_has_a_computable_unbounded_symbol_point`, and
`the_new_obstruction_and_the_honest_status`.

Joins by reading: **O-density** (J-top plus J-sym-u), **J-OX**, **J-level**, **X4's level-density**,
and the a1 sandwich.

**Not shown.** S-Q for any `Theta_0`; a rational point of `X` at rational `Theta_0`; the arithmetic
of `h`; reading GMPS sections 7 to 12.

**H interface.** No statement here uses H. An outside-H theorem that needs H would take its
conclusion (an all-time radius bound in the band) as a separate hypothesis; none does.

## 10. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-b10-rational-fate-o-density.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-b10-rational-fate-o-density.chem.py
uv run ruff check three_bodies/leaves/b4-m1-margin-b10-rational-fate-o-density.chem.py
uv run ruff format --check three_bodies/leaves/b4-m1-margin-b10-rational-fate-o-density.chem.py
```

Results. `chemlean` prints the `@main` line and `not finished (21 theorems; resting 11 on sorry)`.
`--sorries` lists exactly the seven named steps of section 9. `ruff check` prints `All checks
passed!`
and `ruff format --check` prints `1 file already formatted`. Every other claim is exact rational or
symbolic arithmetic; no float literal appears. Only this leaf and its program were written (the
program supersedes the earlier version of the same file); no other leaf, `general_theorem.chem.py`,
chemlean, or checkout was touched; nothing was committed. Full repo checks (pytest, ruff over `.`,
`--sorries` on `general_theorem.chem.py`) belong to the final judge and were not run.
