# b4-s2-tail-b4-algebraic-c1-no-trap: C1-N, the no-trap theorem for the compact tail

Serves node S2, strategy C (which finite certificates of the compact tail can exist).
Residual `s2-tail-r47`. Program: `b4-s2-tail-b4-algebraic-c1-no-trap.chem.py`
(`uv run chemlean`, then `--sorries`). It runs clean: 22 theorems, 6 named `sorry`s, 10 theorems
resting on `sorry`. Supersedes the no-trap part of `c5-s2tail-C1-weak-semialgebraic-barriers-are-whole-orbits`
and sharpens its single open input from C3\* to the strictly weaker Org-C3 (section 5).

**Status: proved-conditional.** C1-N is proved from one open hypothesis, **Org-C3** (section 5),
plus classical joins. Org-C3 is at most C3\* of leaf `c5-s2tail-C3` and is strictly weaker: C3\*
carries no containment hypothesis. The no-family-trap half (NT) is unconditional up to the
classical fact J7. The general Liouville-plus-semialgebraic assertion is **false** (Duffing,
section 3). No node closes: Org-C3 is open and contains the curve case of the figure-eight
transcendence question (leaf C3, section 7).

## 1. Setting, and the statement C1-N

Planar, `G = 1`, rational masses `m_a > 0`. Extended variables `(q, p, rho_ab = 1/|q_a - q_b|)`
make the field `X` polynomial and the phase space the invariant variety `V = {R_ab := rho_ab^2
|q_ab|^2 - 1 = 0}` (checked as identities in leaf C2, P1 to P3). The **fibre**
`M = M_{h,c} = V cap {E = h, L = c, centre of mass at rest at the origin}` is smooth of dimension 6
at a regular value, `h < 0`. `gmin` is the least mutual distance, `d > 0`, and
`Fam = collinear U mirror-isosceles U homographic` is the union of the classical families (leaf C3,
section 1). A **trap** is a compact forward-invariant semialgebraic set that is not invariant
backward.

> **C1-N.** Let `T ⊆ M cap {gmin >= d}` be compact, semialgebraic, and forward invariant
> (`phi_t(T) ⊆ T` for `t >= 0`).
> (N) If `T` has empty interior in `M`, then `phi_t(T) = T` for all `t`.
> (NT) If `T ⊆ Fam`, then `T` is a finite union of whole periodic orbits; in particular
> `phi_t(T) = T` for all `t`.

C1-N is the actual no-trap statement class K needs: it is stated on the fibre `M`, with the floor
`gmin >= d`, and with no strictness on the semialgebraic set. It is not the general claim
"semialgebraic + Liouville + interior implies invariant both ways", which section 3 refutes.

## 2. The lemmas, their hypotheses and their dependencies

Each lemma is either proved by hand here (with exact checks in the program) or is a named join or
open input.

| ID | Statement | Needs |
| --- | --- | --- |
| L-T | (abstract Liouville step) compact `T`, `phi_t(T) ⊆ T`, a finite flow-invariant measure positive on relatively open sets, `=> phi_t(T) = T`. | J1, J6 |
| L-Z | (Zariski closure) for `T` forward invariant, `I(T)` is `X`-stable and `V(T)` is invariant both ways. | J2, J6 |
| L-C | the irreducible components of an invariant algebraic set are invariant. | L-Z, J2 |
| L-Dim | a semialgebraic `T` with empty interior in `M` has `dim V(T) <= 5 < dim M`. | J2 |
| L-D | (Theorem D, from leaf C2) `M` has no nonempty compact open-and-closed subset off collisions. | hand + exact, J2 |
| L-F | (families carry no trap) `T ⊆ M cap {gmin >= d} cap Fam`, compact forward invariant `=> T` is a union of whole periodic orbits. | exact checks, J7 |
| L-N | (N) the empty-interior statement. | L-Z, L-C, L-Dim, **Org-C3**, L-F |
| L-Fat | (companion) a compact forward-invariant `T` with nonempty interior is invariant both ways, given Org-C3. | L-T, L-D, L-F, **Org-C3**, J2, J8 |
| **Org-C3** | every irreducible invariant real algebraic `Z ⊆ M` that contains a nonempty compact forward-invariant subset of `{gmin >= d}` lies in `Fam`. | **OPEN** |

