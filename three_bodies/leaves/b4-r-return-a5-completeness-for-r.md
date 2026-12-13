# b4-r-return-a5-completeness-for-r: a5's Kepler state table is complete for certificate R

Serves node R of [`LEAF_B.md`](../../LEAF_B.md) (residual `r-return-r28`, "a5 completeness for R").
Kind: interface / reduction. Program:
[b4-r-return-a5-completeness-for-r.chem.py](b4-r-return-a5-completeness-for-r.chem.py)
(34 theorems; `--sorries` lists three, named in section 6).

**Status: proved-conditional.** The lemma's tasks are discharged: the state scalars R reads are
listed and placed in named fields; the field class is proved closed under the operations R uses;
the critical speed `v*` is **settled** — not by putting it in the table (impossible, see below) but
by proving the exact equivalence **the table is complete-for-decisions for R iff a computable
separation `phi > 0` exists**; and the `R = 0` / `Rdot = 0` case a5 left open is decided.
`strict_closed = false`: the equivalence carries an imported direction (Theorem O, J7), and the
reader-set completeness is a hand join over prose (J4).

This leaf **supersedes the earlier reading of this leaf** and **sharpens the sibling
[b4-r-return-complete-kepler-interface](b4-r-return-complete-kepler-interface.md)** in two places:

1. **v\* is a scalar of the crossing state, not "not a start scalar".** The sibling's table labels
   `v*` "not a start scalar". The crossing state `(q, u, Y, V)` determines the note-16 family data
   `(y, e, b, S)` by an exact bijection (section 5.1); note 16 defines `v*` as a function of that
   data (J6). So `v*` **is** read from the crossing state (a real function of it); what it is not is
   an element of the finite-algebraic table. The sibling's phrase is about the table, not about
   determinacy by the state; this leaf states the stronger, correct fact.
2. **The completeness claim is pinned as an equivalence.** The table decides R's output iff a
   computable separation exists (section 5.4) — so the residual is *exactly* the P2 core, and no work
   inside node R closes it. The sibling already writes "decidable iff a computable `phi` exists"
   (section 6 there); this leaf proves the direction `phi => decidable` here (section 5.3) and
   exhibits the reverse as exactly the external P2 core.

It also **records the note-180 route hypotheses separately**: the limiting inner eccentricity
`e_inf > 0` of the note-180 route is a *hypothesis about the departure leg*, not a scalar of a
crossing, so it is **not** a row of the state-read table; it and the integer height `H` are kept in
`R_ROUTE_HYPOTHESES` (section 2). The sibling's table likewise lists only `v*` as non-algebraic and
does not carry `e_inf`; this leaf makes the separation explicit. And it exhibits the **later-crossing
obstruction** (section 5.5): node R is about later crossings, where the state is not rational and the
Diophantine route that decides the start-side comparison does not run.

## Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `LEAF_B.md` rows R, M0, M1, M2, S1, S2, P1-P3; the B table; D to Q | read |
| [`notes/16-b-radial-graph.md`](../notes/16-b-radial-graph.md) (H16: the critical speed) | **read in full** |
| [`notes/180-b-moving-masses.md`](../notes/180-b-moving-masses.md) (the node-R outward-leg route) | **read in full** |
| [r2-hypotheses-at-later-crossings.md](r2-hypotheses-at-later-crossings.md) | **read in full** |
| [CORE-c3-p2.md](CORE-c3-p2.md) (the P2 verdict; section 1 the `Sigma^0_2` level, s2-l1 the equivalence) | **read in full** |
| [b4-a-admission-kepler-critical-speed.md](b4-a-admission-kepler-critical-speed.md) and its `.chem.py` (Theorem O, the Diophantine Theorem D, the separation theorems) | **read in full** |
| [c3-p2-s2-l1-decidable-iff-computable-separation.md](c3-p2-s2-l1-decidable-iff-computable-separation.md) (Theorem L1: the equivalence, both directions) | **read** (statement and the two directions) |
| [p2-rational-start-diophantine.md](p2-rational-start-diophantine.md) (Prop. W, Theorem D, section 5 LATER) | **read** |
| [b4-a-admission-global-p2-separation.md](b4-a-admission-global-p2-separation.md) | read in full |
| [a5-kepler-state-table.md](a5-kepler-state-table.md) and its `.chem.py` | **read in full** |
| [b4-r-return-complete-kepler-interface.md](b4-r-return-complete-kepler-interface.md) and its `.chem.py` | **read in full** |
| [b4-a-admission-kepler-total-table.md](b4-a-admission-kepler-total-table.md) | read in full |
| [a3-multiquad-reduction.md](a3-multiquad-reduction.md), [a4-sign-tower.md](a4-sign-tower.md), [a2-radical-sign-sound.md](a2-radical-sign-sound.md), `b_radical_sign.py` | read as files; not re-proved |
| `what_could_be_kept_map.py` (`energy`, `_state`, `_row`) | read for those functions |
| notes 179, 182, 41, 132, 178 | read at header / cited-section level; used only as r2-hypotheses states them |
| GMPS, Baldoma-Fontich-Martin, McGehee, Marchal-Saari, Pila-Wilkie, Bostan, Post | **quoted only, not read.** Nothing here rests on them. |

