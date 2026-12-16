# b4-x-integration-m0-m2: node M0 and node M2 assembled (outside H)

Serves the x-integration group. It reduces LEAF_B node **M** (one positive margin
common to all turns) to its children M0, M1 and M2, and it settles the M0 and M2
leaves that the x-integration inventory lists as residuals **r48** (confinement),
**r49** (pair floor), **r50** (last-trip dichotomy), **r51** (recurrence),
**r58** (frozen reduces to M1), **r59** (turn margin), **r60** (gate decision).
Subtree H is not touched; where an M0/M2 obligation needs H, only the interface is
stated.

**Status: reduced (with one correction and two new exact counterexamples).**
Node M0's confinement is proved-conditional (every step shown, read-only joins named
below). Its certification half — deciding which orbit is in which case — is open and
is *exactly* S2's compact tail (c5). Node M2 reduces to M1 for a fixed pair plus S2,
both open. **No node is closed; `strict_closed` is false.** The program
`b4-x-integration-m0-m2.totum.py` shows the arithmetic of every step: no `sorry`,
but 16 steps rest on named givens that come from other leaves.

## What changed in this revision

1. **Correction to the assembly (Part H).** The previous version claimed
   "M0 and finitely many far-body identities give M", and used the step "every later
   turn has R_n <= S1". That step is **false**: a turn is a time with `R' = 0` **and**
   `R > S1`, so a turn has `R_n > S1`. The correct and stronger statement is that in
   case (iii) the turn set is **finite**, so one common margin exists with no extra
   premise. The premise "finitely many identities" and the false step are removed.
   New theorems: `at_a_turn_the_margin_is_positive`,
   `a_finite_set_of_positive_margins_has_a_positive_least`, `the_m_node_from_m0`.
2. **r59 made concrete.** Two exact counterexamples replace the previous vague
   "the two thresholds differ by a factor 1.37": at a fixed turn the equivalence fails
   in *both* directions, with an exact rational witness each way
   (`no_iff_at_a_fixed_turn_high_side`, `no_iff_at_a_fixed_turn_low_side`).
3. **The certification obstruction stated precisely (r50).** Certifying case (iii)
   for a start is the `Pi_1` statement `NB(d,S1)`; it is S2's core (c5), not a separate
   M0 obligation. `X0` is shown not forward-invariant by an explicit witness. The
   parent is redirected there.
4. **The M2 impossibility stated as a family, not one start (r58).** The frozen
   Case-II data do not determine boundedness: one exact start escapes, and (from
   c5/A2, conditional on GMPS) a whole family of data fails `Q_II`.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `three_bodies/fact_what_is_left.totum.py` | read: S1 formula, spin bound, trip facts (statements and docstrings) |
| `three_bodies/the_end_state.totum.py` | read: `staying_is_the_margin_at_every_turn`, the turn count |
| `three_bodies/what_staying_rests_on.totum.py` | read: `at_a_turn_the_pair_keeps_back`, `a_pair_that_keeps_back_holds_the_third` |
| `three_bodies/notes/41-b-matched-limits.md` sections 1 and 2 | read |
| `three_bodies/notes/107-b-handover-gate.md` | read in full (through the leaves that quote it) |
| `leaves/m0-confinement-bound.md`, `m0-pair-floor-from-spin.md`, `m0-dichotomy-last-trip.md`, `m0-recurrence-excludes-nothing.md` | read in full |
| `leaves/m2-frozen-reduces-to-M1.md` (+ `.totum.py` numbers), `m2-turn-margin-formula.md`, `m2-gate-exact-decision.md`, `s2-switch-gate-all-levels.md` | read in full |
| `leaves/CORE-c1-drift.md`, `CORE-c2-m1.md`, `CORE-c5-s2tail.md`, `B-NONH-AUDIT.md`, `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` | read |
| notes 183, 184, 187 and all `h-*`/`r3-*`/`h4-*`/`CORE-H-*` files | **not read, not touched** (subtree H) |
| any outside paper | **none used** |