The proof of C1-N is `L-N` and `L-F` (`NT`), with `L-Fat` supplying the complementary
full-dimensional case and the role of Theorem D. The single research gap is Org-C3.

## 3. The general form is false: the Duffing double well (refutation)

Plane `(q, p)`, `H = p^2/2 - q^2/2 + q^4/4`, field `X = (p, q - q^3)`. The program checks
`X H = 0` exactly, so the flow keeps area and Liouville holds. The origin is a saddle; `{H = 0}` is
a figure eight of the saddle and two homoclinic loops.

* **The well.** `A' = {H <= -1/8, q >= 0}`. On `q = 0`, `H = p^2/2 >= 0 > -1/8`, so `A'` never
  meets `q = 0` and is one compact component of `{H <= -1/8}`, invariant both ways. The centre
  `(1, 0)` has `H = -1/4`, so `A'` has interior. (Exact, in the program.)
* **The trap.** `S = {H = 0, 0 <= q <= 4/3, p <= 0}`. On `H = 0`, `p^2 = q^2(1 - q^2/2)` and
  `1 - q^2/2 >= 1 - (4/3)^2/2 = 1/9 > 0` for `0 < q <= 4/3`, so `p != 0` there. A point with
  `q > 0` has `p < 0`, so `q' = p < 0`; the orbit stays on the lower branch and never reaches the
  saddle in finite time. `S` is forward invariant, but at `(4/3, -4/9)`, `q' = -4/9 < 0`, so
  backward in time `q > 4/3`: **`S` is not backward invariant.** (Exact rational point, in the
  program; the sign walk is a one-line hand step.)

`A = A' U S` is compact, semialgebraic, forward invariant, has interior, and is not invariant both
ways. So **no proof of N may use only "Liouville + semialgebraic + interior"**; it must use a fact
about the three-body flow. The toy also says what must be excluded: an invariant algebraic
subvariety of lower dimension (here the separatrix curve) that carries a compact trap. That is
exactly what Org-C3 forbids.

## 4. L-F: no classical family carries a trap (proved, unconditional up to J7)

Every family in `Fam` is invariant (leaf C3, sections 5 and 8). Let `K ⊆ M cap {gmin >= d} cap Fam`
be compact and forward invariant; take `x` in `K`; its whole forward orbit lies in `K` and in the
family of `x`.

1. **Spin.** Collinear means `q_a = x_a e`, `v_a = y_a e`, so `L = 0`. A mirror in a line flips the
   sign of `L`, so the mirror-isosceles fixed set has `L = 0` (exact, program). Hence for `c != 0`
   neither the collinear nor the mirror-isosceles family meets `M_{h,c}`.
2. **Collinear, `c = 0`.** Order the bodies `x_1 < x_2 < x_3` on the line. Newton's forces give
   `r13'' = -(m_1 + m_3)/r13^2 - m_2/r12^2 - m_2/r23^2` (exact, program; `r13'' < 0` there).
   While `r13 <= D` on the compact `K`, `r13'' <= -(m_1+m_3)/D^2 < 0`, so
   `r13(t) <= r13(0) + r13'(0) t - (m_1+m_3) t^2/(2 D^2)` becomes negative. Against `r13 >= d`.
   So no `x` of `K` is collinear.
3. **Mirror-isosceles, `c = 0`.** With `m_1 = m_2 = m` and axis `l`, let `a` be the distance of
   body 1 from `l`. Both other bodies pull it toward `l`:
   `a'' = -m/(4 a^2) - m_3 a / r13^3 <= -m/(4 D^2) < 0` (exact, program). As in 2, `a` becomes
   negative, against `a >= d/2`. So no `x` of `K` is mirror-isosceles.
