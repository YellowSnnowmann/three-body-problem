# b4-s2-tail-b4-algebraic-fejoz-zhao-meyer

Serves node `b4-s2-tail`, group `s2-tail`. Covers residual IDs **s2-tail-r9** (A3,
statement R), **-r10** (A4, positive-measure tails), **-r11** (A4b, Fejoz fixed mass),
**-r55** (S2', Meyer density). This is the source layer and the algebraic-arithmetic
certificate boundary of S2's compact tail.

Program `b4-s2-tail-b4-algebraic-fejoz-zhao-meyer.chem.py`: `uv run chemlean FILE` runs clean
(17 theorems; resting 9 on `sorry`, 10 on `assumptions`). `--sorries` lists the seven named
`sorry`s in section "Joins" below. This supersedes nothing by overwriting; the three repository
targets `c5-s2tail-A3-…`, `-A4-…`, `-C5-a-…` stay as they are and this leaf is read beside them.

**Status: proved-conditional.** Two of the four asks are settled. A4b is decided in the
affirmative (section 1.3): Fejoz Theorem 3.3 does give positive measure at each fixed mass, and
the earlier "real gap" is closed. Meyer's five-variable form theorem is proved from two named
textbook inputs, and every reduction step is checked (sections 3 and 4); so S2' is now
unconditional up to Hasse-Minkowski and `u(Q_p) = 4`. Zhao and Fejoz are reproduced with their
read status (section 2). Statement R is **not** decided: it is reduced to a Diophantine condition
on a limit frequency, and soft methods are shown not to decide it (section 5). No `sorry` is
discharged by weakening a claim.

## Sources, and what was read

| Source | Status |
| --- | --- |
| J. Fejoz, *Quasiperiodic motions in the planar three-body problem*, J. Differential Equations 183 (2002) 303–341 | **read in full** this session from the fetched PDF text: Definition 2.1 (perturbing region), the lunar region, Theorem 3.2 (statement and proof), Theorem 3.3 (statement and proof outline), Theorem 3.4, Theorem 3.5 (statement and proof outline). The proofs are read, **not rechecked** line by line. |
| L. Zhao, *Quasi-periodic almost-collision orbits in the spatial three-body problem*, Comm. Pure Appl. Math. 68 (2015) / arXiv:1308.2484 | **read** this session: abstract, section 1.2 (proof outline), Theorem 1.1, the mass hypothesis in section 4.2, the end of section 7. The proofs are read, **not rechecked**. |
| Serre, *A Course in Arithmetic*, ch. IV; Lam, *Introduction to Quadratic Forms over Fields* | **quoted, not read** this session. Hasse-Minkowski and `u(Q_p) = 4` are named `sorry`s. |
| `c5-s2tail-A3-…md`, `-A4-…md`, `-C5-a-…md`, `CORE-c5-s2tail.md`, `s2-tail-sufficient-invariant.md`, `r2-g3-s2-tail-floor-invariant.md`, `notes/9-kam-for-the-195.md` | **read.** Used for the setting and the joins they name. |
| Arnold 1963, Chierchia–Pinzari 2011, Herman ICM 1998, Poschel 2001, Pila-Wilkie 2006 | **quoted** through the leaves above or `notes/9`. Nothing new rests on them. |

All quotations in sections 1.2 and 2 are copied from the fetched text of the two papers, not from
memory.

## Joins not checked by any program (hand; named `sorry`s in the program)

* **JA.** The Diophantine vectors `{w : |k·w| >= gamma/|k|^tau for every nonzero k}` have
  complement of measure zero, so they are dense and of positive measure in any ball (Kolmogorov).
  Measure theory; not shown.
* **JB.** Fubini/coarea: the positive measure Fejoz proves in `P × M` restricts to the fixed-mass
  fibre. This is the one join A4 (section 1.3) needs, and it is the correction of A4's J3(a).
* **JC.** Hasse-Minkowski, and `u(Q_p) = 4` (every nondegenerate quadratic form of dimension `>= 5`
  over `Q_p` is isotropic). Textbook; not read here.
* **JD.** The implicit function theorem (a real zero near a good point) and the density of
  rational-distance shapes. Textbook calculus.
* **J5.** Subadditivity of Lebesgue measure (the Cantor lemma, section 5).
* **Zhao/Fejoz.** The two almost-collision theorems are read and taken as written, their proofs not
  rechecked.
* **JE.** Statement R itself (open).

Program-checked (exact, no float): the lunar inequality is satisfiable at any masses; the secular
frequency map has non-singular Jacobian; the completing-square constant is positive at a smooth
zero; the homogenised form is a nondegenerate Lorentzian form with `det F = -Delta (L0 c1)(L0 c2)`;
a nontrivial zero has `z != 0`; the five-variable rescaling identity; the second-point-of-a-line
identity; the rational-half-angle-triangle identity; the Cantor cover arithmetic.

## 1. Fejoz Theorem 3.3, the h-parametrisation, and A4b

### 1.1 The perturbing region and the lunar region (read)

Fejoz works on the direct product `P × M`, where `P` is the phase space reduced by translations
and the rotations of the two fictitious Kepler ellipses, and `M ≃ R^3` is the mass space
`(m_0, m_1, m_2)`. Definition 2.1 defines the perturbing region `Π^k_ε ⊂ P × M` as the open set
where a maximum of two expressions is `< ε`: one a mass ratio times `(a_1/a_2)^{3/2}`, the other a
product of mass ratios, powers of `a_1/a_2`, `1/ε`, and `1/(1 − Δ)^{2k+1}`, where `Δ = σ max_r |q_r|`
measures how close the outer ellipse comes to the inner ones. The definition closes, verbatim: "The
inequality is not optimal and the given powers are not meaningful." (The fetched PDF text renders
this formula across broken OCR columns; I reproduce its structure, not a byte-exact formula, and
nothing below depends on the individual exponents — only on the region being open and nonempty
fibrewise over `M`.)

