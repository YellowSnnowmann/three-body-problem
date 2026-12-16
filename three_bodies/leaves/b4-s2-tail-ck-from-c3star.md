# b4-s2-tail-ck-from-c3star: CK fat and thin from the floored refinement of the classification

Serves group **s2-tail**, node **S2** (compact encounters and the infinite compact tail), core
**c5** of `ROUND2.md`. It unifies the four residuals **s2-tail-r47** (C1, no trap), **s2-tail-r48**
(C2, Q-C2), **s2-tail-r52** (CK-fat) and **s2-tail-r53** (CK-thin) of `B-NONH-AUDIT.md` section 4.
Program: `b4-s2-tail-ck-from-c3star.totum.py` (32 theorems, 25 resting on `sorry`).

**Status: proved-conditional.** The lemma is an implication; its derivation is complete and
hand-checked, but it rests on one open hypothesis (Org-C3\*-inv) and on textbook joins.
`strict_closed` is **false**.

**This run.** The recorded hypothesis was C3\*-inv. This run keeps the reduction and adds three
things, all proved here:

1. the sharpened input **Org-C3\*-inv** (section 6): the C3\*-inv classification restricted to the
   Zariski closures of the floored sets; it is **weaker** than C3\*-inv (implied by it) and suffices
   for CK, so the recorded input is sufficient but the leaf also carries a weaker sufficient
   formulation. No strictness of the implication is claimed or used;
2. **Org-C3\*-inv is a weakest sufficient formulation among the three named inputs** (section 7): it
   is *implied by* C3\*-inv and by the sibling leaf's **Org-C3**
   (`b4-s2-tail-b4-algebraic-c1-no-trap`), so as a hypothesis it is weaker than both, and it still
   suffices for CK;
3. the matching **lower bound** (section 8): CK already **implies** the compact rotation-invariant
   classification, hence the open curve case (the algebraic-periodic-orbit question). So the
   reduction to a classification is **not removable**: CK sits between the compact classification
   (necessary, contains the open curve case) and Org-C3\*-inv (sufficient).

The rotation-saturation device SAT of the previous version is kept and shown correct: under
C3\*-inv the classification is only ever applied to a *rotation-invariant* set, so C3-rot is not
needed. Route B keeps SAT once (to rotate the set) but applies the classification to the floored
closure, relaxing the input from C3\*-inv to Org-C3\*-inv.

## Sources and read status

| Source | Used for | Read? |
| --- | --- | --- |
| `c5-s2tail-C1-weak-semialgebraic-barriers-are-whole-orbits.md` | Lemma T (J1), the Duffing refutation, Theorem 2 (families carry no trap) | **read** |
| `c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md` | Theorem A, Theorem D (J3), Lemma E (SAT) | **read** |
| `c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.md` | C3\*, Step Z, the split C3\* iff C3\*-inv and C3-rot, the family table, the curve case | **read** |
| `c5-s2tail-C4-class-K-certificates-force-a-classical-family.md` | CK, CK-fat, CK-thin, class K, Step B, the curve case | **read** |
| `b4-s2-tail-c3-star-inv.md` | C3\*-inv, its dim-2 case = the open curve case | **read** |
| `b4-s2-tail-b4-algebraic-ck-fat-thin.md` (sibling) | the split CK iff CK-fat and CK-thin; the Org-C3' refinement; the curve case | **read** |
| `b4-s2-tail-b4-algebraic-c1-no-trap.md` (sibling) | **Org-C3**, the floored refinement of C3\*; its program was run this run (22 theorems, 10 on sorry) | **read in full this run** |
| `B-NONH-AUDIT.md` section 4 | the residual index (r47, r48, r52, r53) | **read** |
| `CORE-c5-s2tail.md` | the strategy-C verdict and the open items | **read** |
| Bochnak, Coste, Roy, *Real Algebraic Geometry* | J2 | **not read**; named `sorry` |
| Euler, Lagrange, Moulton (homographic orbits are Kepler conics) | J7 | **not read**; classical, named `sorry` |
| Moeckel, arXiv 2506.13570 | the status of C3\*-inv | **quoted through leaf C3**; nothing rests on the proof |

