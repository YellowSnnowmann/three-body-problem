# Lemma b4-m1-margin-a5-jhw-jsec-textbook

Node M1 outside subtree H. Residual id **m1-margin-r44** (J-HW, J-SEC). Kind: textbook. Program:
[b4-m1-margin-a5-jhw-jsec-textbook.chem.py](b4-m1-margin-a5-jhw-jsec-textbook.chem.py)
(18 theorems, 6 resting on a named `sorry`).

**Status: stuck, with a precise obstruction. `strict_closed = false`.** This leaf does not prove
J-HW or J-SEC, and it now shows that neither can be proved in this project as it stands. Two
things are established.

1. **Framework obstruction.** The exact statements cannot be *stated* in chemlean. The language
   checks that a Python function returns `True`, over exact numbers, and its quantifiers run over
   the integers, the rationals, finite structures, and `for_each_n` families. It has no type for a
   compactum, a covering dimension, a manifold, an open cover, a cochain or a homology group. So
   no program can express J-HW or J-SEC, and `--sorries` can never be empty for them. Closing them
   needs a new chemlean proof rule (its `certificates.py` part, tests and an ADR, delivered as a
   chemlean pull request), which this task forbids. So strict closure is impossible here, whatever
   effort is spent.
2. **Mathematical obstruction.** The reduction to standard theorems is final, not lazy. The `R^n`
   form of J-HW is Borsuk's separation theorem, and the natural elementary route (perturb a
   segment past the set) needs a "shadow" fact (Shadow) that already implies the theorem; the
   routine dimension theory overshoots it by one, and (Shadow) is in fact false (section 3.2). No
   elementary route is available, and no smaller named input than the homological ones.

What this leaf changes. The prior version of this file said **proved-conditional** and left open
whether the reduction could be pushed to a proof. This version proves it cannot, states exactly
why, and corrects the accounting: the dimension-theory facts that the prior version folded into
"elementary" (empty interior of a codimension-`>= 2` closed set, and the closed sum theorem) are
now named too, because they are theorems and not definitions. The named inputs are the same kind
as before: **AT**, **CD**, **DIM**, **SEC-MAN**, **SEC-RET**, **SEC-FLUX**.

## 0. Joins made by reading, and sources

Joins no program checks (each is a named `sorry` in the program):

| Join | Statement |
| --- | --- |
| **AT** | Alexander duality: for compact `A` in `S^n`, `H~_0(S^n - A; Z) = H~^{n-1}(A; Z)`. |
| **CD** | Cohomological dimension at most covering dimension: for a compact metric `A`, `H^q(A; Z) = 0` for `q > dim A`. |
| **DIM** | For separable metric spaces: a nonempty open subset of `R^n` has covering dimension `n` (Lebesgue), so a closed set of dimension at most `n-2` has empty interior; and a finite closed sum has dimension the maximum of its parts (closed sum theorem), so adjoining one point to a compactum does not raise its dimension. |
| **SEC-MAN** | The free proper `SO(2)` quotient of `{J = c != 0}` is a smooth 6-manifold (quotient manifold theorem); on `{Rdot != 0}` the functions `H` and `R` have independent differentials, so `{H = E, R = S}` is a smooth 4-manifold (regular-value theorem). |
| **SEC-RET** | The flow box theorem and the implicit function theorem give a smooth return time and a local diffeomorphism onto the image (an open map). |
| **SEC-FLUX** | Liouville (a Hamiltonian flow preserves the symplectic form) plus Marsden-Weinstein (the reduced space carries the reduced form) give `F^* omega_L = omega_L`. |

Sources:

| Source | Status |
| --- | --- |
| [c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md](c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md) (Prop. 1, 2, N', (E), and the header) | **read.** The dimension count, the `R^n`-to-manifold step, and the J-HW/J-SEC joins this leaf supersedes. |
| [b4-m1-margin-local-03-geometry-symmetry.md](b4-m1-margin-local-03-geometry-symmetry.md) (sections 1, 2) | **read.** The prior bare `sorry` treatment of J-HW and J-SEC, superseded here. |
| [b4-m1-margin-positive-07-spatial-decision.md](b4-m1-margin-positive-07-spatial-decision.md) (header, the J-HW row) | **read.** Cites J-HW as a quoted theorem; the count is mechanized there. |
| [b4-m1-margin-negative-04-herman-neighbourhood.md](b4-m1-margin-negative-04-herman-neighbourhood.md) (header, the J-SEC uses) | **read.** Uses J-SEC as an assumed join. |
| [b4-m1-margin-a4-no-open-certificate-on-m1.md](b4-m1-margin-a4-no-open-certificate-on-m1.md) (header, section 3 list) | **read.** One of the two consumers the task names. Uses `the_return_map_is_open`. |
| [CORE-c1-drift.md](CORE-c1-drift.md) (sections 1, 2, 4, 5), [CORE-c2-m1.md](CORE-c2-m1.md) (sections 1, 2) | **read.** The verdicts that list J-HW/J-SEC as open joins. |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [leaves/README.md](README.md), [ROUND2.md](ROUND2.md) (g1, g2-m1) | **read.** The tree, the status words, and the section count `12, 8, 6, 5, 4`. |
| chemlean [language.md](../../../chemlean/docs/specs/language.md) | **read in full.** The basis of the framework obstruction (section 3.1). |
| Hurewicz and Wallman, *Dimension Theory* (1941); Engelking, *Dimension Theory* (1978) | **quoted only**, by name in `c1-c3` and `local-03`; not read here. |
| Borsuk's separation theorem; Alexander duality; cohomological dimension (Spanier, Hatcher); Marsden-Weinstein; Arnold ch. 8 (Poincare section); Liouville | textbook, **not read**, used by name as the named `sorry` above. |

No float run is used. Every number in the program is an exact `Fraction` or `int`.

## 1. The two lemmas, and where they are used

**J-HW.** Let `L` be a connected open set of an `n`-manifold (`n >= 2`) and `T` a closed subset of
`L` with covering dimension at most `n-2`. Then `L - T` is connected.

**J-SEC.** For the planar reduced three-body problem at negative energy, the launch section `L`
(cut by `R = S` after the centre-of-mass and rotation reductions) is a smooth 4-manifold, and its
first-return map is injective, open, and flux preserving on its open domain.

Uses. `c1-c3` (Theorem C3 (A) and (E)) needs both: J-HW to say a closed set of dimension at most 2
does not separate the 4-dimensional section, and J-SEC for the section and its return map. `K5`
Proposition N uses J-SEC for the same section. `b4-m1-margin-positive-07` cites J-HW for the
non-separation of invariant tori. `b4-m1-margin-negative-04` and `b4-m1-margin-a4` assume J-SEC
(the return map is open). The task calls these "mechanical textbook separation facts". Sections 2
and 3 show they are textbook but not mechanical.

## 2. What is proved: the standard proofs, correct

These are the standard proofs, written out. They are correct. They are also not machine-checkable,
because every nontrivial step is one of the named joins. Section 3 proves that no machine-checkable
proof exists.

### 2.1 The `R^n` form, reduced to AT, CD and DIM

*Claim.* Let `T` be closed in `R^n` with `dim T <= n-2`. Then `R^n - T` is connected.

*Proof.*

1. **One-point compactification.** Let `S^n = R^n u {infinity}` and `T' = T u {infinity}`. Since
   `T` is closed in `R^n` and `R^n` is open in `S^n`, `T'` is closed in the compact space `S^n`,
   hence compact. By the closed sum theorem (DIM), `dim T' = max(dim T, 0) <= n-2` for `n >= 2`.
   Mechanized for `n = 2..12` and every `dim T = 0..n-2`
   (`jhw_compactifying_by_one_point_keeps_the_dimension_below_n_minus_one`).
2. **Alexander duality (AT).** For compact `A` in `S^n`, `H~_0(S^n - A; Z) = H~^{n-1}(A; Z)`.
   Apply with `A = T'`: `H~_0(S^n - T'; Z) = H~^{n-1}(T'; Z)`.
3. **Vanishing (CD).** The degree `n-1` is strictly above `dim T' <= n-2`, and `n-1 >= 1`, so
   reduced and unreduced cohomology agree and, by CD, `H^{n-1}(T'; Z) = 0`. Mechanized
   (`jhw_the_duality_degree_is_above_the_dimension_and_at_least_one`).
4. **Conclusion.** `H~_0(S^n - T'; Z) = 0`, so `S^n - T'` is connected (a nonempty space is
   connected iff its reduced `H~_0` vanishes). But `S^n - T' = (S^n - {infinity}) - T = R^n - T`.
   Hence `R^n - T` is connected. QED.

The inputs are AT, CD and DIM. None was read here. The codimension form (`T` cannot separate iff
`codim T >= 2`) is mechanized (`jhw_non_separation_is_exactly_codimension_at_least_two`).

### 2.2 From `R^n` to a manifold (gluing, fully proved)

*Claim.* Let `L` be an `n`-manifold, `T` closed in `L` with `dim T <= n-2`, and `W` a connected
open set of `L`. Then `W - T` is connected.

*Proof.* Suppose `W - T = A u B` with `A, B` open in `W - T`, disjoint and nonempty.

1. **`T` has empty interior.** If `T` contained a nonempty open set `U`, then by DIM and
   monotonicity `dim T >= dim U = n > n-2`, a contradiction. So every chart ball meets `L - T`.
2. For `x` in `W` choose a chart ball `V_x` inside `W`, open, homeomorphic to `R^n`. Then
   `T cap V_x` is closed of dimension at most `n-2` (subspace theorem), so by section 2.1
   `V_x - T` is connected. As `V_x - T` lies in `W - T = A u B`, it lies wholly in `A` or wholly
   in `B`.
3. Let `A*` be the set of `x` in `W` with `V_x - T` inside `A`, and `B*` likewise. Each `x` is in
   exactly one: `V_x - T` is nonempty (step 1) and connected.
4. `A*` is open. Let `x` be in `A*` and `y` in `V_x`. The set `V_y cap V_x` is open and nonempty,
   so by step 1 it is not inside `T`; hence `V_y - T` meets `V_x - T`, which is inside `A`. As
   `V_y - T` is connected it lies in `A`, so `y` is in `A*`. The same holds for `B*`.
5. So `W = A* u B*` is a disjoint union of two open sets. Each is nonempty: `A` contains some `a`,
   and `V_a - T` is connected and contains `a`, so `a` is in `A*`; likewise for `B*`. This
   contradicts the connectedness of `W`. QED.

This gluing is a hand proof; the program does not check it. It uses DIM for the empty interior of
`T` (DIM is used once more, in step 1 of section 2.1). The gluing is what makes J-HW available on
the launch section `L` of J-SEC.

### 2.3 The application count

Planar three-body reduced section: dimension 4. A Lagrangian 2-torus has dimension 2, so
codimension 2. A closed union of such tori has dimension at most 2, so it cannot separate the
section (J-HW with `n = 4`, `dim T <= 2 = n-2`). Mechanized
(`jhw_the_planar_section_count_makes_invariant_tori_codimension_two`). This is the exact fact
`c1-c3` (A) and `b4-m1-margin-positive-07` use.

## 3. The obstruction

### 3.1 The framework cannot state the lemmas

chemlean's `@theorem` checks that a Python function returns exactly `True`. Its comparisons are
over exact numbers; a float literal is rejected; an inexact comparison is an error. Its
quantifiers, from [language.md](../../../chemlean/docs/specs/language.md) (read), are `for_each_n`
over a parametrized numeric claim, `unknown`/`gives`/`shows` over real rates, `reaches`/`arrival`
over ODE boxes, and `world` over a simulated clock. The only escape for a step that is not shown is
`sorry(why)`.

There is no type for a topological space, a compactum, an open cover, a covering dimension, a
continuous map, a manifold, a cochain, a cohomology group, or a diffeomorphism. J-HW quantifies
over *every* closed subset `T` of *every* connected open `n`-manifold; J-SEC quantifies over
smooth structures and the flow. Neither can be written as a chemlean claim. A finite model (a
program that checks one grid, one dimension count, one combinatorial case) proves only the model,
never the theorem, because the theorem's content is the arbitrary compactum. So:

* every step of J-HW and J-SEC must be either a hand proof in this `.md` (which no machine checks)
  or a `sorry`;
* `strict_closed = true` is unattainable for this lemma in the present project;
* the only way to change this is a new proof rule in chemlean, with its `certificates.py` part,
  tests and an ADR, as a chemlean pull request. The task forbids that here.

This is why the status is stuck-with-obstruction, not conditional: the gap is not a missing
argument, it is a missing proof system.

### 3.2 The reduction is final: the shadow route and its wall

The `R^n` form of J-HW *is* Borsuk's separation theorem in `R^n`:

> **B.** For every compact `X` in `S^n` with `dim X <= n-2`, `S^n - X` is connected.

The two are equivalent by the one-point compactification: B with `X = T u {infinity}` gives J-HW
(`R^n` form), and J-HW applied to `X - {infinity}` (when `infinity` is in `X`) or to `X` inside
`R^n` (when it is not, the unbounded connected `R^n - X` gains the limit point `infinity`) gives B.
Both directions are elementary. B is a theorem of algebraic topology; the standard proof is AT plus
CD, as in section 2.1.

A natural attempt at an elementary proof avoids AT and CD. Fix `T` closed, `dim T <= n-2`, and
`p` not in `T`. Define the **shadow**

    C_p := { z in R^n : the segment [p, z] meets T } = { p + s (w - p) : w in T, s >= 1 }.

For `T` compact, `C_p` is closed: a limit of points on segments `[p, w_k]` with `w_k` in `T` lies
on `[p, w]` for a cluster point `w` of `T`.

**Lemma S1 (proved, elementary).** If for every `p` not in `T` the shadow `C_p` has empty
interior, then `R^n - T` is path-connected.

*Proof.* Let `a, b` not be in `T`. The sets `C_a` and `C_b` are closed with empty interior, hence
nowhere dense. A finite union of closed sets with empty interior has empty interior: if `U` is open
and `U` is inside `F_1 u F_2` with `F_1, F_2` closed of empty interior, then `U - F_2` is open and
lies in `F_1`, so it is empty (an open subset of a closed set of empty interior is empty); then `U`
is inside `F_2`, so `U` is empty. So `C_a u C_b` has empty interior, and `R^n - (C_a u C_b)` is
nonempty; pick `p` there. Then `p` is not in `C_a`, so `[a, p]` misses `T`; and `p` is not in
`C_b`, so `[p, b]` misses `T`. The two segments form a path from `a` to `b` in `R^n - T`. QED.

So proving J-HW by perturbing a segment reduces to:

> **(Shadow)** for every `p` not in `T`, `int C_p` is empty.

**The wall.** (Shadow) is not a corollary of routine dimension theory, and it is not weaker than
the theorem.

* `C_p` is the image of `T x [1, infinity)` under `(w, s) -> p + s (w - p)`. The domain has
  dimension `dim T + 1 <= n-1`, and each fiber is a subset of `[1, infinity)` (for fixed `z` the
  parameter `s` determines `w = p + (z - p)/s`), so its dimension is at most 1.
* A continuous image of an `(n-1)`-dimensional compactum can be `n`-dimensional; dimension is not
  preserved by continuous maps. Hurewicz's dimension-raising theorem, `dim(domain) <= dim(image) +
  sup fiber dimension`, bounds the image from below, not above. The only upper bound that holds in
  general is the trivial one, `dim C_p <= n` (the image lies in `R^n`), and it is attained. That is
  exactly one too many: it does not give empty interior in `R^n`.
* The bound is attained at the worst case `dim T = n-2`, and it is mechanized
  (`jhw_the_naive_cone_dimension_bound_overshoots_by_one`). The empty-interior property holds
  exactly at codimension one, not two, in the exact rational model of the program
  (`jhw_the_shadow_has_interior_exactly_at_codimension_one`): the shadow of a line (codimension 1)
  is a half-plane with interior, while the shadow of a point (codimension 2) is a ray with empty
  interior.
* And (Shadow) already implies the theorem (Lemma S1). So any proof of (Shadow) is a proof of
  J-HW in disguise; it cannot be easier than the theorem. In fact (Shadow) is false as stated: for
  the sphere `T = S^{n-2}` around `p`, the shadow `C_p` is the closed exterior `{|z - p| >= 1}`,
  which has interior. So the perturbation route cannot rest on (Shadow); it would need a weaker
  condition, of the theorem's own strength.

Hence the perturbation/shadow route gives nothing, and the homological route needs AT and CD. No
elementary route is available, and the classification of J-HW as a "mechanical separation fact" is
wrong. The set identity behind the shadow is mechanized
(`jhw_the_cone_from_a_point_equals_the_points_whose_segment_meets_t`); the sharp empty-interior
fact is not, because it is the theorem.

### 3.3 J-SEC: the same obstruction

J-SEC's three nontrivial steps are the quotient manifold theorem, the regular-value theorem, the
flow box theorem, the implicit function theorem, and Liouville plus Marsden-Weinstein. Each is a
theorem of smooth topology or symplectic geometry, stated and used in section 4. None is
expressible in chemlean (section 3.1). The exact parts of J-SEC that a program *can* check are
mechanized and pass: the dimension chain `12 -> 8 -> 6 -> 5 -> 4`
(`jsec_the_planar_reduction_chain_ends_at_dimension_four`,
`jsec_the_section_dimension_is_two_k_minus_two`); the injectivity of the first-return map, whose
continuum proof is short and is a hand proof (section 3.4); and the determinant algebra of flux
(section 3.5). The smoothness, openness and flux identity are the named `sorry`.

### 3.4 The return map is injective (fully proved, hand)

*Claim.* `F` is injective on `U`.

*Proof.* Suppose `F(x_1) = F(x_2) = y`, with return times `tau_1 = tau(x_1)`, `tau_2 = tau(x_2)`,
both positive.

* If `tau_1 = tau_2 = tau`, then `phi_tau(x_1) = phi_tau(x_2)`; the flow `phi_tau` is injective
  (uniqueness of solutions), so `x_1 = x_2`.
* If `tau_1 < tau_2`, then `y = phi_{tau_1}(x_1) = phi_{tau_2}(x_2)`, so
  `x_1 = phi_{tau_2 - tau_1}(x_2)`. Now `0 < tau_2 - tau_1 < tau_2` and `x_1` lies in `L`, so the
  orbit of `x_2` meets `L` at the time `tau_2 - tau_1` strictly before `tau_2`. This contradicts
  the minimality of `tau_2` as the first return time of `x_2` (and `x_1 != x_2`, since
  `tau_2 - tau_1 < tau_2`).
* Symmetrically `tau_2 < tau_1` is impossible.

Hence `tau_1 = tau_2` and `x_1 = x_2`. QED.

The combinatorial core is mechanized: on a finite periodic orbit, the first-return map to any
subset is injective, exhaustively over all periods `2..8` and all subsets
(`a_first_return_map_on_a_finite_periodic_orbit_is_injective`). The continuum proof above is the
real argument and is a hand proof, not a program check. Existence of a return is node R and is not
claimed here.

### 3.5 The return map preserves the flux (hand, linear core mechanized)

The Hamiltonian flow preserves the symplectic form `omega` (Liouville), and the reduced space
carries the reduced symplectic form (Marsden-Weinstein). The section is 4-dimensional, so its
restricted form `omega_L = omega|_L` is symplectic, and `F`, being the flow restricted to `L`,
satisfies `F^* omega_L = omega_L`; the flux 4-form `omega_L ^ omega_L` is preserved. The linear
algebra behind it is mechanized: a determinant-1 linear map preserves the 2-form, and a rational
symplectic 4x4 map has determinant 1 and preserves the flux 4-form
(`a_unit_determinant_linear_map_preserves_the_area_two_form`,
`a_linear_symplectic_map_keeps_the_flux_four_form`).

### 3.6 Remark on non-compactness (K5's extra, not required by J-SEC)

`c1-c3`'s J-SEC also asserts that the components of `L` are not compact (K5 Lemma N2). The task's
J-SEC does not ask for this, and it is **not proved here**. The heuristic: the inner pair can
separate to infinity with the far body following at `R = S`, and on `{R = S}` the potential is
bounded below, so the kinetic energy is bounded and the configuration direction is unbounded. A
rigorous proof that a connected component is non-compact needs an explicit connected unbounded
family, which is left to K5. This leaf neither uses nor claims it.

## 4. The standard inputs, stated

* **AT (Alexander duality).** For a compact subset `A` of `S^n`, the reduced Cech cohomology
  satisfies `H~_i(S^n - A; Z) = H~^{n-i-1}(A; Z)` for all `i`. Used at `i = 0`.
* **CD (cohomological dimension).** For a compact metric space `A` of covering dimension `k`, the
  Cech cohomology vanishes above the dimension: `H^q(A; Z) = 0` for `q > k`.
* **DIM.** A nonempty open subset of `R^n` has covering dimension `n`; a finite closed sum has
  dimension the maximum of its parts.
* **SEC-MAN.** Quotient manifold theorem for a free proper compact-group action; the regular-value
  theorem applied to `(H, R)` (independent differentials on `{Rdot != 0}`).
* **SEC-RET.** Flow box theorem and the implicit function theorem for the smooth return time and
  the local diffeomorphism.
* **SEC-FLUX.** Liouville invariance of `omega` and the Marsden-Weinstein reduced form.

## 5. What would close the leaf

Either (a) a chemlean proof rule that can state and check the separation theorem (Alexander
duality, or the codimension non-separation theorem) as a primitive, with its `certificates.py`
part, tests and an ADR, delivered as a chemlean pull request; or (b) the acceptance of J-HW and
J-SEC as named joins in the tree, with `strict_closed = false`. Option (a) is out of scope here
(the task forbids touching chemlean). Option (b) is what the tree already does. There is no third
route: section 3.2 shows the elementary route is not easier than the theorem, and section 3.1 shows
no program can state it.

## 6. Checks

```
uv run chemlean three_bodies/leaves/b4-m1-margin-a5-jhw-jsec-textbook.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-a5-jhw-jsec-textbook.chem.py
```

Reported: `not finished (18 theorems; resting 6 on sorry)`. The `--sorries` run lists exactly the
six named inputs: `alexander_duality_for_compact_subsets_of_the_sphere`,
`cohomological_dimension_is_at_most_covering_dimension`,
`dimension_theory_open_sets_have_dimension_n_and_closed_sums_do_not_raise_it`,
`j_sec_the_launch_section_is_a_smooth_four_manifold`,
`j_sec_the_return_map_is_smooth_onto_its_image_and_open`,
`j_sec_the_return_map_preserves_the_flux`. The twelve non-sorry theorems all return `True`
(dimension bookkeeping, the codimension test, the planar count, the cone-bound overshoot, the
exact shadow threshold, the exact cone identity over 11 rational points, the dimension chains, the
exhaustive finite first-return model for periods `2..8`, and the determinant algebra).

## 7. Residuals covered, and supersession

| id | item | where |
| --- | --- | --- |
| m1-margin-r44 | J-HW, J-SEC | sections 2 and 3 |

This leaf supersedes, without editing them: section 2 of
[b4-m1-margin-local-03-geometry-symmetry.md](b4-m1-margin-local-03-geometry-symmetry.md) (which
held J-HW and J-SEC as bare `sorry`); the J-HW and J-SEC joins of
[c1-c3](c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md); the J-HW citation in
[b4-m1-margin-positive-07-spatial-decision.md](b4-m1-margin-positive-07-spatial-decision.md); and
the assumed J-SEC of
[b4-m1-margin-negative-04-herman-neighbourhood.md](b4-m1-margin-negative-04-herman-neighbourhood.md)
and [b4-m1-margin-a4-no-open-certificate-on-m1.md](b4-m1-margin-a4-no-open-certificate-on-m1.md).
Those files may keep their own copies until they are next touched; the statements, the standard
proofs and the obstruction here are the ones to cite. The H fleet keeps the polar-band interface;
nothing here depends on H.

Nothing here closes M1. It supplies sound, exactly stated inputs (non-separation and the section
facts) to the all-time strategies, and it keeps every open item named — now with the reason it
stays open.
