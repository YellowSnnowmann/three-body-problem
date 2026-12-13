# c1-a3: where a uniform margin fails: O, P, and the tangency class T_d

Serves core problem c1-drift, strategy A. Program:
`c1-a3-failure-set-is-O-P-or-tangency.chem.py` (run `uv run chemlean FILE` and `--sorries`).

**Status: proved-conditional, after two corrections** (the second, by the adversarial check: a launch is any time with `R >= S1`, `R' > 0`, so a P start beyond `S1` is not vacuous; see section 1). The statement as posed is ill-posed. It is false for the
margin of ledger K (the turn margin u) and true for a margin that also keeps the gap floor strict. Both
corrected statements are shown, below, from named inputs. The omega-limit clause is true as posed.
The extra request, "T_d admits no open certificate", is **reduced** to one precise open statement (section 5).

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `LEAF_B.md` (u, turns, nodes R and M, "R and M together are bounded diameter") | read |
| `c2-m1-a1-margin-iff-bounded-apocentres.md`, sections 1, 4, 5 (turn sandwich, J-time) | read. Used as a black box, sorry `turn_sandwich_of_c2_m1_a1`. |
| `r2-g9-t3-chazy-partition.md`, sections 2 to 5 (B, O, P; unique close pair; `R'' <= -K/(2R^2)`; `R' >= 0` eventually) | read. Used as a black box, sorry `far_body_facts_of_g9`. |
| `s2-compact-tail-omega-limit.md`, sections 1, 2, 4, 5 (Prop 1, Prop 4, Theorem R) | read. Only its floor case (Prop 1) is used, and re-proved in section 3. |
| `r2-g4-ledger-K3-...md`, F2 and F4 (`R - r <= d_i, d_j <= R + r`, `R <=` diameter) | read |
| `c1-a2-...md`, `c1-a4-...md` (named in the task or present in the folder) | **not read** for this lemma. Nothing rests on them. |
| Chazy, GMPS, KAM, Arnold, Pila-Wilkie | not used. No paper is used. Textbook facts: Bolzano-Weierstrass, intermediate value theorem, extreme value theorem. |

Joins that no program checks:

1. **J-def.** The definitions of section 1 (UM, launch, turn, M1, T_d). They are my reading of the task.
2. **J-sand.** The sandwich `(275/686) B <= u R <= (345/343) B` at a far turn. Hand proof in c2-m1-a1.
3. **J-far.** The far-body facts of r2-g9, Steps 1 to 5 (read, not re-audited), and `S - a <= R <= S`.
4. **J-top.** Three textbook steps, held as sorries: compactness of `K_N`, the intermediate value theorem,
   the extreme value theorem.
5. **J-flow.** The state space is the centre-of-mass phase space away from collisions; `S`, `g` are continuous there.
6. Section 6 (tori, thinness of T_d) is a guess, marked as such. No float run is used.

`--sorries` lists five: `bolzano_weierstrass_in_a_compact_set`, `intermediate_value_theorem`,
`a_continuous_function_has_a_maximum_on_a_compact_interval` (textbook), `turn_sandwich_of_c2_m1_a1`,
`far_body_facts_of_g9` (inputs from other leaves). The run reports 17 theorems: 7 rest on sorry (the five, and two that use them), 10 rest on assumptions only (checked).

## 0. Summary

| Claim of the task | Verdict |
| --- | --- |
| No uniform margin iff O, P or T_d | **False for the turn margin u alone** (T_d has a margin, section 4). **True** for the floor-augmented margin UM (Theorem 1). For the margin with "no last leg" but no floor, the failure set is O and P only (Theorem 2). |
| The three are disjoint and T_d is in B | **True**, by definition and the B, O, P partition. |
| x in T_d iff omega(x) is compact and meets {g = d} | **True** under NOHIT(d) (Theorem 3). It uses the hit floor to get compact energy slices. |
| T_d admits no open certificate | **Reduced** to `int T_d = empty` (Proposition 5). Not shown. |

What it means for c1. A refutation of a uniform u-margin for a rational start must put that start in O or P.
T_d is not a source of failure of the ledger margin. T_d matters only for a robust certificate, which needs a strict floor.

## 1. Setting and definitions

