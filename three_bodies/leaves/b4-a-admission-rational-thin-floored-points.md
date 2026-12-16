# b4-a-admission: rational points of the floored and exceptional strata, and P(x0)

Node A (admission), residuals **a-admission-r21** (the C5 rational start) and
**a-admission-r26** (thin sets). Program:
[b4-a-admission-rational-thin-floored-points.totum.py](b4-a-admission-rational-thin-floored-points.totum.py).

`uv run totum FILE` says "not finished (15 theorems; resting 7 on sorry, 2 on assumptions)".
`--sorries` lists the 7 named `sorry`s (section 9). The 2 "assumptions" are the `given(...)` lines
that let a program divide (`M > 0, s > 0, sigma > 0`; and the positive-definite kinetic form).

## Status: reduced, in three pieces. Neither P(x0) nor the general arithmetic question is decided.

The lemma asks two things, and the second has a general and a special form:

1. **Decide P(x0)** for the explicit off-family rational start with masses `(1, 1/2, 1/10)`:
   does its forward orbit keep every gap `>= 1/2` and the diameter `<= 30` for all `t >= 0`?
   *Found: P(x0) is a `Pi-1` statement. A false P(x0) has a finite certificate; a true P(x0) has
   none in any class anyone knows. Not decided. Section 2.*
2. **The rational points of the floored and exceptional strata, on open pieces and on non-open
   levels.** *Found: on an open piece the exceptional set cannot be null and contain every rational
   start (the theorem below, from `r2-g9-t3`); on a non-open level (a proper invariant variety, or a
   single orbit) a null closed nowhere-dense set can contain them all. So the question is decided
   only by the arithmetic of the level, not by measure or topology. Section 3.*
3. **The three-body analogue of "Zariski-dense exceptional rationals."** *Found: it is equivalent,
   under the standing frame, to the single open statement `H0(M_c)` of `CORE-c4-t3`, that no rational
   start of the exceptional set has an orbit Zariski-dense in its level; the frame itself does not
   decide it (the model of `r2-g9-t3`). Partial exact result: every rational start on the standard
   algebraic strata (collinear, mirror-isosceles, homographic) is admitted with an explicit answer,
   so any exceptional rational start lies **off** those strata. Section 4.*

No step below weakens a claim: the two lead leaves' statements are kept as they are, and the open
steps are left open with names.

## 1. Setting and notation

Planar, `G = 1`, rational masses, centre of mass at rest, momentum 0. For rational `E0 < 0` and `L0`,
`M = {E = E0, L = L0}` is a 6-manifold (program: `the_level_meets_a_homographic_family_in_codimension_four`,
which checks `8 - 2 = 6`). `R = R(d, S1)` is the set of points of `M` whose forward orbit keeps every
gap `>= d` and the diameter `<= S1`; `R` is compact and forward invariant (`s2-tail-sufficient-invariant`,
Proposition 6). `Fam` is the union of the classical families (collinear, mirror-isosceles with two equal
masses, homographic). `M(Q)` is the rational starts of `M`; by `r2-g9-t3` D.1 any rational start at a
rational level has rational mutual distances.

**The explicit start `x0`.** Masses `(1, 1/2, 1/10)`. The program recomputes, self-contained, that `x0`
is centred, has zero momentum, distances `1, 220/21, 221/21`, and lies on the rational level
`E0 = -1561808861761/6049105920000`, `L0 = 382637/483840`
(`the_start_x0_is_admissible_at_time_zero`). It is off the families
(`x0_is_off_the_collinear_mirror_and_homographic_families`). With `d = 1/2`, `S1 = 30`: least gap
`1 >= d`, diameter `221/21 <= S1`, hierarchy `220/21 > 10`. This is the `x0` of `c5-s2tail-C5-a`,
section 4, rechecked here.

## 2. P(x0): the exact decidability structure

**Statement P(x0).** For all `t >= 0`, every gap of the orbit of `x0` is `>= 1/2` and the diameter is
`<= 30`. The program names it `the_explicit_start_x0_keeps_the_floor_for_all_time`.

**Theorem 1 (form of P(x0), hand).**  P(x0) is `Pi-1`.

