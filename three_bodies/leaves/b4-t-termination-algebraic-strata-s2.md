# b4-t-termination-algebraic-strata-s2: a new obstruction, and strata properness

Group t-termination, node T3 of [LEAF_B.md](../../LEAF_B.md) (coverage of every rational input), the
c4-t3 strategy S2 (algebraic stratification). Residual ids **t-termination-r44 to t-termination-r49**,
that is the six leaves `c4-t3-s2-l1 .. l6` (`B-NONH-AUDIT.md` section 10).
Program: [b4-t-termination-algebraic-strata-s2.chem.py](b4-t-termination-algebraic-strata-s2.chem.py)
(`uv run chemlean FILE`: 25 theorems, all pass, 14 rest on a named `sorry`; `--sorries` lists those 14).

## Status

**reduced, with two new theorems, one former open step advanced, and one over-strong form refuted.**
The lemma is the conjunction of six obligations (Z1 to Z6 below). The previous pass reduced it to
three open statements (L1-fibre, O_3b, PB) and refuted two of the inferences a reader might take;
that reduction is **not repeated here** (it is cited as J-R and used). This pass adds:

* **N1 (new, complete).** On any level of the planar three-body problem that contains a **relative
  equilibrium**, there is no rational function `tau` with `L tau = 1` that is **regular at a point of
  the orbit**. Proof: a relative equilibrium is a **periodic orbit**; on its Zariski closure (a
  rational curve) the flow is a rotation, and a rational `R` with `i omega z R'(z) = 1` would have
  `R' = 1/(i omega z)`, impossible by a residue count. The exact Picard / BLLM time function is a
  **regular** function, so this blocks that mechanism at relative-equilibrium levels. It **advances
  the "time function" case of Q1 of `c4-t3-s2-l3`** (its first test, `D tau = 1`), which the previous
  pass left wholly open.
* **N1-false (new).** The **unconditional** form — "no rational `tau` with `L tau = 1` on a level
  with a periodic orbit" — is **FALSE**. On `A^3` with `X = y^2 d/dy + omega (x d/dw - w d/dx)` the
  set `{y = 0, x^2 + w^2 = r^2}` is a periodic orbit and `tau = -1/y` is rational with `L tau = 1`
  and poles along the whole orbit (checked exactly in the program). So the regularity hypothesis in
  N1 is not removable, and the general Q1 `D tau = 1` case stays open. This is the precise
  obstruction the strategy has to live with.
* **N2 (new, partial).** Two named sorries of `c4-t3-s2-l4` are closed: the Euler slope `k` is
  rational for a rational start (sorry 5), and a standard stratum meets a classical level in a
  proper closed subset (sorry 4) by a dimension argument for the strata of dimension less than the
  level, with an explicit rational non-planar witness for the equal-dimension planar stratum.

Everything else — L1-fibre, L1-bound, the fibre irreducibility, PB, O_3b, list completeness, the
Darboux extension, Dens, A1 — stays **open**, each with a named `sorry` in the program. No node of
the tree is closed.

## What this file adds over the previous pass, and what it does not

`b4-t-termination-c4-zariski-s2.md` (read) reduced the lemma to `L1-fibre and O_3b` and recorded
three refutations. It left the Q1 "time function" case as a named open `sorry`
(`no_rational_time_function_on_the_three_body_level`). **N1 resolves that case negatively at
relative-equilibrium levels** — a non-empty explicit family of rational levels. It does **not** give
O_3b; it removes one route to *refuting* O_3b by analogy with Picard, and it is a structural datum a
future proof of O_3b can use.

## The lemma, stated exactly

Same setting as the previous pass: rational masses, `G = 1`, the lifted three-body field of
`c4-t3-s2-l1`/`t2` (`s_ij = 1/r_ij`, polynomial field, rational coefficients), a **rational level**
`M_c` of the classical integrals `c = (E, L)`, centre of mass and linear momentum removed (reduced
reading (R)). The lemma is the conjunction:

* **Z1 (L1-fibre).** At each rational `c0` and component `Y` of `M_c0`: (a) no non-constant rational
  first integral; (b) a uniform degree `d0`; (c) `Y` is geometrically irreducible.
* **Z2 (PB).** A computable `D(c0) >= d*(Y)` on every rational level (`d*` exists: `s2-l2` Thm 9,
  on J-JHG).
* **Z3 (O_3b).** `M_c` has finitely many orphans.
* **Z4 (strata).** The standard strata are exactly the computable part of `Z_all`, five `s2-l4`
  sorries discharged, list complete.
* **Z5 (Darboux).** The low-degree Darboux search extended to all masses, planar and spatial, degree
  `>= 4`, modulo the level.
* **Z6 (A1).** `Z_all(M_c)` closed and proper, A1-unif, Dens, irreducibility of the lifted `M_E` (or
  (Z-ii) at every rational `c'`), and a rank-3 point of `L` in each open piece.

**J-R (the previous reduction, read, NOT re-proved here).** On the join **J-JHG**
(Jouanolou-Hrushovski, as Bell-Moosa-Topaz Cor. 1.2: a D-variety with infinitely many codimension-one
D-subvarieties has a rational first integral), and for `Y` irreducible over C,
`Z_all(Y) closed and proper  <=>  L1(Y) and O_3b(Y)`. This is the previous pass's Theorem R. It is
used below as a statement; its proof is there and is not repeated.

## N1. No rational time function at a relative-equilibrium level

Write `L` for the field and take the planar problem with equal masses `1`.

**N1.** Let `M_c` be a level that contains a relative equilibrium with orbit `gamma`. Then there is
no rational function `tau` on `M_c` with `L tau = 1` that is **regular at a point of `gamma`**.
Equivalently: every rational `tau` on `M_c` with `L tau = 1` has its pole locus containing all of
`gamma`; there is no D-map `tau: (M_c, L) -> (A^1, d/dt)` regular on `gamma`.

**N1-false (why the regularity hypothesis is not removable).** The **unconditional** form — "there
is no rational `tau` at all with `L tau = 1`" — is **FALSE**. Let `A^3` have coordinates `(y, x, w)`
and take the polynomial field

  `X = y^2 d/dy + omega (x d/dw - w d/dx)`,  `omega != 0` rational.

The plane `{y = 0}` is invariant and the circle `gamma = {y = 0, x^2 + w^2 = r^2}` is a periodic
orbit of the rotation part. The rational function `tau = -1/y` satisfies `L tau = X(y) * d tau/dy =
y^2 * (1/y^2) = 1`, and its pole locus `{y = 0}` contains all of `gamma`. The program checks this
exactly (Part 2b, `a_periodic_orbit_can_carry_a_rational_time_with_poles`): the field is `y^2 d/dy`
times the rational `-1/y`, whose derivative is the constant `1`. So a rational time function *can*
exist at a periodic orbit, provided its poles are allowed to run along the orbit. This is the
precise obstruction: the strategy cannot claim the unconditional statement, only N1.

**The relative equilibrium and its level (exact, program Part 1).** Take the equilateral triangle of
side `a = 675/121`, centroid at the origin, and the rigid-rotation velocities `v_i = omega J q_i`
with `omega = 1331/10125`. The program checks, in `Q(sqrt 3)`, that

* the triangle is equilateral (`|q_i - q_j|^2 = a^2`) with `sum q_i = 0`;
* the rigid rotation satisfies Newton's law: the acceleration `-omega^2 q_i` equals
  `sum_{j != i} (q_j - q_i) / a^3`, because `omega^2 = 3/a^3`;
* the level data are **rational**: `omega^2 = 3/a^3`, `H = (1/2) sum |v_i|^2 - 3/a = -3/(2a) =
  -121/450`, `L = sum q_i x v_i = omega a^2 = 45/11`, and `E L^2 = -9/2`;