4. **Point-mirror isosceles.** `x_1 = -x_2`, `x_3 = 0`: body 3 feels no force and body 1 feels
   `-(m/4 + m_3) x_1 / |x_1|^3`, a Kepler problem (exact, program). This is the symmetric Euler
   homographic motion, inside the third family.
5. **Homographic.** If `L = 0` the motion is homothetic and ends in total collision (J7), against
   `gmin >= d`. If `L != 0` the orbit is a Kepler ellipse, so periodic (J7; `E < 0` rules out
   parabolas and hyperbolas, and the regular level rules out relative equilibria).
6. So for `c = 0` no such `x` exists. For `c != 0` every `x` of `K` lies on a periodic orbit `O`,
   and its forward orbit is all of `O`, so `O ⊆ K`. Hence `K` is a union of whole orbits. `QED`

**What L-F rests on:** the exact checks above, and J7 (classical: homographic orbits are Kepler
conics). No open input.

## 5. L-D: Theorem D, and the full-dimensional companion (L-Fat)

**L-D (Theorem D, leaf C2 section 4.4).** `M_{h,c}` has no nonempty compact open-and-closed subset
off collisions. *Proof sketch (hand):* with `f = h + U - c^2/(2 I)` on the centre-of-mass
configuration space `W°`, `pi : M -> W°` is proper with connected fibres, so a compact
open-and-closed `A` saturates to a compact open-and-closed `K = pi(A) ⊆ W°`; `f` is continuous on
`K` and attains a local maximum on the open set `W°`; but `Lap f = Lap U > 0` (since `1/I` is
harmonic in dimension 4 and `Lap U > 0`), contradicting negative semidefiniteness at a maximum.
The program checks the algebra exactly: `Lap_m U = sum (m_a+m_b) rho_ab^3 (1 + 3 R_ab)`, hence
`sum (m_a+m_b) rho_ab^3 > 0` on `V`; `I Lap_m I = 2 |grad_m I|^2` and `Lap_m I = 8`; and the
Lagrange identity `2 T I - L^2 = (sum q.p)^2 + sum |m_a q_a p_b - m_b q_b p_a|^2/(m_a m_b) >= 0`,
which makes each fibre of `pi` a sphere.

**L-Fat (companion, the empty-frontier case).** Let `T` be compact, forward invariant,
semialgebraic, with **nonempty** interior, in `M cap {gmin >= d}`. Then `T` is invariant both ways,
given Org-C3.

*Proof.* `A' = cl int T` is compact semialgebraic (J2), nonempty, and forward invariant (the image
of the open `int T` is open and inside `T`, so inside `int T`; take closures). Liouville measure
(J1) is finite on `A'` and positive on relatively open sets, so L-T gives `phi_t(A') = A'`: `A'` is
invariant both ways. Its frontier `Z = A' \ int A'` is mapped onto itself, so it is a union of whole
orbits; `Z` is nonempty, since otherwise `A'` is a compact open-and-closed subset of `M`, excluded
by **L-D**. By J2, `dim Z = dim M - 1 = 5`: `Z` is an invariant algebraic hypersurface whose
Zariski closure is an invariant algebraic set of dimension 5 (L-Z). By **Org-C3** every component
of this closure lies in `Fam`, but `Fam` has dimension at most 4 inside the 6-dimensional `M` (leaf
C3, table). Contradiction: no such `T` exists, so the statement holds vacuously. The rotation sweep
(J8, Tarski-Seidenberg) lets one take `Z` rotation invariant first, which is only needed to match
leaf C2's form. `QED`

**Role of Theorem D.** L-D is exactly the "empty-frontier case": it forbids `A'` from being a
compact open-and-closed piece of the fibre, forcing a nonempty invariant hypersurface frontier,
which Org-C3 then rules out. This is why the strictly subharmonic Theorem D is used here and not
only in leaf C2.