Joins no program checks:

* **J1.** Centre-frame energy. The repo's `what_could_be_kept_map.energy` uses the centre frame; the
  first three theorems check the Jacobi algebra for all masses and states. That this is the energy
  the repo means is the read of `energy`/`_state`.
* **J2.** Kepler facts: `eps = |u|^2/2 - K/r`; the apsides solve `2 eps rho^2 + 2 K rho - h^2 = 0`;
  `e` is the length of the Laplace-Runge-Lenz vector. Textbook, not looked up.
* **J3.** The sign procedures a1 (sqrt independence), a2 (linear radical sign), a4 (tower sign),
  used as stated in their files; `radical_sign` is `b_radical_sign`.
* **J4.** The reader set. Nodes S, R, M, P are the four certificate families of `LEAF_B.md`. That
  their prose reads no *state* scalar beyond the table is a hand join (section 2), the program's
  third `sorry`.
* **J5.** H16 (note 16): exactly one critical speed `v*` per section; below it the outer body turns,
  above it escapes with speed to spare, at `v = 0` it falls inward; `v*` is a computable real,
  continuous in the data, and need not be rational. A hand proof "under review".
* **J6.** `v*` is a function of the note-16 family data `(y, e, b, S)` (note 16 section 1). Read.
  With the exact bijection of section 5.1, this makes `v*` a function of the crossing state.
* **J7.** Theorem O of [b4-a-admission-kepler-critical-speed] (the comparison is decidable iff a
  computable separation exists) and Theorem L1 of [c3-p2-s2-l1] (both directions). Read as given;
  the direction "decidable => phi" is not proved here — the leaf's first sorry.
* **J8.** The Diophantine route (Theorem D of [b4-a-admission-kepler-critical-speed] and
  [p2-rational-start-diophantine]): the start-side comparison, on a rational section state off the
  square locus above a threshold, is decided by exact rational arithmetic. Read.

## 0. What certificate R is, and what the lemma asks

Node R asks: for a launch reached by the orbit, at any trip index, **force a return, or already have
a global radius bound**; no last outward leg with no return. A launch is an outward crossing
`R = S` (`R = |Y|`, `S >= S1 > 0`). The certificate reads the state there and decides turn / return /
fast escape. Two named routes carry node R:

* **note 16** (H16): the turn/escape decision compares `Rdot` against the single critical speed
  `v*`. The two **strict** outcomes have exact witnesses `R Rdot^2 < 6` (turn) and `R Rdot^2 > 24`
  (fast escape); only the boundary `Rdot = v*` leaves the table.
* **note 180** (with r2-hypotheses): the arithmetic exclusion of a last outward leg, which needs a
  limiting eccentricity `e_inf > 0` and height control. These are **hypotheses on the departure
  leg**, not scalars of a crossing.

The lemma asks to list every scalar R reads, prove the list closed, resolve `v*`, and decide the
`R = 0` / `Rdot = 0` case a5 flagged undecided for all of S, R, M, P.

