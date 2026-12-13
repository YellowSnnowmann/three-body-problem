# b4-m2-transfers-c4-classk-barrier

Group `m2-transfers`, covering inventory residuals **m2-transfers-r2** (M2 node; finitely many
changes / a class-K certificate) and **m2-transfers-r6** (the 183 ungated levels). Serves node M2 of
[LEAF_B.md](../../LEAF_B.md). Kind: impossibility (conditional), plus exact arithmetic. Program:
[b4-m2-transfers-c4-classk-barrier.chem.py](b4-m2-transfers-c4-classk-barrier.chem.py)
(23 theorems; `--sorries` lists 7 named `sorry`s, below).

**Status: proved-conditional.** The barrier itself is **imported**, not re-derived: it is CK,
Theorem 4 of the sibling leaf
[b4-s2-tail-ck-from-c3star](b4-s2-tail-ck-from-c3star.md), which proves CK from **C3\*-inv**
(leaf `b4-s2-tail-c3-star-inv`), strictly weaker than the full C3\* of leaf `c5-s2tail-C3`. The one
open hypothesis is C3\*-inv. `strict_closed` is **false**: C3\*-inv is open (it contains Moeckel's
unequal-mass partially-rigid-motion problem), and J1 (Liouville), J2 (Bochnak-Coste-Roy), J4
(Step Z) and J-CC (Euler/Lagrange/Moulton) are named `sorry`s. Nothing here closes M2.

**What this leaf changes from the previous attempt.** The previous attempt re-ran C4's fat/thin
split on the full C3\* and left the if-direction resting on a not-read Kepler join (J5 of leaf C4,
not the rotation saturation J5 of the sibling). This
version

1. **imports CK** from the sibling (so it needs only C3\*-inv, never C3-rot or full C3\*) instead of
   repeating the split;
2. **proves the if-direction unconditionally** (every homographic start in the floored set has an
   explicit class-K certificate), with the Kepler apsis bound derived from Lagrange's identity
   checked exactly — no J5;
3. **proves the arithmetic exactly** (Euler quintic identity; no rational Euler root for
   `(1,2,3)` over all six orderings; no rational equilateral triangle; the reflection and half-turn
   facts);
4. states the barrier as an **equivalence with the failure of C3\*-inv** (a precise obstruction) and
   gives the M2 reading of r2 and r6.

## Sources, and whether they were read

| Source | Used for | Read? |
| --- | --- | --- |
| [b4-s2-tail-ck-from-c3star](b4-s2-tail-ck-from-c3star.md) and its program | CK (Theorem 4), the saturation and Step Z devices, the join J3 = Theorem D of C2 | **read in full**; its `--sorries` **re-run** (not the full program). Its own `--sorries` lists C3\*-inv, HS, Org-C3\*-inv, J1, J2, J3, J4, J5, J7, J8, J9, and the compact dimension-two curve case. |
| [b4-s2-tail-c3-star-inv](b4-s2-tail-c3-star-inv.md) | the exact statement of C3\*-inv; that it contains Moeckel's unequal-mass problem | **read** (head and statement). |
| [c5-s2tail-C4](c5-s2tail-C4-class-K-certificates-force-a-classical-family.md) and its program | class K (K1-K3), the setting `M`, `Fl`, `R`; the classical-family table; the `(19, 38, 230)` exact Euler certificate | **read in full**; the program was **run** (24 theorems, resting 14 on sorry). |
| [c5-s2tail-C3](c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.md) | Step Z; the family dimension table; C3\* and C3\*-inv | **read**. |
| [c5-s2tail-C2](c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md) | Theorem D (no compact open-and-closed piece of `M`), the join J3 | **read** (statement and Theorem D). |
| [CORE-c5-s2tail](CORE-c5-s2tail.md) | the strategy-C verdict; statement P | **read in full**. |
| [c5-s2tail-C5](c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md) | the explicit rational start `x0`, its `Pi_1` floor, the "measure and topology cannot close it" section | **read** (head and section 5); the program not re-run. |
| [b4-m2-transfers-c1-source-gate](b4-m2-transfers-c1-source-gate.md), [b4-m2-transfers-a4-gate-mechanics](b4-m2-transfers-a4-gate-mechanics.md) | the note-107 gate is an exact arithmetic predicate; r6; the 195-start split | **read**. |
| [b4-m2-transfers-independent-gate-census](b4-m2-transfers-independent-gate-census.chem.py) | the count `ungated 183` | **re-run**: prints `ungated 183`. |
| [b4-m2-transfers-c2-finite-changes-rational](b4-m2-transfers-c2-finite-changes-rational.md) | the sibling that reads the class-K barrier into F; the explicit ungated instance | **read in full**. |
| Bochnak-Coste-Roy, *Real Algebraic Geometry* | J2 | **not read**; named `sorry`. |
| Euler, Lagrange, Moulton (central configurations) | J-CC | classical, **not read**; named `sorry`. |
| Moeckel 2025 (partially rigid motions) | only that C3\*-inv is hard | **abstract only**, as quoted in leaf C3. Nothing rests on it. |
| Herman ICM 1998; GMPS; Fejoz; Zhao | only as quoted in the C-leaves | **not read**. Nothing rests on them. |

