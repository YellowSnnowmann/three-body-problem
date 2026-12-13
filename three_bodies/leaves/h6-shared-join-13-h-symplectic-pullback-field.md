# h6-shared-join-13-h-symplectic-pullback-field: the general canonical pullback and its Lie derivative

Shared join **13** of the H cluster: the exact identity that the consumer used as a standard fact of
canonical maps. The task's source is
[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md) section 8, lines 358-362,
where the corrected field identity of Lemma 8.1 is stated:

    X_{G o Phi^chi_v}(z) = (DPhi^chi_v(z))^{-1} X_G(Phi^chi_v z),
    d/dv (Phi^chi_v)^* X_G = (Phi^chi_v)^* X_{{G,chi}},
    X_{P_v G - G} = int_0^v (Phi^chi_s)^* X_{{G,chi}} ds,     P_v G = G o Phi^chi_v.

The consumer's program checks the first line only on a planar shear. This file proves all three
lines in general: on any symplectic manifold, real or holomorphic, in every dimension, for any
canonical map and any Hamiltonian flow. The shear is one instance, not the theorem.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is shown
below. There is no `sorry`, no join made only by reading, no open reduction, and no missing case.
The base is the standard smooth-ODE and symplectic algebra of section B, stated precisely. Chemlean
cannot check that base (it is differential geometry, not finite exact algebra), so by
[H-CLOSURE](H-CLOSURE.md) the node is barred from strict closure exactly as the consumer already is
for its hand proof. The join itself is no longer a read join: it is a theorem with a written proof.

## The shared statement

Let `(M, omega)` be a smooth finite-dimensional manifold with a **symplectic form**: `omega` is a
closed (`d omega = 0`) nondegenerate 2-form. Write `T_z M` for the tangent space, `DPhi(z)` for the
derivative of a smooth map, and `DPhi(z)^{-1} : T_{Phi z} M -> T_z M` for the inverse of an
invertible derivative.

