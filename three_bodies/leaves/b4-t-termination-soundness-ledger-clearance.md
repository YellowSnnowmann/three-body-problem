# b4-t-termination-soundness-ledger-clearance: S+(V) for the three composites, the trip induction, and the seven clearance classes

Serves node **T** (residuals `t-termination-r2`-`r9`, `r19`) of [LEAF_B.md](../../LEAF_B.md),
integration group. Program:
[b4-t-termination-soundness-ledger-clearance.chem.py](b4-t-termination-soundness-ledger-clearance.chem.py).
Read [t1-hypothesis-ledger](t1-hypothesis-ledger.md) and
[t1-invariant-set-induction](t1-invariant-set-induction.md) first.

**Status: reduced, `strict_closed = false`.** This **v2 supersedes the first pass** of these two
files and does **not** repeat its reduction. Pass 1 cut `S+(V)` into the component soundnesses
and the seven classes `L, K, Rt, Z, E, W, C`, and reported all seven "open". Pass 2 keeps that
bookkeeping and changes the seven from **seven symmetric opens** into a **precise obstruction**,
using the class owners' v2 leaves:

* the seven classes are **four certificate families**, not seven independent obligations:
  an all-time invariant set (`C`, `Z`), no per-trip route (`K`, `Rt`), an equality condition
  (`E`, `L`), and a recurrence through a rational point (`W`); the program checks the family
  assignment (each class in exactly one family);
* for each family the intended dovetail certificate language — finite reads of the orbit,
  validated enclosures of the true flow, event searches — is **proved insufficient** by an exact
  finite model in the program: no finite read (5a), no event search (5b), no interval test
  (5c), no finite prefix (5d), no per-trip rate (5e);
* so the residue of `S+` is not a set of open computations but a named obstruction to the whole
  language, and the only in-repo route is the `H` invariant circle, which is open.

`status=proved` and `strict_closed=true` would need every step shown with no `sorry`, no
read-only join and no open reduction; they are not claimed. This leaf proves no three-body
dynamical fact: its program checks bookkeeping, the induction arithmetic, the Euler
counterexample, and five discrete obstruction models.

## Joins made by reading, and sources

Hand joins, no program checks them:

* **J1 (NOHIT).** `NOHIT(x, d)` means `r_ij(t) >= d` for all `t >= 0`. Read in
  `the_end_state.chem.py` line 11 and `negative_energy_tree.chem.py` line 9.
* **J2 (row ledger read).** The 40 rows and their statuses are the reading of
  `t1-hypothesis-ledger.md` section 5; only the 20 OPEN rows of the total reading are repeated,
  with their class and composite. A status is a claim about the repo, not a theorem.
* **J3 (induction).** Theorem A of `t1-invariant-set-induction.md` (hand proof, sections 3-4) is
  the driver; the program shows only its arithmetic (`T_n >= n tau0` by `repeats`, the Zeno sum
  `s + 2h = 2`). The stronger gluing of `b4-t-termination-invariant-induction` section 6 is read,
  not re-proved.
* **J4 (Euler start).** The homothetic motion is by hand (`fact_a_motion_exists`, quoted); the
  program checks the fall bound `4/(2 lambda) = 8/5 < 4` and `d < 1`. This is
  `t1-hypothesis-ledger` Lemma 4 (V_BAD): `C` is a separate obligation.
* **J5 (composite assembly).** An accepted `V` certificate is a finite list of component checks
  with the joins between them, read from `r2-g4-ledger-K5` sections 2-3 and the IMP/LEAF rows.
* **J6 (class statuses).** Which class is in which certificate family, and each class's sharpened
  status, is the reading of the v2 owner leaves `ledger-c -k -l -rt -z -e -w` (see section 3);
  none was re-audited here.
* **J-MODEL (the models).** Each finite model below is a discrete shadow; the true flow is joined
  to it by hand. chemlean has no flow, so every dynamical input is a named `sorry` or a `given`.

Sources, with read status (all read in this worktree unless said):

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read |
| `t1-hypothesis-ledger.md` + program, `t1-invariant-set-induction.md` | read |
| `b4-t-termination-ledger-rt.md` + program, `-z.md` + program | read in full |
| `b4-t-termination-ledger-k.md`, `-l.md`, `-c.md`, `-w.md`, `-e.md`, `-invariant-induction.md` | read (ledger-k/-l: sections and verdicts; the rest: status, key theorems, verdicts) |
| `b4-t-termination-soundness-ledger.md`, `CORE-c4-t3.md`, `B-NONH-AUDIT.md` sections 10-11 | read |
| `m0-confinement-bound.md`, `r2-g4-ledger-L1..L4` and `K1..K5` headers | read in part |
| notes 132, 178, 182; Herman, GMPS, Chazy, McGehee, Pila-Wilkie | **quoted only, not read**; nothing here rests on them |

