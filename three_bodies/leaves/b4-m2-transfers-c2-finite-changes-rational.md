# b4-m2-transfers-c2-finite-changes-rational

Group `m2-transfers`. Residual ids **m2-transfers-r2** (M2 node; finite changes) and
**m2-transfers-r19** (finite changes on a rational level). Serves node M2 of
[LEAF_B.md](../../LEAF_B.md): "a change of the nearest binary -- carry the same margin across
every change, or rule the changes out". Kind: new math, exact arithmetic. Program:
[b4-m2-transfers-c2-finite-changes-rational.chem.py](b4-m2-transfers-c2-finite-changes-rational.chem.py)
(20 theorems; `--sorries` lists 3).

**Status: reduced, more sharply than the earlier version of this file.** The universal
real-data form of F is false (figure-eight, quoted). F for rational starts is **not decided
here and, section 5 shows, is an arithmetic-dynamical question no soft property settles.** What
is new and exact in this pass:

1. **The switch-set frame** (section 1). A change state lies in the algebraic set `Sigma` (the
   held gap equals `h` times the running minimum); hence `N_ch = infinity` forces the
   omega-limit set to meet `Sigma`, and `omega` disjoint from `Sigma` gives finitely many
   changes. This replaces the earlier "trap time" frame, which section 2 shows was too strong.
2. **A correction** (section 2). The earlier version said "F is exactly the eventual
   strict-nearest-pair question". That is false: F does not require a strict nearest pair, only
   that the held pair eventually stay strictly below `h` times the minimum. The exact statement
   is the sibling's form 1, restated here.
3. **Two new exact positive regimes** (section 3): `N_ch = 0` whenever `h d > S1` (no gap ratio
   reaches `h`), which is non-vacuous for a rational start near the Lagrange configuration; and
   the recall of the gated and homographic regimes.
4. **A conditional refutation, on a rational-invariant level only** (section 4): if a level with
   rational invariants has a nonempty open set of starts, each satisfying F's remaining
   hypotheses, on orbits with infinitely many changes, then F is false on that level. The density
   step S2' needs rational `E`; the census gives `E` as an algebraic number, not established as
   rational, and the figure-eight's level has `L = 0` with `E` not established as rational, so this
   does not refute F on the census levels. Both the open set and the rational-invariant level are
   named open hypotheses.
5. **The obstruction** (section 5): F for rational starts is the same arithmetic question as
   leaf C5-a's "does a closed nowhere-dense recurrent set meet `Q^n`", and the Cantor lemma of
   that leaf shows no measure or topological property decides it.

This repair pass fixed the five review points: the one-directional reading of section 1, the
missing hypotheses on the section 4 proposition, the rule's equality in the program header, the
centre-of-mass frame of the explicit start, and the semialgebraicity wording of section 2. Checking
the section 4 hypotheses also exposed the density step: J-density was used as if `Q^n` were dense
on every level, but S2' needs rational invariants, so the figure-eight route does not reach F on
census levels with irrational `E`. Section 4 now states that scope. It also
read note 107 in full, so J-gate is now a read join rather than a `sorry`, and it dropped the
unused C3\* import: the C4 class-K barrier is read only to record that it does not bear on F.
`--sorries` now lists the three genuinely open steps.

