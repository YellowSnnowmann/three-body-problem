# b4-a-admission-kepler-critical-speed: the Kepler critical-speed comparison, decided where it can be

Serves node A (admission), residual **a-admission-r5** (the a5 Kepler table and the critical speed).
Kind: computation. Program:
[b4-a-admission-kepler-critical-speed.totum.py](b4-a-admission-kepler-critical-speed.totum.py)
(the exact-arithmetic checks; the `--sorries` list is given in section 9).

**Status: reduced.** Two things are now settled that the earlier attempts left as a single open
"equality". (1) **Obstruction:** the exact equality `Rdot = v*` is *not* decidable from the Kepler
state table, and, more precisely, the three-way comparison is decidable **iff** a computable
separation exists — i.e. the comparison *is* the open P2 core, in both directions. So the phrase
"the `v*` comparison is decidable from the table" is false as written and is corrected here to a
sharp trichotomy. (2) **Rigorous alternative:** on an explicit class of rational section states — the
off-square locus, above the threshold — the comparison **is** decided by exact Diophantine
arithmetic, with no separation and no value of `v*`: the equality is *refuted* there and the side
follows from the finite open witness. The only residual is the on-locus / near-critical equality and
the later crossings, which are exactly the P2 core. This leaf supersedes
[a5-kepler-state-table](a5-kepler-state-table.md) (two statement faults) and sharpens
[b4-a-admission-kepler-total-table](b4-a-admission-kepler-total-table.md) (which placed `v*` as a
bare call) and the previous version of this leaf (which left the equality as one unnamed step).

What is different from the previous version, in one line: the previous version proved `v*` is a
computable real and the strict comparison decided *given a separation* `phi`, then left the equality
to the P2 decider. That is a **reduction in one direction only**. Here the other direction is
proved (decidable `=>` separation), so the residual is pinned as an equivalence; and a class is
exhibited where the comparison is decided outright, so "decidable from the table" is true there
without any `phi`.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| [a5-kepler-state-table.md](a5-kepler-state-table.md) and its `.totum.py` | **read in full** |
| [b4-a-admission-kepler-total-table.md](b4-a-admission-kepler-total-table.md) and its `.totum.py` | **read in full** |
| [p2-rational-start-diophantine.md](p2-rational-start-diophantine.md) (Prop W, Theorem D, the grid, the `F = 0` and later-crossing sections) | **read in full** |
| [b4-a-admission-p2-diophantine-exact.md](b4-a-admission-p2-diophantine-exact.md) (the corrected exact test, `d_4`, the magic angle, `d_6`) | **read in full** |
| [b4-a-admission-global-p2-separation.md](b4-a-admission-global-p2-separation.md) (Theorem S, Prop. L1, the three cases) | **read in full** |
| [CORE-c3-p2.md](CORE-c3-p2.md) (the P2 verdict; section 1 the `Sigma^0_2` level, s2-l1 the equivalence) | **read in full** |
| [c3-p2-s2-l1-decidable-iff-computable-separation.md](c3-p2-s2-l1-decidable-iff-computable-separation.md) (Theorem L1: the equivalence, both directions) | **read** (its statement and its steps B, C) |
| [c3-p2-s2-l6-honest-D-prime.md](c3-p2-s2-l6-honest-D-prime.md) (Theorem R: a robust sound verifier accepts no start of P) | cited in section 6 via [CORE-c3-p2.md](CORE-c3-p2.md) (read in full); the leaf itself **not read** |
| [a3-multiquad-reduction.md](a3-multiquad-reduction.md) (the d-form field `K`, exact zero and sign) | **read in full**; its `.totum.py` not re-run |
| [a4-sign-tower.md](a4-sign-tower.md) (the depth-2 tower sign) | **read in full** |
| [a2-radical-sign-sound.md](a2-radical-sign-sound.md), [b_radical_sign.py](../b_radical_sign.py) | read as cited; `radical_sign` **read in full** |
| `notes/16-b-radial-graph.md` (H16: sections 1, 2, 5, 8) | **read in full** |
| other `notes/`; `LEAF_B.md`, `CONTINUE.md`, [leaves/README.md](README.md), `B-NONH-AUDIT.md` | read in part |
| `what_could_be_kept_map.py` (`energy`, `_state`, `_row`) | read for those functions (via total-table) |
| GMPS, Baldoma-Fontich-Martin, Burago-Ferleger-Mather, McGehee, Pila-Wilkie, Post | **quoted only, not read.** Nothing here rests on them. |

