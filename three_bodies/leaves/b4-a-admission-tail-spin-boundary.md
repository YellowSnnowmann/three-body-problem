# b4-a-admission-tail-spin-boundary: node A admission on the compact tail, and the all-time spin floor

Serves node A (a-admission residuals **r28** bounded-certificate boundary, **r29** tail
sufficient invariant, **r30** m0 tail spin). Kind: new math.
Program: [b4-a-admission-tail-spin-boundary.chem.py](b4-a-admission-tail-spin-boundary.chem.py)
(`uv run chemlean` passes: 11 theorems, resting 4 on `sorry`, 4 on `assumptions`).

## Status

**reduced.** The statement of the task is not provable as written and is not refuted. It asks
to *decide* `NB(d, S1)` and the M0 pair-spin floor for every rational start in the compact-tail
class by one of two exhaustive outcomes — a finite exact certificate, or a finite
hit/escape/oscillation witness. What is shown here:

1. The two outcomes are exhaustive: every start is in the certificate side, the witness side,
   or one residual set `U` (section 3). The dichotomy is a genuine partition, not a slogan.
2. On the **certificate side** the only sound finite classes known are the robust ones (closed
   graph of boxes, vector barrier) and the exact algebraic-invariant ("thin") classes. The exact
   algebra of the certificate is the periapse spin-gap dictionary (section 2): a start carries a
   certificate exactly when a **parabolic periapse clears a threshold** `sigma_0^2/(2 kappa)`.
3. A rational start with a **Zariski-dense orbit** admits no certificate of any robust class,
   and no invariant real algebraic variety through it carries the floor (section 4, Theorem 3;
   this is the resolution of K4). So the certificate side is empty exactly at the edge.
4. On the **witness side** there is no robust test either (section 5, from
   `s2-tail-sufficient-invariant` Theorem 2 and `m0-tail-spin-floor` Theorem E): a continuous
   lower-bound function vanishes on the closure of the hitting set.
5. K1 to K5 and K4 are resolved to named open statements (section 6). The residual `U` is a
   single arithmetic-dynamical statement (section 7), equal to statement P of `CORE-c5-s2tail`.

So `b4` is true with the certificate side read as "homographic thin sets" and the witness side
as "semi-decidable dovetail", and false (still open) for the non-homographic thin starts, whose
existence is exactly the open core. Nothing here closes node A. **`strict_closed = false`.**

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1.** At a near-encounter the close pair is binary and the passage is a perpendicular
  extremum, so `q = |r|`, `s = q |v|`. This is Lemma S' plus its "next step" of
  [`m0-tail-spin-floor`](m0-tail-spin-floor.md), read there. The program checks the algebra.
* **J2.** Liouville, Painleve, regularisation of binary collision: textbook, **not read**.
  Reused from `m0-tail-spin-floor` (its J1, J2, J3) and `s2-tail-sufficient-invariant` (its J1).
* **J3.** The tidal rate `|ds/dt| <= 16 a^2 / R^3` (note 41, via
  [`m0-pair-floor-from-spin`](m0-pair-floor-from-spin.md)). **Quoted, not re-derived here.**
  Only its arithmetic consequence (section 3, non-summability) is checked.
* **J4.** `t2-finite-checkability-of-witnesses` (head, sections 0 to 5): the witness side is a
  finite exact check of the format `F_P`, `F_O`, `F_B`. Read there.
* **J5.** `r2-g9-t3-bounded-certificate-boundary` Propositions 2 and 3 (its own sorries): a
  robust certificate forces a compact invariant core with an algebraic boundary; the smallest
  invariant real algebraic variety through an orbit is the Zariski hull. Read there.
* **J6.** `CORE-c5-s2tail` Theorem 2 and Corollary 3 (under C3*): a class-K semialgebraic
  certificate exists **iff** the start is homographic. Read there.
* **J7.** `s2-tail-sufficient-invariant` Theorem 2 (no strict barrier) and `m0-tail-spin-floor`
  Theorem E (a continuous lower bound vanishes on `closure(Hit)`). Read there; used as stated.

Sources and read status.