No float run is used. Every number in the program is an exact fraction.

## 0. The composites and the statement

`x` is an exact rational start (masses, positions, velocities), `G = 1`, hit distance `d > 0`.
The promise is `X = {E < 0, NOHIT(d), no escape with positive limit speed}`. The three composite
verifiers of node T are

    V_STAY    = (A, S1, S2, R, M0, M1, M2)      answer: the three stay (kind B)
    V_PARTING = (P1, P2, P3)                    answer: one leaves with no speed to spare (kind P)
    V_SWINGING = (O1, O2, O3)                   answer: arbitrarily large returns (kind O)

Fix a composite `V` with a finite witness `w`; `V(x, w) = accept(k)` means its components, run in
order on `x` and `w`, all pass and the output is kind `k`. The statement is

> **S+(V).** For every exact `x` with `E < 0` and every `w`: if `V(x, w) = accept(k)` then
> `x` has kind `k`, **and** `NOHIT(x, d)` holds for all `t >= 0`.

Write `S(V)` for the first half read on the promise `X` (the task's reading) and `C(V)` for the
second (`accept(k)` implies NOHIT):

    S(V):  for all x in X, all w: V(x,w)=accept(k) implies x has kind k   (promise reading)
    C(V):  for all exact x with E<0, all w: V(x,w)=accept(k) implies NOHIT(x,d) for all t>=0
    S+(V) = S(V) and C(V)

**Why the promise reading is not enough (J4).** `t1-hypothesis-ledger` Lemma 4 exhibits `V_BAD`
with `S(V_BAD)` true and an exact start with `E < 0` (Euler: masses `1, 1, 1` at `-1, 0, 1`, at
rest, `E = -5/2`) that `V_BAD` accepts as `STAY` but that hits before `t = 2`. The program
re-checks `8/5 < 4` and the smallest gap passing `d`. So `S+`, not `S`, is the obligation.

## 1. The reduction, and the sharpened residue

**Theorem 1 (assembly of a composite; J5).** `S+(V)` holds iff

* (i) every component `H` of `V` is sound on `X` (its per-component `S(H)`, the `CHK`/`LEAF` rows);
* (ii) the joins between consecutive components hold (the `IMP`/`LEAF` rows);
* (iii) `V` certifies `NOHIT(x, d)` for all `t >= 0` (class `C` restricted to `V`).

*Proof.* (ii) says each component's conclusion is the next's hypothesis, so a successful run
yields the last component's conclusion, which is the kind `k` — that is `S(V)` on the promise.
(iii) is exactly `C(V)`. So `S+ = S and C`. A verifier cannot be sound on `X` if a component is
not, and cannot certify `NOHIT` if it does not check the floor. ∎

**Reduction to the seven classes.** By `t1-hypothesis-ledger` section 6, the 20 OPEN rows of the
total reading partition into `L, K, Rt, Z, E, W, C`. The program checks the composite/class
assignment:

    V_STAY:     L, K, Rt, Z, C     (rows S2.*, R.*, M0.*, M1.*, M2.*, S1.TRUE_ORBIT)
    V_PARTING:  L, E, C            (rows P1.LAUNCH, P2.*, P3.FLOOR_TAIL)
    V_SWINGING: W                  (rows O1.*, O2.*, O3.*)

`L` and `C` are **shared** between `V_STAY` and `V_PARTING`; `W` is `V_SWINGING` only; `K, Rt, Z`
are `V_STAY` only; `E` is `V_PARTING` only.

**Sharpening (new in v2).** Pass 1 counted the STAY tail as three classes (`Z` plus the two `C`
rows `M0.FLOOR_TAIL`, `S2.FLOOR_TAIL`). They are not independent: the S2(b) engine's totality is
the **single** row `NB(d, S1)` = "`gmin >= d` and `R <= S1` for all `t >= t0`"
(`b4-s2-tail-b4-finite`, section 5; `b4-t-termination-ledger-z` section 5, read). Its two halves
are exactly the radius row (class `Z`) and the tail-floor rows (class `C`). The program checks
that `Z`'s single row and the two tail-floor rows are those two disjoint halves. So the STAY tail
is **one** named row with two halves, not three obligations.

## 2. The invariant-set induction that drives the trip recursion

**Theorem A** of `t1-invariant-set-induction` (hand proof there, sections 3-4; J3), restated as
the driver of `V_STAY`. Fix masses, `G`, `d > 0`, energy `E`. `K` is a set of real launch states;
`chi_K` halts on every rational state and decides the real set `K`; `tau: K -> (0, infinity]`;
`Phi` maps `{y in K : tau(y) < infinity}` to `K`. Hypotheses:

* (a) `chi_K` decides `K` at the rational start `x0`, evaluated once;
* (b) floor `d` on every trip `[0, tau(y)]`, and `phi_{tau(y)}(y) = Phi(y)`;
* (b2) no Zeno: `tau(y) >= tau0 > 0` for all `y in K` (or the trip times diverge);
* (c) `u(y) >= u0 > 0` on `K` and a **nonincreasing** `D` with `diam <= D(u(y))`;
* (d) invariance: `Phi(K) subset K`.

Then for rational `x0` with `chi_K(x0)`: the orbit exists for all `t >= 0`, `NOHIT` holds for all
`t >= 0`, the diameter is at most `D(u0)`, and either there is a last trip `tau = infinity` or
infinitely many trips each returning to `K`. **Item 2 is exactly `C(V_STAY)`.**

The program checks the arithmetic: `T_n >= n tau0` by `repeats` (`with_a_least_trip_time...`),
and the Zeno sum `s + 2h = 2` with `s < 2` (`trip_times_that_halve...`) that shows (b2) is
needed. Where the leaves `S, R, M` deliver (b), (c), (d) is that leaf's join J4 and the class
leaves of section 3. **Where `H` supplies `D(u)` inside the polar band, that is the named
interface; the induction itself needs only that such a `D` exists, not how.**

## 3. The seven classes are four certificate families: the precise obstruction

**Definition (intended certificate language).** The dovetail of node T accepts a start by a
finite object built from: finitely many **exact reads** of the orbit at bounded times; a
**validated enclosure** of the true flow (a robust box); an **event search** over increasing
horizons; and a finite list of rational inequalities. Its soundness is `S+` and its totality is
T3. The seven classes are the residue of `S+` (Theorem 1); each class needs one certificate
family. The program checks (`the_seven_classes_fall_into_four_certificate_families`) that the
seven fall into four families, each class in exactly one.

| Family | Classes | Exact obstruction (owner leaf, cited) |
| --- | --- | --- |
| all-time invariant, `Pi_1` | `C`, `Z` | no finite read decides it; negation only semidecidable |
| no per-trip route | `K`, `Rt` | margin not forced by per-trip rates; `Rt` unconditional reading false |
| equality condition | `E`, `L` | empty interior; no interval test decides it |
| `Pi_2` recurrence | `W` | no finite prefix decides membership; needs a rule through a rational point |

**The model theorems (program, exact, finite; joined to the flow by J-MODEL).**

* **5a. No finite read (family `C, Z`).** For every horizon `h = 0..12` there are a NOHIT model
  orbit and a hitting model orbit that agree at every time `<= h`. So a certificate whose only
  dynamical input is finitely many exact reads up to a fixed horizon accepts a NOHIT and a hitting
  orbit alike: it is not both sound and complete. `NOHIT` is all-time `Pi_1`. (Owner: `ledger-c`
  section 2, `ledger-z` section 3.)
* **5b. Event search semidecides the negation only (family `C, Z`).** The event search halts
  exactly on the orbits that fail the clearance. So the negation is semidecidable and the row
  itself is confirmed by no search; any method that answers "the row holds" on silence is unsound.
  This is the precise form of `LEAF_B.md`'s "silence from an event search does not prove this
  case". (Owner: `ledger-z` section 4.)
* **5c. Equality has empty interior (family `E, L`).** Every rational neighbourhood of the
  critical speed contains a strictly greater speed, so an interval or box that accepts the
  equality also accepts a strict start (unsound) or must reject both (incomplete). Class `E`
  (`P2.EQUALITY`, `P2.EXACT_STATE`) and the class-`L` boundary (`E3 = 0`, the `E-pair` tie) are
  the same equality obstruction. (Owners: `ledger-e`, `ledger-l` section 6, `CORE-c3-p2`.)
* **5d. No finite prefix (`W`).** For every horizon `h` there are a kind-O and a not-kind-O model
  orbit that agree on `[0, h]`. So `W`'s four rows are not decided by a finite prefix; the rule
  must be an all-time invariant over a real set, which the published Cantor sets do not supply for
  a rational start. (Owner: `ledger-w` sections 4, 6.)
* **5e. No per-trip rate forces a uniform margin (`K`).** For each exponent `q = 2..5` the
  recurrence `u -> u - u**q` is strictly decreasing and positive from `u = 1/4` for six steps, so
  `|d_n| <= K u_n^q` for every `q` is consistent with the margin falling to 0; the limit argument
  (a strictly decreasing positive sequence with `u -> u - u^q` has infimum 0) is by hand.
  (Owner: `ledger-k`, K1-K5.)
* **5f. `Rt`'s unconditional reading is false.** With a circular limiting binary the eccentricity
  gate `K_a u^3` falls below every `eta > 0`, so "the notes' hypotheses hold at every crossing"
  does not follow and is false in the circular case. The usable statement is conditional on
  `e_inf > 0`. (Owner: `ledger-rt`, Theorem 6.)

So each family is obstructed for the intended language:

* the `L` class owner's obstruction is the same: `L`-sound holds, but `L` *as an unconditional
  statement over all admitted inward crossings is an open condition* on the orbit (its
  `E3 / E-pair` part is a conjunction of strict inequalities), which no interval method decides;
* by `r2-g4-ledger-K5` Proposition N and `c4-t3-s3-l3` Theorem 2 (quoted), a **robust** box
  enclosure can never certify `F(I) subset int I` for a returning (area-preserving) orbit, so the
  all-time-invariant family cannot be closed by a validated enclosure either;
* `Z` may not be a finite union of semialgebraic sets (`b4-s2-tail-b4-algebraic-statement-p-pivot`
  Corollary 7.1, quoted), so an invariant for it lies outside the semialgebraic class.

**Conclusion (the precise obstruction).** The residue of `S+` for the three composites is not a
list of open computations awaiting longer searches: it is a named obstruction. Every class needs
an all-time invariant set, an equality witness, or a `Pi_2` recurrence, and each of the four
families is proved undecidable by the intended certificate language (5a-5f). The only in-repo
route that supplies such an object is the `H` invariant circle, which is open.

## 4. Per-composite residue

By Theorem 1 and section 3, with `NB(d, S1)` the single STAY-tail row of section 1:

    S+(V_STAY)     = [soundness of A, S1, S2, R, M0, M1, M2] and K and L and NB(d, S1) and Rt
    S+(V_PARTING)  = [soundness of P1, P2, P3]               and L and E and P3.FLOOR_TAIL
    S+(V_SWINGING) = [soundness of O1, O2, O3]               and W

with `L` shared and `C` shared (`NB(d,S1)` for STAY; `P3.FLOOR_TAIL` for PARTING). None of the
classes is closed and no component's soundness is shown here. The four named `sorry`s in the
program are `S+` for each of the three composites and the seven-class closure.

**Residual IDs covered** (`B-NONH-AUDIT.md` section 10): `t-termination-r2` (soundness `S+`),
`r3`-`r8` (classes `L, K, Rt, Z, E, W`), `r9` (class `C`), `r19` (the invariant-set induction).
`r10-r18` (dovetail, checking, sign, coverage) belong to `b4-f-foundations-method-logic-core` and
the `t2`/`t3` leaves; coverage (T3) belongs to `CORE-c4-t3.md`.

## 5. Named interfaces (stated, not used)

* **I-H-MARGIN.** The diameter bound `D(u)` of induction hypothesis (c), equivalently the common
  margin `u0` of class `K`, inside the polar band. Owned by subtree `H`.
* **I-H-CIRCLE.** A finitely described forward-invariant set with `R <= S1`, which closes class
  `Z` (`ledger-z` section 7). The `H` invariant circle is the route.
* **H-EINF.** `e_inf > 0`, the input class `Rt`'s conditional form is on (`ledger-rt`; an input,
  not a threshold). Part of class `Rt` lands here; nothing else does.

