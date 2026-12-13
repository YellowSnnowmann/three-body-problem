# b4-r-return-finite-tail-certificate: the finitely-specified invariant tail set, and the P pivot

Node R (also M0). Residual ids **r-return-r13** (forward-invariant Y) and **r-return-r18**
(finitely specified J). Program:
[`b4-r-return-finite-tail-certificate.chem.py`](b4-r-return-finite-tail-certificate.chem.py)
(`uv run chemlean`: 29 theorems; `--sorries`: 16 rest on 10 named steps).

**Status: reduced.** The lemma is not closed. What is shown: the M0-side demand
"produce a finitely specified forward-invariant Y inside X0 for every M0-case start" is
**equivalent** to the arithmetic-dynamical statement **P** (`R(d,S1) cap Q^8` is contained in
the homographic set `H`), and the two truth-branches of P are described completely (the
semialgebraic branch is provably complete **given P**; the failing branch forces a
non-semialgebraic certificate class `C'` that is specified but not validated). So this is not
another reduction to bare existence of `J`: it names the one open statement and gives the
complete alternative in either truth case, but it does not decide P or validate `C'`.
`strict_closed` is **false**: the blocking sorry is P itself (plus C3\* and `C'`).

This leaf **supersedes explicitly** nothing; it sharpens
[`m0-tail-spin-floor.md`](m0-tail-spin-floor.md) (whose open core is the same P),
[`r2-g4-ledger-K5-invariant-set-closure-decidable.md`](r2-g4-ledger-K5-invariant-set-closure-decidable.md)
(whose Proposition N excludes the robust enclosure route) and
[`b4-s2-tail-b4-algebraic-statement-p-pivot.md`](b4-s2-tail-b4-algebraic-statement-p-pivot.md)
(which proved the S2(b) pivot; the M0-side reduction here is the same pivot read for node R).

## Joins made by reading, and sources

Joins checked by no program (hand joins):

* **JA (tail compactness).** `U = T + e >= e` (energy `T - U = -e`, `T >= 0`); `U <= P/g` with
  `g` the smallest gap; a pair body is within `g` of the pair centre and the triangle inequality
  for the third body. Derived from scratch in `m0-confinement-bound.chem.py`; textbook, not read
  in a text.
* **JB (existence is trivial).** `J*(d)` (all states whose forward orbit keeps every gap `>= d`)
  is forward invariant, and a forward-invariant safe `Y` containing `x0` exists iff `NOHIT(d)`
  holds. `m0-tail-spin-floor` Theorem A, read; re-derived from the definition here.
* **JC (the pivot, on C3\* + J1-J7).** `Cert_K = R cap H` and `Dec_K` iff P. The geometric
  inclusions are theorems of `c5-s2tail-C4`; the set-algebra is machine-checked here and there.
* **JD (the obstruction).** Theorem E of `m0-tail-spin-floor`: a continuous lower bound `f <= g`
  for the infimum gap satisfies `f <= 0` on the closure of the hitting set. Read; a toy is here.
* **JE (the second-branch class).** No validated a-posteriori certificate passing exactly through
  a prescribed rational non-homographic point is known. This is a statement about the literature,
  not a theorem; it is why `C'` is *specified*, not *validated*.

Sources and read status:

| Source | Status |
| --- | --- |
| `CORE-c5-s2tail.md` (all) | **read in full.** Section 5 states P; section 6 names it the one open statement. |
| `LEAF_B.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` (r-return section 5, c5 verdicts) | **read.** The tree, the residual index r13/r18, the counts. |
| `m0-tail-spin-floor.md` (all) | **read in full.** Theorems A, B, B', E; Lemma S; the open core (item 5). |
| `m0-confinement-bound.md` (all) | **read in full.** The compact set `X0`. |
| `r2-g4-ledger-K5-invariant-set-closure-decidable.md` (all) | **read in full.** Proposition N, Corollary N3. |
| `c5-s2tail-C4-class-K-certificates-force-a-classical-family.md` (all) | **read in full.** Class K, Theorems 1-2, Cor 3-4, Prop 5-6, CK-fat/thin. |
| `b4-s2-tail-b4-algebraic-statement-p-pivot.md` (all) | **read in full.** The S2(b) pivot; reused. |
| `c5-s2tail-C5-a-a-rational-start-in-the-floored-set-off-the-families.md` | header, sections 1-4, 6-7 read. The explicit `x0`. |
| `c5-s2tail-C3-...md`, `c5-s2tail-C2-...md` | header + sections read. C3\*, C3-rot, Q-C2, M, G. |
| GMPS (arXiv 2207.14351), Zhao (CPAM), Fejoz 2002, Herman ICM 1998, Moeckel 2025 | **quoted, not read**, as the leaves above report. Nothing here rests on them. |
| Bochnak-Coste-Roy; Painleve; Liouville; Meyer's theorem | **textbook, from memory, not read.** Named joins only. |

No float run is used. Every number the program checks is exact (`Fraction`).

## 1. The lemma, stated precisely

Fix rational masses `m > 0`, `G = 1`, a regular level `E0 < 0`, `L0 != 0`, rational `d, S1 > 0`.
Let `M = M_{E0,L0}` be the planar fibre (a smooth 6-manifold), `Fl = {gmin >= d, diam <= S1}` in
`M`, and `R = R(d,S1) = {x in M : phi_t(x) in Fl for all t >= 0}`. Write `Q^8 = M ∩ Q^8` for the
rational points. Let `H` be the homographic set (three Euler orders, one Lagrange; on `M` a finite
union of 2-dimensional pieces).

**The M0 case** of a start `x0 in M` is: `x0 in R` — no hit (every gap `>= d` for all time) and
no passage beyond `S1` for all time. (The tree's M0 additionally asks for a proof of *this* case,
not a timeout; that is the case hypothesis here.)

**The lemma.** For every `x0 in R ∩ Q^8`, produce a *finitely specified* `Y`, forward invariant
under the flow, with `Y ⊆ X0` (the compact set of section 3), `phi_t(x0) in Y` for all `t >= 0`,
and `Y` proving `NOHIT(d)` on itself. The descriptions `J*(d)` and "the orbit closure of `x0`"
are **not** allowed. Then decide the pivot `R(d,S1) ∩ Q^8 ⊆ H` and the associated C3\*, CK-fat,
CK-thin, Q-C2, M and G statements; if every rational floored start is homographic, prove
completeness of the exact homographic certificate and the finite search for a hit/launch
otherwise; if not, specify and validate a non-semialgebraic class covering every rational
non-homographic compact-tail start.

## 2. The split

