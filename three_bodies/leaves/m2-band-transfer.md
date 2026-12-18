# m2-band-transfer: carrying the margin across a change of binary

Serves node M2 of [LEAF_B.md](../../LEAF_B.md). Kind: new math. Program:
[m2-band-transfer.totum.py](m2-band-transfer.totum.py) (21 theorems, 3 named `sorry`s; `--sorries`
lists the three). It uses `m2-turn-margin-formula`, so a check of it alone takes about 5 to 7
minutes (in a tree run that program is checked once anyway).

**Status: reduced, and the statement as written is ill-posed.** Three things are shown.

* **(A) refuted, at the level of a state.** The hypotheses "gate (1) at h = 1 and the crossing
  r_ij = r_ik" do not force the new pair's margin to be positive. An exact state has both and
  has E_ik - E < 0 (section 3). No constant c that depends only on the exact data of the state
  can exist.
* **(B) an exact transfer identity** for the two margins on the crossing set (section 2).
* **(C) a reduction.** A margin floor psi(e) that holds along every sequence of switches is the
  same as a bound on the turn radii (section 4). So the statement is not an easier
  neighbour of node B. A version that covers all orbits of one level would forbid unbounded
  returns there, which is node O. The corrected targets are in section 6.

It is **not proved**: the orbit-level carry stays open. The state example is not shown to lie on
an orbit (join J-orbit below).

## Joins made by reading, and sources

Joins that no program checks:

* **J-gate.** That the test (1) excludes the band y in [t, 1+h] is note 107 sections 1 and 2
  (`L^2 <= 2 T I`, `K <= M I U^2`, the Cauchy step). Shown since 2026-12-17 for every state in
  space by [m2-note-107-gate](m2-note-107-gate.totum.py), with l <= G0 and the binding bound;
  read are its joins J1 (its unknowns are the state in Jacobi arrows), J2 (the named unknowns
  p, z, X) and J3 (modus ponens from its checked theorems). The program uses only
  the arithmetic test `K > max((A+B)^3, (A/2+B)^2 (4A+B))`, which
  [m2-gate-exact-decision](m2-gate-exact-decision.md) proves equivalent to (1) at some t.
* **J-sand.** The sandwich `0.74 w <= u <= 1.01 w`, `w = B_k / R`, at every turn beyond S1
  comes from [m2-turn-margin-formula](m2-turn-margin-formula.md). Its Jacobi split and tide bound
  are proved there (`jacobi_split`, `tide_is_small`, called here). The numbers of its section 3
  are checked here: `beyond_S1_the_far_body_has_little_motion_at_a_turn`,
  `beyond_S1_the_tide_is_at_most_a_hundredth_of_w` and `the_turn_hypotheses_give_the_sandwich`,
  which shows the givens of `with_the_stated_hypotheses_u_is_between_two_multiples_of_the_kepler_term`.
  Read: that `u = w - motion + tide` and `motion = f h^2/(2 R^2)` are what `jacobi_split` shows at
  a turn; that the tide bound used is T1 of `tide_is_small` at `rho = R - r` (the program shows
  this `rho` is allowed); the definitions of `f`, `B_k`, `G M` and `w`. The turn hypotheses
  `R >= 8 r` and `R >= 2 h^2/(G M)` at every turn beyond S1 are shown since 2026-12-18 by
  `the_turn_hypotheses_hold_at_every_turn_beyond_S1` from `fact_what_is_left` (join J-turn). Used
  only in section 4.
* **J-turn.** At a turn beyond S1 the pair {i, j} is the near pair of `fact_what_is_left` section 2,
  so `r` is the least distance; `R`, `h`, `G M` here are its `R` (the far body's distance from the
  pair's centre of mass), `j` (the far body's spin about that centre per unit of `f`) and `K`.
  `S1 = max(8 rho, 2 C/K)`, `C = 6 K rho + jm^2`, `rho = 2 rho0`, is the size named in the
  docstrings of `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size` and
  `far_body_cannot_change`; beyond S1 is `R >= S1`. Its checked theorems give `r <= rho0` at every
  moment (`the_nearest_pair_is_at_most_this_far`, `r_is_at_most_s_over_w`) and `h^2 <= jm^2`
  (`the_spin_of_the_far_body_is_bounded`), with the joins `fact_what_is_left` lists for them. They
  are the givens of the checked `beyond_S1_the_size_gives_the_turn_hypotheses`: modus ponens.
* **J-orbit.** The state of section 3 is not shown to lie on a hit-free orbit with an earlier
  turn of pair ij and margin at least e. Section 3 refutes a claim about states only.
* **J-jacobi.** The split of the energy in the centre frame into pair energy, far motion `T`
  and far pull. Textbook (Jacobi variables). The program checks it exactly at the example (both
  pairs) and on 400 exact random states, but does not prove it for all states.
