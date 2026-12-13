# b4-s2-tail-invariant-region-forms, round 2: the invariant-region mechanisms

Group **s2-tail** (S2 compact encounters and infinite tails), lemma `b4-s2-tail-invariant-region-forms`.
Residuals **s2-tail-r42** (wall / Herman, form (i)), **s2-tail-r43** (KAM torus, form (ii)),
**s2-tail-r40** (robust enclosure, form (iii)). Kind: new math. Program:
`b4-s2-tail-invariant-region-forms.chem.py`.

This file **supersedes the round-1 attempt** of the same name (its reduction is cited, not repeated).
The lemma asks to resolve at least one of the compact-invariant-object forms (i) hypersurface,
(ii) KAM torus, (iii) robust / class-K. Round 1 reduced (ii) to a KAM-flow theorem plus the anchor
P, and located (iii) at Herman-for-the-slice `H_M` (robust half) and C3\* (class-K half). It left
untouched the two invariant-region **mechanisms** that the lemma's own strategy names beside the
separating hypersurface: a **Lyapunov (descent) function** and a **two-sided / twist barrier**. This
round attacks those, and examines (and corrects an earlier draft's claim about) the relation between
the named open cores.

**Status: reduced, with two new theorems; form (iii)'s descent half is closed unconditionally. The
claimed nesting of the cores is NOT proved and is withdrawn (section 4).**
New here:

1. **The Descent Theorem (section 2, proved up to Poincaré recurrence).** On a compact
   forward-invariant set of positive measure, a `C^1` function `V` with `Vdot <= 0` is a **first
   integral** (`Vdot === 0`). So the **Lyapunov / descent form of an invariant region is empty**: a
   strictly descending certificate of the floor cannot exist, and a weak Lyapunov function is kept by
   the flow. This is unconditional — it does **not** need `H_M`. (Round 1 had no descent result.)
2. **The normal-expansion lemma (section 3, proved up to the flux measure / divergence theorem).** A
   compact invariant hypersurface `N` of the volume-keeping flow has **zero-mean normal expansion**:
   `integral_N b = 0`, `b = partial_s a|_{s=0}`. So a nonzero expansion **changes sign**: `N` is a
   **two-sided** barrier (attracting *and* repelling points), never a strictly one-sided one. This is
   the sharp form of form (i): its object is the two-sided **wall** of the floored set, not a strict
   barrier. The flat case (`b === 0`) is an open residual, named.
3. **The cores are not shown to be nested (section 4).** `C3*` gives `CK-fat` (no compact
   forward-invariant **semialgebraic** set in `Fl` has interior; C4 Step B), and `H_M` gives
   `CK-fat` too (herman-wall Lemma 2.6). The stronger `C3* => H_M` is **not** proved: it would need
   the wall of `R` — the frontier of the generally **non-semialgebraic** `R` — to be an invariant
   algebraic hypersurface of dimension 5, and C2 Theorem A(4) gives that only for the frontier of a
   **semialgebraic** set. So the two cores are both sufficient for `CK-fat`, but their mutual
   relation is open. (An earlier draft of this round claimed the nesting; that step was wrong, and
   is corrected here.)

No form is *proved*: `H_M`, `C3*`, `P`, and form (ii)'s two inputs are all still open. What moved is
that one named invariant-region mechanism (descent) is now closed unconditionally, and another (the
wall hypersurface) is pinned to a two-sided object. The open cores are **not** shown to be nested:
`C3*` and `H_M` both give `CK-fat`, and no relation between them is proved.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `b4-s2-tail-invariant-region-forms.md` / `.chem.py` (round 1, whole) | **read.** Its Corollary 2.2 (`wall <=> not H_M`), Theorem R (robust `=>` interior), the torus dimension count, and the location `(iii).robust = H_M`, `(iii).class-K = C3*`, `(ii) = P`. Cited; superseded, not re-proved except where quoted. |
| `s2-tail-sufficient-invariant.md` (whole) | **read.** `R(d,S1)`, `Fl`, `gmin`, `diam`; Proposition 6, 7; Theorem 2 (no strict barrier); the wall as the frontier of a fat invariant set; J1 (Liouville). |
| `s2-compact-tail-omega-limit.md` (whole) | **read.** Theorem R (robust `=>` open floored box), Corollary R1 (the past test), the finite certificate. |
| `r2-g4-ledger-K5-invariant-set-closure-decidable.md` (sections 2, 6, 7) | **read.** The robust-accept definition, Proposition N, Lemma N2. |
| `c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md` (whole) | **read.** Theorem C3 (A)-(E): a zero-dimensional family of invariant 2-tori does not separate the 4-manifold section. |
| `b4-s2-tail-b4-analytic-herman-wall-dichotomy.md` (whole) | **read.** Corollary 2.3 (Q-wall `<=> not H_M`, `= the round-1 Corollary 2.2`), Lemmas 2.1-2.6, the three-region picture, `C3* => CK-fat`. |
| `c5-s2tail-C1` (whole), `-C2` (whole), `-C4` (whole), `-C5` (whole) | **read.** C1 part (b) (the frontier of a fat invariant set is an invariant hypersurface of dim 5) and C1 Lemma T (the Liouville step); **C2 Theorem A(4)** (for a full-dimensional **semialgebraic** `S`, the frontier is nonempty of dim 5 and its Zariski closure is an invariant algebraic hypersurface of the fibre — this is the step an earlier draft mis-cited as "C1 Theorem A(4)" and applied to the non-semialgebraic frontier of `R`); C2 Theorem D (no compact open-and-closed piece of the fibre, by subharmonicity); C4 Step B (`C3* =>` no semialgebraic fat set), Theorems 1, 2 and Corollaries 3, 4 (class K `<=> homographic` under C3\*); C5 the explicit start and Statement P. |
| `c5-s2tail-C3` (head, sections 1-5) | **read in part.** C3\*; its exact consequence "M carries no flow-invariant **algebraic** hypersurface" (NOT "no invariant hypersurface at all" — that stronger reading is what an earlier draft of section 4 wrongly used); the family dimensions `<= 4` in M. |
| `CORE-c5-s2tail.md` (whole), `LEAF_B.md`, `CONTINUE.md` | **read.** The round-3 verdict; the proof tree (node S2); the handoff. |
| Poincaré recurrence; Liouville's theorem; the flux measure on an invariant hypersurface and the divergence theorem | **textbook, standard, quoted from memory, NOT read here.** Named `sorry` where load-bearing (sections 2, 3). |
| Herman, ICM 1998, section 7 | **quoted** by the C-leaves; **not read.** Names the open statement `H_M`. Nothing proved rests on it. |
| Bruns 1887; Tsygvintsev 2001; Morales-Ramis | **quoted** through the C-leaves; **not read.** The flat-case residual (section 3) names them; nothing proved rests on them. |

Hand joins, no program checks them (each a named `sorry` where it enters the program):

* **J-REC.** Poincaré recurrence for the measure-keeping `phi_1` on a compact forward-invariant `K`
  with `nu(K) > 0` (standard; the section-2 descent step).
* **J-LIOU.** Liouville's volume `mu` on a regular level of `(E, L)`: finite on compacts, positive on
  relatively open sets (round 1's J1; the `s2-*` leaves' J1).
* **J-FLUX.** On a compact invariant hypersurface `N` of a volume-keeping flow, the induced flux
  measure is kept, and the transverse divergence splits as `div_M X = div_N X_tang + partial_s a`;
  hence the divergence theorem on the closed `N` gives `integral_N b = 0` (section 3).
* **J-CONT.** `Vdot = dV(X)` is continuous when `V` is `C^1` and `X` is smooth (one line; section 2).
* **J-FLAT.** The flat case `b === 0` of section 3: a one-sided invariant slab from the second-order
  normal coefficient, or a non-constant first integral (excluded by Bruns / Tsygvintsev / Morales-Ramis
  for the analytic case). Open residual.
* **J-WALLALG (the step an earlier draft took and this round does not).** The wall of `R` is an
  invariant **algebraic** hypersurface of dimension 5 (equivalently its Zariski closure has dimension
  5, not 6). True for the frontier of a **semialgebraic** fat set (C2 Theorem A(4), J2); **not**
  established for the wall of `R`, which is generally not semialgebraic. It is the missing step of the
  nesting `C3* => H_M`; **open**, and not assumed here.
* Reused: round 1's Corollary 2.2 (`wall <=> not H_M`), C3\* (leaf C3), C4 Theorems 1-2, Theorem R.

No float run is used. Every number the program checks is an exact integer or `Fraction`.

## 1. Setting, and the invariant-region objects

Planar, `G = 1`, positive rational masses, centre of mass and momentum zero. `M = M_{E0,L0} = {E = E0,
L = L0}` a **regular planar negative fibre**: `E0 < 0`, `L0 != 0`, `(E0, L0)` a regular value (no
relative equilibrium on `M`). Then `M` is a smooth 6-manifold off collisions, the flow `phi_t` keeps
the Liouville volume `mu` (J-LIOU), and `X` has no zeros on `M`. Fix rational `d, S1 > 0`:

```text
Fl = {gmin >= d, diam <= S1}                 (closed, compact)
O  = {gmin >  d, diam <  S1}                 (open, cl O = Fl)
R  = R(d,S1) = {x in M : phi_t(x) in Fl for all t >= 0}   (closed, compact, forward invariant)
H_M: int_M R = empty                          (Herman for the slice)
```

`Fam` = collinear U mirror-isosceles U homographic; for `L0 != 0`, `Fam cap M = H` (homographic,
dimension 2). `C3*` is leaf C3's classification (every invariant algebraic subvariety of the fibre of
dimension `<= 5` lies in `Fam`).

