# h4-k4-cnew-exterior-chart-identification

Round-3 escalation leaf, serves core **k4-cnew**. Kind: new-math (identification, weight
bookkeeping, and the previous pass's J-NF). **Fifth** attack; **second repair round**.

Program: [h4-k4-cnew-exterior-chart-identification.chem.py](h4-k4-cnew-exterior-chart-identification.chem.py).
`uv run chemlean` on it prints

    C* is the alignment cosine; the exterior chart is the polar form of chart (1); the
    note-52 step is coordinate-free; the construction-coincidence is open.

and says "ok (21 theorems; resting 21 on assumptions)". The "on assumptions" are the
`with given(...)` hypotheses of the exact symbolic identities. **`--sorries` lists nothing: the
program has no `sorry`.** The program does not, however, prove the leaf's central identification:
the previous pass's sorry **J-NF** is **not** derived (section 4). Absence of a `sorry` is not a
proof here, because no `sorry` was ever placed on the unproved step; it is a gap.

## Verdict

**Reduced: a gap, not proved-conditional. Strict closure no.** The lemma's sentence carries three
claims. The first two are proved and so is half of the third, (3a); the load-bearing half, (3b), is
not:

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
   - **(3b) The two notes' normal-form maps are one map.** **NOT proved: this is the gap.** The
     previous pass labelled this "proved given the read `alpha`" and called `alpha` a reading of
     the notes. That label was too strong. `alpha` is a substantive mathematical assertion: that
     note 183's and note 185's constructions compose **the same generators in the same order**. The
     notes do not state it, and on their text it is doubtful: note 183 section 1 removes "the
     oscillatory part of each power starting at six" (the oscillatory parts of the fixed powers of
     the original potential), whereas note 185 section 2 runs "two initial operations of note 52"
     and then the halving, whose generator at each stage is the primitive of the **current full
     remainder**, accumulated mean included. These sequences differ at
     subleading orders, so the two composite maps need not coincide. Section 4 proves only that a
     **single** averaging step is chart-free (lemma `beta`); that does not make the two composites
     one map. So J-NF stands open.

**What is new in this repair pass.** The previous pass overstated its result as proved-conditional
and claimed J-NF was derived. This pass keeps every proved part, states the gap at (3b) plainly,
removes the two vacuous program theorems that had inflated what "0 sorry" appears to show (see
"What the program does and does not check"), and corrects the source attributions. Nothing is
weakened; no case was dropped; the claim as posed is not refuted. The leaf is parked as **reduced**
to the open construction-coincidence `alpha` (the previous J-NF), which the parent already carries
as an open obligation.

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
  function on phase space. This is (3b): **open.** It would follow if the two notes' constructions
  were the same composite map, which is not shown (section 4).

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

## 4. The identification is NOT established (the previous pass's sorry J-NF stays open)

**The question.** Chart (1) is defined in note 183 section 1 by "a rotation equivariant canonical
change ... after which `E = ...`", built with "the periodic primitive of note 52". Note 185
section 2 says "Use the exterior chart of note 52 with `xi = 1/(p^2 R)` ..." and builds its normal
form with "two initial operations of note 52" and "the halving argument". Are these two charts the
**same map** `Phi` of the physical problem? This section shows what a single averaging step does
and does not give, and concludes that the answer is **not established**.

### 4.1 Lemma `beta`: one averaging step is chart-free (proved in prose)

Let `M` be the phase space, `Omega` its symplectic form, `E_0 = -1/(2 I^2)` the inner Kepler
energy, and let `g_s` be the flow of `X_{E_0}/omega`, `omega = I^{-3}`, a `2 pi`-periodic circle
action. Given a perturbation `D` (a function on `M`), the note-52 section-2 step is

    A(D)    = (1/(2 pi)) int_0^{2 pi} D o g_s  ds,
    chi(D)  = (1/omega) (1/(2 pi)) int_0^{2 pi} (s - pi) D o g_s  ds,   {chi(D), E_0} = D - A(D),
    Phi(D)  = exp(X_{chi(D)})    (time-one flow).