*Proof.* The flow is analytic and `x0` is at a positive distance from collision, so its orbit is a
unique continuous curve. Let `V_T` be the statement "some `t` in `[0, T]` has a gap `< 1/2` or a
diameter `> 30`". Each `V_T` is decidable: on `[0, T]` the gaps stay `>= d > 0` until a violation
(first exit from the closed set `{gmin >= d}`, which is bounded away from collision on a finite window),
the field is analytic, and a validated (interval) enclosure of the flow converges, so a violation that
occurs is found in finitely many exact steps. Then `not P(x0) = exists T, V_T` is `Sigma-1`, so P(x0)
is `Pi-1`. []

**Corollary 1.1.** P(x0) is not refuted by any float run. The run in `c5-s2tail-C5-a` (DOP853,
`rtol = atol = 1e-12`, to `t = 10^5`, about 600 outer periods) stays inside; it is a guess and excludes
nothing. A validated enclosure of the same window is also only evidence: it cannot exclude a violation
at a later time.

**Corollary 1.2 (the two fates are asymmetric).** A finite procedure can *refute* P(x0) (Corollary 1.1's
validated search, if it ever stops) and can *confirm* it only by exhibiting a compact forward-invariant
region `K ⊆ {gmin > d, diam < S1}` with `x0` in the interior. The second is a strictly stronger object
than P(x0) and is what the certificate classes below try to build; none succeeds for `x0`.

**Where the difficulty sits.** The obvious invariants at this data are `E0`, `L0` and the positivity of
the gaps. The Lagrange-Jacobi / virial identity is exact and is checked at `x0`
(`the_virial_identity_holds_at_x0`: `sum m_i q_i . a_i = -U`, so `I'' = 4K - 2U = 4E0 + 2U`). It gives
`I'' = 4E0 + 2U(q)`, which is negative exactly when `U(q) < 2|E0|`; at `x0`, `U(x0) = 1/2 + 21/2200 +
21/4420 ~ 0.5143 < 2|E0| ~ 0.5164`, so `I''(x0) < 0` and the inertia is momentarily concave. So the
identity does **not** give a floor on the gaps; a bounded orbit here needs the *hierarchical* separation
(inner pair tight, outer body far), which no integral controls for all time. This is the same wall as
`c1` (drift) and `c5` (compact tail): a per-trip or per-integral margin that survives infinitely many
turns. Named open step: P(x0) itself.

**The certificate classes, and why none closes P(x0) for `x0`.**

* **Class K (semialgebraic).** By `c5-s2tail-C4` (`CORE-c5-s2tail`, section 4), under the open
  conjecture C3* a class-K certificate exists **iff** the start is homographic. `x0` is not homographic
  (section 1). So *if* C3* holds *and* P(x0) holds, then `x0` is admitted as "floored" by **no**
  semialgebraic certificate: `x0` **defeats the class-K format**. This is the "exhibit one that defeats
  the format" half of the lemma, and it is conditional on C3* and on P(x0). Neither is proved.
* **Open-box / interval verifiers.** Same conclusion: an interval verifier accepts through a full box
  (`r2-g9-t3`, axiom OC), and `x0` would need a box of constant answer around it, which the frontier
  structure of `c1-c3`/`c1-c4` forbids near a non-homographic floored start.
* **Non-open certificates (an analytic torus through `x0`).** The only class not ruled out. No
  mechanism is known to put an exact rational point on a KAM torus or a stable manifold
  (`c5-s2tail-C5-a`, section 7).

So the honest face of part 1 is: **P(x0) is an open `Pi-1` statement; if true, `x0` is a genuine
format-defeater but with no certificate class available.** Nothing here decides it.

## 3. Rational points on open pieces and on non-open levels

The task's general form is: determine the rational points of the floored set `R` and of the exceptional
set, on open pieces and on non-open levels. Two exact facts separate the cases.

**Theorem 2 (open piece: `r2-g9-t3` Theorem B, corrected reading).**  Let `Acc` be the accepted set of a
countable box-and-variety scheme, `X = M \ Acc` the exceptional set, and `U ⊆ M` a non-empty open subset
whose rational starts are dense. If `X` has measure zero in `U`, then `Acc` is dense in `U`, so `X` does
**not** contain every rational start of `U`.

