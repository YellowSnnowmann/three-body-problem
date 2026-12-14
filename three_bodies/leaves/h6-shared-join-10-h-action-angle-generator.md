# h6-shared-join-10-h-action-angle-generator: the action variable and the angle derivative

Shared join **10** of the H cluster: the exact chain

    dH_inner/dI = mu^3/I^3 = omega,   dI/dH_inner = 1/omega,
    X_I = (dI/dH_inner) X_{H_inner} = (1/omega) X_{H_inner},
    in an action-angle chart   X_I = d/d lambda.

The task types it as a citation from action-angle theory. This file does not re-read a source and
call it strict: it proves every algebraic and differential step of the chain, and states the
standard Kepler and action-angle inputs it uses precisely as a base in section B. The consumer
used the chain as a standard fact; here it is a theorem with a written proof.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** There is no
`sorry`, no join made only by reading, no open reduction, and no missing case. Chemlean checks the
finite algebra of the chain (section E). It cannot check the differential and geometric base
(section B): differentials on a symplectic manifold, a flow, and the existence of action-angle
coordinates. By [H-CLOSURE](H-CLOSURE.md) an unshown analysis base bars strict closure, exactly as
the consumer is already barred for its own hand proof. The join is no longer a read join.

## The shared statement

**Setting.** Let `(M, Omega)` be a symplectic manifold, smooth real or complex-analytic, of any
dimension, with `Omega` closed and nondegenerate. Let `U` be an open subset. Let `H : U -> R` (or
`-> C`) be `C^1` (holomorphic). Write `X_H` for its Hamiltonian field: `Omega(X_H, w) = dH(w)` for
every tangent `w`, the tree's convention. For `F, G` write `{F,G} = Omega(X_F, X_G) = X_G F`.

**SA-setting.** There is a nonconstant `I : U -> R` (or `-> C`) and a `C^1` (holomorphic) function
`h` on the range of `I`, with

    H = h(I)  on U,          omega := h'(I) != 0  on U,

and `h` **injective** on the range of `I` (in the real case `h'` has one sign; in the Delaunay
instance `h(I) = -mu^3/(2 I^2)` is strictly increasing on `I > 0`). Injectivity is what makes `I`
a function of `H`, and it is not implied by `h' != 0` globally: section D.1 shows two branches at
a critical point. Read `omega` as the function `h'(I) : U -> R\{0}`; this is `dH/dI`.

**SA1 (inverse derivative).** `dI = (1/omega) dH` as differentials on `U`. In a local coordinate
`t` along which `H` varies, `dI/dt = (1/omega) dH/dt`; this is what the consumer writes
`dI/dH_inner = 1/omega`.

**SA2 (the action field).** `X_I = (1/omega) X_H` on `U`. More generally, if `F = f o H` for a
`C^1` `f`, then `X_F = f'(H) X_H`; SA2 is the case `f = h^{-1}`, `f'(H) = 1/h'(I) = 1/omega`.

**SA3 (the generator).** Let `Phi_t` be the flow of `X_H` and put `g_s := Phi_{s/omega}`. Because
`omega = omega(H)` is conserved by `Phi`, `g_s` is a one-parameter group, and its generator is
`X_H/omega = X_I`. This is the field the consumer calls the generator of the circle action.

**SA4 (the action-angle chart).** In an action-angle chart `(lambda, I)` with the standard
orientation `Omega = d lambda ^ dI` (equivalently `{lambda, I} = 1`) on which `g_s` acts by
`lambda |-> lambda + s`, the field of the action is

    X_I = d/d lambda,

and on the Fourier mode `e^{i k lambda}` it acts as `X_I e^{i k lambda} = i k e^{i k lambda}`,
while `X_H e^{i k lambda} = i k omega e^{i k lambda}`.

**The Delaunay instance (the one the consumer uses).** With `H_inner = |p|^2/(2 mu) - mu/|q|`,
relative acceleration `ddot q = -q/|q|^3`, and the Delaunay action `I = mu sqrt(a)`, `a` the
semimajor axis, on the elliptic set:

    H_inner = -mu^3/(2 I^2),   dH_inner/dI = mu^3/I^3 = omega = a^{-3/2} > 0,   dI/dH_inner = 1/omega,
    X_I = (1/omega) X_{H_inner},