No source that was only quoted is used in a step. No float run is used anywhere in this leaf.

## Joins (each named; no program checks them)

* **J1 (Liouville).** The flow keeps a volume on `M`, finite on compacts, positive on relatively
  open sets; `A' = cl int A` of a compact forward-invariant `A` is invariant both ways (C1 Lemma T).
  Textbook.
* **J2 (dimension facts).** Bochnak-Coste-Roy, **not read**: dim = dim of the Zariski closure; empty
  interior in the 6-manifold gives dim ≤ 5; a nonempty frontier of a compact regular closed set with
  interior has dim 5; a set of dim ≤ 4 does not disconnect a ball; the rotation sweep of a
  semialgebraic set is semialgebraic (Tarski-Seidenberg); closure, interior, frontier are
  semialgebraic; the dim of a finite union is the largest dim. Textbook.
* **J3 (no compact component).** `M_{h,c}` has no nonempty compact open-and-closed subset. This is
  Theorem D of C2, **proved there** (strict subharmonicity of `h + U - c^2/(2I)`), not a new input.
* **J4 (Step Z).** The Zariski closure of a forward-invariant set is invariant both ways, and so is
  each irreducible component (one-sided derivative, Hilbert basis, a linear ODE; C3 section 2).
* **J5 (SAT).** `A* = union_theta R_theta A` is compact, forward invariant, semialgebraic, rotation
  invariant; `dim A* <= dim A + 1`; `Zar(A*)` is rotation invariant; the components of a
  rotation-invariant algebraic set are rotation invariant (SO(2) connected). This is C2 Lemma E.
* **J7 (families carry no trap).** A compact forward-invariant subset of `Fam cap M cap {gmin >= d}`
  with `L0 != 0` is a union of whole periodic homographic orbits (C1 Theorem 2). Used **only** for
  the C1 consequence.
* **J8 (floored component lemma).** New here. For `Sigma` compact, forward invariant, semialgebraic
  with `Sigma <= Fl` and `Z = Zar(Sigma)`: every irreducible component `Z_j` meets `Sigma`, and
  `Z_j = Zar(Sigma cap Z_j)`, with `Sigma cap Z_j` a nonempty compact forward-invariant semialgebraic
  subset of `Fl`. Proof in section 4.
* **J9 (compact algebraic is floored).** New here. A nonempty compact irreducible real algebraic
  `Z <= M` lies in `Fl(d0, S1)` for `d0 = min gmin(Z) > 0`, `S1 = max diam`. Proof in section 8.
* **Org-C3 (sibling).** Every X-invariant irreducible real algebraic `Z <= M` that contains a
  nonempty compact forward-invariant subset of `{gmin >= d}` lies in `Fam` (open).
* **Org-C3\*-inv (open).** The sharpened input of section 6.
* **C3\*-inv (open).** The recorded input.
* **HS (open).** The dimension-5 part of C3\*-inv.

## 1. Setting and the statements

Planar, `G = 1`, positive rational masses `m_a > 0`, centre of mass at rest at the origin. Extended
variables `(q, v, rho_ab)` with `rho_ab = 1/r_ab`: the field `X` is polynomial and the true phase
space is the invariant variety `{rho_ab^2 |q_ab|^2 = 1, rho > 0}` (C2, P1 to P3). Fix a **regular
planar negative fibre**

    M = M_{E0,L0} = {E = E0, L = L0},   E0 < 0,  L0 != 0,  (E0, L0) a regular value of (E, L),

