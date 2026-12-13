# c5-s2tail-B5: what is left of the margin core

Serves core problem c5-s2tail, strategy B (margins at turns, not at switches). Kind: reduction.
Program: `c5-s2tail-B5-what-is-left-of-the-margin-core.chem.py` (runs; 10 theorems; `--sorries` lists 4).

**Status: proved-conditional, and the claim is corrected.** (Adversarial check: the quantitative bound in Theorem 4.1(c) had dropped the NFD constant `L`. The proof gives `rho(T) <= max(Sigma, L, R(0), S)`, and no bound without `L`, since `R` could rise monotonically to a finite limit with no turn. Fixed. The program does not check the K3 arithmetic `8/9 - 32/49 = 104/441` of B2. That step is by reading of K3 only.) What holds is shown below. Two parts of
the task statement are not true as written (section 7). The margin part of S2 and M2 is
equivalent to `sup R_n < infinity`, but that is the same statement as the bounded half of the
trichotomy, so this is a re-labelling of the open core and not a smaller problem. It does take
the switch out of the interface, and it retires `per_switch_loss_c` as an input to D.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` (all) | read in full. Its sections 1 to 4 are reused. Its program was not re-run. |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` (head, sections 1 to 3) | read. Used for the open item ID. |
| `r2-g3-s2-caseII-restated-trichotomy.md` (head to section 4) | read. Used for the shape of the dichotomy and the pinch `u R ~ c`. |
| `r2-g3-s2-finite-segment-switch-budget.md` and `.chem.py` | read. Used for the retired `per_switch_loss_c`. |
| `m2-frozen-reduces-to-M1.md` (head) | read. |
| `LEAF_B.md`, `ROUND2.md` (summary, hard core list) | read. |
| Rows K1, K4 of the ledger | their ROUND2 table lines read; the leaves **not read**. Nothing rests on them. |
| Statement of B1 to B4 | **not found in any file of the tree.** See the next paragraph. |
| Outside literature | none used, none needed. |

**B1 to B4 are my reading.** The task names B1 to B4, but I found no file that defines them, and
no web search was made. I took them to be these four facts, each proved or quoted below:

* B1. At every time the smallest gap obeys `g <= P/e` (from `U >= e`).
* B2. At a far turn, for the nearest pair, `u >= 104 B/(441 R)`. This is K3 Claim A. It uses
  only the state at the turn.
* B3. No history residue: `u` at a turn is a function of the turn state, and B2 and B4 use nothing else.
* B4. At a turn, `u <= B/(R - r)`. This is K3 (F5).

If the intended B1 to B4 differ, the argument of sections 2 to 5 still stands as long as it
supplies these four facts. Say which differ and I redo section 3.

Joins that no program checks:

1. **J1. The far set.** Section 3: it is open, the nearest pair is constant on each component,
   and a bounded component starts and ends at `R = S`. By hand. Sorry
   `far_set_components`.
2. **J2. The radial equation at a turn.** `f R'' = f h^2/R^3 + Yhat . F_k` and the Jacobi
   split of the energy. K3 sections 1 and 2, by hand, read and not re-derived here. Sorry
   `jacobi_radial_equation_at_a_turn`.
3. **J3. Calculus.** An interior maximum of a `C^2` function has `R' = 0` and `R'' <= 0`.
   Under no hit the motion is analytic, so `R` for a fixed pair is smooth wherever `R > 0`.
4. **J4. The definitions** of NOHIT, NFD and "turn" in section 1. By reading of `the_end_state`
   and K3. In particular NFD here means `liminf diam < infinity`.
5. **J5. The code against the theorems.** The programs check numbers. That they are the
   quantities of section 2 is read.

Float evidence: none used.

## 1. Setting and definitions

`G = 1`. Masses `m_1, m_2, m_3 > 0`. `E = -e < 0`. **NOHIT(d):** every gap is `>= d > 0` for all `t >= 0`.
So the orbit is analytic. **NFD:** `liminf_{t -> infinity} diam(t) < infinity`, where `diam` is the
largest gap (no final departure). `P = m_1 m_2 + m_1 m_3 + m_2 m_3`. `S >= S_1 = 8 P/e`.

For a nearest pair `{i,j}` at time `t`, far body `k`, as in K3:

    M_p = m_i + m_j,  B = m_k M_p,  q = x_j - x_i,  r = |q|,  Y = x_k - c_ij,  R = |Y|,
    u = E_pair - E.

`B_min <= B <= B_max` over all three choices of `k`. Nothing below assumes the pair is fixed.

A **far time** is a time `t` where some nearest pair `{i,j}` has `R_ij(t) > S`.
A **far turn** is a far time with `R_ij' = 0` and `R_ij'' <= 0` for that fixed pair. This is
a definition about one instant. No pair history is part of it.