No float run is used as proof in this leaf. The 195-start table is cited from
`s2-switch-gate-all-levels`, which computes it in exact rationals. The one numeric in
Part C below (the size of `S1` at the escaping start) is a hand computation from that
leaf's exact ingredients; it is marked as such and nothing rests on its last digit.

## Part A. M0 confinement, with S1 fixed by the start (r48)

Setting: G = 1, masses > 0, energy E = -e < 0, d the hit distance, NOHIT(d).
P = m1 m2 + m1 m3 + m2 m3, g = the least of the three gaps, R the distance of the
third body from the centre of the nearest pair.

**A.1 (m0-confinement-bound, re-derived).** For a = 2P/e: g < a at every time, and
if R <= S1 then the diameter is below S1 + 2P/(-E). Proof. U = T + e >= e, and each
r_ij >= g gives U <= P/g, so g e <= P < a e, giving g < a. The pair bodies lie within
g of the pair centre, so the two other distances are at most R + g <= S1 + a; the
diameter is their maximum. Chem: `the_smallest_gap_is_below_two_P_over_e`,
`the_whole_is_within_S1_plus_a`, `the_tail_diameter_is_below_S1_plus_two_P_over_e`.
Joins by reading: U = T + e >= e; the triangle inequality; the pair centre is on the
segment. No angular momentum or d is used here, only E < 0 and masses > 0.

**A.2 The flagged gap: S1 does not depend on later history.** `m0-confinement-bound`
left open whether the S1 of `fact_what_is_left` is fixed in advance. It is:

    rho0 = P / W          (nearest-pair bound; W = -E kept),
    rho  = 2 rho0         (near-pair width; `far_body_cannot_change`),
    Tbar = P / d          (T <= U <= P/d, every gap >= d; NOHIT),
    jm2  = (2 L^2 + 4 mu12 rho^2 Tbar) / mu_f^2   (L kept; `the_spin_of_the_far_body_is_bounded`),
    C    = 6 K rho + jm2,   K = G M.

Every ingredient is a function of (masses, G, E, L, d). P, K, mu12, mu_f come from the
masses; W = -E and L are conserved; Tbar and rho0 come from those and d. No number read
off the later orbit (trip count, actual turn radii, which pair is nearest later)
appears. Taking the largest over the three possible far bodies gives one fixed S1.

**A.3 A simplification.** max(8 rho, 2C/K) is 2C/K, because C = 6 K rho + jm2 >= 4 K rho
(K, rho > 0, jm2 >= 0). So S1 = 2C/K = 24 rho0 + 2 jm2/K, and the pull bound's
R >= 8 rho condition is implied by R K >= 2 C. Chem:
`eight_times_rho_is_below_two_C_over_K`,
`s1_is_the_closed_form_24_rho0_plus_two_jm2_over_K`, `jm2_is_fixed_by_the_start`.

Join by reading: that the symbols of `fact_what_is_left` stand for what A.2 says, and
that `the_spin_of_the_far_body_is_bounded` uses only L (kept) and Tbar = P/d.

## Part B. The strict pair floor from the spin (r49)

Pair relative position q, velocity u, r = |q|, kappa > 0, s = q x u,
eps = |u|^2/2 - kappa/r. (a) eps <= 0 gives 2 kappa r >= s^2; (b) eps < 0 gives it
strictly; (c) equality in (a) holds iff eps = 0 and q.u = 0. **Proved**
(`m0-pair-floor-from-spin`); re-derived in `pair_floor_non_strict`,
`pair_floor_strict_when_eps_below_zero`, `equality_at_parabolic_pericentre`. The
strict form as originally worded is **false** at eps = 0 (parabolic pericentre).

Join by reading (J4): |q x u|^2 <= |q|^2 |u|^2 (Lagrange identity). Open dependency:
eps <= 0 is **not derived** — in a three-body orbit the pair's two-body energy drifts,
and no bound on (eps)' is in this leaf. Where the caller needs eps <= 0 over time, that
is a separate statement.

## Part C. The last-trip dichotomy, and why it does not certify (r50)