Masses `m_i > 0`, `G > 0`, planar or spatial, centre-of-mass frame. `E < 0`. `g(t)` is the least of the three
distances, `S(t)` the largest. Hit distance `d > 0`.

* **NOHIT(d) on every prefix** means `g(t) > d` for all `t >= 0`. (This is the reading that matches the `T_d`
  of the task, where every gap is `> d`.) So `inf g >= d`.
* **B, O, P** (r2-g9, Section 2): B is `limsup S < inf`; O is `limsup S = inf` and `liminf S < inf`;
  P is `S -> inf`. Exactly one holds. This is a tautology on the function S.
* **T_d** is the set of starts in B with `g > d` always and `inf_t g(t) = d`. So `T_d` is a subset of B, and
  disjoint from O and P because those are disjoint from B.
* **Close pair.** Put `P0 = m1m2 + m1m3 + m2m3`, `a = G P0 / |E|`. When `S > 2a`, exactly one pair is within a,
  and it is constant on each maximal interval with `S > 2a` (r2-g9, Steps 1 to 3, J-far). Call such an interval
  an **excursion**. On it the Jacobi radius `R` of the far body is a continuous function, smooth since there is no
  collision. `r <= a`, `R <= S` (F4), `S <= R + a` (F2; the other distances are `<= R + r`).
* **M1** (my reading): there is one pair `{i, j}` that is the close pair on every excursion on which `R` reaches `S1`.
  So `B = G m_k (m_i + m_j)` is one number. If the pair varies among three values, c2-m1-a1 remarks that
  `B_min, B_max` replace B (not claimed there). Nothing here changes except constants.
* **S1** is a number with `S1 >= 8a` and `S1 >= L1` of r2-g9 Section 4. Then `R >= S1` gives `R >= 8 r` and the
  far-body facts `R'' <= -K/(2R^2)` (J-far).
* **Turn**: a time with `R' = 0`, `R'' <= 0`, `R >= S1`, on an excursion. **Launch**: a time with `R >= S1`, `R' > 0` on an excursion (not only the crossing `R = S1`). With the narrower reading a P orbit that starts with `R > S1` and `R' > 0` has no launch, so (b) would hold vacuously and Theorem 1 would be false for it. A time with `R >= S1`, `R' = 0` is itself a turn.
  **u** is `E_pair - E` of the close pair, as in `LEAF_B.md`.

**Margins.** For `eps > 0` let

* (a) `g(t) >= d + eps` for all `t >= 0` (the strict floor);
* (b) every launch is followed by a turn (no last outward leg: node R);
* (c) `u >= eps` at every turn (node M).

UM is "(a), (b), (c) hold for some eps > 0". UM' is "(b) and (c) for some eps".
UM' is the margin of ledger K, with node R. Without (b), a P orbit has finitely many turns, so a turn margin is
empty and says nothing. This is the first fault of the task: "uniform margin" must be defined, and the answer depends on it.

## 2. Theorem 1 and Theorem 2: the failure sets

**Theorem 1.** Under NOHIT(d), `E < 0` and M1: UM fails iff `x` is in `O`, in `P`, or in `T_d`.
**Theorem 2.** UM' fails iff `x` is in `O` or in `P`.

The assembly is the table (checked in `the_cover_and_the_failure_table`, over all classes and floor cases):

| class | (a) strict floor | (b) | (c) | UM | UM' |
| --- | --- | --- | --- | --- | --- |
| B, `inf g > d` | yes | yes | yes | **yes** | yes |
| T_d | **no** | yes | yes | no | **yes** |
| O | either | yes | **no** | no | no |
| P | either | **no** | either | no | no |

Each row is one of the following facts.

**Fact 2.1. (b) holds iff x is not in P.**

(P implies not (b).) In P, `S -> inf`, so `R >= S - a -> inf`. Let `tau` be the last time with `R <= S1` if there is one, else `tau = 0`. After it
`R > S1 >= L1` (so any time after `tau` is a launch). By r2-g9 Step 5a, `R' >= 0` on `[tau, inf)`; since `R'' < 0` there, `R'` is strictly decreasing, so
`R' > 0` on `(tau, inf)` (a zero of `R'` would be followed by `R' < 0`). At `tau` itself `R' >= 0`, and `R'(tau) = 0`
would make `tau` a local minimum with `R'' >= 0`, against `R'' < 0`. So a time just after `tau` is a launch with no later turn.

