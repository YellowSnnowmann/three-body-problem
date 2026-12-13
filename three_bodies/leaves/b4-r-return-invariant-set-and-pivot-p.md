# b4-r-return-invariant-set-and-pivot-p: the tail set Y and the per-start criterion (not P)

Nodes **R** and **M0** of [LEAF_B.md](../../LEAF_B.md). Residual ids **r-return-r13**
(forward-invariant Y) and **r-return-r18** (finitely specified J). Kind: new math, and a
correction of a reduction. Program:
[b4-r-return-invariant-set-and-pivot-p.chem.py](b4-r-return-invariant-set-and-pivot-p.chem.py)
(`uv run chemlean`: 31 theorems; `--sorries`: 6 named steps).

**Status: reduced, with the pivot corrected.** The earlier version of this leaf (and the sibling
[b4-r-return-finite-tail-certificate](b4-r-return-finite-tail-certificate.md)) reduced the lemma
to Statement **P**. That reduction is at the **wrong target**. The lemma, as asked, is **per
start**, and under the natural (semialgebraic) certificate class `K` it holds for a start `x0`
**iff `x0` is homographic** — a **decidable exact test**, not the uniform open statement `P`.
What this leaf shows:

* the M0 tail lies in one fixed compact `X0`, with the **corrected** diameter level
  `D0 = S1 + a` (the section radius `S1` and the smallest-gap bound `a` are independent);
* for a fixed class `D`, the lemma for a start `x` is **exactly** "`D`'s safe forward-invariant
  members cover the orbit of `x`" (existence alone is trivial; the class is the content);
* **class `K`, per start: the lemma holds iff `x0 ∈ H`** (C4's theorem, read, applied to the
  tail state), a **decidable exact test**; the tail state `x(T0)` is homographic iff `x0` is, so
  the lemma's irrational object is decided by a rational test on `x0`;
* **`P` is the uniform statement** ("every rational from-zero confined start is homographic").
  The uniform statement over the M0-case starts **implies** `P` and is genuinely different from
  the per-start lemma (Part F). So "the lemma equals `P`" holds only for the uniform S2(b)/T3
  reading;
* for a **non-homographic** start there is **no** class-`K`, **no** region-type and **no**
  continuous-rank certificate; the only candidate is a measure-null a-posteriori analytic
  invariant object — the class `C'` — which is specified, not validated.

`strict_closed` is **false**: C3\* is open, `C'` is unvalidated, and J1-J7 are read-only joins.
No rational start's fate is decided by this leaf.

## Sources, with read status

| Source | Status |
| --- | --- |
| [c5-s2tail-C4](c5-s2tail-C4-class-K-certificates-force-a-classical-family.md) (all) | **read**. Class K, Theorem 1 (`A ⊆ H`), Theorem 2 (`H ∩ R ⊆ Cert_K`), Cor. 3-4, the exact homographic test (§5), L0=0 (§7). |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) (all) | **read**. §5 states P; §6 names it the one open statement. |
| [b4-s2-tail-b4-algebraic-statement-p-pivot](b4-s2-tail-b4-algebraic-statement-p-pivot.md) (all) | **read**. The S2(b) pivot; `Cert_K = R ∩ H`; `Dec_K ⟺ P`. Reused. |
| [b4-r-return-finite-tail-certificate](b4-r-return-finite-tail-certificate.md) (all) | **read**. The sibling reduction to P; **corrected here** (Parts C, D, F). |
| [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) (all) | **read**. The turn/trip split; the object `T0`; "case (iii) is not a free consequence". |
| [m0-confinement-bound](m0-confinement-bound.md) (all) | **read**. `g < a = 2P/(-E)`; `R ≤ S1` gives diameter `< S1 + a`. |
| [m0-tail-spin-floor](m0-tail-spin-floor.md) (all) | **read**. Theorem A (existence `=` NOHIT), Theorem B (region ⇒ invariance both ways), Theorem E (continuous bound vanishes). |
| [r2-g4-ledger-K5](r2-g4-ledger-K5-invariant-set-closure-decidable.md) (all) | **read**. Proposition N (no robust enclosure trap), Corollary N3. |
| [c5-s2tail-C5-a](c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md) (all) | **read**. `M(Q)` dense up to Meyer; `int R ≠ ∅ ⟹ R(Q)\Fam ≠ ∅`; the explicit rational `x0`; Thm 5 (closed nowhere-dense sets with no rational point). |
| [c5-s2tail-C3](c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.md) (via the pivot) | **read**. C3\*; the families and dimensions. |
| `LEAF_B.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` (r-return section), `the_end_state.chem.py` (J statements) | **read**. The tree, the residual index r13/r18, the object of M0. |
| Moeckel 2025; Herman ICM 1998; Bochnak-Coste-Roy; Painlevé; Liouville; Chenciner-Montgomery; Lagrange (equilateral CC) | **quoted, not read.** Named only where the C-leaves name them; a named `sorry` where load-bearing. |

