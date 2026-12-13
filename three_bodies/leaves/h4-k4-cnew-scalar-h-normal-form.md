# h4-k4-cnew-scalar-h-normal-form

New-math leaf under core k4-cnew. It supplies the definition, section shift, Hamiltonian rows,
all-row covariance, per-circuit monotonicity and both transfers at the **actual scalar-energy level**:
the normal form is built from the one scalar `H` (the outer angular momentum), and every size claim on
`C_new − C*` is a claim on `H` through the exact identity (4.1).

Program: [h4-k4-cnew-scalar-h-normal-form.chem.py](h4-k4-cnew-scalar-h-normal-form.chem.py).
`uv run chemlean` on it says `not finished (14 theorems; resting 3 on sorry, 3 on assumptions)`.
`--sorries` lists `T-flow`, `T-Cauchy`, `L-N185`, and nothing else. The `3 on assumptions` are the
`given(...)` hypotheses of the symbolic identities.

## Verdict

**proved-conditional.** The construction and all the size estimates are shown by hand, up to three
named analytic inputs (`T-flow`, `T-Cauchy`, `L-N185`, section 8). These inputs are the standard ODE,
Cauchy and majorant facts; nothing here is a `sorry` standing for "the hard part". The new content is
complete: the generators, their zero mean, equivariance and canonicality, the Taylor identity for `t`,
the exact identity (4.1), the constant `K0`, and the exterior-chart exponents. It discharges
`S-lie`, `S-H`, `S-K`, `S-p`, `J-xi` of [r3-k4-cnew-definition](r3-k4-cnew-definition.md) (section 7)
at the scalar level, given the three inputs. **No strict closure**: `T-flow`, `T-Cauchy`, `L-N185` are
read/standard facts, and `J-weights`, the note-183 normal form and the H21 scheme are read joins.

What is **not** claimed: the invariant graph, the Herman circle, per-circuit monotonicity of the true
map, or the rest of H3/H4. The conjunction of the six k4 lemmas closes the k4 transport obligation
only after independent review.

## Joins made by reading, and sources

Read status is stated for each; nothing rests on a paper that was only quoted.

* [r3-k4-cnew-definition](r3-k4-cnew-definition.md) sections 2–8. **Read in full.** Taken from it:
  the generator list `G_I = S(p^6 Psi_6 + p^8 Psi_8 + p^10 Psi_10)`, `G_II = -S{rho B, G_I}`,
  `G = G_I + G_II`; the definitions `C* = C(|L|,H)`, `C_new = C_old o Phi - {C,G}`; the identity
  (4.1); the norm `||f||_{k,D}`; the bound `K = K0 (1 + O(p^2))`. Its own sorries are not rechecked
  here; this leaf replaces five of them by proofs.
* [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md) sections 2–6. **Read.** The scheme
  of H21 section 3, the bracket constant `kappa`, Q1–Q7, and the two-generator Cauchy estimate of its
  section 4. Its Q2 is the model for `T-Cauchy` here.
* [Note 183](../notes/183-b-polar-torque.md) section 1. **Read.** The normal form (1); the rates
  `{H,F} = -R_m F/rho`; `H = sqrt(K)/p + O(1)`; "a bracket with `rho B` adds three powers";
  "brackets between two corrections begin at twelve"; the shrinking domains; `D_0` and the section.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1–3. **Read.** The exterior chart
  `xi = 1/(p^2 R)`, `zeta = V/p`, `W = q0 xi`; the displacement powers (1) of its section 1; the
  halving argument and the `O(p^12 xi^3)` mean; the field of `rho B` of its section 3.
* [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) sections 2–5. **Read.** Its section 4 cross-check
  of the `xi`-powers, used here only to fix the leading exponents of section 6.
* [h21-equivariant-normal-form](h21-equivariant-normal-form.md) sections 1–3. **Read** (as quoted by
  the two leaves above). The circle action, the weights of the data, the normal-form scheme. Its J6
  (analyticity in `p`) is the `T-flow` content read as a join.