| Source | Status |
| --- | --- |
| LEAF_B.md (A, S1, S2, M0 rows), CONTINUE.md, README.md, ROUND2.md | read |
| `r2-g9-t3-bounded-certificate-boundary.md` (whole) | read |
| `s2-tail-sufficient-invariant.md` (whole) | read |
| `m0-tail-spin-floor.md` (whole) | read |
| `CORE-c5-s2tail.md` (whole) | read |
| `m0-recurrence-excludes-nothing.chem.py` (Euler start), `m0-pair-floor-from-spin.md` | read |
| Note 41, note 107, note 89, note 180, note 182, `t2-finite-*` (head) | read in part, as above |
| GMPS (2207.14351), Fejoz 2002/2004, Herman ICM 1998, Zhao CPAM, Arnold 1963 | **quoted by the sources, NOT read.** Nothing here rests on them |
| Liouville, Painleve, Moulton, Bruns, real algebraic geometry (BCR, Hurewicz-Wallman) | textbook, **NOT read.** Named joins only |

A float run is not used. The program is exact (prover, `given`, or `sorry`).

## 1. The statement, and what is wrong with it

**Setting.** `G = 1`, exact rational masses, an exact rational start `x0` of negative energy in
the planar problem, centre of mass at rest, `L0 != 0`, and confined: `R(t) <= S1` for `t >= t0`.
Write `gmin(t)` for the least gap and `d` for the fixed hit distance.

The **compact-tail class** `X` is the set of starts `x0` with that fate, together with the exact
data `(masses, E0, L0, d, S1)`. The task asks, for every `x0` in `X`, to **decide** two things:

* `NB(d, S1)(x0)`: for all `t >= t0`, `gmin(t) >= d` and `R(t) <= S1`; and
* the **M0 pair-spin floor**: `|s(t)| >= sigma_0 > 0` at every near-encounter on `[t0, infinity)`
  for an explicit rational `sigma_0`.

Three defects, all inherited from the sources.

* **D1. "Decide" is not "semi-decide".** `NB` is a `Pi_1` statement (`m0` Theorem A). Its
  negation is `Sigma_1` and semi-decidable (dovetail the hit/escape search, `t2`). A decision
  procedure needs, for the true-positive case, a finite certificate class. The task must name it.
  The sources name three: homographic/central variety, analytic torus, omega-limit invariant. The
  first is exact and algebraic; the other two are open (`s2` section 5; Herman).
* **D2. "No continuous f is presumed to exist."** Correct, and it is a theorem, not a choice:
  no continuous explicit lower bound exists at a start that is a limit of hitting starts
  (`m0` Theorem E). So the certificate side is empty on `closure(Hit)`. The task's "no continuous
  f" is the edge case (W) of `m0`.
* **D3. The pair-spin floor is not a function of the state alone.** The tidal change of `s`
  (J3) has no summable bound on a bounded tail (`m1o-no-summable-shortcut`; section 3 below). So
  "all-time spin lower bound" is a history statement, not a state inequality.

**Corrected statement (what this file proves things about).**

> **(C)** For every rational `x0` in `X`, exactly one of:
> **(C-cert)** `x0` admits a finite exact certificate in the class `K_cert` = {homographic/central
> variety, invariant algebraic hypersurface (Darboux), analytic invariant torus};
> **(C-wit)** `x0` admits a finite hit / escape / oscillation witness;
> **(C-res)** neither: the residual.
> (C) is true with `U = ∅` iff statement P holds (section 7); the certificate side is decidable
> on the homographic sub-class (§4) and empty on Zariski-dense starts (§4); the witness side is
> semi-decidable (§5).

## 2. The periapse spin-gap dictionary (the exact certificate arithmetic)

This is the algebra every certificate of the spin floor must expose, and it is what the program
checks exactly.

**Lemma 1 (periapse identity).** At a perpendicular passage of the pair `{i,j}` with
`kappa = G(m_i + m_j)`, separation `q > 0`, specific spin `s = q |v|`, and pair energy
`eps = |v|^2/2 - kappa/q`,

    s^2 = 2 q (kappa + eps q).                                        (1)

*Proof.* `eps = s^2/(2 q^2) - kappa/q`. Then `2 q (kappa + eps q) = 2 q kappa + 2 q^2 eps = 2 q
kappa + s^2 - 2 q kappa = s^2`. [] (Program: `the_periapse_spin_energy_identity_holds`, exact for
all `q, s, kappa` with `q > 0`.)