Joins no program checks:

* **J1. Centre frame.** The energy is the centre-of-mass energy used by the repo's `energy`; the
  Jacobi algebra is checked in total-table (`the_kinetic_energy_splits`,
  `the_angular_momentum_splits`). Here it is the read of `energy` and `_state`.
* **J2. Kepler facts** (textbook, not looked up): `eps = |u|^2/2 - K/r`; the apsides solve
  `2 eps rho^2 + 2 K rho - h^2 = 0`; `e` is the length of the Laplace-Runge-Lenz vector.
* **J3. Sign procedures** a1 (square-root independence), a2 (`radical_sign`), a4 (tower sign), used
  as stated in their files and never re-proved here.
* **J4. Reader set.** S, R, M, P are the four certificate families of `LEAF_B.md`; the bookkeeping
  is checked in total-table; the match of their scalars to a3's field `F` is done in section 4 here.
* **J5. H16** (note 16): exactly one critical speed exists; below it the outer body turns, above it
  escapes with speed to spare; the two open searches halt off the critical graph; `v*` is `C^1` with
  a computable Lipschitz constant on the compact family. Note 16 is a hand proof "under review".
  Every dynamical statement here is conditional on J5. It is a named assumption, not a `sorry`.
* **J6. Proposition W** (p2-rational-start section 2): on the critical shot `|F| <= C_F/S^2`, with
  the explicit `C_F`. Its dynamical joins J1-J4 there are read; it is a named assumption.
* **J7. The Diophantine floor identity** and the rational-square criterion (valuation parity): these
  are re-checked in the program, but the underlying `2 K_M S` square criterion is J-SF of
  b4-a-admission-p2-diophantine-exact, read as given.
* **JO. The obstruction** (sections 5, 6): the semi-decidability of the two strict outcomes and the
  no-open-certificate fact for the equality. Hand argument, self-contained; the equivalence
  direction is Theorem L1 of c3-p2-s2-l1, read as given.

## 1. Setup

All inputs rational: masses `m`, `G = 1` for the Diophantine part (as in note 16 section 7 and
p2-rational-start), positions `x`, velocities `v` in `Q^3`. For one far body `k` and inner pair
`{i, j}`,

    Mp = m_i + m_j,  M = Mp + m_k,  n = m_i m_j / Mp,   K_in = G Mp   (inner Kepler parameter)
    K_M = G M                                                        (far-body mass factor)
    q = x_j - x_i,  u = v_j - v_i,   Y = x_k - (m_i x_i + m_j x_j)/Mp,  V = v_k - (m_i v_i + m_j v_j)/Mp

Then `s_r = q.q`, `h^2 = |q x u|^2`, `uu = u.u`, and the inner distance is `r = sqrt(s_r)`. **The
two `K`'s differ**: a5's `K = G Mp = K_in` is the inner Kepler parameter of the `eps`, `a`, `e`
formulas; the Diophantine `F` below uses the *total* mass factor `K_M = G M`. a5 and total-table
write only `K_in`; p2-rational-start writes `K = m_1 + m_2 + m_3`, which is `K_M`. The clash is
flagged wherever it could mislead.

At an **outward section state** (the start of the comparison family, `R = |Y| = S`, `S` rational,
`R' > 0`), write the radial speed and the outer speed squared

    Rdot = (Y.V)/R,      w = |V|^2,      V = Rdot e + b/S,  e = Y/R,  so  w = Rdot^2 + |b|^2/S^2.