**Org-C3 is the only open input of L-Fat.** `Fam` has dimension `<= 4 < 5`, so the hypersurface
`Z` cannot lie in it: the classification Org-C3 (or any classification of invariant algebraic
subvarieties of `M`) is unavoidable.

## 6. L-N: the thin statement N (proved, conditional on Org-C3)

Let `T ⊆ M cap {gmin >= d}` be compact, semialgebraic, forward invariant, with empty interior.

1. `V = V(T)` is the Zariski closure. By L-Z, `I(T)` is `X`-stable and `V` is invariant both ways.
2. By L-C each irreducible component `V_i` of `V` is invariant. (The flow is a homeomorphism of
   `V` and permutes the finitely many components; `phi_0` is the identity and `t -> alpha(t)` is
   continuous into a finite set, so the permutation is trivial.)
3. By L-Dim, `dim V = dim T <= 5 < 6 = dim M`, so each `V_i` is a proper invariant algebraic
   subvariety of `M` (J2). It contains `T cap V_i`, which is compact (closed in `T`) and forward
   invariant (`phi_t(T cap V_i) ⊆ phi_t(T) cap phi_t(V_i) ⊆ T cap V_i`) and lies in `{gmin >= d}`.
4. For every component with `T cap V_i != ∅`, **Org-C3** gives `V_i ⊆ Fam`. Hence
   `T ⊆ Fam`.
5. `T ⊆ M cap {gmin >= d} cap Fam` is compact and forward invariant, so L-F (`NT`) applies:
   `T` is a union of whole periodic orbits, hence invariant both ways. `QED`

**L-N rests on:** L-Z, L-C, L-Dim (J2, J6), L-F (exact + J7), and Org-C3.

## 7. Assembly: C1-N

C1-N = (N) + (NT). `NT` is L-F, proved unconditionally up to the classical J7. (N) is L-N, proved
from Org-C3. The companion L-Fat shows the same open input controls the full-dimensional case, with
Theorem D load-bearing. So class K has no compact trap off the classical families, **iff Org-C3
holds**, and even then only the periodic homographic orbits remain as compact invariants.

## 8. Org-C3 compared with C3\*, and what is still open

* **C3\*** (leaf C3, section 1): every irreducible real algebraic `Z ⊆ M` with `dim Z <= 5` and `X`
  tangent to `Z` lies in `Fam`. No containment hypothesis.
* **Org-C3** adds the hypothesis that `Z` contains a nonempty compact forward-invariant subset of
  `{gmin >= d}`. Since `Fam` has dimension `<= 4`, C3\* implies Org-C3; the converse is not known
  and Org-C3 is the exact statement N uses. This is a genuine sharpening of the dependency over
  leaf C1, which used the full C3\*.
* **Open.** Org-C3 is not proved and not refuted. It contains the curve case: a single invariant
  algebraic curve in `M` off `Fam`. Leaf C3, section 7 records that the question whether even the
  position curve of the figure-eight is algebraic is open, so Org-C3 is not cheap. Org-C3 is at
  most C3\*, which contains Moeckel's open no-partially-rigid-motion problem for unequal masses
  (leaf C3, section 3, abstract read). Org-C3 may be strictly weaker than C3\*, so it need not
  imply Moeckel, but no route to it is known.
* **Not weakened.** Nothing here drops a case: L-N covers every empty-interior `T`, L-Fat every
  nonempty-interior `T`, and L-F every family-contained `T`. The Duffing example shows the general
  form is genuinely false, so Org-C3 is not an artefact of the method.

## 9. Sources and read status