## 1. Setting, and the complete centre-of-mass reduction

All inputs rational: masses `m`, `G`, positions `x`, velocities `v` in `Q^3`. Fix one far body `k`,
inner pair `{i, j}`:

    Mp = m_i + m_j,  M = Mp + m_k,  n = m_i m_j / Mp,  f = m_k Mp / M   (rational)
    al = m_j / Mp,   be = m_i / Mp,  K = G Mp                            (rational)
    q = x_j - x_i,   u = v_j - v_i,   Y = x_k - (m_i x_i + m_j x_j)/Mp,  V = v_k - (...)/Mp

`x_k - x_i = Y + al q`, `x_k - x_j = Y - be q`. Swapping `i, j` sends `q -> -q, u -> -u`; every
square and dot product of `q, u` is unchanged, so the labelling is immaterial. The three choices of
`k` permute the three gaps.

Proved by program, exactly, for all masses and all states (section 1 of the program): the inverse map
reconstructs the lab positions componentwise, so `(X, q, Y)` is a bijection and `V_cm = 0` loses
nothing; the three squared gaps read only `q, Y`; and the lab kinetic energy is
`(n/2)|u|^2 + (f/2)|V|^2`. So every lab scalar the R family reads is a function of the Jacobi state
and the rational masses. This closes a5 fault 1 (the centre frame was asserted, not proved).

## 2. The R state read set, and its closure

The R family is the return / last-outward-leg family. Reading the node row and its carrying leaves,
R reads the **state** scalars in the table below. Field codes: **Q** rational; **L1** depth-1 linear
radical sum (a2); **T2** depth-2 tower (a4); **NONALG** a real scalar of the crossing state outside
the finite-algebraic table; **INT** an integer input datum.

| Scalar | Exact formula | Field |
| --- | --- | --- |
| section radius `R = |Y|` | `sqrt(Y.Y)` | L1 |
| `R^2 = Y.Y` | rational | Q |
| sign `Rdot` | `sign(Y.V)`, needs `Y.Y > 0` | Q |
| `Rdot` | `(Y.V)/|Y|` | L1 |
| `Rdot^2` | `(Y.V)^2/(Y.Y)` | Q |
| test value `R Rdot^2` | `(Y.V)^2/|Y|` | L1 |
| outer spin `h_out^2` | `|Y x V|^2` | Q |
| total spin `L` | `n q x u + f Y x V` | Q (vector) |
| kinetic `T` | `(n/2)u.u + (f/2)V.V` | Q |
| energy `E` | `T - sum G m_a m_b/r_ab` | L1 |
| `w = -E` | `-E` | L1 |
| margin `u = E_in - E` | `-(f/2)V.V + G m_k(m_i/r_ik + m_j/r_jk)` | L1 |
| normalised `u_norm` | `u/w` | L1 |
| pair spin `v_norm` | `2 w L_in^2/(n (G m_i m_j)^2) - 1` | L1 |
| `h^2 = |q x u|^2`, `L_in^2 = n^2 h^2` | rational | Q |
| inner spin `sigma = |q x u|` | `sqrt(h^2)` | L1 |
| `eps = u.u/2 - K/r` | linear in `1, r` | L1 |
| `e^2 = 1 + 2 eps h^2/K^2` | linear in `1, r` | L1 |
| `e = sqrt(e^2)` | one nested root, `e^2 >= 0` | T2 |
| `a = -K/(2 eps)` | field inverse | L1 |
| apse floor test | `d <= a` and `q(d) <= 0` | L1 |
| three squared gaps, floor `r_ab^2 >= d^2` | rational | Q |
| `v*` critical speed | scalar of the crossing state, not algebraic | NONALG |

Recorded separately, **not** a state read: the note-180 route **hypotheses** `e_inf > 0` (limiting
inner eccentricity on the departure leg) and the input height `H` (an integer). They are about the
orbit's past/future, not scalars of one crossing, so they are outside the state-read table.

**Closure of the field classes.** The operations R uses are sum, product, quotient in a field, and
one square root of a proven non-negative element. Each keeps the code finite:

* `Q op Q` stays in `Q` (`Q` is a field).
* The square classes of the reads are the classes generated by four input classes — the three gap
  classes `s_ij, s_ik, s_jk` and the section class `Y.Y` — an elementary abelian 2-group of order at
  most `16` (checked as the group axioms on `(Z/2)^4`, `the_gap_square_classes_form_a_group...`). So
  the reads lie in `K = Q(r_ij, r_ik, r_jk, sqrt(Y.Y))`, a multiquadratic field of degree at most
  `16`, which is closed under `+, *, 1/`. The concrete degree-8 subfield check is
  `the_linear_radical_class_is_a_field` (`sqrt2 sqrt3 = sqrt6`, `(1+sqrt2)(1-sqrt2) = -1`, and 200
  exact random inverses `x y = 1`). The universal reduction rule is `sqrt(a) sqrt(b) = c sqrt(sf(ab))`.
* `sqrt(L1 >= 0)` lands in `T2`: the only nested root R reads is `e = sqrt(e^2)`, and `e^2` is a
  squared norm, hence `>= 0` (J2), so the root is legal. No second nested root appears.

**The apse read is depth 1, not depth 2.** R reads the apse **floor test**, not the apse value. For
`eps < 0` the test `periapse >= d` is `d <= a` and `q(d) <= 0`, with `a` and `q(d)` in `Q(r)`. So the
apse decision is L1 even though the value `a(1-e)` is T2 (program `the_periapse_floor_test_is_depth_one`).

**Completeness (J4).** That the prose rows read no *state* scalar beyond this list is a hand join: a
program cannot read a node statement. It is exhibited above and is the program's third `sorry`. If a
row were found to read more, the new scalar is added and placed in a field by the same method (the
table is closed, so this is mechanical). This is the honest residue of the residual.

## 3. Rdot, the `R = 0` case, and the `R-dot = 0` case

**Rdot is defined exactly on the exterior sections.** `Rdot = (Y.V)/|Y|` is defined iff `Y.Y > 0`;
its square is rational and its sign is `sign(Y.V)`. R is queried only at a launch, an outward
crossing `R = S` with `S >= S1 > 0`, where `Y.Y = S^2 > 0`. So Rdot is always defined where R reads
it, and no read occurs at `Y = 0` (program `r_reads_rdot_only_at_an_exterior_crossing`).

**The `R = 0` case (Y = 0), a5 fault 2, is decided.** If `Y = 0` the far body `k` sits exactly at
the inner pair's centre of mass. Three facts, each proved for all masses and states:

* **(a) Gap ratios.** `x_k - x_i = al (x_j - x_i)`, `x_k - x_j = -be (x_j - x_i)`, so the three gaps
  are `r, al r, be r` with `r = |q|`.
* **(b) The chosen inner pair is strictly the widest.** `0 < al, be < 1`, so `al r < r` and
  `be r < r`: the pair `{i,j}` is not the nearest pair.
* **(c) Turning and compact.** With `M2 = R^2 = Y.Y`, `(M2)' = 2 Y.V` and `(M2)'' = 2|V|^2 +
  2 Y.Y''`. At `Y = 0` the first vanishes and the second is `2|V|^2 >= 0`, so `R = 0` is a
  (possibly degenerate) local minimum: a turning point, with `0 < S` for every positive section
  size. The diameter equals the inner gap `r` alone, independent of `S`.

So a state with `Y = 0` is interior to the compact region, never on an exterior section `R = S > 0`.
The certifier routes it to the **S2 compact-encounter branch** with the nearest-pair Jacobi
variables, and never evaluates Rdot there. This **keeps the `R = 0` case** rather than dropping it
as "no far body". At most one of the three far-body choices has `Y = 0`
(`at_most_one_choice_of_far_body_degenerates`), so at least two choices give a well-defined Rdot at
every exterior section.