No float run is used in this leaf's checks. Every number the program checks is exact
(`Fraction`); the float run to `t = 10^5` quoted in §8 is from
[c5-s2tail-C5-a](c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md), is
named as a float, and is evidence only, not a proof.

## 1. The lemma, and its three defects

The task: *for an exact start produce a forward-invariant set `Y` inside
`X0 = {gaps ≥ d, diameter < S1 + a}`, containing the state at `T0` (the last re-entry to
`R ≤ S1`), with NOHIT on `Y` for all time; equivalently produce the finitely specified `J` of
`the_end_state`.* Three defects, all repaired here.

1. **The description class is unstated.** "Finitely specified" carries all the content. If it
   means only that `Y` is *determined* by the start, `Y =` the orbit closure of the tail start
   works and the lemma is a **tautology** of the M0-case hypothesis. But the orbit closure is not
   a finite *checkable* description: the sibling
   [b4-r-return-finite-tail-certificate](b4-r-return-finite-tail-certificate.md) §1 and
   [m0-tail-spin-floor](m0-tail-spin-floor.md) Theorem A exclude it for exactly this reason, so
   that reading is vacuous. If it means a fixed checkable language, the lemma is a statement about
   that language. This leaf fixes the natural language: the **semialgebraic class `K`**.
2. **The object is the tail state, not the start.** The lemma names the **state at `T0`**,
   `x(T0) ∈ R(d,D0)`. The start `x0` need **not** be confined from time 0: before the last
   re-entry the orbit can be on a trip whose diameter exceeds `D0` (only the tail satisfies
   `R ≤ S1`; [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) §4 keeps `S* =
   max(sup_{[0,T0]}, S1 + a)`). So `x0` and `x(T0)` are different objects (Part E), and the
   earlier "clean reading `x0 ∈ R(d,D0)`" restricts to a smaller class of starts.
3. **The diameter level is `S1 + a`, not `S1`.** `S1` bounds the far distance `R`; `a > P/(-E)`
   bounds the smallest gap. The diameter is `< S1 + a`, and the floored set must use
   `D0 = S1 + a`, **independent** of `S1`. The sibling
   [b4-r-return-finite-tail-certificate](b4-r-return-finite-tail-certificate.md) says so in its
   §3 but writes `Fl = {gmin ≥ d, diam ≤ S1}` in its §1 and its `P`; the level the tail occupies
   is `D0`, so `P` is stated here with `D0`.

Nothing is weakened and no case is dropped: `D0 = S1 + a` is the level M0 supplies.

## 2. Setting

Planar, `G = 1`, rational masses, exact rational start, `E = -e < 0`, `L ≠ 0`, hit distance
`d > 0`, section `S1`, `a = 2P/e`, `P = m1m2 + m1m3 + m2m3`. Put

    D0 = S1 + a,   X0 = Fl = {gmin ≥ d, diam ≤ D0},   R = R(d,D0) = {x : φ_t(x) ∈ X0 ∀ t ≥ 0}.