so `M` is a smooth 6-manifold off collisions. `gmin` is the least mutual distance. The leaf fixes
**`L0 != 0`**: this is the case where `Fam cap M = H` (a reflection flips `L`, so the collinear and
mirror families have `L = 0`); the `L0 = 0` case is handled in C4 section 7 and is not used here.
Fix rational `d > 0`, `S1 > 0`, and put

    Fl = Fl(d,S1) = {x in M : gmin(x) >= d, diam(x) <= S1}.

**`M` is algebraic and a union of components.** The constraint `rho_ab^2 |q_ab|^2 = 1` forces
`rho_ab != 0`, so in the ambient real algebraic fibre the two signs of `rho_ab` are separated and
`M` (the `rho_ab > 0` part of `{E = E0, L = L0}`) is open-and-closed in the real algebraic fibre;
hence `M` is a union of its irreducible components. So for any `Sigma <= M` the Zariski closure
`Zar(Sigma)` also lies in `M`, and the classifications C3\*-inv and Org-C3\*-inv (both stated for
`Z <= M`) apply to each component of `Zar(Sigma)`. This step is used in sections 5 and 6 and is
otherwise unspoken.

`Fl` is closed, compact and rotation invariant. A compact subset of `M cap {gmin >= d}` lies in
`Fl(d, S1)` for `S1 = diam` of the set.

`Fam` is the union of the classical families: **collinear**, **mirror-isosceles** and
**homographic**. `Fam` is semialgebraic and explicit. For `L0 != 0`, `Fam cap M = H`, the
homographic set: a reflection flips `L`, so the collinear and mirror families have `L = 0` and miss
`M` (C4 section 2). By the C3 table, inside `M` the collinear family has dim 4, the mirror family 4,
the homographic family 2. Hence

    dim H <= 2  and  dim(Fam cap M) <= 4.                                          (FAM)

**Class K** is C4's K1 to K3: a pair `(A, T)` with `A <= M` closed, semialgebraic, `A <= Fl`,
forward invariant, `T >= 0`, the flow of `x0` validated on `[0, T]` with `phi_T(x0) in A`. Define,
for the fixed `(d, S1)`:

* **CK-fat:** no compact forward-invariant semialgebraic `A <= Fl` has nonempty interior in `M`.
* **CK-thin:** every compact forward-invariant semialgebraic `A <= Fl` with `dim A <= 5` lies in `H`.
* **CK:** every compact forward-invariant semialgebraic `A <= Fl` lies in `H`.

**Lemma (task).** CK-fat and CK-thin hold (hence CK), and consequently C1 (no compact semialgebraic
trap off the families) and Q-C2 (no compact invariant 5-dimensional semialgebraic frontier of a
compact regular closed set on `M_{h,c}`). This run proves the implication from the input
**Org-C3\*-inv** of section 6, which is weaker than the recorded C3\*-inv (implied by it), and proves
the matching lower bound of section 8.

## 2. The two hand devices (kept; correct)

**SAT (rotation saturation).** Let `A <= Fl` be compact, forward invariant, semialgebraic. Put
`A* = { R_theta x : theta in S^1, x in A }`. Then `A*` is compact (continuous image of
`S^1 x A`), forward invariant (rotations commute with the flow; a union of forward-invariant sets is
forward invariant), semialgebraic (image of the semialgebraic `S^1 x A` under the polynomial map
`(u, x) -> R(u) x`; Tarski-Seidenberg, J2), inside `Fl` (`Fl` is rotation invariant), and rotation
invariant, with `dim A* <= dim(A) + 1` (DIM-SAT). `W = Zar(A*)` is rotation invariant and, by Step
Z, flow invariant; each component of `W` is flow invariant (Step Z) and rotation invariant (SO(2)
connected permutes the finitely many components trivially). This is J5.