(not P implies (b).) Let `tau` be a launch. If `R'` has a first zero `t > tau`, then `R' > 0` before and `= 0` at `t`,
so `R''(t) <= 0`: a turn. If not, `R' > 0` on `(tau, inf)`, `R` increases and stays `>= S1 >= L1`. Suppose `R <= Rmax`.
Then `R'' <= -K/(2R^2) <= -kappa`, `kappa = K/(2 Rmax^2)`, so `R'(t) <= R'(tau) - kappa (t - tau)`, which is `<= 0` for
`t - tau >= R'(tau)/kappa`. Contradiction (checked: `the_far_pull_is_at_least_a_fixed_amount_while_R_is_bounded`,
`a_launch_with_no_turn_has_unbounded_radius`). So `R` is unbounded and increasing, so `R -> inf`, so `S >= R -> inf`: P.

**Fact 2.2. In B, (c) holds with eps = (275/686) B / Smax.** Here `Smax = sup S < inf`. Every turn has `R <= S <= Smax`
and `R >= S1 >= 8a >= 8r`. The sandwich gives `u Smax >= u R >= (275/686) B`
(`a_bounded_turn_radius_gives_a_margin`).

**Fact 2.3. In O, (c) fails for every eps.** Fix `eps > 0`. Let `Kc = (345/343) B / eps`. Choose `N` with
`N - a >= max(S1, Kc + 1)`. Since `limsup S = inf` and `liminf S < inf`, there is an excursion on which `S` reaches
`N`. Two cases.

* The excursion is bounded, `(alpha, beta)`. At the ends `S = 2a`, so `R <= 2a`. At a time where `S >= N`,
  `R >= N - a > 2a`. So the maximum of `R` on `[alpha, beta]` is interior (extreme value theorem, J-top), at a time
  with `R' = 0`, `R'' <= 0`, `R >= N - a >= S1`: a turn.
* The excursion is unbounded, `[t0, inf)`. Then `liminf R <= liminf S < inf`. Pick `t2` with `R(t2) > max(R(t0), liminf S + 1, S1)` (possible
  since `limsup R >= limsup S - a = inf`), then `t3 > t2` with `S(t3) < liminf S + 1`, so `R(t3) < R(t2)`. The max of
  `R` on `[t0, t3]` is interior: a turn, with `R >= R(t2) >= N - a` if `t2` is taken at a time with `S >= N`.

At that turn `R >= Kc + 1`, so `eps R > (345/343) B` (`an_o_peak_beats_every_margin`). If `u >= eps` there, the sandwich
gives `eps R <= (345/343) B` (`a_margin_at_a_turn_bounds_the_turn_radius`). So `u < eps`. This turn lies on an
excursion with the pair of M1, so the sandwich applies. (Checked: `the_peak_of_the_size_is_a_peak_of_the_turn_radius`.)

**Fact 2.4. (b) holds in O and in B** by Fact 2.1, since neither is P. **(c) may hold or fail in P**, it is not needed.

**Fact 2.5. (a) in B.** `g > d` always, so `inf g >= d`. In T_d `inf g = d`, so (a) fails for every eps. In B minus
T_d, `inf g > d`; take `eps1 = inf g - d`.

**Proof of Theorem 1.** (UM implies B, strict floor.) (b) gives not P (Fact 2.1). (c) gives not O (Fact 2.3). So B.
(a) gives `inf g >= d + eps > d`, so not T_d. (B minus T_d implies UM.) `eps = min(eps1, (275/686) B/Smax)` works by
Facts 2.1, 2.2, 2.5 (checked: `the_margin_of_the_orbit_is_the_smaller_...`). So UM fails iff in O, P, or T_d.
**Theorem 2** is the same without (a). The disjointness and `T_d` in B are in section 1. QED.

**What UM says exactly.** UM(eps) with its constants is equivalent to: the orbit has `S <= Smax` for all time and
`g >= d + eps1`, with `eps ~ min(eps1, (275/686) B / Smax)` and, conversely, `Smax <= max(2a, (345/343) B/eps + a)`.
No sum over trips and no drift estimate is used. This is the claim of strategy A: **a uniform margin is a
certificate of B with a strict floor. The question "which mechanism" has the answer "none that adds losses".**
The floor part is needed only so that the certificate is robust (section 5).

