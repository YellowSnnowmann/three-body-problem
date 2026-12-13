# b4-o-oscillatory-b4-symmetric-orbit: the S-symmetric parabolic orbit (E*), the note-143 section-7 sign (F*), and the obstruction

Lemma `b4-o-oscillatory-b4-symmetric-orbit`, group `o-oscillatory` (node O; rows O1, O2, O3 of
[LEAF_B.md](../../LEAF_B.md)). Inventory residuals covered: **o-oscillatory-r23** (E\*) and
**o-oscillatory-r24** (F\*).

Program: [b4-o-oscillatory-b4-symmetric-orbit.chem.py](b4-o-oscillatory-b4-symmetric-orbit.chem.py).
`uv run chemlean` reports `not finished (35 theorems; resting 10 on sorry)`; `--sorries` lists 9 named
sorries. Ruff check and format pass. This leaf **supersedes** the E\*/F\* sorries of
[o5-symmetric-self-return-edge](o5-symmetric-self-return-edge.md),
[b4-o-oscillatory-cycle-symmetric-edge](b4-o-oscillatory-cycle-symmetric-edge.md) and the predecessor
[b4-o-oscillatory-b4-symmetric-orbit](b4-o-oscillatory-b4-symmetric-orbit.md).

## What is new here (not the same reduction)

The predecessor reduced E\* to a 2x2 shooting problem and F\* to "exhibit an exact local minimum of
F". This leaf **replaces** that and settles the F\* phrasing negatively.

* **(A) The exchange identity** (section 2, proved, exact). With `V = R o P` the reversing involution
  composed with the passage, `V` is an involution of the incoming section, `V(x) = x`, and
  `M = beta_in o V`. Consequently the **whole** zero set is `{M = 0} = V(Z_in)`, and `M` takes
  **both** signs arbitrarily near `x` in the section — the reversible structure never makes `x` a
  local extremum of the section function `M`.
* **(B) The obstruction** (section 4, proved, exact). `F*` is the sign of `M` restricted to the
  1-dimensional phase circle. Two involutions with the **same** linear part `K = dV(x) = diag(-1,1)`
  and the same exchange identity give `F(psi) = +psi^2` (F\* **holds**, a local minimum) and
  `F(psi) = -psi^2` (F\* **fails**, a wrong-side maximum). So the reversible data at `x` decide F\*
  at no order: the sign of the quadratic part of the passage map is the missing input.
* **(C) The F\* dichotomy** (section 5). F\* is **automatic** off the codimension-1 locus
  `Omega(a+,a-) = 0` (a transverse crossing takes positive values), and fails there only at a strict
  local maximum. So the predecessor's route ("exhibit an exact local minimum") is the wrong tool off
  the degenerate locus; the correct finite certificate is the transversality `T6` of o4.
* **(D) E\* implies the symmetric self-matching edge** (section 6): o5 Lemma 1 gives the forward
  direction, E\* => an edge with `g = id`. The converse used by the earlier "deflation", that two
  note-41 limiting motions join into one `S`-symmetric bi-parabolic orbit, is **not** shown: note 41
  section 3 gives two complete motions (one outgoing, one incoming), not one orbit, and the
  concatenation is the unproved join `J-lim`. So E\* is not shown to be the symmetric slice of the
  O3 edge obligation and stays an open core.

**Status: reduced.** E\* and F\* are neither proved nor refuted; both are named sorries and
`strict_closed = false`. What is now different from the predecessor: F\* is correctly posed (a
genericity statement, minus a codimension-1 exception), the route it prescribed is shown to be the
wrong one, and the abstract obstruction to any algebraic route is exact.

## Sources, and whether they were read