`R_n` is the value of `R` at the far turns, `u_n` the value of `u`.

**MG (the margin):** there is `u* > 0` with `u_n >= u*` at every far turn.
**BR (the radii):** `Sigma := sup R_n < infinity` (sup over the empty set is `S`).

## 2. The four facts

**B1.** `U >= e`, because `E = T - U = -e` with `T >= 0`. Also `U <= P/g` for the smallest gap
`g`, since each of the three terms is at most `m_a m_b/g`. So `g e <= P`, `g <= P/e`.

**B2.** At a far turn, `r = g <= P/e <= S/8 < R/8`. K3 section 3 gives
`u >= 104 B/(441 R)`. The steps are in the program as
`the_turn_margin_is_pinched_between_two_over_R_laws` (the last two lines) and
`a_bound_on_turn_radii_gives_a_common_margin`. The derivation (K3, read):

1. The potential of `k` is at least `8B/(9R)` since `d_i, d_j <= R + r <= 9R/8`.
2. At a turn `f h^2/R^3 <= B/(R - r)^2` (J2), so the outer kinetic energy is at most
   `B R/(2 (R - r)^2) <= 32 B/(49 R)`.
3. `u = potential - kinetic >= (8/9 - 32/49) B/R = 104 B/(441 R)`.

**B3.** In B2 the only inputs are the state at the turn and the constants `P, e, B_min`. There is
no gate, no switch time, no count of switches, no carried error. So there is no residue.

**B4.** `u <= potential <= B/(R - r)`, since the kinetic term is `>= 0` and `d_i, d_j >= R - r`.
With `B <= B_max` and `r <= P/e` this is `R <= P/e + B_max/u` (program:
`a_common_margin_gives_a_bound_on_turn_radii`).

**Pinch.** Putting B2 and B4 together, for every far turn, whatever pair is nearest:

    104 B_min / 441  <=  u_n R_n,       u_n (R_n - r_n) <= B_max.                (P)

## 3. The far set has no kinks (new, by hand, J1 and J3)

K3 left out a maximum of `R` that sits on a change of the nearest pair (its join 3). Beyond `S_1`
no such maximum exists. This is the point that lets pair changes in at all.

**Lemma 3.1.** At a far time the nearest pair is strict, and it stays strict and far nearby.

Proof. Let `{i,j}` be a nearest pair with `R > S`. By B1, `r = g <= P/e <= R/8`. The other two
gaps are at least `R - r >= 7R/8 > r` (program: `a_far_time_has_a_strict_nearest_pair`). Gaps
and `R` are continuous, and both inequalities are strict, so they hold on a neighbourhood. QED.

So the far set `F = {t : some nearest pair has R > S}` is open, and the nearest pair is locally
constant on `F`, hence constant on each component (an interval) of `F`. On a component write `R(t)`
for the `R` of that pair. `R` is smooth there.

**Lemma 3.2.** If a component `(a, b)` of `F` has `a > 0`, then `R(a) = S`. The same for `b < infinity`.

Proof. At `a` the pair `p` of the component is still a weakly nearest pair, with `R_p(a) >= S`,
by continuity. If `R_p(a) > S`, Lemma 3.1 applies at `a`, so `a` is in `F` and the component
would extend to the left. This contradicts `a` being an end. So `R_p(a) = S`. QED.

**Lemma 3.3 (the maximum is a turn).** Let `s_1 < s_2` lie in one component of `F` or be its
ends (with `R(0)` at `t = 0` if the component starts there). If the maximum of `R` on
`[s_1, s_2]` is larger than `max(R(s_1), R(s_2))`, it is attained at an interior time, which is a far
turn.

Proof. The maximum is at an interior time, `R > S` there so the time is far, `R` is `C^2` there,
and an interior maximum has `R' = 0`, `R'' <= 0` (J3). The nearest pair at that time is the one of the
component. QED.

## 4. The equivalence (shown, up to J1 to J3)

**Theorem 4.1.** Assume E < 0, NOHIT(d), `S >= 8P/e`. Then:

(a) `Sigma < infinity` implies `u_n >= u* := 104 B_min / (441 Sigma) > 0` at every far turn.
(b) `u_n >= u* > 0` at every far turn implies `R_n <= P/e + B_max/u*`, so `Sigma < infinity`.
(c) If also NFD holds: `Sigma < infinity` if and only if `sup_t diam(t) < infinity`.
    Quantitatively, `diam(t) <= max(S, R(0), Sigma, L) + P/e` for every `L` with `liminf rho <= L`
    (L depends on the orbit; a bound without L is not shown, see the proof).