With R the nearest-pair far distance and U = {t : R(t) > S1}, a trip is a maximal
interval of U and a turn a time there with R' = 0. R'' <= -K/(2R^2) < 0 on a trip.

* (i) N, the number of turns, is infinite.
* (ii) N finite and some trip is unbounded above: by concavity it is the last trip, it
  has no turn, and R -> infinity. This is case P, outside M.
* (iii) N finite and every trip bounded: each trip is the opening leg or has a turn, so
  at most N+1 trips; after the last right end T0, R <= S1. This is M0.

**Exhaustive and exclusive** by the split of N, and by "some trip unbounded or none".
This is a partition theorem, conditional on `the_trip_facts` (a named `sorry` in
`m0-dichotomy-last-trip`): Rolle, strict concavity from R'' < 0, and R continuous
across R = S1. The split logic is finite and propositional; it is by hand.

**It sorts, it does not certify — and the certifying half is not an M0 problem at all.**
To certify case (iii) for a given start one must prove

> **NB(d,S1)(x0):** for all t >= 0, every gap >= d and R(t) <= S1.

This is the exact `Pi_1` statement of S2's case (b) (`CORE-c5-s2tail.md` section 1), and
by that note it is equivalent to the spin floor `|ell_P(t)| >= sigma_0 > 0` for all time
(`r2-g3-s2-tail-floor-invariant`), the sorry `spin_floor_for_all_time`. So the open half
of M0 is *the same obligation* as the hard core c5, not a smaller or separate one. The
dichotomy alone does not say which case a start is in.

**Why no invariant-set proof uses X0 as it stands.** The confinement bound is
conditional on R <= S1 and lives in the set

    X0 = { gaps >= d, diameter < S1 + a }   on the level E.

`X0` is **not forward-invariant**. Witness: the exact escaping start of
`m2-frozen-reduces-to-M1` section 5 (masses 1, 1, 1/100; d = 1/1000; collinear,
r_ij = 3/1000, r_ik = 2003/2000, r_jk = 1997/2000 at t = 0). Its gaps are all >= d and
its diameter is about 1.0015; every gap stays >= d for all time (its bootstrap), while
its diameter tends to infinity. Its S1 is the closed form 2C/K = 24 rho0 + 2 jm2/K.
With that leaf's exact ingredients (P = 51/50, W = 164.30358, K = 2.01, L^2 = 0.002396,
mu_f = 2/201) the closed form obeys S1 = 2C/K >= 4 L^2 / (mu_f^2 K), which is about 48
(hand computation, exact rationals, not a program here). That already exceeds the start's
diameter 2003/2000, and a = 2P/e = 34000/2738393 adds nothing that changes it. So the
start lies in X0 at t = 0 and leaves it. Hence M0 cannot be discharged by "the start is
in X0 and X0 is invariant"; the invariance needs a *different* set, and none is known.
This is the same wall as c5.

## Part D. Recurrence and virial do not discharge M0 (r51)

Negative result (`m0-recurrence-excludes-nothing`, proved-conditional). Poincare
recurrence needs a finite invariant measure and a complete flow; the level {E = -e} cut
by R <= S1 is not known to be either (collisions). Even granting them, the rational
starts are a countable (null) set and "almost every" says nothing at one start;
recurrence gives no time bound and no whole-orbit shape. The Lagrange-Jacobi identity
I'' = 4E + 2U = 4T - 2U holds for every orbit, confined or not, so it separates no
confined orbit. Wall: neither tool is a certificate for M0. Hand joins: countable sets
are null; the LJ identity (checked on 200 exact states). Named `sorry`s in that file:
`recurrence_needs_a_finite_invariant_measure_that_is_not_shown`,
`every_rational_start_is_in_a_null_set`,
`a_rational_start_that_is_not_confined_exists_next_to_a_confined_one` (all open, all
negative-side).

## Part E. The turn-margin sandwich, and the iff (r59)

