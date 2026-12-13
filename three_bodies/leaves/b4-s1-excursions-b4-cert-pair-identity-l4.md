# b4-s1-excursions-b4-cert-pair-identity-l4: the re-entry box, the routing, and the finite handoff of the next-launch pair

Group `s1-excursions`, residual **s1-excursions-r32** of `B-NONH-AUDIT.md` section 3 ("L4 pair
identity"). Strategy C (finite-order certificates and the excursion boundary handoff). Kind:
**new math plus resolution**. Program:
[b4-s1-excursions-b4-cert-pair-identity-l4.chem.py](b4-s1-excursions-b4-cert-pair-identity-l4.chem.py)
(`uv run chemlean`: 8 assertions, 41 theorems; resting 3 on `sorry`, 35 on assumptions; `--sorries`
lists exactly one, the return enclosure; `ruff` clean).

This file supersedes the previous version of this leaf and the interface half of
[`b4-s1-excursions-l4-pair-interface.md`](b4-s1-excursions-l4-pair-interface.md) and of
[`r2-g4-ledger-L4-reentry-pair-identity-handoff.md`](r2-g4-ledger-L4-reentry-pair-identity-handoff.md).
Old leaves are not edited.

## Status

**Proved-conditional. `strict_closed = false`.** The previous version proved the re-entry box and the
three-way routing, then held the pair identity at the next outward crossing as the free `sorry`
`next_launch_pair_is_the_s2_conclusion` -- treating it as closed off to any finite procedure. Its
claim that *no estimate at the inbound crossing* gives the pair is **true** and is kept (section 6).
But the pair at the next outward crossing *is* decided, in finitely many exact operations, by routing
the **return enclosure** (the box at that crossing), so the object is not an irreducible `sorry`: it
is `L1 ∘ route`, and the sole external condition is `validated_return_enclosure_L1`, a finite,
per-input computation (node S2's validated integration). Three things are new:

1. **The resolution.** The three interval tests are instant-free, so they are the soundness of the
   routing at the re-entry *and* at the return enclosure. Hence the next-launch pair is
   `decide/route on the return enclosure` (section 5). The old `sorry` becomes a theorem resting on
   the return enclosure. This agrees with the independent S2-side derivation
   [`b4-s2-tail-next-launch-id.md`](b4-s2-tail-next-launch-id.md) (read in full).
2. **The inbound obstruction, located exactly.** The inbound routing is a function of the inbound
   position box alone, and it is the next-launch answer *iff* the compact phase does not change the
   inner pair. So the set on which the inbound box fails is exactly the pair-change set -- node M2,
   no new obligation (section 6).
3. **The isosceles no-relaunch theorem (new).** In the isosceles plane the far radius `R` is
   strictly concave with **no** centrifugal term, so an isosceles start whose first crossing is an
   outward launch has **no next outward crossing** while the far label is held (section 7). The
   `S = 15` start's role is a tie at **re-entry**, not a next launch. This corrects the implicit
   picture, in the previous version, that the `S = 15` start is a clean re-entry-to-next-launch
   example.

The box test, the three-way routing, the channel split, and the `S = 15` tie arithmetic are kept
from the previous version and re-derived here. No node is closed.

## Joins by reading, and sources

Joins no program checks (the `.chem.py` lists the same ones):

* **J1 Vectors are components.** Each scalar theorem is about one component or one squared gap; the
  identification with the Jacobi gaps and vectors is read, as in `s1-far-gaps-and-pair-identity`.
* **J2 The s2 change map.** `s2-jacobi-change-map`: `A = [[a,1],[b,-c]]`, `det A = -1`,
  `A^T W' A = W`; it relabels the pair, carrying energy, angular momentum and masses. The program
  checks the determinant and the `(1,2)` metric identity.
* **J3 The S1 admission test.** `s1-compact-launch-set-interval-validation` section 2: an admitted
  launch keeps every gap `>= d_adm` for the whole excursion. Used, not re-checked.
* **J4 Re-entry is an inward crossing.** `b4-s1-excursions-reentry-ck-shear` / `b4-cert-launch-
  reentry-map-ck`, Lemma T: at re-entry `R = S` and `R' <= -rho < 0`, transverse. Used.
* **J5 Code against theorems.** `decide` and `route` compute exactly the intervals whose containment
  the theorems prove; read against the cases.
* **J6 m0-dichotomy.** `m0-dichotomy-last-trip`: past the section `R'' < 0`, so a trip is concave
  and is bounded above (a return) or not (an escape); the trichotomy
  `LAUNCH / COMPACT TAIL / ESCAPE` is m0's case split, read in as the channel skeleton.
* **J7 The escape channel.** `for_ever_escapes` (read): the positive-speed escape test is
  `K = n v^2 / 2 - E > 0`, `n = m3 (m1+m2)/M`; the tree's F2/F3 (`what_is_left`) certify a leaver
  from the energy sign. Read, not re-proved.
* **J8 L1's tidings.** The return enclosure `B1` lies at the **next** outward crossing and contains
  the true next-launch state `z1` (L1's own word, `r2-g4-ledger-L3` section 1: `X(t1) in B1` on `S`
  going out, and no outward crossing in `(t0, t1)`). Read, not re-checked.
* **J9 The isosceles far radius.** In the isosceles plane `Y = (0, R)` along the symmetry axis and
  `Y' = (0, R')` (mirrored x-velocities); the far-radius equation is `R'' = -(2m+mu) R / rho^3`, so
  `R'' < 0` and `R'` strictly decreases. Read from the two isosceles equations
  (`r2-g4-ledger-L4` section 5), not re-derived.
* **J10 The pair-change set is node M2.** A change of the nearest binary between a re-entry and the
  next launch is exactly an event of node M2 (`r2-g4-ledger-K4`, `b4-m2-transfers-*`). Read.
* **J11 The isosceles plane is invariant.** The Newton field is tangent to the mirror plane
  (`the_mirror_field_is_tangent_to_the_isosceles_plane`); that tangency plus uniqueness of ODE
  solutions keeps the orbit in the plane, so `r_ca = r_cb` at all times and the far-radius equation
  of J9 holds. Read (uniqueness), not re-proved.

Sources:

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `B-NONH-AUDIT.md` sections 3, 4 | read |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | read in full (routing, tie, the S=15 start, quantifiers) |
| `b4-s1-excursions-l4-pair-interface.md` | read in full (the box test, the routing, the S2 interface) |
| `b4-s2-tail-next-launch-id.md` | read in full (the resolution `L1 ∘ route`; the exit tie; the M1 interface) |
| `b4-s1-excursions-b4-cert-launch-reentry-map-ck.md` | read in full (same pair, transversality, spin slack) |
| `b4-s1-excursions-reentry-ck-shear.md` | read (sections 1, 2, 9) |
| `s1-compact-launch-set-interval-validation.md`, `s2-jacobi-change-map.md`, `s1-far-gaps-and-pair-identity.md` | read |
| `m0-dichotomy-last-trip.md`, `CORE-c5-s2tail.md`, `b4-s2-tail-exit-section-hjump.md` (sections 1, 3) | read |
| `r2-g4-ledger-L1-validated-return-enclosure.md` (header, joins), `r2-g4-ledger-L3-p1-launch-finite-chain.md` (section 1) | read |
| notes 105, 107, 108, 87, 89; `for_ever_escapes.chem.py`, `fact_what_is_left.chem.py` | **read at statement level only.** Nothing here rests on them beyond the named joins J3, J6, J7 |
| outside papers | none. No web search |

The float run of section 7 is **evidence only**, not a proof; every step rests on the exact algebra.

## 1. What the lemma says, and why it splits

The lemma, read literally, asks for one thing from a re-entry box `B`: the nearest pair at the
**next outward crossing**. Two instants are in play, and the lemma conflates them:

* the **crossing `C`** the box describes -- an inward re-entry `R = S`, `R' < 0`;
* the **next outward crossing** of `R = S` -- the next *launch* -- which lies after the whole compact
  phase between `C` and it.

`r2-g4-ledger-L4` section 1 (read) shows these differ in general. So the lemma splits into (1) a
finite claim about `C`, decided by the box, and (2) a claim about the next launch. The previous
version proved (1) completely, then held (2) as an irreducible `sorry`. **This version proves (2):
it is a finite decision, given the return enclosure** (section 5), and isolates the genuinely open
object as the return enclosure `L1`, a finite per-input computation rather than a `Pi_1` statement.

## 2. The re-entry box (proved, joins J1, J5)

`B` is a box of rational intervals for the three positions. For a pair `p`, each coordinate
difference lies in `[lo, hi]` with `lo =` (lower end of `a`) `-` (upper end of `b`)
(`difference_interval_holds`). Its square lies in `[lo^2, hi^2]` if `lo >= 0`, in `[hi^2, lo^2]` if
`hi <= 0`, in `[0, max(lo^2,hi^2)]` otherwise (`square_interval_*`, all three proved). Sum over the
coordinates (`sum_interval_holds`). The result is a pair of rationals `L_p <= r_p^2 <= U_p`, no
square root taken.

**Test.** For each pair put `mu_p = min over the other pairs o of L_o, minus U_p`. If `mu_p > 0`,
output `p` with margin `mu_p`; otherwise "undecided". At most one passes.

* **Sound** (`certificate_is_sound`): if the true state is in `B` and `p` is out, then
  `r_p^2 + mu_p <= r_o^2` for both `o`, so `r_p < r_o` (`squares_order_gives_gap_order`).
* **Complete for a strict minimum** (`a_strict_minimum_is_certified_when_the_enclosure_is_thin`):
  with `delta = min_o (r_o^2 - r_p^2) > 0` and every interval of width `w` with `2w < delta`, `p` is
  certified. The width is linear in the box (`square_interval_width_is_linear_in_the_box`).
* **A tie is never certified** (`a_tie_is_never_certified`): if the two smallest true gaps are
  equal, every box gives "undecided". No sound test does better, since the two answers differ.

## 3. The three-way routing (proved, join J5)

`route(B, L)` decides whether the **launch pair `L`** is still nearest. It outputs:

* **M1** with margin `m`, if `L` is certified strictly nearest: `U_L + m <= L_o` for both `o`
  (`M1_certifies_the_launch_pair_strictly_nearest`).
* **M2** with candidates, if some other pair `o` has `U_o < L_L`
  (`M2_certifies_the_launch_pair_not_nearest`); the candidates are the pairs `p` with
  `L_p <= min U`, and the true minimiser is among them.
* **undecided**, otherwise.

**Exhaustive, exclusive, tie-aware.** `M1_and_M2_are_mutually_exclusive`;
`the_routing_outcomes_partition_every_box`;
`the_routing_is_a_three_way_split_of_the_true_orderings` (over the nine sign patterns of
`s1 = sign(r_L^2 - r_{o1}^2)`, `s2 = sign(r_L^2 - r_{o2}^2)`, exactly one outcome matches --
including exact ties `s = 0`). A tie of the two smallest gaps not involving `L` is routed to M2 with
both tied candidates; `route_is_undecided_at_a_launch_pair_tie` proves that a tie **involving** `L`
is the only case where `route` fails for every box.

Runnable examples in the program: the `S = 15` launch of `ab` routes M1; the tie
`(0,0),(1,0),(0,1)` routes M2 with `["ab","ac"]`; the same state with launch pair `ab` is undecided
for every width.

## 4. The channels LAUNCH / COMPACT TAIL / ESCAPE (proved skeleton; J6, J7)

`the_three_channels_partition_the_future` proves the skeleton: over the two booleans (returns
infinite?, an unbounded trip?), the three labels are exhaustive and exclusive. The dynamical content
is m0-dichotomy (J6). A certified **M1** crossing is the LAUNCH channel
(`a_certified_launch_is_the_launch_channel`); a certified **M2** crossing is a pair change into the
compact chapter (`a_certified_pair_change_is_the_compact_chapter`). The ESCAPE channel is read off a
conserved scalar, not the box (`the_escape_test_is_exact_and_rational`,
`the_escape_channel_is_read_off_a_conserved_scalar`): the verdict `n v^2 / 2 - E > 0` is a function
of `(n, v, E)` alone.

## 5. The resolution: the next-launch pair is `decide/route` on the return enclosure

**Instant-free tests.** The three interval tests read only the box (the interval ends); no instant
appears in them (`the_routing_tests_are_instant_free`). So the soundness proved at the re-entry
(`certificate_is_sound`, `M1_certifies_...`, `M2_certifies_...`) is the soundness at **any** box that
contains the true state -- in particular at the return enclosure `B1`.

> **Theorem (new; `routing_the_return_enclosure_decides_the_next_launch_pair`).** Given a return
> enclosure `B1` that contains the true next-launch state `z1` (its existence is
> `validated_return_enclosure_L1` below), `decide(B1)` / `route(B1, L)` is sound for **every**
> `B1`, complete for a strict minimum for a thin enough `B1`, and a tie is never certified. So the
> pair identity at the next outward crossing is a **finite** decision: the routing of the return
> enclosure, undecided exactly at the exit tie `{r_L^2(z1) = min_{o != L} r_o^2(z1)}`.

**The two instants carry opposite signs of `R'`** (`the_two_instants_have_opposite_radius_rates`):
re-entry is `R' <= -rho < 0`; the next outward crossing has `R' >= 0`. So the re-entry box alone and
the return enclosure are at different instants, and the map between them is not the identity.

**The sole external condition (the one `sorry`; `validated_return_enclosure_L1`).** A validated tube
of the true flow from the launch box `B0` to a box `B1` at the next outward crossing `t1` of `R = S`,
with no outward crossing in `(t0, t1)` (join J8; `r2-g4-ledger-L3` section 1). `B1` contains
`z1 = X(t1)`. This is node S2's validated integration (`r2-g4-ledger-L1`); its completeness for every
input is a textbook result (Moore / Lohner / Makino-Berz), not derived here, and it can be made
arbitrarily thin. It is a finite, per-input computation, **not** an all-time `Pi_1` statement.

**The old `sorry` is now a theorem.** `next_launch_pair_is_the_s2_conclusion` is proved, resting on
`validated_return_enclosure_L1`. Its clauses are: (i) the pair nearest at the next crossing = the
routing verdict; (ii) the state in that pair's Jacobi variables = the s2 change-map image
(`the_relabelling_preserves_the_admission_scalars`, J2); (iii) the launch satisfies the S1 admission
rows, read at the new pair (J3). The previous version called this an irreducible obligation; it is
`L1 ∘ route`, finite, and this is the correction.

## 6. The inbound obstruction, located exactly (proof: section 2; interface: J10)

The routing reads only the inbound box's interval ends, so its verdict is a function of the inbound
**position** box alone (`the_routing_verdict_is_a_function_of_the_intervals`), and at a tie it is
"undecided" for every box (`the_routing_is_undecided_for_every_box_at_the_tie`). The pair at the
next outward crossing is a function of the state advanced through the compact phase, and differs
from the inbound pair **exactly when the compact phase changes the inner pair**
(`the_inbound_box_cannot_give_the_next_launch_pair`). So:

> the set of re-entries on which the inbound box's routing is **not** the next-launch answer is
> exactly the pair-change set -- node M2 (J10). The obstruction to reading the next-launch pair from
> the inbound crossing is not a new or larger obligation; it is M2.

**No uniform width, and the tie is real.** The deciding width is the true slack
(`launch_pair_not_nearest_is_certified_when_the_enclosure_is_thin`), so no uniform `w_0` decides near
the tie; the exit tie is a codimension-1 condition, not a symmetry identity.

## 7. The isosceles far radius is concave: an isosceles start never relaunches (new)

Equal inner masses `m`, far mass `mu`, in the isosceles plane `a = (-x, y_a)`, `b = (x, y_a)`,
`c = (0, y_c)`. The far Jacobi vector is `Y = (0, R)` along the symmetry axis and `Y' = (0, R')`
(mirrored x-velocities), so `Y x Y' = 0` (`the_isosceles_far_body_spin_vanishes`): the far body's
angular momentum about the pair centre vanishes and the far-radius equation has **no** centrifugal
term. The far-radius equation is `R'' = -(2m+mu) R / rho^3` with `rho > 0`, `R > 0`, hence
`R'' < 0` (`the_isosceles_far_radius_pull_is_negative`): `R` is strictly concave.

> **Theorem (new; `the_isosceles_start_has_no_next_launch_while_the_label_holds`).** An isosceles
> start whose first crossing is an outward launch (`R' > 0`) has, at its inward re-entry,
> `R' <= -rho < 0` (J4), and `R'` strictly decreases (J9), so `R' < 0` for every later time
> (`a_strictly_concave_far_radius_never_crosses_outward_again`). Hence there is **no** next outward
> crossing while the far label is held.

Consequences:

* For isosceles starts the lemma's "next outward crossing" is **vacuous**; the deferral to S2 is moot
  and the fate is the compact tail, a collision, or a label change (node M2).
* On the isosceles plane the only possible strict nearest pair is `{a,b}`, and the two equal gaps
  `r_ca = r_cb` are the two smallest iff `3 r^2 >= 4 R^2` (`the_isosceles_tie_criterion`). So the
  pair identity at **every** crossing of such an orbit is one exact scalar,
  `the_isosceles_pair_identity_is_one_exact_scalar`. The isosceles case needs no return enclosure.

**The `S = 15` start.** Masses `1,1,1`, `G = 1`, plane `z = 0`, `S = 15`; the start of
`r2-g4-ledger-L4` section 6: `a = (-8,0)`, `b = (8,0)`, `c = (0,15)`, `a' = (-2/5,-1/150)`,
`b' = (2/5,-1/150)`, `c' = (0,1/75)` (`the_start_is_an_outward_launch_of_ab_with_negative_energy`:
`r_ab^2 = 256 < 289`, `R = 15 = S`, `R' = 1/50 > 0`, `E = -10207/510000 < 0`). At its re-entry
`r_ab > 19` and `3 r_ab^2 > 900 = 4 S^2`, so the two equal gaps are the two smallest
(`at_the_re_entry_the_tie_is_below_the_third_gap`); `decide` is undecided for every box and `route`
is M2 with the two tied candidates. **By section 7 the `S = 15` start has no next launch while the
label holds**: its role is a tie at **re-entry**, not a re-entry-to-next-launch example. (A float run
of the 2-DOF isosceles system -- evidence only -- shows the single outward crossing at `t = 0`, the
inward crossing near `t = 4.6` with `r_ab = 19.57`, and no second outward crossing. Every claim above
rests on the exact algebra, not the run.)

## 8. What is not shown

1. **The return enclosure** (`validated_return_enclosure_L1`, the one `sorry`): a validated tube from
   the launch box to the box at the next outward crossing. Node S2's validated integration; textbook
   completeness, not derived. This is the sole external condition; the old separate `sorry` for the
   next-launch pair is gone.
2. **Hand joins J1 to J10** (top).
3. **A launch-pair tie on a rational start.** Whether a rational start can re-enter with `r_L` equal
   to the smallest other gap is not shown and not refuted. It is the only case where `route` fails
   for every box. The two-smallest tie **is** realised by the `S = 15` start.
4. **The exit tie at the next launch.** Decided by no width; both tied candidates go to the M2 gate
   (`m2-gate-exact-decision`, not re-checked), which reads only the first integrals.
5. **A uniform `w_0`** outside regimes like Theorem A. None exists near the tie set.

No node is closed. Under the strict rule (no `sorry`, no read-only join, no open reduction, every
leaf second-checked) this leaf is **not** closure; it is a resolution of the previous reduction, with
one named condition (`L1`) left to node S2.

## 9. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-cert-pair-identity-l4.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-cert-pair-identity-l4.chem.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-b4-cert-pair-identity-l4.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-b4-cert-pair-identity-l4.chem.py
```

Results:

* `chemlean`: `not finished (8 assertions, 41 theorems; resting 3 on sorry, 35 on assumptions)`,
  exit 0, no false theorem or assertion. The 8 assertions are the runnable `decide`/`route` examples.
* `--sorries`: lists exactly one, `validated_return_enclosure_L1` (section 5), waited on by
  `next_launch_pair_is_the_s2_conclusion` and `whole_leaf`.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.
* `--sorries` on `general_theorem.chem.py` was **not** run: no file there changed, and the full suite
  belongs to the final judge. No float run is used as proof. No other file was edited. Nothing was
  committed.
