# b4-s2-tail-meyer-rational-density: rational starts on the planar level, and the T1' claim

Node `b4-s2-tail`, group s2-tail (S2 compact encounters and infinite tails). Covers the inventory
residuals **`s2-tail-r55`** (S2': rational points are dense in the planar regular level) and
**`s2-tail-r56`** (T1': Lyapunov stability of the Lagrange circle). Program:
[`b4-s2-tail-meyer-rational-density.chem.py`](b4-s2-tail-meyer-rational-density.chem.py)
(`uv run chemlean FILE`, then `--sorries`).

**Status: reduced, part (i) sharpened past the previous version.** The previous attempt reduced the
density of `M(Q)` to Meyer's theorem (Hasse–Minkowski in five variables) and refuted the task's
claim about T1' as a non-sequitur. This run does two new things.

1. It **diagonalizes the velocity ellipsoid** in Jacobi coordinates into the two-block sphere
   `{|s1|^2 + λ|s2|^2 = S}` (checked exactly) and reduces the density theorem to ONE explicit
   arithmetic statement: `S` is represented by the quaternary form `<1,1,λ,λ>`.
2. It shows `<1,1,λ,λ>` is rationally equivalent to `<1,1,λ0,λ0>` with `λ0` the squarefree part of
   `λ`, and is UNIVERSAL for `λ0 ∈ {1,2}` — by the exact identity `x^2+y^2+2z^2+2w^2 =
   x^2+y^2+(z+w)^2+(z-w)^2` and **Lagrange's four-square theorem** alone. So for the target regime's
   masses `(1, 1/2, 1/10)`, whose `λ0 = 2` for every Jacobi tree, the density theorem needs **no
   Meyer / Hasse–Minkowski**; and in general the input is exactly Hasse–Minkowski (the previous
   reduction was tight).

Part (ii): the task's requested refutation of T1' is a **non-sequitur** (`T1' ⇒ int R != empty`, not
the converse), T1' is **open**, and the density theorem concerns a **regular** fibre while T1'
concerns the **singular** Lagrange level, so it does not touch it. No rational start is decided
either way. `strict_closed` is **false** (the one external input per branch is named below).

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md` (whole) | **read in full this run.** Theorem A (M(Q) dense in M, up to Meyer), Theorem 4 (dichotomy Int ⟺ Contains), Lemma C / J8, T1', the explicit start `x0`, the level `(E0, L0)`. |
| `b4-s2-tail-b4-analytic-herman-wall-dichotomy.md` (whole) | **read in full this run.** Lemmas 2.1–2.6: `FatFl ⟺ ¬H_M`; `Lyap ⇒ int R ≠ ∅`; `T1' (+Λ_Lag ⊆ O) ⇒ Lyap`; `H_M ⇒ CK-fat`, `¬T1'`. |
| `b4-s2-tail-rational-o-points.md` (whole) | **read in full this run.** Correction: for rational positions and velocities the `E = -W` condition is *multiquadratic* (`Q(√s_ab)`), not rational-algebraic; and the Kepler scaling invariance. |
| `CORE-c5-s2tail.md` (whole) | **read in full this run.** The three open pieces (T), Q_II, (Sw); Statement P and the pivot; the `x0` regime. |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md` | **read.** The tree, the hard-core verdicts, the status words. |
| Lagrange's four-square theorem | **textbook, from memory, not re-read.** Named `sorry` J-Lagrange. The exact identity `<1,1,2,2> = 4 squares` IS checked in the program. |
| Meyer's theorem / Hasse–Minkowski (Serre, *A Course in Arithmetic*, ch. IV) | **textbook, from memory, not re-read.** Named `sorry` J-HM. The general-mass input. |
| Xiang Yu, arXiv 1911.12269 | **abstract and excerpts read; the full paper NOT read.** KAM measure stability for `beta < 1/27` off six resonances; Lyapunov stability solved only for the restricted 2-dof problem; the full planar problem open. Load-bearing only for the *status* of T1'. |
| Schmah–Stoica, J. Phys. A 39 (2006) | **excerpt read.** Gascheau–Routh `beta < 1/27`; the energy–momentum method fails (index 2). Background. |
| Sosnitskii, Astron. J. 136 (2008) | **abstract read.** Claims orbital *instability* — for the **spatial** problem. Not the planar problem. |
| Herman, ICM 1998, §7 | **quoted (by note 9 and the C-leaves); not read.** Names the open statement `H_M` (slice-Herman). |

Nothing proved here rests on a source only quoted. Each branch's one load-bearing external statement
is a named `sorry` (J-Lagrange, or J-HM). The literature on T1' is marked "abstract/excerpts read"
and is used only to record status, not to prove a step.

Hand joins, no program checks them (each a named `sorry` where a theorem calls it):

* **J-Jacobi.** The Jacobi transformation `x = q2 - q1`, `X = q3 - (m1 q1 + m2 q2)/(m1+m2)` splits the
  kinetic and spin forms and the inertia: `K = (1/2)(μ|ẋ|² + ν|Ẋ|²)`, `ell = μ(x×ẋ) + ν(X×Ẋ)`,
  `I = μ|x|² + ν|X|²`, with `μ = m1 m2/(m1+m2)` and `ν = m3 (m1+m2)/M`. Standard; the identities are
  checked exactly here (on a grid).
* **J-Lagrange.** Every positive rational is a sum of four rational squares (textbook, from memory).
* **J-HM.** An indefinite non-degenerate form in `>= 5` variables over `Q` is isotropic (textbook,
  from memory). This is the general-mass input — the same theorem as the previous "up to Meyer".
* **J6.** Projecting from one rational point of a real ellipsoid gives rational points dense in it
  (the second root is a rational function of the data, checked in the program; the topology is by
  hand).
* **J-T1p.** `T1'` (with the Lagrange circle inside the open floored region) implies `int R != empty`
  (sibling Lemmas 2.4, 2.5, read).
* **J-CC.** A relative equilibrium is a critical point of `(E, L)` (`dE = ω dL`), so the Lagrange
  level is **singular**. Standard.

No float run is used. Every number the program checks is exact (`Fraction`); no float literal
appears.

## 1. Part (i): the velocity ellipsoid and the exact arithmetic input

Setting. Planar, `G = 1`, positive rational masses, rational `E0 < 0` and `L0 ≠ 0`, and `(E0, L0)` a
**regular** value of `(E, L)` (no relative equilibrium on the level). The level
`M = {E = E0, L = L0, centre of mass 0, momentum 0}` is a smooth 6-manifold off collisions. `M(Q)`
is its set of points with rational positions and velocities. `U(q) = Σ m_a m_b / r_ab`,
`I(q) = Σ m_a |q_a|²`, `K(v) = (1/2) Σ m_a |v_a|²`.

### 1.1 The ellipsoid is a diagonal two-block sphere (J-Jacobi, checked)

Write the velocity in Jacobi coordinates `(ẋ, Ẋ)` with `x = q2 - q1`, `X = q3 - (m1 q1 + m2 q2)/(m1 + m2)`,
`μ = m1 m2/(m1+m2)`, `ν = m3 (m1+m2)/M`. For a centred configuration `q` and velocity `v` with zero
momentum,
`K = (1/2)(μ|ẋ|² + ν|Ẋ|²)`, `ell_q(v) = μ (x × ẋ) + ν (X × Ẋ)`, `I = μ|x|² + ν|X|²`
(all standard; **checked exactly** in
`jacobi_coordinates_split_the_kinetic_and_spin_forms`). The level condition for a velocity at a fixed
shape is `G_q(v) = L0 (K(v) - E0) - U(q) ell_q(v) = 0`. Completing the square in `(ẋ, Ẋ)`:

    G_q(v) = (L0/2)( μ|ẋ - c1|² + ν|Ẋ - c2|² ) - U² I /(2 L0) - L0 E0,
    c1 = (U/L0) J x,   c2 = (U/L0) J X,   J(a,b) = (-b, a).

So the velocity ellipsoid `E_hat = {G_q = 0}` is

    E_hat  =  { |ẋ - c1|² + λ |Ẋ - c2|² = S },   λ = ν/μ,   S = (U² I - 2 L0²|E0|)/(μ L0²).

(Exact; **checked** in `the_velocity_ellipsoid_is_a_diagonal_two_block_sphere` on the `x0` shape over
the grid `{0,1,2}^4`, which determines a degree-`<= 2` polynomial. For `L0 < 0` multiply `G` by `-1`;
for `L0 = 0` the set `ell_q = 0` is a rational hyperplane and the argument is easier, see §1.4.)

**Lemma 1.1 (the arithmetic reduction).** For a rational-distance shape `q` (`U, I, c1, c2` rational,
`S > 0`), the ellipsoid `E_hat` has a rational point **iff** `S` is represented by the quaternary form
`<1,1,λ,λ>` (`μ - 0` scaling). No loss.

*Proof.* `(ẋ, Ẋ) ↦ (ẋ - c1, Ẋ - c2) = (s1, s2)` is a rational affine bijection; `v` is rational iff
`s` is. The equation is `|s1|² + λ|s2|² = S`, i.e. `S = a²+b²+λ(c²+d²)` with `s1 = (a,b)`,
`s2 = (c,d)`. ∎

**Lemma 1.2 (the squarefree part is the invariant).** If `λ = λ0 s²` with `λ0, s > 0` rational
(`λ0` squarefree), then `<1,1,λ,λ> ~ <1,1,λ0,λ0>`: `a²+b²+λ(c²+d²) = a²+b²+λ0((sc)²+(sd)²)` and
`(sc, sd)` ranges over all rational pairs. So the represented set depends only on `λ0`. (**Checked** in
`the_form_1_1_lambda_lambda_is_equivalent_to_its_squarefree_part`.)

### 1.2 The elementary case `λ0 ∈ {1,2}` — no Meyer

**Theorem 1.3.** For `λ0 ∈ {1,2}` the form `<1,1,λ0,λ0>` represents **every** positive rational, so
`E_hat` has a rational point for every rational-distance shape.

*Proof.* For `λ0 = 1`: `<1,1,1,1>` is a sum of four squares, and every positive rational is a sum of
four rational squares (J-Lagrange). For `λ0 = 2`: the exact identity

    x² + y² + 2 z² + 2 w²  =  x² + y² + (z+w)² + (z-w)²

(**checked** in `the_form_1_1_2_2_is_a_sum_of_four_squares`) shows `<1,1,2,2>` has the same
represented set as `<1,1,1,1>`, again universal by J-Lagrange. ∎

The bridge from a four-square representation of `S` to a rational point of `E_hat` is exact and
**checked**: for `λ = 9/32`, `S = e²+f²+g²+h²` gives `S = a²+b²+(9/32)(c²+d²)` with `a = e`,
`b = f`, `c = (4/3)(g+h)`, `d = (4/3)(g-h)`
(`a_four_square_decomposition_gives_a_rational_point`).

**The target regime has `λ0 = 2`.** For masses `(1, 1/2, 1/10)` (`x0`'s masses) the three Jacobi
trees give

    λ^(3) = 9/32,  λ^(2) = 121/32,  λ^(1) = 9/2,

all of squarefree part **2** (**checked** in `the_spin_coefficient_has_squarefree_part_two`). So
Theorem 1.3 applies to the whole `x0` regime: every rational-distance shape on its level has a
rational point on `E_hat`, with **Meyer replaced by Lagrange four-square**.

### 1.3 General masses: the input is exactly Hasse–Minkowski

**Proposition 1.4.** For general rational masses `λ = m3(m1+m2)²/(M m1 m2)`, with squarefree part
`λ0`. The form `<1,1,λ0,λ0>` is universal (so `E_hat` always has a rational point, so S2' holds)
**provided** Hasse–Minkowski holds: the five-variable form `Q = <1,1,λ0,λ0,-t>` has signature `(4,1)`
and is therefore indefinite; it is isotropic over every `Q_p` (dimension `>= 5`), and over `R`, so by
J-HM it is isotropic over `Q`; an isotropic vector has `e ≠ 0` (else `Q` is definite), giving
`t = a²+b²+λ0(c²+d²)`. ∎ So the general-mass density theorem rests on Hasse–Minkowski — the same
theorem as the previous "up to Meyer" version. The squarefree part `λ0` is the exact arithmetic
invariant that decides whether the elementary route of §1.2 covers the masses.
(`general_masses_reduce_to_hasse_minkowski`.)

### 1.4 Density of `M(Q)` in `M`

**Theorem 1.5 (S2').** For masses with `λ0 ∈ {1,2}` (in particular the `x0` masses), `M(Q)` is dense
in `M`, up to J-Jacobi, J6, J-Lagrange and the standard dimension count.

*Proof.*
1. **Good points are dense** (`the_bad_points_have_empty_interior_in_the_level`). A point is *good*
   if `q` is not collinear and `∇G_q(v) ≠ 0`. The bad set is the collinear configurations
   (dimension `<= 5`) and the single velocity minimising each `G_q` (dimension `<= 4`); both have
   dimension `< 6 = dim M`, so their union has empty interior. Goodness gives `Δ = -min G_q > 0`,
   hence `S > 0`.
2. **Rational-distance shapes are dense** (`a_rational_triangle_has_rational_sides`, J7). Rational
   half-angle tangents `u = tan(A/2)`, `w = tan(B/2)` give triangles with rational coordinates and
   rational sides `sin A, sin B, sin C`; rational `u, w` and rational rotations
   (`a_pythagorean_rotation_is_a_rotation`) are dense.
3. Given a good `(q*, v*)` and a rational-distance `q_hat` near `q*`: `S(q_hat) > 0`, and by
   Theorem 1.3 (for `λ0 ∈ {1,2}`) `S(q_hat) = a²+b²+λ(c²+d²)`; so `E_hat(q_hat)` has a rational
   point `s_0`.
4. **From one rational point to density** (J6, `one_rational_point_on_the_ellipsoid_gives_dense_rational_points`).
   Lines from `s_0` give rational points of `E_hat` dense in it, so there is a rational `s` near the
   point of `E_hat` corresponding to `v*`. Set `v = (ẋ, Ẋ)` accordingly.
5. **Land exactly on the level** (`a_rational_zero_of_the_five_variable_form_rescales_onto_the_level`).
   `λ_c = U(q_hat)/(K(v) - E0)` is rational and positive; `q = λ_c q_hat` has rational coordinates and
   `E(q,v) = E0`, `L(q,v) = L0`. As `q_hat → q*` and `v → v*`, `λ_c → 1`, so `(q, v) → (q*, v*)`. ∎

**Corollary 1.6 (the use).** Let `R = R(d, S1)` be the set of points of `M` whose forward orbit keeps
every gap `>= d` and the diameter `<= S1`, and `Fam` the union of the classical families. If
`int_M R != empty` then `R(Q) \ Fam != empty`: `int R \ Fam` is open and non-empty (`Fam ∩ M` has
dimension `<= 2` for `L0 != 0`, `c5-s2tail-C5-a` Lemma 3), and Theorem 1.5 puts a rational point in
it. This is the step from measure/interior to rational starts.

**Correction (what "rational point" means).** For rational positions and velocities the energy
condition is *multiquadratic* in the mutual distances (`b4-s2-tail-rational-o-points` §1), so `M(Q)` is
dense but is **not** the set of rational points of an algebraic variety; Theorem 1.5 is a density
statement, not a Zariski-density statement. The construction sidesteps this by using rational-*distance*
shapes, for which `U` and `I` are rational.

**Case `L0 = 0`.** Then `G_q = 0` means `ell_q(v) = 0`, a rational hyperplane of `V` (`ell_q` is not
the zero functional for non-collinear `q`: the rigid rotation `v_i = J q_i` gives `Σ m_i |q_i|² > 0`).
Rational points are dense in it, and step 5 applies with any `λ_c`. So the `L0 = 0` level needs no
arithmetic input at all.

## 2. Part (ii): the T1' claim is a non-sequitur, and T1' is open

**The lemma asks to refute T1'** — "the Lagrange circle is not Lyapunov stable in its level for any
Routh-stable rational masses ... so `int R` is empty in the Lagrange case". Two things are wrong, and
a third separates the two parts of the lemma.

**(a) The consequence does not follow (proved).** The sibling
`b4-s2-tail-b4-analytic-herman-wall-dichotomy` proves, unconditionally, `T1' ⇒ Lyap ⇒ int R != empty`
(Lemmas 2.4, 2.5). So T1' is a **sufficient** condition for "contains", not a necessary one; its
negation is compatible with `int R != empty`. Over the finite lattice the model
`(T1' = false, Lyap = false, int R != empty = true)` satisfies the true implications and violates
`not T1' ⇒ int R = empty` (`the_claimed_implication_from_not_t1_prime_to_empty_interior_is_false`).
So "`not T1'` ⇒ `int R = empty`" is **false**. (The task text carries the old, backwards reading;
the sibling already corrected it.)

**(b) "Stability only in measure" is not a refutation (proved, as logic).** KAM measure-stability and
Lyapunov stability are logically independent: both `(measure-stable, Lyapunov-stable)` and
`(measure-stable, not-Lyapunov-stable)` are consistent
(`measure_stability_does_not_decide_lyapunov_stability`). So the parenthetical reason in the task does
not support a refutation.

**(c) T1' is open, not false (status; literature).** T1' is the orbital stability of the Lagrange
circle: Lyapunov stability of the compact invariant set `Λ_Lag`. Xiang Yu (arXiv 1911.12269; abstract
and excerpts read, full text not) proves measure (KAM) stability for `beta < 1/27` off six resonant
values and states Lyapunov/orbital stability is solved only for the restricted 2-dof problem, the full
planar problem being open (Arnold diffusion in 3 dof). Schmah–Stoica note the reduced
energy–momentum method fails (index 2). Sosnitskii (Astron. J. 136, 2008; abstract read) claims orbital
*instability* but for the **spatial** problem. So the honest status of the planar T1' is **open**;
the program records it as the named `sorry` `the_lagrange_circle_is_lyapunov_stable_in_its_level`. The
literature found does not refute it.

**(d) The density theorem does not touch the Lagrange level (new).** A relative equilibrium is a
critical point of `(E, L)` (`dE = ω dL`, J-CC): the configuration is a central configuration, so
`(E0, L0)` is a **critical value** and the level through the Lagrange circle is **singular**, not one
of the regular fibres of Part (i) / Statement P. So the density theorem, and Corollary 1.6, are silent
on T1' and on `int R = empty` at the Lagrange level. The only proved relation among the three flags
(density on regular fibres `D`; `int R = empty` `H_M`; `T1'`) is `T1' ⇒ ¬H_M` (sibling Lemma 2.5, the
contrapositive of Lemma 2.4); `D` is free
(`the_density_theorem_is_silent_on_the_lagrange_level`). This sharpens why the task's "`int R` is
empty in the Lagrange case" is doubly unfounded: a non-sequitur, and about a level the density theorem
does not cover. The Lagrange level's rationality is checked
(`the_lagrange_level_is_rational_for_rational_masses`); the critical-value step is J-CC.

## 3. Sub-lemmas (program names)

Checked exactly by `chemlean` (no `sorry`):

1. `jacobi_coordinates_split_the_kinetic_and_spin_forms` — `K, ell, I` split in `(ẋ, Ẋ)`.
2. `the_velocity_ellipsoid_is_a_diagonal_two_block_sphere` — the completed-square identity.
3. `the_spin_coefficient_has_squarefree_part_two` — `9/32 = 2(3/8)²`, `121/32 = 2(11/8)²`,
   `9/2 = 2(3/2)²`.
4. `the_x0_shape_ellipsoid_has_a_positive_rational_radius_squared` — `S(x0) ≈ 11.9414 > 0` (exact).
5. `the_form_1_1_2_2_is_a_sum_of_four_squares` — `x²+y²+2z²+2w² = x²+y²+(z+w)²+(z-w)²`.
6. `a_four_square_decomposition_gives_a_rational_point` — the bridge to a point of `E_hat`.
7. `the_form_1_1_lambda_lambda_is_equivalent_to_its_squarefree_part` — depends only on `λ0`.
8. `a_rational_triangle_has_rational_sides`; `a_pythagorean_rotation_is_a_rotation` — density of
   rational-distance shapes.
9. `a_rational_zero_of_the_five_variable_form_rescales_onto_the_level` — the rescaling identity.
10. `one_rational_point_on_the_ellipsoid_gives_dense_rational_points` — the line identity (J6 algebra).
11. `the_bad_points_have_empty_interior_in_the_level` — the dimension count.
12. `the_claimed_implication_from_not_t1_prime_to_empty_interior_is_false` — finite lattice.
13. `measure_stability_does_not_decide_lyapunov_stability` — finite lattice.
14. `the_density_theorem_is_silent_on_the_lagrange_level` — finite lattice.
15. `a_rational_routh_stable_mass_choice_off_the_resonances` — masses `(1, 1/100, 1/1000)`,
    `beta < 1/27`, off the six resonances.
16. `the_lagrange_level_is_rational_for_rational_masses`.

Named `sorry` (what `--sorries` lists):

17. `lagrange_four_square_is_the_only_input_for_these_masses` — J-Lagrange.
18. `general_masses_reduce_to_hasse_minkowski` — J-HM.
19. `t1_prime_implies_interior_and_not_the_converse` — J-T1p.
20. `the_lagrange_level_is_singular_and_off_the_regular_fibres` — J-CC.
21. `the_lagrange_circle_is_lyapunov_stable_in_its_level` — open (T1').

The model-level theorems of §1 and §2 (1.1–1.6, Prop. 1.4 a–d) are proved by hand above (with
J-Jacobi, J6, J-Lagrange/J-HM, J-T1p, J-CC); the program checks the arithmetic, the polynomial
identities and the finite logic.

## 4. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-meyer-rational-density.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-meyer-rational-density.chem.py
```

The first prints

```text
b4-s2-tail-meyer-rational-density: for the x0 masses the planar level's rational points are dense
using only Lagrange four-square (no Meyer); general masses need Hasse-Minkowski; T1' is open and the
density theorem does not touch it.
three_bodies/leaves/b4-s2-tail-meyer-rational-density.chem.py: not finished (23 theorems; resting 6
on sorry, 7 on assumptions)
```

The second lists the five named `sorry` statements (items 17–21). No theorem is false. The seven
"assumptions" are the `given(...)` division guards. `ruff check` reports only long docstring lines
(E501), exactly as the sibling leaves do; `ruff format` leaves the file formatted. No float literal
is used. Only the two owned files were written; nothing was committed; the main checkout, other
worktrees and chemlean were not touched. Not run (as instructed for this fleet): pytest, and
`--sorries` on `general_theorem.chem.py`.

## 5. What is proved, and what is not

| Piece | Status |
| --- | --- |
| Lemma 1.1, `E_hat` has a rational point ⟺ `S ∈ <1,1,λ,λ>` | **proved** (Lemma 1.1 + checked reduction) |
| Lemma 1.2, `<1,1,λ,λ> ~ <1,1,λ0,λ0>` | **proved** (checked) |
| Theorem 1.3, universal for `λ0 ∈ {1,2}` | **proved** from J-Lagrange and the checked identity |
| The `x0` masses have `λ0 = 2` | **proved** (checked) |
| Prop. 1.4, general masses rest on Hasse–Minkowski | **reduced** to J-HM (the previous input) |
| Theorem 1.5, `M(Q)` dense in `M` (for `λ0 ∈ {1,2}`, incl. `x0`) | **proved-**conditional on J-Jacobi, J6, J-Lagrange |
| Corollary 1.6, `int_M R != empty ⇒ R(Q) \ Fam != empty` | **proved** from Theorem 1.5 and `c5-s2tail-C5-a` Lemma 3 |
| The consequence "`not T1'` ⇒ `int R = empty`" | **refuted** (unconditional finite logic) |
| "measure stability ⇒ `not T1'`" | **refuted** (unconditional finite logic) |
| `T1' ⇒ Lyap ⇒ int R != empty` | **conditional** on J-T1p (sibling Lemmas 2.4, 2.5, read) |
| T1' itself | **open** (named `sorry`); not refuted; literature in §2(c) |
| The Lagrange level is singular, off the regular fibres | **conditional** on J-CC (standard) |

The lemma's part (i) is now reached with an **elementary** arithmetic input (Lagrange four-square)
for the target regime's masses, and with Hasse–Minkowski in general; the previous version needed
Meyer for every mass. The lemma's part (ii) is not reached: the refutation it asks for is not
available, the consequence it draws is false, and T1' is open. The density theorem decides the
direction `int R != empty ⇒ rational starts off the families`; it says nothing about
`int R = empty`, which is the open slice-Herman statement (and is about the singular Lagrange level
when specialised there).