*All three are defined from `X_{E_0}` and `omega` (functions on `M`), the integral over the
circle, the Poisson bracket `{.,.}` (fixed by `Omega`), and the Hamiltonian flow `exp(X_.)`.
None of these refers to a chart.* Hence `Phi(D)` is a well-defined map of `M`, and writing the
same formulas in any chart gives the same map. That is `beta`. It is argued in prose, not
machine-checked (see "What the program does and does not check").

**Verification by equivariance.** Let `g` be the outer chart change (chart-(1) outer coordinates
`(p^2 Y, V/p)` mapped to the exterior `(xi, N, zeta)`), a canonical diffeomorphism of `M` acting on
the outer factor only. The inner action `I`, `omega`, `E_0` are inner variables, so `g` fixes them;
`g` is outer-only and `g_s` inner-only, so `g o g_s = g_s o g`. Therefore, for every function `D`,

    A(D o g) = A(D) o g,        chi(D o g) = chi(D) o g,

because `omega` and the flow parameter `s` are `g`-invariant; and, `g` being canonical,
`X_{chi(D o g)}` is the pullback `g^* X_{chi(D)}` of `X_{chi(D)}`, so

    exp(X_{chi(D o g)}) = g^{-1} o exp(X_{chi(D)}) o g,   i.e.   Phi(D o g) = g^{-1} o Phi(D) o g.

So a **single** step applied to `D` and to `D o g` gives the same map, `g`-conjugated. This is
exactly what `beta` says. `QED (beta)`

### 4.2 Why `beta` does not give (3b)

`beta` bounds what happens to **one** step, applied to the **same** perturbation `D`, in two outer
descriptions. It says nothing about **two different constructions** that use different perturbations
in different orders. The leaf's identification needs the latter: that note 183's composite and note
185's composite are the same map. The previous pass answered this by a "read `alpha`" that "both
notes invoke the note-52 step" and a claim (previous 4.2) that they "compose the same generators in
the same order". That claim is where the gap lies.

- **Note 183 section 1** says: "use the periodic primitive of note 52 to remove the oscillatory
  part of each power starting at six. A bracket with `rho B` adds three powers ... Use finitely
  many time-one maps on successively smaller domains." Its later generators are built from the
  oscillatory parts of the **fixed powers** of the original potential (the expansion
  `p^6 Psi_6 + p^8 Psi_8 + p^10 Psi_10 + ...`); they do not depend on an accumulated mean.
- **Note 185 section 2** says: "Spend fixed domain losses on **two initial operations** of note 52.
  The first remainder is the bracket of `rho B` with the first generator, of order nine, plus
  `O(p^12)`. ... Now apply the **halving argument** with commuting terms `rho B` and the accumulated
  mean of size `O(p^6)`." The halving (note 52 section 3) "replaces `Z` by `Z + A D`" at each stage,
  where `D` is the **current full remainder** (accumulated mean `Z` included), not a fixed
  per-power generator.

These are different sequences. An exponential-averaging scheme whose generator at step `j` is the
primitive of the **current** remainder `D_j` produces a different composite from one that sums the
fixed per-power primitives up front, and the difference is at **subleading order** (the `Z + A D`
recursion feeds the accumulated mean back into later generators). So the two composites need not
coincide, and their difference is not shown to be absent. `beta` cannot rule it out: `beta` is a
statement about one step with the same `D`, while the two notes use different `D_j` at different
stages. Note also that both constructions are merely **finitely many** maps for a **fixed** `n`; the
composites depend on `n`, and nothing in either note pins the intermediate maps to agree.

One further point the previous pass leaned on: the two notes' texts are distinct. Note 183 names the
"primitive of note 52" but describes a per-power removal; note 185 names "two initial operations"
plus "the halving". Whether these describe the same composite is a property of the notes' schemes,
not of note 52's single step. The notes do not assert the coincidence; the leaf may not supply it by
reading.

### 4.3 What the fallback is, and why it is not a proof