**The `R-dot = 0` case is decided.** The task names "R-dot = 0 (the far body at the inner centre of
mass)"; these are two different cases, and both are decided. At an exterior section with
`Y.Y = S^2 > 0` and `Y.V = 0`, the radial speed is `Rdot = 0`. By H16 the critical speed is positive
(at `v = 0` the outer body falls inward), so `Rdot = 0 < v*`: the certificate reports a **turn**
(return). The test `Y.V = 0` is rational and exact; the only import is `v* > 0`
(`rdot_zero_at_an_exterior_section_is_a_turn`).

## 4. The inner-pair branches and the depth-1 apse test

For the inner pair, `eps = u.u/2 - K/r`, `h^2 = |q x u|^2`. The apsis equation is
`q(rho) = 2 eps rho^2 + 2 K rho - h^2 = 0` (J2). Three cases, each decided by exact sign tests:

| Branch | Test (exact) | Apsides |
| --- | --- | --- |
| **bound** `eps < 0` | linear-radical sign (a2) | two: `rho_- <= rho_+`, vertex `a = -K/(2 eps)` |
| **parabolic** `eps = 0` | `eps` sign is `0` (a2) | one: `rho = h^2/(2K)`; `a` undefined |
| **unbound** `eps > 0` | linear-radical sign (a2) | one positive root; `a = -K/(2 eps) < 0` |

The floor test `rho_- >= d` is `d <= a` and `q(d) <= 0` in the bound case; `q(d) <= 0` in the
unbound case; and the rational test `h^2 >= 2 K d` in the parabolic case. All three are `Q(r)` sign
tests (a2). This closes a5 review gap 6a. **The R-relevant corollary:** R reads the apoapse only
through the bound branch; with `eps >= 0` there is no apoapse, so an "apoapse <= D" test is vacuous
(`an_apoapse_test_is_vacuous_outside_the_bound_branch`).

## 5. Settling `v*`: a state scalar, an equivalence, and the later-crossing obstruction

### 5.1 `v*` is a scalar of the crossing state (the sharpening)