The lemma's strategy names three **invariant-region objects**: a **separating hypersurface** (a wall,
the frontier of a fat forward-invariant region), a **Lyapunov function** (a descent function whose
sublevel set is the region), and a **twist / two-sided barrier**. Round 1 handled the wall (= form
(i)) and the enclosure (= form (iii)). Sections 2 and 3 handle the Lyapunov function and the two-sided
barrier.

## 2. The Descent Theorem: the Lyapunov form is empty

A **descent certificate** of the floor `(d, S1)` for `x0` is: a `C^1` function `V` near `x0` and a
level `c` with

```text
A := {V <= c} is inside Fl      (the sublevel region is floored)
x0 in A, and V(x0) < c         (so A has nonempty interior: {V < c} is open)
Vdot := dV(X) <= 0 on A        (V does not increase along the flow)
Vdot < 0 somewhere on A        (it strictly descends)
```

Then `A` is closed and inside the compact `Fl`, so it is compact; `Vdot <= 0` makes it
forward-invariant (`phi_t(A) <= A`); and `int A` is a nonempty open set in `R`, so `x0 in int_M R`
and the certificate proves the floor. This is the standard Lyapunov-function route, and `A` has
positive measure. (One may equally state it with `A` forward-invariant and `V` a descent function on
`A`; the two readings agree, and Theorem 2.2 applies to the forward-invariant `A` with `mu(A) > 0`.)