* `sum |v_i|^2` and `L` recomputed from the vectors match these formulas, and the centre of mass and
  linear momentum vanish.

So `QPOS, VPOS` is a genuine solution `t -> (R(omega t) q_i, omega J R(omega t) q_i)`, and it is
**periodic**: `q_i(t + 2 pi / omega) = q_i(t)`. Its orbit lies on the rational level
`c* = (-121/450, 45/11)`.

**Proof of N1.** Let `gamma` be the orbit and `C` its Zariski closure in the lift. Because the
solution is the rigid rotation, `C` is the image of `theta -> R(theta)(QPOS, VPOS)`, a real circle
whose complexification is a conic; write `z = x_1 + i y_1` for the complex coordinate of body 1 and
`z(theta) = e^{i theta} z(0)`. `C` is invariant under the flow (`C` is an orbit closure, and `M_c` is
invariant and closed), so restriction of functions is a field map `C(M_c) -> C(C)` that commutes with
the derivations, and `C(C) = C(z)` with the flow-derivation equal to `i omega z d/dz` (the generator
of `z -> e^{i omega t} z`). Suppose `tau in C(M_c)` has `L tau = 1` and is **regular at a point of
`gamma`**. By the equivariance `tau(R(theta) p) = tau(p)` of the rigid rotation, regularity at one
point of `gamma` gives regularity on all of `gamma`; a rational function with no pole on a nonempty
open subset of the irreducible curve `C` is regular on `C`. So `f = tau|_C` lies in the coordinate
ring `C[C]`, which embeds in `C(C) = C(z)`. Then `i omega z f'(z) = 1`, i.e. `f'(z) = 1/(i omega z)`.
But `f` is rational, so `f'` is a rational function whose residue at **every** point of `C*` is 0: in
the local expansion `f = sum_{k >= -m} a_k z^k`, `f' = sum_{k != 0} k a_k z^{k-1}` has `z^{-1}`
coefficient `0 * a_0 = 0` (the program checks the monomial fact for every `k` in `[-8, 8]` and a
truncated series). Yet `Res_{z=0} (1/(i omega z)) = 1/(i omega) != 0`. Contradiction. Hence no such
regular `tau` exists. `square`

(Without regularity the step `f in C[C]` fails: `tau` may have poles on `gamma`, and indeed the
`tau = -1/y` of N1-false does. That is exactly why the hypothesis is present and the unconditional
form is false.)

**The same argument at every relative-equilibrium level.** The proof uses only: (i) the solution is a
rigid rotation, so the orbit closes up and its closure is a rational curve on which the flow is a
rotation by a nonzero rate `omega`; (ii) the flow-derivation on that curve has no rational primitive;
(iii) `tau` is regular at a point of the orbit, so it restricts to the coordinate ring of the closure.
All three hold for every Lagrange configuration and every Euler (collinear) configuration, so N1 (with
the regularity hypothesis) holds at every Euler or Lagrange critical level `E L^2 = -kappa_k`, for
arbitrary rational masses. The exact data above pin one such level; the argument is uniform in the
masses.

**What N1 decides, and what it does not.**

* It decides the first test of Q1 of `c4-t3-s2-l3` — "a rational `tau` with `D tau = 1`" — at every
  relative-equilibrium level for `tau` **regular on the orbit**, **negatively**. The pinned sixth
  Painleve example of that leaf builds its whole basis around a coordinate `tau` with `D tau = 1`,
  and the time function of the Picard/BLLM mechanism is regular, so that construction cannot be
  transplanted, and O_3b cannot be *refuted* by analogy with it there. This is the "property of the
  three-body field the Picard field does not have" that `c4-t3-s2-l3` section 6 asks for, made
  explicit. N1-false shows the result is exactly this conditional one: a time function with poles
  along the orbit does exist in general, so the general Q1 test is not decided by this argument.