**Lemma 2 (bound pair gives the gap floor).** If `eps <= 0` and `q > 0` then `s^2 <= 2 q kappa`,
i.e. `q >= s^2/(2 kappa)`.

*Proof.* From (1), `s^2 = 2 q kappa + 2 q^2 eps <= 2 q kappa` because `eps <= 0`. []
(Program: `a_bound_pair_puts_the_periapse_outside_the_critical_radius`.)

**Lemma 3 (spin floor gives gap floor).** If `|s| >= sigma_0 > 0` and `eps <= 0` then
`q >= sigma_0^2/(2 kappa)`.

*Proof.* `sigma_0^2 <= s^2 <= 2 q kappa`, so `q >= sigma_0^2/(2 kappa)`. []
(Program: `a_spin_floor_gives_the_gap_floor`.) This is the exact form of the m0 assertion
`gap >= sigma_0^2/(2 kappa)`; the only dynamical input is the spin floor, because `eps <= 0` is
the physical bound-pair hypothesis.

**Corollary 4 (boundary identity).** The floor `|s| >= sigma_0` is the statement that the
**parabolic periapse** `s^2/(2 kappa)` clears `sigma_0^2/(2 kappa)`. At the boundary of the floor
`|s| = sigma_0` exactly, and the parabolic periapse equals `sigma_0^2/(2 kappa)`. []

So the "tight boundary identity" of the task is (1): the floor holds strictly inside the floored
set, and at its boundary the parabolic periapse equals the threshold — a **non-open** condition,
as required. No strict barrier is involved and none is presumed.

**What the dictionary does not give.** It does not produce `sigma_0` from the start. Producing
`sigma_0` needs the all-time spin lower bound, which is `U` (§7). The dictionary reduces
"all-time gap floor" to "all-time spin floor + bound-pair" with no loss.

## 3. The dichotomy is exhaustive

Model the tail as the orbit map of the start; the finite toy in the program
(`the_floored_tail_is_forward_invariant_and_its_complement_is_semi_decidable`) is the counting
form of the two statements below.

**Theorem 5 (partition).** Let `NB` be the all-time floored statement and let `K_cert` be any
sound certificate class (a sound certificate implies `NB`). Then every start is in exactly one of
`C-cert`, `C-wit`, `C-res` of (C), and the split is exhaustive. `C-cert ∩ C-wit = ∅` when `K_cert`
is sound (a sound `NB`-certificate cannot coexist with an `NB`-witness).

*Proof.* `NB(x)` is a predicate. If `x` has a certificate in `K_cert`, it is in `C-cert`;
otherwise either `¬NB(x)` holds, and then the dovetail of `t2` produces a finite witness
(hit, escape, or unbounded oscillation) giving `C-wit`; or `NB(x)` holds with no certificate,
which is `C-res`. These cases are exhaustive and disjoint because soundness gives
`C-cert ⊆ {NB}` and `{¬NB} ⊆ C-wit`. [] (Toy: `the_three_way_split_covers_every_start_of_the_model`,
and the finite map of `the_floored_tail_is_forward_invariant_...`.)

**Non-summability of the tidal drift (`m1o-no-summable-shortcut`).** The tidal rate (J3) is
`16 a^2 / R^3` per unit time. On a bounded tail `R <= R_max` the accumulated drift over `N`
encounters is at least `N * 16 a^2 / R_max^3`, which grows without bound. Checked exactly:
`a_bounded_tail_radius_gives_no_summable_spin_drift` gives the exact linear partial sums for a
flat tail and the geometric bound `16 a^2 (1/8)/(1 - 1/8)` for the growing tail `R_n = 2^n`. This
is why `C-res` is not empty by any error-class argument alone: no sum of per-encounter bounds
controls `s` on a bounded tail.

## 4. The certificate side, and the edge (K4 resolved)

**Theorem 6 (homographic starts are decidable).** On the homographic (Euler/Lagrange) sub-class,
`NB` and the spin floor hold with an exact certificate in `K_cert`, and the certificate is checked
by rational arithmetic alone.