*Proof.* `Acc ⊆ Acc° ∪ B ∪ N` with `B` a countable union of box boundaries and `N` a countable union of
proper rational algebraic varieties; both are null (J3). If `X` is null then `|Acc ∩ U| = |U|`, so
`Acc° ∩ U` is open and of full measure, hence dense in `U`, and meets the dense rational starts. QED
(hand joins J3.)

**Theorem 3 (non-open level: the Cantor lemma).**  In a closed cube `B`, remove an open cube of volume
`vol(B) 2^-(k+1)` round the `k`-th rational point. The rest `K` is closed, has measure `>= vol(B)/2`,
has empty interior, and contains **no** rational point.

*Proof.* Subadditivity of Lebesgue measure (J3) bounds the removed volume by `vol(B)/2`; the rest is
closed with no interior; the `k`-th rational point lies in the `k`-th removed cube. QED. The program
checks the finite sums (`a_closed_nowhere_dense_null_set_can_hold_every_rational_point_of_a_non_open_level`)
and the logical dichotomy (`interior_and_density_give_a_rational_point_and_nothing_else_follows`).

**Consequence for the three-body problem.** `M` is open in itself, so Theorem 2 applies to open pieces:
on an open piece, the exceptional rational starts are at most a closed nowhere-dense set. But the
*rational starts of `M` are not an open piece*: they are countable and dense (up to Meyer, next section).
On a **non-open** level — the rational starts of a proper invariant variety, or of a single orbit —
Theorem 3 says a null closed nowhere-dense set can hold every one of them. So:

**Corollary 3.1.** Measure and topology cannot separate the two cases. A "for almost every start"
statement about `R` (KAM measure, positive-measure stability) gives no coverage of any single rational
start, because the rational starts are null in every open piece but dense in `M`. This is exactly the
obstruction `r7-soft-exclusion-impossible` and `r2-g9-t3` record.

## 4. The three-body analogue of Zariski-dense exceptional rationals

**The analogue.** Is there a closed nowhere-dense invariant subset `F ⊆ M`, of measure zero, containing
a **Zariski-dense** set of rational starts, such that no certificate accepts any of those starts? (In
`r2-g9-t3` Theorem C this is built for a constant-field model; the task asks for the three-body flow.)

**Theorem 4 (reduction to one open statement, hand; consolidates `CORE-c4-t3`).**  Fix the frame of
`r2-g9-t3` part A (countable box-and-variety scheme, soundness from T2 Theorem 5, axiom OC). The
three-body analogue is **equivalent** to:

> **`H0(M_c)`.** No rational start `x` of the exceptional set `X` has its orbit Zariski-dense in its
> level `M_c`; equivalently, every exceptional rational start `x` lies on a proper invariant rational
> variety `V_x` in which the answer is locally constant at `x`.

*Proof sketch.* `r2-g9-t3` S2-l6 gives: off `Z(c)`, a rational start has `V_x = M_c` **iff** its orbit
is Zariski-dense in `M_c` (given A1: `Z_all(M_c)` closed and proper). `c4-t3-s1-l1`/`s3-l1` Theorem 5
give: under `Her(M_c)` and OC-rel, "T3-BV total on rational starts" `iff` `H0(M_c)` `iff` every
exceptional rational start lies in a proper rational invariant variety. The analogue's first clause is
thus `not H0(M_c)`; its second clause (a variety through every exceptional rational start) is the other
side of the same equivalence. QED (hand joins: A1, `Her(M_c)`, OC-rel, all named in `CORE-c4-t3` §5).

**Corollary 4.1 (the frame alone does not decide it).** By `r2-g9-t3` Theorem C, a constant-field flow
with the same frame, a closed nowhere-dense null invariant set `S`, and a Zariski-dense set of rational
points of `S` that no certificate accepts, exists. So the analogue is **not refutable** from soundness,
countability, open boxes and rational invariant varieties; it needs the three-body structure
(non-integrability, the collision set, the Kepler strata). No such three-body construction is known:
`H0(M_c)` is open in both directions.

**Partial exact result (the algebraic exceptional points are covered).** Let `Str` be the union of the
standard algebraic strata: collinear configurations, mirror-isosceles (two equal masses), and homographic
(central-configuration) data with `L0 != 0`.