| Source | Used for | Read? |
| --- | --- | --- |
| `c5-s2tail-C1-weak-semialgebraic-barriers-are-whole-orbits.md` | the no-trap statement N, the families-no-trap Theorem 2, the Duffing example, the joins J1 to J7 | **read in full.** Superseded for the no-trap part. |
| `c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md` | Theorem D (L-D), the extended field and fibre, Lemma Z | **read in full**, sections 1 to 9. |
| `c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.md` | C3\*, the family dimensions, Lemma S, Step Z, the curve and figure-eight status | **read in full.** |
| `CORE-c5-s2tail.md` | the strategy-C verdict, the class-K bar | **read.** |
| `s2-tail-sufficient-invariant.md` Theorem 2 step 6 | the old "no compact component" join, now Theorem D | read in leaf C1; not re-read here. |
| Bochnak, Coste, Roy, *Real Algebraic Geometry* | J2 (dimension, components, Tarski-Seidenberg) | **not read.** Named `sorry`. |
| Homographic orbits are Kepler conics (Euler, Lagrange, Moulton) | J7 | **not read.** Classical; named `sorry`. |
| Maciejewski-Przybylska Darboux theorem; Bruns; Morales-Ramis; Tsygvintsev; Combot et al. | context only | **quoted**, not used in any step (see leaf C2, section 6). |
| Moeckel, *Partially rigid motions*, arXiv 2506.13570 | the status of Org-C3 | **abstract only**, via leaf C3. Nothing here rests on the proof. |

Nothing in this leaf rests on a source that was only quoted. No float run is used.

## 10. Joins made by reading (no program checks them)

* **J1.** Liouville: the flow keeps a volume on the regular fibre, finite on compacts, positive on
  relatively open sets. Textbook.
* **J2.** Real algebraic geometry (Bochnak-Coste-Roy): `dim` of a semialgebraic set equals `dim` of
  its Zariski closure; a proper closed subvariety of an irreducible variety has smaller dimension;
  a continuous `t`-family of automorphisms permutes the finitely many components; Tarski-Seidenberg.
* **J6.** Solutions of a polynomial ODE are real analytic in `t`.
* **J7.** Homographic orbits are Kepler conics: `E < 0` gives an ellipse (periodic for `L != 0`),
  `L = 0` gives homothetic motion ending in total collision.
* **J8.** Seidenberg / Tarski-Seidenberg: the rotation sweep of a semialgebraic set is semialgebraic
  (used only in L-Fat).
* **Step Z / L-Z.** Hilbert basis plus the linear-ODE argument; hand proof, reused from leaf C3.
* **L-C.** Component invariance; the finite permutation of components is trivial by continuity.
* **Org-C3.** Open, section 8.

## 11. Exact chemlean results

```
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-algebraic-c1-no-trap.chem.py
  -> C1-N: the general Liouville-semialgebraic form is false (Duffing); for three bodies it
     follows from Org-C3. No classical family carries a compact trap (unconditional mod J7).
  -> not finished (22 theorems; resting 10 on sorry)
uv run chemlean --sorries ...chem.py
  -> 6 named sorries: liouville_volume_on_the_fibre (J1),
     bcr_semialgebraic_dimension_and_components (J2), solutions_are_real_analytic_in_time (J6),
     homographic_orbits_are_kepler_conics (J7), rotation_sweep_is_semialgebraic (J8),
     org_c3_classification (Org-C3, OPEN)
```

The exact, unconditional checks that pass: the Duffing identities and the rational trap point; the
collinear and mirror-isosceles gap concavities against Newton's forces (masses `2, 3, 5` and
`2, 2, 5`); spin 0 of both families and the sign flip under a mirror; the point-mirror Kepler
reduction; the Theorem D algebra `Lap_m U`, the harmonicity of `1/I`, and the Lagrange identity.
Nothing is a float run.

## 12. What is not done

No full test suite, `ruff` or `--sorries` on `general_theorem.chem.py` (deferred to the final
judge). No other file is edited. Subtree H was not read. Org-C3 is not attacked here; the leaf
records it as the single open input and compares it with C3\*. Nothing is committed.