At every turn with `at_a_turn_the_pair_keeps_back` hypotheses (R >= 8r, R >= 2h^2/(GM))
and a far body k with B_k = G m_k (m_i + m_j), the exact turn identity gives

    u_k = E_pair - E = B_k / R - f h^2 / (2 R^2) + tau,
    u_k in [0.74, 1.01] * B_k / R        (sandwich S).

**No iff at a fixed turn** (`m2-turn-margin-formula` section 5), now made exact. The
sandwich has *two* thresholds 0.74 B_k/R and 1.01 B_k/R, and the claim
"u_k >= e <=> R <= C_k(e)" fails for each constant C_k:

* **High side** (`no_iff_at_a_fixed_turn_high_side`). Take h = 0, so u = 1.01 B_k/R, and
  e = B_k/R. Then u = 1.01 B_k/R >= e, but R = 1 > 0.74 R = 0.74 B_k/e. So "u >= e" does
  not give "R <= 0.74 B_k/e".
* **Low side** (`no_iff_at_a_fixed_turn_low_side`). Take u = 0.74 B_k/R and e = 1.01 B_k/R.
  Then R = 1.01 B_k/e, so "R <= 1.01 B_k/e" holds, but u = 0.74 B_k/R < e. So "R <=
  1.01 B_k/e" does not give "u >= e".

Both witnesses are exact rational states; the failure is not an error term.

**But over all turns there is an iff:**

    (there is e > 0 with u_k >= e at every turn)  <=>  (there is S with R <= S at every turn).

Proof. => from u <= 1.01 B_k/R and B_k <= B_max: R <= 1.01 B_max/e at every turn. <= from
u >= 0.74 B_k/R and B_k >= B_min: u >= 0.74 B_min/S > 0 at every turn. Chem:
`a_size_bound_gives_the_turn_margin`, `the_turn_margin_gives_a_size_bound`,
`a_uniform_margin_is_the_same_as_bounded_turn_radii`. This is exactly node M's need:
a common margin exists iff the turn radii are bounded. It is an iff over all turns, not
at one turn.

Open dependencies: `jacobi_split` (the Jacobi energy split; `sorry`), `tide_is_small`
(the Taylor remainder, Hessian norm 2/|x|^3; `sorry`), and the join that the turn
hypotheses R >= 8r, R >= 2h^2/(GM) hold beyond S1 (`fact_what_is_left`, read at
statement level).

## Part F. The note-107 gate is one closed test (r60)

With A = m_j m_k, B = m_i(m_j + m_k), M the total mass, K = 2 W M L^2, and
f(y) = (A/y + B)^2 (A y^2 + B h^2), h >= 1: y f'(y) - 2 f(y) = 2 A B (A + B y)(y^3 - h^2),
so f decreases on (0, h^(2/3)] and h >= 1. Hence the gate holds at some t in (0,1) **iff**
K > f(1) and K > f(1+h); at h = 1 the two numbers are (A+B)^3 and (A/2+B)^2 (4A+B). The
gate plus d > G0 freezes the order of r_ij, r_ik. Chem:
`the_gate_ratio_polynomial_decreases_below_one`,
`the_gate_at_h_one_is_a_max_of_two_closed_forms`.

**Decision table** (`m2-gate-exact-decision`, `s2-switch-gate-all-levels`, exact
rationals): of the 195 residual starts, at d = 1/1000 and h = 1, **12 levels are gated
(26 (level, middle) cases)**, **183 are "neither"** for the note-107 method, and
**0 are frozen** (no start has d > G0; the smallest G0 over the gate cases is 0.0283 at
draw 1320, 28 times the floor). Open dependencies: `note_107_mechanics` (`sorry`, note
107 sections 1-2) and the band-transfer step
`what_is_left_after_the_gate_is_not_shown_here` (`sorry`). **Consequence for M2:** the
freezing route — and with it the whole `m2-frozen-reduces-to-M1` reduction — applies to
none of the 195 at the problem's d. The gate decides nothing on 183 of them.

## Part G. M2 frozen reduces to M1, Case II (r58), as a family