No float is used in any decision. The census uses floats only to draw the starts, as the original
does.

## 1. Setting, class K, and the two hypotheses

Planar, `G = 1`, positive rational masses, centre of mass at rest. Extended variables
`(q, v, rho)` with `rho_ab = 1/r_ab`; the field is polynomial. For a regular fibre
`M = M_{E0,L0} = {E = E0 < 0, L = L0 != 0}` (regular value, so `M` is a smooth 6-manifold) and
rational `d, S1`, put

    Fl = Fl(d, S1) = {every gap >= d, diameter <= S1} in M,
    R  = R(d, S1) = {x in M : phi_t(x) in Fl for all t >= 0}.

**Class K** (leaf C4, read). A class-K certificate for `x0` in `M` is a pair `(A, T)` with

* **K1.** `A` in `M` is closed, semialgebraic in `(q, v, rho)`, and `A` lies in `Fl` (hence compact,
  since `Fl` is bounded and closed);
* **K2.** `A` is forward invariant: `phi_t(A)` lies in `A` for `t >= 0`;
* **K3.** `T >= 0`, the flow of `x0` is validated on `[0, T]` with the orbit in `Fl`, and
  `phi_T(x0)` lies in `A` (open mode by an enclosure box, or exact mode by exact equations at a
  rational point).

Then `x0` is in `R`. A finite union of semialgebraic sets is semialgebraic, so unions are included.

**H = the homographic set.** States `q_a = z c_a`, `v_a = w c_a` on `M`, `c` a central configuration
of the masses, `z, w` complex. `H` is the finite union of the `H_c` over the central configurations
`c`. On `M`, `dim H <= 2` (leaf C3 table).

**Hypothesis C3\*-inv** (open; leaf `b4-s2-tail-c3-star-inv`). Every irreducible real algebraic
subset `Z` of `M` that is rotation invariant, flow invariant and of dimension `<= 5` lies in
`Fam = collinear U mirror-isosceles U homographic`. This is **strictly weaker** than the full C3\*
of leaf C3: C3\* iff C3\*-inv and C3-rot (leaf C3 section 5), and the barrier needs only the
rotation-invariant half. For `L0 != 0`, `Fam ∩ M = H` (section 2 below).

**The imported CK** (sibling `b4-s2-tail-ck-from-c3star`, Theorem 4; its own joins J1, J2, J3, J4,
J5 on the C3\*-inv route — J8 belongs only to the stronger Org-C3\*-inv route, which this leaf does
not use). Under C3\*-inv: **every compact forward-invariant semialgebraic `A <= Fl` lies in `H`.**
The sibling proves this by saturating `A` under the rotation (a compact floored set has dimension
`<= 5` after saturation or is fat, and fatness is excluded by the boundary argument using J1, J2,
J3, J4 and J5; J8 belongs only to the Org-C3\*-inv route). We do not repeat that argument; we use it as a black box, and its only open
input is C3\*-inv.