No result here depends on `H`.

## 6. Checks

```sh
uv run chemlean three_bodies/leaves/b4-t-termination-soundness-ledger-clearance.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-soundness-ledger-clearance.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-soundness-ledger-clearance.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-soundness-ledger-clearance.chem.py
```

Recorded exactly. Both `chemlean` calls print the three `@main` lines and

    ...chem.py: not finished (19 theorems; resting 4 on sorry, 2 on assumptions)

exit 0. `--sorries` lists exactly the four named gaps: `s_plus_of_the_stay_composite`,
`s_plus_of_the_parting_composite`, `s_plus_of_the_swinging_composite`,
`the_seven_classes_are_obstructed_and_none_is_closed`. `ruff check` prints "All checks passed!";
`ruff format --check` prints "1 file already formatted". No float run. `--sorries` on
`general_theorem.chem.py` is unchanged (this leaf touches no program it uses). Markdown under 500
lines.

## 7. Verdict

**reduced, `strict_closed = false`.** `S+(V)` for the three composites is the component
soundnesses and the seven classes (Theorem 1, exact, bookkeeping checked). Beyond pass 1, this
pass shows the seven are **four certificate families** and that the intended dovetail certificate
language decides **none** of them (5a-5f, exact finite models), so the residue of `S+` is a named
obstruction, not a set of open searches; and it shows the STAY tail is one row `NB(d, S1)`, not
three. No class is closed and no component's soundness is shown here. The `H` invariant is the
named interface. This is a sharpened reduction and a precise obstruction, not closure.