**Step Z.** Let `T` be forward invariant, `I` the ideal of polynomials vanishing on `T`. For `f` in
`I` and `x` in `T`, `f(phi_t x) = 0` for small `t >= 0`, so `(Xf)(x) = 0`: `X I <= I`. By Hilbert's
basis theorem `I = (f_1,...,f_k)` with `X f_i = sum_j c_ij f_j`, `c_ij` polynomial. For `p` in
`Z(I)`, `u_i(t) = f_i(phi_t p)` solves `u' = C(t) u`, `u(0) = 0`, so `u = 0` in both time
directions: `Z(I)` is invariant both ways. A derivation of a real radical ideal in characteristic 0
preserves each minimal prime, so each component is invariant. QED (J4).

## 3. The dimension facts

From (FAM): `dim H <= 2` and `dim(Fam) <= 4` inside the 6-manifold `M`; no 5-dimensional set lies
in `Fam cap M`. A nonempty frontier of a compact regular closed set with interior in `M` has
dimension 5 (J2). The program checks the arithmetic `6 - 1 = 5 > 4 >= 2`. The exact checks
`the_fibre_is_six_dimensional_and_the_families_fill_at_most_four`,
`the_fat_half_consults_the_classification_only_in_dimension_five`, and the two sweep checks pass.

## 4. The floored component lemma (J8, new)

**Lemma J8.** Let `Sigma <= Fl` be compact, forward invariant and semialgebraic, and `Z = Zar(Sigma)`
its Zariski closure. Then:

1. every irreducible component `Z_j` of `Z` meets `Sigma` (else `Z` minus `Z_j` would be a smaller
   algebraic set containing `Sigma`, contradicting minimality of `Zar(Sigma)`);
2. `sigma_j = Sigma cap Z_j` is nonempty, compact (closed in `Sigma`), forward invariant
   (`phi_t(Sigma) <= Sigma` and `phi_t(Z_j) <= Z_j`, J4) and semialgebraic, and lies in `Fl`;
3. `Z_j = Zar(sigma_j)`.

*Proof of (3).* `Z = Zar(Sigma) = Zar(union_j sigma_j) = union_j Zar(sigma_j)` (finite union), and
`Zar(sigma_j) <= Z_j`, while `Z = union_j Z_j`. So `union_j Zar(sigma_j) = union_j Z_j`. Fix `j`;
`Z_j <= union_k Zar(sigma_k) <= union_k Z_k`, and intersecting with the irreducible `Z_j` gives
`Z_j = union_k (Z_j cap Zar(sigma_k))`, a finite union of closed sets, so `Z_j = Z_j cap Zar(sigma_k)`
for some `k`, i.e. `Z_j <= Zar(sigma_k) <= Z_k`. If `k != j` then `Z_j <= Z_k` is a proper inclusion
of distinct components, impossible; so `k = j` and `Z_j = Zar(sigma_j)`. QED

The program supports (3) with the exact check `a_finite_union_is_no_wider_than_its_widest_part`
(dim of a finite union = the largest dim) and marks the hand step by the `sorry` on J8. J8 is what
lets the *floored* hypothesis apply to each component: the component carries its own part `sigma_j`
of the floored set.

## 5. CK-fat

**Proposition 1 (CK-fat from C3\*-inv).** Under C3\*-inv, J1, J2, J3, there is no compact
forward-invariant semialgebraic `A <= Fl` with nonempty interior.

*Proof.* Suppose such `A`. Saturate ((SAT)) and put `A'' = cl int A*`: compact, semialgebraic,
rotation invariant, forward invariant, inside `Fl`, with nonempty interior. By J1,
`phi_t(A'') = A''` for all `t`, so the frontier `Sigma = A'' minus int A''` is mapped onto itself:
compact, forward invariant, semialgebraic, rotation invariant. `Sigma` is nonempty, else `A''` is a
nonempty compact open-and-closed subset of `M` off collisions, excluded by J3. By J2,
`dim Sigma = 5`. By Step Z the Zariski closure `Z = Zar(Sigma)` is flow invariant and,
`Sigma` being rotation invariant, rotation invariant, of dimension 5 (J2). Each component `Z_j` is
flow invariant (Step Z) and rotation invariant, of dim ≤ 5, so **C3\*-inv puts it in `Fam`**; hence
`Z <= Fam`, of dimension ≤ 4 by (FAM), against `dim Z = 5`. Contradiction. QED