*Proof.* An Euler/Lagrange rigid rotation is an exact invariant algebraic curve: `r2-g9` section 6
gives equal masses `1`, body 2 at the origin at rest, bodies 1 and 3 opposite, start
`(a,b,c,d,s) = (5,0,0,1/2,1/5)`, whose four defining polynomials have Lie derivatives in their own
ideal. On the curve the gaps are `5, 5, 10` and `E = -1/4`, so `NB(d, S1)` holds for `d < 5` and
the spin floor holds with `sigma_0` read off the curve. `CORE-c5-s2tail` C4 gives the exact Euler
start masses `(19, 38, 230)` with gaps `>= 225/226`, and its C4 Theorem 2/Corollary 4 show that
under C3* a class-K certificate exists **iff** the start is homographic. [] (Exact; the `r2-g9`
program checks the Darboux identities.)

This is the "positive alternative" of the task: it is a genuine, non-robust, exactly checkable
certificate through a rational start, with no box around it.

**Theorem 7 (Zariski-dense edge: no certificate — K4).** Let `x0` be a rational start whose orbit
is Zariski-dense in its level `M`. Then no robust certificate (closed graph of boxes, or vector
barrier) accepts `x0`, and no invariant real algebraic variety through `x0` carries the floor.

*Proof.* By `r2-g9` Proposition 2 (J5), a robust certificate that accepts `x0` forces `x0` into
the interior of a compact exactly forward-invariant set `S` whose boundary is a proper invariant
semialgebraic set; by `r2-g9` Corollary 4 the barrier boundary lies in the zero set of an
irreducible `h` with `L h = kappa h` (a Darboux polynomial), a proper invariant real algebraic
variety. By `r2-g9` Proposition 3 the smallest invariant real algebraic variety through `x0` is
the Zariski hull `V_{x0}`; if the orbit is Zariski-dense then `V_{x0} = M`, which is
non-compact. A proper invariant variety cannot contain a Zariski-dense orbit, and `M` is not the
boundary of a compact set. Hence neither accepts `x0`. [] (Hand proof; program marks it
proved-conditional on the `r2-g9` sorries.)

**Consequence (K4).** Whether a rational bounded (or compact-tail) start with a Zariski-dense
orbit exists is **open**. If none exists, the algebraic hull of every rational compact-tail start
is a proper variety and the certificate side is exactly the homographic thin sets (§6); if one
exists, it sits in `C-res` and needs a certificate class beyond semialgebraic/algebraic sets.

## 5. The witness side

**Theorem 8 (the witness side is semi-decidable, not decidable).** The set of starts with a
finite witness (`¬NB`, i.e. a hit, an escape, or an unbounded oscillation) is a countable union
of decidable sets, so it is semi-decidable; a search that runs all witnesses in parallel halts
exactly on it.

*Proof.* `t2` (J4): a hit is found by a finite time at which some gap is `< d`; an escape by a
finite positive-speed crossing of the section; an oscillation by a finite return peak above a
given bound. Each is a finite exact check on the flow. Dovetail by code length and running time
(`t2`, `T2`). [] (Toy exhaustiveness: `the_floored_tail_...`.)

**Theorem 9 (no robust witness).** There is no continuous `f : X -> R` that is a positive lower
bound for `gmin` at a start which is a limit of hitting starts; and no strict barrier certifies
any start of a regular negative level.

*Proof.* `m0` Theorem E: `f <= gmin` continuous and `gmin = 0` on `Hit` forces `f <= 0` on
`closure(Hit)`. `s2` Theorem 2: no non-empty strict barrier set exists in a regular planar level
with `E0 < 0`. [] (Read from the sources; the `s2` program has these as named sorries.)

So the witness side, like the certificate side, has no *open/robust* test: both are forced to be
non-robust, exactly as the task says.

## 6. Resolution of K1 to K5 and K4

Carried from `r2-g9`, sharpened by the dictionary here.