`H` is the homographic set (three Euler orders, one Lagrange; two-dimensional pieces on the
fibre). `M(Q) = Q^8` are the rational points. An **M0-case start** is one that is NOHIT (every
gap `≥ d` for all `t`) and bounded, i.e. confined after its last re-entry `T0` (case (i) or (iii)
of [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md)).

**Class-K certificate** ([c5-s2tail-C4](c5-s2tail-C4-class-K-certificates-force-a-classical-family.md)
§1): a pair `(A, T)` with `A ⊆ X0` closed, semialgebraic in `(q, v, 1/r)`, forward invariant,
and a validated prefix up to `T` with `φ_T(x0) ∈ A` (exact at a rational point when `T = 0`).

## 3. Part A: the tail in one compact set (proved)

`m0-confinement-bound`: at every time `g < a`; and on the tail `R ≤ S1` gives
`diam < S1 + a = D0`. With the floor `gmin ≥ d`, `U ≤ P/d`, so `T = U - e ≤ P/d - e` is bounded;
`X0` is closed and bounded, hence compact. Program: `the_diameter_is_below_S1_plus_a`,
`the_tail_diameter_is_below_S1_plus_a_at_samples`, `the_kinetic_energy_on_the_floor_is_bounded`,
`the_tail_is_a_compact_set`.

**`X0` is not itself forward invariant.** It stays fixed by the hypothesis `R ≤ S1`, not by its
own definition. This is why a separate forward-invariant `Y` is demanded.

## 4. Part B: the class is the only content, per start (proved)

**Lemma B.** Let `D` be a class of subsets of `X0`. For a start `x` the lemma "there is `Y ∈ D`,
`Y` forward invariant, `Y ⊆ X0`, `orbit(x) ⊆ Y`" holds **iff** `orbit(x)` meets the union of the
forward-invariant members of `D` in `X0`.

*Proof.* (`⇐`) Forward invariance keeps the orbit of a covered point inside its member.
(`⇒`) The whole orbit of `x` lies in `Y ⊆ ∪ D`. **[]** The program checks both halves
exhaustively on `{0,1,2}` (`a_forward_invariant_safe_set_certifies_exactly_its_orbits`,
`the_description_class_is_the_only_content`), and that the orbit closure is the least closed
forward-invariant set through the start
(`the_orbit_closure_is_the_least_forward_invariant_set_through_the_start`).

**The NOHIT clause is automatic:** a forward-invariant `Y ⊆ X0` has `gmin ≥ d` on every orbit in
`Y`, by the definition of `X0`. So the lemma is not about existence of `Y` for an unrestricted
description (the forward orbit of the tail state is always one) but about the class `D`.

## 5. Part C: the per-start class-K criterion is `x0 ∈ H` (main result)

**Class K** is a fixed finite language ([c5-s2tail-C4](c5-s2tail-C4-class-K-certificates-force-a-classical-family.md)
§1), the natural reading of "finitely specified". The two theorems of that leaf (read, not
re-proved):

* **(Theorem 1, on C3\* + J1-J4, J7)** every class-K set lies in `H`; so a class-K-certified
  start is homographic;
* **(Theorem 2, on J5)** every homographic start with `E < 0`, `L ≠ 0` has a class-K certificate
  (its homographic set, exact at `T = 0`).

**Theorem C (per start).** Assume C3\* and J1-J7. For an M0-case start `x0`, the class-K lemma
holds **iff `x0 ∈ H`**.