Nothing here closes node M2. `strict_closed = false`.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `LEAF_B.md` (node M2 table row), `CONTINUE.md`, `ROUND2.md` (c5 rows), `B-NONH-AUDIT.md` | **read** (relevant sections) |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | **read in full** |
| [c5-s2tail-C4](c5-s2tail-C4-class-K-certificates-force-a-classical-family.md) | **read in full** (Theorem 1, Theorem 2, section 6) |
| [c5-s2tail-C5-a](c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md) | **read in full** (Theorem 5, the Cantor lemma; Theorem A, S2' density, which assumes rational invariants) |
| [r2-g4-ledger-K4](r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md) | **read in full** |
| [b4-m2-transfers-independent-gate-census](b4-m2-transfers-independent-gate-census.md) | **read in full** |
| [b4-m2-transfers-rational-change-itinerary](b4-m2-transfers-rational-change-itinerary.md) | **read in full** (the sibling; form 1 is cited, its node-B reduction is not repeated) |
| [b4-m2-transfers-omega-limit-and-inertia](b4-m2-transfers-omega-limit-and-inertia.md) | **read in full** (its `Omega`, Theorem B) |
| [s2-hysteresis-dwell-time](s2-hysteresis-dwell-time.md) | **read** (via the sibling and K4) |
| `three_bodies/notes/107-b-handover-gate.md` | **read in full** (sections 1, 2 and 4; the band bound `y < t < 1` and `E_jk < -eta W`, J-gate). |
| Chenciner and Montgomery, figure-eight, Annals 152 (2000); Simo's stability of it | **quoted from memory, not read.** Only the existence of the periodic orbit and its (numerical) linear stability. Section 4 names the stability as a hypothesis; no proof rests on it. |
| GMPS, Fejoz, Herman, Pila-Wilkie | **quoted, not read.** Named only inside C4/C5-a; nothing here rests on them. |

No float run is used. Every number in the program is an exact fraction.

## Joins made by reading, and named open steps

No program checks these.

| Join | Content | Status |
| --- | --- | --- |
| **J-rule** | The hysteresis rule: the held pair `P` changes at the first `t >= t_prev` with `g_P(t) = h gmin(t)` (equality; a graze counts); the new pair is a minimiser. From the sibling section 1 (which repairs the earlier intermediate-value step). | read |
| **J-omega** | Under NOHIT `g >= d`, bounded diameter `R <= S1` and `E < 0` the orbit closure `K` is compact in the level (positions bounded by `R <= S1`, velocities bounded by `T = U + E < U <= S/d`), so `omega(x)` is nonempty, compact and invariant, and `Sigma` closed gives `dist(omega(x), Sigma) > 0` when they are disjoint. | hand |
| **J-gate** | Note 107 sections 1-2: in the band `max(r_ij, r_ik) <= hg p` one has `y = r_jk/p < t < 1`, and `E_jk < -eta W` with `eta > 0`; read in full, not re-derived. | read |
| **J-census** | 195 starts = 7 fully gated + 5 partly gated + 183 ungated (the census). | read |
| **J-C4** | C4 Theorem 1 (under C3\*): a class-K certificate set lies in the homographic set `H`. It is read only to record that it does not bear on F; C3\* is open and is not imported into this leaf. | read (conditional on C3\*) |
| **J-density** | S2' (C5-a Theorem A, read): for rational masses and **rational** invariants `E0 < 0`, `L0`, the rational starts are dense in the regular **planar** level. The census gives `W = -E` only as an algebraic number (outward rational enclosures), so it does not establish `E` as rational; for a census level with irrational `E`, S2' does not apply and rational-start density is open. | read (hypotheses matter) |
| **J-dwell** | `t_{n+1} - t_n >= tau = (h-1)d/(2V) > 0`; from the sibling/K4. | read |
| **J-analytic** | Real analyticity of the flow on a NOHIT orbit. Standard. | hand |

## 0. The claim

Setting: `G = 1`, masses `m_a > 0`, centre of mass at rest, energy `E = -W < 0`, all gaps
`>= d > 0` (NOHIT), diameter `<= S1`, `h > 1`. The held pair `P` changes at the first
`t >= t_prev` with `g_P(t) = h gmin(t)`, the new pair being a (tie-broken) minimiser
(J-rule). A **level** is a start with its invariants `(masses, E, L^2)`; **ungated** means the
note-107 gate fails for all three middle bodies (J-census).

> **F.** For every rational start `x` of an ungated level with `E < 0`, NOHIT (floor `d`) and
> bounded diameter (`R <= S1`, the compact-tail regime of S2), the hysteresis changes are finite;
> or there is a computable `N_ch(x)`.

Boundedness is the S2 compact-tail setting and it is what makes the orbit closure compact below
(section 1). An unbounded orbit is the escape case of nodes O/R, not this leaf; its change count
is a separate question.

The universal real form ("finite for every start with `E < 0` and NOHIT") is **false**: the
figure-eight is a periodic planar orbit with `E < 0`, no collision, `L = 0`, and six
nearest-pair changes a period (quoted, J-rule; K4 section 4). Its data is irrational, so it does
not decide F for rational starts.

## 1. The switch set `Sigma`, and the reduction

**The switch set.** Put
`Sigma = { states : there are two distinct pairs A, B with r_A = h r_B and r_B <= r_C }` (C the
third pair), a closed subset of the level defined by polynomial equations and inequalities in
the squared gaps.

**Lemma 1 (an exact change state lies in `Sigma`).** At a change at `t > 0` the held gap equals
`h` times the minimum, so the change state lies in `Sigma`; and then the held pair is not the
nearest (`g_P > gmin`).

*Proof.* At a change at `t > 0` the rule's equality `g_P(t) = h gmin(t)` holds (a graze counts as
a change); the new pair `Q` is a minimiser, `g_Q = gmin <= g_R`, so with `A = P`,
`B = Q` the state is in `Sigma`. Since `h > 1`, `g_P = h gmin > gmin`, so `P` is not nearest.
The algebra is `a_change_state_lies_in_the_switch_set`,
`the_switch_condition_is_arithmetic_on_squared_gaps`. []

