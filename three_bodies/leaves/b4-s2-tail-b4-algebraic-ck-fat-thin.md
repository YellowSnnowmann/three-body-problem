# b4-s2-tail-b4-algebraic-ck-fat-thin: CK on the floored region

Leaf `b4-s2-tail-b4-algebraic-ck-fat-thin`. Serves node S2 of `LEAF_B.md` (the infinite compact
tail) and the class-K question of strategy C. Residuals **s2-tail-r52** (CK-fat) and **s2-tail-r53**
(CK-thin). Program: `b4-s2-tail-b4-algebraic-ck-fat-thin.chem.py`
(`uv run chemlean FILE`, then `--sorries`).

**Status: reduced.** The split `CK <=> CK-fat and CK-thin` is proved exactly, and so is the
route that gives `CK-fat` from an empty floored interior (unconditional, no semialgebraicity and
no C3\*). `CK-fat` is also proved from C3\* plus Theorem D. The thin half is **reduced** but
**not closed**: `CK-thin` follows from C3\*, and independently from the strictly weaker floored
refinement Org-C3'; its curve case is reduced to the dim-2 part of C3\*-inv, is **proved** for
symmetric periodic orbits and **vacuous** for the collinear and mirror families, and is **open**
for an asymmetric non-homographic periodic orbit. No non-homographic certificate is found, so the
parent branch stays class-K (conditional on C3\*) and the exact switch condition to the analytic
class is stated. `strict_closed` is **false**.

This leaf does not weaken C4's CK: it states the split, proves the fat half both ways, and
isolates the thin half. It supersedes nothing; it agrees with `CORE-c5-s2tail.md` (CK-fat, CK-thin
both open) and with `b4-s2-tail-b4-analytic-herman-wall-dichotomy.md` on residual r52.

## Sources and joins

| Item | Status |
| --- | --- |
| `c5-s2tail-C4-...md` (class K, C3\*, Prop. 5, 6, Thm 1, 2, Cor. 3, 4, §6) | **read in full this run.** Prop. 6 is the split; Thm 1, 2 the classification; §6 the curve case. |
| `c5-s2tail-C3-...md` (C3\*, Lemma S, C3\*-inv, §7 curve, §8 fixed sets) | **read in full this run.** C3\* is the main hypothesis; Lemma S is the sweep; §8 the symmetric orbits. |
| `c5-s2tail-C2-...md` (Theorem A, Theorem D, Lemma E, §4.4) | **read in full this run.** Theorem D is the "no compact open-and-closed piece" input. |
| `c5-s2tail-C1-...md` (Lemma T, (a)-(d), Theorem 2, N, Theorem 3) | **read in full this run.** Theorem 2 (families carry no trap) is used on the family side. |
| `c5-s2tail-C5-a-...md` (Lemma 2 entering-is-being, Thm A, Thm 4, §4 explicit start) | **read in full this run.** Lemma 2 is the "entering is being" join; the explicit start is the r53 test case. |
| `s2-tail-sufficient-invariant.md` (Thm 2, Prop. 6, 7, §5 Q-torus) | **read in full this run.** |
| `s2-compact-tail-omega-limit.md`, `r2-g3-s2-tail-floor-invariant.md` | **read earlier by the sibling leaf** (herman-wall-dichotomy, read); not re-read here. Their J1 is reused. |
| `b4-s2-tail-b4-algebraic-c1-no-trap.md` | **read in full this run.** Org-C3 is the same refinement as Org-C3' here; its Theorem D (L-D) is C2's Theorem D. |
| `b4-s2-tail-b4-analytic-herman-wall-dichotomy.md` | **read in full this run.** Its Lemma 2.6 is route 1 to CK-fat; its §5 three regions is the switch analysis. |
| `CORE-c5-s2tail.md`, `LEAF_B.md`, `B-NONH-AUDIT.md` (§4 residual index) | **read.** |
| Bochnak, Coste, Roy (*Real Algebraic Geometry*) | **not read.** J2, a named `sorry`. |
| Herman, ICM 1998 §7 | **quoted by the C-leaves; not read.** Names H_M. Nothing proved rests on it. |
| Moeckel 2025 (partially rigid motions); Meyer / Hasse-Minkowski (Serre); Meyer-Schmidt, Roberts | **quoted through the leaves; not read.** Only used to say C3\* and the thin curve case are hard. |