**Definitions (the tree's conventions).**

* `X_H` is the Hamiltonian field of `H` in `C^infinity(M)`: `iota_{X_H} omega = dH`, that is
  `omega(X_H, w) = dH(w)` for every tangent `w`.
* The Poisson bracket is `{F,G} := omega(X_F, X_G) = dF(X_G) = X_G F`. Thus `X_G F = {F,G}`, which
  is the convention of note 52 and of the consumer.
* A diffeomorphism `Phi` is **canonical** when `Phi^* omega = omega`, that is
  `omega_{Phi z}(DPhi(z) u, DPhi(z) w) = omega_z(u,w)` for all tangent `u,w`.
* The **pullback of a vector field** by a diffeomorphism `Phi` is
  `(Phi^* Y)(z) := (DPhi(z))^{-1} Y(Phi z)`. This is the pushforward by `Phi^{-1}`; it is a
  definition, not a hypothesis.

**SP (canonical pullback).** If `Phi` is canonical and `F` is smooth, then
`X_{F o Phi}(z) = (DPhi(z))^{-1} X_F(Phi z)`, i.e. `X_{F o Phi} = Phi^* X_F`.

**LC (Lie-derivative commutation).** If `Phi_v` is the flow of a smooth field `X` and `Y` is a
smooth field, then `d/dv (Phi_v^* Y) = Phi_v^* [X, Y]`, where `[X,Y] = DY . X - DX . Y` is the Lie
bracket (so `[X,Y] f = X(Yf) - Y(Xf)`).

**INT (the consumer's integral).** If `chi` is smooth with flow `Phi^chi_v`, `G` is smooth, and
`P_v G = G o Phi^chi_v`, then on every domain where the flow exists for `0 <= s <= v`,

    X_{P_v G - G} = int_0^v (Phi^chi_s)^* X_{{G,chi}} ds.

The proof also gives the bracket identity `[X_chi, X_G] = X_{{G,chi}}` of the middle line.

## Consumers

Only one consumer is listed in the task.

* **h4-k3-twist-fixed-tube-majorant** (h4-k3-twist-fixed-tube-majorant.md), section 8, Lemma 8.1,
  lines 358-362, used in section 11 and in the companion program
  (h4-k3-twist-fixed-tube-majorant.chem.py, `the_pullback_field_is_the_inverse_jacobian`). Its
  instance: `M` is the complex tube `T` in `C^{2n}` (`n = 2` or `3`) with the standard complex
  symplectic form; `F = G` and `chi = chi_D` are holomorphic on `T`; `Phi^chi_v` is their
  Hamiltonian flow; `P_v G = G o Phi^chi_v`. Section C checks each hypothesis of SP, LC and INT
  against that instance.

I also read the identical `^*-form` at
[h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) section 7.6 (the `DISP` proof, lines
around 419), which is the same statement with the same convention. It is not a task consumer. The
same identity appears in pushforward notation at
[h4-k3-twist-centred-twist-c8](h4-k3-twist-centred-twist-c8.md) `DISP`; that leaf uses its own
convention `(Phi_t)_*`, so the present file proves the `^*-form` stated by the task and does not
restate that convention.

## Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): the header, section 8
  (Lemma 8.1, where the identity is displayed and used) and its continuation, sections 10 (the
  analysis base) and 11 (status), **read**. The earlier sections 1-7 were skimmed for notation; the
  identity does not depend on them.
* Its program h4-k3-twist-fixed-tube-majorant.chem.py, the section-8 checks
  (`the_pullback_field_is_the_inverse_jacobian` and neighbours), **read**.
* [h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) lines 400-430 and
  [h4-k3-twist-centred-twist-c8](h4-k3-twist-centred-twist-c8.md) lines 255-275, **read**, as the
  same-form neighbours named above.
* No note or paper of this tree is used as a premise. No external textbook is quoted. The base
  facts of section B are standard and are stated, not looked up.

## Joins made by reading (none)

No assertion of another leaf or note is a premise. SP is proved from the definitions; LC from the
flow and the variational equation; INT from SP, LC and the bracket identity. The single
problem-specific object is the consumer's own map `Phi^chi_v`, and section C checks that it meets
the general hypotheses. The only inputs are the standard facts B1-B5, which are not joins from this
tree's literature.

## A. The proof

### A.1 SP: the canonical pullback identity

**Lemma 1 (SP).** Let `Phi` be canonical and `F` smooth. Then for every `z` and every tangent `w`,

    omega_z(X_{F o Phi}(z), w) = d(F o Phi)_z(w) = dF_{Phi z}(DPhi(z) w)
                              = omega_{Phi z}(X_F(Phi z), DPhi(z) w).

Write `v := (DPhi(z))^{-1} X_F(Phi z)`, so `X_F(Phi z) = DPhi(z) v`. Canonicality gives
`omega_{Phi z}(DPhi(z) v, DPhi(z) w) = omega_z(v,w)`. Hence the last term is `omega_z(v,w)`, and

    omega_z(X_{F o Phi}(z) - v, w) = 0      for every w.

Nondegeneracy of `omega_z` forces `X_{F o Phi}(z) = v = (DPhi(z))^{-1} X_F(Phi z)`. ∎

No closedness of `omega` is used: only nondegeneracy and `Phi^* omega = omega`. The same proof,
read over `C` with complex-linear derivatives and a holomorphic `omega`, gives the holomorphic
case on a complex manifold.

### A.2 Flows of Hamiltonian fields are canonical

**Lemma 2.** Let `H` be smooth and let `Phi_v = Phi^H_v` be the local flow of `X_H`. Then each
`Phi_v` is canonical wherever it is defined.

*Proof.* By Cartan's formula `L_X = d iota_X + iota_X d` and `d omega = 0`,

    L_{X_H} omega = d(iota_{X_H} omega) + iota_{X_H}(d omega) = d(dH) + 0 = 0.

For a flow, `d/dv (Phi_v^* omega) = Phi_v^* L_{X_H} omega = 0`, so `Phi_v^* omega` is constant in
`v`; at `v = 0` it is `omega`. Hence `Phi_v^* omega = omega`. ∎

### A.3 LC: the Lie derivative of the vector-field pullback

**Lemma 3 (LC).** Let `X` be a smooth field with flow `Phi_v`, and `Y` a smooth field. Then

    d/dv (Phi_v^* Y) = Phi_v^* [X, Y],     [X, Y] = DY . X - DX . Y.

*Proof.* Fix `z` in the common domain and put `A(v) := DPhi_v(z)`. Then `A(v)` is invertible,

    A'(v) = DX(Phi_v z) A(v)          (differentiate d/dv Phi_v(z) = X(Phi_v z) in z),

and `(Phi_v^* Y)(z) = A(v)^{-1} Y(Phi_v z)`. Differentiating the product,

    d/dv (Phi_v^* Y)(z)
      = (d/dv A^{-1}) Y(Phi_v z) + A^{-1} d/dv [Y(Phi_v z)]
      = -A^{-1} DX(Phi_v z) A A^{-1} Y(Phi_v z) + A^{-1} DY(Phi_v z) X(Phi_v z)
      = A^{-1} [DY(Phi_v z) X(Phi_v z) - DX(Phi_v z) Y(Phi_v z)]
      = A^{-1} [X, Y](Phi_v z)
      = (Phi_v^* [X, Y])(z). ∎

The middle uses `d/dv A^{-1} = -A^{-1} A' A^{-1}` and `A' = DX . A`; the last uses the definition
of the pullback at `Phi_v z`.

### A.4 The bracket of Hamiltonian fields

**Lemma 4.** For smooth `F, H`,

    [X_F, X_H] = X_{{H,F}};      in particular     [X_chi, X_G] = X_{{G,chi}}.

*Proof (coordinate-free).* The identity `L_X(iota_Y alpha) = iota_{[X,Y]} alpha + iota_Y L_X alpha`
holds for every field `X`, field `Y` and form `alpha` (it is the Leibniz rule for `L_X = d iota_X +
iota_X d`). Put `X = X_F`, `Y = X_H`, `alpha = omega`. Then

    iota_{[X_F, X_H]} omega = L_{X_F}(iota_{X_H} omega) - iota_{X_H}(L_{X_F} omega).

The second term vanishes: `L_{X_F} omega = d(iota_{X_F} omega) + iota_{X_F} d omega = d(dF) + 0 =
0`. The first is `L_{X_F}(dH) = d(L_{X_F} H)` because `d` commutes with `L_{X_F}`, and
`L_{X_F} H = dH(X_F) = X_F H = {H,F}`. Hence

    iota_{[X_F, X_H]} omega = d({H,F}) = iota_{X_{{H,F}}} omega.

Nondegeneracy gives `[X_F, X_H] = X_{{H,F}}`. Taking `F = chi`, `H = G` gives
`[X_chi, X_G] = X_{{G,chi}}`. ∎

*Second proof, from Lemmas 1-3 (an independent check of the signs).* By Lemma 2 each `Phi^F_v` is
canonical, so Lemma 1 gives `(Phi^F_v)^* X_H = X_{H o Phi^F_v}` for every `v`. Differentiate at
`v = 0`. The left side is `[X_F, X_H]` by Lemma 3. On the right, `H o Phi^F_v` has `v`-derivative
`dH(X_F) o Phi^F_v = {H,F} o Phi^F_v`, which at `0` is `{H,F}`; the map `H |-> X_H` is linear, so
the derivative is `X_{{H,F}}`. Hence `[X_F, X_H] = X_{{H,F}}` again. ∎

### A.5 INT: the integral identity

**Corollary 5.** Let `chi, G` be smooth, `Phi^chi_v` the flow of `X_chi`, and `P_v G = G o Phi^chi_v`.
Then, wherever the flow is defined for `0 <= s <= v`,

    X_{P_v G - G} = int_0^v (Phi^chi_s)^* X_{{G,chi}} ds.

*Proof.* By Lemma 2, `Phi^chi_v` is canonical, so Lemma 1 with `F = G` and `Phi = Phi^chi_v` gives

    X_{P_v G} = X_{G o Phi^chi_v} = (Phi^chi_v)^* X_G.                              (5.1)

By Lemma 3 with `X = X_chi` and `Y = X_G`, and Lemma 4,

    d/ds (Phi^chi_s)^* X_G = (Phi^chi_s)^* [X_chi, X_G] = (Phi^chi_s)^* X_{{G,chi}}. (5.2)

The right side of (5.2) is continuous in `s`, so the fundamental theorem of calculus in the
finite-dimensional vector space of tangent vectors gives

    (Phi^chi_v)^* X_G - (Phi^chi_0)^* X_G = int_0^v (Phi^chi_s)^* X_{{G,chi}} ds.

Since `Phi^chi_0 = id`, the pullback at `0` is `X_G`. The field of a difference of Hamiltonians is
the difference of fields, `X_{{P_v G - G}} = X_{P_v G} - X_G` (the map `H |-> X_H` is linear). With
(5.1) this is the claim. ∎

At `v = 0` both sides are `0`, as they must be. No completeness of the flow is assumed: the identity
is local, on the domain where `Phi^chi_s(z)` exists for the finite interval `[0,v]`. This is exactly
the consumer's setting `|v| <= 1` on `T_delta`.

## B. The standard base (not read, stated)

The proof uses five textbook facts. They are the analysis/geometry base, not joins from a source of
this tree.

* **B1 (flow).** A smooth field has a unique local flow: for each `z` there are `epsilon > 0` and a
  smooth `Phi_v(z)`, `|v| < epsilon`, with `d/dv Phi_v(z) = X(Phi_v(z))`, `Phi_0(z) = z`, and the
  group law `Phi_{v+w} = Phi_v o Phi_w` where both sides are defined.
* **B2 (variational equation and smooth dependence).** `D Phi_v(z)` exists, is invertible, is
  smooth in `(v,z)`, and obeys `d/dv DPhi_v(z) = DX(Phi_v z) DPhi_v(z)`.
* **B3 (Cartan and the Lie derivative).** `L_X = d iota_X + iota_X d`, and
  `L_X(iota_Y alpha) = iota_{[X,Y]} alpha + iota_Y L_X alpha` for the bracket
  `[X,Y] = DY . X - DX . Y`; `d^2 = 0`.
* **B4 (fundamental theorem of calculus).** If `f : [0,v] -> V` into a finite-dimensional vector
  space is continuous, then `s |-> int_0^s f` is differentiable with derivative `f`; if `f` is the
  derivative of a `C^1` map, `f(v) - f(0) = int_0^v f'(s) ds`.
* **B5 (nondegeneracy).** If `omega_z(u,w) = 0` for every `w`, then `u = 0`.

B1-B2 are the theory of ordinary differential equations, B3 is the calculus of differential forms,
B4 is one-variable calculus, and B5 is the definition of a symplectic form. None is a claim about
the three-body problem. The options of a chemlean rule are irrelevant here: these are statements
about smooth maps, limits and integration, which the exact-arithmetic prover does not express.

## C. The consumer's instance, checked

Take the setting of [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md) section 8.

1. **The manifold and the form.** `T` is the open complex tube of section 4 (and 5), inside
   `C^{2n}` with `n = 2` or `3`, carrying the standard complex symplectic form
   `omega = sum_i dq_i ^ dp_i`. It is closed and nondegenerate, so it is a symplectic form in the
   sense of section B (the proof is algebraic in `omega`, so it runs over `C`). The consumer works
   on the `delta`-shrunk `T_delta`, an open subset; the identity is local and holds there.
2. **The canonical map.** `Phi^chi_v` is the flow of the Hamiltonian field `X_chi`, `chi = chi_D`.
   By Lemma 2 it is canonical; this is exactly the sentence "`Phi^chi_v` is canonical" that the
   consumer uses. The shear program check is the special map `(x,y) |-> (x + t y, y)`, whose
   Jacobian has determinant one; Lemma 1 covers it and every other canonical map.
3. **The data.** `G` and `chi` are holomorphic on `T` (the consumer's sections 6 and 7), so they are
   smooth in the sense of B1-B2; the flow `Phi^chi_v` is holomorphic in `(z,v)`.
4. **The identity used.** With `F = G`, Lemma 1 gives `X_{G o Phi^chi_v} = (Phi^chi_v)^* X_G`, and
   Corollary 5 gives

       X_{P_v G - G} = int_0^v (Phi^chi_s)^* X_{{G,chi}} ds,     P_v G = G o Phi^chi_v.

   This is precisely the displayed corrected identity of lines 358-362, "not
   `(D Phi^chi_v - I) X_G`".
5. **The bracket convention.** The consumer writes `X_{{G,chi}} = J d{G,chi}` and
   `{G,chi} = dG(X_chi)`. In our notation `{G,chi} = omega(X_G, X_chi) = dG(X_chi)`, and Lemma 4
   gives `[X_chi, X_G] = X_{{G,chi}}`. The conventions agree; there is no sign to change.
6. **What is *not* claimed here.** The consumer's *estimate* `|(DPhi^chi_s)^{-1}| <= e` and the
   Cauchy `1/delta` bound are separate analytic steps (its section 8 after the identity). This file
   closes only the identity join, not the norm bound. The identity is used there; it is not the norm
   estimate.

## D. Sharpness: the hypotheses and the wrong formula

1. **Canonicality is essential.** For a non-canonical map the identity is false. Take
   `A = diag(2,1)` (determinant 2, not symplectic), `F(u,v) = uv`, `z = (1,1)`. Then
   `X_{F o A}(z) = (2,-2)`, while `A^{-1} X_F(A z) = (1/2,2)`. The companion checks the two
   components as exact rationals (`a_non_canonical_map_breaks_the_pullback_field_identity`).
2. **The earlier wrong formula `(DPhi_v - I) X_G` is false.** Take `chi = y^3/3`, whose field is
   `X_chi = (y^2,0)` and whose flow is `Phi_v(x,y) = (x + v y^2, y)`; this family is canonical and
   not affine. Take `G = x`, so `X_G = (0,-1)` and `{G,chi} = y^2`, `X_{{G,chi}} = (2y,0)`. Then
   `P_v G - G = v y^2`, hence `X_{P_v G - G} = (2 v y, 0)`, while
   `(DPhi_v - I) X_G = (-2 v y, 0)`. They differ by `(4 v y, 0)`, so the old displayed form is not
   the identity. The missing term is `X_G(Phi_v z) - X_G(z)`, which the bracket integral carries.
   The companion checks the correct derivative and the sign of the wrong expression.
3. **The general theorem is not a shear statement.** The companion checks Lemma 1 for the non-shear
   canonical matrix `[[1,1],[1,2]]` (`det = 1`) on a general quadratic `F`, and for the non-affine
   flow above; it checks the bracket identity on a general quadratic pair `chi, G`. None of these
   is a shear. The hand proof covers all of them at once, in every dimension.

## E. The companion program

[h6-shared-join-13-h-symplectic-pullback-field.chem.py]
(h6-shared-join-13-h-symplectic-pullback-field.chem.py) checks only finite polynomial identities
with the exact prover, in the plane with `X_F = (F_y, -F_x)` and `{F,G} = F_x G_y - F_y G_x`:

* unit determinant for the shear and for `[[1,1],[1,2]]`, determinant two for `diag(2,1)`;
* Lemma 1 for the non-shear `[[1,1],[1,2]]` on a general quadratic `F`;
* the failure of Lemma 1 for `diag(2,1)` at an explicit point;
* Lemma 4 on a general quadratic `chi, G`;
* the derivative identity of Lemma 3 for the non-affine flow of `chi = y^3/3`;
* the sign of the wrong expression `(DPhi_v - I) X_G`.

It checks no limit, flow existence, integration or manifold statement; those are the hand proof
(section A) over the base B.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-13-h-symplectic-pullback-field.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-13-h-symplectic-pullback-field.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-13-h-symplectic-pullback-field.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-13-h-symplectic-pullback-field.chem.py

Results are recorded in section G.

## F. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo B1-B5:** SP, LC, the bracket identity, and INT, on any symplectic
  manifold, real or holomorphic, in every dimension. No case is dropped: Lemma 1 handles every
  tangent `w` and uses only nondegeneracy; Lemma 3 handles every `v` in the flow domain; Lemma 4
  handles every pair `F,H`; Corollary 5 handles every `v` for which `[0,v]` lies in the flow
  domain. The canonicality hypothesis is not weakened (section D shows it is necessary).
* **No `sorry`:** `--sorries` lists none.
* **No join made by reading:** no leaf or note is a premise. B1-B5 are standard, stated.
* **No open reduction:** the proof reduces to no other open obligation.
* **The exact blocker to `strict_closed`:** B1-B5, the smooth-ODE and differential-form base, are not
  checked by chemlean. This is the same "bar from an unshown analysis base" that
  [H-CLOSURE](H-CLOSURE.md) applies to the k7 clock family and that the consumer already records
  for its own hand proof. No chemlean rule can remove it: chemlean's prover works with exact real
  arithmetic and polynomial identities, and cannot quantify over a flow, a limit `v -> 0`, or a
  vector-valued integral. There is therefore no chemlean PR, `certificates.py` entry, test, or ADR
  to propose here; adding one would not express the statement. The right verdict is `proved` with
  `strict_closed = false`, and the residual is B1-B5.

What this file does **not** settle: the consumer's Cauchy majorant and its `1/delta` constant, the
invariant tube, and every dynamical input of the H tree. It settles the identity those use as a
standard fact.

## G. Run results

    three_bodies/leaves/h6-shared-join-13-h-symplectic-pullback-field.chem.py: ok (6 theorems)
    three_bodies/leaves/h6-shared-join-13-h-symplectic-pullback-field.chem.py: ok (6 theorems)   [--sorries]
    ruff check: All checks passed!
    ruff format --check: 1 file already formatted

`--sorries` lists no `sorry`. No theorem rests on `given`: every unknown is universally quantified.
No float is used. No other file was edited and nothing was committed.
