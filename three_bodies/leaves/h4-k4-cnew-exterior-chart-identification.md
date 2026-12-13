# h4-k4-cnew-exterior-chart-identification

Round-3 escalation leaf, serves core **k4-cnew**. Kind: new-math (identification, weight
bookkeeping, and the **derivation** of the previous pass's one sorry). **Fifth** attack.

Program: [h4-k4-cnew-exterior-chart-identification.chem.py](h4-k4-cnew-exterior-chart-identification.chem.py).
`uv run chemlean` on it prints

    C* is the alignment cosine; the exterior chart is the polar form of chart (1); the
    note-52 step is coordinate-free, so the two notes use one chart; and there is no sorry.

and says "ok (23 theorems; resting 22 on assumptions)". The 22 "on assumptions" are the
`with given(...)` hypotheses of the exact symbolic identities. **`--sorries` lists nothing: the
program has no `sorry`.** The previous pass's single sorry, **J-NF**, is *derived* here given one
read (section 4).

## Verdict

**proved-conditional. Strict closure no** (the remaining conditionality is the note-reads listed
below, not a sorry). The lemma's sentence carries three claims. All three are shown, the third
given the single read `alpha`:

1. **Same rational expression.** `C*` is one rational function of the two scalars `(|L|, H)`, with
   the alignment form `C* = |s| c + (|s|^2 - 1)/(2 rho H)`; the correction is `O(p^3)`, so
   `C* = c + O(p^3) = sigma p + p^2 v + O(p^3)` is note 183 section 2's third row. **Proved**
   (sections 1, 2).
2. **The weights.** `W = q0 xi`, `W^3 = q0^3 xi^3`, `H^2 = K q0/p^2`, `q0 = 1 + O(p^2)`; the leading
   generator carries `P0 = gamma p^6 q0^3 xi^3`. **Proved** (section 6).
3. **"A change of norm, not of object."** This has two halves:
   - **(3a) The outer chart change is exact, and the exterior chart is the polar form of chart (1).**
     The exterior chart writes the outer position and velocity as `(xi, N, zeta)`,
     `N = Y/R`, `zeta = V/p`, `xi = 1/(p^2 R)`; these are exactly the inverse radius and direction
     of the one scaled Cartesian outer position `p^2 Y` of chart (1). The change acts on the outer
     factor only, is canonical, and leaves `h = Y x V` (hence `H`, `L`, `C*`) the same **function**
     of the phase point. **Proved** (section 7; program).
   - **(3b) The two notes' normal-form maps are one map.** This was the previous pass's read, J-NF.
     **It is proved** (section 4), given the single read `alpha` that both notes invoke note 52's
     step: the note-52 averaging step is built from operations on functions on the phase space, so
     it produces **one** map of the phase space; both notes invoke that step; hence "chart (1)" and
     "the exterior chart" are one chart in two outer descriptions.

**What is new in this pass.** The previous pass left **J-NF** as its only sorry and argued the
parent *needs* it. This pass **proves** it given the read `alpha`, by a route that does not use
normal-form uniqueness:

- **The note-52 step is coordinate-free** (section 4, lemma `beta`). Its ingredients — the average
  over the intrinsic inner circle, the primitive `chi = (1/omega) average(s - pi) D o g_s`, the
  time-one flow — are operations on functions on the phase space. So the step gives one map, and
  "the same map in two outer charts" is the only possible reading. The previous pass's objection —
  that uniqueness leaves a circle-commuting `K` that moves `H` — is *not* used: the notes do not
  invoke uniqueness, they invoke **one** construction (note 52's), whose output is fixed.
- **The only difference two distinct maps could show is sized and shown never to apply** (section
  8): the transport formula `C*_183 - C*_185 = -(rho + C*/H) dH + O(dH^2)`. `dH = 0` because there
  is one map.
- The previous pass's other two former sorries (**J-t**, **J-smooth**) stay removed.

Nothing is weakened; no case was dropped; no false step was found; the claim as posed is not
refuted. The residual is a set of **note-reads** (section "Joins made by reading"), the same
background the parent already carries, not a missing mathematical step.

## The claim, precisely

`Phi` is the rotation-equivariant canonical near-identity change of note 183 section 1, carrying
the physical problem to coordinates in which, for any fixed order `n`,

    E = -1/(2 I^2) + rho B - <Psi> + p^12 D + O(p^n),     D free of the inner mean longitude lam,

with every generator rotation invariant, so `L o Phi = L`. Let the **exterior chart** be those
coordinates with the outer radial variable rewritten as `xi = 1/(p^2 R)`, the outer velocity as
`zeta = V/p`, and `N = Y/R` (note 185 section 2, using the exterior chart of note 52 section 1).
Define

    C* := (|L|^2 - 1 - rho^2 H^2) / (2 rho H),        H := |h|,     h = Y x V,     L = s + rho h.

The three readings, kept apart:

- **Chart-local.** In whichever chart H3/H4 use, the barrier is the formula `C*` evaluated in that
  chart's `|L|` and `H`. Its properties (the exact quadratic, the leading value `sigma p`, the
  weights) are properties of the formula and hold verbatim.
- **Outer relabelling.** Fixing one map `Phi`, the same phase point has two outer coordinate
  descriptions; `C*` is the same there (section 7).
- **Literal cross-chart.** Note 183's chart function and note 185's chart function are the same
  function on phase space. This is (3b), proved in section 4.

## 1. `C*` is one rational function of `|L|` and `H` (proved)

`C*` is **defined** by the rational expression `(|L|^2 - 1 - rho^2 H^2)/(2 rho H)`. Both `|L|` and
`H = |h|` are functions of the phase point: `s = q x u`, `h = Y x V`, `L = s + rho h`. So within
one chart `C*` is a function of the two scalars `|L|`, `H` alone, and the program checks the two
exact consequences that carry sizes:

    2 rho H C* = |L|^2 - 1 - rho^2 H^2,                                                    (1.1)
    2 rho H C* = -1 - 2 rho^2 kappa h0/p - rho^2 h0^2   (|L| = rho kappa/p, H = kappa/p + h0).  (1.2)

At `h0 = -p/(rho^2 kappa)`, `2 rho H C* = 1 - p^2/(rho^2 kappa^2)` and `C* = p/(2 rho kappa) =
sigma p` **exactly**, with `sigma = 1/(2 rho kappa) = nu sqrt(K)/(2 gamma)` (note 183 section 2);
the contrast value at `h0 = 0` is `-p/(2 rho kappa)`, fixing the sign. So `C* = sigma p + p^2 v` is
met at an `h0` of order `p`, confirming `H = kappa/p + O(p)`.

## 2. The alignment form of `C*` (proved)

`|L|^2 = |s|^2 + rho^2 H^2 + 2 rho s.h`. Substituting into the numerator,

    C* = (|s|^2 - 1 + 2 rho s.h)/(2 rho H) = (|s|^2 - 1)/(2 rho H) + (s.h)/H,               (2.1)

and with `c = k.m = s.h/(|s| H)`,

    C* = |s| c + (|s|^2 - 1)/(2 rho H).                                                      (2.2)

Both exact (program). Since `|s| = I sqrt(1 - |b|^2) = 1 + O(p^2)` and `H = kappa/p + h0`, the
correction is

    (|s|^2 - 1)/(2 rho H) = a p^3 / (2 rho (kappa + p h0)) = O(p^3)     (|s|^2 - 1 = a p^2),   (2.3)

exactly. So `C* = c + O(p^3) = sigma p + p^2 v + O(p^3)`, note 183 section 2's
`c = sigma p + p^2 v + O(p^3)`: **the barrier is the alignment cosine**, with a correction one
power of `p` below the `p^2 v` term. This is the sharp form of "the chart changes the norm and not
the object": the object is the alignment; the norm is the `xi`-weight it is measured with.

## 3. `H` is recovered from `C*` by one square root (proved)

The relation (1.1) is a quadratic in `H`:

    rho^2 H^2 + 2 rho C* H - M = 0,      M = |L|^2 - 1.                                      (3.1)

Its positive root is

    H = (S - C*)/rho,      S = sqrt(C*^2 + M) > 0.                                            (3.2)

The program checks `rho^2 H^2 + 2 rho H C* - M = 0` for `H = (S - C*)/rho` under the one
hypothesis `S^2 = C*^2 + M`, for every `C*, M, rho > 0`. So at fixed `|L|` the chart scalars `C*`
and `H` determine each other: **`H` is a function of `C*`**. With `C* = sigma p + p^2 v` (note 183
section 2, the definition of `v`),

    H = H(v; p) = ( sqrt((sigma p + p^2 v)^2 + M) - (sigma p + p^2 v) ) / rho,                (3.3)

with `M`, `rho`, `p`, `sigma` fixed on the band (program). So the chart spin magnitude is not an
independent slow coordinate; it is the square-root function (3.3) of the barrier coordinate `v`.

## 4. The identification is a theorem (the previous pass's sorry J-NF is derived)

**The question.** Chart (1) is defined in note 183 section 1 by "a rotation equivariant canonical
change ... after which `E = ...`", built with "the periodic primitive of note 52". Note 185
section 2 says "Use the exterior chart of note 52 with `xi = 1/(p^2 R)` ..." and builds its normal
form with "two initial operations of note 52" and "the halving argument". Are these two charts the
**same map** `Phi` of the physical problem? The previous pass answered "read, not derived", on the
ground that normal-form *uniqueness* only pins `Phi` up to a circle-commuting `K`. This section
proves the answer is **yes**, by a route that never invokes uniqueness.

### 4.1 Lemma `beta`: the note-52 step is coordinate-free

Let `M` be the phase space, `Omega` its symplectic form, `E_0 = -1/(2 I^2)` the inner Kepler
energy, and let `g_s` be the flow of `X_{E_0}/omega`, `omega = I^{-3}`, a `2 pi`-periodic circle
action. Given a perturbation `D` (a function on `M`), the note-52 section-2 step is

    A(D)    = (1/(2 pi)) int_0^{2 pi} D o g_s  ds,
    chi(D)  = (1/omega) (1/(2 pi)) int_0^{2 pi} (s - pi) D o g_s  ds,   {chi(D), E_0} = D - A(D),
    Phi(D)  = exp(X_{chi(D)})    (time-one flow).

*All three are defined from `X_{E_0}` and `omega` (functions on `M`), the integral over the
circle, the Poisson bracket `{.,.}` (fixed by `Omega`), and the Hamiltonian flow `exp(X_.)`.
None of these refers to a chart.* Hence `Phi(D)` is a well-defined map of `M`, and writing the
same formulas in any chart gives the same map. That is `beta`.

**Verification by equivariance.** Let `g` be the outer chart change (chart-(1) outer coordinates
`(p^2 Y, V/p)` mapped to the exterior `(xi, N, zeta)`), a canonical diffeomorphism of `M` acting on
the outer factor only. The inner action `I`, `omega`, `E_0` are inner variables, so `g` fixes them;
`g` is outer-only and `g_s` inner-only, so `g o g_s = g_s o g`. Therefore, for every function `D`,

    A(D o g) = A(D) o g,        chi(D o g) = chi(D) o g,

because `omega` and the flow parameter `s` are `g`-invariant; and, `g` being canonical,
`X_{chi(D o g)}` is the pullback `g^* X_{chi(D)}` of `X_{chi(D)}`, so

    exp(X_{chi(D o g)}) = g^{-1} o exp(X_{chi(D)}) o g,   i.e.   Phi(D o g) = g^{-1} o Phi(D) o g.

The later steps use `D_j = D_j(D)`, again a function on `M`, with the same step, so the composite
`Phi = Phi_m o ... o Phi_1` obeys `Phi(D o g) = g^{-1} o Phi(D) o g`. So the exterior chart's
`Phi` and chart (1)'s `Phi` are `g`-conjugate, which is exactly "one and the same map written in
two coordinate systems". `QED (beta)`

### 4.2 Reading `alpha`: both notes invoke this one step

Note 183 section 1: "use the periodic primitive of note 52 to remove the oscillatory part of each
power starting at six"; note 183 section 2 (and the definition leaf) fixes
`G_I = S(p^6 Psi_6 + p^8 Psi_8 + p^10 Psi_10)`, `G_II = -S{rho B, G_I}`, then higher steps. Note
185 section 2: "two initial operations of note 52" (= `G_I`, `G_II`) and "the halving argument" (=
note 52 section 3's iteration, which "replaces `Z` by `Z + A D`" using the section-2 `P = P_1`, the
same step). Both notes use the *first application* of note 52 (`H_0 = H_i`, `F = rho B`), not the
second outer average of note 52 section 6. So both invoke the step of `beta`, at the fixed order
`n` that H3/H4 use. Call this read `alpha`. It is a reading of the notes' own text (they name note
52); it is not a mathematical assumption.