So under NOHIT, MG, BR and "bounded diameter" are the same statement (under NFD), and no switch,
no gate, no pair label appears in any of them.

Proof. (a) is B2 with `R_n <= Sigma` and `B >= B_min`. (b) is B4. (c), the nonobvious part:

For any time `t` and any nearest pair at `t`, `R <= diam <= R + g` with `g <= P/e`. The first is
K3 (F4). The second is the triangle inequality `d_i, d_j <= R + r` (program:
`the_nearest_pair_radius_and_the_diameter_differ_by_at_most_the_gap`).
So `diam` is bounded exactly when `rho(t) := R` of a nearest pair at `t` is bounded.

"Only if": the diameter bounds every `R_n`.

"If": suppose `Sigma < infinity` and `sup rho = infinity`. NFD gives a finite `L`, which we may
take `>= S`, and times `s -> infinity` with `rho(s) <= L`. Pick `T` with
`rho(T) > max(Sigma, L, R(0))`. The time `T` is far, in a component `C` of `F`. Let `s_1` be the left
end of `C` (then `R(s_1) = S` by Lemma 3.2, or `s_1 = 0` and `R(s_1) = R(0)`). Choose `s_2 > T`:

* If `C` has a right end, let `s_2` be it. Then `R(s_2) = S` (Lemma 3.2).
* If `C` is unbounded, it contains every time after `T`, so it contains a time `s_2 > T` with
  `rho(s_2) <= L`, and there `R(s_2) = rho(s_2) <= L`.

In both cases both ends have `R <= max(L, R(0))`, which is below `R(T)`. So the maximum of `R`
on `[s_1, s_2]` is larger than both ends, and by Lemma 3.3 it is a far turn with
`R_n >= R(T) > Sigma`. This contradicts the definition of `Sigma`. (Program:
`an_interior_maximum_exists_above_the_turn_bound` checks the order facts.) QED.

(The proof does not need `F` to have finitely many components.)

## 5. Kind O, with pair changes allowed

**Corollary 5.1.** Assume E < 0, NOHIT(d), NFD, and `Sigma = infinity`. Then there are infinitely
many far turns with `R_n -> infinity` along them, and along them

    104 B_min / 441  <=  u_n R_n  and  limsup u_n R_n <= B_max.

So `u_n` is of order `1/R_n`, from both sides, with constants that do not depend on the pair or on
how often it changed. This is the all-pairs form of the pinch that the Case II leaf proves for
one frozen pair (there `u_n R_n -> c`, in section 8 of that leaf, which I did not re-prove).

Proof. By Theorem 4.1(c), the diameter is unbounded, so by its proof there is a far turn above every
bound. They are at distinct times. Then (P) gives the lower bound, and the upper bound follows from
`u_n (R_n - r_n) <= B_max` with `r_n <= P/e` and `R_n -> infinity`. QED.

The corollary says that kind O cannot be excluded by a margin argument. Because `u_n R_n` stays
between two constants, no inequality on `u` alone distinguishes `Sigma < infinity` from `Sigma =
infinity`. This is the same obstruction the Case II leaf finds for one pair.

## 6. The reduction, in the style of the ledger

| Item | Before | After B5 |
| --- | --- | --- |
| Margin that D needs | `u` at a switch in the compact phase, as a function of the switch state | `u` at far turns. Equal to `104 B/(441 R_n)` up to a factor, from the turn state alone (B2, B3). |
| The 183 ungated levels, `u_Q < 0` | An obstruction: no state function of the switch state is a margin | Not an obstruction. D does not use `u` at a switch. The levels are untouched. |
| `per_switch_loss_c` (g3 finite-segment budget) | A named `sorry`, needed to carry the margin over `N` switches | **Retired as an input to D.** The budget leaf is unchanged and its counting bound `N <= 1 + 2V tau/((h-1)d)` stays true. Its sorry is simply not on the path of this margin. |
| Hypothesis (Sw) of the trichotomy leaf | Present | Dropped from the S2 interface. |
| Margin part of S2 and M2 | Open, three pieces | Equivalent to BR, by Theorem 4.1. |
| K1 (loss per trip is constant, the sum diverges) | The reason carry fails | Not used by the margin, and not contradicted. K1 says a margin cannot be carried trip to trip from a launch margin. B5 does not carry. It reads the margin off `Sigma`. |
| K4 (finite pair changes or summable loss) | Needed for the margin | Not needed for the margin. Still relevant for any consumer that wants the pair at launches (ID). |
| K3 | A margin and a diameter bound are equivalent, up to M2 kinks | Used in full. Section 3 here removes the kink case beyond `S_1`. |