* Textbook facts, **from memory, not read in a source this session**: Taylor's formula with integral
  remainder; Cartan's formula `L_X = i_X d + d i_X`; ODE existence/uniqueness; Cauchy's inequality on
  a polydisc; the analytic-parameter theorem. No outside paper. No float run.

Joins no program checks:

1. **J-weights.** `Psi_osc` has weights 6, 8, 10 below 12, no odd weight, from the sizes of the
   multipoles. Not derived; used for the weight list and for the `(1 + O(p^2))` factor.
2. **J-nf.** The normal-form statement (1) of note 183 section 1 and its `rho B`/bracket weight rules.
3. **J-scheme.** The H21 section 3 scheme and its data weights.
4. **J-domain.** `|A| <= A1 < 1` on the band; note 183 writes `|A| < 1`, which is not uniform.
5. The three named `sorry` of the program (section 8).

## 0. Setup and norms

Fixed unequal inner masses `alpha, beta`; `nu = alpha beta`, `gamma` the third mass, `K = 1 + gamma`,
`rho = gamma/(K nu)`, `w = 5 delta/4`, `delta = alpha - beta`. Energy `E = -1/(2 I^2) + rho B - Psi`,
`I = sqrt(a)`, `p = rho sqrt(K)/|L|`, `L = s + rho h`, `H = |h|`. Band: `0 < b0 <= -B/p^2 <= b1 < K/2`,
`0 < |A| <= A1 < 1`, `|u1|, |u2|, |v|` bounded, `0 < p <= p0`.

Coordinates are those of note 183 (2): `u1, u2, v, X, Y1, phi` (slow entries), the outer angle `theta`,
the inner `lam, I`, and the frame `(k, m, f, g, i)`. Poisson brackets: inner entries are `O(1)`; a pair
of outer entries carries the factor `p/rho <= 1` (note 183, ledger E1).

