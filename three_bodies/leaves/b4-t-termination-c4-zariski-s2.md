# b4-t-termination-c4-zariski-s2: the algebraic stratification, third pass

Group t-termination, node T3 of [LEAF_B.md](../../LEAF_B.md) ("coverage of every remaining rational
input"), the c4-t3 strategy S2 (algebraic stratification). Residual ids covered: **t-termination-r44
to r49**, the leaves `c4-t3-s2-l1 .. l6` (`B-NONH-AUDIT.md` section 10).
Program: [b4-t-termination-c4-zariski-s2.chem.py](b4-t-termination-c4-zariski-s2.chem.py).

## Status

**reduced.** The lemma is the conjunction Z1 ∧ … ∧ Z6 of section 0. None of the six is decided, and
no node of the tree is closed. The second pass reduced the conjunction to `L1-fibre ∧ O_3b ∧ PB` plus
the density/irreducibility inputs. **This pass does not repeat that reduction.** It adds three
things, then records the exact status.

1. **Theorem 1 (new, §1): the rank of `dL` is 3 off a proper closed set.** For the spatial problem,
   `Image(dL_x) = Q(x)^⊥ + V(x)^⊥` where `Q` is the span of the positions and `V` the span of the
   velocities; so (off total collision) `rank(dL) = 3` unless `Q ∩ V ≠ 0`, and `rank(dL) = 2` on the
   stratum. Hence `rank(dL restricted to the energy level) = 3` on the complement of a proper closed
   set `B`. This **reduces** the Z6 "rank-3 point in each open piece" input of `c4-t3-s2-l6` (J4,
   A1-unif), which the second pass had only realised at one point, to the single clean statement
   "no component of `M_E` lies in `B`".
2. **Theorem A (new, §2): the fibre-irreducibility inference is false.** "The generic fibre is
   geometrically irreducible" does **not** imply "every fibre is irreducible": an explicit model
   family has an irreducible generic fibre and a reducible fibre at one parameter (checked). So Z1(c)
   of the lemma is a separate obligation, not a consequence of the generic-fibre theorem of l1.
3. **Theorem C (new, §3): A1 is false on the drifting reading.** On the drifting level (the common
   level of `H, P, L, K×P` of l1 section 1a), at every `c` with `P = 0` the coordinate `K_a` is a
   non-constant *polynomial* first integral (checked: `dK_1` is independent of `dH, dL, dP_1, dP_2`).
   Its fibres are proper invariant subvarieties covering the level, so `Z_all = M` is **not proper**
   and A1 fails there. The lemma is therefore pinned to the **reduced** reading (R); the refutation
   does not apply to (R).

What the lemma's own answer to the T3 coverage question is (§6): a **precise obstruction for a named
class of verifiers**, and it is **conditional** on three independently open hypotheses. T3 itself is
not obtained; no undecidability reduction to rational starts was found.

Where the six former leaves stand after this pass:

| Former leaf | Obligation | Status |
| --- | --- | --- |
| s2-l1 | L1-fibre / degree d0 / fibre irreducibility | **reduced**: L1-gen on a quoted theorem; L1-fibre, L1-bound, L1-irred open (Z1a, Z1b, Z1c). Z1c is now *known to be independent* of the generic fibre (Theorem A). |
| s2-l2 | PB, the codimension-1 degree bound | **reduced**: `d*` finite on J-JHG; PB open (Z2). |
| s2-l3 | O_3b, orphans of codimension ≥ 2 | **open**; the general principle is refuted (Picard VI); a proof needs three-body structure (Q1, Z3). |
| s2-l4 | the standard strata, exact | **recorded open**: equations exact elsewhere; list-completeness and the five sorries open (Z4). |
| s2-l5 | the low-degree Darboux search | **open**: only the collinear case (Z5). |
| s2-l6 | A1, A1-unif, Dens, irreducibility, rank-3 point | **open**: rank-3 input **reduced** by Theorem 1; Dens and irreducibility open (Z6). |

## 0. The lemma, stated exactly

Fix rational masses `m > 0`, `G = 1`, and work on a **rational level** `M_c` of the lifted three-body
field of t2 / L5' (lift `s_ij = 1/r_ij`, polynomial field, rational coefficients), the classical
integrals being the energy `E` and the angular momentum `L`, with the centre of mass and linear
momentum removed (Jacobi coordinates; the **reduced** reading (R) of l1 section 1a: `P = 0`, `K = 0`).
"Rational level" means `c` rational. The lemma to prove is the conjunction Z1 ∧ … ∧ Z6:

* **Z1 (L1-fibre).** For each rational `c0` and each component `Y` of `M_c0`: (a) no non-constant
  rational first integral on `Y`; (b) a uniform degree `d0` independent of `c0`; (c) `Y` is
  geometrically irreducible.
* **Z2 (PB).** A computable `D(c0) ≥ d*(Y)` for every rational level and component, where `d*(Y)` is
  the least degree of a non-constant rational first integral of `Y`, otherwise the largest degree of
  an invariant hypersurface of `Y` (l2 section 7).
* **Z3 (O_3b).** `M_c` has finitely many orphans (maximal proper invariant irreducible subvarieties of
  codimension ≥ 2), each in the standard strata or the tree of invariant hypersurfaces of Z1.
* **Z4 (strata).** The standard strata (planar, collinear, isosceles `m_i = m_j`, homographic) are
  exactly the computable part of `Z_all`, the five named sorries of `c4-t3-s2-l4` discharged and the
  list complete.
* **Z5 (Darboux).** The low-degree Darboux search holds for all rational masses, planar and spatial,
  degree ≥ 4, modulo the level `H - c`.
* **Z6 (A1).** `Z_all(M_c)` is closed and proper, with A1-unif (a `Z~` in the energy level specialising
  to `Z(c)`); Dens on the fixed-`(E,L)` and planar levels; and either irreducibility of the lifted
  `M_E` or (Z-ii) at every rational `c'` in the image of `L`, plus a rank-3 point of `L` in each open
  piece.

Only Z1(a) on the *generic* fibre is proved elsewhere (l1, on a quoted theorem).

## 1. Theorem 1: the rank of the angular-momentum differential (Z6)

Spatial three-body problem, masses `m_k > 0`, centre of mass removed: positions `q_1, q_2, q_3 ∈ C^3`
with `Σ m_k q_k = 0` and velocities `v_k ∈ C^3` with `Σ m_k v_k = 0`. The angular momentum is
`L(q, v) = Σ_k m_k q_k × v_k ∈ C^3`, a map on the (relative) phase space `T`. Write
`Q = span{q_k : q_k ≠ 0}` and `V = span{v_k : v_k ≠ 0}`.

**Theorem 1.** (a) `Image(dL_x) = Q^⊥ + V^⊥` when `Q, V ≠ 0`, and `= Q^⊥` (resp. `V^⊥`) when `V = 0`
(resp. `Q = 0`). Equivalently `Image(dL_x) = (Q ∩ V)^⊥` when `Q, V ≠ 0`.
(b) Hence, whenever `Q, V ≠ 0` (in particular off total collision on `M_E`), `rank(dL_x) = 3` **unless**
`Q ∩ V ≠ 0`, i.e. unless some nonzero direction is common to the positions and the velocities; and then
`rank(dL_x) = 3 − dim(Q ∩ V)`.
(c) In particular `rank(dL_x) = 2` on the fully-collinear stratum (all `q_k, v_k` parallel to one
line, `Q = V =` that line). The locus `{rank(dL) < 3}` is Zariski closed and proper.

*Proof.* `L` is `R`-linear in each of `q_k, v_k`. Its differential is
`dL_x(δq, δv) = Σ_k m_k (δq_k × v_k + q_k × δv_k)`. The map `w ↦ w × v_k` has image `v_k^⊥` when
`v_k ≠ 0` and `{0}` when `v_k = 0` (kernel `span(v_k)`); the map `w ↦ q_k × w` has image `q_k^⊥` when
`q_k ≠ 0` and `{0}` otherwise. Summing over `k` gives `Image(dL_x) = Σ_k v_k^⊥ + Σ_k q_k^⊥`. If
`V ≠ 0`, `Σ_k v_k^⊥ = V^⊥` (two non-parallel planes span `C^3`; the sum of all `v_k^⊥` for
`v_k ≠ 0` is `(span{v_k})^⊥`); if `V = 0` the sum is `{0}`. Same for `Q`. For subspaces,
`Q^⊥ + V^⊥ = (Q ∩ V)^⊥`. Then `dim Image = 3 − dim(Q ∩ V)` when both are nonzero. For (c): if all
`q_k, v_k` are parallel to one line `ℓ` then `Q = V = ℓ`, `Q ∩ V = ℓ`, `rank = 2`. `{rank < 3}` is cut
by the vanishing of the `3×3` minors of the Jacobian, a Zariski-closed condition; it is proper because
at `PT_S` (below) `rank(dL) = 3`. ∎

**Corollary 1a (the Z6 rank input, reduced).** `rank(dL|_{ker dH}) = 3 ⟺ rank(dL) = 3 and
dH ∉ span(dL_1, dL_2, dL_3)`. Proof: `ker dH = W`; `dL(W)^⊥ = span(dL_i) ∩ span(dH)`, so
`rank(dL|_W) = 3 − dim(span(dL_i) ∩ span(dH)) = 3` iff `dH ∉ span(dL_i)` (given `rank dL = 3`). ∎ So the
"rank-3 point of `L` in each open piece" input of `c4-t3-s2-l6` (J4, A1-unif) holds on the complement
of the closed set `B = {rank(dL) < 3} ∪ {dH ∈ span(dL_1, dL_2, dL_3)}`, a proper closed subset of the
energy level `M_E` (proper because `PT_S ∉ B`, checked). The input is therefore **reduced to**: *no
irreducible component of `M_E` lies in `B`* — which holds whenever `M_E` is equidimensional of
dimension `> dim B`.

This is a genuine sharpening of the second pass, which realised the input only at one point and could
not say the good locus was open. It does not finish the input, because the residual statement is about
components, and equidimensionality of `M_E` is not shown. That residual is the named sorry
`no_component_of_the_energy_level_lies_in_the_bad_rank_set`.

Program checks (exact, no float): at `PT_S` (`a = (3,0,0)`, `b = (0,4,0)`, distances `3,4,5`)
`rank(dL) = 3` and `rank(dL_1, dL_2, dL_3, dH) = 4`; at the fully-collinear `PT_C`
(`a = (1,0,0)`, `b = (2,0,0)`, `va = (1,0,0)`, `vb = (-1,0,0)`) `rank(dL) = 2`; and the rank of the
explicit matrix `[q_k × e_b, v_k × e_b]` equals the Jacobian rank at both points (`3` and `2`),
confirming the image formula of Theorem 1(a).

## 2. Theorem A: generic-fibre irreducibility does not give fibre irreducibility (Z1c)

**Theorem A.** There is a family `X → A^1` over `Q`, `X = {x^2 − y^2 − T z^2 = 0} ⊂ A^3 × A^1`, whose
generic fibre is geometrically irreducible and whose fibre at `T = 0` is reducible.

*Proof.* At `T = 0` the fibre is the cone `x^2 − y^2 = 0 = (x − y)(x + y)`, a union of two distinct
planes: reducible (the quadratic form `x^2 − y^2` has rank 2). At `T = 1` the form `x^2 − y^2 − z^2`
has rank 3; a quadratic form of rank ≥ 3 in three variables does not factor into two linear forms (a
rank-2 form is exactly a product of two linear forms, possibly over an extension), so the fibre is
irreducible. The same holds for every `T ≠ 0`. Hence the generic fibre is irreducible and the fibre at
`T = 0` is not. ∎

**Consequence.** c4-t3-s2-l1 Proposition 4 proves only that the **generic** fibre of the level is
geometrically irreducible (a quadric bundle with a non-degenerate velocity quadric, non-degeneracy =
`I(q) ≠ 0`, on the generic fibre). Theorem A shows this gives nothing about any particular rational
`c0`: the fibre can drop rank and split. So Z1(c) is a separate obligation. The previous statement of
this leaf said "the degenerate locus is not computed"; the sharper and correct statement is that the
degenerate locus **need not be empty**, and the inference from the generic fibre is invalid in general.

Program check: the family above, with the factorisation `(x−y)(x+y) = x^2 − y^2` re-expanded as a
polynomial identity, and the ranks `2` (at `T = 0`) and `3` (at `T = 1`).

## 3. Theorem C: A1 is false on the drifting reading (Z6)

On the **drifting** level (D) of l1 section 1a (common level of `H, P, L, K×P`), the field satisfies
`L K_a = P_a` and `L P_a = 0` exactly. So on the closed locus `{P = 0}` the coordinate `K_a` obeys
`L K_a = 0`: it is a first integral of the field on `{P = 0}`.

**Theorem C.** On the drifting level, at every `c` with `P = 0`, the variety `Z_all` is **not proper**:
`Z_all = M`. Hence A1 (= Z6's "closed and proper") **fails** on the drifting reading, unconditionally.

*Proof.* At the explicit rational point `PT_DRIFT` (positions `(0,0), (3,4), (6,0)`, distances
`5, 6, 5`, velocities `(1/10,0), (1/10,0), (-1/10,0)`, masses `(1,2,3)`), one has `P = 0` and
`H = -207/100 < 0` exactly. There `K_1 = 24`, and the checked rank identity
`rank(dH, dL, dP_1, dP_2) = 4 < rank(dH, dL, dP_1, dP_2, dK_1) = 5` shows `K_1` is **independent** of
the classical integrals `H, L, P`, hence `K_1` is *non-constant* on the drifting level at `PT_DRIFT`
(nearby level points have different `K_1`). Its fibres `{K_1 = t}` over the level are proper
invariant hypersurfaces (tangent to the field, since `L K_1 = P_1 = 0` on `{P = 0}`) whose union is the
whole level. So `Z_all = M`, which is not proper. ∎

**Consequence.** The lemma (Z1–Z6) is a statement about the **reduced** reading (R), where `P = 0` and
`K = 0` are *imposed* so that `K` is constant. Theorem C does not touch (R): on (R), `K_a = 0` is a
constant, and no analogous free integral is known. This pins the lemma to (R) and shows why l1 section
1a had to correct the wording; the second pass noted the (D)/(R) difference but did not state that A1
is *false*, not merely "bad", on (D).

Program check: `L K_a = P_a`, `L P_a = 0` (polynomial identities); `PT_DRIFT` has `P = 0`,
`H = -207/100`; the two rank numbers `4 < 5`.

## 4. Carried over unchanged: the reduction and the two refuted inferences

Recorded for the file's completeness; **not re-derived here** (the second pass proved them). Theorem R:
on the join J-JHG (Bell-Moosa-Topaz Corollary 1.2), for an irreducible component `Y`,
`Z_all(Y) closed and proper ⟺ L1(Y) ∧ O_3b(Y)`; hypothesis `Y` irreducible = Z1(c), itself open by
Theorem A. Corollary R1: `d*(Y)` is finite (l2 Theorem 9), and the codimension-1 test is decidable
exactly when PB is given. Corollary R2: the codimension-≥2 part is O_3b plus a degree bound. Two
refuted inferences, each parent recorded open: (a) L1-fibre is not implied by L1-gen (the toy family
`x' = x, y' = a y`, Part 3 of the program: bad parameters at every positive rational, each degree
finite, union covering `Q_{>0}`); (b) L1-fibre plus general D-variety finiteness does not give O_3b
(Picard VI with Picard's parameters, l3 Theorem A, quoted). With Theorem A these are now three
invalid inferences the route might be tempted by.

## 5. The status of Z1 to Z6 after this pass

Every factor is open. What is needed, in order of weight:

| | Obligation | Status / what is needed |
| --- | --- | --- |
| Z6 | A1: `Z_all` closed and proper (reduced reading) | **open**, parent. = Z1a ∧ Z3 ∧ PB by Theorem R. False on (D) by Theorem C. |
| Z3 | O_3b: finitely many orphans | **open**. Needs three-body structure (Q1/R); cannot follow from general D-variety finiteness (Picard VI). |
| Z2 | PB: computable degree bound | **open** (l2 Theorem 10). |
| Z1a | L1-fibre | **open**. Not implied by L1-gen (toy). |
| Z1b | L1-bound | **open**. |
| Z1c | fibre geometrically irreducible | **open**, and independent of the generic fibre (Theorem A). |
| Z6b | Dens on fixed-`(E,L)` and planar levels | **open**. |
| Z6a | rank-3 point in each open piece | **reduced** (Theorem 1): = no component of `M_E` in the proper closed set `B`. |
| Z4 | strata completeness, five sorries | **open**. |
| Z5 | Darboux search beyond collinear | **open**. |

The two genuinely hard cores are Z1a (a fixed-level Bruns statement, a classical open problem) and Z3
(O_3b, which by Picard VI must use a special property of the three-body field). No step here closes
either.

## 6. The coverage answer the lemma gives (T3)

Read as the T3 coverage question (LEAF_B.md T3; CORE-c4-t3.md section 1), the three allowed answers
are (i) T3; (ii) an undecidability reduction to rational starts; (iii) a precise obstruction for a
named class of verifiers. This route gives a **(iii), conditional**.

* **Named class.** Semialgebraic verifiers whose acceptance set has codimension ≤ 1 at a start with
  `V_x = M_full`. **Join by reading J-COV**: c4-t3-s1-l3 Theorem 3 (a B or O certificate with an open
  part in a member `V0` carrying an invariant measure forces Herman on `V0` to fail) with
  c4-t3-s3-l4 Theorem 4 (under Herman on the joint level, a semialgebraic acceptance set at a start
  with `V_x = W` has local dimension ≤ `dim W − 2`). This pass **read both leaves directly** (§7),
  which the second pass did not; the join is sound, with these residual conditions, all open:
  the identification `M_full = W` (the joint level of `H, L` with momentum and centre of mass removed);
  Herman on the **joint** level (not the quoted energy-level question); IM and J1, J2' of s1-l3;
  (Z) for kind O.
* **What the algebraic stratification supplies.** Given Z6 (A1), off `Z(c)` every rational start has
  `V_x = M_c` (l6 Theorem 1). So a rational start that a codim ≤ 1 verifier could accept off `Z(c)`
  does not exist; only starts in `Z_all`'s codimension ≥ 2 part, i.e. in the orphans, remain. That is
  why O_3b and a codim ≥ 2 degree bound are the gap (Corollary R2).
* **What it does not supply.** Z6 (A1), reduced Herman on the joint level, and the non-vacuity of the
  class (a rational start with `V_x = M_full`, l6 J4 / l3 section 6; cf. `c4-t3-s2-l7`, not decided).
  No complete verifier for B, P or O was built; no undecidability reduction to rational starts was
  found. In s3-l5's trichotomy (No / Yes-tame / Yes-wild) the route is silent between tame and wild.

## 7. Joins made by reading, and sources

Hand steps in this file: Theorems 1, A, C are complete hand proofs (Theorem 1 and Corollary 1a are
self-contained; Theorem A and Theorem C use the program checks). The coverage link in §6 is a join by
reading.

Sources.

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md) T/T3; [CONTINUE.md](../../CONTINUE.md); [leaves/README.md](README.md); [CORE-c4-t3.md](CORE-c4-t3.md); [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10; the chemlean spec | **read** |
| `c4-t3-s2-l1 .. l6` (the six leaves this file covers) and their programs | **read** in this worktree |
| `c4-t3-s1-l3`, `c4-t3-s3-l4` (Herman forces proper varieties; codimension two) | **read directly this pass** (the second pass had them only through CORE-c4-t3.md). The join J-COV is audited against them. |
| `c4-t3-s3-l1`, `b4-t-termination-b4-strata-recurrence-measures-and-scope` | **read** (scope and the single-gate statement) |
| Julliard-Tosel, *Bruns' theorem...* (2000); Bruns 1887; Painleve 1897 | **abstract / quoted only**, through l1. J-JT. |
| Jouanolou-Hrushovski; Bell-Moosa-Topaz 2022; Freitag-Moosa 2017 | **statements read** (in l2), proofs not read. J-JHG. |
| Lins Neto 2002; Maciejewski-Przybylska 2004; Bell-Launois-Leon-Sanchez-Moosa 2017 | **abstract / statement read** through l2 and l3. Used only for the refutation (b). |
| Hasse-Minkowski; Chevalley / comprehensive Groebner systems; EGA IV 9.7.7; Bochnak-Coste-Roy | **quoted, not read** (through l2, l6, s3-l4). |

Joins by reading (no program checks them; each is a named sorry in the program or an explicit item):

* **J-JT.** Bruns / Julliard-Tosel (abstract only): no algebraic first integral outside the classical
  ones. Names L1-gen.
* **J-JHG.** Bell-Moosa-Topaz Corollary 1.2 / Freitag-Moosa Theorem 4.2 (statements read): finitely
  many invariant hypersurfaces without a first integral. Used in Theorem R.
* **J-EFF.** effective constructibility (textbook, not read): the codim-1 tests are computable.
* **J-COV.** the coverage link s1-l3 Theorem 3 + s3-l4 Theorem 4, conditional on A1 and reduced Herman;
  both leaves read directly this pass.
* **J-STD.** the hand reductions carried over from the second pass (Theorem R and its corollaries).

## 8. H interface

T3 is node T3 under T, outside subtree H. This lemma does **not** depend on H, H1–H7 or H771–H774;
none of its steps uses the polar-band bound. No interface to the H fleet is required.

## 9. Open obligations this file leaves, in order of weight

1. **Z6 / A1** (parent): `Z_all` closed and proper on every rational level. By Theorem R this is
   Z1a ∧ Z3 ∧ Z2. False on the drifting reading (Theorem C), open on (R).
2. **Z3 / Q1 / R**: finitely many orphans; needs three-body structure (refutation (b)).
3. **Z2 / PB**: a computable degree bound on rational levels.
4. **Z1a, Z1b, Z1c**: each open; Z1c independent of the generic fibre (Theorem A).
5. **Z6b / Dens**, and **Z6a** reduced to `no_component_of_the_energy_level_lies_in_the_bad_rank_set`.
6. **Z4, Z5** (strata completeness, Darboux extension).
7. **Reduced Herman on the joint level** and the **existence** of a rational start with
   `V_x = M_full`: the two hypotheses the coverage answer is conditional on.

## 10. Checks

* `uv run chemlean three_bodies/leaves/b4-t-termination-c4-zariski-s2.chem.py` → 30 theorems, all pass,
  `not finished (30 theorems; resting 17 on sorry)`; the twelve `@main` lines print `True`: planar
  grading, `psi_* X = -X`, drifting `K` on `P = 0`, the drifting point (`P = 0`, `H = -207/100`), the
  drifting `K_1` independence (`rank 4 < 5`), spatial `rank(L) = 3` and `rank(L, H) = 4`, `rank(L) = 2`
  at `PT_C`, the image-spanning identity at both points, inertia nonzero, the toy curve/union, and the
  model family (reducible at `T = 0`, irreducible generic).
* `uv run chemlean --sorries ...` → lists exactly the 17 named sorries: `no_algebraic_first_integral_…`,
  `no_nonconstant_rational_first_integral_…`, `a_uniform_degree_bound_…`,
  `every_rational_level_fibre_is_geometrically_irreducible`, `a_computable_poincare_bound_…`,
  `jouanolou_hrushovski_finiteness_…`, `effective_constructibility_…`,
  `finitely_many_orphans_…`, `no_dominant_rational_factor_…`, `every_homographic_orbit_…`,
  `each_standard_stratum_…`, `the_standard_stratum_list_is_complete`,
  `the_darboux_search_covers_…`, `no_component_of_the_energy_level_lies_in_the_bad_rank_set`,
  `density_of_rational_starts_…`, `a1_z_all_is_closed_and_proper_…`,
  `the_conditional_codimension_one_obstruction_…`.
* No float anywhere; every number is a `Fraction`. `uv run ruff check` and `ruff format --check` pass on
  this program. Not run: `pytest`, and the general theorem's `--sorries` (the latter was started and is
  slow; this file changes no other program, so that sorry list is unchanged). No old leaf was edited;
  no commit.
