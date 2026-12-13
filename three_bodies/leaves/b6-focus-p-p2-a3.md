# b6-focus-p-p2-a3. P2 child, attempt 3: equality at the actual crossing, and the exact blocker

Serves child **p2** of the parent **P** ("recognize final zero-speed escape: certified last
outward leg, exact critical-speed equality or another zero-speed-departure proof, and full tail
clearance"). The child is: *at the actual crossing state, prove `Delta = v - v* = 0`, or prove
zero-speed departure another way.* Inventory residual: the P2 equality core (`x-integration-r64`
to `r66`, `a-admission-r34`), here at the exact child.

**Status: stuck, with a precise blocker.** The child is **not proved** and is **not refuted**.
This attempt does four things and claims nothing more.

1. It fixes what "at the actual crossing state" means: for a rational start the crossing state is
   a **computable real** point, not a rational one, so the child is the **global** (k-th crossing)
   form, not the rational-section form `D_sec`.
2. It proves the two clauses of the child are **one statement** under the node's hypotheses:
   zero-speed departure and `Delta = 0` at the last admissible crossing imply each other (P1(a),
   P1(b')). So "prove departure another way" cannot avoid the equality; it is the same fact.
3. It proves the exact equivalence: the child at the actual crossing is decidable **iff** a
   computable separation `phi` of `Delta` exists, and the remaining inputs are exactly
   computability of `Delta`, the separation, the rational-point/decider alternative, and Post's
   join. The threshold and search arithmetic is checked in chemlean.
4. It proves that no open predicate, no narrow bracket, no finite ladder, no uniform `S`-only
   separation, and no algebraic invariant can supply those inputs. The new piece is an exact
   **bracket obstruction**: any total rule that reads only a rational bracket around `0` is
   unsound at one of two values the bracket allows, at every radius. So a finite enclosure cannot
   certify equality, and this is a theorem, not a slogan.

Program: [the checks](b6-focus-p-p2-a3.chem.py) (21 theorems; 5 named sorries, 12 on
assumptions). `strict_closed = false`.

## Joins by reading (no program checks these)

- **J1. H16.** For `S >= S0` and inner data in the compact family `K`, the critical speed
  `v*(d;S)` exists, is unique and continuous, the signed `Delta = v - v*` is negative exactly on
  turns and positive exactly on fast escapes, and `v*` is Lipschitz in `d`. Read only as
  `p2-equality-is-stable-manifold.md` states it (**read in full**); note 16 itself is **not
  read** by me. A hand proof whose header asks for review.
- **J2. P1(a) and P1(b').** A crossing with `Delta = 0` (an admissible outward crossing with
  `R' = v*`) has for its tail the critical shot, `R -> infinity`, `R' -> 0`, no later inward
  crossing (P1(a), no extra hypothesis). Conversely, `R -> infinity`, NOPOS and hypothesis A (the
  last outward crossing is admissible) give `R' -> 0` and `Delta = 0` at that crossing (P1(b')).
  From [p1-zero-speed-iff-gap-zero](p1-zero-speed-iff-gap-zero.md), **read in full**.
- **J3. The global reduction and the crossing reading.** The set of escaping rational starts is
  `Z_Q = Sigma union P^-1(Sigma) union ...`; a rational start is in `Z_Q` exactly when some
  outward crossing state lies on `Sigma`, and then that crossing is the last one; each pull-back
  is a `C^1` graph on GL. From
  [b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md), **read in
  full**.
- **J4. Theorem S / L1.** `Z` decidable iff a computable separation `phi > 0` exists, with the
  threshold test `|A| < phi/2` and the search `phi = |A_n| - 2^-n`; `Delta` must be a computable
  real, not only two semidecisions. From
  [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md), **read in full**;
  re-derived here at the child and its arithmetic checked.
- **J5. Post's theorem.** A set and its complement both c.e. is decidable. Textbook; **not
  formalised**.
- **J6. Computability at the actual crossing.** `x_k` is computable on the promise `D_glob`
  (a7); `v*` is computable at rational data (H16(a,c)) and Lipschitz in `d` (H16(f)), so `v*`
  extends to computable reals; hence `Delta_k` is computable. This is J6 of `c3-p2-s2-l1` and
  section 7 of `b4-a-admission-global-p2-separation` (**read in full**).
- **J7. N1, N3, N4.** No enclosure rule certifies equality; equality is `Pi^0_1`-complete on
  computable inputs and per-instance `Pi^0_1` on rational inputs. From
  [p2-no-algebraic-certificate](p2-no-algebraic-certificate.md), **read in full**.
- **J8. Ladder exponents and the descent.** The even rung gains `S^(1/2)`, the odd rung gains
  none; `D = 0` reduces the rung to one monomial `d_{N*} S^(-N*/2)`. From
  [c3-p2-s1-l3](c3-p2-s1-l3-liouville-gap-ladder.md), **read in full**.
- **J9. FR1 and Ds.** `|Phi - d_4 S^-2| <= C_5 S^-3`, the linear threshold, and the degeneration
  of any `S`-only separation as `d_4 -> 0`. From
  [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md) and
  [b4-x-integration-p-node](b4-x-integration-p-node.md), **read in full**.
- **J10. Proposition E.** A sound verifier halts on `Z` iff `Z` contains a rational point; a
  robust sound verifier accepts no `P` start. Read through
  [b4-a-admission-p2-separation-certificate](b4-a-admission-p2-separation-certificate.md)
  (**read in full**); `c3-p2-s2-l6` itself is **not read** by me.

## Sources, and whether read

| Source | Status |
| --- | --- |
| `b4-x-integration-p-node`, `b4-x-integration-fix-poq-assembly`, `b4-a-admission-p2-separation-certificate`, `b4-a-admission-p3-limit-clearance-total` | **read in full** (the four named task files) |
| `CORE-c3-p2`, `c3-p2-s2-l1`, `p1-zero-speed-iff-gap-zero`, `b4-x-integration-p2-equality`, `c3-p2-s1-l3`, `p2-equality-is-stable-manifold`, `p2-no-algebraic-certificate`, `b4-a-admission-global-p2-separation` | **read in full** |
| `chemlean` `docs/specs/language.md`, `cases.md` | **read** |
| note 16, notes 15, 101, 108, 132, 182 | **not read**; H16 used only as the cited leaves state it |
| GMPS, BFM, Pila-Wilkie, van der Hoeven, McGehee, Herman, Chazy | **quoted, not read**; nothing here rests on them |

No float run is used. Every check in the program is exact.

## 1. The child, made precise

Fix positive rational masses, `G = 1`, `E < 0`, NOHIT with floor `d`, and NOPOS (no
positive-speed escape: `R'` does not tend to a limit `c > 0`). These are the standing hypotheses
of the residual `Q` at node P. Fix the far body `k`, the inner pair `p`, `R = R_k`, `v = R'`.
Let `S0` be the note-16 section and `K` the compact inner family. A crossing of `R = S >= S0` is
**admissible** when the inner state is in `K` and `r_p <= a`. At an admissible crossing the
critical speed `v*(d;S)` is unique (J1), and

    Delta = v - v*,      Sigma = {Delta = 0},      Z_glob = { (x0,k) : Delta_k(x0) = 0 }.

**What "the actual crossing state" is.** For a rational start `x0`, the k-th outward crossing
state `x_k = (d_k, v_k)` is the image of `x0` under the time-`t_k` flow, with `t_k` the solution
of `R_k(t) = S`. It is a **computable real** point, and it is not rational in general. The
rational section family `D_sec = {(d,v) : d in K rational, v rational in (0, vmax]}` used in
`c3-p2-s2-l1` is a *decidable surrogate*, not the actual crossing. So the child is the **global**
form: the statement is about `(x0,k) in D_glob`, with `x_k` a real point (J3, J6). This precision
is the first reason a rational-arithmetic certificate cannot simply be evaluated at `x_k`.

**The child is not a universal identity.** For fixed data `d` and a variable speed `v`, `Delta`
is exactly `v - v*`. On the `v`-line, `v = v*` gives `Delta = 0` and `v != v*` gives `Delta != 0`
(program: `delta_is_zero_exactly_when_the_speed_is_the_critical_speed`). So the child is exactly
the question *is the actual speed the critical speed*; there is no third algebraic identity to
find. A statement that every crossing of every start has `Delta = 0` does not follow from the
hypotheses and is expected to be false: a crossing whose shot turns has `Delta < 0` (P1 section 4
notes such an early excursion as possible, but no example is exhibited there). Hence the child is
a **per-start decision**, not a theorem about crossing data. Its truth is conditional on the
start being the critical one.

## 2. The two clauses are one statement

The child offers an alternative: "or prove zero-speed departure another way." Under the node's
hypotheses the alternative is not a different route.

**Theorem 2 (the equivalence of the readings; J1, J2).** Let the start be such that the last
outward crossing of `R = S1` (some `S1 >= S0`) is admissible (hypothesis A). Then

    (E)  Delta = 0 at that last crossing
    (Z)  R_k(t) -> infinity and R_k'(t) -> 0 as t -> infinity

are equivalent.

*Proof.* `(E) => (Z)` is P1(a): an admissible crossing with `v = v*` is the critical shot; its
tail has `R -> infinity` and `R' -> 0`, and `R'^2 >= 1/R > 0`, so it is the last crossing (J2).
`(Z) => (E)` is P1(b'): on `[t_c, infinity)` the motion is one exterior ascent with `R'' < 0`;
concavity and `R -> infinity` give `R' > 0`, and `R'` decreases to a limit `c >= 0`; NOPOS gives
`c = 0`; the crossing speed is in `[0, 3/sqrt S]`, and uniqueness of `v*` gives `v* = R'`, i.e.
`Delta = 0` (J2, J1). NOPOS is a standing hypothesis of the node; here it is used only for the
body `k`. QED.

So "prove departure another way" proves `Delta = 0` at the last crossing; and "prove `Delta = 0`"
proves departure. The alternative is only a **change of wording**. What it cannot do is turn an
infinite-time property into a finite certificate: `(Z)` quantifies over all `t`, and P1(b') needs
`R -> infinity`, which is the conclusion the parent is trying to recognize. The program checks
the scalar content `Delta = 0 <=> v = v*`; the limit arguments are J1, J2.

**Corollary 2.1 (no free recognition).** Any procedure that recognizes `(Z)` from the finite data
of `x0` yields, at the same time, a proof of `(E)` at the last crossing, by Theorem 2. So the
child cannot be closed by recognizing the departure more cheaply than the equality; they are the
same obligation. This is why the exact residual is the equality/separation core, not a separate
"departure" problem.

## 3. The exact equivalence: the child is the separation problem

**Theorem 3 (child <=> separation; J4, J6).** On the promise `D_glob`, assume `Delta_k` is a
computable real (J6). Then the following are equivalent:

1. the actual crossing equality `Delta_k = 0` is decidable;
2. a computable `phi(x0,k) > 0` exists with `Delta_k != 0 => |Delta_k| >= phi`;
3. a sound-and-complete computable certificate scheme for `Z_glob` exists.

*Proof.* `(2) => (1)`: given `phi`, compute `A_n` with `|Delta_k - A_n| <= phi/3` and answer
"zero" iff `|A_n| < phi/2`. If `Delta_k = 0`, then `|A_n| <= phi/3 < phi/2`; if
`|Delta_k| >= phi`, then `|A_n| >= 2phi/3 > phi/2`. Both branches are checked
(`the_threshold_test_decides_a_positive_gap`, `..._a_negative_gap`,
`an_exact_zero_keeps_the_approximation_inside_half_phi`). `(1) => (2)`: on a "not zero" answer
search for the first `n` with `|A_n| > 2^-n` and set `phi = |A_n| - 2^-n > 0`; then
`phi <= |Delta_k|` (`the_search_value_is_positive_and_below_delta`). `(1) <=> (3)` is the
certificate-scheme equivalence of Theorem S. The error constant is sharp: every `c < 1/2` works
and `c >= 1/2` can fail (`the_error_constant_must_stay_below_half_the_separation`,
`at_one_half_the_error_meets_the_test`). QED.

Theorem 3 is the exact sense in which the child is **not** harder or easier than the P2 core: it
*is* the core. It also says a complete finite structural certificate is, by itself, a computable
separation in disguise; McGehee coordinates, a parametrization or analytic continuation can enter
only by building one.

**What the theorem is conditional on.** Item (1) needs `Delta_k` computable at a **real** crossing.
That is J6: H16(a,c) gives `v*` computable at rational data, H16(f) gives the Lipschitz constant,
and a7 computes `x_k`; a computable function with a computable modulus extends to computable
reals of `K`. Without J6, the equality at the actual crossing is only a two-sided semidecision,
and Theorem 3 fails in both directions (J4 section 5). J6 is H16's, so the theorem is conditional
on H16, a hand proof under review.

## 4. The precise blocker

By Theorem 3 and Proposition E (J10), closing the child requires exactly one of the following,
plus the two metamathematical joins.

**B1 (computability).** Prove `Delta_k` is a computable real at the actual crossing: H16(a,c,e,f)
and J6 and a7. Conditional on H16; not a new analytic fact beyond the leaves.

**B2 (separation).** Prove a computable `phi > 0` on the whole family with
`Delta_k != 0 => |Delta_k| >= phi`. Equivalently, prove a quantitative gap on the complement of
`Sigma`. This is the hard core. It is **not** a uniform bound: `|Delta|` tends to `0` at `Sigma`,
and on the `D = 0` stratum `|Delta| = |d_4| S^-2 (1 + O(S^-1))` degenerates as `d_4 -> 0` (J9).
The program checks the degeneration form (`a_cubic_remainder_gives_a_linear_threshold`,
`a_positive_leading_coefficient_beats_a_smaller_remainder`) and the impossibility of a uniform
floor across a zero (`a_positive_limit_speed_is_above_half_itself_at_every_scale`).

**B3 (rational point / decider).** Either exhibit a rational start `x0 in Z_Q` (so
`(x0,k) in Z_glob` for some `k`), or prove `Z_Q = empty`. A rational point gives the point
verifier, a sound-and-complete scheme (J10); emptiness gives the constant `phi = 1`. Neither is
reachable: no rational point is exhibited and none is excluded. On the first section the known
exclusions stop at the `F = 0` band and the bounded window; on later crossings there is no height
(J3, J9).

**B4 (Post).** Join the two semi-decisions: with `Delta_k` computable, `Delta_k != 0` is c.e.;
a certificate scheme enumerates `Delta_k = 0`; Post makes the equality decidable. Textbook (J5).
It does no analytic work; it only turns a c.e. equality plus a c.e. inequality into a decision.

So the blocker is not the shape of the certificate and not the recursion theory: those are proved.
It is **B2 (equivalently B3), on top of B1 and B4**. This is exactly the task's residual "a
computable separation of `Delta` plus decider/rational-point and Post-theorem joins."

## 5. Why no simpler method supplies B2 or B3

Each impossibility below is proved or checked; none is a conjecture.

**I1 (no open/robust predicate).** A predicate on crossing states that is robust (open) and sound
for `Delta = 0` cannot exist: robustness at a point of `Sigma` forces acceptance on a
neighbourhood, which contains both signs (J7 N1; p-node Theorem D). The program's bracket model
`no_rule_that_reads_only_that_bracket_is_sound_at_both_values` is the finite form.

**I2 (no bracket, at any radius; NEW exact form).** Let a rule read only a rational bracket
`[lo, hi]` with `lo <= 0 <= hi`. If `0 < g <= hi`, the *same bracket* is consistent with
`Delta = 0` and with `Delta = g != 0`
(`a_bracket_that_straddles_zero_holds_a_zero_and_a_nonzero`). Whatever the rule answers, one of
these two values makes it wrong
(`no_rule_that_reads_only_that_bracket_is_sound_at_both_values`): if it answers "zero" it is
unsound at `g`; if it answers "not zero" it is unsound at `0`. Narrowing does not help: at every
radius `e > 0` the value `e/2` is nonzero and inside the bracket
(`every_bracket_around_a_zero_holds_a_nonzero_value`). So **no total sound rule that is a function
of a finite enclosure decides equality**; any such rule must use an external gap `phi`, i.e. B2.
This is the exact "an open enclosure or narrow bracket cannot certify equality" of the task, and
it is the same obstruction for the departure reading: a positive limit speed is above `c/2 > 0`
at every scale, so no finite lower bound proves a limit speed is `0`.

**I3 (no finite ladder).** Every rung accepts only by proving `P_N = D - Phi_N != 0`, so it
certifies `x not in Sigma`; an even rung gains `S^(1/2)` over its a-priori denominator, an odd
rung gains nothing (J8; program `an_even_rung_gains_half_a_power_and_no_more`,
`the_rung_gain_is_one_half_for_every_order`). No rung can certify `P_N = 0` for all `N`. On
`D = 0` the descent bounds `S` by `C_{N*}/|d_{N*}|`, but the bound is per `x'` and degenerates as
`d_{N*} -> 0` (J9); it excludes states, it does not decide equality.

**I4 (no uniform or `S`-only separation).** On `D = 0`, `Delta = -Phi` and `Phi = d_4 S^-2 +
O(S^-3)`; as `d_4 -> 0` at fixed large `S`, `|Delta| -> 0`. Hence no `phi = c S^-k` is valid for
all states, and a uniform positive floor is impossible (J9, p-node Theorem Ds).

**I5 (equality is `Pi^0_1`, not `Sigma^0_1`).** On computable inputs, `Delta = 0` encodes a
halting question and is `Pi^0_1`-complete; on rational inputs, `Delta != 0` is `Sigma^0_1` per
instance and `Z_glob` is `Sigma^0_2` (J7 N3, N4). So the equality is not semidecidable from
either side. A search cannot supply B2.

**I6 (algebraic invariants).** An algebraic invariant with `V meet U` inside `Sigma` would saturate whole
stable manifolds over a `(d-2)`-family of labels, which a transversal homoclinic channel forbids;
this holds on the GMPS channel region and is false in the decoupled model (c3-p2-s2-l5, quoted,
not read). Pila-Wilkie gives at most sparsity, never emptiness. Neither supplies B2 or B3.

## 6. The counterexample to the literal child, and what would actually close it

**The literal statement is false as a universal claim.** "At the actual crossing state,
`Delta = 0`" is not a consequence of the crossing data: on the `v`-line, every `v != v*` gives
`Delta != 0` (program, by cases). The child is true only at the **last** crossing of a start that
is already the critical one, which is the property the parent is trying to recognize. So a
"proof at the actual crossing state" from finite data alone cannot exist. This is the precise
reason attempt 3 does not close the child.

**What would close it.** One of:

1. **Emptiness.** Prove `Z_Q = empty` (no rational start escapes at zero speed). Then
   `phi = 1` is valid, the decider answers "no", and P is vacuous on rational starts.
2. **A rational point.** Exhibit a rational start `x0 in Z_Q`, with `(x0,k) in Z_glob` and an
   exact certificate; then the point verifier is sound and complete, Post gives decidability, and
   Step C gives `phi` at `(x0,k)`.
3. **A separation.** Prove a computable `phi` valid on the whole family: a quantitative
   transcendence/height statement about `v*` off `Sigma`. Neither a finite expansion nor an
   enclosure can do it (I1 to I6).

Any of the three closes the child (conditional on B1, B4, and H16). None is reached. The later
crossings additionally need GL and the effective height (J3), and the whole statement rests on
note 16, which is a hand proof under review.

## 7. Status table

| Claim | Status |
| --- | --- |
| The two clauses (`Delta = 0` / zero-speed departure) are one statement | **Proved** on J1, J2 (Theorem 2) |
| Child at the actual crossing <=> decidable <=> computable separation | **Proved** on J4, J6 (Theorem 3; arithmetic checked) |
| The child is exactly the P2 core, not weaker | **Proved** (Theorem 3) |
| No open/robust predicate certifies equality | Proved (J7; finite model checked) |
| No bracket rule at any radius certifies equality | **Proved** here (I2; checked) |
| No finite ladder certifies equality | Proved (J8; exponents checked) |
| No uniform / `S`-only separation | Proved (J9; checked) |
| Equality is `Pi^0_1`, not `Sigma^0_1` | Proved (J7) |
| B1 (`Delta_k` computable at the real crossing) | Conditional on H16, J6, a7 |
| B2 (computable separation) | **Open** |
| B3 (rational point or emptiness) | **Open** |
| B4 (Post join) | Textbook, not formalised |
| The child itself | **Not proved, not refuted** |

## 8. What the program checks, and the exact result

`uv run chemlean three_bodies/leaves/b6-focus-p-p2-a3.chem.py`:

```
b6-focus-p-p2-a3: P2 child not closed; equivalent to a computable separation / rational point;
bracket and ladder obstructions checked. 5 named sorries.
three_bodies/leaves/b6-focus-p-p2-a3.chem.py: not finished (21 theorems; resting 5 on sorry, 12 on assumptions)
```

`--sorries` lists exactly the five unproved inputs of sections 3 and 4: `delta_is_computable_at_
the_actual_crossing` (B1), `a_computable_separation_for_delta_exists` (B2),
`a_rational_point_on_the_zero_set_exists_or_not` (B3), `post_joins_the_two_semi_decisions` (B4),
and `the_last_crossing_reading_needs_nopos_and_hypothesis_A` (Theorem 2's limit step, P1(b')).
All other 16 theorems are exact and rest on no `sorry`; the 12 "on assumptions" are the `given`
hypotheses of the scalar lemmas. `ruff check` passes and `ruff format --check` reports the file
already formatted. No float is used.

The checked pieces: the threshold test on both signs and at zero; the sharpness of the error
constant (`< 1/2` works, `>= 1/2` can fail); the search value; the bracket holds both a zero and
a nonzero; no rule on the bracket is sound at both; every bracket holds a nonzero value at any
radius; a positive limit speed is above `c/2`; `Delta = 0` exactly when `v = v*`, by cases;
`Delta = -Phi` on `D = 0`; the linear threshold from the cubic remainder; and the ladder exponent
gain. Not checked: H16, J6, a7, Post, Proposition E, P1(b'), and the global pull-back reading.

## 9. What is not claimed

- The child is **not proved**. No rational start is shown to escape at zero speed, and none is
  excluded.
- `Z_glob` is **not** shown empty or nonempty; `phi` is **not** constructed; Post is **not**
  formalised.
- "Another way" is **not** a route around equality: Theorem 2 says it is the same statement under
  NOPOS and A.
- No sibling leaf and no existing proof is edited; where a sibling is sharper it is cited, not
  repeated. `LEAF_B.md` is not edited.
- Nothing here rests on a paper that was only quoted. Note 16 and H16 are used as the cited
  leaves state them and are marked as not read by me.