| Item | Statement | Status resolved to |
| --- | --- | --- |
| **K1** | Is `N = int_M B` minus the good part empty (local uniform bound)? | Reduced: `N` is closed, nowhere dense (Baire). For the floored set it is the boundary `{|s| = sigma_0}` by Corollary 4, a non-open set. Whether a rational start lies in `N` is part of `U` (§7). Open. |
| **K2** | Is `int_M B` non-empty for rational data? | Open. The Euler start is on an edge (linearly unstable, Moulton quoted), so it does not settle K2. The homographic starts are interior only in the reduced rigid-motion direction. |
| **K3** | Is the gap margin `delta > 0` at an interior point? | Reduced by Corollary 4 to a **strict** spin margin `|s| >= sigma_0(1+eta)`: an asymptotic approach of `|s|` to `sigma_0` is the only open case, and it is `U` (§7). |
| **K4** | Rational edge start with a Zariski-dense orbit? | Theorem 7: such a start admits **no** robust certificate and no algebraic variety certificate. Existence is open. This is the sharp form of the task's question. |
| **K5** | Core `S'` with a certificate-compatible boundary? | By Corollary 4 (barrier) it needs a Darboux polynomial with a real hypersurface piece bounding a compact region; by the `r2-g9` model it can fail for closed graphs. Equivalent to an invariant hypersurface in the 5-dimensional reduced level. Herman's question. Open. |

**The bound-pair hypothesis, convergence, and the spin lower bound** (the three things the task
names):

* **Bound-pair** (`eps <= 0`): open; named `the_pair_energy_is_nonpositive_on_the_tail`.
* **Convergence** (summability of the tidal drift): false in general on a bounded tail (§3);
  converges only with growth `R_n >= c n^alpha`, `alpha > 1/3`. Named there.
* **All-time spin lower bound**: open; named
  `the_tail_spin_floor_holds_for_every_rational_compact_tail_start`. It is `NB` on the tail.

## 7. The residual `U` is one statement

**Statement P (residual).** Fix rational masses, a regular level `E0 < 0`, `L0 != 0`, rational
`d, S1`. Let `R(d, S1)` be the compact-tail starts whose forward orbit keeps `gmin >= d` and
`R <= S1`, and `H` the homographic set. Is `R(d, S1) ∩ Q^8 ⊆ H`?

* If **yes**: `K_cert` (the homographic thin sets) is complete on `X`, the witness side is empty
  on `X`, and `C-res = ∅`: the dichotomy (C) decides every rational compact-tail start. Node A
  would close for the tail, given the exact certificates of §4.
* If **no**: there is a rational non-homographic start with an all-time floor, it lies in
  `C-res`, and `T2/T3` needs a certificate class beyond semialgebraic/algebraic sets — an
  analytic invariant torus or an omega-limit invariant through an exact rational point. No
  mechanism for that is known (`s2` section 5; Herman).

This is exactly statement P of `CORE-c5-s2tail` section 5, reached here by the node-A route. No
leaf decides it. `CORE-c5-s2tail` C5 gives an explicit rational non-homographic start with the
floor at `t = 0` and a float run to `1e5`; a float run is **evidence only**, not a decision.

## 8. What the program shows, and the sorries

`uv run chemlean three_bodies/leaves/b4-a-admission-tail-spin-boundary.chem.py` runs 11 theorems.
Seven are shown (four exact identities, three finite toys, per the evidence above): the periapse
identity, the two bound-pair/spin-floor implications, the threshold identity, the floored-tail
invariance toy, the three-way split toy, and the non-summability arithmetic. Four are named
`sorry`s, none hidden:

1. `the_pair_energy_is_nonpositive_on_the_tail` — bound-pair hypothesis (open).
2. `the_tail_spin_floor_holds_for_every_rational_compact_tail_start` — all-time spin floor (open).
3. `no_rational_nonhomographic_start_keeps_the_floor` — statement P (open).
4. `a_rational_edge_start_with_a_zariski_dense_orbit_admits_no_algebraic_certificate` — Theorem 7
   (proved-conditional on the `r2-g9` Propositions 2 and 3).

Four theorems rest on `assumptions` (`given`), and that is intentional: the spin-gap implications
hold under the physical bound-pair hypothesis `eps <= 0`, which is the thing that is open. The
program's own `--evidence` lists them.

## 9. What this leaf does not do

* It does not prove `NB(d, S1)` for any rational non-homographic start and does not refute it.
* It does not make the checker laxer and adds no rule to chemlean.
* It does not run ruff, pytest, or `--sorries` on `general_theorem.chem.py` (the final judge's
  job).
* It edits only its two owned files.