**Proposition 2 (CK-fat from HS only).** The proof of Proposition 1 applies the classification
**only** to the top-dimensional component of the Zariski closure `Z = Zar(Sigma)` of the frontier.
That component has dimension exactly 5 (`dim Z = dim Sigma = 5`, so some component is a
hypersurface), and it is rotation invariant and flow invariant, so **HS** covers it; no dimension
below 5 is consulted. (The lower-dimensional components of `Z`, if any, are not needed: the
dimension-5 component alone contradicts `dim(Fam cap M) <= 4`.) So CK-fat follows from the
**weaker** statement **HS** = "no rotation-invariant flow-invariant irreducible real algebraic
hypersurface of `M` lies off `Fam`", which C3\*-inv implies (its dimension-5 case); no strictness of
that implication is claimed. (It still saturates once, so that the frontier closure is
rotation invariant — HS is a rotation-invariant statement; the saving is the dimension, not the
saturation.) Body `CK_fat_from_HS`: HS, J1, J2, J3, J4, J5, J8, and the exact check
`the_fat_half_consults_the_classification_only_in_dimension_five`. This is the first sharpening:
the fat half needs one dimension, the thin half needs five.

This is C4 Step B with `A` first rotated and C3\* replaced by C3\*-inv. Lemma T of C1 shows the
general Liouville-plus-semialgebraic form is **false** (the Duffing double well, exact rational trap
point); the corrected form is what the classification repairs.

## 6. CK from the sharpened input Org-C3\*-inv

**Org-C3\*-inv (open; the sharpened input).** Every rotation-invariant flow-invariant irreducible
real algebraic `Z <= M` of dimension ≤ 5 that is the **Zariski closure of a nonempty compact
forward-invariant semialgebraic subset of `Fl`** lies in `Fam`.

**Proposition 3 (CK-fat from Org-C3\*-inv).** Same proof as Proposition 1, but the classification
is applied only to `Z = Zar(Sigma)`, whose components are `Z_j = Zar(Sigma cap Z_j)` by J8 — the
Zariski closures of floored sets. So Org-C3\*-inv replaces C3\*-inv in the fat half. (Body
`CK_fat_from_Org_C3_star_inv`: Org-C3\*-inv, SAT, J1, J2, J3, J4, J8.)

**Proposition 4 (CK-thin from Org-C3\*-inv).** Let `A <= Fl` be compact, forward invariant,
semialgebraic, `dim A <= 5`. If `int A != empty` then `dim A = 6` and Proposition 3 forbids `A`; so
`dim A <= 5`. Saturate: `A*` is rotation invariant with `dim A* <= dim A + 1 <= 6` ((SAT)). If
`dim A* = 6` then `A*` has nonempty interior, a fat floored set, forbidden by Proposition 3; so
`dim A* <= 5`. Put `Z = Zar(A*)`; by **J8** each component `Z_j` is the Zariski closure of
`sigma_j = A* cap Z_j`, a nonempty compact forward-invariant semialgebraic subset of `Fl`, and `Z_j`
is rotation invariant (SAT) and flow invariant (Step Z), of dim ≤ 5. **Org-C3\*-inv puts `Z_j` in
`Fam`**, so `A <= A* <= Z <= Fam cap M = H`. QED

**Theorem 4 (CK).** CK-fat (Proposition 3) and CK-thin (Proposition 4) give CK by the split
`CK iff CK-fat and CK-thin` (C4 Proposition 6). The program's `CK_from_Org_C3_star_inv` is the
assembly. Both halves use the single input Org-C3\*-inv. Every case is covered (fat by `dim = 6`,
thin by `dim <= 5` and saturation); no case is dropped.