Both `Rdot` and `w` are **rational** at a rational section state. The critical speed is `v*(d; S)`
(H16), a limit of the flow; `Delta = Rdot - v*`, and `Sigma = {Delta = 0}` is its graph.

## 2. The `eps` boundary is decided by a rational test

Per unit reduced mass `eps = uu/2 - K_in/r = uu/2 - (K_in/s_r) sqrt(s_r)`, an element of `Q(r)`
(`r = sqrt(s_r)`).

* **`eps = 0`.** Multiply by `2r > 0`: `eps = 0` iff `uu r = 2 K_in`. The program's `eps_zero_forward`
  and `eps_zero_backward` give the two implications; the equivalent radical-free test is
  `uu > 0 and uu^2 s_r = 4 K_in^2`.
* **`eps >= 0`.** The same clearing is an equivalence on signs: `eps >= 0` iff `uu r >= 2 K_in` iff
  `uu^2 s_r >= 4 K_in^2` (**new here**: the previous version only checked this on samples; the two
  implications `eps_sign_forward`, `eps_sign_backward` are now actual theorems). The exact `Q(r)`
  sign (a2) agrees with the rational inequality on 900 far-body samples
  (`eps_sign_matches_the_rational_inequality`). So the bound branch `eps < 0` and the unbound branch
  `eps >= 0` are both exact, with no interval routine.

Join **J2** is the only reader here (the definition of `eps`).

## 3. The degenerate branches carry a value or a verdict, not "no value"

| Branch | Exact test | What the table returns |
| --- | --- | --- |
| `Y = 0` | `Y.Y = 0` (rational) | `R = 0`, `Rdot` undefined: verdict **"no far body"** (`branch_Y_zero_is_the_no_far_body_case`). |
| `h^2 = 0` | `h^2 = 0` (rational) | `q ∥ u`, a radial (collision) orbit; `e^2 = 1`, so `e = 1`; apsis equation `rho(2 eps rho + 2K_in) = 0`, roots `0` and `-K_in/eps` (`branch_h2_zero_is_the_radial_orbit`). |
| `eps = 0` | `uu > 0` and `uu^2 s_r = 4K_in^2` (section 2) | `a = -K_in/(2 eps)` undefined, but the periapse is the line root `rho = h^2/(2K_in)`; floor test `rho >= d` is the rational `h^2 >= 2 K_in d` (`branch_eps_zero_gives_the_linear_apsis_value`). |
| `eps > 0` | `uu^2 s_r > 4K_in^2` | unbound: `a < 0`, no apoapse, one positive periapse; floor test `q(d) <= 0` with `q(d) = 2 eps d^2 + 2K_in d - h^2`. |
| `eps < 0` | `uu^2 s_r < 4K_in^2` | bound: two apsides `rho_- <= rho_+`, vertex `a`; floor test `d <= a` and `q(d) <= 0` (a5 section 6). |

## 4. Matching the table fields to a3's field representation

a3 represents the multiquadratic field `K_a3 = Q(r_ij, r_ik, r_jk)` (written `K` in a3) by its
**d-form**: a finite map on squarefree classes, with an exact zero test and sign. Its one limit is
`sqrt`, which can leave the field (a3 section 7). The field assignment of the Kepler block:

| Table scalar | Exact formula | Field | In a3's `K_a3`? |
| --- | --- | --- | --- |
| `r_ab^2` (all pairs) | `q.q`, `(Y+al q).(Y+al q)`, `(Y-be q).(Y-be q)` | `Q` | yes |
| distances, `1/r_ab` | `r_ab / s_ab` | `Q + Q r_ab` | yes (`distance_reciprocals_live_in_the_a3_field`) |
| `L_in^2 = n^2 h^2` | `n^2(q.q)(u.u) - n^2(q.u)^2` | `Q` | yes (`l_in_squared_is_rational`) |
| `E_in` | `(n/2)uu + (-G m_i m_j/s_r) r_ij` | `Q(r_ij) ⊆ K_a3` | yes (`e_in_lives_in_the_a3_field`) |
| `e^2` | `(1 + h^2 uu/K_in^2) + (-2 h^2/(K_in s_r)) r_ij` | `Q(r_ij) ⊆ K_a3` | yes (`e_squared_lives_in_the_a3_field`) |
| `Rdot` | `(Y.V)/(Y.Y) sqrt(Y.Y)` | `Q(sqrt(Y.Y))` | **not necessarily**: a depth-1 radical (a2) (`rdot_lives_in_a_depth_one_radical_field`) |
| `e = sqrt(e^2)` | root of `X^2 - e^2` | `Q(r_ij)(e)` | **no in general**: one quadratic step up (`e_is_one_quadratic_step_above_the_a3_field`) |
| periapse, apoapse | `a(1 ∓ e)`, `a = -K_in/(2 eps)` | `Q(r_ij)(e)` | **no in general**: depth-2 tower (a4) (`apsides_are_depth_two_over_the_a3_field`) |
| periapse floor test | `d <= a` and `2 eps d^2 + 2K_in d - h^2 <= 0` | `Q(r_ij) ⊆ K_a3` | yes (`periapse_floor_test_is_decided_in_the_a3_field`) |

So `E_in`, `L_in^2`, `e^2` and the distances are a3 elements (depth 1); `Rdot` is a depth-1 radical
in `Q(sqrt(Y.Y))`, in `K_a3` only if `Y.Y`'s square class merges with the gaps; the eccentricity `e`
and the apse **values** are the **depth-2 tower** of a4, *not* a3 elements in general. The task's
phrase "match `e` and apse to a3's field representation" is corrected here: they match to **a4's**
tower; only their **decisions** (the floor test) stay in `K_a3`, because the floor test is the
depth-1 factorization `q(d) = 2 eps (d-rho_-)(d-rho_+)` with `eps, a, q(d)` in `Q(r_ij)`.

## 5. `v*` is a computable real, and the strict comparison is semi-decidable

**`v*` is a computable real.** With a bracket `[a, b]`, `a <= v* <= b`, take the two trisection
points `t1 = a + (b-a)/3`, `t2 = a + 2(b-a)/3`; they are distinct
(`the_two_trisection_points_are_distinct`), so at least one is off the critical graph and the
two-outcome test at it halts (J5). Replace the matching endpoint; the retained interval is one or two
adjacent thirds (`trisection_step_shrinks_the_bracket`), width at most `2(b-a)/3` per round
(`bracketing_modulus_is_two_thirds_to_the_n`, checked exactly for `n = 0..60`;
`the_bracketing_is_monotone`, checked on a concrete bracket). So to accuracy `2^{-m}` run `n` rounds
with `(b-a)(2/3)^n <= 2^{-m-1}`. There is **no closed formula**; `v*` may be irrational. This is note
16 section 5 with the constant made explicit, **conditional on J5**.

**The two strict outcomes are semi-decidable.** Define `Delta = Rdot - v*` on the compact family.
Below `v*` the outer body **turns**: at a finite time `R'` becomes negative (note 16 section 2), an
open condition. Above it the outer body **escapes with speed to spare**: at a finite time
`R'^2 > 4/R` on the ascent, which persists by the monotonicity of `R'^2 - 4/R`
(note 16 section 2). Both are witnessed in finite time and checkable on a computable orbit enclosure
with finitely many exact tests. Hence

    U_+ = {Delta > 0}   and   U_- = {Delta < 0}     are each semi-decidable (Sigma^0_1).

**A separation decides the strict comparison.** `Rdot ∈ Q(sqrt(Y.Y))` is algebraic (section 4). If
`|Delta| >= phi > 0` and `A, B` are rational enclosures with `|Rdot - A| <= phi/3`,
`|v* - B| <= phi/3`, then `sign(A - B) = sign(Delta)`
(`an_algebraic_value_above/below_vstar_is_decided_by_a_separation`). This is the previous version's
positive reduction, kept.