**Lemma 2 (necessary condition).** If `N_ch(x) = infinity` then `omega(x) ∩ Sigma != empty`.

*Proof.* There are infinitely many changes, at most one at `t = 0`, so infinitely many at
`t > 0`; their times `t_n -> infinity` (J-dwell, so no accumulation). Their change states
`z_n = phi_{t_n}(x)` lie in `Sigma` (Lemma 1) and in the compact `K` (J-omega), so a
subsequence converges to some `y in omega(x)`; `Sigma` closed gives `y in Sigma`. []

**Corollary (sufficient condition for F).** If `omega(x) ∩ Sigma = empty` then `N_ch(x) <
infinity`, with `N_ch <= 1 + T/tau` once a time `T` beyond which the orbit stays at positive
distance from `Sigma` is certified.

*Proof.* `omega(x)` compact and `Sigma` closed and disjoint give `dist(omega(x), Sigma) = eps >
0` (J-omega); the orbit is eventually within `eps` of `omega(x)`, hence avoids `Sigma` and so
never changes after that time; the count before it is bounded by J-dwell. []

So **not-F implies** that some rational start's omega-limit set meets the algebraic switch set
`Sigma`. This is a necessary condition for infinitely many changes, not a characterisation: the
Corollary is the converse direction, under the strictly stronger hypothesis that the omega-limit
set is disjoint from `Sigma`. Everything below fixes what this buys and what it does not.

**What Lemma 2 does not say.** `omega(x) ∩ Sigma != empty` does not by itself give infinitely
many changes: the orbit can approach `Sigma` with the held pair already below `h gmin` (the pair
at exactly `h` times the minimum need not be the held one). So Lemma 2 is a necessary condition,
and its Corollary a sufficient one; the two do not meet.

## 2. Correction: F is not the strict-nearest-pair question

The earlier version of this file (sections 3 and 4 there) proved a clean-trap theorem and then
wrote "so F is exactly: does the orbit eventually have a strict nearest pair?". The theorem is
right, the "exactly" is not.

**Proposition (F is weaker than the trap).** A held pair within a factor `f < h` of the
minimum never fires, whether or not it is the nearest:
`g_P = f gmin` with `1 <= f < h` and `gmin > 0` gives `g_P < h gmin`
(`a_held_pair_only_h_close_to_the_minimum_never_fires`). So an orbit whose held pair is
permanently within the factor `h` of the minimum has `N_ch = 0` even if the nearest pair
oscillates.

Meanwhile a strict eventual nearest pair (`g_P < g_Q`, `g_P < g_R`) does stop the changes
(`a_strict_nearest_pair_stops_the_changes`, and the count `N_ch <= 2 + T/tau`,
`the_count_after_a_trap_is_bounded`). So:

> **F holds iff there are `T` and a pair `P` that is held for every `t >= T` and satisfies
> `g_P(t) < h gmin(t)` for all `t >= T`.** This is the sibling's form 1, and it is strictly weaker
> than "an eventual strict nearest pair". The earlier version's "exactly" is retracted.

**Correction of the class-K paragraph.** The earlier version argued that the C4 class-K barrier
("under C3\*, a class-K certificate set lies in the homographic set") makes the class-K route to F
empty off the homographic family. As a statement about **one proof class** — traps that are
class-K certificate sets — it is correct, but it does not bear on F. F needs only the eventual
inequality `g_P < h gmin`. Its natural trap is the intersection of the **open semialgebraic** set
`{g_P < h gmin}` with the invariant set `omega(x)`; `omega(x)` is in general **not semialgebraic**
(a KAM torus, or a Cantor set), so the trap itself is in general not semialgebraic, and C4's
Theorem 1 (about class-K certificate sets) is silent about it. The class-K barrier is a fact about
one proof class, not an obstruction to F. Section 1 locates the real obstruction instead:
`omega(x) ∩ Sigma`, not a semialgebraic trap.

## 3. Exact positive regimes (new, and recalled)

**Theorem A (no gap ratio reaches `h`).** If every gap is at most `S1`, the least gap is at
least `d`, and `h d > S1`, then `g_P <= S1 < h d <= h gmin` for every gap, so the rule never
fires: **`N_ch = 0`.** Exact (`no_change_when_h_times_the_floor_beats_the_diameter`,
`a_concrete_no_change_regime`: `h = 2`, `d = 1/2`, `S1 = 3/4`).