*Proof.* (⇒) A class-K `Y` for the tail state `x(T0)` has, by Theorem 1, `Y ⊆ H`; so
`x(T0) ∈ H`. By J7 `H` is invariant both ways, so the whole orbit of `x0` lies in `H`, hence
`x0 ∈ H`. (⇐) Let `x0 ∈ H`. Its homographic set `A` (one central configuration, `z` on the
Kepler ellipse) is closed, semialgebraic, forward invariant, and contains the whole orbit
(Theorem 2, J5). Because `x0` is an M0-case start, on the tail `R ≤ S1`; a homographic orbit is
periodic in `R`, so `R ≤ S1` for **all** `t`; then `diam < S1 + a` for all `t`, and with NOHIT
the whole ellipse `A ⊆ X0`. So `(A, 0)` is a class-K certificate. **[]** Program:
`class_K_certifies_exactly_the_points_of_R_in_H`,
`the_per_start_class_K_lemma_is_homographic_membership`, `cert_K_equals_R_cap_H`.

**Two consequences, both used below.**
* **Decidability.** `x0 ∈ H` is decidable by an exact test
  ([c5-s2tail-C4](c5-s2tail-C4-class-K-certificates-force-a-classical-family.md) §5):
  non-collinear forces the equilateral configuration, which has no rational vertices (J6), so
  `x0 ∉ H(Q)`; collinear reduces to the Euler quintic for the shape, whose rational roots are
  found by the rational root theorem, together with the exact linear condition `v_a = w c_a`
  (one complex `w`) on the velocities. Program: `masses_1_2_3_have_no_positive_rational_euler_root`,
  `a_rational_triangle_that_is_not_central_is_not_homographic`.
* **The irrational object is decided rationally.** The tail state `x(T0)` is generally
  irrational, so "`x(T0) ∈ H`" is not a rational test — but by J7 it equals "`x0 ∈ H`", a test on
  the exact start. Program: `homographic_membership_is_a_property_of_the_whole_orbit`.

So the per-start lemma is **completely decided** by a decidable predicate. This is the
correction: the earlier reduction left it open as `P`.

## 6. Part D: `P` is the uniform statement, not the lemma (the correction)

Define:

* **the per-start lemma** `L(x0)`: Part C; `L(x0) ⟺ x0 ∈ H`;
* **the uniform statement** `U`: every rational M0-case start is homographic;
* **P**: `R(d,D0) ∩ Q^8 ⊆ H` — every rational from-zero confined start is homographic.

Since `R(d,D0) ∩ Q^8 ⊆ {rational M0-case starts}` (a from-zero confined start is an M0-case
start), `U ⟹ P`. The converse needs `R(d,D0)` to contain every rational M0-case start, which
fails exactly when a start has a pre-tail excursion beyond `D0` (defect 2, Part E). Program:
`the_uniform_class_K_statement_implies_but_is_not_the_pivot_P` — exhaustively, the uniform
statement over `S ⊇ R` implies `P` over `R`, and is **strictly stronger** for some `(R,S)`.

**So "the class-K lemma equals `P`" is true only if the lemma is read as the uniform S2(b)/T3
obligation** ("every rational input"), which is the reading of
[CORE-c5-s2tail.md](CORE-c5-s2tail.md) §5 and
[b4-s2-tail-b4-algebraic-statement-p-pivot](b4-s2-tail-b4-algebraic-statement-p-pivot.md). As
**the lemma is actually worded** ("for an exact start"), it is the per-start statement, decided
by `x0 ∈ H`. Program: `the_uniform_statement_is_P_not_the_per_start_lemma`.

**The pivot set algebra** is unchanged and machine-checked:
`the_pivot_bookkeeping_is_exact`: for `(R, H, C)` with `C ⊆ R`, `C ⊆ H`, `R ∩ H ⊆ C`, one has
`(C = R) ⟺ (R ⊆ H)`. This is the S2(b) pivot, correct for the uniform reading.

## 7. Part E: the object is the tail state (the start may differ)

`R(d,D0) = {x : orbit(x) ⊆ X0}` is contained in `S = {x : some forward tail of x lies in X0}`,
and the inclusion is **strict** in general (a point that leaves `X0` and later returns and stays
is in `S` but not in `R`). Program:
`the_tail_state_is_the_object_and_the_start_need_not_be_confined`. So the M0-case start `x0` and
the object `x(T0) ∈ R(d,D0)` are different, and the earlier "read `x0 ∈ R(d,D0)`" is a strict
restriction. It does **not** change the per-start criterion (Theorem C), which is about the tail
state and the start equally, through `H`.