* **J-search.** The explicit masses and velocities came from a random exact search (Python
  `Fraction`, 200000 draws, seed 3, over masses `n/100`, `n <= 40`, and velocity components
  `n/100`, `|n| <= 300`). The search is not stored. The state is checked exactly by the program.
  A float search first told me where to look. It is not used in any claim.

Sources:

| Source | Status |
| --- | --- |
| `notes/107-b-handover-gate.md` | read in full (sections 1 to 4) |
| `notes/108-b-tail-work.md` | read, first half to section 4 (the energy-change theorem). The remark that net work over a return has no sign is taken from its abstract |
| `notes/92-b-return-graph.md` | named by the task. Not re-read. Nothing here rests on it |
| `leaves/m2-gate-exact-decision.md` | read in full |
| `leaves/s2-switch-certificate-carry.md` | read in full (Theorem A, section 3, section 4) |
| `leaves/m2-turn-margin-formula.md` | read, sections 1 and part of 2 |
| `fact_what_is_left.totum.py` | read: S1, the nearest-pair bound, the far body's spin bound (called) |
| `leaves/r2-g4-ledger-K6-...` | read (program header and checks) |
| Hill stability (Marchal-Bozis, Szebehely) | from memory only, not read. Nothing rests on it |

No outside paper is used. No float is used in a claim.

## 1. The statement, and what is wrong in it

Notation of note 107, G = 1. Masses `m_i, m_j, m_k`, `M = m_i+m_j+m_k`, `W = -E > 0`.
For a pair P = {a, b} with far body f, the **margin** is the state function

    u_P = E_P - E = m_f (m_a / r_af + m_b / r_bf) - T_f,                     (F)

where `E_P` is the Kepler energy of the pair and
`T_f = (1/2) m_f (m_a+m_b)/M |v_f - v_cm(ab)|^2` is the kinetic energy of f relative to the pair
centre. (F) is the energy split of
[m2-turn-margin-formula](m2-turn-margin-formula.md) section 1 (J-jacobi).

The task asks: given gate (1) at h = 1, a safe prefix, and a crossing of `r_ij = r_ik` at t1 (far body j before and k after, as the task words it), then constants c, T > 0 depending only on exact data such that the
excursion of j with pair {i, k} "starts with `u_ik >= c`" whenever the earlier excursion of k
had `u_ij >= e`; and a map `e -> psi(e)` bounded below along every sequence of switches.

Four faults.

1. **The crossing is not the start of an excursion.** At a crossing in the gate band, note 107
   gives `y = r_jk / p < t < 1`: the pair jk is strictly the nearest pair, and i is at distance
   p from both. Body j is as near to k as i is. It is not far from {i, k}. The excursion of j
   with inner pair {i, k} starts later, at an outward crossing of S1, after a compact stretch.
   The margin that the next trip needs is `u_ik` at a **turn** of that excursion. The
   crossing is in the middle of the stretch. The task knows this, in its last sentence.
2. **Which energy the gate bounds.** The gate bounds `E_jk` from above
   (`E_jk < -eta W`, so `u_jk < (1-eta) W`). It gives no lower bound on `u_ik`. By (F),
   `u_ik >= c` needs `T_j < m_j (m_i / r_ij + m_k / r_jk) - c`. No hypothesis bounds `T_j`.
   This is fault 1 of [s2-switch-certificate-carry](s2-switch-certificate-carry.md), made
   exact in section 3.
3. **"Depending only on exact data."** Read as a function of masses, E, L, d, e and the gate,
   it is false at the level of a state (section 3). Read as a function on all orbits of a level
   it is stronger than node B (section 4).
4. **"Not a sum of per-switch losses."** Correct, and the program of
   [s2-switch-certificate-carry](s2-switch-certificate-carry.md) section 4 shows the additive
   form fails. But a floor psi(e) with no loss at all asks for an invariant, and that is the
   B step of `the_end_state`. Nothing here supplies one.

## 2. An exact identity on the crossing set

Take `r_ij = r_ik = p`. By (F) for pair ij (far k) and pair ik (far j), the terms with
`r_jk` are `m_k m_j / r_jk` in both, so they cancel:

    u_ij - u_ik = (m_k - m_j) m_i / p - (T_k - T_j).                         (X)

**Proof.** (F) twice, subtract. []

Checked: exact equality of (F) with the direct difference `E_P - E` at the example, and (X) at the
example and on 400 exact random states (`the_crossing_identity_holds_on_random_exact_states`,
`the_crossing_identity_at_the_example`). The general proof is two lines, given J-jacobi.