Notation as note 107: a = m_i m_j, A = m_j m_k, B = m_i(m_j + m_k), W = -E, L the spin,
K = 2 W M L^2, D = B + A t^2, G0 = A / (W(1 - B^2 D / K)), d the floor. The gate plus
d > G0 freezes r_ij <= b = B/(W - A/d). Case I is 2Wd > a; Case II is 2Wd <= a.

* **L1 (Case II needs a heavy middle body).** d > G0 and 2Wd <= m_i m_j give m_i > 2 m_k.
  Chem: `case_two_forces_a_heavy_middle_body`.
* **Case II contains a safe escaping start.** Exact rational data make the diameter
  bound **false** on Case II: an explicit start is safe for all time with the far body
  leaving at positive speed. So no inequality from (masses, W, L, d, gate) alone gives a
  diameter bound on Case II. The analysis is a hand bootstrap; the named `sorry` is
  `the_bootstrap_for_the_escaping_start`. (Every number it needs is checked exactly in
  that file.)
* **The impossibility is a family, not one start** (`CORE-c5-s2tail.md` A2, conditional
  on GMPS): for masses (1, 1/2, 1/100), W = 1, d = 1/8, the frozen Case II holds for
  *every* L >= 1, so no proof that uses only (masses, W, L, d, the gate, the flow) can
  show `Q_II` (bounded R). This is the precise statement that the universal form
  "frozen Case II => diameter bounded" is false on a whole set of data, not at one point.
  Conditional on the GMPS input; not read in full.
* **What is left of Case II is M1 for one fixed pair, minus escapes.**

  > **m1_fixed_pair_diameter.** Let d > G0 and 2Wd <= m_i m_j. If the orbit has no final
  > departure of k, then there is a common margin at every turn beyond max(S1, 3b), for
  > the fixed pair {i,j}. (`sorry`, open.)

* **M2 is vacuous in the frozen case** at section max(S1, 3b): beyond 3b the largest gap
  is r_ik or r_jk (as r_ij <= b), so k is the far body and {i,j} is nearest on **every**
  trip. No change of inner pair between trips. The compact jk-nearest moments belong to
  S2 and to M1's re-entry step. Join by reading: a larger section is allowed and the D
  order is frozen.

## Part H. Node M from M0 (CORRECTED), and from M1/M2 in case (i)

**In case (iii), M0 gives M with no extra premise.** Case (iii) has finitely many turns
(at most N+1 trips, N turns, N finite). At each turn `at_a_turn_the_pair_keeps_back`
gives E_pair(n) >= E + B_n/(4 R_n), so the margin u_n = E_pair(n) - E is above
B_n/(4 R_n) > 0 (`at_a_turn_the_margin_is_positive`). A finite set of positive numbers
has a positive least (`a_finite_set_of_positive_margins_has_a_positive_least`). So one
e > 0 works at every turn, which is exactly STAY (`staying_is_the_margin_at_every_turn`).
The turn radii are bounded by the finite maximum of the finitely many R_n
(`finitely_many_turns_give_a_common_margin` states the arithmetic with that maximum).
Chem: `the_m_node_from_m0`.

*The previous version added the premise "finitely many far-body identities" and used
"every later turn has R_n <= S1". A turn has R_n > S1, so that step is false, and the
premise is unnecessary: the finiteness of the turn set is what supplies the margin.* The
corrected implication M0 => M is proved; the hand join is the finiteness of the turn set
(part of `the_trip_facts`).

**In case (i) M is M1's and M2's content.** If N is infinite, M0 fails and the margin
must come from a carried certificate: M1 (same inner pair, H inside the polar band) and
M2 (pair changes, reduced to M1 by Part G). Both are open outside H; this leaf states
only the interface.

## Cross-node completeness for M0 and M2

The x-integration inventory lists r48-r51, r58-r60 for this node; all seven are covered
above. The M0/M2 interfaces, checked against the indexes:

* **M = M0 ∨ (case (i): M1 & M2).** M0 => M proved here (Part H). The case-(i) branch
  is M1 (`c2-m1` leaves) and M2 (Part G); neither is closed. No third case: the
  dichotomy (Part C) is exhaustive.