Hand joins, no program checks them.

* **J1.** Liouville: the flow keeps a volume on the regular fibre `M`, finite on compacts and
  positive on relatively open sets; `cl int A` of a compact forward-invariant `A` is invariant
  both ways (C1 Lemma T, C4 J1).
* **J2.** Semialgebraic dimension facts (Bochnak-Coste-Roy, **not read**): dimension of a set equals
  that of its Zariski closure; a semialgebraic set with nonempty interior in a 6-manifold has
  dimension 6, and empty interior gives dimension `<= 5`; closure, interior and frontier are
  semialgebraic.
* **J3.** Theorem D (C2 §4.4): the fibre `M_{h,c}` has no nonempty compact open-and-closed subset
  off collisions, for all `h, c`. Proved by strict subharmonicity of `h + U - c^2/(2I)`; the
  algebra is exact in the C2 program.
* **J4.** Step Z (C3 §2, C4 J4): the Zariski closure of a forward-invariant set is invariant both
  ways, and so is each irreducible component.
* **J7.** Homographic, collinear and mirror families are invariant both ways (uniqueness; C5
  Lemma 2).
* **J-family-dim.** In `M` the collinear and mirror families have dimension 4 and the homographic
  family dimension 2 (C3 table, exact ranks; C2 §5). So `Fam` has codimension `>= 2` and `H` has
  codimension 4.
* **J-curve.** A compact semialgebraic set of dimension 1 with no equilibria is a finite union of
  periodic orbits; and a regular fibre `M_{E0,L0}` has no equilibria (no relative equilibrium).

No float run is used. The program is exact rational arithmetic and finite boolean logic.

## 1. Setting and definitions

Planar, `G = 1`, positive rational masses `m_a > 0`, centre of mass at rest. Let
`M = M_{E0,L0} = {E = E0, L = L0}` be a **regular planar negative fibre**: `E0 < 0`, `L0 != 0`,
`(E0, L0)` a regular value of `(E, L)` (so no relative equilibrium lies on `M`). Then `M` is a
smooth 6-manifold off collisions, with a Liouville volume `mu` (J1). Fix rational `d, S1 > 0` and

    Fl = Fl(d,S1) = {x in M : gmin(x) >= d, diam(x) <= S1},   R = R(d,S1) = {x : phi_t(x) in Fl, t >= 0}.

`R` is closed, compact and forward-invariant. `Fam = collinear U mirror-isosceles U homographic` is
semialgebraic and explicit; for `L0 != 0`, `Fam cap M = H`, the homographic set (C4 §2; the spin
flip, program section A). By J-family-dim, `dim H <= 2` and `dim Fam <= 4` in the 6-manifold `M`.

Class K is C4's K1-K3: `(A, T)` with `A <= M` closed, semialgebraic, `A <= Fl`, forward-invariant,
`T >= 0`, the flow of `x0` validated on `[0, T]` with `phi_T(x0) in A`. A class-K certificate of
`x0` proves `x0 in R`.

Define, for fixed `(d, S1)`:

* **CK:** every compact forward-invariant **semialgebraic** `A <= Fl` lies in `H` (C4 §6).
* **CK-fat:** no compact forward-invariant semialgebraic `A <= Fl` has nonempty interior in `M`.
* **CK-thin:** every compact forward-invariant semialgebraic `A <= Fl` with `dim A <= 5` lies in `H`.
* **Org-C3':** every irreducible `X`-tangent real algebraic `Z <= M` that contains a nonempty
  compact forward-invariant subset of `Fl` lies in `H`.
* **H_M** (slice-Herman): `int_M R = empty`.

## 2. The split CK <=> CK-fat and CK-thin (proved)

**Proposition 1.** `CK <=> CK-fat and CK-thin`. Program `CK_splits_as_CK_fat_and_CK_thin`.