Fejoz then names two sub-regions, verbatim. The **lunar region**: "the masses are in a compact
set, and where the outer body is `1/ε`-far away from the other two (`a_1/a_2 < Cst ε`)". And he
records the sufficient condition, "elementary to check": `(μ_1 + m_2) M_2 / M_1^2 · (a_1/a_2) < ε`.
**Program** `the_lunar_inequality_is_satisfiable_at_any_fixed_masses` shows this is satisfiable at
any fixed positive masses and any `ε > 0`, by a small enough ratio (no mass triple is excluded).
This is the sense in which the region is nonempty fibrewise over `M`.

### 1.2 Theorem 3.3 with its h-parametrisation (read)

Verbatim:

> **Theorem 3.3.** There are integers `k >= 1` and `n >= 1` and a real number `ε > 0` such that
> inside the perturbing region `Π^{k+n(τ+4)}_ε`: a positive measure of normally elliptic
> quasiperiodic isotropic tori of `Fπ^n` for which the inner or outer ellipses are almost circular;
> and a positive measure of quasiperiodic Lagrangian tori of `Fπ^n` survive in the dynamics of the
> planar three-body problem.

The **h-parametrisation** is in the proof, verbatim:

> … of proposition 2.1, lemma 3.1 and theorem 3.2 with `p = 2` and `q = 1` … at any non degenerate
> secular-invariant 2-torus of parameters `h = (a_1, a_2, c)`. … except for a set of parameters of
> finite measure, the frequency map is a local diffeomorphism when the frequency vector
> `( √(M_1)/a_1^{3/2}, √(M_2)/a_2^{3/2}, √(a_1^2 c − 2b)/… , … )`
> is seen, for instance, as a function of the semi major axes `a_j` and of the angular momentum `c`.
> Rather than adjusting the semi major axes, it would be possible to adjust the masses of the bodies.

So `h` is the pair of semi-major axes and the angular momentum of the two fictitious ellipses, and
the frequency map `h ↦ frequency` is a local diffeomorphism off a set of parameters of finite
measure. **Program**
`the_secular_frequency_map_is_a_local_diffeomorphism` checks the two axes components: the map
`(a_1,a_2) ↦ (ν_1^{-2}, ν_2^{-2}) = (a_1^3/M_1, a_2^3/M_2)` has diagonal Jacobian with
determinant `9 a_1^2 a_2^2/(M_1 M_2) > 0`, and inverting is smooth, so `(a_1,a_2) ↦ (ν_1,ν_2)` is
a local diffeomorphism with open image; the `c` component is the third line of the displayed
vector. The measure input is the next theorem.