## 6. The obstruction: the equality is not decided by the table

**Theorem O (the equality is a boundary, not a table entry).** On the compact family, with
`Sigma = {Delta = 0}`:

1. `Sigma` is the graph of the `C^1` function `v*`, with **empty interior** (H16, J5). It is the
   common boundary of the two open sets `U_+`, `U_-` of section 5.
2. `{Delta = 0}` is `Pi^0_1`. *Proof.* `Delta != 0` is `U_+ ∪ U_-`, a union of two `Sigma^0_1` sets
   (section 5), hence `Sigma^0_1`; its complement `Sigma` is therefore `Pi^0_1`. No **open
   certificate** accepts a point of `Sigma`: the two available searches are the `Sigma^0_1` sets
   `U_+`, `U_-`, which are open and disjoint from `Sigma`, so at a point of `Sigma` neither finite
   witness ever appears, and a method whose acceptance is a finitely-witnessed open condition never
   accepts it (s2-l6 Theorem R, adapted). Whether `Sigma` is nevertheless `Sigma^0_1` (decidable) is
   exactly the separation question of item 3.
3. Therefore the three-way comparison (which of `Delta > 0`, `Delta = 0`, `Delta < 0`) is decidable
   **iff** `{Delta = 0}` is decidable **iff** a computable separation `phi > 0` exists with
   `Delta != 0 => |Delta| >= phi` (Theorem L1 of c3-p2-s2-l1, both directions, adapted: given `phi`,
   compare a `phi/3`-enclosure of `Delta` with `phi/2`; given a decider, the first `n` with
   `|A_n| > 2^{-n}` gives `phi = |A_n| - 2^{-n}`).

**Consequence, and the correction.** The table supplies `Rdot` exactly, but it supplies **no
`phi`** and **no value of `v*`**. By Theorem O(3), a decision procedure for the equality from the
table would *be* a computable separation, i.e. would settle P2 (CORE-c3-p2). So the phrase "the `v*`
comparison is decidable from the table" is false in general: what is true is the trichotomy
"`U_±` semi-decidable, `Sigma` not". This is the *reverse* direction the previous version left out.
It does not make the leaf weaker: the equality is now known to be **equivalent** to P2, so no work
inside node A can close it, and the leaf's job is to say exactly that (and to decide what it can).

## 7. The Diophantine class where the comparison **is** decided

The obstruction is about the equality. Off the equality, a class is decided outright — with exact
rational arithmetic, no separation, no `v*` value. This is the "Diophantine route".

At an outward section state with `w = Rdot^2 + |b|^2/S^2` rational, put

    F = S w - 2 K_M.                                       (K_M = G M, section 1)

**Proposition W (J6).** If the shot from the section state is the critical one (`Delta = 0`, i.e.
`R -> infinity`, `R' -> 0`), then `|F| <= C_F/S^2`, with `C_F` explicit in the masses, `a`, `H`.

**Proposition D0 (the exact floor).** Write `2 K_M = a2/b2`, `S = n/d`, `w = p/q` in lowest terms
and set `N = b2 n p - a2 d q`. Then `N` is a whole number and `F = N/(b2 d q)`
(`F_is_the_whole_number_over_the_denominator`). If `N != 0`, then `|F| >= 1/(b2 d q)`
(`diophantine_floor_on_cases`: the whole-number fact `|N| >= 1`, checked on cases).

**Theorem D (the comparison is decided off the square locus, above the threshold).** Suppose the
section state is **rational** and

    (i) N != 0     and     (ii) S^2 > C_F b2 d q.

Then `Delta != 0`: the equality is **refuted**. Consequently the comparison `Rdot` vs `v*` is
**decided**, and its side is found in finitely many steps.