## 3. Theorem 3: omega limit of T_d

State space `X`: centre-of-mass phase space with `g > 0`. `omega(x)` is the set of limits of `x(t_n)`, `t_n -> inf`.
For `N > 0` let `K_N = {y : S(y) <= N, g(y) >= d, energy E}`.

**Lemma 3.0. `K_N` is compact.** Closed since `S`, `g` are continuous. Bounded: positions are bounded by `S`.
Kinetic energy is `T = E + U < U`, and `U = G sum m_i m_j / r_ij <= G P0 / d` since every `r_ij >= d`
(`the_hit_floor_bounds_the_potential`). So each kinetic term, hence each speed, is bounded
(`the_hit_floor_bounds_every_speed`). Heine-Borel (J-top). **This is where NOHIT(d) is used, and where a hit floor, not
only "no collision", matters.**

**Theorem 3.** Under `E < 0` and `g > d` for all `t >= 0`: `x` is in `T_d` iff `omega(x)` is compact and meets `{g = d}`.

(=>) `x` in `T_d`: bounded, `S <= Nmax`. The orbit lies in `K_{Nmax}`, so `omega(x)` is a closed subset of a compact set:
compact, non-empty. Since `inf g = d` and `g > d`, there are `t_n` with `g(t_n) -> d`. If `(t_n)` had a bounded
subsequence, it would have a limit point `t*` with `g(t*) = d`, against `g > d`. So `t_n -> inf`; by Lemma 3.0 a subsequence of
`x(t_n)` converges to some `p` in `omega(x)`, and `g(p) = d` by continuity.

(<=) Suppose `omega(x)` is compact and meets `{g = d}`, at `p`. Then `p = lim x(t_n)`, `g(t_n) -> d`, so `inf g <= d`; with
`g > d` always, `inf g = d`. It remains to show `x` is in B. Compact implies `S` is bounded on `omega(x)`, say by `M`.

* x in P: `S -> inf`, so no `x(t_n)` can converge, so `omega(x)` is empty. But it contains `p`. Contradiction.
* x in O: let `c0 = liminf S` and take `N > max(c0, M)`. For any `T` there are `t1 > T` with `S(t1) < N` and `t2 > t1` with
  `S(t2) > N`. By the intermediate value theorem there is `s` in `(t1, t2)` with `S(s) = N`. So there is `s_n -> inf` with
  `S(x(s_n)) = N`, and `x(s_n)` is in `K_N`. A subsequence converges, to a point of `omega(x)` with `S = N > M`. Contradiction.

So `x` is in B (the partition), and in `T_d`. QED.