**The step sequence is the same in both.** Note 183's loose phrase "each power starting at six" is
fixed by note 183 section 2 and the definition leaf to the sequence `G_I` (weights `6, 8, 10`, one
step), `G_II` (weights `9, 11`, one step), then one step per order `>= 12`. Note 185's "two initial
operations + halving" is exactly that sequence (the halving of note 52 section 3 groups the
per-order steps for the domain bookkeeping only, and composes the same generators in the same
order). Composition is order-fixed, so the two descriptions build the same composite `Phi`. This is
the one place where a *grouping* rather than the outer chart could in principle matter; it does
not, because H3/H4 use the definition leaf's chart, which is this sequence.

### 4.3 Conclusion

By `beta` the step gives one map `Phi`; by `alpha` both notes use that step; therefore chart (1)
and the exterior chart are `Phi` in two outer descriptions. Hence `C*` is literally one function,
and by section 7 the formula is the same in either description. **J-NF is proved.** The previous
pass's residual — "the notes do not prove their two averaging schemes coincide" — is answered:
they need not, because each invokes **one** well-defined scheme, note 52's, and `beta` shows a
scheme of this kind gives one map whatever the outer chart, with **no** appeal to uniqueness.

*Why uniqueness is not needed.* The previous pass's objection was that the normal form is unique
only up to a canonical `K` commuting with the circle action, and such a `K` moves `H`. That is true
of a normal form *chosen from a set*, but the notes do not choose from a set: they run one
construction, whose output is fixed. `beta` says that output does not depend on the outer chart.
So the freedom the previous pass invoked is absent.