**Theorem 2.1 (finite toy; program `volume_kept_bijection_and_non_increasing_function_are_constant`).**
Let `X` be a finite set, `f` a bijection, `A <= X` with `f(A) <= A`, and `V: X -> Z` with
`V(f(x)) <= V(x)` on `A`. Then
`V(f(x)) = V(x)` on `A`. *Proof.* `f` injective gives `|f(A)| = |A|`, and `f(A) <= A` gives `f(A) = A`.
Summing `V(f(x)) <= V(x)` over `x in A`: the left side is `sum_{y in f(A)} V(y) = sum_A V(y)`, equal
to the right side, and each term is `<=`, so every term is `=`. `[]` The program checks every
bijection, forward-invariant `A`, and integer `V` over `|X| <= 3`

**Theorem 2.2 (Descent; hand, J-REC + J-CONT).** Let `K <= M` be compact and forward-invariant with
`mu(K) > 0`, and `V` be `C^1` near `K` with `Vdot <= 0` on `K`. Then `Vdot === 0` on `K`.

*Proof.* (1) `mu(K) < infinity` (K compact), and `phi_1` keeps `mu` (J-LIOU), so by Poincaré recurrence
(J-REC) the recurrent set `G = {x in K : phi_{n_k}(x) -> x for some n_k -> infinity}` is conull in `K`.
(2) For `x in G`: since `Vdot <= 0`, `t |-> V(phi_t x)` is non-increasing, so its limit `L <= V(x)`
exists; continuity of `V` and `phi_{n_k}(x) -> x` give `V(phi_{n_k} x) -> V(x)` along the subsequence,
so `L = V(x)`. A monotone function with limit equal to its value at `0` is constant: `V(phi_t x) = V(x)`
for every `t >= 0`. Hence `Vdot(phi_t x) = d/dt V(phi_t x) = 0` for every `t >= 0`. (3) The set
`Z = {Vdot = 0} cap K` is closed (J-CONT) and contains `G` (take `t = 0` in (2)), so `mu(Z) >= mu(G) =
mu(K)` and, `Z <= K`, `mu(Z) = mu(K)`. A closed conull subset of `K` is `K`. So `Vdot === 0`. `[]`