Read in full for this leaf: [LEAF_B.md](../../LEAF_B.md), [leaves/README.md](README.md),
[leaves/ROUND2.md](ROUND2.md); [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 9 (the residual index
r23-r38); [o5-symmetric-self-return-edge.md](o5-symmetric-self-return-edge.md);
[o4-derivative-or-sign-test-checkable.md](o4-derivative-or-sign-test-checkable.md);
[o8-long-gap-and-tangent-histories.md](o8-long-gap-and-tangent-histories.md);
[r2-g8-o-transversality-m3pos.md](r2-g8-o-transversality-m3pos.md);
[b4-o-oscillatory-cycle-symmetric-edge.md](b4-o-oscillatory-cycle-symmetric-edge.md);
[b4-o-oscillatory-b5-interval-enclosure.md](b4-o-oscillatory-b5-interval-enclosure.md);
[notes/143-b-infinite-matches.md](../notes/143-b-infinite-matches.md) sections 1-7;
[notes/41-b-matched-limits.md](../notes/41-b-matched-limits.md) sections 1-3 (lines 1-140);
chemlean `docs/specs/language.md`.

Quoted only, **not read**; nothing here rests on a page of these: note 39 (the binding `beta`, read
only through o4/r2-g8-o/b5), notes 38, 92, 142, note 41 beyond section 3; Moore, *Interval Analysis*
(the Miranda and inclusion lemmas, quoted through b5); Hartman/Hirsch-Smale (ODE); Alekseev,
McGehee, GMPS, Sitnikov, Llibre-Simo (oscillatory existence). The sibling `r2-g8-o-validated-flow`
is read as a statement (its Q1-Q4 are its own sorries).

Joins made by reading, checked by no program (each a named sorry in the program):

* **J-flow.** The three-body field commutes with reflections, with time reversal and with an
  equal-mass swap, so `S = (symmetry, time reversal)` maps orbits to orbits and `S_*` acts on
  `Z = (e,h,s,A)` as in section 1.
* **J-beta.** `beta_out o S = beta_in` along a symmetric passage (note 39 reads `beta` at the
  maximum radius from the outer energy and angular momentum; `S` maps a maximum to a maximum).
* **J-kernel.** The phase vector `a` is the form-dual of `d(beta_in)` on the section,
  `Omega(a, v) = c d(beta_in)(v)`, `c != 0` (note 143 section 2).
* **J-e.** For a class-1 symmetric orbit the far body has `Y_1` even and `Y_2` odd; the parabolic
  escape makes the leading even power dominate, so `e` is on the axis (section 1).
* **J-lim.** The note-41 section-3 limit motion of an `S`-symmetric orbit is `S`-symmetric (the two
  limiting complete motions are `S`-images; diagonal extraction and continuous dependence). Note 41
  gives the two motions but not one joined orbit; see section 6.
* **J-RPR.** `R P R = P^{-1}` for the reversible passage (named sorry
  `J_reversible_passage_R_P_R_equals_P_inverse`). Cited from o5 Lemma 1 (3), proved there by hand
  from `x(-t) = S x(t)`, and from r2-g8-o-transversality Theorem B(b).
* **E\*-core, F\*-core.** The two open statements of sections 4 and 6.

A float run is a guess and not a proof; none is used. The 4x4 matrices and the rational polynomials
in the program are made up: they test the algebra, the identity and the refusals, and say nothing
about the real flow.

## 1. Setting, and the two symmetry classes (proved, exact algebra)

Planar Newtonian three-body problem, centre of mass removed, Jacobi canonical coordinates `(q, u)`
the inner pair, `(Y, V)` the third body, `R = |Y|`, `e = Y/R`, `r = |q|`, `s = q x u` the pair spin,
`A = u x (s n) - kappa q / r` the pair Laplace vector, `kappa` the pair mass. Fix masses, `G`,
`E < 0`, `L`, `d > 0`, section radius `S1`. `Z = (e,h,s,A)` is the note-41 matched data of a
parabolic leg; `L = n s + f h`.

Reflect about the `x` axis: `refl(a) = (a_1, -a_2)`. The program computes each class on exact
rational points (Pythagorean `q`).

**Class 1, any masses.** `S =` reflection then time reversal: `(q, u) -> (refl q, -refl u)`. Then `s`
is fixed and `A -> refl A`. **Fixed `Z` needs `A` on the axis** (`A_2 = 0`), one scalar condition
(`class_one_...`, `class_one_fixed_Z_iff_A_on_the_axis`).

**Class 2, an equal labelled pair `(1,2)` with swap.** `S =` swap, reflection, time reversal:
`q -> -refl q`, `u -> +refl u`. Then `s` is fixed and `A -> -refl A`. **Fixed `Z` needs `A`
perpendicular to the axis** (`A_1 = 0`) (`class_two_...`, `class_two_fixed_Z_iff_A_perpendicular...`).

**The two refuted candidates (proved).** If the orbit is pointwise invariant under a swap of a pair
composed with a reflection (the "mirror-isosceles" family), or if the bodies stay on one line (the
Euler-axis family), then `s = 0` at every state. With `s = 0`, `A = -kappa q/r`, `|A| = kappa`: the
limiting eccentricity is `1` and the Kepler pericentre `p* = 0 < d`. By note 41 section 3 a safe leg
cannot be radial, so **no leg of such an orbit is safe**
(`zero_spin_forces_unit_eccentricity_and_zero_pericentre`). Class 2 is not among them: its symmetry
includes time reversal, so `s` need not vanish.

For a class-1 symmetric orbit the far body has `Y_1` even, `Y_2` odd
(`class_one_far_body_has_even_x_and_odd_y`), and the odd part cannot carry the leading growth of a
parabolic escape, so `e` is on the axis automatically
(`asymptotic_direction_of_an_even_x_odd_y_curve_is_on_the_axis`, join J-e). Hence the class-1
match is the one scalar equation `A_2 = 0` plus the binding equation.

## 2. The exchange identity (proved, exact; the new centrepiece)

Let `R` be the reversing involution of a symmetric passage (class 1 or class 2 of section 1,
extended to the section), `P` the finite passage from the incoming section `Sigma_in` to the
outgoing section `Sigma_out`, so `P : Sigma_in -> Sigma_out`, `R P R = P^{-1}` (named sorry
`J_reversible_passage_R_P_R_equals_P_inverse`; o5 Lemma 1 (3);
r2-g8-o-transversality Theorem B(b)), and `beta_out o R = beta_in` (join J-beta). Write `V = R o P`,
a map of `Sigma_in` to itself, and `M = beta_out o P` (the outgoing binding of o4/r2-g8-o).

> **Theorem A (exchange identity).** `V^2 = id`; `V(x) = x` at the reference; and
> `M = beta_in o V` on `Sigma_in`, equivalently `M o V = beta_in`.

*Proof.* From `R P R = P^{-1}`: `(RP)^2 = R P R P = P^{-1} P = id`, so `V^2 = id`. Then
`M(V(y)) = beta_out(P(R(P(y)))) = beta_in(R(P(R(P(y)))))) = beta_in((RP)^2(y)) = beta_in(y)`, using
`beta_out = beta_in o R` and `V^2 = id`. Since `V = V^{-1}`, `M = beta_in o V`. QED.

The program checks the identity *structurally and exhaustively*: over **all** involutions `R` and
all `P` with `R P R = P^{-1}` on `n = 6` points, against an arbitrary (nonlinear) `beta_in`
(`the_reversible_passage_involution_squares_to_one_and_exchanges_the_bindings`). No Hessian or
flow derivative is used. This single identity is the abstract content behind "zeros for free".

**Consequences (proved, exact).**

* `M(x) = beta_in(V(x)) = beta_in(x) = 0`: the reference state is a genuine match
  (`the_exchange_identity_forces_the_reference_match_for_free`).
* `{M = 0} = V({beta_in = 0}) = V(Z_in)`: the whole zero set of `M` is the `V`-image of the incoming
  parabolic set (`the_zero_set_of_M_is_the_image_of_Z_under_V`), checked for every involution of 6
  points.
* Since `V` is a diffeomorphism fixing `x` and `d(beta_in)(x) != 0`, the open half sections
  `{beta_in > 0}` and `{beta_in < 0}` both accumulate at `x` and `V` carries them to the two sides
  of `{M = 0}`. So **`M` takes both signs arbitrarily near `x`**: `x` is never a local extremum of
  `M` on the section (`M_takes_both_signs_arbitrarily_near_the_reference_in_the_section`). There is
  no section-local obstruction.

**What the exchange identity does not give.** The task's `F` is not `M` on the section; it is `M`
restricted to the **1-dimensional phase circle**
`{psi} = {(0, z_0, psi)}` of `Z_in` at fixed slow data (o4 section 2). The identity controls `M` on
the whole section, hence says nothing new about the phase restriction: the phase line can be tangent
to `V(Z_in)`, and then the restriction `F` has its zero at `x` of order `>= 2`. This is exactly why
F\* is not decided by the exchange identity, and it is why the sign must be settled on the phase
circle.

## 3. Symmetry forces `M = 0`, not the sign (proved, exact; kept and sharpened)

The anti-symplectic parity identity (r2-g8-o-transversality Theorem B; b4-o-oscillatory-cycle-
symmetric-edge section 4). Let `K = J' D = dV(x)` be the linearisation of the reversibility, `D = DP`
and `J'` the anti-symplectic reflection. From `R P R = P^{-1}`, `K^2 = I` and `K` is anti-symplectic.
With `a` the phase vector, `a = a+ + a-`, `a± = (a ± K a)/2`, and `Omega(a, v) = c d(beta_in)(v)`
(join J-kernel),

    d_psi M = d(beta_out)(D a) = Omega(a, K a)/c = -2 Omega(a+, a-)/c.

The program checks, in dimension 4 with exact fractions, `K^2 = I` and `K` anti-symplectic
(`the_reversing_linearisation_is_an_antisymplectic_involution`), that the `±1` eigenplanes are
Lagrangian and `Omega`-paired (`the_two_eigenplanes_of_K_are_lagrangian`), the parity identity
(`the_parity_identity_dM_equals_minus_two_Omega_of_the_two_parts`), and that a **generic** `a` has
`d_psi M != 0` while a **weak** `a` from the *same* `K` has `d_psi M = 0`
(`symmetry_alone_does_not_force_a_nonzero_derivative`). So the derivative is a finite computation on
the passage, not a consequence of the symmetry — the predecessor's point, kept.

The predecessor stopped here: it then asked for an "exact local minimum of `F`". Section 4 shows
that request cannot be met from the reversible data, and section 5 gives the correct route.

## 4. The obstruction: the reversible data do not decide F\* (proved, exact; new)

F\* is the sign of `F = M|(phase circle)` near `psi0`. By section 3 the phase direction is degenerate
exactly when `Omega(a+,a-) = 0` — the failure of the strong test, a codimension-1 condition on `a`
(r2-g8-o-transversality section 4(e)). The stronger geometric tangency, `a` an eigenvector of `K` so
the phase line is `K`-invariant, is the codimension-2 sub-case and is not the same condition (the
`Omega(a+,a-) = 0` locus is strictly larger). On the degenerate locus `d_psi M = 0` and the sign of
`F` is decided by the second order of `V`.

**Two exact models on `Sigma_in = R^2`.** Take `beta_in(y) = y_1`, so `Z_in = {y_1 = 0}` and the
phase circle is the `y_2`-axis, with the phase direction the eigenvector `e_2` of `K = diag(-1,1)`.
Take the two involutions

    V+(y) = (-y_1 + y_2^2, y_2),        V-(y) = (-y_1 - y_2^2, y_2).

Both fix `0`, both are involutions, and **both have the same linear part** `K = diag(-1,1)`:
`V±(y) - K y = ±(y_2^2, 0)`, so `dV±(0) = K` (`the_two_involutions_have_the_same_linear_part...`).
The exchange identity gives `M± = beta_in o V±`, so on the phase circle

    F+(psi) = M+(0, psi) = +psi^2    (a strict local MINIMUM: F* HOLDS),
    F-(psi) = M-(0, psi) = -psi^2    (a wrong-side strict local MAXIMUM: F* FAILS).

Both models carry the same reversible data at the reference — the same `K`, the same `V(x) = x`, the
same exchange identity, the same `Z_in` and phase line — yet give opposite answers for F\*
(`two_reversible_models_with_the_same_linear_part_give_F_star_true_and_F_star_false`, checked
exactly against rational grids).

**Consequence.** F\* is not a consequence of the reversible structure at any order. The sign of the
quadratic part of `V` (the number `c` with `F(psi) = c (psi - psi0)^2 + ...`) is a property of the
**global passage**, exactly the missing input. The predecessor's request "exhibit an exact zero for
the local minimum" therefore cannot be discharged from the symmetry and does not by itself name a
computable quantity; the obstruction identifies which quantity is needed.

## 5. The F\* dichotomy, and the correct finite route (proved, exact; new)

Classify the zero of `F` at `psi0` by the first nonzero jet, with `F(psi0) = 0`:

| local form of `F` at `psi0` | Section-7 test |
| --- | --- |
| `dF(psi0) != 0` (transverse) | **holds** (both signs) |
| tangent local minimum `~ (psi - psi0)^2`, positive | **holds** (positive both sides) |
| degenerate odd `~ (psi - psi0)^3` | **holds** (positive one side) |
| **wrong-side local maximum `~ -(psi - psi0)^2`** | **FAILS** (no positive values) |

The program checks the four rows on a rational grid accumulating at `psi0 = 1/2`:
`F_star_holds_for_a_transverse_crossing`, `F_star_holds_for_a_tangent_local_minimum`,
`F_star_holds_for_a_degenerate_odd_zero`, `F_star_fails_only_at_a_wrong_side_local_maximum`. So, for an
isolated zero (which the jet classification assumes), F\* **fails exactly when `psi0` is a strict local
maximum of `F`** and holds in every other case; a zero that is flat to all orders (only possible if `F` is
not real-analytic near `psi0`) also fails F\* and is not a strict maximum.

**The correction to the predecessor's route.** Off the degenerate locus `Omega(a+,a-) = 0` the
derivative `dF(psi0) != 0`, the crossing is transverse, and F\* holds **for free** — no local-minimum
analysis is needed, and the finite certificate is the transversality `T6` of o4 (a single interval
evaluation of `Lam_out . DP . A_in` excluding `0`), which also supplies note-143 section 1's nonzero
derivative hypothesis directly. The local-minimum route is needed **only** on the codimension-1
degenerate locus, where by section 4 its truth is a global-passage quantity
(`the_correct_finite_certificate_for_F_star_is_transversality`). So F\* is a **genericity
statement**: true on the complement of a codimension-1 set, and on that set equivalent to "not a
strict local maximum". It is not implied by E\*.

## 6. E\* implies the symmetric edge (forward proved); the converse is not shown

> **Lemma C (forward direction, proved).** A safe `S`-symmetric orbit, parabolic at `+inf`, whose
> limit `Z` is `S_*`-fixed, gives a self-matching edge `(p,q)` with `q = S p` and `P^{-1} = S P S`
> (o5 Lemma 1: `p` is a point of the outgoing leg, `q = S p`). This is E\* => the symmetric case of
> the O3 edge obligation.

*Proof (forward only).* o5 Lemma 1 (1)-(3): the symmetry maps the outgoing parabolic leg to the
incoming one, `Z(S p) = Z(p)` when `Z` is `S_*`-fixed, and `P^{-1} = S P S`. QED.

**What is not shown.** The converse — that the symmetric case of the edge obligation, or the
note-41 limits of an `S`-symmetric safe orbit with unbounded returns, produces a single
`S`-symmetric bi-parabolic orbit (E\*) — rests on `J-lim` and is not proved here. Note 41 section 3
extracts **two** limiting complete motions, one that goes out from the section for all future time
and one that comes in for all past time, and shows only that they share the same limiting `Z`
(note 41, section 3, read). To obtain one `S`-symmetric bi-parabolic orbit one must concatenate
these two motions at the section. That concatenation — that the two limiting motions are the two
halves of a single `S`-symmetric orbit — is not shown, and granting `J-lim` (that each limit is
`S`-symmetric) does not join them. So section 6 establishes only E\* => symmetric edge. E\* is **not**
shown equivalent to the edge obligation, is **not** shown to be its symmetric slice, and remains an
independent open core; the earlier "deflation" was a heuristic, not a proved reduction.

The count below is diagnostic only, not a reduction. Fixing `E, L` on the 2-parameter symmetric
slice, the conditions `beta_inf = 0` and `A_perp = 0` give isolated solutions in a family with masses
as parameters; nothing makes them hold on an open set and nothing forbids them. The program checks
the algebraic part (`E_star_implies_the_symmetric_self_matching_edge`); the implication itself is
o5 Lemma 1, read by hand, and the marker theorem also states `J-lim`, so it is listed as waiting on
`J_lim`. Neither supplies the converse.

**"All limiting pericentres above `d`" is a separate input.** Note 41 section 3 gives only *weak*
clearance; matching `Z` fixes the pericentre `p* = (kappa - |A|)/(2|I|)` but does not force
`p* > d`. Inherited from o5 and b4-o-oscillatory-real-notes143 section 3.

## 7. What is shown, and what is not

**Proved by hand and checked exactly.**

1. The two symmetry classes act on `Z` as `A -> refl A` / `A -> -refl A`; fixed-`Z` is `A_2 = 0` /
   `A_1 = 0`; the mirror/collinear candidates have `s = 0`, unit eccentricity and pericentre
   `0 < d`, hence no safe leg (section 1).
2. `e` is on the axis for free in class 1 (section 1).
3. **The exchange identity** `M = beta_in o V`, `V = R o P` an involution, so `M(x) = 0`,
   `{M = 0} = V(Z_in)`, and `M` takes both signs near `x` (section 2).
4. **The obstruction**: two involutions with the same `K` give F\* true and F\* false; hence F\* is
   not decided by the reversible data (section 4).
5. **The F\* dichotomy**: F\* holds unless `psi0` is a strict local maximum of `F`; off the
   codimension-1 degenerate locus it holds for free, and the finite certificate is `T6`
   (section 5).
6. `d_psi M = -2 Omega(a+, a-)/c`; the derivative is a finite computation, not a consequence of the
   symmetry (section 3).
7. The Miranda box criterion for the exact `beta = 0` match, both directions (section 6 of the
   predecessor; kept as `miranda_box_criterion_...`).
8. E\* **implies** the symmetric self-matching edge (o5 Lemma 1); the converse, and hence the
   identification of E\* with the symmetric slice of the edge obligation, is not shown (section 6).

**Open (named sorries).**

* `E_star_core_existence_of_a_matched_symmetric_orbit` — **E\*** (r23). The global symmetric
  homoclinic/parabolic existence. Not known and not refuted; by section 6 it implies the symmetric
  edge but is not shown equivalent to it, so it stays an independent open core, and no algebraic
  step finds it.
* `F_star_core_section_seven_sign_for_the_cycle` — **F\*** (r24). `dF(psi0) != 0` for the found
  passage, or else that the degenerate zero is not a strict local maximum. A finite computation
  once E\* has a witness; not implied by the symmetry (section 4).
* `J_flow`, `J_beta_out_equals_beta_in_under_the_reversal`,
  `J_kernel_the_phase_vector_is_the_form_dual_of_d_beta`,
  `J_e_the_asymptotic_direction_is_automatic_in_class_one`,
  `J_lim_the_note41_limit_of_a_symmetric_orbit_is_symmetric`,
  `J_reversible_passage_R_P_R_equals_P_inverse` — the six read-only joins.
* `H_interface_polar_band_dependency` — the outside-H O theorems using the polar-band mechanism
  inherit E\*, F\* restricted to the isosceles/polar-band slice; that case is owned by the H fleet
  and is not assumed here.

`status = reduced`, `strict_closed = false`: E\* and F\* are open, node O is not closed, and no
`general_theorem.chem.py` node gains a closed leaf from this file.

## 8. Checks

```sh
uv run chemlean      three_bodies/leaves/b4-o-oscillatory-b4-symmetric-orbit.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-b4-symmetric-orbit.chem.py
uv run ruff check    three_bodies/leaves/b4-o-oscillatory-b4-symmetric-orbit.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-b4-symmetric-orbit.chem.py
```

Results. `chemlean`: the program runs to the end, `not finished (35 theorems; resting 10 on sorry)`.
`--sorries`: the 9 sorries of section 7 (`J_flow`, `J_beta_out_equals_beta_in_under_the_reversal`,
`J_kernel_the_phase_vector_is_the_form_dual_of_d_beta`,
`J_e_the_asymptotic_direction_is_automatic_in_class_one`,
`J_lim_the_note41_limit_of_a_symmetric_orbit_is_symmetric`,
`J_reversible_passage_R_P_R_equals_P_inverse`,
`E_star_core_existence_of_a_matched_symmetric_orbit`,
`F_star_core_section_seven_sign_for_the_cycle`, `H_interface_polar_band_dependency`), with
`E_star_implies_the_symmetric_self_matching_edge` waiting on `J_lim`. `ruff check`: all checks
passed. `ruff format --check`: already formatted. No float is used; every number is an exact
fraction, and the matrices and polynomials are made up to test the algebra, the identity and the
refusals only.