The task's fallback (previous 4.2 / 7.2: "H3/H4 use the definition leaf's chart", "the parent runs
H3/H4 in one chart") is itself only a reading of the notes, and a statement **about the parent**.
`r3-k4-cnew-h4-pullback` section 1 does say the statements are about the image orbit
`z(t) = Phi^{-1}(x(t))` in **one** chart `Phi`, and that chart is the definition leaf's. But (i)
that is a property of the parent's formulation, not a proof that note 183's and note 185's
constructions coincide; and (ii) if H4's `xi`-weighted estimates are stated in the **exterior**
chart, carrying the note-183 rows and `C*` into it still needs the map comparison. The fallback
therefore relocates the obligation; it does not discharge it.

### 4.4 Conclusion

`beta` is a correct statement about one step. It does not prove (3b). The construction-coincidence
`alpha` — that note 183's per-weight construction and note 185's two-operations-plus-halving
construction give the same map — is a substantive open claim, not a reading and not a definition.
**J-NF is not derived.** The leaf is reduced to `alpha`. There is no `sorry` in the program because
the unproved step was never placed on a `sorry`; that absence is not a proof. The honest status is
**gap / reduced**, and strict closure is NO.

## 5. `H` through the centred action `t` (conditional on the parent's H41 graph)

**This section is not a result of this leaf.** Its conclusion — that `H` is a function of the
centred action `t` on the section — holds only on the invariant graph `z_*(t')`, which is the
parent's open H41 object (the parent `r3-k4-cnew-h4-pullback` already depends on it as J-conj).
The note-184 section-3 graph is read, not re-proved here; the section records how the leaf's
formula (3.3) would restrict to it, and why that is the object H4 traverses.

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

The leading generator (formula from r3-k4-cnew-definition section 2; note 183 does not state it),
`G_6 = (3/8) P0 (A0 sin 2 lam - B0 cos 2 lam)`, `P0 = gamma p^6 W^3`, therefore carries
`P0 = gamma p^6 q0^3 xi^3 = gamma p^6 xi^3 (1 + O(p^2))`, i.e. weight `p^6 xi^3` (program). This is
the identity note 185 section 3 states (`W = q0 xi`). The outer energy in the exterior chart is
`B = p^2 (|zeta|^2/2 - K xi)` (program).

## 7. A change of norm, not of object (conditional on 3b)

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

### 7.2 What a change of norm would require, and why it is not established

Note 183's estimates are **unweighted**: `||f||_{k,D} <= K p^s` (definition leaf section 3). Note
185's carry `xi^3` (note 185 section 2; the sibling leaf
[h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md) proves them): inner
entries `O(p^6 xi^3)`, `N` and `zeta` `O(p^7 xi^4)`, `xi` `O(p^7 xi^5)`, `U = -<Psi> + O(p^12
xi^3)`, `F = O(exp(-b0/p^3) xi^3)`. **If** the two notes use one map, then sections 1 and 7.1 make
`C*` **one function**: the same rational expression in `(|L|, H)`, read in the same chart, with the
outer variables optionally relabelled, and the only difference between the two readings is the
**norm** in which the estimates around it are stated. That is the sense in which the passage would
be "a change of norm, not of object". But the "if" is exactly (3b), which is open (section 4). The
leaf does not establish that H4 reads `C*` in the `xi`-weighted chart with **no** comparison error;
it establishes the conditional statement. The comparison error that would be incurred if the two
notes used distinct maps is (8.1) below, and it is not shown to vanish.