If one prefers the recorded input, Route A gives the same CK from C3\*-inv: Proposition 1 for the
fat half and the same saturation argument for the thin half. The two routes differ only in which
sets the classification is asked to cover.

## 7. A weakest sufficient formulation among the named inputs

Compare the three inputs, as hypotheses on a set `Z <= M`:

| Input | hypothesis on `Z` | suffices for CK? |
| --- | --- | --- |
| C3\*-inv (recorded) | rotation-invariant, flow-invariant, irreducible, dim ≤ 5 | yes (via SAT) |
| Org-C3 (sibling `c1-no-trap`) | flow-invariant, irreducible, contains a nonempty compact forward-invariant subset of `{gmin >= d}` | yes (directly) |
| **Org-C3\*-inv (here)** | rotation-invariant, flow-invariant, irreducible, dim ≤ 5, **= Zariski closure of a floored compact forward-invariant semialgebraic subset of `Fl`** | **yes** |

`Org-C3*-inv` adds the rotation, dimension and closure hypotheses to `C3*-inv`, so `C3*-inv`
implies `Org-C3*-inv`. It also adds the rotation, dimension and closure hypotheses to the sibling's
`Org-C3`, so `Org-C3` implies `Org-C3*-inv`. Hence **`Org-C3*-inv` is weaker than both** and still
suffices for CK: as a hypothesis it is implied by each of the other two, so the recorded `C3*-inv`
is sufficient with a weaker sufficient formulation also carried here. Whether the implication is
strict on either side is not claimed. This is the dependency the leaf should carry.

The difference between the two routes is only where the classification is applied. Route A
(C3\*-inv) classifies the saturated closure `Zar(A*)`; route B (Org-C3\*-inv) classifies the floored
closure `Zar(A* cap Z_j)` of each component. Route B still saturates once (to make `A*` rotation
invariant, which Org-C3\*-inv needs), but it relaxes the hypothesis from "every rotation-invariant
dimension-`<=5` invariant subvariety" to "every such subvariety that is the closure of a floored
invariant set". In every case C3-rot is never used: the classification always meets a
rotation-invariant set.

## 8. The lower bound: CK implies the compact classification and the open curve case

The previous version had only a sufficient condition. Here is the matching necessary condition.

**Theorem 5 (necessity).** If CK holds (for the data `(d0, S1)` of each compact `Z`), then every
nonempty compact rotation-invariant flow-invariant irreducible real algebraic `Z <= M` of dimension
≤ 5 lies in `Fam`.

*Proof.* By **J9**, a compact `Z <= M` lies in `Fl(d0, S1)` with `d0 = min gmin(Z) > 0`,
`S1 = max diam Z`: on the affine variety `{rho_ab^2 |q_ab|^2 = 1}` a collision is `rho_ab` unbounded
and `q_ab = 0`, so a compact subset has all `rho_ab` bounded, hence `gmin > 0`, and the positions are
bounded, so `diam` is bounded. `Z` is algebraic, hence semialgebraic, and flow invariant (Step Z),
so forward invariant. Thus `Z` is one of the sets CK classifies, and CK gives `Z <= H = Fam cap M`,
i.e. `Z <= Fam`. QED (Body `CK_implies_the_compact_rotation_invariant_classification`: CK and J9.)

**Corollary 6 (the obstruction).** CK implies the dim-2 compact case, which is the **open curve
case**: a rotation-invariant invariant algebraic surface `Z <= M` of dim 2 is the rotation
saturation of the reduced phase curve of a relative periodic orbit (leaf `c3-star-inv` section 3,
Theorem 2; C4 section 6), and `Z <= Fam` says that relative periodic orbit is homographic. Whether
even the figure-eight position curve is algebraic is open (C3 section 7), and the orbit question is
open in either direction (C4 section 6). So **any proof of CK also decides the open
algebraic-periodic-orbit question**; the reduction to a classification cannot be removed. (Body
`CK_implies_the_open_algebraic_periodic_orbit_question`: Theorem 5 and the dim-2 reduction.)