Theorem 2.2 is the reason there is no "one margin for all trips" from a Lyapunov function. Its two
consequences:

**Corollary 2.3 (the descent form is empty; unconditional).** There is **no** descent certificate of
the floor. *Proof.* A descent certificate gives `A = {V <= c}`: compact, forward-invariant, with
`Vdot <= 0` on `A` and `Vdot < 0` somewhere on `A`, and with `mu(A) > 0` (the open set `{V < c}`
contains `x0` and lies in `A`). Theorem 2.2 gives `Vdot === 0` on `A`. But `Vdot` is continuous
(J-CONT) and `< 0` at one point of `A`, hence `< 0` on an open neighbourhood of that point, a set of
positive measure inside `A`, contradicting `Vdot === 0`. `[]` The program records the truth table
(`a_strict_descent_certificate_is_impossible_at_positive_measure`): the admissible assignments of
`(floor has positive measure, strict descent certificate)` exclude every `D = 1`.

**Corollary 2.4 (a weak Lyapunov function is a first integral).** If `Vdot <= 0` on a compact
forward-invariant `A` of positive measure then `Vdot === 0`, so `V` is kept by the flow on `A`. The
program (`a_weak_lyapunov_function_is_a_first_integral`) records that the admissible set of
`(Vdot <= 0, Vdot === 0)` is exactly `{(0,0), (1,1)}`.