## 8. Part F: the non-homographic case is obstructed; only `C'` remains

Assume `x0` is an M0-case start, `x0 ∉ H` (so the class-K lemma fails for `x0`, by Theorem C).
Then:

* **no class-K certificate** (Theorem C, Theorem 1): `Y ⊆ H` is impossible for an `H`-free orbit;
* **no region-type certificate in `K`** (Theorem 1, and C4's CK-fat via C3\* + J3): a semialgebraic
  region-type `Y` would lie in `H`, of dimension 2. [m0-tail-spin-floor](m0-tail-spin-floor.md)
  Theorem B adds that a compact forward-invariant `Y` that is the closure of its interior is
  invariant **both ways**, forcing a safe past and `Y = Y_inf` (program toy
  `an_injective_map_maps_a_set_onto_its_image`, Liouville both ways;
  [r2-g4-ledger-K5](r2-g4-ledger-K5-invariant-set-closure-decidable.md) Proposition N);
* **no continuous-rank certificate** ([m0-tail-spin-floor](m0-tail-spin-floor.md) Theorem E and
  Corollary B'): a strictly decreasing barrier on positive measure is a first integral; program
  toy `a_strict_barrier_is_a_first_integral_on_positive_measure`.

So a certificate beyond `K`, if it exists, is a **non-semialgebraic, a-posteriori analytic**
invariant object through the exact tail state — a KAM torus or a stable manifold with an exact
rational point on it. By Theorem B such an object is either region-type (hence invariant both
ways, with a safe past) or, if not, `mu`-null; the leaf's candidate is the `mu`-null case. That is
the class **`C'`**, **specified, not validated**: a rational point
is null in the fibre, so positive-measure KAM statements do not reach it, and no a-posteriori
theorem passing exactly through a prescribed rational point is known. Program:
`the_nonhomographic_case_has_no_semialgebraic_or_region_certificate`.

**Is the non-homographic case realised?** It needs a rational non-homographic M0-case start,
i.e. `¬U` of §6. Since a rational from-zero confined start is an M0-case start,
`¬P ⟹ ¬U`, so `¬P` would realise it; and `¬P` is **open**. In the regime of
[c5-s2tail-C5-a](c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md) it is the
single Π-1 statement `P(x0)` for the explicit rational `x0` there, where a float run to `t = 10^5`
stays inside. So the `C'` branch is **specified but not known to be non-vacuous**: an honest
obstruction, not a realisation.

## 9. What the lemma equals, precisely

* **(literal reading, class unstated)** if the orbit closure of `x(T0)` is accepted as a
  description — only *determined* by the start, not a finite checkable one (§1) — the lemma is a
  tautology of the M0-case hypothesis. Vacuous.
* **(per start, class K)** `L(x0) ⟺ x0 ∈ H`, **decidable** (Theorem C). This is the lemma as
  worded.
* **(uniform, class K)** `U`, which implies `P` and is the S2(b)/T3 obligation. `P` is open.
* **(`¬L`)** the `C'` obligation, specified, not validated.

So the earlier headline "the lemma equals `P`" is **false for the lemma as worded**: the lemma is
per start and decidable; `P` is the uniform statement. Program:
`the_per_start_lemma_holds_iff_the_start_is_homographic`,
`the_uniform_statement_is_P_not_the_per_start_lemma`,
`the_homographic_case_is_decided_and_complete`.

## 10. Interface to H

Subtree H (the polar band) is owned elsewhere. This leaf uses **no** H theorem, and H supplies
neither `S`, `T2` nor `T3`. The `¬L` branch's analytic object `C'` is the same obligation the H
fleet's invariant-circle work (`H41-H44`, Herman's theorem) would feed, but through `C'`, not
through class K; the two fleets do not double-count.

## 11. Sub-lemmas checked by the program

All exact (`Fraction`) and finite; the program ends "31 theorems; resting 10 on sorry, 2 on
assumptions", no theorem `false`:

1. Part A: `the_diameter_is_below_S1_plus_a`, `..._at_samples`,
   `the_kinetic_energy_on_the_floor_is_bounded`, `the_tail_is_a_compact_set`.
2. Part B: `a_forward_invariant_safe_set_certifies_exactly_its_orbits`,
   `the_description_class_is_the_only_content`,
   `the_orbit_closure_is_the_least_forward_invariant_set_through_the_start`,
   `the_floored_set_itself_is_the_maximal_forward_invariant_certificate`.
3. Part C: `class_K_certifies_exactly_the_points_of_R_in_H`,
   `the_per_start_class_K_lemma_is_homographic_membership`,
   `homographic_membership_is_a_property_of_the_whole_orbit`, `cert_K_equals_R_cap_H`.
4. Part D / pivot: `the_uniform_class_K_statement_implies_but_is_not_the_pivot_P`,
   `the_pivot_bookkeeping_is_exact`.
5. Part E / no-gos: `the_tail_state_is_the_object_and_the_start_need_not_be_confined`,
   `an_injective_map_maps_a_set_onto_its_image`,
   `a_strict_barrier_is_a_first_integral_on_positive_measure`.
6. Part F arithmetic: `masses_1_2_3_have_no_positive_rational_euler_root`,
   `a_rational_triangle_that_is_not_central_is_not_homographic`,
   `the_homographic_m0_case_start_has_an_exact_class_K_certificate_inside_X0` (masses
   `(19,38,230)`, apsis roots `1` and `225/226` exactly).

Named `sorry` (what `--sorries` lists): **C3\***, **J1** (Liouville), **J2-J5** (BCR; no compact
component; Step Z; Kepler), **J6-J7** (rational vertices; families invariant both ways), **P**
(uniform), and **`C'`**. The 2 "assumptions" are the `given`-theorems of Part A.

## 12. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-r-return-invariant-set-and-pivot-p.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-invariant-set-and-pivot-p.chem.py
uv run ruff check three_bodies/leaves/b4-r-return-invariant-set-and-pivot-p.chem.py --output-format=concise
uv run ruff format --check three_bodies/leaves/b4-r-return-invariant-set-and-pivot-p.chem.py
```

The first prints

```text
The M0-tail lemma is PER START: a class-K forward-invariant Y in X0 covering the tail orbit
exists iff the start is homographic -- a decidable exact test, NOT Statement P. P is the uniform
S2(b) coverage of every rational confined start (Part F: uniform implies P). For a non-homographic
start there is no class-K, no region and no strictly falling rank certificate; only the analytic
class C' can serve, and C' is unvalidated.
...: not finished (31 theorems; resting 10 on sorry, 2 on assumptions)
```

The second lists the six named steps above (the other "on sorry" are the theorems that call
them). `ruff check` passes; `ruff format --check` reports the file already formatted. Not run:
pytest, ruff on the whole tree, `--sorries` on `general_theorem.chem.py` (as instructed for this
fleet). No float literal appears. No other file was edited; nothing committed; subtree H
(`h-*`, `r3-*`, `h4-*`, `CORE-H-*`) was not touched.

## 13. Honest status

* **The correction.** The lemma as worded is **per start** and, under class K, is **decided** by
  the exact test `x0 ∈ H` (conditional on C3\*). The earlier reduction to `P` is the **uniform**
  statement; it is not the lemma. This is the main new content.
* **Still open.** C3\* is open (it contains Moeckel's no-partially-rigid-motion problem for
  unequal masses, quoted). The uniform `P` is open. The `¬L` branch reduces to `C'`, which is
  specified, not validated, and is not known to be non-vacuous.
* No step weakens a theorem, widens a bound, or drops a case. Every join is listed above.

`status`: **reduced** (the pivot corrected; the `¬L` branch is the single open `C'` obligation).
`strict_closed`: **false**.