This is the fleet's "no-change theorem", and it is non-vacuous: near the Lagrange equilateral
relative equilibrium the gaps are all within a factor just above `1`, so a rational start whose
orbit keeps `S1/d < h` (with `h` barely above `1`, as the census's `h in (1, 1.002]`) has
`N_ch = 0`. Equivalently, its orbit stays off `Sigma`, which needs a ratio exactly `h >
S1/d >= gmax/gmin`: Theorem A is the size-bound case of section 1's Corollary. It fails for `h`
close to `1` and a diameter much larger than the floor, which is the regime the 183 census starts
live in (their `S1/d` is large), so it does not decide them.

**Theorem B (fully gated levels).** On a fully gated level no change between two pairs sharing a
gated body happens at `t > 0` (the gate contradiction on squared gaps, J-gate); every two pairs
share a body, so the only change is at `t = 0`, decided by one rational comparison of squared
gaps (`the_t_zero_change_is_a_rational_comparison`,
`a_held_pair_already_minimal_does_not_change_at_zero`): **`N_ch <= 1`, computable from `x`**.
Conditional on J-gate and J-census. The 7 fully gated census levels are 314, 341, 376, 1102,
1544, 1947, 1987.

**Theorem C (homographic starts).** For a homographic motion `q_a = z c_a` the gaps are
`|z| |c_a - c_b|`, so the nearest pair is the pair of least `|c_a - c_b|`, constant in `t`
(`the_norm_of_a_product_of_complex_numbers_is_the_product_of_the_norms`,
`a_positive_scale_keeps_the_order_of_the_gaps`); if the held pair is that one then
`g_P = gmin < h gmin`, so **`N_ch = 0`** (`the_explicit_start_has_no_pair_change`). The
explicit rational start has masses `(19, 38, 230)` and, **in the centre-of-mass frame**, Euler
positions `c_a = -104/41, -63/41, 19/41` (the collinear places `0, 1, 3` translated by the centre
of mass `104/41`), with `z(0) = 1` and `z'(0) = i`, so the velocities are `i c_a` and the centre of
mass is at rest. It is exact and ungated. Its centre-of-mass-frame values are `U = 19646/3`,
`E = I/2 - U = -789412/123 < 0` and `L = I = 10716/41 != 0`; the reduced Kepler motion has apsis
quadratic `442 r^2 - 451 r + 9 = 0` with roots `9/442` and `1` (floor `9/442`, diameter `3`), and
the note-107 gate fails for all three middle bodies at `h = 1` and `h = 501/500`
(`the_explicit_start_is_an_euler_central_configuration`,
`the_explicit_start_has_negative_energy_and_nonzero_spin`,
`the_explicit_start_keeps_the_floor_and_the_size_bound`,
`the_explicit_start_gate_fails_for_every_middle_body`). This is a positive instance of F on an
ungated level, in the homographic corner.

A computable `N_ch` in the finite non-homographic case needs a certified `Sigma`-free tail
(Corollary of section 1), which is again an all-time statement; this is why the earlier version
routed the finite case through a trap time, which is node B.

## 4. A conditional refutation, on a rational-invariant level only

**Proposition (robustness refutes F on a rational-invariant level).** Fix a planar **ungated**
level with rational masses and **rational** invariants `E < 0`, `L0` (a rational start has
rational signed `L`), regular, so that the rational starts are dense in it (S2', C5-a Theorem A,
read). Suppose some nonempty open set `U` of starts on that level, every point of which satisfies
F's remaining hypotheses (NOHIT floor `d`, diameter `R <= S1`), has every point lying on an orbit
with infinitely many changes. Then **F is false on that level**.

*Proof.* `U` is open and nonempty in the level, a real manifold, so by S2' it contains a point `x`
with rational coordinates; by hypothesis `x` satisfies F's remaining hypotheses. Then
`N_ch(x) = infinity`, so the universal statement "finite for every rational start" fails. []

The hypotheses matter. Density of rational starts is not available on a general level: a rational
start has rational positions and velocities, hence a rational signed `L` and rational `L^2`, but its
energy is generally algebraic and not rational (the census gives `W = -E` by algebraic enclosures,
not as a rational). S2' covers only rational `E0`; for a census level with irrational `E`, density
is open. The figure-eight mechanism lives on a level with `L = 0` whose `E` is not established to be
rational (its initial data is irrational), so S2' does not apply to it and no rational start on that
level is known. The figure-eight therefore does **not** refute F as stated; it gives the mechanism
for an open infinite-change set on its own level, which is not known to be a rational-invariant
level.

So the existence of a rational-invariant level with such an open set is **sufficient** for F to
fail there; it is not necessary, since F can also fail at an isolated rational start with
infinitely many changes. This is the named hypothesis
`a_robust_infinite_change_neighbourhood_exists`, restated to include the rational-invariant level.
The linear stability of the figure-eight is **quoted, not read**, and supplies the mechanism only
on the figure-eight's own level. Without such a level, F is open. The sharp form of the task's
"the universal real-data form is excluded by the figure-eight" is therefore only this: the
exclusion is real for irrational data, and reaching rational starts needs both an open
infinite-change set and a level on which rational starts are dense. Neither is established for the
census levels.

## 5. The obstruction: F is an arithmetic question

By section 1, `N_ch(x) = infinity` forces `omega(x) ∩ Sigma != empty`. So:

> **not-F** `= exists a rational start x of an ungated level with N_ch(x) = infinity`
> `=> exists a rational x whose omega-limit set meets the algebraic set Sigma`.

Deciding this is not a soft question. `Sigma` is real algebraic; `omega(x)` is a compact
invariant set, in general not semialgebraic (a torus, a Cantor set, a periodic orbit). The
question is whether a rational point's recurrent set meets a fixed algebraic set -- the same
**kind** of arithmetic-dynamical question as leaf C5-a's `R(Q) \ Fam != empty`, on which that
leaf reached the same verdict: C5-a's Cantor lemma (Theorem 5, read) exhibits a closed,
positive-measure, nowhere-dense set with **no** rational point, so the obvious
"closed, invariant, nowhere dense, positive measure forces a rational point" heuristic is false,
and no measure or topological property decides the specific set there. Pila-Wilkie (quoted in
C5-a, not read) bounds rational points of bounded height on a transcendental analytic set and
never excludes them. Neither tool is applied to `Sigma` here.

So F for rational starts reduces to a question about rational points and the recurrent set of an
analytic flow. It is not settled by the standing hypotheses (the sibling's Proposition 7:
`E < 0`, NOHIT, positive masses and the dwell bound admit both a finite and an infinite
schedule), by the gate (the census: the 183 fail this gate), by any semialgebraic certificate
under C3\* (the class-K barrier, section 2), or by the obvious soft properties (C5-a's Cantor
lemma). The two live routes are (a) an unconditional proof that `omega(x) ∩ Sigma = empty` for
every rational start of a level (stronger than section 1 gives), or (b) the construction of one
rational start with infinitely many changes. Section 4 reaches (b) from a nonempty open
infinite-change set only on a rational-invariant level; on a census level with irrational `E`
that density step is open, and the figure-eight's own level does not have rational invariants.

## 6. Verdict, sorries, joins

| Claim | Status |
| --- | --- |
| a change state at `t > 0` lies in the algebraic switch set `Sigma` | **proved** (exact, Lemma 1) |
| `N_ch = infinity` implies `omega(x) ∩ Sigma != empty` | **proved** (Lemma 2, J-omega, J-dwell) |
| `omega(x) ∩ Sigma = empty` implies `N_ch < infinity` | **proved** (Corollary, J-omega) |
| F is weaker than the eventual strict-nearest-pair statement | **proved** (section 2; correction) |
| `h d > S1` implies `N_ch = 0` | **proved** (exact) |
| fully gated levels have `N_ch <= 1` | **proved-conditional** on J-gate, J-census |
| homographic starts have `N_ch = 0`; the `(19, 38, 230)` start is ungated | **proved** (exact) |
| F is false on a rational-invariant level with a nonempty open set of starts, satisfying F's remaining hypotheses, on infinite-change orbits | **proved-conditional** on S2' and the named hypothesis; does not reach census levels with irrational `E` |
| F for the 183 ungated levels, and for any non-homographic rational start | **open** |
| a rational start with infinitely many changes | **open** (a direct route; section 4 reaches it only via a rational-invariant level) |
| the class-K barrier obstructs F | **refuted** (section 2: it is a proof-class fact only) |

Named `sorry`s in the program (three): `an_a_priori_trap_time_from_the_data` (node B);
`a_rational_start_with_infinitely_many_changes` (open); and
`a_robust_infinite_change_neighbourhood_exists` (a rational-invariant level with an open
infinite-change set; the figure-eight's linear stability is quoted, not read, and its level is not
rational-invariant). The
note-107 gate mechanics (`the_gate_mechanics_of_note_107`) is no longer a `sorry`: note 107 was
read in full and the step is the read join J-gate. C3\* (`C3_star_...`) is no longer imported:
its only use was the C4 class-K barrier, which section 2 shows does not bear on F. The 10 "resting
on assumptions" are the `given`-based theorems whose steps are the exact algebra of sections 1
to 3.

**Strict closure: not reached.** `status = reduced`, `strict_closed = false`. F is open for the
183 ungated levels; the trap time is node B; the section 4 refutation needs both a
rational-invariant level and an open infinite-change set, neither established, and it does not
reach the census levels; the necessary condition is not a characterization.

## 7. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run ruff check three_bodies/leaves/b4-m2-transfers-c2-finite-changes-rational.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-c2-finite-changes-rational.chem.py
uv run chemlean three_bodies/leaves/b4-m2-transfers-c2-finite-changes-rational.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-c2-finite-changes-rational.chem.py
```

Results:

* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.
* `chemlean`: `not finished (20 theorems; resting 3 on sorry, 10 on assumptions)`, exit 0;
  `@main` prints "the rational-start question is reduced to the switch set; one ungated level is
  closed".
* `--sorries`: lists exactly the three named `sorry`s above (`an_a_priori_trap_time_from_the_data`,
  `a_rational_start_with_infinitely_many_changes`, `a_robust_infinite_change_neighbourhood_exists`).

`general_theorem.chem.py`, the full test suite and its `--sorries` are left to the final judge,
by instruction. Nothing is committed; no other file is edited.