* It does **not** settle the general Q1 (a dominant rational factor onto a lower-dimensional
  D-variety, with `D tau = lambda tau`, `lambda` not necessarily `0`): on the curve `C`,
  `D_C f = lambda f` forces `Res (lambda/(i omega z)) = 0`, i.e. `lambda` vanishes at `z = 0`, which is
  not a contradiction. That stays open (`sorry` at the end).
* It does **not** prove O_3b. A level with no relative equilibrium has no periodic orbit supplied by
  this argument; there the case is open.

## N2. Two sorries of the standard strata

**N2a (closes `c4-t3-s2-l4` sorry 5).** For a rational Euler start, `k = (a.b)/(a.a)` with
`a = q_2 - q_1`, `b = q_3 - q_1` is a quotient of rationals, hence rational. The program checks the
leaf's example (`a = (2,0,0)`, `b = (1,0,0)`, `k = 1/2`, `vb = k va`).

**N2b (closes `c4-t3-s2-l4` sorry 4, up to the equal-dimension planar stratum).** In the spatial
relative phase space (dimension 12) a classical level `M_c = {H, L}` has dimension 10. The standard
strata that use a symmetry or a shape have smaller dimension — collinear 6, isosceles `m_i = m_j` 8,
homographic 6 — so by `dim(S ∩ M_c) <= dim S < dim M_c` the intersection is closed and proper for
**every** level. The program records the congruence `12 - 2 = 10` and `6, 8, 6 < 10`, and the Euler
example. The **planar stratum** has dimension 10, equal to `dim M_c`, so dimension does not settle it.
There the program exhibits one explicit rational, non-planar, energy-negative three-body state
(`a = (3,0,0)`, `b = (0,4,0)`, `va = (0,0,1)`, `vb = 0`, equal masses in Jacobi form): distances
`3, 4, 5`, `rank[a, b, va, vb] = 3` (so off the planar stratum), `H = -9/20 < 0`, angular momentum
nonzero, centre of mass and momentum zero. Its level is one on which the planar stratum is proper.
Properness for an **arbitrary** level in the equal-dimension case (that is, `M_c` not contained in
the planar stratum) is not shown here and is listed below.

## What is still open (the named sorries)

The program's 14 named sorries, and what each stands for:

1. `no_algebraic_first_integral_on_the_generic_fibre` — **J-JT**, Bruns / Julliard-Tosel, abstract
   only, quoted, not read (through `c4-t3-s2-l1`).
2. `jouanolou_hrushovski_finiteness_of_invariant_hypersurfaces` — **J-JHG**, Bell-Moosa-Topaz Cor.
   1.2 / Freitag-Moosa Thm 4.2, statements read, proofs not read; the input of J-R.
3. `no_nonconstant_rational_first_integral_at_a_given_rational_level` — **L1-fibre**, open (one half
   of J-R).
4. `a_uniform_degree_bound_for_rational_first_integrals` — **L1-bound**, open.
5. `every_rational_level_fibre_is_geometrically_irreducible` — **L1-irreducible**, open (the generic
   fibre is irreducible; the model family `x^2 - y^2 - T z^2` shows this does not pass to a fibre).
6. `a_computable_poincare_bound_for_rational_three_body_levels` — **PB**, open.
7. `finitely_many_orphans_on_the_three_body_integral_level` — **O_3b**, open.
8. `no_dominant_rational_factor_of_the_three_body_level_field` — **Q1**, open in general; N1 decides
   its `D tau = 1` case at relative-equilibrium levels for `tau` regular on the orbit, and N1-false
   shows the general (pole-allowing) case stays open.
9. `every_homographic_orbit_is_euler_or_lagrange` — `s2-l4` sorry 3, classical, quoted, not read.
10. `the_standard_stratum_list_is_complete` — **Z4 completeness**, open.
11. `the_darboux_search_covers_the_planar_spatial_and_level_cases` — **Z5**, open.
12. `density_of_rational_starts_with_fixed_angular_momentum` — **Dens**, open on the fixed-`(E, L)`
    and planar levels.