| ID | Lemma | Hypotheses | Conclusion | Needs | Supplies |
| --- | --- | --- | --- | --- | --- |
| L1 | Tail compactness | M0 case | tail orbit in a compact `X0` | JA | the ambient set of `Y` |
| L2 | Description-class reduction | any class `D` | "a `Y in D` for every start" iff `D` covers `R` | JB | the form of the lemma |
| L3 | The pivot | C3\*, J1-J7 | `D = K` complete iff P | JC | branch P-true equivalence |
| L4 | P-true branch | P, J5, J6 | exact homographic certificate + finite search | L3, J5, J6 | completeness of branch 1 |
| L5 | P-false branch | ¬P, C3\*, JD | no class-K or continuous `Y`; forces `C'` | L3, JD, JE | the alternative class |
| L6 | Witness routing | ¬P | a rational bounded non-homographic orbit exists | L3 | decides which branch |
| L7 | Assembly | L1-L6 | the lemma equals P + (C' if ¬P) | all | the verdict |

Coverage: L1 covers every M0 start (the tail is in `X0`). L2 shows the only content is the
description class. L3/L4 settle branch P-true completely. L5/L6 settle branch P-false as far as
the obstruction allows. L7 neither branch is closed: P is open and `C'` is unvalidated.

## 3. L1: the tail lies in a compact set (proved; joins JA by reading)

`m0-confinement-bound` proves: at every time `g < a` for any `a > P/e`, `P = m1m2 + m1m3 + m2m3`,
`e = -E0 > 0`; and if `R <= S1` for all `t >= t0` for the chosen nearest pair, then the diameter is
`< S1 + a` for all `t >= t0`. Hence

    X0 = { all gaps >= d, diameter < S1 + a },   a = 2 P / e,

contains the tail orbit. With the floor `gmin >= d`, `U <= P/d`, so `T = U - e <= P/d - e` is
bounded, and `X0` is closed and bounded (compact) in the centre frame once the closure
`gmin >= d` is taken. The program re-derives the arithmetic at exact samples
(`the_smallest_gap_is_below_a_above_P_over_e`, `the_kinetic_energy_is_bounded_by_P_over_d_minus_e`,
`the_tail_lies_in_a_compact_set`). The compactness itself (closed + bounded) is the hand join JA.

*Correction carried from the audit.* `X0` is not itself forward invariant: it stays fixed by the
hypothesis `R <= S1`, not by its own definition. This is why the lemma asks for a `Y ⊆ X0`
separately; `X0` alone is not a certificate.

## 4. L2: the description class is the only content (proved)

**Lemma L2.** Let `D` be any class of subsets of `X0`. Then "for every `x0 in R` there is `Y in D`
with `Y` forward invariant, `Y ⊆ Fl`, and `phi_t(x0) in Y` for all `t >= 0`" holds **iff** `R` is
contained in the union of the forward-invariant members of `D` that lie in `Fl`.

*Proof.* (`<=`) If `x0 in R`, the orbit of `x0` stays in `R`; a member `A in D` containing `x0`
covers the whole orbit by forward invariance. (`=>`) The whole orbit of `x0` lies in `Y ⊆ ∪ D`. A
finite union is a member, so a finite description is preserved. QED.

The maximal candidate is `R` itself: `R` is forward invariant and `R ⊆ Fl` (definition), and no
proper subset of `R` covers `R` (a covered point's orbit must lie in the subset). So `R` is always
a solution *if a description is not required*, which is exactly `m0-tail-spin-floor` Theorem A: the
word "finitely specified" carries all the content. The program checks both facts exhaustively on a
finite model (`a_forward_invariant_safe_set_certifies_exactly_the_orbits_it_contains`,
`the_description_class_is_complete_iff_it_covers_the_floored_set`,
`the_floored_set_itself_is_the_maximal_certificate`).

*What this buys.* The lemma is not a claim about existence (which is trivial) but about a class.
The next three sections name the classes and decide coverage.

## 5. L3: the semialgebraic class and the pivot (proved-conditional on C3\*)

**Class K** (`c5-s2tail-C4` section 1): a certificate is a pair `(A, T)` with `A ⊆ M` closed and
semialgebraic in `(q, v, 1/r)`, `A ⊆ Fl`, `A` forward invariant (any proof allowed), and `T >= 0`
with a validated prefix `[0,T]` and `phi_T(x0) in A`. Let `Cert_K` be the certified starts.

**Theorem L3** (pivot; `c5-s2tail-C4` Theorems 1-2 + `b4-s2-tail-...p-pivot`, read). Assume C3\*
and joins J1-J7. Then `Cert_K = R ∩ H`, and

    Dec_K  ⟺  P,     P : R(d,S1) ∩ Q^8 ⊆ H.

*Proof.* `Cert_K ⊆ R` (soundness, unconditional). Theorem 3.1: `Cert_K ⊆ H` (on C3\*, J1-J4, J7:
a class-K set with interior gives an invariant algebraic hypersurface of `M`, excluded by C3\*;
a thin one lies in `H`). Theorem 3.2: `R ∩ H ⊆ Cert_K` (the homographic set of the start's central
configuration is compact, semialgebraic, forward invariant, inside `Fl`; membership exact at
`T = 0`). So `Cert_K = R ∩ H`, whence coverage of `R ∩ Q^8` by `Cert_K` is exactly `R ∩ Q^8 ⊆ H`.
QED. The set algebra `(C = R) <=> (R ⊆ H)` under `C ⊆ R`, `C ⊆ H`, `R ∩ H ⊆ C` is machine-checked
here (`the_bookkeeping_equivalence_is_exact`, `the_pivot_for_the_m0_tail`).

C3\* is open (it contains Moeckel's no-partially-rigid-motion conjecture for unequal masses,
`c5-s2tail-C3` section 3, quoted). So L3 is conditional on C3\*.

## 6. L4: branch P-true is complete (proved given P)

Assume P holds. Then every rational floored start is homographic, and class K is complete on
`R ∩ Q^8`.

**(a) The exact homographic certificate.** A rational homographic state is Euler with a rational
ratio (a Lagrange/equilateral state has no rational vertices, join J6). Its homographic set on the
fibre is a finite union of polynomial equations and one sign condition, compact, forward invariant
and inside `Fl`. The exact certificate at `T = 0`: masses `(19, 38, 230)`, positions `(0, 1, 3)`
(so the Euler quintic `104 m1 + 63 m2 - 19 m3 = 0`), `lam = U/I = 451/18`, `z = 1`, `w = 5i`, so
`e = 25/2 - 451/18 < 0`, `l = 5`, and the apsis quadratic `e r^2 + lam r - l^2/2` has roots `1` and
`225/226`: every gap `>= 225/226` for all time. Machine-checked
(`a_rational_homographic_start_has_an_exact_certificate`).

**(b) The exact test.** `x0 in H(Q)` is decidable: non-collinear forces equilateral (J6 rules out
rational vertices); collinear reduces to the Euler quintic, whose rational roots are found among
the divisors of the leading and constant coefficients (rational root theorem). For masses `(1, 2,
3)` no order has a rational root, so no rational start has a class-K certificate
(`masses_1_2_3_have_no_rational_homographic_start`).

**(c) The complementary finite search.** Under P every rational start outside the homographic
certificate is *not* in `R`, so its orbit exits `Fl` in finite time (a hit or an escape beyond
`S1`); a validated forward integration detects the exit finitely. So the decision is finite and
exact, and the T2 dovetail is checked (`the_complementary_search_is_finite`;
`dovetail_halts_on_every_member_of_a_certified_set` in the pivot leaf). This is the **complete
alternative** the lemma asks for in the P-true case.

Hence **given P**, the lemma is proved: `Y =` the homographic set of the start's central
configuration, finitely specified, forward invariant, inside `X0`, proving `NOHIT`.

## 7. L5: branch P-false forces a non-semialgebraic class (obstructed, `C'` unvalidated)

Assume ¬P: there is `x0 in R ∩ Q^8` with `x0 not in H`. Then:

* **No class-K certificate** (Corollary 7.1 of `c5-s2tail-C4`, read): `Cert_K = R ∩ H` does not
  contain `x0`. Any certificate whose invariant set is a finite union of semialgebraic sets is a
  class-K certificate, so no such certificate exists.
* **No continuous lower-bound certificate** (join JD; `m0-tail-spin-floor` Theorem E, read). If
  the class is "a continuous function `f` of the exact data with `f <= g`" (`g` the infimum gap),
  then `f <= 0` on the closure of the hitting set. A rational floored start that is a limit of
  hitting starts gets `f <= 0` and no positive bound. So the class must be a genuinely
  *a-posteriori* object, not a continuous function of the data. The toy
  `a_continuous_lower_bound_vanishes_at_a_limit_of_hitting_starts` checks the limit step.

**The candidate class `C'`.** A forward-invariant set `A` that is *not* semialgebraic in
`(q, v, 1/r)`, the natural candidate being an a-posteriori validated analytic invariant object
through `x0` — a KAM torus or a stable/unstable manifold with an exact rational point on it. `C'`
is **specified** but **not validated**: a rational point is null in `M`, so the measure-theoretic
KAM statements (Chirikov, Arnold, Fejoz; quoted, not read) do not reach it, and no a-posteriori
theorem passing exactly through a prescribed rational point is known (join JE). Coverage of every
rational non-homographic member of `R` by `C'` is exactly the remaining obligation and is open
(`C_prime_a_validated_nonsemialgebraic_certificate_class`,
`the_second_branch_needs_a_nonsemialgebraic_class`).

*Honest note.* This section proves a **negative** constraint (the class cannot be semialgebraic or
continuous) and names the candidate. It does not prove `C'` works; claiming so would be the
unshown step.

## 8. L6: routing an exact witness

If ¬P holds, an exact rational witness `x0 in R ∩ Q^8`, `x0 not in H`, exists. Since `x0 in R`,
its orbit is floored and bounded **for all time**, so `x0` is a
**B-case start** (safe and bounded), not a HIT (`gmin >= d`), not a P start (a zero-speed escape
has unbounded diameter, contradicting `diam <= S1`), and not an O start (kind O has `sup R_n =
infinity`). So ¬P is exactly: **the B case contains a rational non-homographic orbit**. Routing the
witness: it belongs to the bounded branch, and its certificate must lie outside K and outside any
continuous-bound class. Equivalently, `P` is the statement that the bounded rational starts are
exactly the homographic ones. This locates the difficulty: not existence of `Y`, but the arithmetic
of which rational points lie on floored non-homographic orbits.

## 9. Verdict

* The lemma is **equivalent to P** (with C3\* for the semialgebraic impossibility side and `C'` for
  the failing side). It is **not** another reduction to existence of `J` (L2 shows existence is
  trivial); it names the one arithmetic-dynamical open statement.
* **Branch P-true is complete** given P (L4). **Branch P-false** is obstructed (L5) and its
  candidate class is unvalidated.
* **Neither branch is closed.** P is open; C3\* is open; `C'` is unvalidated. No rational start is
  decided. The lemma as posed is not proved.
* The pivot for node R/M0 is the same statement as the S2(b) pivot of
  `b4-s2-tail-b4-algebraic-statement-p-pivot`, read on the tail rather than on the crossing.

## 10. Open items, by name

* **P** (`R(d,S1) ∩ Q^8 ⊆ H`): open; the blocking sorry.
* **C3\***: open (contains Moeckel's unequal-mass problem).
* **`C'`**: the non-semialgebraic class, specified, not validated (JE).
* **CK-fat, CK-thin, Q-C2, M, G** (`c5-s2tail-C2/C3/C4`): open; these are the intermediate
  statements C3\* is equivalent to, not separate routes here.
* Joins J1-J7 (reused from `c5-s2tail-C4`), the tail compactness join JA, the existence join JB,
  the obstruction join JD.

## 11. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-r-return-finite-tail-certificate.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-finite-tail-certificate.chem.py
```

The first prints

```text
The M0-side lemma equals Statement P: a finitely specified forward-invariant Y in X0 for every
M0-case start exists iff P (R(d,S1) cap Q^8 in H). Branch P-true is complete given P (exact
homographic certificate + finite search). Branch P-false needs a validated non-semialgebraic
class C'. P and C' are the open statements; C3* is the structural one.
...: not finished (29 theorems; resting 16 on sorry)
```

The second lists 10 named steps: **C3\***, **J1** to **J7**, **P**, and **`C'`**. Not run:
pytest, ruff, `--sorries` on `general_theorem.chem.py` (as instructed for this fleet). No float
literal appears. Nothing was committed; no other file edited.