**Scope of J-smooth.** The identification, when it holds, is an identity of functions **at fixed
`p`**; smoothness in `p` is a property of the normal-form chart (the definition leaf's `S-p`),
needed by the row estimates, not by the identification. This observation stands independently of
(3b) and is why J-smooth stays removed as a `sorry`.

**The pullback itself introduces no separate comparison in `C*`.** Setting the identification
aside, the parent (`r3-k4-cnew-h4-pullback` section 1: "All are statements about the image orbit
`z(t) = Phi^{-1}(x(t))`") runs H3/H4 in **one** chart `Phi` and reads `C*` inside it; its pullback
uses the energy identity, not `C*`. So the pullback adds no comparison error of its own. Carrying
the note-183 normal-form rows and `C*` into the note-185 exterior chart (the chart H4 uses for the
`xi`-weights) is exactly what (3b) would license, and section 4 does **not** supply it. That
transfer is the open obligation this leaf reduces to.

## 8. The difference two distinct maps would show, and why it is not shown to vanish

If two *different* normal-form maps `Phi_183`, `Phi_185 = Phi_183 o K` (so `H` differs by `dH`)
were in play, the two `C*` would differ: by the chart relation,

    C*_{Phi_183}(z) - C*_{Phi_185}(z) = -(rho + C*/H) dH + O(dH^2),   dH := H(K z) - H(z),     (8.1)

program, with transport coefficient `-(rho + C*/H) = -rho(1 + O(p^2))` bounded. So *if* the two
notes used distinct maps, carrying `C*` across would be false by the amount (8.1). This is the
exact boundary of the obstruction. The previous pass read this formula as evidence that the
identification was a genuine assumption, then claimed `dH = 0` because "the notes use one map".
The second step was the gap: `dH = 0` is precisely what (3b) must prove, and section 4 does not
prove it. So (8.1) is not vacuous here; it is the sized residual that a later proof of `alpha`
must make vanish, and the leaf cannot make it vanish.

## Sources, with read status

- [Note 183](../notes/183-b-polar-torque.md) sections 1, 2. **Read.** The normal form (1) and its
  construction ("the periodic primitive of note 52", "remove the oscillatory part of each power
  starting at six"); the frame, `W = 1 + A.N`, `R = Q/W`,
  `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`, `v = (C - sigma p)/p^2`, `c = sigma p + p^2 v + O(p^3)`,
  `sigma = nu sqrt(K)/(2 gamma)`, `H = sqrt(K)/p + O(1)`, rotation invariance. Note 183 does **not**
  state `P0`; that formula is from r3-k4-cnew-definition (below).
- [Note 185](../notes/185-b-shrinking-band.md) sections 1, 2, 3, 5, 6. **Read.** `xi = 1/(p^2 R)`,
  `N = Y/R`, `zeta = V/p`, `q0 = p^2 H^2/K`, `W = 1 + A.N = q0 xi`, `B = p^2(|zeta|^2/2 - K xi)`,
  `t = (I - I_inf)/p^2`, the `xi`-weights (1), (2); section 2's "two initial operations of note 52"
  and "the halving argument"; section 3's uniform rows; section 5's continuation of note 184;
  section 6 (H65).
- [Note 184](../notes/184-b-polar-band.md) sections 1, 3. **Read.** "Use the change of note 183";
  the section coordinates `(lam, t', z)`; the invariant graph `z_*(t')`; "`H` is obtained from `C`
  with derivative `dC/dH` bounded away from zero".
- [Note 52](../notes/52-b-averaging.md) sections 1, 2, 3, 6. **Read.** The two outer charts
  (option 1: `t = S/R`, `e = Y/R`; option 2: `Y = S xi`); the averaging primitive
  `A D = average D o g_s`, `chi = (1/omega) average (s - pi) D o g_s` (section 2); the halving
  `P = P_1`, `Z -> Z + A D` (section 3); "in the first application `H_0 = H_i` and `F = f B`",
  "the field of `f B` has size `O(eps^3)`"; **section 6's second outer average** (`H_0 = f J/eps`,
  `F = 0`), read to confirm the discrimination in section 4.2 that both notes use the **first**
  application, not this second outer average. Not note 52's conclusions — only its statement of
  what the construction is.
- [Note 95](../notes/95-b-forced-pair.md) section 1. **Read.** `s = q x u`, `h = Y x V`,
  `L = s + rho h`, `B = |V|^2/2 - K/R`, `1/R = K(1 + A.N)/|h|^2`, `B = K^2(|A|^2 - 1)/(2|h|^2)`.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md). **Read.** `G_6 = (3/8) P0 (...)`,
  `P0 = gamma p^6 W^3 (1 + O(p^2))` (this is the source of `P0`; note 183 does not state it),
  `C*` as "the formula `C` in the coordinates of (1)", the unweighted norm.
- [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) sections 1, 2, 4, 7. **Read.** Route B, the
  energy identity, section 7 item 3 (the obligation this leaf addresses but does **not** discharge;
  see section 4).
- [CORE-H-k4-cnew](CORE-H-k4-cnew.md) section 4 and [H-ROUND3.md](H-ROUND3.md) k4 section. **Read.**
  The operation's record that "the one genuine join is J-NF".
- No outside paper. No float run.

## What the program does and does not check

Every program theorem is a genuine exact symbolic identity **except** that the two former "shadow"
theorems have been removed. The previous pass's `the_note_52_step_is_coordinate_free` checked
`0 == 0`, `1 == 1`, `0 + 1 == 1`, and its `the_identification_is_a_change_of_norm_not_of_object`
checked `p^6 * 1 == p^6`; neither formalized its named claim, and both were counted in the
"23 theorems; 0 sorry" line as if they did. They are deleted. The remaining theorems check the
algebra of sections 1, 2, 3, 6, 7.1 and the transport of section 8.

**Not checked by the program, argued in prose:**

- lemma `beta` (section 4.1): the coordinate-freeness of one averaging step. This is an argument
  about functions on a symplectic manifold, not an algebraic identity, and no program theorem
  encodes it.
- the construction-coincidence `alpha` (sections 4.2-4.4): **not proved at all** — this is the gap.

## Joins made by reading (no program checks them)

- **`alpha`** (section 4.2): that note 183's per-weight construction and note 185's
  two-operations-plus-halving construction give the **same** composite map. The notes' texts are
  read from note 183 section 1 ("the periodic primitive of note 52", "remove the oscillatory part of
  each power starting at six"), note 185 section 2 ("two initial operations of note 52",
  "the halving argument"), and note 52 section 3 (the `Z -> Z + A D` halving). **These readings are
  what expose the gap, not what close it:** the two schemes are described differently and the
  difference bites at subleading order. `alpha` is an open mathematical claim, not a definition and
  not a `sorry`. There is no `sorry` because the step was never placed on one; that is not a proof.
- **G-graph**: the invariant graph `z_*(t')` of note 184 section 3 exists with bounded derivatives
  on the band. Read. This is the parent's own open H41 object, not a new assumption; the leaf uses
  it only for the `t`-dependence clause (section 5), and section 5 is conditional on it.
- The outer conic relation `R = Q/W`, `Q = H^2/K`, `W = 1 + A.N`, and `H^2 = -K^2(1 - |A|^2)/(2 B)`
  (note 183 section 2; note 95 section 1), with the standard Kepler facts behind them. Read.
- The generator formula `P0 = gamma p^6 W^3` from **r3-k4-cnew-definition section 2** (note 183
  section 2 does not state it). Read.
- The chart brackets of note 52 section 1, used to fix which chart of notes 183/185 this is. Read.
- `S-p` (analyticity in `p`): **not used** by the identification (section 7.2); it remains a named
  input of the definition leaf and of the row estimates.

## Checks

```
uv run chemlean three_bodies/leaves/h4-k4-cnew-exterior-chart-identification.chem.py
  -> C* is the alignment cosine; the exterior chart is the polar form of chart (1); the
     note-52 step is coordinate-free; the construction-coincidence is open.
     ok (21 theorems; resting 21 on assumptions)   [exit 0]

uv run chemlean --sorries <same file>
  -> the same, listing nothing: the program has no sorry.

uv run ruff check <same file>          -> All checks passed!
uv run ruff format --check <same file> -> 1 file already formatted
```

`--sorries` on `general_theorem.chem.py` was **not run**: this leaf edits no file that program
imports, and full-repo checks belong to the final judge. The test suite was not run, as instructed.
No commit was made.