## 2. For `L0 != 0` the classical families reduce to the homographic ones

A reflection of the plane flips `L` (program, exact polynomial identity: `L(sigma z, sigma w) =
-L(z, w)`), so collinear data and mirror-isosceles data have `L = 0` and miss a fibre with
`L0 != 0`. An orientation-preserving symmetry is a rotation composed with a permutation of equal
masses. If the permutation is the identity and the rotation is not, its fixed set is total
collision. If it is a swap, the rotation is a half turn and the third body sits at the centre: body
3 feels no force, and body 1 feels `-(m/4 + m_3) q_1/|q_1|^3` (program: `|q_2 - q_1|^2 = 4|q_1|^2`
exactly, and the coefficients `m * 2 * (1/2)^3 = m/4`), a Kepler problem: the symmetric **Euler
homographic** motion. If it is a 3-cycle (equal masses), the shape is equilateral, the **Lagrange**
homographic motion. So for `L0 != 0`, `Fam ∩ M = H`. This is the hand count of leaf C4 section 2,
read; the two algebraic checks are in the program.

## 3. The if direction: unconditional

**Theorem 1 (if; no open input).** Every homographic state `x0` in `R(d, S1)` has a class-K
certificate. For a rational `x0` the membership test is exact at `T = 0`.

*Proof.* Let `x0` be homographic with central configuration `c`: `q_a = z c_a`, `v_a = w c_a`, with
`E0 = I(c) e0 < 0`, `L0 = I(c) l0 != 0`, `e0 = |w|^2/2 - lambda s`, `l0 = Im(conj(z) w)`,
`lambda = U(c)/I(c) > 0`. Put

    A = {q_a = z c_a, v_a = w c_a, rho_ab = s/|c_a - c_b|, s^2 |z|^2 = 1, s > 0,
         |w|^2/2 - lambda s = e0, Im(conj(z) w) = l0}.

* **K1 (semialgebraic).** `c` is fixed; the equations `q_a = z c_a` are linear in `z = z_1 + i z_2`
  and eliminate it, and the rest are polynomial in `(q, v, rho)`; the only inequality is `s > 0`.
* **K2 (forward invariant).** For `q_a = z c_a` the Newton accelerations are `-lambda z c_a/|z|^3`
  (the scaled-and-turned central configuration feels the Kepler force: hand, checked at exact data
  in the sibling C4 program), so
  `q = z(t) c` solves Newton iff `z'' = -lambda z/|z|^3`. Along the extended field `z' = w`,
  `w' = -lambda s^3 z`, `s' = -s^3 (z . w)` the energy `e` and the spin `l` are kept (program: exact
  polynomial identities), so `A` is forward invariant.
* **K3 (membership).** At `T = 0` the equations hold exactly at the rational point `x0` (exact
  mode).
* **Compact and inside `Fl`.** By Lagrange's identity `|z|^2|w|^2 = (z . w)^2 + (z x w)^2`
  (program, exact) one gets `e0 |z|^2 + lambda |z| - l0^2/2 = (z . w)^2/2 >= 0` (the `lambda|z|`
  terms cancel). The right side is `>= 0`, the left is a downward parabola in `|z|` with
  `e0 < 0`, `l0 != 0`, so its two roots are positive: `0 < r_- <= |z| <= r_+`. **Hand apsis step.**
  From `(r r')^2 = 2 q(r)` with `q(r) = e0 r^2 + lambda r - l0^2/2`, `q > 0` on `(r_-, r_+)` and
  `q(r_\pm) = 0`, the radius runs monotonically outward on `(r_-, r_+)` and turns at `r_+` (where
  `q` changes sign), so the orbit attains both apsides in finite time; hence `r_-` and `r_+` are the
  minimum and maximum of `|z|` on the orbit. So `|z| <= r_+` and `|w|^2 = 2(e0 + lambda/|z|) <=
  2(e0 + lambda/r_-)`: `A` is bounded and closed, hence compact. Since `x0` is in `R`, its orbit
  keeps every gap `>= d` and the diameter `<= S1`; the gaps are `|z| |c_a - c_b|`, so
  `r_- min_{a!=b}|c_a - c_b| >= d` and `r_+ max_{a!=b}|c_a - c_b| <= S1`. Therefore `A <= Fl`. []