*Proof.* By (i) and D0, `|F| >= 1/(b2 d q)`. By (ii) and
`the_floor_beats_the_work_bound_at_the_stated_threshold`, `1/(b2 d q) > C_F/S^2`, so
`|F| > C_F/S^2`. If `Delta = 0` then W forces `|F| <= C_F/S^2`, a contradiction. So `Delta != 0`.
Then `Delta ≠ 0` lies in `U_+ ∪ U_-` (section 5), so a finite open witness exists; a dovetail of the
turn search and the fast-escape search halts and reports the side (section 5: both are semi-decidable
and one must halt once `Delta != 0` is known). Both (i) and (ii) are exact rational tests, and `C_F`
is explicit; so the whole procedure is finite and exact. QED, given J5 and J6.

**The class is nonempty and the condition is exact.** With `w = u^2` (`u = |V|` rational), `F = 0`
iff `(S u)^2 = 2 K_M S` for `S > 0` (`F_vanishes_exactly_when_two_KS_is_a_square`, now proved **both**
directions, not only the identity), so `N != 0` iff `2 K_M S` is **not** a rational square — decided
by valuation parity
(`the_rational_square_test_is_exact_on_a_grid`, `twelve_is_not_a_rational_square_but_16_is`). Example:
masses `1, 3, 2` (`K_M = 6`, `2K_M = 12`), `S` an integer square: `2 K_M S = 12 S` is never a
rational square (the exponent of `3` is odd), so (i) holds for every such rational state; (ii) holds
above `S^2 > C_F b2 d q` (here `b2 = d = q = 1`, so `S^2 > C_F`), with the explicit work bound
`C_F = 122400/169 ≈ 724` for this example (note 16 section 8; p2-rational-start, Prop. W, where
`C_F/(2K) = (17/6)(60/13)^2`). The program's instance
(`off_the_locus_start_is_excluded_above_the_threshold`) checks `S = 36` (an integer square), `w = 1`:
`N = 24`, `|F| = 24`, and the floor `1/(b2 d q) = 1 > C_F/S^2 = 850/1521`, with `S^2 = 1296 > C_F`.
So for this class "the Kepler family test is decidable from the table" is **true**
given J5/J6 (H16, Prop. W), and needs **no separation** — unlike the general case of section 6.
(An earlier draft took `S = 7` with `C = 12`; that `C` is not the work bound of these masses, whose
`C_F` is about `724`, so `S = 7` does not meet the threshold and decided nothing.)

**Where the Diophantine route stops.** (a) On the **square locus** `N = 0` (`2 K_M S` a rational
square) the floor is silent, `F = 0` is attainable (`a_square_locus_state_has_F_zero`), and the
equality is the second-order question `Phi = d_4/S^2 + ...` — the open obligation **N2**
(b4-a-admission-p2-diophantine-exact, where `d_4` and the magic angle are computed). (b) At **later
crossings** the state is `P^{k-1}` of a rational start, not rational and with no known height, so
the floor cannot run — the open obligation **LATER / L2** (p2-rational-start section 5). Both are
exactly the P2 core of section 6; neither is a table read.

## 8. What is decided for a rational start

| Kepler family test | Decided? | How |
| --- | --- | --- |
| `eps < 0` / `= 0` / `> 0` | **yes**, exact | `Q(r)` sign (a2), or the rational `uu^2 s_r` vs `4K_in^2` (section 2) |
| `Y = 0` (no far body) | **yes**, exact | `Y.Y = 0` (section 3) |
| `h^2 = 0` (radial, `e = 1`) | **yes**, exact | `h^2 = 0` (section 3) |
| `eps = 0` (linear apse) | **yes**, exact | `rho = h^2/(2K_in)`, floor `h^2 >= 2K_in d` (section 3) |
| periapse/apoapse floor tests | **yes**, exact | depth-1 test in `K_a3` (section 4) |
| `Rdot` vs `v*`, strict `|Delta| >= phi` | **yes**, given `phi` | algebraic vs computable, `phi/3` enclosures (section 5) |
| `Rdot` vs `v*`, **rational section state, off-square locus, above threshold** | **yes** (given J5/J6), no `phi` | Diophantine floor + finite witness (section 7, Theorem D) |
| `Rdot` vs `v*`, on the square locus / near critical / later crossing | **open** (P2 core) | named sorries (section 9); equivalent to P2 (section 6) |

