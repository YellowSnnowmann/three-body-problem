# b4-t-termination-ledger-z (v2): class Z of the t1 soundness ledger (row M0.RADIUS_ALL_TIME)

Group **t-termination**, strategy "T1 soundness ledger and clearance". Class Z ("no more
excursions") is the single ledger row **`M0.RADIUS_ALL_TIME`**: a finite check that no later
passage beyond the section `S1` happens, i.e. `R(t) <= S1` for all `t >= t0`. Inventory residual
**t-termination-r6** (the `r1-r9` line of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10), the same
row as **x-integration-r15**.

Program: [b4-t-termination-ledger-z.totum.py](b4-t-termination-ledger-z.totum.py)
(`uv run totum`: "not finished (10 theorems; resting 2 on sorry, 2 on assumptions)";
`--sorries` lists the two named sorries; `ruff check` and `ruff format --check` clean).

## Status

**reduced**, and sharper than v1. This **v2 supersedes v1** of these two files. It does **not**
repeat v1's reduction; it **refutes** it, then pins the row to a named open statement and adds two
obstructions. In one paragraph:

* **v1's reduction is refuted as a reduction** (section 2). v1 reduced the row to "an all-time
  forward-invariant confinement set `Y` exists". For the **true orbit** the two statements are
  *logically equivalent* — `Y` = the orbit tail always works — so the step is a tautology and
  reduces nothing. The program checks the equivalence over every orbit of a finite model, and that
  the two start-sets are equal. This is the "existence alone is empty" point that
  [m0-tail-spin-floor](m0-tail-spin-floor.md) already made (its Theorem A: a forward-invariant `J`
  with gaps `>= d` exists **iff** `NOHIT(d)`); v1 reintroduced it.
* **The row is exactly case (iii) of the m0 last-trip dichotomy** (section 5), hence exactly the
  single named open input `NB(d,S1)` of the S2(b) engine, and at a fixed level Statement P. This
  is the new, precise reduction: the row is a *named* open statement with a *known* equivalence,
  not an anonymous "invariant exists".
* **Two obstructions** (sections 3, 4): no finite read of the orbit decides the row (uniform in
  the horizon, strengthening v1's one-sample-set `Theorem C`), and an event search semidecides the
  **negation** of the row and only the negation (the row is co-semidecidable, confirmed by no
  search — the precise form of "silence from an event search proves nothing").
* **`S1` is start data** (section 6, v1 Lemma F, kept).

Not shown: a positive all-time certificate for any non-homographic rational start. So
`strict_closed = false`; class Z is not closed, and no rational start is decided either way.

## The lemma

`LEAF_B.md` node M0: "No subsequent passage beyond S₁. Prove confinement for all later times and
still prove S2. Silence from an event search does not prove this case." The row
`M0.RADIUS_ALL_TIME` is "certify that no later passage beyond `S1` happens": `R(t) <= S1` for all
`t >= t0`, `R` the far body's distance from the middle of the nearest pair. It is the case
hypothesis of case (iii) of [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) section 5 ("to
prove M0 for a given start one must show `R <= S1` for all later times, or a forward-invariant set
inside `X0` that contains the state at `T0`"). The other two cases are the outward unbounded last
trip (case (ii), node R, kind P) and infinitely many turns (case (i), node O, kind W).

## 1. The row as data

The program carries the 40 ledger rows of [t1-hypothesis-ledger](t1-hypothesis-ledger.md) and
checks that class `Z` is exactly `["M0.RADIUS_ALL_TIME"]`, that it is one of the 15 promise-open
rows, that it is still OPEN in the total reading (it is not one of the five clearance rows), and
that the six classes together are the 15 promise-open rows. So under the promise reading class Z
is all of node M0 that is left: `M0.CONF` is already a leaf (`m0-confinement-bound`) and
`M0.FLOOR_TAIL` is DOM.

## 2. R1: v1's orbit-tail step is a tautology, not a reduction (refuted as a reduction)

v1's `Theorem B`: *the row holds for the orbit `x` iff there is a forward-invariant set `Y` with
`R <= S1` on `Y` and `x(t0) in Y`.* The theorem is **true**, but it is **not a reduction**: for the
**true orbit** the two sides are equivalent for the trivial reason that `Y` = the orbit tail always
works.

**Model (program, exhaustive).** A finite state set `{0,1,2,3}` with `R = (0,1,1,2)` and `S1 = 1`.
For every next-step map `f : {0,1,2,3} -> {0,1,2,3}` and every start `s`:

* **row** `:=` the orbit of `s` has `R <= S1` at every time (all `40` steps; the orbit is periodic
  by then);
* **v1RHS** `:=` some subset `Y` is forward invariant (`f(Y) ⊆ Y`), has `R <= S1` on `Y`, and
  contains `s`.

`the_orbit_tail_equivalence_is_a_tautology_not_a_reduction` checks `row ⟺ v1RHS` over all `4^4`
maps and all starts; `the_confinement_set_exists_for_every_orbit_the_row_holds_of_and_no_other`
checks the two **sets of starts** (over maps × starts) are equal. So v1's right-hand side is the
row itself — true of every confined orbit, false of every other — and supplying it is identical to
supplying the row.

**Join J-FLOW** carries the model to the flow: the true orbit's tail `{x(t) : t >= t0}` is forward
invariant (`x(t+s) = phi_s(x(t))`, the semigroup property), so `Y` = tail witnesses `v1RHS`
whenever the row holds. The `=>` direction is the one-line argument `Y` invariant + `R <= S1` on
`Y` + `x(t0) in Y` ⟹ `R(x(t)) <= S1`. So the equivalence is immediate in the continuum too, with
no dynamics beyond the semigroup property.

**Conclusion.** v1's step is **refuted as a reduction**. It is a restatement of the row, and it
left both of the row's named sorries open for exactly that reason. The correct target is the
*positive certificate* of section 8, which is a different object.

## 3. O1: no finite read of the orbit decides the row (uniform in the horizon)

v1's `Theorem C` exhibited **one** bad sample set (the 33 points `k/4`, `k = 0..32`, on `[0, 8]`).
The correct statement is uniform, and the program proves it.

**Theorem O1 (model).** For every horizon `h` in `0..12` there are a confined model orbit and an
escaping model orbit that agree at **every** time `<= h`.

*Proof.* Take `confined(t) = 1` for `t in [0, h+8]` and `escaping(t) = 1` for `t in [0, h]`, then
`escaping(h+j) = 1+j` for `j = 1..7`. They agree (both `1 = S1`) on `[0, h]`; `confined` stays at
`1 <= S1`; `escaping` reaches `8 > S1`. The program checks all `h in 0..12`.

**Consequence.** A certificate whose only dynamical input is finitely many exact reads of the orbit
at times bounded by any fixed `h` accepts a confined and an escaping orbit alike, so it is not both
sound and complete. Since a finite certificate's read set is bounded, **no finite-read certificate
decides the row**; the missing input is an all-time statement, exactly `LEAF_B.md` lines 7-8
("finite integration ... is evidence only up to its certified endpoint", join J-TAIL). This
subsumes v1's `Theorem C` and removes its dependence on a particular sample spacing.

## 4. O2: the event search semidecides only the negation (co-semidecision)

The row's failure is a **finite event**: a later passage beyond `S1` happens at some rational time
`t > T`, and a validated enclosure of the flow certifies it (a crossing is a finite event; enclosures
converge). So enumerating horizons `T = 1, 2, 3, ...` gives a procedure that **halts on every
`¬Z` start**.

**Theorem O2 (model).** For every map and start, the event search `∃ t. R(t) > S1` halts exactly on
the orbits the row fails of.

*Proof.* On the model the search is `any R > S1 along the orbit`, which the program checks equals
`¬ row` for every map and start. The continuum statement is the same: `∃ t >= 0. R(t) > S1`
witnessed at rational `t`.

**Consequence.** The **negation** of the row is semidecidable (`Σ⁰₁`: a finite crossing is a
witness); the row itself is **co-semidecidable** and confirmed by no search. So any method that
"searches for excursions and answers class Z on silence" is **unsound** — the precise form of the
task's "silence from an event search proves nothing". A positive answer needs an all-time
*certificate*, not a longer search. This is the structural reason the S2 engine's step 4 must inject
an invariant (`TAILCERT`), as [b4-s2-tail-b4-finite-m0-ledger-join](b4-s2-tail-b4-finite-m0-ledger-join.md)
section 5 puts it.

## 5. ID: the row is exactly case (iii) of the m0 dichotomy, hence the named open input

The dichotomy (join **J-DICH**, from
[b4-s2-tail-b4-finite-m0-ledger-join](b4-s2-tail-b4-finite-m0-ledger-join.md) sections 2, 4; the
trip facts F1-F4 and the no-finite-accumulation lemma, read): every orbit with `NOHIT` is exactly
one of

* **(i)** infinitely many turns;
* **(ii)** finitely many turns and a final unbounded trip;
* **(iii)** finitely many turns and every trip bounded.

**Theorem ID.** `row(x) ⟺ case (iii)(x)`.

*Proof.* (iii) ⟹ row: let `T0` be the largest right end of a trip (`T0 = 0` if none); then
`R(t) <= S1` for all `t >= T0`. Row ⟹ (iii): `R <= S1` for `t >= T0` means the trips lie in
`[0, T0]`; by J-DICH every trip is the opening leg, has a turn, or is unbounded above; a trip in
`[0, T0]` cannot be unbounded above, and the turns have no finite accumulation, so there are
finitely many turns and all trips are bounded. QED.

The program's model exhibits all three cases:
`the_row_is_exactly_the_bounded_tail_case_of_the_dichotomy_in_the_model` checks, over every map and
start, that the row holds iff the eventual cycle has no state with `R > S1` (case (iii)), that the
escaping case (ii) is a cycle entirely above `S1`, and that the **oscillating case (i)** — a cycle
crossing `S1` and returning, the row false, the last passage not unbounded — also occurs. v1's
framing named only (ii)/(iii) and missed (i).

**Consequence of ID.** With `R` (node R) excluding case (ii) and the O/M1/M2 leaves handling case
(i), class Z is the case-(iii) obligation: a bound on the *last* trip. By
[b4-s2-tail-b4-finite-m0-ledger-join](b4-s2-tail-b4-finite-m0-ledger-join.md) section 5 the S2(b)
engine's totality is **exactly** `NB(d, S1)`: "`gmin >= d` and `R <= S1` for all `t >= t0`". The
`R <= S1` half of `NB(d,S1)` **is** the row; the `gmin >= d` half is the `NOHIT` hypothesis. By
[b4-s2-tail-b4-algebraic-statement-p-pivot](b4-s2-tail-b4-algebraic-statement-p-pivot.md)
Theorem 4.1 (read), at a fixed regular level the S2(b) decision is equivalent to **Statement P**
(`R(d,S1) ∩ Q^8 ⊆ H`: every rational floored-and-bounded start is homographic). So:

> **class Z = the row `NB(d, S1)` = the case-(iii) confinement obligation of M0 = (at a fixed
> level) Statement P.** The three are the same open statement.

(The two constants differ: the row asks `R <= S1` for the far body; `NB(d,S1)` asks the same;
Statement P's set `Fl(d,S1)` asks the diameter `<= S1`, and [m0-confinement-bound](m0-confinement-bound.md)
bridges the two by the explicit `a = 2P/(-E)`: `R <= S1` gives diameter `< S1 + a`. Both readings
are "no further excursion past a fixed section".)

This is the sharpened reduction. It is **not** v1's step: it names the obligation, gives the exact
equivalence, and forbids the trivial route (section 2).

## 6. F: the section constant is a function of the start

`m0-confinement-bound` guards one line: "not checked: whether `rho` and `C` there are fixed in
advance or depend on the orbit's later history." **Lemma F** (v1, kept):
`S1 = max(8 rho, 2 C / K)` is a function of the masses, `G`, the energy `E`, the total spin `L` and
the hit distance `d` only. By [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) J7 and
`fact_what_is_left.totum.py` lines 315-420 (read): `rho`, `C`, `K` carry only `W = -E`, `L`, `d`,
`G`, the masses. So `S1` is one number for the whole orbit — the independence from later history
the leaf left unchecked. Program: `the_section_constant_carries_the_two_explicit_bounds` shows the
two consequences any `R >= S1` uses (`R >= 8 rho`, `R K >= 2 C`), the explicit-size hypothesis of
the pull theorem.

## 7. The H interface (left to the H fleet)

By section 5, a positive certificate for the row is a forward-invariant set `Y` with `R <= S1` on
`Y` and the state at `t0` in `Y`; and by section 3 it may not be a finite-read object, and by
[K5 Proposition N / c4-t3-s3-l3](c4-t3-s3-l3-sitnikov-test-model.md) Theorem 2 (quoted) it may not
be a robust box. The one route in this repo that produces such a `Y` for a family is the H invariant
circle (H43, notes 183/184): a separating invariant circle on the polar-band surface delivers a
forward-invariant set inside `{gaps >= d, R <= S1}`. **Interface, stated and not touched here:** the
H fleet delivers, for a start in the polar-band family, a finitely described forward-invariant `Y`
with `R <= S1` on it; class Z then holds for that start by section 2's sound bookkeeping
(`a_radius_that_never_increases_stays_below_the_section`), and the row `NB(d,S1)` is reduced to it.
No dependency of this leaf lands elsewhere: class Z is self-contained up to the invariant's
existence.

## 8. What is not shown (the open core)

By section 5 the only missing step is the **existence of a positive all-time certificate** for a
non-homographic rational confinement start:

* sections 2 and 3 rule out the trivial and the finite-read routes;
* section 4 rules out any "search and answer on silence";
* by [b4-s2-tail-b4-algebraic-statement-p-pivot](b4-s2-tail-b4-algebraic-statement-p-pivot.md)
  Corollary 7.1 (read, quote), if Statement P fails then a non-homographic rational start has **no**
  certificate whose invariant set is a finite union of semialgebraic sets (join J-BOX); any
  certificate for it lies outside that class (an analytic invariant torus);
* [m0-recurrence-excludes-nothing](m0-recurrence-excludes-nothing.md) (read) shows recurrence and
  the Lagrange-Jacobi identity supply no such certificate (a countable rational set is null;
  `I'' = 4E + 2U` needs an upper bound on `U`, which is the same margin).

So the two named sorries (`a_class_z_certificate_exists_for_every_rational_confinement_start`,
`the_class_z_row_is_the_open_core_and_this_leaf_is_a_sharpened_reduction`) are the existence of that
certificate, and `strict_closed = false`.

## Sources, and whether I read them

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` (sections 5, 10, 11) | read |
| `t1-hypothesis-ledger.md` (the row, section 6 class Z) and `.totum.py` | read |
| `m0-dichotomy-last-trip.md` (J1-J7, F1-F4, section 5 corrections) | read |
| `m0-confinement-bound.md` | read |
| `m0-recurrence-excludes-nothing.md` | read |
| `m0-tail-spin-floor.md` (Theorem A: existence `≡ NOHIT`) | read |
| `b4-s2-tail-b4-finite-m0-ledger-join.md` (F1-F4, Lemma A, the total M0 engine, `NB(d, S1)`) | read in full |
| `b4-s2-tail-b4-algebraic-statement-p-pivot.md` (Statement P, Theorem 4.1, Corollary 7.1) | read in full |
| `b4-x-integration-fix-r-m0-m2.md` (r48-r51: M0 reconciled) | read |
| `CORE-c4-t3.md`, `CORE-c5-s2tail.md` | read |
| `c4-t3-s3-l3-sitnikov-test-model.md` (header, Theorem 2 "no box trap") | header and the quoted theorem read |
| `fact_what_is_left.totum.py` (`S1`, `rho`, `C`, `K` definitions; the far-body pull) | statements and definitions read, not every proof |
| `the_end_state.totum.py` line 11 (the NOHIT convention) | read via the leaves |
| v1 of this file (`b4-t-termination-ledger-z.md`) | read; superseded and its section-2 step refuted here |
| notes 41, 89, 132, 178, 182; GMPS, Herman, Alekseev, McGehee, Moser | **not read**; quoted in the leaves above. Nothing here rests on them. |

## Joins made by reading (no program checks them)

* **J-ROW.** Each row (id, status in both readings, class) is my reading of
  `t1-hypothesis-ledger.md` and `LEAF_B.md`; checked as data only.
* **J-NOHIT.** `NOHIT(x, d)` is `r12, r13, r23 >= d` for all `t >= 0` (`the_end_state.totum.py`
  line 11). Used in the words of the row only.
* **J-FLOW.** The true orbit is a curve `t -> (R(t), R'(t))`; `R` is `C^2` off collisions with
  `R'' <= -K/(2 R^2) < 0` while `R >= S1` (`fact_what_is_left`, read). Sections 2, 3, 4 rest on it;
  totum has no flow, so each model theorem is joined to the flow by hand.
* **J-DICH.** The trip facts F1-F4 and no finite accumulation of turns
  (`b4-s2-tail-b4-finite-m0-ledger-join` sections 2, 4, read). Section 5's `row ⟺ (iii)` uses it.
* **J-TAIL.** The row is `sup_{t>=t0} R(t) <= S1`; a finite list of exact evaluations cannot decide
  it (`LEAF_B.md` lines 7-8). Section 3's models are exact.
* **J-BOX.** `r2-g4-ledger-K5` Proposition N and `c4-t3-s3-l3` Theorem 2 (quoted): a robust box
  cannot trap a returning orbit, so a non-homographic certificate must be of invariant-curve type.
  Section 7's interface and section 8 cite it.
* **J-P.** Section 5's identification with `NB(d,S1)` and Statement P quotes
  `b4-s2-tail-b4-finite-m0-ledger-join` section 5 and the pivot leaf Theorem 4.1.

## Checks

```sh
uv run totum three_bodies/leaves/b4-t-termination-ledger-z.totum.py
uv run totum --sorries three_bodies/leaves/b4-t-termination-ledger-z.totum.py
uv run ruff check three_bodies/leaves/b4-t-termination-ledger-z.totum.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-ledger-z.totum.py
```

Recorded exactly. The first prints

```text
class Z: row M0.RADIUS_ALL_TIME; 40-row ledger, 15 promise-open; uniform no-finite-read: True
  v1 orbit-tail step refuted as a tautology: True ; start sets equal: True
  event search semidecides only the negation: True ; row = dichotomy case (iii): True
  status=reduced, strict_closed=false
three_bodies/leaves/b4-t-termination-ledger-z.totum.py: not finished (10 theorems; resting 2 on sorry, 2 on assumptions)
```

exit 0. The second lists exactly two named sorries:
`a_class_z_certificate_exists_for_every_rational_confinement_start` and
`the_class_z_row_is_the_open_core_and_this_leaf_is_a_sharpened_reduction`. `ruff check` prints
"All checks passed!" and `ruff format --check` prints "1 file already formatted". Markdown leaf is
under 500 lines.

Full `ruff`, `pytest` and `--sorries` on `general_theorem.totum.py` belong to the final judge.
`LEAF_B.md`, the README, `CONTINUE.md` and the earlier leaves were not edited. No commit was made.
