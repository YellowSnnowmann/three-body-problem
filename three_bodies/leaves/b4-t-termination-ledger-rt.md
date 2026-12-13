# b4-t-termination-ledger-rt: class Rt of the T1 ledger

Serves node **T1** of [LEAF_B.md](../../LEAF_B.md) via the T1 hypothesis ledger
([t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 6), class **Rt**, which owns the two
rows **R.TRIP** and **R.SPACE_EQUAL_MASS** (open in both readings). It supplies the `Rt`
conjunct of the `V_B` soundness join in
[b4-t-termination-soundness-ledger](b4-t-termination-soundness-ledger.md) section 3.
Inventory residual **t-termination-r5** (class Rt); it meets **r-return-r4** (the circular
limit). Kind: new-math plus a refutation of the unconditional reading. Program:
[b4-t-termination-ledger-rt.chem.py](b4-t-termination-ledger-rt.chem.py) (`uv run chemlean` and
`--sorries` both print `ok (13 theorems; resting 9 on assumptions)`, **no `sorry`**).

This leaf **supersedes** the previous draft of this file where they differ. The previous draft
called Rt "reduced" with a three-way split `Rt-1/Rt-2/Rt-3`. This leaf makes two changes: it
shows the **unconditional reading does not follow** (the note hypotheses fail exactly in the
circular case, which is a real dynamical case rather than an assumption), and it **decides** the
note-182 branch (it is idle in both regimes) instead of leaving it "open". It attacks the class
itself, not an easier neighbour, and it does not repeat the previous reduction.

## Status

**the unconditional reading is false and does not follow; the conditional form is
proved-conditional.** `strict_closed = false`.

* **The lemma, read unconditionally, is not a consequence of the other hypotheses and is false
  in the circular case.** "The hypotheses of notes 132/178/182 hold at every later crossing" *does
  not follow* from `E < 0`, NOHIT and a zero-speed departure: if the limiting binary is circular
  then `e_inf = 0`, and note 132/178 condition (2) (`|A(R)|/m >= eta`) fails at every sufficiently
  large crossing, for every `eta > 0` (Theorem 6, program). So `e_inf > 0` is an extra hypothesis,
  not optional. Whether a circular-limit zero-speed departure actually occurs is exactly the open
  residual (below); either way the usable statement is conditional on `e_inf > 0`.
* **The corrected statement Rt\*** (below) is **proved-conditional**: the non-drift of every
  constant is proved (Theorems 1–5); equal inner masses in space go by note 179 (Theorem 11);
  the note-182 branch is decided idle in both regimes (Theorems 7–9). Rt\* rests on the named
  hand proofs, on the interface `H-EINF` (`e_inf > 0`, an input), and on note 179's audited
  route (FL-eq, SP, G131).
* **The one residual is the circular limit** (`e_inf = 0`), which is **outside Rt\*** and keeps
  both rows off a proved reading. It is class R's circular branch, carried by
  [b4-r-return-circular-limit-sorries](b4-r-return-circular-limit-sorries.md); it is **not** a
  drift problem, and it is **not** covered by note 182.

Neither finding closes node R or discharges either ledger row: the conditional statement names
the hypothesis under which the rows would move, and the circular case is left where it was.
No rational start is decided, and no node closes.

## 1. What class Rt is

The ledger ([t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 5) has one row per hypothesis
of each composite verifier's soundness proof; the class **Rt** is two of the 20 total-reading
OPEN rows:

| Row | Reading | Rt covers it because |
| --- | --- | --- |
| `R.TRIP` | node R applied "at any trip index": the note obstruction must hold at every later crossing, not only the first | the notes' hypotheses at every crossing, non-drifting (§3) |
| `R.SPACE_EQUAL_MASS` | node R's extra case, equal inner masses in space | the equal-mass route (§5) |

The sibling row `R.NOTES_132_178_182` is already **LEAF**:
[r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) checks the hypotheses at
**one** crossing, by reading notes 41/132/178/182. `R.TRIP` is the *uniformity* of that record
("at every crossing, constants that do not drift"); `R.SPACE_EQUAL_MASS` is the equal-mass
extension. Closing Rt would turn both rows OPEN → LEAF.

The lemma to be attacked, in one sentence: *the hypotheses of notes 132/178/182 hold at every
later crossing of the R argument, with constants that do not drift, and the equal-inner-mass
spatial case is covered.* The **hypotheses** are note 132 section 2 (read in full): a fixed
nearest pair during one visit, `R >= R_0`, `M >= R^C`, the eccentricity condition
`|u x (q x u)/m - q/|q|| >= eta`, a positive distance floor, bounded `|Y x V|`, and inner spin
slack.

## 2. The two readings, and the theorem that separates them

* **Unconditional Rt.** For every later crossing of a zero-speed departure, all the note
  hypotheses hold. — **does not follow from the other hypotheses, and is false in the circular
  case**, by §3.
* **Conditional Rt\*.** *Let the start be exact with `E < 0` algebraic, `L` algebraic, NOHIT at
  floor `d > 0`, a zero-speed departure, a fixed nearest pair on the tail, and `e_inf > 0`. Then
  at every integer crossing `R >= R_e` of the tail the hypotheses of note 178 (note 132 if
  planar) hold with `eta = e_inf/2`, `C = C(H,D,E,L,d,e_inf,masses)`, `R_e` fixed; the constants
  are the same at every crossing and every trip index; equal inner masses are covered by note
  179.* — **proved-conditional**, §4–§5.

The program separates them: Theorem 6 shows the unconditional reading fails; Theorems 1–5, 7–9
and 10–11 make up Rt\*.

## 3. The unconditional reading does not follow: the circular limit

**Theorem 6 (program `the_unconditional_reading_fails_in_the_circular_limit`).** Suppose the
limiting binary is circular, so `A_inf = 0` and `e_inf = |A_inf|/m = 0`. Then for every `eta > 0`
there are crossings `R` at which `|A(R)|/m < eta`.

*Proof.* Note 41 section 2 (J-lim) gives `|A(R) - A_inf| <= K_a R^{-3/2} = K_a u^3` with
`u = R^{-1/2}` (J-tri for the triangle step, as in the previous draft). With `A_inf = 0` this is
`|A(R)|/m = K_a u^3/m`. Choose the radius by `u < x_eta`, `x_eta^3 = eta m / K_a`; then
`K_a u^3 < eta m`, i.e. `|A(R)|/m < eta`. The radius `R > x_eta^{-2}` exists and the tail is
unbounded (J-u0). QED.

At those crossings condition (2) of notes 132 and 178 fails. So the class, *as stated*, does not
follow from `E < 0`, NOHIT and the zero-speed departure, and it is false whenever the limiting
binary is circular: the hypothesis `e_inf > 0` is an input, not a consequence. This is the
interface
**H-EINF** of [r2-g9-t3-effective-thresholds](r2-g9-t3-effective-thresholds.md) section 7
("a certified rational `eta <= e_inf/2` ... it is an input, not a threshold"). Nothing in
`E < 0`, NOHIT, or the zero-speed departure forbids a circular limiting binary; only the
conjunctive hypothesis of the R argument that uses notes 132/178 excludes it, by fiat.

This is why the previous draft's "Rt-3 open" is too soft: the class is not merely unclosed, its
literal statement fails in the circular case. The conditional Rt\* of §2 is the form that holds.

## 4. Rt\* is proved-conditional: the non-drift

The point of "constants that do not drift" is that on the *single* leg under contradiction the
crossing radius `R` grows without bound, yet the constants stay put.

**Theorem 1** (program `the_fixed_gate_does_not_drift_with_the_crossing_radius`). With
`|A_inf| = m e_inf`, `|A(R)-A_inf| <= K_a u^3 <= m e_inf/2`, the normalised eccentricity
`|A(R)|/m >= e_inf/2 =: eta`. `eta` is a function of the orbit datum `e_inf` alone, not of `R`.

**Theorem 2** (program `the_fixed_gate_radius_is_a_cube_expression`). `R_e = (2K_a/(m e_inf))^{2/3}`
is fixed by `(K_a, m, e_inf)`; the condition `R >= R_e` is `u <= x_e`, `x_e^3 = m e_inf/(2K_a)`,
and then `K_a u^3 <= m e_inf/2`. So `(eta, R_e)` is the same at every later crossing.

**Theorem 3** (program `the_record_is_the_same_at_every_trip_index`). The whole records of notes
132/178 are functions of the conserved data `(E, L, d, e_inf, masses)` and the given bounds
`(H, D)`; the gate value at one trip equals that at any other. This is the sharp form of `R.TRIP`:
the R argument is applied **once** (to the putative last leg), so "at every trip index" is not
separate applications but a single application at an arbitrary index, and the record does not
carry the index. Hand join **J-cons** (E and L are first integrals, NOHIT fixes `d`).

**Theorems 4–5** (program `the_exponent_is_above_twice_the_height_and_does_not_drift`,
`the_exponent_carries_only_the_conserved_data`). By
[r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md) section 2 (J-oct), `p >= 2H+2` and
`C > p+4`, hence `C > 2H+5 > H`; so hypothesis (CH) of the grid route (`C < H`) fails and `C` is
fixed by the start and `(H, D)`. No extra positive amount lowers the `H`-growth. The clock order
`p` exists (note 131 section 2) but is **not effective** (note 125 section 1): `C` is a fixed,
orbit-dependent, ineffective number.

**Result of §4.** Conditional on `e_inf > 0` and on the hand notes, Rt\*'s hypothesis record holds
at **every** integer crossing of the leg, with `eta = e_inf/2`, `C > 2H+5`, `R_e` all fixed for
the orbit. The non-drift is a proved (conditional) fact, exactly as the previous draft found;
this leaf states it as one theorem (§4 Theorem 3) rather than four.

## 5. Rt\*: the note-182 branch is idle, and equal masses go by note 179

**The note-182 branch never does the work (Theorems 7–9).**

* If `e_inf > 0`: the fixed gate `e >= e_inf/2` of notes 132/178 holds (Theorem 1), and it
  implies note 182's gate `e >= R^{-1/2-delta}` for all large `R`, since
  `R^{-1/2-delta} = s * R^{-delta} <= s` for `delta > 0, R >= 1` and `s = R^{-1/2} -> 0`
  (Theorem 7, program `the_note_182_gate_is_redundant_when_the_limit_is_not_circular`). Note 182
  is **redundant** here.
* If `e_inf = 0`: the forced eccentricity is `R^{-5/2}` (unequal) or `R^{-3}` (equal) (J-r6),
  strictly below note 182's `R^{-1/2-delta}` for every `delta < 1/2`; the gate needs
  `delta >= 2`, which note 182 forbids (Theorem 8,
  `the_note_182_gate_is_vacuous_in_the_circular_limit`). Note 182's gate **fails** here.

So the two regimes are exhaustive and in neither does note 182 supply the R argument (Theorem 9,
`the_note_182_branch_is_idle_in_both_regimes`). This **decides** the branch the previous draft
left open. It also shows the circular sub-threshold regime is not a "harder instance of note 182":
note 182 simply does not reach it. (This agrees with
[b4-r-return-circular-limit-sorries](b4-r-return-circular-limit-sorries.md) section 3, which
finds the same failure of the gate and, independently, that note 182's descent arc has
`nu = ps b > b`, outside its own range.)

**Equal inner masses in space (Theorems 10–11).** Note 178 as written needs unequal inner masses;
note 179 supplies equal masses, in the plane and in space, **with no restriction on direction**
(note 179, read in full here; its sections 1–4 audited in the sibling leaves).

* The **note-182 spatial route is not implied**: its extra condition `|Proj e| >= eta` (note 182
  section 1) vanishes whenever the outward direction `e` is parallel to the binary axis
  `s_hat`, since `|Proj e|^2 = 1 - (e.s_hat)^2` (Theorem 10). At the axial configuration the
  projection is `0` for all time, so the condition fails for every `eta > 0` (Theorem 11,
  J-axial). `e_inf > 0` says nothing about the direction of `e_inf` relative to `s_inf`.
  So the 182 route has a genuine gap and is not the route to use. (Same verdict as the previous
  draft's Rt-2.)
* The **note-179 route covers it**, via the transfer **Theorem T** of
  [r2-g6-r-note179-sec5-descent-and-transfer-to-178](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md),
  **conditional on FL-eq, SP, G131**, and audited in
  [b4-r-return-equal-mass-transfer](b4-r-return-equal-mass-transfer.md) (which proves the
  rational-to-algebraic descent). J-179.

**Result of §5.** Equal inner masses in space are covered by the 179 route, conditional on
Theorem T; the 182 route is not the route. `R.SPACE_EQUAL_MASS` is thus reduced to Theorem T,
not closed.

## 6. The one residual: the circular limit

If the limiting binary is exactly circular, `e_inf = 0`, and no `eta > 0` works (Theorem 6).
Note 182 does not cover it (§5). The forced (osculating) eccentricity is of order `R^{-5/2}`
(unequal) or `R^{-3}` (equal) (J-r6, quoted through r5/b4-r-return-circular-limit-sorries; not
re-derived here). This is [r5-circular-limit](r5-circular-limit.md)'s open sorry **O** and the
r-return circular branch, carried by
[b4-r-return-circular-limit-sorries](b4-r-return-circular-limit-sorries.md). That leaf reduces
`O` to a variable-gate first-leg transfer off its tie set and to the P2 equality question on it;
it is open there. **Rt does not decide it**, and Rt\* excludes it.

Note the residual is **not** a drift problem: §4 shows nothing drifts. It is an existence
question (does a zero-speed departure with a circular limiting binary occur, and if so is there
an obstruction of a different shape). The grid route through notes 125/131/132 is dead
([r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md): `C(H) > 2H+5`, so (CH) fails), and
Rt does not use it.

## 7. The ledger join, and the interface to H

If Rt\* held with no `sorry` and no read join, the schema of
[t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 6 moves both rows:

* `R.TRIP`: OPEN → LEAF (the record holds at every crossing, non-drifting; §4).
* `R.SPACE_EQUAL_MASS`: OPEN → LEAF (the equal-mass space case through note 179; §5).

Rt is **not** closed: Rt\* is conditional, and the circular sub-case is outside it. So both rows
stay OPEN, and class Rt supplies no conjunct of the `V_B` join that is not conditional.

**Named interfaces.** The dependencies that land on named hypotheses, stated and left to their
fleets:

* **H-EINF.** `e_inf > 0` — the hypothesis Rt\* is conditional on. It is an **input**, not a
  threshold and not supplied by subtree H's polar-band machinery
  ([r2-g9-t3-effective-thresholds](r2-g9-t3-effective-thresholds.md) section 7). This is the
  precise dependency of class Rt; nothing else in Rt lands on H.
* **H-CLK.** An effective clock order `p`. Rt needs only that `p` **exists** (a cited fact of note
  131 section 2); it does **not** need `p` effective. So Rt consumes the *existence* half and
  leaves the effectivity half (`H-CLK`) to its owner.
* **FL-eq, SP, G131.** The three named hypotheses of Theorem T (note 179's transfer), left to
  their owner leaves.

## 8. Sources, with read status

| Source | Status |
| --- | --- |
| `LEAF_B.md` (node R, node T rows), `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` section 5 and the t-termination line | read |
| [t1-hypothesis-ledger](t1-hypothesis-ledger.md) (all, the ledger and section 6) | **read in full** |
| [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) | **read in full** |
| [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md) §1, §4 | **read in full** |
| [b4-r-return-circular-limit-sorries](b4-r-return-circular-limit-sorries.md) | **read in full** |
| [b4-r-return-equal-mass-transfer](b4-r-return-equal-mass-transfer.md) | **read in full** |
| [b4-r-return-t1-interface-and-ret](b4-r-return-t1-interface-and-ret.md) | **read in full** |
| [r2-g6-r-note179-sec5-descent-and-transfer-to-178](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md) | **read in full** |
| [r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md) | **read in full** |
| [r2-g9-t3-effective-thresholds](r2-g9-t3-effective-thresholds.md) §6, §7 | **read in full** |
| [r5-circular-limit](r5-circular-limit.md) | **read in full** |
| [CORE-c4-t3](CORE-c4-t3.md), [b4-t-termination-soundness-ledger](b4-t-termination-soundness-ledger.md) §3, `ledger-l`, `ledger-k` headers | read |
| the previous draft of this file and its program | read in full (superseded) |
| notes **41, 132, 178, 179, 182** | **read in full now** |
| [r6-forced-eccentricity](r6-forced-eccentricity.md), [b4-r-return-forced-eccentricity](b4-r-return-forced-eccentricity.md), [r4-exponent-comparison](r4-exponent-comparison.md) | quoted through r5 / b4-r-return-circular-limit-sorries; **not read here** |
| the three note-179 audit leaves (`…sec1-2-…`, `…sec3-4-…`, `…sec5-…`) | quoted through b4-r-return-equal-mass-transfer; **not read here** |
| notes 122, 123, 124, 125, 126, 127, 128, 129, 131, 177, 180, 181 | **not read.** Quoted only through notes 132/178/182 fully read here and the leaves above |
| Sutherland (Hasse, torsion, Chebotarev), GMPS, Chazy, McGehee, Herman | **not read**, named only inside the cited notes/leaves |

Nothing rests on a source only quoted: the two load-bearing hand notes (132, 178) and note 179
were read in full here, and every step that uses another note is a named join below.

## 9. Joins by reading (no program checks them)

* **J-tri.** `|A(R)| >= |A_inf| - |A(R)-A_inf|` (reverse triangle inequality). Theorem 1.
* **J-lim.** Note 41 section 2: `A_inf` exists and `|A(R)-A_inf| <= K_a R^{-3/2}` on the leg
  (with `K_a = 256 a^2 V_0`). Theorems 1, 6.
* **J-u0.** On the unending leg `u = R^{-1/2} -> 0`, so `u < x` for every fixed `x > 0`
  eventually. Theorem 6.
* **J-cons.** `E, L` are first integrals; NOHIT fixes the floor `d`; so the record is the same at
  every trip index. Theorem 3.
* **J-notes.** Notes 132/178/179/182 are hand proofs; their internal estimates (the descent, the
  clock expansion, the arithmetic) are taken as their claim. Theorems 1–11.
* **J-oct.** `p >= 2H+2`, `C > p+4` (r2-g6-r-ch-exponent-chain section 2), conditional on its
  joins H1, H2. Theorems 4, 5.
* **J-r6.** The forced sub-threshold eccentricity orders `R^{-5/2}`, `R^{-3}` (r6 / the
  `b4-r-return-forced-eccentricity` leaf, conditional on its S-sp, N1, N2; quoted here). Theorem 8.
* **J-179.** The equal-mass route through note 179 and Theorem T, conditional on FL-eq, SP, G131.
  Theorem 11.
* **J-axial.** The rotation by `pi` about the `z`-axis is a symmetry of the Newton flow, so the
  axial family is invariant and `|Proj e| = 0` on it. Theorem 11.

## 10. What is shown, what is not

Shown (exact, in the program, 13 theorems): the two-row list; the non-drift of the fixed gate and
its radius (Theorems 1–2) and the sharper trip-independence (Theorem 3); the exponent bookkeeping
`C > 2H+5 > H` and its orbit-dependence (Theorems 4–5); that the unconditional reading does not
follow (the gate fails in the circular case, Theorem 6); the note-182 branch decided idle in both
regimes (Theorems 7–9); the projection identity and its vanishing on the axial direction
(Theorems 10–11); the ledger join (Theorem 12).

Not shown, and named:

* the **circular limit** (`e_inf = 0`), i.e. r5 sorry `O` and the r-return circular branch — the
  only open core of class Rt;
* `H-EINF`, the interface `e_inf > 0` (an input, no finite certificate);
* Theorem T (FL-eq, SP, G131) for the equal-mass space route;
* the notes 132/178/179/182 themselves (hand proofs);
* `r4` (`(AP)`), the source of approximate low-height records the notes' *conclusion* needs — the
  parent R obligation, not Rt's.

`status`: the unconditional reading **does not follow and fails in the circular case**; the
conditional statement Rt\* is **proved-conditional**. `strict_closed`: **false** — read-only
joins J-tri, J-lim, J-u0, J-cons, J-notes, J-oct, J-r6, J-179, J-axial remain, `H-EINF` is an
input, and the circular sub-case is open.

## 11. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-t-termination-ledger-rt.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-ledger-rt.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-ledger-rt.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-ledger-rt.chem.py
```

Recorded exactly: both `chemlean` calls print

    b4-t-termination-ledger-rt: the T1 class Rt is conditional on e_inf > 0
    (the unconditional reading fails at the circular limit, which stays open)
    three_bodies/leaves/b4-t-termination-ledger-rt.chem.py: ok (13 theorems; resting 9 on assumptions)

**No `sorry`.** The 9 "assumptions" are the `given(...)` hypotheses of Theorems 1–4, 6, 7, 10, 11
and the ledger-join model. `ruff check` reports `All checks passed!`; `ruff format --check`
reports `1 file already formatted`. No float run. Not run here (belongs to the final judge):
`pytest`, ruff over the repo, and `--sorries` on `general_theorem.chem.py`; no file outside this
leaf changed.