* **M0(cert) = c5.** The certification half of M0 is `NB(d,S1)`, S2's case (b)
  (`CORE-c5-s2tail.md`), i.e. the spin floor `spin_floor_for_all_time`. There is no
  separate M0 obligation hiding here.
* **M2 = M1(fixed pair) minus escapes** in the frozen case; in the unfrozen case M2 is
  `m2-band-transfer`/`Q_II`, also c5. Escapes route to F2 (positive speed) and P
  (zero speed).
* **H interface.** Where M1 needs the polar band (high angular momentum, unequal pair),
  the interface is H1-H5; this leaf does not use it. Outside the band and for equal
  inner masses M1 is open (`c2-m1`).
* **No omission found** in the other ten groups' coverage of the M0/M2 obligations: the
  M1 (m1-margin), M2 (m2-transfers), S2 (s2-tail) and x-integration indexes all list the
  same carrying leaves named above.

## Honest status, and what still blocks the parent

| Residual | What it was | State after this leaf |
| --- | --- | --- |
| r48 confinement | S1-independence unchecked | confinement proved-conditional; S1 a start function (A.2-A.3); **certifying the case open = c5** |
| r49 pair floor | strict form false at eps=0 | corrected (a)(b)(c) proved; eps <= 0 named as un-derived |
| r50 dichotomy | "sorts, does not certify" | confirmed; certifying case (iii) = `NB(d,S1)` = c5; `X0` shown not forward-invariant |
| r51 recurrence | negative | confirmed; three named open `sorry`s |
| r58 frozen | "Case II = M1 minus escapes" | confirmed; diameter bound false on a *family*; `m1_fixed_pair_diameter` open |
| r59 turn margin | sandwich, not an iff | fixed-turn no iff in **both** directions (exact); **uniform iff proved** |
| r60 gate | table conditional | table cited exactly (12 gated / 26 cases, 183 neither, 0 frozen); `note_107_mechanics` `sorry` open |

Named `sorry`s this leaf depends on (none inside its own program): `the_trip_facts`,
`m1_fixed_pair_diameter`, `the_bootstrap_for_the_escaping_start`, `note_107_mechanics`,
`jacobi_split`, `tide_is_small`, `note_107_gate_and_concavity`, and the three recurrence
`sorry`s. Joins made only by reading: A.1's three hand joins, A.2/A.3's symbol reading,
B's J4, C's `the_trip_facts` and the `NB` identification, F's band-transfer reach, G's
section increase, H's finiteness of the turn set.

**Not closed.** M0 needs a forward-invariant set inside X0 containing the state at T0
with NOHIT there — this is S2's compact tail, the hard core c5, and by c5/C4 no
class-K (semialgebraic) certificate exists for a non-homographic rational start
(conditional on C3*). M2 needs `m1_fixed_pair_diameter` and the S2 transfer margin. The
cross-node implication M0 => M is assembled and its premise is not supplied. Node M is
not closed and neither is D.

## Checks

```sh
uv run totum three_bodies/leaves/b4-x-integration-m0-m2.totum.py
#   b4-x-integration-m0-m2.totum.py: ok (21 theorems; resting 16 on assumptions)
uv run totum --sorries three_bodies/leaves/b4-x-integration-m0-m2.totum.py
#   b4-x-integration-m0-m2.totum.py: ok (21 theorems; resting 16 on assumptions)
uv run ruff check three_bodies/leaves/b4-x-integration-m0-m2.totum.py
#   All checks passed!
uv run ruff format --check three_bodies/leaves/b4-x-integration-m0-m2.totum.py
#   1 file already formatted
```

No `sorry`, no float, inside the program. The 16 assumptions are the named givens that
carry the other leaves' steps (the sandwich, the tide bound, the turn identity, the gate
identity); each is attributed above. Full checks (ruff on the tree, pytest, `--sorries`
on `general_theorem.totum.py`) are the final judge's, not this leaf's.