What (X) says. On the crossing set the margins of the two binaries differ by the mass
imbalance term and the difference of the two far kinetic energies. The kinetic energies are not
bounded by anything in the gate. For equal masses `m_j = m_k` the difference is exactly
`T_j - T_k`.

## 3. The state-level counterexample (exact)

Masses (i, j, k) = (7/20, 21/100, 11/50). Positions (units chosen so p = 1): i = (0, 0),
j = (1, 0), k = (cos th, sin th) with half angle `sin(th/2) = 200/10001`,
`cos(th/2) = 9999/10001`, i.e. `a = 100, b = 1` in `(2ab, a^2-b^2)/(a^2+b^2)`. Then

    r_ij = r_ik = 1,     r_jk = 400/10001 (about 0.04).

All three distances are rational, so every number below is an exact rational. Velocities
(before removing the centre of mass):

    v_i = (-13/10, -103/50),  v_j = (53/100, 161/100),  v_k = (-28/25, -197/100).

Exact results (the program checks each, no float):

| Quantity | Exact value | Decimal (shown only to read) |
| --- | --- | --- |
| E | -132727/2600000 | -0.05105 |
| `K = 2 W M L^2` | 55240871609096212431318665781 / 5410163524501632540800000000000 | 0.0102106 |
| `max((A+B)^3, (A/2+B)^2 (4A+B))` | 157889417 / 15625000000 | 0.0101049 |
| `u_ij` | 22489313 / 20800000 | 1.0812 |
| `u_ik` | -286713 / 12350000 | -0.0232 |
| `T_j` | 618404577 / 494000000 | 1.2518 |

* `W > 0` and `K > top`: the gate (1) holds at h = 1, at both t-values 1 and 2 of m2-gate-exact-decision
  Lemma 1. The ratio K/top is about 1.0105, so the margin of the gate is thin.
* r_ij = r_ik, so this state is on the equal-distance set. The nearest pair is jk.
* `u_ij > 0` and `u_ik < 0`: at the same state the margin of the old pair is large and the margin
  of the new one is negative. `T_j` exceeds the far pull of j by 0.0232.

**Statement refuted (A).** *There is a function c(masses, E, L, d, gate) > 0 such that every safe
state with the gate and `r_ij = r_ik` has `u_ik >= c`.* False: this state has the same masses, E,
L, a hit floor d <= 0.04 p (scale: positions x lambda, velocities x lambda^(-1/2) keep K, so the
gate), and `u_ik < 0`. It also refutes `u_ik >= c W` for every c > 0, and every c that does not
depend on more than the state. Proved by the program for this state. A float search suggests
the infimum of `u_ik / W` over gate states is far below zero (a float run: evidence only, not stated
as a number).

**What this does not show.** It does not show a counterexample to the orbit-level claim. The
claim has a second hypothesis, the earlier margin e, which is about the past. J-orbit: I did not
integrate backward. If the state is reached from a turn of pair ij with margin `>= e` by a safe
orbit, then the orbit-level reading of the task fails with c depending only on exact data.
If no such backward orbit exists, the example says nothing about the past. The two cases are
separated by one validated finite integration (leaf L1) for this one state. Not done.

Remark on the hysteresis rule. The example has `r_jk < r_ik`, so under the rule of
[s2-hysteresis-dwell-time](s2-hysteresis-dwell-time.md) (change to the global nearest pair at
`r_P = h gmin`) it is not a change of assignment. This is why Theorem A of
[s2-switch-certificate-carry](s2-switch-certificate-carry.md) (no change ij to ik when the gate
holds for i) does not contradict section 3: the geometric set `r_ij = r_ik` is crossed on gated
levels, but the assignment does not change there.

## 4. Margin floor equals radius ceiling

Take the sandwich J-sand at a turn: `0.74 w <= u <= 1.01 w`, `w = B_k / R`, `B_k = m_k (m_i+m_j)`
(G = 1).

* **(C1)** If `u >= psi > 0` then `w >= 100 psi / 101`, so `R <= 101 B_k / (100 psi)`.
* **(C2)** If `R <= B_k / c` then `u >= 74 c / 100`.

Both are checked by the program as `a_uniform_margin_floor_gives_a_uniform_radius_ceiling`,
`a_radius_ceiling_gives_a_margin_floor` and `radius_from_w_and_the_bound_B_k_over_R`, from `given`
facts. The facts themselves are J-sand.

**Consequence (C3).** A floor psi on the margins of all later turns is equivalent, up to the
factor 101/74, to a ceiling on the turn radii. This is the statement of LEAF_B that R and M
together are equivalent to bounded diameter, now with the constants of m2-turn-margin-formula.
So a map `e -> psi(e)` bounded below along every sequence of switches **is** the bounded-diameter
claim for that orbit. It cannot be easier than node B.