**Theorem 5 (hand; `rational_starts_of_the_standard_strata_are_decided`).**  Every rational start of
`Str ∩ M` is admitted with an explicit answer: a finite hit, or an escape, or a class-K certificate.

*Proof.* `c4-t3-s1-l4` (S1-l4): the collinear stratum never meets the promise set `X` (outer-gap
concavity), and the planar mirror and pair-axis isosceles strata never meet `X`; so their rational starts
have a finite hit or escape, decidable by the sign tower (`a1`–`a4`, taken as the README states them).
`c5-s2tail-C4`: for `L0 != 0` the classical families reduce to the homographic ones, and a rational
homographic start has a class-K certificate with `T = 0` (an exact Euler/Lagrange start on its
2-dimensional invariant family). QED. The program checks the pieces that are exact identities:
`the_spin_of_collinear_and_mirror_data_vanishes` (`L = 0` for collinear and mirror data),
`the_level_meets_a_homographic_family_in_codimension_four` (the family has codimension 4 in `M`), and
`the_lagrange_level_is_rational_for_rational_masses` (rational masses give a rational level).

**Corollary 5.1.** Any exceptional rational start of `M` lies **off** `Str`. So the "produce a proper
invariant variety/certificate for every exceptional rational point" clause is met for the algebraic
stratum: those points are not exceptional (they are decided), and their certificate/variety is explicit.
The open core is exactly the rational starts off `Str`, and for them the analogue is `H0(M_c)`.

**Remark 5.2 (the Kleinian reading).** "Produce a variety for every exceptional rational point" is the
`Z(c)`-membership test of `c4-t3-s2-l6`: a finite exact test on the ideal of `M_c`. Off `Str` that test
is `H0(M_c)`; on `Str` it is answered (Theorem 5). So the task's clause is done on the strata and open
off them. This is the same split `CORE-c4-t3` §6 records as the single most promising next step.

## 5. Why P(x0) and the analogue are the same wall