The hand apsis step is elementary and complete; the only classical input is the homographic
reduction (a one-line computation, checked at exact data in the sibling C4 program). No `sorry` is
used.

## 4. The only-if direction: through the imported CK

**Theorem 2 (only if; C3\*-inv via CK).** Let `L0 != 0`, `E0 < 0`, `(E0, L0)` regular. If `(A, T)`
is a class-K certificate for `x0`, then `A` lies in `H`; hence `phi_T(x0)` is homographic, and so is
`x0`.

*Proof.* By K1, `A` is closed, semialgebraic and inside the compact `Fl`, hence compact; by K2 it
is forward invariant. So the imported CK applies: `A <= H`. Then `phi_T(x0)` is in `A`, so it lies
in `H_c` for some central configuration `c`. The set `H_c` is compact (section 3) and flow
invariant **both ways** (`H_c` is the apsidal torus of the Kepler reduction, on which the flow is a
bijection), so `x0 = phi_{-T}(phi_T(x0))` lies in `H_c`: `x0` is homographic. []

## 5. The equivalence, and the precise obstruction

**Theorem 3 (equivalence).** For `x0` in `R(d, S1)`: `x0` has a class-K certificate **iff** `x0` is
homographic. Conditional on C3\*-inv (and the joins).

*Proof.* Theorem 1 gives the if direction with no open input; Theorem 2 gives the only-if
direction. []

**Corollary 3.1 (what a semialgebraic method decides).** Under C3\*-inv, every class-K certificate
set lies in `H`; equivalently, no compact forward-invariant semialgebraic subset of `Fl` contains a
non-homographic start. So the class-K / semialgebraic invariant-set method decides exactly the
homographic starts.

**Theorem 4 (precise obstruction).** Let (a) and (b) be

* (a) some non-homographic `x0` in `M` has a class-K certificate for some `(d, S1)`;
* (b) some compact forward-invariant semialgebraic `A <= Fl` lies off `H`.

Then (a) `<=>` (b), and (b) implies that C3\*-inv fails; equivalently, C3\*-inv implies `not (a)`.

*Proof.* (a) `<=>` (b): K1-K2 make a class-K certificate exactly a compact forward-invariant
semialgebraic set in `Fl` (K3 is a membership condition), and a class-K certificate for a
non-homographic `x0` requires such a set to meet `x0` off `H`; conversely a set in (b) certifies any
of its non-homographic points. `(b) => not C3*-inv` is the contrapositive of the sibling's CK
(`C3*-inv => not (b)`). []

So the barrier's exact content is the single statement CK (`not (b)`); C3\*-inv is a **sufficient**
input for it, not an equivalent one. Theorem 4 is the obstruction the fleet needs: **a semialgebraic
invariant-set method cannot complete the ungated levels unless C3\*-inv fails, or every rational
start with an all-time floor is homographic.** It isolates the part of C3\* the barrier uses — the
compact-floored statement CK, implied by C3\*-inv — and does not need C3-rot.

## 6. Rational starts, and masses `(1, 2, 3)`

**Lemma 5 (rational homographic states are Euler with a rational ratio).** Let `x0` be a rational
homographic state with `E0 < 0`, `L0 != 0`. Then its central configuration is Euler, and the ratio
of its two consecutive gaps is rational.

*Proof.* The actual positions `q_a = z c_a` are rational and similar to `c`, so they are a central
configuration of the same type (similarity preserves the central-configuration condition). By J-CC
the only central configurations are the three Euler collinear ones and the Lagrange equilateral
ones. Lagrange is impossible: the actual rational positions would be the vertices of an equilateral
triangle. **Lemma 6** says a rational equilateral triangle does not exist, so it is Euler; the
consecutive-gap ratio is invariant under similarity, hence rational. []