*Proof.* (=>) `CK-thin` is the `dim A <= 5` case of `CK`. For `CK-fat`: a compact forward-invariant
`A <= H` has `dim A <= dim H <= 2 < 6`, so it has empty interior; hence `CK` (which puts such an `A`
in `H`) rules out no interior counterexample, and `CK-fat` holds. (<=) Let `A <= Fl` be compact,
forward-invariant, semialgebraic. By J2 either `int_M A != empty`, so `dim A = 6`, or
`int_M A = empty`, so `dim A <= 5`. In the first case `CK-fat` forbids `A` outright. In the second,
`CK-thin` gives `A <= H`. So every `A` lies in `H`: `CK`. QED

The program checks the partition `(dim = 6) != (dim <= 5)` and the exhaustion over `dim = 0..6`,
and the truth table `CK == (ck_fat and ck_thin)` over both witness bits. This is C4 Prop. 6,
reproved and made dimension-explicit.

## 3. CK-fat: the two routes (proved, conditional)

**Proposition 2 (route 1: H_M).** `H_M => CK-fat`. Unconditional: no semialgebraicity, no C3\*.
Program `an_empty_floored_interior_kills_every_fat_floored_set`.

*Proof.* Let `A <= Fl` be compact and forward-invariant. Then `A <= R` (every point of `A` has its
whole forward orbit in `Fl`). So `int_M A <= int_M R = empty` (J2: interior is monotone). No such
`A` has interior, semialgebraic or not: `CK-fat`. QED

This is C4's "CK-fat follows from Herman for the slice", and `b4-s2-tail-b4-analytic-herman-wall-dichotomy`
Lemma 2.6. `H_M` is Herman's open conjecture for the slice (quoted by the C-leaves, **not read**);
route 1 is therefore conditional on `H_M`, one of the two open branches of the sibling leaf.

**Proposition 3 (route 2: C3\* + Theorem D).** C3\* `=> CK-fat`. Program
`CK_fat_follows_from_C3_star_and_theorem_D`.

*Proof.* Suppose `A <= Fl` is compact, forward-invariant, semialgebraic, with `int_M A != empty`.
Put `A' = cl int A`. `A'` is compact, semialgebraic (J2), `A' <= A <= Fl`, `int A' = int A != empty`,
and forward-invariant: `phi_t(int A)` is open (the flow is a diffeomorphism near `A`) and inside `A`,
so inside `int A`, and closures follow. By J1 (Liouville, C1 Lemma T), `phi_t(A') = A'` for all real
`t`.

Let `dA' = A' \ int A'` be the frontier in `M`. `phi_t` maps `A'` onto `A'` and interior to
interior, so `phi_t(dA') = dA'`: `dA'` is compact (closed in `A'`) and invariant both ways. It is
nonempty: otherwise `A'` is a nonempty compact open-and-closed subset of `M` off collisions,
contradicting Theorem D (J3). By J2, `dim dA' = dim M - 1 = 5` (a nonempty frontier of a regular
closed set with interior has codimension 1).

By Step Z (J4) the Zariski closure `V` of `dA'` is invariant both ways, and each irreducible
component `Z_i` is invariant. The finitely many `Z_i` cover `dA'`, so some `Z_1` meets `dA'` in a
set of dimension 5; then `dim Z_1 = 5` and `Z_1` is `X`-tangent. C3\* (leaf C3 §1) says every
irreducible `X`-tangent real algebraic `Z <= M` with `dim Z <= 5` lies in `Fam`; so
`Z_1 cap M <= Fam cap M = H`, of dimension at most 2 (J-family-dim). But `Z_1` contains a
5-dimensional set. Contradiction. So no fat `A` exists. QED

This is C4 Step B. Routes 1 and 2 are independent: route 2 needs no `H_M`, and route 1 needs no
C3\*. Both are open inputs, so **CK-fat is proved-conditional**.

## 4. CK-thin: from C3\*, and the reduction to Org-C3'

**Proposition 4 (C3\* => CK-thin).** Program `CK_thin_follows_from_C3_star`.