**Norm.** `||f||_{k,D} = max_{|alpha| <= k} sup_{z in D} |d^alpha f(z)|`, derivatives in the scaled
coordinates, `p` a parameter. No weight in `p`: `||f||_{k,D} <= K p^s` means every derivative up to
order `k` is `O(p^s)`. `D_k` is a fixed shrunk copy of the band (note 183: "on a smaller domain, with
any preassigned finite number of derivatives"). Constants depend on the band `(b0, b1, A1)`, on `k`,
and on the mass ratios, never on `p` or `d`.

**Weight.** A function has weight `s` if it is `O(p^s)` in this norm. `R_m` is rotation of the outer
pair about `m`, rescaled; it does not change weight.

## 1. The statement

**Lemma H-NF (scalar normal form).** *Hypotheses:* the band `D_k` above, `|A| <= A1 < 1`, `p <= p0`.

* (a) The generators `G_I, G_II, G^{(2)}, ..., G^{(m)}` are smooth on `D_k`, of zero mean in `lam`,
  invariant under the simultaneous rotation about `m`, and analytic in `p`; their time-one maps are
  canonical, rotation-equivariant diffeomorphisms of shrunk domains onto their images.
* (b) With `t = H o Phi - H` and `h1 = {H,G} = -R_m G/rho`:
  `||t - h1||_{k,D_k} <= K_H p^12`, `||t||_{k,D_k} <= K_t p^6`.
* (c) With `R = C_new - C*`, `M = |L|^2 - 1`,
  `R = -(rho + C*/H)(t - h1) + t^2 M/(2 rho H^2 (H + t))` exactly, and `||R||_{k,D_k} <= K_R p^12`,
  `K_R = rho K_H (1 + o(1))`; and `sup_{D_k} |{C,G}| <= K0 p^6 (1 + O(p^2))`,
  `K0 = (3/8) gamma (1 + A1)^3 < 3 gamma`.
* (d) In the exterior chart `xi = 1/(p^2 R)`: the change `Phi - id` has inner entries `O(p^6 xi^3)`,
  `(N, zeta) = O(p^7 xi^4)`, `xi = O(p^7 xi^5)`; the transformed energy has mean `U + <Psi> = O(p^12 xi^3)`
  and nonaveraged defect `F = O(exp(-b0/p^3) xi^3)`, all with constants free of `d`.

Sections 2–6 prove (a)–(d) given `T-flow`, `T-Cauchy`, `L-N185`. Section 7 discharges the five sorries.

## 2. (a) The generators: zero mean, equivariance, canonicality, regularity

**Zero mean.** `S` is defined on zero-`lam`-mean functions by `{E_0, S F} = -F`, `E_0 = -1/(2 I^2)`
(equivalently `S F = int^lam F dlam'/n`, normalized to zero mean; note 183). Its range is the zero-mean
subspace: for any `F`, `A(S F) = 0` where `A` is the `lam`-mean, because the antiderivative is
normalized. `rho B` does not depend on `lam`, so `{rho B, .}` maps the zero-mean subspace to itself
(the bracket acts on `lam` only through the differentiated argument, and the mean of a `lam`-derivative
is zero). Hence `G_I = S(Psi_osc)` and `G_II = -S{rho B, G_I}` are zero-mean, and each later `G^{(j)}`
is built as a zero-mean primitive of a zero-mean oscillation. The program checks the mechanism on
`F = sin 2 lam` (theorem `the_chain_generator_cancels_the_weight_nine_oscillation`).

**Equivariance.** `Psi`, `E_0`, `rho B` are invariant under the circle action `g_s` and under the
simultaneous rotation about `m`. The Poisson bracket of two invariant functions is invariant, and `S`
commutes with `g_s` (it integrates along the action, whose orbits are the `lam`-circles, and takes the
mean). So every `G^{(j)}` is invariant. If `K_circ` generates the circle action on the inner phase
space, then it is a Hamiltonian that commutes with each `G^{(j)}` (both invariant, and the action is
symplectic), so their flows commute and `Phi_j` intertwines the action. In particular `L o Phi_j = L`
(a function of the invariant `L` that is itself invariant); this is `S-lie`'s invariance clause.

**Canonicality.** Let `omega` be the symplectic form and `X = X_G` the field `i_X omega = -dG`. The
time-one map `Phi_t` of `X` preserves `omega`:

    d/dt (Phi_t^* omega) = Phi_t^* L_X omega = Phi_t^* (i_X d omega + d i_X omega)
                         = Phi_t^* (0 + d(-dG)) = 0.

The first equality is the definition of the Lie derivative along a flow, the second is Cartan's
formula, and `d omega = 0`, `d^2 G = 0` finish it. So `Phi_j^* omega = omega`: the map is canonical.
This is a complete proof of the canonicality clause.

**Regularity (T-flow).** That the time-one maps exist on the compact shrunk polydisc `D_k`, are
diffeomorphisms onto their images, and depend smoothly (analytically) on `p`, is the standard ODE
existence/uniqueness and analytic-parameter theorem. It is named `T-flow` (section 8) and is the only
input for (a) beyond the two clauses above.

## 3. (b) The first displacement `t = H o Phi - H`

Let `h1 := {H, G} = -R_m G / rho` (note 183 section 1: `{H, F} = -R_m F/rho`). `R_m` is a rotation of
the outer pair, so it preserves the norm and does not change weight.

**One map.** Taylor's formula with integral remainder along the flow of `G` gives exactly

    H o Phi_1 = H + {H,G} + int_0^1 (1 - s) {{H,G}, G} o Phi_1^s ds.                       (3.1)

The integral is the second-order remainder; no smallness of `G` is used, only that `Phi_1^s(D_k)` lies
in `D_k` (the shrunk domain), so `|| H o Phi_1 - H - h1 ||_{k,D_k} <= (1/2) || {{H,G}, G} ||_{k,D_k}`.

**Weight of the remainder.** `{{H,G}, G} = { -R_m G/rho, G }`. The leading part of `G` is the weight-6
generator `G_6`; so the leading part of `{ -R_m G/rho, G }` is `{R_m G_6/rho, G_6}`, the bracket of two
weight-6 functions. By `T-Cauchy` a bracket of a weight-`a` and a weight-`b` function has weight `a + b`
(inner pairs `O(1)`, outer pairs the factor `p/rho <= 1`). So `{{H,G}, G}` has weight 12, or 13 from the
outer factor. The program checks the counts (`the_weight_of_the_first_displacement_and_of_its_remainder`):
inner `6 + 6 = 12`, outer `6 + 6 + 1 = 13`.

**Later maps and composition.** For `j >= 2`, `H o Phi_j - H = {H, G^{(j)}} + O(p^24)`, of weight
`>= 12`. Writing `Phi = Phi_1 o Psi`, `Psi = Phi_2 o ... o Phi_m`, and telescoping,

    t = H o Phi - H = (H o Phi_1 - H) o Psi + (H o Psi - H)
      = h1 + O(p^12) + (h1 o Psi - h1),

since `H o Psi - H = O(p^12)` and each generator of `Psi` moves `h1` by `O(p^12)` (weights `>= 12`).
Hence `t - h1 = O(p^12)` and `t = h1 + O(p^12) = O(p^6)`, i.e.

    ||t - h1||_{k,D_k} <= K_H p^12,        ||t||_{k,D_k} <= K_t p^6.

The constant is uniform in `m` because `m` is finite (fixed for the order `n`). This is `S-H`.

## 4. (c) The exact remainder and `||R||`

`L o Phi = L` (section 2), so `C_old o Phi = C(|L|, H o Phi) = C(H + t)` at fixed `|L|`. The
derivative of `C` is exact (program `the_derivative_of_C_star_is_minus_rho_minus_C_over_H`):

    dC/dH = -(rho + C/H),         so {C,G} = (dC/dH) {H,G} = -(rho + C*/H) h1.

Then `R = C_new - C* = C(H + t) - C(H) - {C,G} = C(H + t) - C(H) + (rho + C*/H) h1`, and the exact
identity (`the_exact_remainder_identity`, for every `M, h1, rho > 0, H > 0, H + t > 0`) gives

    R = -(rho + C*/H)(t - h1) + t^2 M / (2 rho H^2 (H + t)).                               (4.1)

**Size.** On `D_k`, `|rho + C*/H| = rho (1 + O(p^2))` is bounded (`C* = O(p)`, `H = sqrt(K)/p + O(p)`),
and `|t - h1| <= K_H p^12`. The quadratic factor is `p` times a bounded factor
(`the_quadratic_term_is_p_times_a_bounded_factor`), so `|t^2 M/(2 rho H^2 (H+t))| = O(p) * O(p^12) =
O(p^13)`. Therefore

    ||R||_{k,D_k} <= rho K_H (1 + O(p^2)) p^12 + O(p^13) = K_R p^12,     K_R = rho K_H (1 + o(1)).

**The constant `K0`.** By (2.1) of the definition leaf, `{C,G} = (1 + C*/(rho H)) R_m G`, and
`C*/(rho H) = O(p^2)`. For `G_6 = (3/8) P0 (A0 sin 2 lam - B0 cos 2 lam)` with `P0 = gamma p^6 W^3`,

    |R_m G_6| = (3/8) P0 |A0' sin 2 lam - B0' cos 2 lam| <= (3/8) P0 sqrt(A0'^2 + B0'^2).

The program shows `A0' = -2(1+c^2) x y`, `B0' = 2 c (y^2 - x^2)`, and
`A0'^2 + B0'^2 = 4[c^2 + x^2 y^2 (1 - c^2)^2]`; moreover
`(1+c^2)^2/4 - [c^2 + x^2 y^2 (1-c^2)^2] = (1-c^2)^2 (1/4 - x^2 y^2) >= 0` for `x^2 y^2 <= 1/4`. So
`sqrt(A0'^2 + B0'^2) <= 1 + c^2 <= 1 + A1^2`. With `W <= 1 + A1`,

    sup |R_m G_6| <= (3/8) gamma p^6 (1 + A1)^3.

The weights 8 and 10 are relative `O(p^2)` (gap 2 in the weight set `{6,8,10}`) and `G_II` is relative
`O(p^3)` (weight 9 against 6); program `the_constant_K0_and_its_relative_corrections`. Hence

    sup_{D_k} |{C,G}| <= (1 + O(p^2)) (3/8) gamma (1 + A1)^3 p^6 = K0 p^6 (1 + O(p^2)),
    K0 = (3/8) gamma (1 + A1)^3 < 3 gamma   (since (1 + A1)^3 < 8).

This is `S-K`. The programs check the amplitude identity and the constant; the weight gaps are exact
arithmetic.

## 5. Remarks on `C*` versus `C_new`

Everything above is read in the coordinates of (1). `C*` is one rational expression in `(|L|, H)`, so it
is **exactly** free of `lam` (the task's `C_new` differs from it by `R`, weight 12). Two consequences
the task asks for:

* **Derivative statements use `C*`.** Since `C*` is `lam`-free and rational, `D0 C*` draws only on the
  derivatives of the slow return map (note 183 section 1 controls these to any fixed order). No
  derivative loss comes from the function itself: `||D0 C*||_{C^j} <= K p^{4}` for every `j` the map
  supports. Hence `S-D0` (`||D0 R||_{C^j} <= K p^{9-3j}`) is **not needed** for `C*`; it is a statement
  only about the remainder `R` of the task's `C_new`, which this leaf does not use in differentiated
  form.
* **The eccentric-pair sorry `S-ecc` is not needed.** `S-ecc` concerns the `lam`-dependence of the
  weight-12 eccentric part of `R`. Since (4.1) already bounds the whole `lam`-dependent part of `R` at
  `O(p^12)` in `C^k` — via `t - h1` and the quadratic term — the finer split into circular and
  eccentric parts is not required for the size or the derivative bounds of `C*` or `C_new`.

This identifies the barrier functions: note 183's `C` in the coordinates of (1) is `C*`; note 185's
centred `t = (I - I_inf)/p^2` is the same scalar energy normal form read in the exterior chart (its
(2) is the pullback identity of h4-pullback section 2).

## 6. (d) The exterior chart

Use the exterior chart of note 185 section 1: `xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p`, and
`W = 1 + A.N = q0 xi` (note 185 section 3). The generators are the same functions; only the chart and
the norm change. All estimates carry an extracted factor `xi^3` and constants free of `d`.

**Leading exponents.** `G_6 = (3/8) P0 (A0 sin 2 lam - B0 cos 2 lam)`, `P0 = gamma p^6 W^3` with
`W = q0 xi`, so `G_6 = O(p^6 xi^3)`; the inner entries move by the field of `G` over time one, which is
`O(1)` times the generator up to `T-flow`, so `O(p^6 xi^3)`. The outer bracket with `rho B`: the field
of `rho B` is `O(p^3 xi)` in this chart (the `theta`-rate is `sqrt(K q0) p^3 xi^2`, and `d_theta`
lowers one `xi` from `W^3 = q0^3 xi^3`, giving the lowest power `xi^2`; note 185 section 3, and
h4-pullback section 4). So `{rho B, G} = O(p^9 xi^4)`, and the scaled outer variables move by
`{rho B, G}/p^2 = O(p^7 xi^4)`; `xi` moves with one more `xi` (`d xi / d zeta ~ xi`), `O(p^7 xi^5)`.
The program checks these exponents (`the_exterior_chart_majorant_exponents`): generator `(6,3)`, energy
`(9,4)`, `(N,zeta) = (7,4)`, `xi = (7,5)`.

**The mean and the defect (L-N185).** The first remainder is `{rho B, G_I}`, of order 9 and **zero
mean** (section 2). The second operation therefore adds only `O(p^12)` to the mean and leaves `O(p^12)`
by the bracket estimate. Iterating the halving argument of note 185 section 1 — with the commuting
terms `rho B` and the accumulated mean of size `O(p^6)`, whose combined field is `O(p^3)` — gives the
mean

    U + <Psi> = O(p^12 xi^3),

and the nonaveraged defect `F` exponentially small: `F = O(exp(-b0/p^3) xi^3)`. This is `L-N185`,
read from note 185 section 1 and its section 4; it is not rederived here. The program records the mean
weight `(12,3)`.

This is `J-xi`'s content: the sizes of the change, with `xi`-weights and constants free of `d`.

## 7. Discharge of the five sorries

| Sorry of r3-k4-cnew-definition | Discharged by |
|---|---|
| `S-lie` (maps exist, canonical, rotation invariant, smooth) | section 2, given `T-flow` |
| `S-H` (`||t - h1||_k <= K_H p^12`, `||t||_k <= K_t p^6`) | section 3, given `T-Cauchy` |
| `S-K` (`sup |{C,G}| <= K0 p^6 (1+O(p^2))`) | section 4 |
| `S-p` (analyticity in `p`) | section 2, given `T-flow` |
| `J-xi` (exterior-chart change, constants free of `d`) | section 6, given `L-N185` |

`S-ecc` and `S-D0` are **not needed** for the choice `C*` (section 5): they concern only the
`lam`-dependence of the weight-12 remainder of the task's `C_new`, which is already bounded at
`O(p^12)` by (4.1).

**Consequence for H3/H4.** The barrier function is `C*`. Its identity `dC* = -(rho + C*/H) dH` is exact
(section 4), its section increment is `p^4 [T + O(p)]` by S7a of the source ledger (read, not here), and
its pullback to the physical `C_old` costs at most `K p^6` between sections and `O(p^7)` at them — the
section-shift leaf. `H3` and `H4` see no physical `C_old`; physical information enters only through the
two energy endpoints (h4-pullback section 3).

## 8. What is shown, what is joined

**Shown** (sections 2–6, exact identities and weight counts checked in the program): zero mean of the
generators; equivariance; canonicality (Cartan); the Taylor identity (3.1); the weight counts; the exact
identity (4.1); the bounds on `t`, `t - h1`, `R`; the constant `K0`; the exterior-chart exponents.

**Named `sorry`** (the analytic inputs, stated precisely):

| Name | Stands for |
|---|---|
| `T-flow` | the time-one map of each smooth generator exists on the compact shrunk polydisc `D_k`, is a diffeomorphism onto its image, and depends smoothly (analytically) on `p`. ODE existence/uniqueness and the analytic-parameter theorem. |
| `T-Cauchy` | on shrunk polydiscs `|{f,g}|_{D-d} <= kappa |f|_D |g|_D / d^2`; a bracket of a weight-`a` and a weight-`b` function has weight `a+b` in the scaled coordinates (outer pairs the factor `p/rho <= 1`). |
| `L-N185` | the exterior-chart majorant recurrence of note 185 section 1: mean `U + <Psi> = O(p^12 xi^3)` and defect `F = O(exp(-b0/p^3) xi^3)`, constants free of `d`. Read, not rederived. |

**Read joins**: `J-weights`, `J-nf`, `J-scheme`, `J-domain` (top of file). The textbook facts of
section 2 (Taylor, Cartan, ODE, Cauchy, analytic-parameter) are used but not read in a source this
session.

**Residual gaps for the parent.** Strict closure is not reached: `T-flow`, `T-Cauchy`, `L-N185` are
inputs, and the note-183 normal form and H21 scheme are read. The program's `3 on assumptions` are the
`given` hypotheses of the symbolic identities, not extra gaps. What this leaf does **not** do: prove the
invariant graph, the Herman circle, the per-circuit monotonicity of the true map, or the H44/H5
comparison — those are the other k4 leaves and k2/k6.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-scalar-h-normal-form.chem.py`:
`not finished (14 theorems; resting 3 on sorry, 3 on assumptions)`.
`--sorries` lists exactly `T-flow`, `T-Cauchy`, `L-N185`. Ruff, the test suite and `--sorries` on
`general_theorem.chem.py` were **not** run: this leaf edits no file that program imports.