13. `the_lifted_energy_level_is_irreducible` — **Z6**, open.
14. `a1_z_all_is_closed_and_proper_on_every_rational_level` — **A1**, the parent, open.

Also unshown here, and not a `sorry` in the program because it is a small hand step: N2b for an
arbitrary level in the equal-dimension planar case (`M_c` not contained in the planar stratum), and
`c4-t3-s2-l4` sorry 1 (the isosceles geometry) and sorry 2 (the Gram data of the equilateral branch).
The insertion `D_frac` meromorphically on the fibre (an S1 escape-locus step) is not touched.

## Joins made by reading, and sources

Hand steps in this file: **N1** is a complete hand proof, conditional on regularity of `tau` on the
orbit (its algebraic input is checked in the program: the equilateral data, Newton's law for the rigid
rotation, the rational level, and the residue lemma on Laurent monomials); **N1-false** is a complete
hand refutation of the unconditional form, its arithmetic checked in the program (Part 2b); the
**restriction/derivation compatibility** and the identification `C(C) = C(z)` with flow `i omega z
d/dz` is the hand step **J-RE**, elementary. **N2** is a hand argument; its arithmetic (the dimension
congruence, the Euler slope, the non-planar witness) is in the program.

Sources.

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md) T/T3; [CONTINUE.md](../../CONTINUE.md); [leaves/README.md](README.md); [CORE-c4-t3.md](CORE-c4-t3.md); [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10; the chemlean spec `worktrees/chemlean/docs/specs/language.md` | **read** |
| `c4-t3-s2-l1 .. l6` and their programs | **read** in this worktree |
| `b4-t-termination-c4-zariski-s2.md` (the previous pass; its Theorem R, Corollaries R1, R2) | **read**; J-R cites its Theorem R, not re-proved |
| `c4-t3-s2-l4` (standard strata exact, five sorries) | **read**; N2 closes sorries 4 (partial) and 5 |
| Lagrange (1772), Euler, Wintner on homographic motion; the relative-equilibrium closure | **quoted, not read**, but the level data and the closure are re-derived exactly in the program; nothing rests on the sources |
| Julliard-Tosel 2000; Bruns 1887 (J-JT); Jouanolou-Hrushovski; Bell-Moosa-Topaz 2022; Freitag-Moosa 2017 (J-JHG) | **abstract / statement only**; used through the previous pass |
| Bell-Launois-Leon-Sanchez-Moosa 2017; Picard; Manin | **quoted, not read**; only named as the source of the sixth Painleve example (used by `c4-t3-s2-l3`, not re-run here) |

## Checks

* `uv run chemlean three_bodies/leaves/b4-t-termination-algebraic-strata-s2.chem.py` →
  `not finished (25 theorems; resting 14 on sorry)`. The eleven `@main` lines print `True`:
  equilateral triangle, centroid 0; rigid rotation solves Newton; level data rational
  (`E = -121/450`, `L = 45/11`); energy/angular momentum from the vectors; Laurent derivative has no
  residue; truncated series derivative has no residue; `1/z` is not a derivative; **periodic orbit with
  a rational time function (poles allowed)**; Euler slope `k` rational (`= 1/2`); explicit non-planar
  energy-negative state; lower-dimensional strata meet a level properly. The bold line is Part 2b, the
  exact check of N1-false (`X = y^2 d/dy`, `tau = -1/y`, `L tau = 1`).
* `uv run chemlean --sorries FILE` → lists exactly the 14 named sorries above. No float appears;
  every number is a `Fraction` or an element of `Q(sqrt 3)`.
* Not run: ruff, pytest, and `--sorries` on `general_theorem.chem.py`. This file changes no other
  program, so the general theorem's sorry list is unchanged. No existing leaf was edited.

## H interface

T3 is node T3 under T, outside subtree H. Nothing here uses the polar-band bound H, H1 to H7 or
H771 to H774. If a future assembly uses the M1 bound to restrict `X`, that is the H fleet's to state;
N1 and N2 do not touch it.