Combining Theorem 4 and Corollary 6: `Org-C3*-inv` **implies** CK, and CK **implies** the compact
rotation-invariant classification, whose dim-2 case contains the open curve case. So CK lies between
them: at most as hard as Org-C3\*-inv, and at least as hard as the open curve case. This is the
precise sense in which the lemma is a classification of invariant subvarieties of the fibre and
without settling that classification cannot be closed. (The lower side is genuinely a lower bound:
CK implies the curve case, so any proof of CK decides it. The upper implication is not claimed
strict.)

## 9. Consequences: C1 (no trap) and Q-C2

**Corollary 7 (C1, no trap; residual s2-tail-r47).** Let `T <= M cap {gmin >= d}` be compact,
semialgebraic and forward invariant, and assume J7 and Org-C3\*-inv (with J1, J2, J3). Then
`phi_t(T) = T` for all `t`: `T` is a union of whole periodic homographic orbits, hence not a trap.

*Proof.* `T <= Fl(d, S1)` for `S1 = diam T`. Theorem 4 puts `T` in `H = Fam cap M`. Then J7 says
`T` is a union of whole periodic homographic orbits; each is invariant both ways. QED

**Corollary 8 (Q-C2; residual s2-tail-r48).** Assume Org-C3\*-inv, J1, J2, J3. There is no compact
flow-invariant 5-dimensional semialgebraic `Sigma <= M_{h,c} cap {gmin >= d}` that is the frontier
of a compact regular closed set in `M_{h,c}`.

*Proof.* `Sigma <= Fl(d, S1)` with `S1 = diam Sigma`. CK-thin (Theorem 4) puts `Sigma <= H`, but
`dim(H cap M) <= 2 < 5` by (FAM). Contradiction. QED

By C2's Theorem A and Theorem D, a full-dimensional class-K certificate has a nonempty invariant
boundary of dimension 5, and Corollary 8 forbids it; so a class-K certificate of a non-homographic
start cannot be full-dimensional, and by CK-thin cannot be a thin set off `H` either. Class K
certifies exactly the homographic starts (conditional on Org-C3\*-inv).

## 10. Mapping to the residuals, and what is shown

| Residual | Statement | This leaf |
| --- | --- | --- |
| s2-tail-r52 | CK-fat | **Proposition 1** from C3\*-inv; **Proposition 2** from HS (dim-5); **Proposition 3** from Org-C3\*-inv |
| s2-tail-r53 | CK-thin | **Proposition 4** from Org-C3\*-inv (and CK-fat) |
| s2-tail-r47 | C1, no trap | **Corollary 7** from CK and J7 |
| s2-tail-r48 | Q-C2 | **Corollary 8** from CK-thin |

| Piece | Status |
| --- | --- |
| SAT, Step Z | **hand-proved** (section 2); `sorry` in the program only |
| J8 floored component lemma | **hand-proved** (section 4); `sorry` in the program only |
| J9 compact algebraic is floored | **hand-proved** (section 8); `sorry` in the program only |
| CK-fat (Props. 1, 2, 3) | **proved-conditional**: C3\*-inv, or HS, or Org-C3\*-inv; J1, J2, J3 |
| CK-thin, CK (Prop. 4, Thm. 4) | **proved-conditional**: Org-C3\*-inv, J1, J2, J3 |
| C1 (Cor. 7), Q-C2 (Cor. 8) | **proved-conditional** |
| **Necessity (Thm. 5), obstruction (Cor. 6)** | **proved** (hand; body uses CK and J9) |
| HS, C3\*-inv, Org-C3\*-inv | **open** (leaves `c3-star-inv`, `c1-no-trap`) |
| J1 Liouville, J2 BCR | **textbook `sorry`s** |
| J3 (Theorem D of C2) | **proved** in leaf C2; a join here only for wording |