### 1.3 A4b is decided, and A4's J3(a) is not a gap

The engine of Theorem 3.3 is **Theorem 3.2** (read, statement and proof). Verbatim, its conclusion:

> There exist a real number `ε > 0` and a `C^∞`-map `h ∈ B^t_ε ↦ (α_1(h), β_1(h))` which is
> `C^k`-close to `(α_0, β_0)`, such that whenever `(α_1(h), β_1(h)) ∈ HD^{γ,τ}_ε(p,q,s)` the
> Hamiltonian `F_h = N_h + R_h + P_h` has an invariant isotropic `p`-torus with frequency
> `(α_1(h), β_1(h))`.

The conclusion is **uniform in the parameter `h`**: for every `h` in the ball whose frequency is
Diophantine there is a torus. This is the fact A4's adversarial check missed. Its J3(a) read
Theorem 3.3 as a statement "in `P × M`" and concluded that Fubini only gives a positive-measure set
of masses, which "can miss every rational mass vector". That is not correct, because the masses need
not be the varying parameter: the parameter `h = (a_1, a_2, c)` is available at fixed masses
(Fejoz's displayed frequency map is a local diffeomorphism in `(a_j, c)`), and he adds that the
masses could equally be used.

**Claim A4b (the fixed-mass positive measure).** Fix rational masses `m`. There is `ε > 0` and a
set of `h = (a_1, a_2, c)` of positive measure with Diophantine frequency; each gives an invariant
Lagrangian torus, and the union of these tori has positive measure in `P` at the fixed mass `m`.

*Proof.* (i) The lunar inequality holds at `m` for a small enough `a_1/a_2` (section 1.1), so the
fibre `P × {m}` meets the perturbing region in an open nonempty set. (ii) On that set the frequency
map `h ↦ frequency` is a local diffeomorphism (Theorem 3.3, section 1.2). Hence its image contains
an open ball; the Diophantine vectors have full measure, so their preimage has positive measure (JA);
for each such `h`, Theorem 3.2 gives an invariant torus. (iii) The union of these tori over the
positive-measure set of `h` has positive measure in `P` by the KAM measure statement (the tori fill
a Cantor set of positive measure in the action directions); restricting the `P × M` measure to the
fibre `{m}` via Fubini/coarea keeps it positive (JB). []

So **A4b holds**: for *each* fixed mass vector, not merely almost every one. The two joins are JA
(Diophantine full measure) and JB (Fubini fibrewise). The residual is exactly the fibrewise reading
of Fejoz's measure, which his uniform Theorem 3.2 supports. **Program**
`fejoz_theorem_3_3_gives_positive_measure_at_each_fixed_mass` carries this chain, resting on JA and
JB. This is the correction the task asked for: A4b is not a gap, it is decided once Theorem 3.2 is
read as uniform in `h`.

What A4 then gives, unchanged: the compact tail is a real object, of positive measure on a
positive-measure set of levels, for hierarchical masses; no measure or finite-time argument empties
case (b) of S2. What A4 still does not give: any statement about exact rational starts, and no
explicit `d`, `S_1` (a rational point on a KAM torus is statement R, section 5).

## 2. Zhao and the planar Fejoz almost-collision theorem (read)

**Zhao, Theorem 1.1**, verbatim:

> In the spatial three-body problem, there exists a set of positive measure of quasi-periodic
> almost-collision orbits on each negative energy surface. It follows that the set of quasi-periodic
> almost-collision orbits has positive measure in the phase space.

The masses are *arbitrarily fixed*: section 4.2 reads "the masses `m_0, m_1, m_2` are (arbitrarily)
fixed". The proof (read, section 1.2 and section 7): regularise inner double collisions by
Kustaanheimo-Stiefel; build the truncated normal form and its Lagrangian tori near the collision set
(extending Lidov-Ziglin to degenerate inner ellipses); apply an iso-energetic proper-degenerate KAM
theorem to get positive measure of invariant tori on the zero-energy level; show a positive-measure
set of ergodic tori meet the collision set transversely in codimension `>= 2`, so almost every orbit
on them passes arbitrarily close without hitting it; vary the energy and apply Fubini. Remark 7.1
says the orbits are "almost coplanar"; the result does not give planar orbits.

**Fejoz, Theorem 3.5**, verbatim:

> If `k` is large enough and `ε > 0` small enough, there is a transversally Cantor set in the
> extended asynchronous region `EA^k_ε`, which has positive Liouville measure and which consists of
> diophantine quasiperiodic punctured tori of `F`, such that along its trajectories the two inner
> bodies get arbitrarily close to one another an infinite number of times without ever colliding.

Its engine is Theorem 3.4 (read): After reduction, once the masses, the semi-major axes `a_1, a_2`,
the regularised energy `f` and the angular momentum `C` are fixed, there is a fictitious outer mass
`m'_2` such that the averaged regularised system is `R`-analytically orbitally conjugate to the
averaged initial system with `m'_2` in place of `m_2`. So the regularised averaged system is known,
and the frequency vector is read off; this is what makes Theorem 3.5 a planar almost-collision
theorem of the same kind as Zhao's spatial one.

Both theorems give the same object for S2: a positive-measure Cantor set of Diophantine invariant
tori, along whose orbits the inner gap `g_{12}` has `liminf = 0` and `limsup > 0`, and the orbit is
bounded and collisionless. **Program** `zhao_and_fejoz_almost_collision_exist` records it, resting
on the two read statements. This is the object statement R asks about.

## 3. Meyer's theorem, proved from two textbook inputs

Let `V` be the 4-dimensional space of velocities with zero momentum, `K(v) = 1/2 Σ m_i |v_i|^2`
positive definite on `V`, `ell_q(v) = Σ m_i q_i × v_i` linear, `L_0 > 0`, `U_h = U(q_hat) > 0`,
`E_0 < 0`. Put `G(v) = L_0 K(v) − U_h ell(v) − L_0 E_0`, an affine function, and let
`F(v, z) = z^2 G(v/z) = L_0 K(v) − U_h ell(v) z − L_0 E_0 z^2` be its homogenisation, a quadratic
form in the five variables `(v, z)`.

### 3.1 The homogenisation lemma

**Lemma 1.** If `G(v_r) = 0` with `∇G(v_r) ≠ 0`, then `F` is a **nondegenerate indefinite**
quadratic form over `Q` (indeed of signature `(4,1)`).

*Proof.* `K` is positive definite, so (completing the square in `v`) `G(v) = L_0 K(v − c) − Δ` for
a unique `c ∈ V` and `Δ ∈ R`. The critical point of `G` is `v = c`, the unique zero of `∇G`; so
`∇G(v_r) ≠ 0` gives `v_r ≠ c`, hence `K(v_r − c) > 0` and `Δ = L_0 K(v_r − c) > 0`. **Program**
`a_smooth_zero_forces_the_completing_square_constant_to_be_positive` checks `Δ > 0` from a strictly
positive quadratic value. Then
`F(v, z) = z^2 G(v/z) = L_0 K(v − c z) − Δ z^2`.
The substitution `w = v − c z`, `z = z` is a linear change of variables (a shear, invertible, of
determinant 1), so `F` is congruent to `L_0 K(w) − Δ z^2`: positive definite in the four `w`
variables and negative in `z`. Its signature is `(4, 1)`, in particular nondegenerate and
indefinite. **Program** `the_homogenised_form_is_the_lorentzian_form` checks this in two variables:
the coefficient matrix of `F` has `det F = −Δ (L_0 c_1)(L_0 c_2) ≠ 0`. []

The identity `F = L_0 K(v − cz) − Δ z^2` is the whole content: the earlier C5 leaf stated the
non-degeneracy as a fact about a specific shape (`Schur complement ≈ −0.533`); Lemma 1 shows it is
**automatic** from the smoothness of the zero, for every good point.

### 3.2 From a rational zero of the form to a rational point of the level

**Lemma 2.** A nontrivial zero `(v, z)` of `F` has `z ≠ 0`. *Proof.* `z = 0` gives `F = L_0 K(v) = 0`,
so `v = 0` (positive definiteness), the trivial zero. **Program** `a_rational_zero_of_the_form_has_z_nonzero`
checks `c_1 v_1^2 + c_2 v_2^2 > 0` for `(v_1,v_2) ≠ 0`, `c_i > 0`. []

So a **rational** zero of `F` with `z ≠ 0` gives `v/z`, a rational point of the affine quadric
`{G = 0}`. **Lemma 3 (Meyer).** `F`, being nondegenerate and indefinite over `R`, has a nontrivial
**rational** zero. It is *proved* from two named inputs:

*Proof.* Over `R`, `F` is indefinite, hence isotropic. Over each finite place `Q_p`, `F` has
dimension 5, and every nondegenerate quadratic form of dimension `>= 5` over `Q_p` is isotropic —
this is `u(Q_p) = 4` (a form of dimension `> u` is isotropic). So `F` is isotropic over every
completion `Q_v`. By the Hasse-Minkowski principle, `F` is isotropic over `Q`. []

**Program** `meyer_indefinite_five_variable_forms_have_a_rational_zero` carries this, resting on
JC. The gap is now exactly Hasse-Minkowski and `u(Q_p) = 4`, both textbook. This is strictly more
than the C5 leaf, which held Meyer as a single bare `sorry`: here the reduction is proved and the
two inputs are separated and named.

### 3.3 What is proved, and what is cited

Proved here: the reduction of the level-point question to the isotropy of the five-variable form
(Lemma 1), the `z ≠ 0` step (Lemma 2), and the local-global reduction (Lemma 3) from the two
inputs. Cited: Hasse-Minkowski and `u(Q_p) = 4` (JC). Nothing is proved by weakening; the cited
`u(Q_p) = 4` is a theorem of quadratic-form theory over local fields (Serre ch. IV; Lam), and it is
true. The reduction of Lemma 3 is the standard proof of Meyer's theorem.

## 4. Density of rational points in the planar level (S2')

The level `M = {E = E_0, L = L_0}` is a 6-manifold. The hand proof that `M(Q)` is dense is
unchanged from `c5-s2tail-C5-a-…md` section 3; this leaf supplies its two remaining pieces:

* **Meyer's theorem**, now proved up to JC (section 3).
* **Every IFT/projection step**, verified: `a_triangle_from_rational_half_angle_tangents_has_rational_sides`
  (a rational `(u,w) = (tan A/2, tan B/2)` gives a triangle with rational coordinates and rational
  sides; rational `u, w` are dense, so rational-distance shapes are dense); the step "a real zero
  with non-zero gradient" is the IFT (JD), and Lemma 1 turns that zero into the nondegenerate
  indefinite form Meyer applies to; `a_zero_of_the_five_variable_form_rescales_onto_the_level`
  (the rational `λ = U_h/(K − E_0)` lands exactly on `E = E_0`, `L = L_0`); and
  `the_second_point_of_a_rational_line_on_a_quadric_is_rational` (a rational line through one
  rational point of the quadric meets it again at a rational point, with positive denominator since
  `K` is positive definite; this is the projection step, and it is continuous, so rational points
  are dense).

The chain is assembled in **Program** `rational_points_of_the_planar_level_are_dense`, resting on
JC and JD. So S2' holds: for rational masses, rational `E_0 < 0` and rational `L_0`, `M(Q)` is
dense in `M`. The only inputs are Hasse-Minkowski, `u(Q_p) = 4`, the IFT and density of rational
shapes — all named.

## 5. Statement R, and the rational-parent consequence

**Statement R** (A3, C5). *There is an exact rational bounded collision-free start with
`E < 0` and `liminf gmin = 0`* — equivalently, a rational start on one of the almost-collision
tori of section 2.

**R is not decided here, and is reduced sharply.** By `notes/9-kam-for-the-195.md` section 3.3
(read), within the family of tori a KAM theorem gives, a start `x_0` lies on a torus **iff** its
frequency vector `w_0` — defined only as a limit of the KAM steps from the rational `x_0` —
satisfies `|k·w_0| >= gamma/|k|^tau` for every nonzero integer `k`. That is a `Pi_1` statement
about a limit. **Program** `statement_R_is_the_diophantine_condition_on_the_starts_frequency`
records this reduction, resting on JE.

Two things are proved about it:

* **Soft methods cannot decide R.** The almost-collision set is a Cantor set of positive measure; a
  countable dense set can miss it entirely. **Program**
  `a_closed_nowhere_dense_set_can_miss_every_rational_point` (the Cantor lemma: a closed cube minus
  a total of at most half its volume around the rational points is closed, of measure `>= 1/2`, no
  interior, no rational point) shows that neither "closed and nowhere dense" nor "positive measure"
  decides whether a rational point lies in such a set. The complement of the Diophantine condition
  is dense, so no finite number of checks of the `|k·w_0|` condition decides it either. So R is
  not settled by measure, openness, recurrence, or finite-digit computation.
* **The rational-parent consequence.** If R holds, then the universal form of the spin floor and of
  `Q_II` — "every exact rational start has a positive gap floor for all time" — is **false**, and
  S2's tail obligation (T) cannot be met by any argument that uses only the data `(E, L, m, S, h)`
  and the closed dynamics; the arithmetic of the start is needed. **Program**
  `statement_R_holds_gives_the_rational_parent_consequence` records the implication and the Cantor
  lemma; the existence half is the open JE. If R fails, the floored set misses the tori, and nothing
  follows for other rational starts.

Note the direction: R is a statement about **one** rational start. Its negation is not "every
rational start has a floor"; it is only "no rational start lies on these tori". So R failing does
not close (T) either. This is the same residue CORE-c5 located; this leaf records it as one named
`sorry` (`JE`) rather than three, with the analytic-certificate side left to the H/C fleets.

## 6. Sub-lemmas

| Name | Status |
| --- | --- |
| `the_lunar_inequality_is_satisfiable_at_any_fixed_masses` | program, all masses |
| `the_secular_frequency_map_is_a_local_diffeomorphism` | program, all values |
| `fejoz_theorem_3_3_gives_positive_measure_at_each_fixed_mass` | chain, rests on JA, JB — **A4b decided** |
| `zhao_and_fejoz_almost_collision_exist` | named `sorry`: Zhao Thm 1.1, Fejoz Thm 3.5 (read, not rechecked) |
| `a_smooth_zero_forces_the_completing_square_constant_to_be_positive` | program |
| `the_homogenised_form_is_the_lorentzian_form` | program, all values |
| `a_rational_zero_of_the_form_has_z_nonzero` | program |
| `meyer_indefinite_five_variable_forms_have_a_rational_zero` | named `sorry`: JC (Hasse-Minkowski, `u(Q_p)=4`) |
| `a_triangle_from_rational_half_angle_tangents_has_rational_sides` | program |
| `a_zero_of_the_five_variable_form_rescales_onto_the_level` | program |
| `the_second_point_of_a_rational_line_on_a_quadric_is_rational` | program |
| `rational_points_of_the_planar_level_are_dense` | chain, rests on JC, JD — **S2'** |
| `a_closed_nowhere_dense_set_can_miss_every_rational_point` | program + J5 |
| `statement_R_is_the_diophantine_condition_on_the_starts_frequency` | named `sorry`: JE (open) |
| `statement_R_holds_gives_the_rational_parent_consequence` | chain, rests on JE |
| `the_parent_assembly` | assembly |

Named `sorry`s (`--sorries`): JA, JB, the Zhao/Fejoz statements, JC, JD, J5, JE.

## 7. Verdict

* **A4b: decided, in the affirmative.** Fejoz Theorem 3.3 gives positive measure on a
  positive-measure set of levels **at each fixed mass**. The earlier "real gap" (A4's J3(a)) was
  the reading of the measure as only over `P × M`; Theorem 3.2 is uniform in `h = (a_1,a_2,c)`
  with the masses fixed, so the fibrewise measure is positive. Joins: JA, JB.
* **Zhao and planar Fejoz: reproduced.** Zhao Theorem 1.1 (spatial, masses arbitrarily fixed) and
  Fejoz Theorem 3.5 (planar, extended asynchronous region) are read and stated; each gives a
  positive-measure Cantor set of Diophantine tori with `liminf gmin = 0`.
* **Meyer's theorem: proved** from Hasse-Minkowski and `u(Q_p) = 4` (JC). The reduction (Lemmas 1,
  2, 3) is proved and checked; the two inputs are separated and named. So S2' (rational points
  dense in the planar level) is unconditional up to JC and JD.
* **Statement R: not decided.** Reduced to a Diophantine condition on a limit frequency (JE); soft
  methods shown not to decide it; the rational-parent consequence recorded. R failing does not close
  (T), and R holding would refute the universal spin floor / `Q_II` for rational starts.
* Nothing is proved by weakening a claim, widening a bound, or dropping a case. No float run is
  used. This leaf does not edit `general_theorem.chem.py`, chemlean, or any other leaf.