Remarks. The O step is the point of the clause "omega compact": **an O orbit under a hit floor has an unbounded omega
set**, since it crosses every level of S infinitely often inside compact slices. Without the hit floor (only "no
collision") the slices `K_N` need not be compact and the argument fails. The task's phrase is therefore correct as posed,
but it needs NOHIT(d), not just no hit at one time.

## 4. T_d is not an obstruction to the ledger margin

Take `x` in `T_d`. By Fact 2.2 it has `u >= (275/686) B / Smax` at every far turn, and by Fact 2.1 every launch has a turn.
So UM' holds. The strict floor fails only because `inf g = d` exactly. So **an orbit of T_d gives no failure of c1**.
A claim "no uniform margin for this rational start" cannot be proved by placing the start in T_d under the ledger definition.
Under the floor-augmented margin UM it can. The task's list is correct for UM, not for UM'.

## 5. Open certificates for T_d: reduced, not shown

Let a **robust (open) certificate** be a halting search whose acceptance of `x` is decided by a finite validated
computation, as in `s2-compact-tail-omega-limit` section 5. If it accepts `x`, the validated box `U` around `x` is
accepted, with the same certificate. So the set of accepted starts is open. Soundness for `T_d` means this set lies in `T_d`.

**Proposition 5.** There is a non-trivial sound robust certificate for `T_d` iff `T_d` has non-empty interior.
(An accepted set is an open subset of `T_d`; conversely an open subset of `T_d` is the accepted set of a trivial search
that is given its box. So "no open certificate" is exactly `int T_d = empty`.)

This is the same shape as `Sigma` in P2, but I could **not** prove `int T_d = empty`. What is proved, if `U` is an open subset of `T_d`
(hand, J-top):

1. `U` lies in `F = F(S1, d)` of `s2-compact-tail-omega-limit`, so by its Theorem R, `W = int F` is open, `phi_t(W) = W` for every real `t`,
   and `A = cl W` is compact and made of whole orbits.
2. No point of `W` has `g = d`: a point with `g(p) = d` is not a local minimum of `g` on `X`. Reason: `g` is the minimum of the
   functions `r_ij`; the gradients of two different `r_ij` have different supports, so they are independent, and a single
   gradient is not zero; so some direction lowers every `r_ij` that equals `d`. (Hand.) So `g > d` on `W`, for all real time.
3. For `y` in `U`, the limit point `p` of Theorem 3 lies in `A` but not in `W`. Its whole orbit lies in `A`, so `g(phi_t p) >= d`
   for all real `t`, with `g(p) = d`: **a grazing orbit.** Every pair at distance `d` at `p` has `r' = 0` and `r'' >= 0`
   there (a pericentre of the pair at exactly `d`).

So an open subset of `T_d` forces open families of orbits whose omega sets touch a codimension-2 tangency set
`{r = d, r' = 0}` from the safe side without ever reaching it, and each such orbit accumulates on a grazing orbit. I found no
contradiction from volume preservation or recurrence: recurrent points have `omega(y)` containing `y`, which does not exclude touching `{g = d}`.
**Remaining statement (strictly smaller): `int T_d = empty` for the planar and spatial three-body flow.** It would follow from
a form of non-degeneracy: the floor function `delta(y) = inf_t g(phi_t y)` is not constant on any open set.

## 6. Orientation (guess, not proved)

If an invariant torus (KAM) has least gap exactly `d` at a point `p` of the torus, then every orbit on that torus that misses `p`
is in `T_d`: the orbit comes arbitrarily close to `p` and never reaches it. So `T_d` is probably not empty. In a region foliated by tori,
the least gap is a function of the actions, and `T_d` is a level set of it: a hypersurface, with empty interior when that function is not constant.
For a rational start the equality "least gap `= d`" is an arithmetic coincidence, as the equality at the escape threshold is in P2.
I did not check any of this. Nothing in sections 2 to 5 depends on it.

## 7. What a certificate for c1 must deliver

By Theorem 1, a proof of a uniform margin for `x` must deliver exactly: (i) a bound `Smax` on `S(t)` for all `t >= 0` (this is B,
and rules out O and P); (ii) `inf g > d` (this rules out `T_d`). A forward-invariant compact set `N` in `{S <= Smax, g >= d + eps1}` containing the
state at some time (Theorem B of `s2-compact-tail-omega-limit`) delivers both, and by Facts 2.1 to 2.3 gives the margin
`min(eps1, (275/686) B / Smax)`. Nothing else is needed for c1. **c1 is the problem of certifying B with a strict floor.** The
failure cases are O and P, which are other hard cores, and `T_d`, which is new and is a floor, not a drift, problem.

## 8. What is not shown

* `int T_d = empty` (section 5). Also whether `T_d` is non-empty for a rational start.
* The inputs `turn_sandwich_of_c2_m1_a1` and `far_body_facts_of_g9` are other leaves' results, held as sorries here.
* M1 is read as a fixed pair on all far excursions. The three-pair version needs `B_min`, `B_max`; not written out.
* A launch in the P case is any late time (Fact 2.1), so no crossing of `S1` is needed. The case table in the program encodes (b) as "not P" by hand; the real content is Fact 2.1.
* Existence of any O or P orbit that has a strict floor: not claimed, not needed.

## 9. Check

```sh
uv run chemlean three_bodies/leaves/c1-a3-failure-set-is-O-P-or-tangency.chem.py
uv run chemlean --sorries three_bodies/leaves/c1-a3-failure-set-is-O-P-or-tangency.chem.py
```

The program is "not finished": five named sorries, listed above. `general_theorem.chem.py` was not touched, so its `--sorries` list is unchanged
(not re-run).