*Proof.* Let `A <= Fl` be compact, forward-invariant, semialgebraic, `dim A <= 5`. Let `V` be its
Zariski closure; by J2 `dim V = dim A <= 5`, and `A <= M` gives `V <= M` (M algebraic). By Step Z
(J4) `V` is invariant both ways and each irreducible component `Z_i` is invariant, with
`dim Z_i <= 5`. C3\* puts `Z_i cap M <= Fam cap M = H`. So `A <= V cap M <= H`: `CK-thin`. QED

This is C4 Step C. It is conditional on C3\*.

**Proposition 5 (Org-C3' => CK-thin).** Program
`CK_thin_reduces_to_the_floored_refinement_Org_C3`. C3\* `=>` Org-C3'.

*Proof.* Let `A <= Fl` be as in `CK-thin`, with Zariski closure `V` and components `Z_i` (invariant,
`dim Z_i <= 5`). For each `i`, `A_i = A cap Z_i` is compact (closed in `A`), forward-invariant
(`phi_t(A_i) <= phi_t(A) cap phi_t(Z_i) <= A cap Z_i`) and lies in `Fl`. If `A_i != empty`, Org-C3'
puts `Z_i cap M <= H`. Hence `A <= H`. For the second sentence, Org-C3' is C3\* with the extra
hypothesis that `Z` contains a nonempty compact forward-invariant floored subset; dropping the
hypothesis gives C3\*, so C3\* `=>` Org-C3'. QED

Org-C3' is exactly the refinement `b4-s2-tail-b4-algebraic-c1-no-trap.md` uses (its Org-C3, with
the diameter bound added). It is **open** and is at most C3\*: the curve case of C3\*-inv holds
inside it. So `CK-thin` reduces to a classification of invariant subvarieties of the fibre that
carry a floored compact invariant subset. **This is the honest boundary of the thin half.**

## 5. The curve case

A compact forward-invariant semialgebraic `A <= Fl` of dimension 1 is a finite union of periodic
orbits (J-curve: no equilibria on a regular fibre, so the orbit through any point of `A` is the
whole component circle). Its Zariski closure is a finite union of invariant algebraic curves. So the
curve case of `CK-thin` is:

> **Curve-CK.** Every periodic orbit of the planar three-body problem with `E0 < 0`, `L0 != 0`,
> `gmin >= d` and `diam <= S1`, whose phase curve is semialgebraic in `(q, v, rho)`, is homographic.

This is C4 §6's curve case. Program `the_curve_case_reduces_to_the_rotation_invariant_surface_case`.

**Proposition 6 (reduction to the rotation-invariant surface case).** Curve-CK follows from:
*every rotation-invariant irreducible `X`-invariant real algebraic `Z <= M` of dimension at most 2
that contains a floored periodic orbit lies in `H`* (call it Rot-CK_2, the dim-2 part of C3\*-inv).

*Proof.* Let `gamma` be the phase curve of a floored periodic orbit, compact and algebraic
(Zariski closure keeps it compact, J2). Let `Sigma = Zariski closure of SO(2).gamma`. `Sigma` is
rotation-invariant and, by Lemma S of leaf C3, irreducible and `X`-invariant, with
`dim Sigma <= dim gamma + 1 = 2`, and `gamma <= Sigma`. Rot-CK_2 gives `Sigma <= H`, hence
`gamma <= H`. QED

The two alternatives in Lemma S are: `gamma` rotation-invariant, or `dim Sigma = dim gamma + 1`.
A rotation-invariant invariant **curve** is a single `SO(2)`-orbit `SO(2)p`; a flow-invariant such
curve is a relative equilibrium of `p`, and a regular fibre has none (J-curve). So `gamma` is not
rotation-invariant and `dim Sigma = 2`. Hence the curve case sits exactly in the dim-2 part of
C3\*-inv, a genuinely smaller statement than C3\*, but **open**. This is the same reduction the
curve case of C4 §6 records.

**Proposition 7 (the curve case is vacuous or proved in three sub-cases).**
Program `the_curve_case_holds_for_symmetric_periodic_orbits`.

1. **Collinear or mirror orbit.** Those states have `L = 0` (C4 §2, program section A; spin flip).
   For `L0 != 0` no such orbit is in `M`. Vacuous.