**What Corollary 2.3 rules out, and what it does not.** It rules out *descent*-type certificates
(the standard Lyapunov route) **unconditionally** — no `H_M`, no `C3*`. It does **not** rule out the
pure *enclosure* certificate of form (iii) (round 1's Theorem R), which is a validated box with
`phi_t(A) <= A` and no descent function; that one is ruled out by `H_M` (round 1, Theorem R), not by
Theorem 2.2. Nor does it rule out the
exact-membership certificates of form (i) (the wall) and form (ii) (a torus), whose invariant sets have
measure zero and so escape Theorem 2.2's positive-measure hypothesis. So Theorem 2.2 locates the
Lyapunov mechanism precisely: the strict version is empty, and the weak version is a first integral,
i.e. it lands on the exact / measure-zero route, not on a new one.

## 3. The two-sided barrier: form (i)'s hypersurface cannot be one-sided

**Theorem 3.1 (normal expansion; hand, J-FLUX).** Let `N <= M` be a compact invariant hypersurface
(a closed embedded submanifold, `dim N = 5`, `X` tangent to `N`, two-sided), with a unit normal and
normal coordinate `s`, and write the normal component of the flow as `a(y,s)` in product coordinates
`(y,s) in N x (-e, e)`, with `a(y,0) = 0` (tangency). Put `b(y) = partial_s a(y,0)`. Then, for the flux
measure `mu_N` on `N`, `integral_N b dmu_N = 0`.

*Proof.* `div_M X = 0` (J-LIOU). In a product tubular neighbourhood `div_M X = div_N X_tang +
partial_s a` (J-FLUX). At `s = 0` the normal field is tangent (`a(y,0) = 0`, so its `s = 0` slice is
`X|_N`), giving `div_N(X|_N)(y) = -b(y)`. Integrating over the closed manifold `N` and applying the
divergence theorem (no boundary): `0 = integral_N div_N(X|_N) dmu_N = -integral_N b dmu_N`. `[]`

**Corollary 3.2 (an invariant hypersurface is two-sided).** If `b` is not identically zero it changes
sign (`b` continuous, zero mean), so `N` has both **attracting** (`b < 0`) and **repelling** (`b > 0`)
points. Hence `N` is not a strictly one-sided barrier. The program
(`a_zero_mean_expansion_changes_sign_unless_it_vanishes`) checks the integer shadow: a zero-sum
integer vector that is not identically zero has both a positive and a negative entry (all vectors of
length `<= 6`, entries in `[-3,3]`).

**Corollary 3.3 (form (i)'s object is the two-sided wall).** A **wall** is the frontier of a compact
forward-invariant `A <= Fl` with nonempty interior (round 1, Corollary 2.2; C1 part (b)). It is a
compact invariant hypersurface of `M`. Unless its normal expansion vanishes identically (the flat
case below), Corollary 3.2 makes it two-sided: it has attracting and repelling points, and it is
**not** a strict one-sided barrier. So the "finite-checkable certificate with
interior" that form (i) names is the **wall**, and it exists **iff** `int_M R != empty` (round 1,
Corollary 2.2) — the negation of what form (i) as worded asserts (`int R = empty`). The two-sidedness
shows *why* the one-sided reading cannot rescue the wording: an invariant hypersurface is never a
strict one-sided barrier.

**The flat case (J-FLAT, open).** If `b === 0` on `N`, the linear term of the normal flow vanishes and
the second-order coefficient decides whether a one-sided thin invariant slab exists; if `a` is flat to
all orders at every point (`X f === 0` near `N` for a defining function `f`), then `f` is a local first
integral, hence a global analytic one by analytic continuation, and the classical non-integrability
of the planar three-body problem (Bruns; Tsygvintsev; Morales-Ramis — quoted, not read) excludes it.
Neither the second-order case nor the non-integrability input is settled here; both are the named
`sorry` `the_degenerate_flat_case_of_an_invariant_hypersurface`.

## 4. The cores are not shown to be nested: C3\* gives CK-fat, not H_M

Round 1 called the three forms "three open cores" and left them independent. This round does **not**
show them nested. The nesting `C3* => H_M` would need the wall of `R` to be an invariant **algebraic**
hypersurface, and the wall of `R` is generally **not** semialgebraic, so that step is open (and is the
join J-WALLALG of the list above). What *is* provable, and already known (C4 Step B), is the weaker
relation: both `C3*` and `H_M` imply `CK-fat` — no compact forward-invariant **semialgebraic** set in
`Fl` has nonempty interior.

**Theorem 4.1 (C3\* => CK-fat; hand, from the leaves read).** Assume `C3*`. Then no compact
forward-invariant **semialgebraic** `A <= Fl` has nonempty interior in `M`.

*Proof.* Suppose such an `A` exists. Then `A' = cl(int A)` is compact, forward-invariant,
full-dimensional and semialgebraic, so (C2 Theorem A) its frontier `Z = A' \ int A'` is a nonempty
compact invariant hypersurface of `M` whose Zariski closure is an invariant algebraic hypersurface of
`M`, of dimension `5` (C2 Theorem A(4): the frontier of a **semialgebraic** full-dimensional set has
dimension `5`, and so does its Zariski closure, by the semialgebraic dimension fact J2). `C3*` says
every invariant algebraic subvariety of the fibre of dimension `<= 5` lies in `Fam`, of dimension
`<= 4` in the 6-manifold `M` (leaf C3: "M carries no flow-invariant algebraic hypersurface").
Contradiction. `[]` This is C4 Step B; the program records it in
`c3_star_gives_ck_fat_but_does_not_force_herman_for_the_slice`.

**The nesting `C3* => H_M` is open, and the first draft of this round wrongly claimed it.** The step
from `C3*` to `int_M R = empty` needs the wall of `R` to be an invariant algebraic hypersurface of
dimension `5`. A wall exists iff `int_M R != empty` (round-1 Corollary 2.2 = herman-wall Corollary
2.3), and it is the frontier of `R` (or of `cl(int R)`), which is in general **not semialgebraic**
(herman-wall section 4: `R` is built from KAM tori and their closures). C2 Theorem A(4) gives the
Zariski-closure-dimension conclusion only for the frontier of a **semialgebraic** set; for a
non-semialgebraic frontier the Zariski closure can have dimension `6 = dim M`, and then `C3*` (which
classifies only dimension `<= 5`) does not apply. So `C3* => H_M` is **not** a consequence of the
leaves read. The program's corrected truth table
(`c3_star_gives_ck_fat_but_does_not_force_herman_for_the_slice`) shows an admissible model with
`C3* = 1` and `H_M = 0` (no invariant algebraic hypersurface, but a wall whose Zariski closure is all
of `M`), so the implication is not forced.

**Corollary 4.2 (what the cores are).** `CK-fat` is the common consequence of the two named cores:
`H_M => CK-fat` unconditionally (herman-wall Lemma 2.6), and `C3* => CK-fat` (Theorem 4.1, = C4
Step B). The cores `H_M` (= form (i) = form (iii).robust) and `C3*` (= form (iii).class-K) are both
sufficient for `CK-fat`; they are **not** shown to be nested, and `P` (form (ii)'s anchor) is separate
again. Round 1's "three open cores" is at best "two cores of unproven relation, plus one pivot".

## 5. Where the forms stand

| Form / object | What it is, exactly | Status |
| --- | --- | --- |
| (i) compact invariant hypersurface inside `{diam <= S1}` | the wall of `R`, a **two-sided** (zero-mean) barrier (Cor. 3.3); exists iff `not H_M` (Cor. 2.2) | open core `H_M`; form (i) as worded false (wrong direction) |
| (i') Lyapunov / descent function | sublevel region with `Vdot <= 0`, `Vdot < 0` somewhere | **empty unconditionally** (Cor. 2.3); weak case is a first integral (Cor. 2.4) |
| (ii) 3-dof a posteriori KAM + rational point on the torus | an anchored analytic 3-torus through `x0`; necessarily non-robust (round 1, dim count; c1-c3) | open input: KAM-flow theorem + anchor `= P` |
| (iii) robust finite invariance | (a) descent/barrier: `Vdot <= 0`, strict | **(a) empty unconditionally** (Cor. 2.3) |
| | (b) pure finite enclosure (validated box) | (b) `H_M => none` (round 1, Theorem R); `not H_M` does not force one (Remark 4.3) |
| | (c) class-K (semialgebraic) certificate | (c) under `C3*`: `<=> homographic` (round 1; C4 Thm 1, 2); in particular `C3* => CK-fat` (Thm 4.1) |

The named residues are `H_M` (= (i) = (iii).robust) and `C3*` (= (iii).class-K), plus the
incomparable arithmetic pivot `P` ((ii)). Both `H_M` and `C3*` imply `CK-fat` (Theorem 4.1 and
herman-wall Lemma 2.6); **no** relation between the two cores is proved — the nesting `C3* => H_M`
was withdrawn (section 4, join J-WALLALG). The descent row (i')/(iii).(a) is the one that is now
closed, and it is the part the lemma's strategy names as the "Lyapunov function". So the strict
invariant-region form is settled, and the surviving open content of the lemma is the exact,
measure-zero route: the wall (= `H_M`, form (i)), the analytic torus (= `P`, form (ii)), and the
semialgebraic certificate (= `C3*`, form (iii).class-K).

**What moved, honestly.**

* **New:** the Descent Theorem (Cor. 2.3, 2.4) closes the Lyapunov / descent form unconditionally; the
  normal-expansion lemma (Cor. 3.2, 3.3) makes form (i)'s object two-sided and hence the wall.
* **Corrected, not new:** `C3* => CK-fat` (Thm 4.1) is C4 Step B, restated. The earlier draft's
  claimed nesting `C3* ==> H_M` was **wrong** (it applied a semialgebraic-only lemma, C2 Theorem
  A(4), to the non-semialgebraic wall of `R`) and is withdrawn to the open join J-WALLALG.
* **Not moved:** no form is proved. `H_M`, `C3*`, `P`, and form (ii)'s two inputs are open. No rational
  start is decided. `spin_floor_for_all_time` and `is_kind_O_empty_in_case_II` are untouched.

## 6. Sub-lemmas (program names)

Proved (exact; no `sorry`):

1. `volume_kept_bijection_and_non_increasing_function_are_constant` — the finite toy of the Descent
   Theorem (Theorem 2.1).
2. `a_strict_descent_certificate_is_impossible_at_positive_measure` — the truth table of
   Corollary 2.3.
3. `a_weak_lyapunov_function_is_a_first_integral` — Corollary 2.4.
4. `a_zero_mean_expansion_changes_sign_unless_it_vanishes` — the integer shadow of Corollary 3.2.
5. `an_invariant_hypersurface_is_never_a_one_sided_barrier` — the truth table of Corollary 3.3.
6. `c3_star_gives_ck_fat_but_does_not_force_herman_for_the_slice` — the corrected truth table of
   Theorem 4.1 and the open nesting, over all admissible models.
7. `the_forms_carry_two_cores_and_a_pivot_not_proven_nested` — the count of section 5.

Named `sorry`s (what `--sorries` lists):

1. `a_compact_floored_set_has_no_strictly_descending_function` — the real Descent Theorem (J-REC
   Poincaré recurrence + J-LIOU Liouville; the finite toy (1) is its counting shadow).
2. `a_compact_invariant_hypersurface_has_zero_mean_normal_expansion` — Theorem 3.1 (J-FLUX: the flux
   measure and the divergence theorem; the toy (4) is its integer shadow).
3. `the_degenerate_flat_case_of_an_invariant_hypersurface` — the flat case `b === 0` (J-FLAT; the
   second-order slab, or non-integrability via Bruns / Tsygvintsev / Morales-Ramis).
4. `the_wall_of_the_floored_set_is_an_invariant_algebraic_hypersurface` (J-WALLALG, the missing step
   of the withdrawn nesting `C3* => H_M`; the wall of `R` need not be semialgebraic, so C2 Theorem
   A(4) does not apply; open).
5. `a_nonhomographic_rational_floored_start_needs_no_class_K_certificate` — kept from round 1
   (`C3*` + C4; the residual is Statement P).
6. `the_three_dof_a_posteriori_kam_theorem_and_a_rational_anchor` — kept from round 1 (form (ii)'s
   two open inputs).

Assembly: `the_invariant_region_forms_reduction_round_two` waits on all six.

## 7. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-invariant-region-forms.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-invariant-region-forms.chem.py
```

The first prints the `@main` line

```text
invariant-region forms, round 2: descent certificates are empty unconditionally; an invariant
hypersurface is a two-sided barrier; C3* gives CK-fat but does not force Herman-for-the-slice
```

and reports `not finished (14 theorems; resting 7 on sorry)`, with no false step. The second lists the
six named `sorry`s of section 6 (plus the assembly theorem that waits on them). The full test suite,
`ruff`, and `--sorries` on `general_theorem.chem.py` were **not** run (deferred to the final judge, as
the fleet instructs). No other file was edited; subtree H was not touched; nothing was committed.