**Lemma 6 (no rational equilateral triangle; exact).** Normalise a rational equilateral triangle by
a rational similarity so one side is `(0, 0)` to `(1, 0)`. A third vertex `(x, y)` satisfies
`x^2 + y^2 = 1` and `(x-1)^2 + y^2 = 1`; subtracting gives `2x - 1 = 0`, so `x = 1/2` and
`y^2 = 3/4`. A rational `y` would make `3 = (2y)^2` a rational square. The program checks the
residue lemma `3 | p^2 => 3 | p` (`a^2 + b^2 = 0 mod 3` forces `a = b = 0 mod 3`); the descent
`p = 3p'`, `q^2 = 3p'^2`, `3 | q`, against `gcd(p, q) = 1`, is the hand step. So no rational `y`.

**Lemma 7 (the Euler quintic test; exact).** Bodies at `0, 1, 1 + x` with masses `m1, m2, m3` form
a collinear central configuration iff the Euler quintic

    Q(x) = (m1+m2) x^5 + (3m1+2m2) x^4 + (3m1+m2) x^3 - (m2+3m3) x^2 - (2m2+3m3) x - (m2+m3)

vanishes. The program proves the polynomial identity `x^2 (1+x)^2 D0(x) = -Q(x)` exactly (the
central-configuration condition is `D0 = (a2-a1)(1+x) - (a3-a1) = 0`), for the three mass-basis
vectors, which determines it for all masses since it is linear in the masses. For masses `(1, 2, 3)`
the program tests **all six orderings** of the masses at the three places by the rational-root
theorem (`p | constant term`, `q | leading coefficient`): none has a positive rational root. Hence
no rational collinear central configuration exists for these masses.

**Theorem 8 (masses `(1, 2, 3)`).** Every rational start with `E0 < 0`, `L0 != 0` for masses
`(1, 2, 3)` is **non-homographic** (unconditional modulo the classical J-CC used in Lemma 5).
Hence, under C3\*-inv, **no rational start with
`L0 != 0` has a class-K certificate**.

*Proof.* By Lemma 5 a rational homographic state is Euler with a rational ratio `x`; by Lemma 7 no
such `x` exists for `(1, 2, 3)`. The second sentence is Theorem 3. []

The arithmetic half (Lemmas 6 and 7) is exact and unconditional; the non-homographic half of
Theorem 8 uses J-CC (the classical Euler/Lagrange/Moulton classification, a named `sorry`); only
the class-K conclusion needs C3\*-inv.

## 7. The M2 consequence: r2 and r6

**r6 (the 183 ungated levels).** The note-107 gate is an exact arithmetic predicate in
`(masses, W, L^2)` (leaf `b4-m2-transfers-c1-source-gate`, read; `b4-m2-transfers-a4-gate-mechanics`
re-derives it with no `sorry`). The census (program re-run) decides all 195 residual starts: 12
gated (26 cases), 0 frozen at the floor `d = 1/1000`, and **183 ungated**. On each ungated level the
gate fails for every middle body and every real `t` in `(0, 1)`, always at the large-`y` test
`y = 1 + h`; this is a certified failure of the gate, not a sampling gap. A gate failure is a
failing arithmetic test: it is **not** a proof that a change of the nearest pair occurs, and **not**
a proof that none occurs. The dynamics on the 183 levels is untouched by the census.

**r2 (finite changes / a class-K certificate).** M2 must carry one common margin across every change
of the nearest pair, or rule the changes out. Under NOHIT and no final departure, a common margin is
equivalent to a bounded turn radius, hence to a bounded diameter (leaf B4/B5, `b4-m2-transfers-*`,
read), i.e. to `R(d, S1)` being nonempty for suitable `d, S1`. So a class-K certificate for the
start is one sufficient route to r2.