### 4.4 What remains a read, and why it brings back no sorry

`alpha` is a read (the notes' explicit invocation of note 52). It is not an unproven mathematical
step: it is the notes' own definition of their chart. The lemma's mathematical content — the
formula, the weights, the single-chart identity — is proved; the residual is the reading that both
notes name note 52, which their text does. No `sorry` stands for a step of the argument.

## 5. `H` through the centred action `t` (proved, given the parent's graph)

Note 184 section 3 lists the section coordinates `(lam, t', z)` with `z = (u1, u2, phi, v)`, and
constructs the **invariant graph** `z_*(t') = (u1(t'), u2(t'), phi(t'), v(t'))` as the implicit
zero of the divided return rows. It also says "`H` is obtained from `C` with derivative `dC/dH`
bounded away from zero" — that is, `H` is a function of `C*` on the section, the content of
section 3. With `v = v_*(t')` on the graph and (3.3), the chart spin is

    H = H(v_*(t'); p) =: H(t'),      H = kappa/p + h0(t', p),   h0 = O(p)   (definition leaf 3).  (5.1)

**The centred action.** Note 185 section 1 uses `t = (I - I_inf)/p^2` with `I_inf = (-2E)^(-1/2)`;
note 184 section 3 uses `t' = (I - 1)/p^2`. Then `t - t' = -(I_inf - 1)/p^2`, a **constant** of the
motion because `E` (hence `I_inf`) is conserved (program, exact). So the graph can be relabelled by
the constant shift `t' = t + (I_inf - 1)/p^2`, and "`H` is a function of the centred action `t` on
the graph" is the same statement as (5.1) for `t'`.

**Off the graph.** `H` is *not* a function of `t` alone off `z_*`. The outer conic identity (note 95
section 1) is `H^2 = -K^2 (1 - |A|^2)/(2 B)` with `B` the outer Kepler energy, and note 185 (2),
`D(t) = -rho B_physical/p^2 + O(p^4 xi^3)`, makes `B_physical = B_physical(t)`. Hence
`H = H(t, |A|)` off the graph. The task's "`H` through the centred action `t`" is exact **on the
graph**, which is the object H4 traverses, and needs the outer eccentricity `|A|` off it.

**What this uses.** Equation (5.1) is a corollary of (3.3) and the graph `z_*(t')`. The graph is
**H41** itself (the parent r3-k4-cnew-h4-pullback already depends on it as J-conj); this leaf does
not re-prove it, and lists it as a read (below).

## 6. The weights (proved)

Note 183 section 2 writes `W = 1 + A.N` and `R = Q/W`, with `Q = H^2/K`. The exterior chart sets
`xi = 1/(p^2 R)` and `q0 = p^2 H^2/K = p^2 Q`. Then exactly (program)

    W = Q/R = Q p^2 xi = q0 xi,          W^3 = q0^3 xi^3,     H^2 = K W R = K q0/p^2,           (6.1)

and with `H = kappa/p + h0`, `h0 = O(p)`,

    q0 = 1 + (2 kappa h0 p + h0^2 p^2)/K = 1 + O(p^2).                                         (6.2)

The leading generator of note 183 section 2, `G_6 = (3/8) P0 (A0 sin 2 lam - B0 cos 2 lam)`,
`P0 = gamma p^6 W^3`, therefore carries `P0 = gamma p^6 q0^3 xi^3 = gamma p^6 xi^3 (1 + O(p^2))`,
i.e. weight `p^6 xi^3` (program). This is the identity note 185 section 3 states (`W = q0 xi`). The
outer energy in the exterior chart is `B = p^2 (|zeta|^2/2 - K xi)` (program).

## 7. A change of norm, not of object (the conclusion)

### 7.1 The exterior chart is the polar form of chart (1), and the functions agree

The exterior chart writes the outer position and velocity as `(xi, N, zeta)`,
`N = Y/R`, `zeta = V/p`, `xi = 1/(p^2 R)`. With `Yt := p^2 Y` the scaled outer position of chart
(1) (note 183 section 1: "in outer coordinates `p^2 Y, V/p`"), the program checks, for every
`R > 0`, `p > 0`, `|N| = 1`,

    Yt = N/xi,        |Yt| = 1/xi,                                                            (7.1)

i.e. the exterior chart is *exactly* the polar form (inverse radius and direction) of the one
scaled Cartesian outer position. The change acts on the **outer** factor only: the inner variable,
the inner Kepler circle, its frequency and the primitive `S` are untouched. It is canonical, so it
preserves the outer phase point. Componentwise (`Y = R N`, `V = p zeta`),

    |Y x V|^2 = R^2 p^2 |N x zeta|^2,                                                        (7.2)

exactly (program). Hence `h = Y x V` is the **same function** of the outer phase point in either
description, and so are `H = |h|`, `L = s + rho h` and `C*`; and `C*`, a function of `H` alone with
`|L|`, `rho` fixed, takes the same value from either description (program, section F).

### 7.2 Why the conclusion holds, and why it is also not even needed

Note 183's estimates are **unweighted**: `||f||_{k,D} <= K p^s` (definition leaf section 3). Note
185's carry `xi^3` (note 185 section 2; the sibling leaf
[h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md) proves them): inner
entries `O(p^6 xi^3)`, `N` and `zeta` `O(p^7 xi^4)`, `xi` `O(p^7 xi^5)`, `U = -<Psi> + O(p^12
xi^3)`, `F = O(exp(-b0/p^3) xi^3)`. By section 4 the two notes use one map, so sections 1, 7.1 and
2 make `C*` **one function**: the same rational expression in `(|L|, H)`, read in the same chart,
with the outer variables optionally relabelled. The only difference between the two readings is the
**norm** in which the estimates around it are stated — unweighted in note 183, `xi`-weighted in
note 185. Hence H4 reads `C*` in the `xi`-weighted chart **with no comparison error**: nothing is
compared, because there are not two functions.

**Scope (why J-smooth stays gone).** The identification is an identity of functions **at fixed
`p`**; smoothness in `p` is a property of the normal-form chart (the definition leaf's `S-p`),
needed by the row estimates, not by the identification. Nothing here uses it.

**The pullback itself introduces no separate comparison in `C*`.** Even setting `alpha` aside, the
parent (r3-k4-cnew-h4-pullback section 1: "All are statements about the image orbit `z(t) =
Phi^{-1}(x(t))`") runs H3/H4 in **one** chart `Phi` and reads `C*` inside it; its pullback uses the
energy identity, not `C*`. So the pullback adds no comparison error of its own. Reading (3b) is what
licenses carrying the note-183 normal-form rows and `C*` into the note-185 exterior chart (the chart
H4 uses for the `xi`-weights); section 4 supplies that, given `alpha`.

## 8. The only difference two distinct maps could show, and why it never applies

If two *different* normal-form maps `Phi_183`, `Phi_185 = Phi_183 o K` (so `H` differs by `dH`)
were in play, the two `C*` would differ: by the chart relation,

    C*_{Phi_183}(z) - C*_{Phi_185}(z) = -(rho + C*/H) dH + O(dH^2),   dH := H(K z) - H(z),     (8.1)

program, with transport coefficient `-(rho + C*/H) = -rho(1 + O(p^2))` bounded. So *if* the two
notes used distinct maps, the "no comparison error" claim would be false by the amount (8.1). This
is the exact boundary of the obstruction, and it is vacuous here: section 4 shows the notes use one
map, so `dH = 0` and (8.1) vanishes. The previous pass read this formula as evidence that the
identification is a genuine assumption; it is instead the precise measure of what would have to be
wrong, and it is not wrong.

## Sources, with read status

- [Note 183](../notes/183-b-polar-torque.md) sections 1, 2. **Read.** The normal form (1) and its
  construction ("the periodic primitive of note 52"); the frame, `W = 1 + A.N`, `R = Q/W`,
  `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`, `v = (C - sigma p)/p^2`, `c = sigma p + p^2 v + O(p^3)`,
  `sigma = nu sqrt(K)/(2 gamma)`, `P0 = gamma p^6 W^3`, `H = sqrt(K)/p + O(1)`, rotation
  invariance.
- [Note 185](../notes/185-b-shrinking-band.md) sections 1, 2, 3, 5, 6. **Read.** `xi = 1/(p^2 R)`,
  `N = Y/R`, `zeta = V/p`, `q0 = p^2 H^2/K`, `W = 1 + A.N = q0 xi`, `B = p^2(|zeta|^2/2 - K xi)`,
  `t = (I - I_inf)/p^2`, the `xi`-weights (1), (2); section 2's "two initial operations of note 52"
  and "the halving argument"; section 3's uniform rows; section 5's continuation of note 184;
  section 6 (H65).
- [Note 184](../notes/184-b-polar-band.md) sections 1, 3. **Read.** "Use the change of note 183";
  the section coordinates `(lam, t', z)`; the invariant graph `z_*(t')`; "`H` is obtained from `C`
  with derivative `dC/dH` bounded away from zero".
- [Note 52](../notes/52-b-averaging.md) sections 1, 2, 3. **Read.** The two outer charts (option 1:
  `t = S/R`, `e = Y/R`; option 2: `Y = S xi`); the averaging primitive `A D = average D o g_s`,
  `chi = (1/omega) average (s - pi) D o g_s` (section 2); the halving `P = P_1`, `Z -> Z + A D`
  (section 3); "in the first application `H_0 = H_i` and `F = f B`", "the field of `f B` has size
  `O(eps^3)`". Not its conclusions — only its statement of what the construction is.
- [Note 95](../notes/95-b-forced-pair.md) section 1. **Read.** `s = q x u`, `h = Y x V`,
  `L = s + rho h`, `B = |V|^2/2 - K/R`, `1/R = K(1 + A.N)/|h|^2`, `B = K^2(|A|^2 - 1)/(2|h|^2)`.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md). **Read.** `G_6 = (3/8) P0 (...)`,
  `P0 = gamma p^6 W^3 (1 + O(p^2))`, `C*` as "the formula `C` in the coordinates of (1)", the
  unweighted norm.
- [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) sections 1, 2, 4, 7. **Read.** Route B, the
  energy identity, section 7 item 3 (the obligation this leaf discharges).
- [CORE-H-k4-cnew](CORE-H-k4-cnew.md) section 4 and [H-ROUND3.md](H-ROUND3.md) k4 section. **Read.**
  The operation's record that "the one genuine join is J-NF".
- No outside paper. No float run.

## Joins made by reading (no program checks them)

- **`alpha`** (section 4.2): both notes invoke the note-52 section-2 step. Read from note 183
  section 1 ("the periodic primitive of note 52"), note 184 section 1 ("use the change of note
  183"), note 185 section 2 ("two initial operations of note 52"), note 185 section 3 (it
  re-states note 183 (2) in its chart). **This is a read of the notes' own text, not a sorry:** it
  is their definition of the chart, and `beta` then makes the map one. There is no `sorry`.
- **G-graph**: the invariant graph `z_*(t')` of note 184 section 3 exists with bounded derivatives
  on the band. Read. This is the parent's own H41 object, not a new assumption; the leaf uses it
  only for the `t`-dependence clause (section 5).
- The outer conic relation `R = Q/W`, `Q = H^2/K`, `W = 1 + A.N`, and `H^2 = -K^2(1 - |A|^2)/(2 B)`
  (note 183 section 2; note 95 section 1), with the standard Kepler facts behind them. Read.
- The generator formula `P0 = gamma p^6 W^3` (note 183 section 2; r3-k4-cnew-definition). Read.
- The chart brackets of note 52 section 1, used to fix which chart of notes 183/185 this is. Read.
- `S-p` (analyticity in `p`): **not used** by the identification (section 7.2); it remains a named
  input of the definition leaf and of the row estimates.

## Checks

```
uv run chemlean three_bodies/leaves/h4-k4-cnew-exterior-chart-identification.chem.py
  -> C* is the alignment cosine; the exterior chart is the polar form of chart (1); the
     note-52 step is coordinate-free, so the two notes use one chart; and there is no sorry.
     ok (23 theorems; resting 22 on assumptions)   [exit 0]

uv run chemlean --sorries <same file>
  -> the same, listing nothing: the program has no sorry.

uv run ruff check <same file>          -> All checks passed!
uv run ruff format --check <same file> -> 1 file already formatted
```

`--sorries` on `general_theorem.chem.py` was **not run**: this leaf edits no file that program
imports, and full-repo checks belong to the final judge. The test suite was not run, as instructed.
No commit was made.