and in the Delaunay chart `(lambda = mean anomaly, I)` the field `X_I` is `d/d lambda`.

The orientation in SA4 is part of the statement, not a convention that may drift: with the
opposite form `dI ^ d lambda` the same computation gives `X_I = -d/d lambda` (section D.3). The
orientation `{lambda, I} = 1` in SA4 is the one the consumer's mode form uses: its program's
reconstruction `omega d_lambda chi_D = D - A D` holds with `X_I = +d/d lambda`, so the sign is
pinned, not guessed.

## Consumers

Only one consumer is listed in the task.

* **h4-k3-twist-fixed-tube-majorant** (`h4-k3-twist-fixed-tube-majorant.md`):
  - the statement item 1 (lines 64-65): `1/omega` and `X_I = X_{H_inner}/omega` are holomorphic on
    the tube with uniform `C^r` bounds;
  - section 6 (lines 258-266): the chain `dH_inner/dI = omega`, `dI/dH_inner = 1/omega`,
    `X_I = (1/omega)X_{H_inner}`, `I` a primitive of `1/omega` in `H_inner`, and "in an
    action-angle chart the generator is `d/d lambda`";
  - section 7 (lines 288-296): `X_I(chi_D) = (1/omega)(D - A D)` and the mode form
    `chi_D = (1/omega) sum_{k!=0} D_k e^{ik lambda}/(ik)`, `omega d_lambda chi_D = D - A D`,
    which uses SA4;
  - section 2 (line 140): `C_gen = sup_D |X_I| < infinity`, which uses SA2 to see `X_I` as
    `(1/omega)X_{H_inner}`, holomorphic because `1/omega` and `X_{H_inner}` are;
  - the companion program `the_generator_reconstructs_D_minus_AD`, which takes
    `omega * d_lambda chi_D = D - A D`, i.e. `X_H = omega X_I` with `X_I = d/d lambda`.
  Section C checks each hypothesis of the setting against this instance.

I also read the identical sentence at
[h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) section 7.3 (lines 366-367):
"Since `dI/dH_i = 1/omega`, `X_I = (1/omega) X_{H_i}` is the generator". It is the same statement
with the same convention. It is not a task consumer; the statement below covers it, since its
`H_i`, `I`, `omega` satisfy the same setting.

## Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): the header, sections 1 to
  7 (lines 1-300) **read in full**, including the statement item 1, section 6 and section 7; its
  program's section-7 Fourier checks **read**. Sections 8 to 11 were skimmed for the status and
  for the analysis-base convention; the present join does not depend on them.
* Its program `h4-k3-twist-fixed-tube-majorant.chem.py`: the mode helpers, `the_average_keeps_only_the_mean`,
  `the_primitive_has_the_homological_coefficient`, and `the_generator_reconstructs_D_minus_AD`
  **read**.
* [h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) lines 320-375, **read**, as the
  same-form neighbour.
* [note 52](../notes/52-b-averaging.md) sections 1 and 2 (lines 1-140), **read**. Section 2 states
  the fact the consumer cites: the action is "generated locally by a primitive of `1/omega` as a
  function of `H_0`", and `chi = (1/omega) average(s-pi) D o g_s`. Note 52 asserts this without
  proof. This file supplies the proof; nothing rests on note 52.
* No external paper or textbook is quoted. The standard base of section B is stated, not looked
  up.

## Joins made by reading (none)

No assertion of another leaf or note is a premise. SA1 is the chain rule for differentials; SA2
is the chain rule plus nondegeneracy; SA3 is the definition of the flow and the constancy of
`omega` along it; SA4 is a Darboux-chart computation. The single inputs are the standard base
facts B1-B6 of section B. In particular, the Kepler relation `a = -mu/(2H_inner)`, the mean-motion
relation `omega = a^{-3/2}`, and the existence of the Delaunay action-angle chart are standard
Kepler and action-angle theory, stated in B3-B6; they are not taken from a leaf or note of this
tree.

## A. The proof

### A.1 The Delaunay energy and its derivative

By B3 (Kepler energy and semimajor axis) `a = -mu/(2 H_inner)` on the elliptic set, and by B4
(Delaunay action) `I = mu sqrt(a)`, so `I^2 = mu^2 a = -mu^3/(2 H_inner)`. Solving for `H_inner`,

    H_inner = -mu^3/(2 I^2).                                                (A.1)