**Theorem 9 (M2 barrier on an ungated level).** Assume C3\*-inv. Fix one of the 183 ungated levels
with its masses, `W`, `L^2`, and the floor `d`, and let `x0` be a rational start of the level lying
in `R(d, S1)`.

* If `x0` is homographic, class K certifies its tail (Theorem 1): the homographic set of its central
  configuration on its fibre is a compact semialgebraic invariant set inside `Fl`, with exact
  membership at `T = 0`.
* If `x0` is non-homographic, **no class-K certificate exists** (Theorem 2). So any certificate of
  its all-time floor built on a compact semialgebraic forward-invariant set in `Fl` — the class-K
  form — is impossible.

For masses `(1, 2, 3)` every rational start with `L0 != 0` is non-homographic (Theorem 8), so **no
rational start on any level has a class-K certificate at all** for those masses. Hence M2 on an
ungated level is met only in one of two ways:

* **(alpha)** an exact predicate on the start data proves that **no** change of the nearest pair
  occurs on the level (a finer, shape-aware arithmetic gate than note 107's). Then M2 is vacuous
  there and the level reduces to M1 for one fixed pair. The note-107 gate does not supply this
  (census); a sharper gate might, and is a new argument.
* **(beta)** the margin is carried across changes for all time by a certificate outside class K
  (its invariant object is not semialgebraic in `(q, v, rho)`), for example an analytic invariant
  torus through `x0` (`c5-s2tail-C5`, section 5).

The logical residue is statement P of `CORE-c5-s2tail`: whether a rational non-homographic start in
`R` exists on an ungated level is **open**. `c5-s2tail-C5`'s explicit hierarchical start is one
candidate; its all-time floor is the `Pi_1` statement `P(x0)`, and the float run to `t = 10^5` is a
guess, not a proof. So this lemma does not decide any of the 183 levels; it locates exactly what a
semialgebraic method can and cannot do on them.

## 8. What is shown, and what is not

| Piece | Status |
| --- | --- |
| Theorem 1: every homographic start in `Fl` has an explicit class-K certificate | **proved** (program: Lagrange identity, Kepler conservation; hand: the apsis line) |
| Theorem 2: a class-K certificate forces a homographic start | conditional on C3\*-inv, via the imported CK |
| Theorem 3: for `x0` in `R`, class K iff homographic | conditional on C3\*-inv |
| Theorem 4: a class-K certificate off `H` exists iff a compact floored semialgebraic trap off `H` does, and that implies `not C3*-inv` | proved (unconditional) |
| Lemmas 6, 7: no rational equilateral triangle; Euler quintic identity and no rational root for `(1, 2, 3)` | **proved exactly** by the program (all six orderings) |
| Theorem 8: no rational `(1, 2, 3)` start with `L0 != 0` has a class-K certificate | non-homographic half unconditional modulo J-CC; class-K half conditional on C3\*-inv |
| Census: 12 gated, 183 ungated, 0 frozen at `d = 1/1000` | **re-run exactly** |
| Theorem 9: M2 dichotomy on an ungated level | conditional on C3\*-inv and on the census join |
| Existence of a non-homographic rational start in `R` on an ungated level | **open** (statement P) |

No leaf closes M2, and no rational start is decided either way. This is a structural fact about the
certificate class, not a step toward deciding an orbit.

## 9. Joins made only by reading

| Join | Content | Status |
| --- | --- | --- |
| C3\*-inv | Every rotation-invariant invariant subvariety of `M` of `dim <= 5` lies in `Fam`. | **open** (`b4-s2-tail-c3-star-inv`) |
| CK | Every compact forward-invariant semialgebraic `A <= Fl` lies in `H`. | cited from `b4-s2-tail-ck-from-c3star`, Theorem 4 (read); proved there from C3\*-inv with J1, J2, J3, J4, J5 (J8 only on the Org-C3\*-inv route) |
| J1 | Liouville: `A' = cl int A` of a compact forward-invariant set is invariant both ways. | hand (textbook); `sorry` |
| J2 | Semialgebraic dimension and closure facts (BCR). | **not read**; `sorry` |
| J4 | Step Z: the Zariski closure of a forward-invariant set is invariant both ways. | hand (leaf C3 section 2); `sorry` |
| J-CC | The only central configurations of three bodies are the Euler and Lagrange ones. | classical, **not read**; `sorry` |
| J-gate | The census and the exact note-107 gate on the 183 ungated levels. | census **re-run**; `sorry` |
| J3 | No compact open-and-closed piece of `M`. | **not a new input**: Theorem D of leaf C2, inside CK |

The hand apsis step (section 3) and the descent behind Lemma 6 are hand proofs, written out, and are
not `sorry`s: the program cannot check an argument about all `t`, but the argument is shown. The
both-ways invariance of `H_c` (section 4) is likewise hand: the apsis step makes `H_c` compact, and
the flow is a bijection on a compact invariant level, so `phi_{-T}` maps `H_c` to `H_c`. The
`lambda|z|` cancellation and the Euler-quintic identity are exact polynomial identities, checked.

## 10. Program sub-lemmas and checks

Exact checks (all pass, no `sorry`):

1. `the_euler_quintic_is_the_collinear_central_configuration_condition`
2. `masses_1_2_3_have_no_rational_euler_configuration` (all six orderings)
3. `lagranges_identity_is_a_polynomial_identity`
4. `the_kepler_reduction_keeps_energy_and_spin`
5. `a_reflection_flips_the_spin`
6. `the_half_turn_with_a_swap_gives_a_kepler_problem`
7. `squares_mod_three_leave_only_zero_zero`
8. `three_is_not_a_square_over_the_rationals`
9. `an_equilateral_triangle_has_no_rational_vertices`
10. `homographic_states_of_one_central_configuration_are_invariant_both_ways`
11. `every_homographic_start_in_the_floored_set_has_a_class_K_certificate`

Named `sorry`s (7): `C3_star_inv_...` (open), `CK_...` (cited),
`J1_liouville_...`, `J2_semialgebraic_dimension_facts`, `J4_step_Z_...`,
`J_CC_the_only_central_configurations_of_three_bodies`, `J_gate_the_census_and_the_note_107_gate`.

Assembly theorems (each rests on the `sorry`s above; `--sorries` lists them as waiting):
`class_K_certificate_forces_a_homographic_start`,
`class_K_iff_homographic_for_starts_in_the_floored_set`,
`masses_1_2_3_have_no_rational_homographic_state_with_spin`,
`masses_1_2_3_no_rational_start_has_a_class_K_certificate`,
`the_ungated_levels_need_a_finer_gate_or_a_non_class_K_certificate`.

## 11. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-c4-classk-barrier.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-c4-classk-barrier.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-c4-classk-barrier.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-c4-classk-barrier.chem.py
```

Results:

* `chemlean`: `not finished (23 theorems; resting 12 on sorry)`, exit 0; `@main` prints "the class-K
  barrier for M2: under C3\*-inv, class K certifies exactly the homographic starts; for masses
  (1, 2, 3) no rational spinning start has one; the 183 ungated levels need a finer arithmetic gate
  or a certificate outside class K."
* `--sorries`: lists the 7 named `sorry`s above.
* `ruff check`: all checks passed; `ruff format --check`: already formatted.
* The census, run separately: `counts h=1: gate 26 on 12 starts (7 full, 5 part), neither 559,
  ungated 183, frozen 0`.
* `general_theorem.chem.py`, the full test suite and `--sorries` on it are left to the final judge,
  by instruction.

**Strict closure: not reached.** `status = proved-conditional`, `strict_closed = false`. C3\*-inv is
open; J1, J2, J4, J-CC are named `sorry`s (textbook, hand or not read); J-gate is a read-and-rerun
census join. The if-direction and the arithmetic of Theorem 8 are exact and unconditional; the
non-homographic half of Theorem 8 also uses J-CC, a classical named `sorry`.