**The margin core is one dichotomy:** `Sigma < infinity` (kind B, and then `u* = 104 B_min/(441 Sigma)`)
or `Sigma = infinity` (kind O, with the pinch of Corollary 5.1), for orbits with pair changes too.

**What is left of S2, as named statements:**

1. **NB(d, S_1).** `forall t >= 0`, every gap `>= d`. A `Pi_1` statement: a failure is a finite
   witness. In particular on an infinite compact tail. Named `sorry` `NB_the_floor_on_the_compact_tail`.
   Open. Nothing here reduces it.
2. **BR itself**, as the case hypothesis of kind B. It is not an extra premise. It is the
   statement "the orbit is kind B", and so, in Case II, it is `Q_II`.
3. **ID.** The nearest pair at the next outward crossing of `R = S`. This is not a margin
   statement and B5 does not touch it (section 7). Named `sorry` `ID_pair_identity_at_the_next_launch`.

## 7. Where the task statement is wrong or too strong

**(i) "Exactly `sup R_n < infinity`" is true, and it is not a gain in strength.** The equivalence
`MG <=> BR <=> bounded diameter` (Theorem 4.1) is K3 with the kink case closed. So the margin cannot
be used to prove boundedness: to know `u*` one must already know `Sigma`. Any proof of kind B must
supply `Sigma` (or a bound on it) from elsewhere, such as an invariant set. B5 removes the idea that a
margin is a separate hypothesis. It does not make kind B easier. The honest summary: the margin core
is not smaller. It has fewer pieces, and the remaining piece is the bounded half of the trichotomy.

**(ii) "The only part of S2 not covered by the O and M1 nodes is NB(d, S_1)" is not shown, and I
think it is not true as stated.** Two things are not covered:

* **ID, the pair at the next launch.** M1 is defined by "the same inner pair on consecutive
  trips". Which of M1 and M2 a trip belongs to is decided by the pair at the next launch, and that
  is the conclusion of S2 (L4). B5 removes the margin from this, not the identity. With pair changes
  the trip map of M1 is not the same map, and nothing here controls it.
* **What the S1 leaves consume.** The drift lemma DR and the uniform `S*` of the g1 leaves use a
  margin at a launch (a re-entry margin `3 j*/4`). Whether they can be fed by `u*` at turns instead
  of a carried launch margin is not checked. I did not read those leaves in this run. This
  is a named join, not a result. If they can, S1 closes the floor in the kind B case given BR. If they cannot, the
  carry is still needed and B5 does not remove K1.

So the correct statement is: **the margin part of S2 and M2 is exactly BR for the given start.
What is left of S2 beyond the O and M1 nodes is NB(d, S_1) and ID, and whether S1 needs a launch
margin that B5 does not supply.**

**(iii) NFD.** Theorem 4.1(c) needs NFD. A final departure of `k` (kind P) has `Sigma` finite
or not, but then the diameter is unbounded for another reason. Under P, `u` at far turns is
not the issue. This matches K3, which also needs RETURN.

**(iv) Components that run to infinity.** An infinite far component with `R` bounded and no turn
is covered by the proof of 4.1(c) (there `R` is bounded on it, or the maximum argument gives a turn).
Whether such a component can exist is M0, and nothing is claimed here.

## 8. Sorries, and what stays unshown

`--sorries` on the program lists:

* `jacobi_radial_equation_at_a_turn` (J2, hand, from K3).
* `far_set_components` (J1, hand, section 3).
* `NB(d,S1)` (open, section 6).
* `ID` (open, L4).

The first two are proved by hand in K3 section 2 and in section 3 above. They are sorries only
because no program checks them. The last two are open problems. `per_switch_loss_c` is not in this
program's `--sorries` list, because nothing here depends on it.

Commands:

    uv run chemlean three_bodies/leaves/c5-s2tail-B5-what-is-left-of-the-margin-core.chem.py
    uv run chemlean --sorries three_bodies/leaves/c5-s2tail-B5-what-is-left-of-the-margin-core.chem.py

Result: 10 theorems, 4 resting on a sorry, 6 on assumptions. No test suite and no ruff were run, by instruction.

## 9. Summary

* **Proved (conditional on J1 to J5):** far turns beyond `S_1` have no kinks, the pair is strict
  and locally constant (Lemma 3.1 and 3.2); `MG <=> BR <=> bounded diameter` under NOHIT and
  NFD with pair changes allowed (Theorem 4.1); in kind O, `u_n R_n` is pinched between two
  constants (Corollary 5.1).
* **Retired:** `per_switch_loss_c` and (Sw), as inputs to the margin that D needs.
* **Not retired, and the task claim corrected:** ID, NB(d, S_1), and the question whether S1 can be
  fed by the turn margin. The margin core is one dichotomy but it is not a smaller problem.