Differentiate (A.1) in `I` (the derivative of `I^{-2}` is `-2 I^{-3}`):

    dH_inner/dI = -mu^3/2 · (-2 I^{-3}) = mu^3/I^3.                         (A.2)

By B5 (Kepler's third law in this normalisation) the mean motion is `omega = a^{-3/2}`, and with
`I = mu sqrt(a)`, `mu^3/I^3 = mu^3/(mu^3 a^{3/2}) = a^{-3/2}`. Hence the two functions agree:

    omega = mu^3/I^3 = dH_inner/dI  > 0                                      (A.3)

on the elliptic set, where `I > 0` and `mu > 0`. This is SA-setting with `h(I) = -mu^3/(2 I^2)`,
`h'(I) = mu^3/I^3`, and the same algebra proves the Delaunay instance of SA1 in A.2.

The sign is worth stating: `h'(I) > 0`, so on the real elliptic set `h` is strictly increasing in
`I` and `I` is a function of `H_inner`. The consumer's branch `I = mu sqrt(-mu/(2 H_inner))` is
the positive branch, holomorphic on the fixed tube where `H_inner` avoids `0` (section C.2).

### A.2 SA1: the inverse derivative

**Lemma A.1.** Under SA-setting, `dI = (1/omega) dH` on `U`, with `omega = h'(I) != 0`.

*Proof.* `H = h(I)` is a composition. The chain rule for differentials (B1) gives, at each point
of `U`,

    dH = h'(I) dI = omega dI.

`omega` is a nowhere-zero function on `U`, so divide the one-form identity by it: `dI =
(1/omega) dH`. Read in any local coordinate `t`, this is `dI/dt = (1/omega) dH/dt`. ∎

This is the precise content of `dI/dH_inner = 1/omega` in the consumer: "because
`dH_inner/dI = omega`, `dI/dH_inner = 1/omega`." No injectivity of `h` is needed for the
differential identity; it holds pointwise where `omega != 0`.

### A.3 SA2: the field of a function of H

**Lemma A.2.** If `F = f o H` with `f` `C^1` (holomorphic) on the range of `H`, then
`X_F = f'(H) X_H` on `U`.

*Proof.* By the chain rule (B1), `dF = f'(H) dH`. The defining property of a Hamiltonian field
and the linearity of `Omega` in its first slot give, for every tangent `w`,

    Omega(f'(H) X_H, w) = f'(H) Omega(X_H, w) = f'(H) dH(w) = dF(w) = Omega(X_F, w).

The difference `X_F - f'(H) X_H` is annihilated by `Omega(., w)` for every `w`; nondegeneracy
(B2) forces it to vanish. ∎

**Corollary A.3 (SA2).** Under SA-setting, `I = h^{-1}(H)` is of the form `f o H` with
`f = h^{-1}`. Differentiating `h(h^{-1}(H)) = H` (B1) gives `h'(I) f'(H) = 1`, so
`f'(H) = 1/h'(I) = 1/omega`. Lemma A.2 gives

    X_I = (1/omega) X_H.                                                    (A.4)

In the Delaunay instance, (A.3) gives `omega = mu^3/I^3`, so `X_I = (I^3/mu^3) X_{H_inner}`.
Since `1/omega` is holomorphic on the tube and `X_{H_inner}` is holomorphic there, `X_I` is
holomorphic, and its sup `C_gen` is finite (section C.4). ∎

Note the hypothesis used: `I` is a function of `H`. Lemma A.2 is false for a general action
coordinate that is not a function of `H` (section D.2).

### A.4 SA3: the generator of the reparametrised flow

**Lemma A.4.** Let `Phi_t` be the flow of `X_H`, and put `g_s := Phi_{s/omega}`. Then `g_s` is a
local one-parameter group with `g_0 = id`, and its generator is `X_H/omega = X_I`.

*Proof.* `omega` is conserved by `Phi`: `omega = h'(I)` and `I = f(H)` are functions of `H`, and
`H o Phi_t = H`. Hence for `z in U` and small `s,t` with all points in `U`,

    g_s(g_t(z)) = Phi_{s/omega(g_t z)}(Phi_{t/omega(z)}(z))
                = Phi_{s/omega(z)}(Phi_{t/omega(z)}(z))
                = Phi_{(s+t)/omega(z)}(z) = g_{s+t}(z),

using that `omega(g_t z) = omega(z)` and the group law of the flow `Phi`. Differentiating
`g_s(z) = Phi_{s/omega(z)}(z)` in `s` at `s = 0` gives

    d/ds g_s(z)|_{s=0} = (1/omega(z)) d/dt Phi_t(z)|_{t=0} = (1/omega(z)) X_H(z) = X_I(z),

by (A.4). A one-parameter group is the flow of its velocity field, so its generator is `X_I`. ∎

Lemma A.4 does not use periodicity. The consumer's separate Lemma 6.1 proves `g_{2 pi} = id` and
freeness; this join needs only the generator statement, which is SA3.

### A.5 SA4: the action-angle chart

**Lemma A.5.** Let `(lambda, I)` be a chart with `Omega = d lambda ^ dI` on which `g_s` acts by
`lambda |-> lambda + s`. Then `X_I = d/d lambda`.

*Proof.* It is enough to compute the field on a smooth `u`. In the chart the form
`Omega = d lambda ^ dI` gives `Omega(d/d lambda, d/dI) = 1`, so the Poisson bracket is

    {u, v} = d lambda(X_u) dI(X_v) - dI(X_u) d lambda(X_v)
           = u_lambda v_I - u_I v_lambda,

where `u_lambda = d u/d lambda`, `u_I = d u/dI`. (This is the coordinate formula for the bracket
of a Darboux chart, B2 applied to this chart.) Since the tree's convention is `X_G F = {F,G}`,

    X_I u = {u, I} = u_lambda · 1 - u_I · 0 = u_lambda = (d u/d lambda).

As `u` is arbitrary, `X_I = d/d lambda`. For `H = h(I)` the same computation gives
`X_H u = {u, h(I)} = h'(I){u, I} = omega u_lambda`, so `X_H = omega d/d lambda`, consistent with
(A.4). ∎

**Fourier modes.** On `e^{i k lambda}`, `d/d lambda` multiplies the coefficient by `i k`; so
`X_I e^{i k lambda} = i k e^{i k lambda}` and `X_H e^{i k lambda} = i k omega e^{i k lambda}`.
This is the mode statement the consumer uses to compute `chi_D` and to recover
`omega d_lambda chi_D = D - A D`. It also fixes the orientation: the consumer's reconstruction
`omega d_lambda chi_D = sum_{k!=0} D_k e^{ik lambda}` holds with `X_I = +d/d lambda`, i.e. with
`{lambda, I} = +1`. ∎

## B. The standard base (not read, stated)

The proof uses six textbook facts. They are the geometry and Kepler base, not joins from a source
of this tree.

* **B1 (chain rule for differentials).** For `C^1` maps `h, I, F` on open sets, `d(h o I) =
  h'(I) dI`, and `d(f o H) = f'(H) dH`. In local coordinates this is the usual chain rule.
* **B2 (Darboux chart and nondegeneracy).** A symplectic form `Omega` satisfies: if
  `Omega(u, w) = 0` for every `w`, then `u = 0`; and in a Darboux chart `(lambda, I)` with
  `Omega = d lambda ^ dI` the Poisson bracket is `{u,v} = u_lambda v_I - u_I v_lambda`. Both are
  standard properties of a symplectic form and its Darboux coordinates.
* **B3 (Kepler energy and semimajor axis).** For the Kepler Hamiltonian
  `H_inner = |p|^2/(2mu) - mu/|q|` with relative acceleration `-q/|q|^3`, every elliptic orbit
  (`H_inner < 0`) has semimajor axis `a = -mu/(2 H_inner) > 0`.
* **B4 (Delaunay action).** The Delaunay action of that orbit is `I = mu sqrt(a)`.
* **B5 (Kepler's third law / mean motion).** With the Kepler parameter normalised to one, the mean
  motion (angular frequency of the mean anomaly) is `omega = a^{-3/2}`; and the Delaunay chart
  `(lambda = mean anomaly, I)` is an action-angle chart with `Omega = d lambda ^ dI`, `H_inner =
  h(I)`, and the Kepler flow reparametrised by mean anomaly acting as `lambda |-> lambda + s`.
* **B6 (ODE uniqueness).** A local `C^1` one-parameter group of maps with velocity field `Y` is
  the flow of `Y`: it solves the same initial-value problem, and a `C^1` field has at most one
  integral curve through each point.

B1 is one-variable calculus, B2 is the definition of a symplectic form and Darboux's theorem, and
B3-B5 are standard Kepler theory (the same standard theory the consumer's section 1 already cites
for its ellipse invariant). None is a claim specific to the three-body problem.

## C. The consumer's instance, checked

Take the consumer's setting of [h4-k3-twist-fixed-tube-majorant]
(h4-k3-twist-fixed-tube-majorant.md) sections 5 to 7.

1. **The manifold and the form.** `T = T_r` is an open complex tube in `C^{2n}` (`n = 2` or `3`)
   with the standard complex symplectic form; it is closed and nondegenerate, and the proof is
   algebraic in `Omega`, so it runs over `C`. `U = T`.
2. **SA-setting.** `H = H_inner`; `I = mu sqrt(-mu/(2 H_inner))` is the positive holomorphic branch
   on the tube, where `H_inner(T)` avoids `0` (consumer section 2). Equation (A.1) is
   `H_inner = -mu^3/(2 I^2)`, so `h(I) = -mu^3/(2 I^2)` and `h'(I) = mu^3/I^3`, nowhere zero on
   `T`. This is exactly the consumer's `omega = mu^3/I^3`.
3. **SA1.** Lemma A.1 gives `dI = (1/omega) dH_inner`, the consumer's `dI/dH_inner = 1/omega`.
4. **SA2.** Corollary A.3 gives `X_I = (1/omega) X_{H_inner}`. Since `1/omega` is holomorphic and
   `X_{H_inner}` is holomorphic, `X_I` is holomorphic on `T`, and `C_gen = sup_T |X_I| < infinity`
   is the consumer's section 2 bound. All of `1/omega, I, X_I` are free of `p` and `d`, because
   `H_inner` and `mu` are.
5. **SA3.** Lemma A.4 says the generator of `g_s = Phi_{s/omega}` is `X_I`. This is the
   consumer's Lemma 6.1 sentence "The generator of `g_s` is `X_{H_inner}/omega`", together with
   (A.4). Periodicity and freeness are the consumer's separate step, not claimed here.
6. **SA4.** In the Delaunay chart `(lambda = mean anomaly, I)`, Lemma A.5 gives
   `X_I = d/d lambda`. The consumer's mode form and its program's
   `the_generator_reconstructs_D_minus_AD` are exactly this, with the orientation `{lambda,I} = 1`.
7. **What is not claimed here.** The consumer's invariant tube (Lemma 5.1), the averaging and
   primitive existence (section 7), the Cauchy bounds, the `1/delta` Lie estimate, and the
   periodicity `g_{2 pi} = id` are separate steps. This file closes the action-angle generator
   chain only.

## D. Sharpness: the hypotheses and the orientation

1. **`omega != 0` is necessary.** Take `h(I) = I^2` on `R`. Then `h'(0) = 0`, and `H = 1/4` has
   the two action solutions `I = +-1/2`. So `I` is not a function of `H` at the critical point,
   and `dI/dH = 1/omega` has no meaning there. The companion checks the two branches exactly.
2. **`I = f(H)` is necessary.** In two action-angle pairs with `{lambda_j, I_k} = delta_jk`, take
   `H = I_1` and the *independent* action `I_2`. Then `X_{I_2} lambda_1 = {lambda_1, I_2} = 0`,
   while `(1/omega) X_H lambda_1 = {lambda_1, I_1} = 1` (`omega = dH/dI_1 = 1`). The fields
   differ, so SA2 is not a statement about an arbitrary action coordinate; it uses that `I`
   depends on `H` alone. The companion checks the two bracket values.
3. **The orientation is part of SA4.** With `Omega = d lambda ^ dI`, `{lambda, I} = 1` and
   `X_I = +d/d lambda`; with the opposite `Omega = dI ^ d lambda`, `{lambda, I} = -1` and
   `X_I = -d/d lambda`. The sign changes, so the claim is stated with the orientation the
   consumer's mode reconstruction fixes, `+d/d lambda`; a chart read with the opposite form would
   give the opposite sign and would not reproduce `omega d_lambda chi_D = D - A D`.
4. **`omega` constant along the flow is what makes `g_s` a group.** It holds here because
   `omega = omega(H)` and `H` is conserved; without it, `g_s = Phi_{s/omega}` would not satisfy
   `g_s o g_t = g_{s+t}`. The generator statement `d/ds g_s|_{0} = X_H/omega` does not need the
   group law, but SA3's identification of `X_I` as the generator of a one-parameter group does.

## E. The companion program

[h6-shared-join-10-h-action-angle-generator.chem.py]
(h6-shared-join-10-h-action-angle-generator.chem.py) checks only finite exact algebra, with
`Fraction` and exact complex pairs, no float:

* `H = -mu^3/(2 I^2)` from `I^2 = mu^2 a` and `H = -mu/(2a)`, symbolically and at the exact
  instance `mu = 2, a = 9/4` (`-4/9`);
* `d/dI(-mu^3/(2 I^2)) = mu^3/I^3` by exact symbolic differentiation;
* `dI/dH = 1/omega = I^3/mu^3` and `(1/omega) * omega = 1`;
* `X_{f(H)} = f'(H) X_H` for a general quadratic `f` in the plane, which is SA2's finite shadow;
* in a Darboux chart `(lambda, I)`, the bracket of a general quadratic `u` with `I` is `u_lambda`,
  with `{lambda, I} = 1` and `{I, I} = 0`; under the opposite orientation every bracket changes
  sign, so `{lambda, I} = -1` and the field is `-d/d lambda`;
* the Fourier mode algebra: `i^2 = -1`, `1/i = -i`, mode `k` gaining `i k`, and the primitive
  coefficient `1/(i k omega)` times `i k omega` equal to one on the sampled modes;
* the sharpness values of section D: two branches at a critical point, and the two computed
  brackets `{lambda_1, I_2} = 0 != 1 = {lambda_1, I_1}` for the independent second action.

It checks no flow, no inverse-function theorem, no existence of action-angle coordinates and no
Kepler orbit theory; those are the hand proof over B1-B6.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-10-h-action-angle-generator.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-10-h-action-angle-generator.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-10-h-action-angle-generator.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-10-h-action-angle-generator.chem.py

Results are recorded in section G.

## F. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo B1-B6:** SA1, SA2, SA3, SA4, and the Delaunay chain
  `H_inner = -mu^3/(2 I^2)`, `dH_inner/dI = mu^3/I^3 = omega`, `dI/dH_inner = 1/omega`,
  `X_I = (1/omega)X_{H_inner}`, `X_I = d/d lambda` in the chart. No case is dropped: the
  differential identities are pointwise on `U`; the field identity uses nondegeneracy and the
  chain rule only; the chart computation covers every smooth test function `u` and every
  integer mode `k`.
* **No `sorry`:** `--sorries` lists none.
* **No join made by reading:** no leaf or note is a premise. B1-B6 are standard, stated.
* **No open reduction:** the proof reduces to no other open obligation.
* **The exact blocker to `strict_closed`:** B1-B6, the differential and Kepler base, are not
  checked by chemlean. This is the same "bar from an unshown analysis base" that
  [H-CLOSURE](H-CLOSURE.md) applies to the k7 clock family and that the consumer records for its
  own hand proof. No chemlean rule can remove it: chemlean checks exact arithmetic and finite
  polynomial identities, and cannot quantify over a manifold, a differential, a flow, or the
  existence of action-angle coordinates. There is therefore no chemlean PR, `certificates.py`
  entry, test, or ADR to propose here. The right verdict is `proved` with `strict_closed = false`,
  and the residual is B1-B6.

What this file does **not** settle: the invariant tube, the periodicity `g_{2 pi} = id`, the
averaging bounds, and every dynamical input of the H tree. It settles the action-angle generator
chain those use as a standard fact.

## G. Run results

    three_bodies/leaves/h6-shared-join-10-h-action-angle-generator.chem.py: ok (11 theorems)
    three_bodies/leaves/h6-shared-join-10-h-action-angle-generator.chem.py: ok (11 theorems)   [--sorries]
    ruff check: All checks passed!
    ruff format --check: 1 file already formatted

`--sorries` lists no `sorry`. No theorem rests on `given`: every unknown is universally
quantified. No float is used. No other file was edited and nothing was committed.