**Consequence (C4).** Let psi be a function of the level (masses, E, L, d) and e only. If, for all
safe orbits of the level having one turn beyond S1 with margin >= e, every later turn has margin
>= psi(e) > 0, then all those orbits have turn radii <= 101 B_k / (100 psi(e)). Such orbits would
have no unbounded returns, so none would be of kind O (node O, [o1](o1-rational-peak-obstruction.md)).
Whether kind-O orbits exist at negative energy is open here. Sitnikov-type models (leaf o3) point
to it, but o3's theorem is quoted from unread sources and nothing here rests on it. So I do **not**
claim (C4) is false. I claim it is at least as strong as the non-existence of unbounded returns for
those orbits. A uniform psi that depends on the level only is therefore the wrong target. The
right psi depends on the orbit, through its own diameter. See section 6.

## 5. The stretch inside the band

What the gate itself gives on the stretch, from note 107 (read), all conditional on J-gate:

* While the state is in the band `max(r_ij, r_ik) <= p`, i.e. on the equal-distance set at
  h = 1, `y < t` and the pair jk has `E_jk <= -eta W / (1-y)`. This is an instantaneous Kepler
  energy. Nothing says it stays negative after the state leaves the band (note 107 section 2, last
  sentence).
* The gap `l <= G0 = A / (W (1 - B^2 D / K))`. On a safe prefix `G0 >= d` is needed for the band
  to be reachable.
* A change of order of r_ij and r_ik passes through the band. A passage takes at least
  `(h-1) d / (2V)` of time from equality to the band edge, by note 107 section 3.

None of these bounds the energy of the pair ik that **leaves** the band, which is what the new
excursion needs. The exact margin of that pair at exit is (F) at the exit state, with `T_j`
unbounded by the gate. The example of section 3 shows the sign can be wrong already at entry.

So a transfer across the band needs the **time history** of `T_j` and the far pull between the
crossing and the exit. That is the content of node B between two turns and no state bound
supplies it.

## 6. What is reduced to, and the corrected statements

Let `u_n` be the margins at consecutive turns beyond S1 of a safe orbit, with the inner pair
changing from ij to ik between turn n and turn n+1.

* **(T-state, proved here, section 3).** The gate and `r_ij = r_ik` do not bound `u_ik` below.
  Corrected statement: *for gate states, `u_ik = u_ij - (m_k - m_j) m_i/p + (T_k - T_j)` (X) and
  no sign of the right side is forced.*
* **(T-eq, conditional on J-sand, section 4).** `inf_n u_n > 0` iff `sup_n R_n < infinity`
  along the orbit. So psi for one orbit is its diameter bound.
* **(C-orbit, open).** For one exact rational start on a safe orbit with a turn of margin
  `u_n = e`, give a rigorous lower bound for `u_{n+1}` of the other binary through the
  compact stretch, as a function of the validated orbit, not of the state. This is the B step. The
  tool that exists is the validated return enclosure and launch admission of L1 and L2
  (leaves `r2-g4-ledger-L1`, `L2`, read only as titles), which gives a **finite** list of
  turns for one start. It does not give psi for all turns.
* **(C-gated, vacuous).** On a level where the gate holds for the shared body, the change ij to ik
  never happens as a change of assignment after time 0 (Theorem A of
  [s2-switch-certificate-carry](s2-switch-certificate-carry.md)). The task statement is
  empty there. Seven levels have all three bodies gated (table quoted by that leaf, not recomputed
  here).
* **(C-lyap, open).** The wanted object is a function `J` on states of a safe orbit with
  `J >= j0 > 0` and `J(next turn) >= J(this turn)` over a change of binary, or a rule that its
  decrease is summable. M1 has the same open wish. [m1o-no-summable-shortcut](m1o-no-summable-shortcut.md)
  says error control alone cannot give it, and
  [r2-g4-ledger-K6](r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.totum.py) shows
  a margin that oscillates for the first five turns in the same-pair case. Section 3 adds that,
  across a change, even the sign is not fixed by the state.

## 7. What is hand and what is checked

* Checked exactly: the example (geometry, gate test, margins, direct-versus-formula identity), the
  crossing identity on the example and on 400 random exact states, the three linear steps of
  section 4 from `given` facts.
* Hand: (X) in general (two lines, J-jacobi), the reading of section 4 consequences, the remarks
  of section 5 (note 107, read).
* Named `sorry`s in the program: J-orbit (the example is on a safe orbit), the unbounded-return
  question, and the B step. The turn hypotheses of J-sand are shown from `fact_what_is_left` since
  2026-12-18 (J-turn), so the whole sandwich is checked, up to its joins by reading.

## Verdict

The statement is false as a state-level claim and, read orbit-level and uniform over a level, is at
least as strong as node B and as the non-existence of unbounded returns. The orbit-level carry
remains open. No node closes.