So the honest closure of a5's "the critical speed is not in the table": `v*` is a computable real,
the strict comparison is semi-decidable and decided when a separation is known, and the equality is
**exactly** the P2 problem — not a table fact. A concrete class of rational starts where the whole
comparison is decided is exhibited. What remains is the P2 core, and node A cannot close it.

## 9. Sorries, and what is proved, conditional, and not shown

The program's `--sorries` lists exactly two:

* `the_square_locus_equality_is_the_open_p2_core` (N2). On `{N = 0}` (the square locus) the state is
  in `Sigma` iff `Phi = 0`, and `Phi = d_4/S^2 + ...` — the second-order coefficient `d_4` and its
  zero set on the inner family. This is the P2 core, equivalent to the separation of section 6.
* `the_later_crossing_comparison_needs_a_height_bound` (LATER / L2). At a later crossing the state
  is not rational and `F` has no known height, so the floor cannot run.

**Proved by the program (exact, no float):** the `eps = 0` forward/backward and the `eps >= 0`
forward/backward (now actual theorems, not samples); the three degenerate branches; the trisection
distinctness, contraction, the `(2/3)^n` modulus and the monotone bracket; the two separation
directions; the field identities placing `E_in`, `L_in^2`, `e^2`, `1/r_ab` in `Q(r_ij)`, `e` a
quadratic step above, and the apsides as depth-2; the periapse floor factorization; the Diophantine
floor identity and cases; the threshold algebra; the two-sided floor (`F > C/S^2` for `F >= g` and
`-F > C/S^2` for `-F >= g`, so `|F| > C/S^2` whenever `|F| >= g > C/S^2`); the rational-square grid;
the `F = 0` examples. The `F = 0` iff `(S u)^2 = 2 K_M S` is proved **both** directions, under the
exact hypothesis `S > 0`. The one step the program does **not** prove is the non-membership of `e` in
`K_a3`: that is the reading of a3 section 7 (join J3), and the program proves only the quadratic
relation `e^2 = e2`.

**Conditional on** (all named): J1 the read of `energy`/`_state`; J2 the Kepler facts (textbook);
J3 the sign procedures a1/a2/a4 (a4's induction is a `sorry` in its own file); J4 the reader set;
**J5/H16** (note 16, a hand proof under review); **J6/Prop. W**; J7 the square criterion; and the
**hand argument JO** (sections 5-6), which is self-contained and rests only on the `Sigma^0_1`
level of the two open searches (H16 section 2, J5) and Theorem L1 of c3-p2-s2-l1 (read).

**Not shown:** the on-locus / near-critical equality (N2, the P2 core); the later-crossing comparison
(LATER); the value of `v*` in closed form (none exists); that `v*` is irrational. No float run is
used for any claim.

## 10. Run

    uv run totum three_bodies/leaves/b4-a-admission-kepler-critical-speed.totum.py
    -> not finished (35 theorems; resting 2 on sorry, 21 on assumptions); exit 0
    uv run totum --sorries three_bodies/leaves/b4-a-admission-kepler-critical-speed.totum.py
    -> the same line, then exactly the two sorries of section 9; exit 0

The 21 on assumptions are the `given` hypotheses of the deciding tests (the Kepler identities, the
contraction and separation arithmetic, the Diophantine threshold, and the `S > 0` hypothesis of the
`F = 0` iff), not extra axioms. Fully checked
(rest on nothing but their own numbers): the 900-sample `eps` agreements, the modulus recursion, the
monotone bracket, the rational-square grid, the `F = 0` example, the off-locus instance. `ruff
check`, `ruff format --check` pass on the program. `ruff`/`pytest`/`general_theorem --sorries` on the
whole tree are deferred to the final judge per the fleet brief. Only the two owned files were
written; no commit.