P(x0) asks for one rational start in `R(1/2, 30) \ Fam`. The analogue asks whether `R(Q) \ Fam` is
"large" (open-piece dense) or "thin" (a closed nowhere-dense set of positive rational content). By
`c5-s2tail-C5-a` Theorem 4 (up to Meyer): `int_M R != empty` implies `R(Q) \ Fam != empty`. So if `R`
has interior, `x0`'s fate is generic and the analogue's "large" branch holds; `x0` itself is then a
witness. If `int_M R = empty` (what Herman's conjecture predicts), `x0`'s fate is a `Pi-1` statement
about a closed nowhere-dense set, and the analogue is `H0(M_c)`. The two forms of the lemma are
therefore one question: **does a rational start on a closed nowhere-dense invariant set have a
certificate?** Open.

## 6. Joins made by reading, and sources

I **read**: the two lead leaves in full
([c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families](c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md),
[r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md));
[CORE-c4-t3](CORE-c4-t3.md) and [CORE-c5-s2tail](CORE-c5-s2tail.md); `LEAF_B.md`,
`CONTINUE.md`, `B-NONH-AUDIT.md`, `leaves/README.md`, `leaves/ROUND2.md`; the settings
and `what_is_left_is_open` of `three_bodies/general_theorem.totum.py`; and (for the
standard strata) the summaries of `c4-t3-s1-l4` and `c5-s2tail-C4` quoted in `CORE-c4-t3`.
I did **not** reopen `c4-t3-s1-l4` or `c5-s2tail-C4` themselves; Theorem 5 rests on the CORE
quotations of them and is a hand join, marked in the program.

| Source | Status |
| --- | --- |
| `c5-s2tail-C5-a-…`, sections 3, 4, 6, 7 | **read.** Setting, `R`, `x0`, the dichotomy up to Meyer, the Lyapunov target. |
| `r2-g9-t3-rational-points-on-thin-sets`, parts A–F | **read.** Theorem B, Theorem C, D.1, D.4, S1–S3. |
| `CORE-c4-t3` §1–6 | **read.** `H0(M_c)`, T3-BV, S2-l6, S3-l1 Theorem 5, the existence gate. |
| `CORE-c5-s2tail` §2C, §4, §5 | **read.** C3*, C4 (class-K iff homographic), statement P. |
| Serre, *A Course in Arithmetic*, ch. IV (Meyer / Hasse-Minkowski) | **quoted, from memory, not read.** Named `sorry`. `M(Q)` density rests on it. |
| Herman, ICM 1998 | **quoted, not read.** The slice-Herman `sorry` only. |
| Xiang Yu, arXiv 1911.12269 | **quoted (abstract/excerpts), not read.** Nothing here rests on it. |
| Pila-Wilkie 2006 | **quoted, not read.** Remark only. |
| T2 leaf Theorem 5 / axiom OC | **taken as stated by `r2-g9-t3`**, not re-audited. |

Hand joins (no program checks them): **J1** (uniqueness of solutions; the families are invariant both
ways), **J2** (the only non-collinear central configuration of three bodies is equilateral), **J3**
(null sets under diffeomorphisms; a proper real algebraic subset of a connected analytic manifold is
null; an open set of full measure is dense; subadditivity of Lebesgue measure), **J4** (projection from
a rational point of a quadric gives rational points dense), **J5** (rational half-angle tangents and
Pythagorean rotations are dense; implicit function theorem), plus the frame and OC read from T2, and
Theorem 4's equivalence (A1, `Her(M_c)`, OC-rel), and Theorem 5's stratum facts.

## 7. What is proved, exactly

* Program (exact, unconditional): `the_start_x0_is_admissible_at_time_zero`,
  `the_spin_of_collinear_and_mirror_data_vanishes`,
  `the_level_meets_a_homographic_family_in_codimension_four`,
  `the_lagrange_level_is_rational_for_rational_masses`, `the_virial_identity_holds_at_x0`,
  `a_rational_distance_triangle_from_rational_half_angle_tangents`,
  `the_second_point_of_a_rational_line_on_a_quadric_is_rational`,
  `interior_and_density_give_a_rational_point_and_nothing_else_follows`, and the finite sums of
  `a_closed_nowhere_dense_null_set_can_hold_every_rational_point_of_a_non_open_level`.
* Hand: Theorem 1 (P(x0) is `Pi-1`), Theorem 2 (`r2-g9-t3` B), Theorem 3 (Cantor), Theorem 4
  (reduction to `H0(M_c)`), Theorem 5 (standard strata are decided).
* Nothing here decides P(x0), `H0(M_c)`, `Her(M_c)` or C3*.

## 8. Relation to the two residuals

* **a-admission-r21 (C5 rational start).** The admission predicate for `x0` is P(x0), and it is open.
  This leaf re-derives `x0`'s time-zero admission self-containedly and fixes its logical form. It does
  **not** supersede `c5-s2tail-C5-a`; it uses that leaf's theorems and only rechecks the exact data.
* **a-admission-r26 (thin sets).** The thin-set dichotomy is restated for the three-body input set and
  reduced to `H0(M_c)`; on the standard strata it is decided (Theorem 5). It uses `r2-g9-t3` and does
  not supersede it.

## 9. Named sorries (the exact open steps)

`--sorries` lists these (one per line in the program):

1. `J2`: non-collinear central configurations are equilateral (`x0_is_off_the_collinear_mirror_and_homographic_families`).
2. `J3`: subadditivity of Lebesgue measure (Cantor lemma).
3. `Meyer's theorem` (indefinite rational form in `>= 5` variables has a rational zero).
4. **P(x0)** — `the_explicit_start_x0_keeps_the_floor_for_all_time`.
5. **`H0(M_c)`** — `no_rational_start_of_X_has_a_zariski_dense_orbit_in_its_level`.
6. **`Her(M_c)`** — `the_floored_set_of_the_slice_has_empty_interior` (Herman, quoted).
7. The standard-strata decidability join — `rational_starts_of_the_standard_strata_are_decided`
   (`c4-t3-s1-l4` + `c5-s2tail-C4`, by hand).

## 10. Not done

* No validated (interval) integration of `x0`; only the float run of `c5-s2tail-C5-a` is cited, and it
  is a guess.
* `c4-t3-s1-l4` and `c5-s2tail-C4` were not reopened; Theorem 5 rests on the `CORE-c4-t3` quotations.
* No `--sorries` run on `general_theorem.totum.py`: nothing here touches it, so its list is unchanged.
* No full test suite, no ruff, no pytest (as instructed). No other file was edited.