2. **Symmetric orbit.** If `gamma` is invariant under a nontrivial finite isometry (mirror with a
   body swap, point reflection with a swap, or the 3-cycle with rotation `2 pi/3`), then `gamma`
   lies in the fixed set of that isometry, which is one of the classical families (C3 §8). For
   `L0 != 0`, only the point-reflection (Euler) and the 3-cycle (Lagrange) fixed sets carry a
   nonzero spin, and both are homographic. So every symmetric floored periodic orbit with `L0 != 0`
   is homographic. **Proved** (given C3 §8 and the spin flip).
3. **Homographic orbit.** In `H` by definition.

The **open** case is an asymmetric non-homographic floored periodic orbit with algebraic phase
curve. The figure-eight is **not** a counterexample here: it has `L = 0`, so it is not in a fibre
with `L0 != 0`. C3 §7 records that whether even the position curve of the figure-eight is algebraic
is open (Simo numerics, RIMS note, quoted). No asymmetric non-homographic algebraic periodic orbit
is known to me, and no proof that none exists. So **Curve-CK is open.**

## 6. Class-K classification (combining CK with entering-is-being)

**Theorem 8.** Assume C3\* and J1-J4, J7. For a start `x0` with `E0 < 0`, `L0 != 0`:
`x0` has a class-K certificate **iff** `x0` is homographic. Program
`under_C3_star_class_K_certifies_exactly_the_homographic_starts`.

*Proof.* Under C3\*, Proposition 3 gives `CK-fat` and Proposition 4 gives `CK-thin`, so by
Proposition 1 (`CK`) every compact forward-invariant semialgebraic `A <= Fl` lies in `H`.
(=>) If `(A, T)` is a class-K certificate for `x0`, then `phi_T(x0) in A <= H`. The set `H` is
invariant both ways (J7), so `x0 = phi_{-T}(phi_T(x0)) in H`: `x0` is homographic. This is
"entering is being" (C5 Lemma 2): entering `H` after a certified finite time is being in `H`.
(<=) If `x0` is homographic, C4 Theorem 2 gives a class-K certificate with `T = 0`, the
homographic set of its central configuration on its fibre, with no open input. QED

This is C4's Theorem 1 plus Theorem 2, routed through the split of Proposition 1. It says class K
certifies **exactly** the homographic starts, and nothing else, on a regular `L0 != 0` fibre.

## 7. The non-homographic branch and the switch condition

Program `a_nonhomographic_certificate_would_refute_C3_star_and_switch_the_branch`.

No non-homographic class-K certificate is found here. The exact condition under which one exists:

**Proposition 9.** A non-homographic `x0` with a class-K certificate exists **iff** `CK` fails.
Under C3\*, `CK` fails **iff** `CK-thin` fails: there is a compact forward-invariant semialgebraic
`A <= Fl` of dimension at most 5 not in `H`. Its Zariski closure components are invariant subvarieties
of `M` off `Fam`, refuting C3\*.

*Proof.* By Proposition 1, `CK` fails iff `CK-fat` or `CK-thin` fails. Under C3\*, Proposition 3
kills `CK-fat`, so only `CK-thin` remains. The Zariski closure of such an `A` has an invariant
component `Z <= M` with `dim Z <= 5` not in `H`; equivalently not in `Fam` (for `L0 != 0`,
`Fam cap M = H`), which is the negation of C3\*. QED

Consequences:

* **No switch is made.** Since no counterexample is found and C3\* is open but not refuted, the
  parent branch S2(b) stays **class-K, conditional on C3\***, with the homographic starts certified
  (Theorem 8) and every other rational start of that fate needing a certificate outside class K.
* **The switch condition, stated.** A non-homographic certificate, if found, would be an invariant
  set `A <= Fl` off `H` — a compact invariant semialgebraic set with interior (then its frontier is
  an invariant algebraic hypersurface of `M`, refuting Q-C2 / C3\*-rot, C2 §7 Lemma F) or a compact
  thin trap off `H` (then its Zariski closure is a new invariant subvariety, refuting C3\*-inv). In
  either case C3\* fails and the parent branch switches to the **analytic certificate class** (a
  validated invariant torus through an exact rational point, or a separating invariant hypersurface;
  C5 §6, `s2-tail-sufficient-invariant` Q-torus/Q-wall). The switch is exactly the failure of the
  thin half, equivalently `¬P` for the data of the c5 core's Statement P.