The note-16 comparison family is parametrised by the inner data `y = (q, u)`, a unit direction `e`, a
transverse vector `b`, and the section radius `S`, and `v* = v*(y, e, b, S)` is a function of that
data (note 16 section 1; J6). The program checks the exact bijection on outward crossings: from
`(q, u, Y, V)` with `R = |Y| > 0`, put `e = Y/R`, `Rdot = (Y.V)/R`, `b = V - Rdot e`; then
`Y = R e`, `V = Rdot e + b`, and `b.e = 0`
(`the_crossing_state_determines_the_note16_critical_speed_data`). So `v*`, a function of
`(q, u, e, b, R)`, **is a function of the crossing state**: it is read from the state. The sibling's
table calls `v*` "not a start scalar"; that is true of the finite-algebraic table, and the present
fact is the sharper one, that `v*` is determined by the crossing state. What `v*` is not is an
element of the finite-algebraic table: it is **not shown algebraic** (note 16 says it "need not be
rational"; [CORE-c3-p2](CORE-c3-p2.md) item 14 says no finite ladder order proves non-algebraicity),
so it cannot be given a `Q`/`L1`/`T2` sign routine (J5). The sharp fact is 5.4: the boundary
`Rdot = v*` is undecidable from the table without a separation.

### 5.2 The two strict outcomes need no `v*`

The strict turn test `R Rdot^2 < 6` and the fast-escape test `R Rdot^2 > 24` (note 16 section 8) are
comparisons, in `Q(|Y|)`, of the table scalar `R Rdot^2 = (Y.V)^2/|Y|` against a rational. Its square
`(Y.V)^4/(Y.Y)` is rational, so its sign is a linear-radical sign (a2). Hence both strict outcomes
are decided by the table **alone**, with no `v*` and no separation
(`the_two_strict_outcomes_use_only_the_table`). Only the boundary `Rdot = v*` leaves the table.

### 5.3 A separation decides the comparison (proved)

`Rdot` is the table scalar `(Y.V)/|Y|` in `Q(|Y|)`; `v*` is the imported critical value. With
`Delta = Rdot - v*`, if a separation `phi > 0` is known (`Delta != 0 => |Delta| >= phi`) and `A, B`
are rational enclosures with `|Rdot - A| <= phi/3`, `|v* - B| <= phi/3`, then `A - B` has the sign of
`Delta`. Proof: if `Delta >= phi` then `A - B = (A - Rdot) + Delta + (v* - B) >= phi/3 > 0`
(`a_separation_decides_the_comparison`), and symmetrically below if `Delta <= -phi`
(`a_separation_decides_the_comparison_below`). So once `phi` is known the comparison is
decided by exact rational arithmetic. This is the direction "`phi` => decidable".

### 5.4 The obstruction: the boundary is exactly the P2 core

On the compact family with `Sigma = {Delta = 0}`, the imported Theorem O
([b4-a-admission-kepler-critical-speed] section 6; J7) gives the equivalence:

> the three-way comparison `Delta > 0` / `= 0` / `< 0` is decidable **iff** a computable separation
> `phi > 0` exists (i.e. iff `Sigma` is decidable), iff P2 is decided.

Why the direction "decidable => `phi`" holds: `U_+ = {Delta > 0}` and `U_- = {Delta < 0}` are each
`Sigma^0_1` (a turn is a finite negative radial speed, a fast escape a finite `R'^2 > 4/R`, note 16
section 2), so `Sigma` is `Pi^0_1`, and no
open certificate accepts a point of `Sigma` (s2-l6 Theorem R); Theorem L1 of [c3-p2-s2-l1] closes
the equivalence. The table supplies `Rdot` exactly but supplies **no `phi` and no value of `v*`**; a
decider for the boundary from the table would *be* a separation, i.e. would settle P2. So **the
state-read table is complete-for-decisions for R iff a computable separation `phi` exists**, and the
residual is exactly the global P2 core — no work inside node R closes it. This is the program's
first `sorry` (`the_critical_comparison_is_the_p2_separation_core`).

The direction "`phi` => decidable" is proved here (5.3), so the leaf gives the sharp conditional
statement `the_table_is_complete_for_r_given_a_separation`.

### 5.5 The later-crossing obstruction (R-specific)

Node R is about **later** crossings, not the start. At a later crossing the state is the `k`-th
iterate of the flow map from a rational start; that map is transcendental, so the crossing state is
not rational and has no known height. The Diophantine route that decides the **start-side**
comparison off the square locus (Theorem D of [b4-a-admission-kepler-critical-speed], on J8) needs a
rational state with an explicit denominator — the integer `N = b2 n p - a2 d q` and its floor
`1/(b2 d q)`. With no rational state and no height there is no `N`, and the floor cannot run. Hence
at a later crossing the **only** decider is a uniform separation `phi` over the whole crossing
family: the comparison is strictly the P2 core, **not** the start-side Diophantine class. This is
exactly the LATER / L2 obligation ([p2-rational-start-diophantine] section 5; the program's second
`sorry`, `the_later_crossing_comparison_needs_a_height_bound`).

### 5.6 The grid test

For `K = 6`, `S = n^2` the grid integer `S p^2 - 12 q^2` equals `(n p)^2 - 3 (2 q)^2`, a pure
identity; were it zero, `sqrt(3) = n p/(2 q)` would be rational, so the integer cannot vanish and its
sign decides the first excursion below the uniqueness threshold
(`the_grid_test_is_exact_algebra`).

## 6. What is proved, conditional, and not shown

**Proved by program (exact, no float):** the Jacobi map is a bijection and every lab scalar is a
function of it; the three gaps read only `q, Y`; the kinetic split; the reader table is finite,
closed and covered; the square-class group `(Z/2)^4`; the read field `K` of degree at most 16; the
concrete radical-field inverse check; the single nested root is legal — the program checks the exact
identity `e^2 = |e_vec|^2` with the Laplace-Runge-Lenz vector `e_vec = (u x h)/K - q/r`, so `e^2` is
a squared norm and `sqrt(e^2)` is a legal root; `Rdot` defined exactly on `Y.Y > 0`; `Rdot^2`
rational; the `Y = 0` gap ratios `al, be`; `al, be < 1`; the turning identity — the program expands
`M2(s) = |sV + (s^2/2)A|^2 = s^2|V|^2 + s^3 V.A + (s^4/4)|A|^2`, so `(M2)'(0) = 0` and
`(M2)''(0) = 2|V|^2 >= 0`; `Y = 0` compact; at most one far-body choice degenerates — the program
checks that the `i`- and `j`-choices are positive scalar multiples of the nonzero vector `x_i - x_j`
when the `k`-choice has `Y = 0` (the last step uses NOHIT, `x_i != x_j`); `Rdot = 0` at an exterior
section is a turn; the crossing-state/note-16 bijection `b.e = 0`; the strict-outcome tests in
`Q(|Y|)`; the separation arithmetic (the two signs of the strict direction of 5.3); the bound /
parabolic / unbound branch identities; the apse floor test depth 1; the apoapse-test vacuity; the
grid identity; the rational-start decision; the real-state recomputation; the conditional
completeness assembly.

**Conditional on** (all named): J1 the read of `energy`/`_state`; J2 the Kepler facts (textbook);
J3 the sign procedures a1/a2/a4; J4 the reader-set completeness (hand join, section 2); J5/H16 (note
16); J6 `v*` a function of the note-16 data; J7 Theorem O / Theorem L1; J8 the Diophantine route.

**Not shown** (the two named `sorry`s of 5.4 and 5.5, and the hand join J4): that the boundary
`Rdot = v*` is decidable from the table (equivalent to P2 — the leaf's first sorry); that the
comparison at a later crossing is decided without a separation (no height bound — the leaf's second
sorry); that the node prose reads no state scalar beyond the table (J4, read not proved). Also open
but outside this leaf: the value of `v*` / the derivation of H16 (J5); that any particular later
state satisfies the floor and margin (the S/R/M dynamics); the H invariant bound (left to the H
fleet). No float run is used for any claim. No outside source was read.

**`strict_closed = false`.** Closure requires a second-agent sound check with no `sorry`, no
read-only join, no open reduction and no missing case. The first and third requirements fail here by
construction: the boundary is provably equivalent to the external P2 core (5.4), and J4 is a prose
read (section 2). Neither can be discharged inside node R.

## 7. Program, sorries, checks

```sh
uv run chemlean three_bodies/leaves/b4-r-return-a5-completeness-for-r.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-a5-completeness-for-r.chem.py
uv run ruff check three_bodies/leaves/b4-r-return-a5-completeness-for-r.chem.py
```

Results.

* `chemlean ...chem.py` -> exit 0, `not finished (34 theorems; resting 3 on sorry, 24 on
  assumptions)`. No theorem is false. The 24 "on assumptions" are the `given` domain hypotheses of
  the symbolic checks (including the separation hypothesis of 5.3), not extra axioms.
* `--sorries` lists exactly three, all named: `the_critical_comparison_is_the_p2_separation_core`
  (5.4), `the_later_crossing_comparison_needs_a_height_bound` (5.5), and
  `the_reader_set_is_the_complete_reading_of_the_node_prose` (J4). No other step is open.
* `ruff check` -> All checks passed; `ruff format --check` -> clean.

No float run is used for any claim. No new proof rule is added; chemlean was not modified. The full
test suite, `ruff check .` and `--sorries` on `general_theorem.chem.py` were not run (no file there
changed); they belong to the final judge.

## 8. Residual coverage

* `r-return-r28` ("a5 completeness for R"): **covered** by sections 2 to 5. The state read set is
  listed and closed (section 2); the centre-frame reduction is complete (section 1); `v*` is settled
  as a scalar of the crossing state with the exact equivalence to the P2 separation (section 5); the
  inner-pair cases are decided (section 4); `Y = 0` is routed to S2 and `Rdot = 0` is decided as a
  turn (section 3). `strict_closed = false` (the P2 import, J4).
* Interface left open, and now *pinned* to an external core: the boundary `Rdot = v*` is exactly the
  global P2 separation ([CORE-c3-p2](CORE-c3-p2.md),
  [b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md)); at a later crossing
  it is the LATER / L2 obligation of [p2-rational-start-diophantine](p2-rational-start-diophantine.md);
  node R's use of the H invariant bound is left to the H fleet.