**Nothing is weakened.** The proof covers every case: the fat case by `dim = 6`, the thin case by
`dim <= 5` and saturation, all starts, rational or not. The implication `(Org-C3*-inv and J1, J2,
J3) => CK` is complete; no case is dropped. Theorem 5 shows the reduction is not removable, which
is a lower bound, not a weakening.

**Not closed.** `status = proved-conditional`, `strict_closed = false`: Org-C3\*-inv is open (it
still contains the open curve case, as Corollary 6 makes explicit), and J1, J2 are textbook joins.

## 11. Interface to subtree H

This leaf uses nothing from subtree H and H uses nothing from it: the classification Org-C3\*-inv is
a statement about invariant algebraic subvarieties of one regular planar fibre, independent of the
polar-band construction. The `S1` section of `the_end_state` and the gate width `b` do not appear;
`Fl(d, S1)` is the only geometric input, and CK is stated for each fixed `(d, S1)`. No join to H
either way.

## 12. Checks run

```sh
uv run totum three_bodies/leaves/b4-s2-tail-ck-from-c3star.totum.py
uv run totum --sorries three_bodies/leaves/b4-s2-tail-ck-from-c3star.totum.py
uv run ruff check three_bodies/leaves/b4-s2-tail-ck-from-c3star.totum.py
uv run ruff format --check three_bodies/leaves/b4-s2-tail-ck-from-c3star.totum.py
```

The first reports `not finished (32 theorems; resting 25 on sorry)`; no false theorem is reported.
`--sorries` lists the named gaps: `J1_liouville_on_the_regular_part`,
`J2_semialgebraic_dimension_facts`, `J3_no_compact_component_of_the_fibre_off_collisions`,
`J4_step_Z_...`, `J5_rotation_saturation_...`, `J7_homographic_orbits_are_kepler_conics`,
`J8_the_floored_component_...`, `J9_a_compact_algebraic_set_off_collisions_is_floored`, and the
three open inputs `C3_star_inv_rotation_invariant_subvarieties_are_classical`,
`HS_no_rotation_invariant_invariant_algebraic_hypersurface`,
`Org_C3_star_inv_the_floored_refinement`, plus the hand reduction
`the_dimension_two_compact_case_is_the_open_curve_case`.
The seven exact checks that pass with no `sorry` are `the_fibre_is_six_dimensional_...` (the
dimension arithmetic `6 - 1 = 5 > 4 >= 2`), `the_fat_half_consults_the_classification_only_in_dimension_five`
(the dimension-5-only arithmetic of the fat half), `a_finite_union_is_no_wider_than_its_widest_part`,
`CK_splits_as_CK_fat_and_CK_thin`, and the three rotation-sweep checks (the exact Jacobian rank 2
for a curve, the Mobius-addition identity for the circle, and the circle sweep of a point).
`ruff check` and `ruff format --check` are clean.

Not run: the full test suite, and `--sorries` on `general_theorem.totum.py` (the task defers these to
the final judge). No float run. Only this `.md` and its `.totum.py` were written; nothing was
committed; subtree H was not read.

**Repair round 2 (this run).** The independent verdict asked for three textual repairs to the same
claim, applied here with no change to any hypothesis, bound or conclusion: (i) "strictly weaker"
replaced by "weaker (implied by)" wherever the strictness of `C3*-inv => Org-C3*-inv`,
`Org-C3 => Org-C3*-inv` or `C3*-inv => HS` was asserted but not proved — strictness is not
load-bearing; (ii) the scope `L0 != 0` is stated in section 1, with the `L0 = 0` case deferred to C4
section 7; (iii) the previously unspoken step that `M` is algebraic and open-and-closed in the real
algebraic fibre (so `M` is a union of components and `Zar(Sigma) <= M`) is now spelled out in
section 1. The verdict's Prop 2 repair (classify the top-dimensional component of `Zar(Sigma)`) was
already in place. The claim remains `proved-conditional`, `strict_closed = false`.