This agrees with the sibling leaf's three-region picture: region 3 (`¬CK-fat`) is empty under C3\*,
so the only way off class K is `¬CK-thin`, i.e. `¬C3\*`.

## 8. What is shown and what is open

| Piece | Status |
| --- | --- |
| Prop. 1: `CK <=> CK-fat and CK-thin` | **proved**; exact dim partition + truth table (program) |
| Prop. 2: `H_M => CK-fat` | **proved**, unconditional in the flow |
| Prop. 3: C3\* `=> CK-fat` | **proved-conditional** on C3\*, J1-J4, J3 (Theorem D) |
| Prop. 4: C3\* `=> CK-thin` | **proved-conditional** on C3\*, J2, J4 |
| Prop. 5: Org-C3' `=> CK-thin`, and C3\* `=>` Org-C3' | **proved**; Org-C3' open |
| Prop. 6: Curve-CK `<=` Rot-CK_2 (dim-2 C3\*-inv) | **proved** reduction; Rot-CK_2 open |
| Prop. 7: curve case vacuous (collinear/mirror) and proved (symmetric) | **proved**; asymmetric case open |
| Thm. 8: class-K certificate `<=>` homographic | **proved-conditional** on C3\*, J1-J7 |
| Prop. 9: the switch condition | **proved** (given the split and C3\*) |
| C3\*, Org-C3', H_M, Curve-CK (asymmetric), Rot-CK_2, Statement P | **open** |

**Curve-case negative result:** none. **Curve-case breakthrough:** none. The curve case is neither
proved nor refuted in general; it is proved in three sub-cases and reduced to the dim-2 part of
C3\*-inv in the rest. So `status = reduced`, `strict_closed = false`.

## 9. Sub-lemmas (program names)

Exact checks (pass):

1. `the_spin_flip_empties_the_collinear_and_mirror_families` — `L = 5 -> -5 != 5 != 0`.
2. `the_classical_families_are_thin_in_the_fibre` — `dim M = 6`, families `4, 4, 2 < 6`.
3. `the_family_codimension_is_at_least_two` — `codim Fam = 2`, `codim H = 4`.
4. `CK_splits_as_CK_fat_and_CK_thin` — dim partition over `0..6` and the truth table.

Named `sorry`s (open or hand):

5. `an_empty_floored_interior_kills_every_fat_floored_set` (the one-line set argument; `H_M` open).
6. `CK_fat_follows_from_C3_star_and_theorem_D` (C3\* open; J1-J4).
7. `CK_thin_follows_from_C3_star` (C3\* open; J2, J4).
8. `CK_thin_reduces_to_the_floored_refinement_Org_C3` (Org-C3' open).
9. `the_curve_case_reduces_to_the_rotation_invariant_surface_case` (Lemma S; Rot-CK_2 open).
10. `the_curve_case_holds_for_symmetric_periodic_orbits` (C3 §8; hand).
11. `under_C3_star_class_K_certifies_exactly_the_homographic_starts` (C4 Thm 1, 2; C3\*).
12. `a_nonhomographic_certificate_would_refute_C3_star_and_switch_the_branch` (Prop. 9; hand).

Assembly: `the_CK_reduction` waits on all twelve.

## 10. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-algebraic-ck-fat-thin.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b4-algebraic-ck-fat-thin.chem.py
```

The first prints the witness line and reports "not finished (13 theorems; resting 9 on sorry)".
The second lists the eight named `sorry`s of section 9 (items 5 to 12); the ninth theorem resting
on sorry is the assembly `the_CK_reduction`, which waits on all of them. The full test suite, ruff,
and `--sorries` on `general_theorem.chem.py` were not run (as instructed). No other file was edited;
nothing was committed. Subtree H was not touched.
