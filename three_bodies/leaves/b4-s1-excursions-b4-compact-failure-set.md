# b4-s1-excursions-b4-compact-failure-set: one completeness axiom, and where it blocks closure

Node S1 (inner passages during an excursion), group `s1-excursions`, residual
**s1-excursions-r28**. Program: `b4-s1-excursions-b4-compact-failure-set.chem.py`
(`uv run chemlean FILE`, `uv run chemlean --sorries FILE`).

**Status: proved-conditional.** The three claims of the task hold, with the
correction the task asks for, from named inputs: **one** axiom (COMP, completeness
of the reals, this program's only `sorry`), the two cross-leaf interfaces `ISW` and
`IFB`, and hand joins listed in section 1. No second agent has checked this file, so
it is **not** strict-closed.

This file supersedes `b4-s1-excursions-failure-set.md` (same residual) and the
earlier version of this same path. It keeps their statements and proofs and changes
three things, so as not to repeat their reduction:

* **Three textbook gaps collapse to one axiom.** The earlier version held
  *three* `sorry`s (sequential compactness, IVT, extreme value). Section 4 shows
  each is a consequence of COMP, so the machine-checked gap is **one**, not three,
  and the program now rests on one `sorry`, with the three facts derived by hand
  and resting on it.
* **A precise obstruction (section 5).** COMP is *not* derivable from the rules
  chemlean has. The only rule that assumes the reals have no gaps is `settles`, and
  it covers only a monotone quantity with a given floor; T1, T2, T3 are not that
  shape. The exact missing rule is named. Strict closure therefore needs a chemlean
  PR (CLAUDE.md), which this leaf cannot and does not make.
* **The omega-limit clause is not what r28 needs (section 6).** r28's content is the
  failure set. T_d is decided by the running least gap, whose infimum the program
  now obtains by `settles` itself (a machine-checked existence step). The one claim
  that needs sequential compactness is F3, and it is separable.

**H is not invoked.** Node H is one way to certify the bounded case; the failure-set
statement quantifies over all cases and needs no diameter bound. H is named only as
the open input it is.

## 1. Sources, and the joins no program checks

| Source | Status |
| --- | --- |
| `LEAF_B.md` (nodes R, M, S1; "R and M together are equivalent to bounded diameter"), `CONTINUE.md` (status words; c1 = S1 + M1 + ledger K) | read |
| `three_bodies/leaves/README.md`, `ROUND2.md` (status words; open S1 leaves) | read (heads) |
| `c1-a3-failure-set-is-O-P-or-tangency.md` | read. The lead for this lemma; its Theorems 1, 2, 3 are the split. |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` | read. The turn sandwich; the interface `ISW`. |
| `r2-g9-t3-chazy-partition.md`, `r2-g4-ledger-K3-margin-from-diameter-bound.md` | **read.** The far-body facts and the partition; the interface `IFB`. |
| `b4-s1-excursions-failure-set.md` (superseded), `b4-s1-excursions-tangency-open-barrier.md` (r27), `b4-s1-excursions-rational-tangency-decision.md` (head), `b4-s1-excursions-fresh-common-margin.md` (head) | read |
| chemlean `docs/specs/language.md`, `docs/specs/sorry.md`, `docs/specs/every-case.md` (esp. "Limits"), `docs/specs/certificates.md` (the `settles` row), `src/chemlean/certificates.py` (`_check_settles`), `docs/adr/0025-prove-that-something-settles.md` | **read** (chemlean source and docs; not edited) |
| Chazy, GMPS, Arnold, Pila-Wilkie, KAM, the figure eight | **not read, not used.** No paper carries any weight. |

Joins that no program checks (each used exactly where named):

1. **J-COMP.** The one machine-checked gap, `the_reals_have_no_gaps`: every nonempty
   set of reals bounded above has a least upper bound (section 4).
2. **J-derive.** T1, T2, T3 are hand-derived from COMP (section 4). In the program
   each is a theorem that calls `the_reals_have_no_gaps`, so all three rest on the
   one axiom; the derivations themselves are by hand.
3. **J-flow.** The state space `X` is the centre-of-mass phase space with `g > 0`;
   `S`, `g` are continuous there; the flow preserves `E`, so the orbit stays in the
   level `{E}`.
4. **J-min.** The running least gap `m(t) = inf_{s<=t} g(s)` is a quantity that
   never rises (its rate `mu <= 0`). This lets the program apply `settles` to it
   (section 6); it is the one join inside that machine-checked theorem.
5. **J-part.** `B`, `O`, `P` are the three cases of `(limsup S, liminf S)`, a
   tautology on the continuous `S`; `T_d` is inside `B`.
6. **ISW.** The turn sandwich of `c2-m1-a1`: at every far turn, `c B <= u R <= C B`
   with `c = 275/686 > 0`, `C = 345/343 < infinity`. Carried as a `given`. Only
   `c > 0` and `C < infinity` are used. That leaf holds three calculus `sorry`s of
   its own; nothing here makes them lighter.
7. **IFB.** The far-body facts of `r2-g9` / K3: for `R >= L1`, `R'' <= -K/(2R^2) < 0`
   (so `R'` is strictly decreasing where `R >= L1`); `S - a <= R <= S`; and in `P`,
   `R' >= 0` once `R >= L1`. Carried as a `given`.
8. **J-def.** The definitions of section 3 are the reading of the task fixed here.
9. **J-inst.** chemlean does not link the unknowns of different theorems; the assembly
   calls each part with the same physical quantities (`u`, `R`, `S`, `B`) by reading.

The program checks: the finite failure table over all four classes and both floor
cases; the scalar bounds that make `K_N` bounded; the exact rational bookkeeping of
`c`, `C` and one instance; the scalar consequences of the turn margin at one turn;
the far-pull step "`R' > 0` and `R'' <= -kappa` forces a turn"; the disjointness of
`O`, `P`, `T_d`; the fact that a `T_d` orbit satisfies the turn margin; and that the
least gap over time has an infimum, by `settles`.

## 2. The corrected claims

Masses `m_i > 0`, `G > 0`, planar or spatial, centre-of-mass frame, `E < 0`.
`g(t)` is the least of the three distances, `S(t)` the largest, `P0 = m1m2 + m1m3 +
m2m3`, `a = G P0 / |E|`.

* **NOHIT(d) on every prefix:** `g(t) > d` for all `t >= 0`, so `inf g >= d`.
* **B, O, P:** `B` is `limsup S < infinity`; `O` is `limsup S = infinity` and
  `liminf S < infinity`; `P` is `S -> infinity`. Exactly one holds.
* **T_d:** the starts in `B` with `g > d` for all time and `inf_t g(t) = d`.
* **M1:** one pair `{i, j}` is the close pair on every far excursion whose `R`
  reaches `S1`; then `B = G m_k (m_i + m_j)`, `k` the far body, is one number.
* **S1:** a number with `S1 >= 8a` and `S1 >= L1`, so `R >= S1` gives `R >= 8r`.
* **Turn:** a time with `R' = 0`, `R'' <= 0`, `R >= S1`, on an excursion.
  **Launch:** a time with `R >= S1`, `R' > 0`, on an excursion — any such time, not
  only the crossing `R = S1` (with the narrow reading a `P` start with `R > S1`,
  `R' > 0` at `t = 0` has no launch, so (b) holds vacuously and F1 is false for it).
  **u** is `E_pair - E` of the close pair at a turn.

**Margins**, for `eps > 0`: (a) `g(t) >= d + eps` for all `t >= 0`; (b) every launch
is followed by a turn; (c) `u >= eps` at every far turn. **UM** is "(a), (b), (c) for
some `eps`"; **UM'** is "(b) and (c) for some `eps`" (ledger K, no last leg).

> **Theorem C.** Under NOHIT(d), `E < 0`, M1: `UM` holds iff `sup_t S(t) < infinity`
> and `inf_t g(t) > d`. One line: *a uniform margin is bounded diameter plus a strict
> floor* — no sum over trips, no drift estimate.
>
> **Theorem F1.** `UM` fails iff `x in O`, `x in P`, or `x in T_d`.
>
> **Theorem F2.** `UM'` fails iff `x in O` or `x in P`. In particular `T_d` carries a
> `u`-margin and is **not** in the `UM'` failure set.
>
> **Theorem F3.** Under NOHIT(d): `x in T_d` iff `omega(x)` is compact and meets
> `{g = d}`.

The finite table is section 7.

## 3. Setting and the two scalar bounds

On an excursion (`S > 2a`) exactly one pair is within `a` and it is constant on the
interval (`IFB`, J-part); the Jacobi radius `R` of the far body satisfies `r <= a`,
`R <= S`, `S - a <= R <= S`. These are J-flow, J-def, J-part, IFB.

**Lemma 3.0 (the program checks it).** `K_N = {y : S(y) <= N, g(y) >= d, E(y) = E}`
is **closed and bounded**. Closed since `S`, `g` are continuous and `E` is preserved.
Bounded: positions are bounded by `S <= N`; the kinetic energy is `T = E + U < U <=
G P0 / d`, because every gap is `>= d` (`the_hit_floor_bounds_the_potential`), so each
speed is bounded (`the_hit_floor_bounds_every_speed`). Only "closed and bounded in
`R^n` is sequentially compact" is COMP. **NOHIT(d) is what makes `K_N` bounded:** with
"no collision" alone the slices need not be compact.

## 4. One axiom, and its three consequences

**COMP (`the_reals_have_no_gaps`).** Every nonempty set of reals bounded above has a
least upper bound. This is "the reals have no gaps", the fact chemlean itself assumes
inside `settles` (`certificates.py`, `_check_settles`: "as the real numbers have no
gaps"; ADR 25). It is the program's only `sorry`.

**T1 from COMP.** A closed bounded `K` in `R^n` is sequentially compact. *Proof.* Every
bounded sequence in `R` has a monotone subsequence (elementary, no completeness); a
monotone bounded sequence converges, by COMP applied to its range. So every bounded
sequence in `R` has a convergent subsequence. Now take a bounded sequence in `R^n` and
iterate over the `n` coordinates, taking one convergent subsequence at a time; the
diagonal subsequence converges in `R^n`. Closed, so the limit is in `K`. []

**T2 from COMP (intermediate value).** `S : [t1, t2] -> R` continuous, `S(t1) < N <
S(t2)`. Then some `s in (t1, t2)` has `S(s) = N`. *Proof.* `A = {t : S(t) < N}` is
nonempty (`t1`), bounded above by `t2`, so by COMP has `s = sup A`; `s < t2` since
`S(t2) > N`. By continuity `S(s) <= N`; if `S(s) < N`, a right neighbourhood of `s`
lies in `A`, against `s = sup A`; so `S(s) = N`. []

**T3 from COMP (extreme value + Fermat).** `R : [alpha, beta] -> R` continuous attains
its maximum; at an interior maximum `R' = 0` and `R'' <= 0`. *Proof.* The range is
nonempty and bounded (continuity on a bounded closed interval), so by COMP the range
has a supremum `M`; there are `t_n` with `R(t_n) -> M`, and by T1 (`[alpha, beta]` is
compact) a subsequence converges to `t*` with `R(t*) = M`: the maximum is attained.
Fermat: at an interior maximum the one-sided difference quotients have opposite signs,
so the derivative, which exists, is `0`; and `R''(t*) = lim_{h->0} R'(t*+h)/h <= 0`
since `R' >= 0` just left and `R' <= 0` just right. []

So T1, T2, T3 all rest on COMP, and the program's three theorems call the one `sorry`.

## 5. The obstruction: COMP is not derivable in chemlean

**Claim.** Neither COMP nor its instances T1, T2, T3 can be discharged inside a
chemlean program, so strict closure of this lemma is impossible without a new prover
rule. This is a statement about the prover, checked against its rules and docs:

1. The rules a program may use are enumerated in `docs/specs/every-case.md` and
   `language.md`: `given`/`show` over polynomial arithmetic of unknowns (signs,
   squares, products of at most four given facts, 400 sample cases), `lasts`,
   `happens`, `settles`, `gronwall`, `joined`, `repeats`, `for_each_n`, `reaches`,
   `arrival`. There is no rule that produces a limit of a merely continuous function
   or a limit point of a bounded set.
2. Exactly one rule produces a number as the limit of a monotone quantity, hence the
   only place the language assumes the reals have no gaps: `settles`. Its semantics
   (`_check_settles`) is *monotone convergence* — a formula that never rises and has a
   fixed floor settles at its greatest floor (Rudin, theorem 3.14; ADR 25).
3. **`settles` does not give T3.** Its object must move one way; `R` on an interval
   moves both ways, and "the maximum is attained at a point" is not a one-sided limit.
   Offering the Newton field as `rates` would let `settles` run only on a *monotone*
   quantity, never on the maximum of a non-monotone `R`.
4. **`settles` does not give T2.** T2 wants a zero of a continuous `S`, or a first
   crossing time. The language's only root rules are exact algebraic (`sqrt`,
   `matrices.root`), not the intermediate value theorem; `happens` reaches a goal for a
   *countdown* at a fixed rate, which is a linear crossing, not a sign change of a
   general continuous `S`.
5. **`settles` does not give the `R^n` compactness of T1, and nothing else does.** T1
   is about a row of phase points having a limit point. The language has no type for a
   row of states and no rule taking its limit; ADR 25 ("what we decided against")
   records that even a row of *numbers* has no limit rule yet ("Rows of numbers, as for
   `repeats`. The same rule holds for them, and nothing has needed it yet"), and the
   spec says chemlean "cannot show ... that a row of paths has a path as its limit"
   (`docs/specs/every-case.md`, Limits). A bounded row of points in `R^n` is more than
   a row of numbers.
6. By CLAUDE.md a new rule of proof belongs in chemlean, with its part in
   `certificates.py`, its tests and an ADR, and goes there as a pull request. So the
   resolution of the missing steps is a chemlean PR — a row-limit rule (equivalently,
   the least-upper-bound rule as a program rule) — and not more mathematics inside
   this leaf. Until that rule exists, this leaf's honest status is proved-conditional.

This is the precise sense in which the three earlier textbook `sorry`s were not three
open mathematical questions but one missing rule. It also says what the rule would
have to be, which the earlier version did not.

## 6. The omega-limit clause is not what r28 needs

r28's content is the failure set: F1, and its correction F2. `T_d` enters F1 as the
floor case of `B` (`B` with `g > d` and no strict floor). The floor condition is
decided by the running least gap, not by `omega(x)`:

**Theorem D (the program checks the existence step).** Under NOHIT(d) the running
least gap `m(t) = inf_{s<=t} g(s)` never rises and is at least `d`, so by `settles`
it settles at a number `L = inf_t g(t) >= d`. Hence, among the starts of `B` with
`g > d` for all time, `T_d` is exactly the case `L = d`, and `B` minus `T_d` is the
case `L > d`.

`the_least_gap_over_time_has_an_infimum` is a machine-checked `settles` call; its one
join (J-min) is that `m` is a quantity with rate `mu <= 0`. So the *definitional*
characterization of `T_d` needs no compactness at all — the language's own
completeness rule is enough.

**F3 is separable.** The proof of F3 (§6 here, as in the superseded file) uses the
`R^n` sequential compactness T1 (in `K_N`) and the IVT T2; the failure set F1/F2 uses
only the interval form of completeness (T3, in Fact 7.3, and a first-crossing/inf step
in Fact 7.1). Since `R^n` sequential compactness *implies* the interval form (T3
follows from T1 alone, section 4), F3's input is strictly stronger. So the leaf
separates into: (i) the machine-checked part (the table, Lemma 3.0, the sandwich
consumers, the far-pull step, the constants, the instance, `inf g` exists); (ii) the
failure set modulo interval-completeness; (iii) the omega-limit clause modulo `R^n`
compactness. The part of r28 that would still need the strongest missing rule is
exactly F3.

**F3, stated for completeness.** (=>) `x in T_d`: `S <= Smax`, the orbit lies in
`K_{Smax}`, so `omega(x)` is a nonempty closed subset of a compact set: compact and
nonempty. Since `inf g = d` with `g > d`, there are `t_n` with `g(t_n) -> d`; a
bounded subsequence would have a limit point `t*` with `g(t*) = d`, against `g > d`,
so `t_n -> infinity`; by T1 a subsequence of `x(t_n)` converges into `omega(x)` with
`g = d`. (<=) `omega(x)` compact and meets `{g = d}` bounds `S` on `omega(x)` by `M`.
If `x in P`, `S -> infinity` and `omega(x)` is empty. If `x in O`, take `N > max(liminf
S, M)`; since `S` crosses level `N` infinitely often, T2 gives `s_n -> infinity` with
`S(x(s_n)) = N in K_N`, and T1 a limit point of `omega(x)` with `S = N > M`. So
`x in B`, hence in `T_d`.

## 7. The failure table, the five facts, and the corrected statement

The finite table (checked by `the_failure_table_is_a_case_split` over both floor cases
and all three classes):

| class | (a) floor | (b) | (c) | UM | UM' |
| --- | --- | --- | --- | --- | --- |
| B, `inf g > d` | yes | yes | yes | **yes** | yes |
| T_d (`inf g = d`) | **no** | yes | yes | no | **yes** |
| O | either | yes | **no** | no | no |
| P | either | **no** | either | no | no |

**Fact 7.1. (b) holds iff `x` is not in `P`.** `P => not (b)`: in `P`, `R >= S - a ->
infinity`; let `tau` be the last time with `R <= S1` (else `0`), or past the time IFB
gives `R' >= 0`. After it, `R > S1 >= L1` and `R'' < 0`, so `R'` is strictly decreasing
and `R' > 0` from `max(tau, T0)` on; a time just after that is a launch with no later
turn. `not P => (b)`: a launch `tau` with `R' > 0`; if `R'` has a first zero `t > tau`,
that is a turn (`R' > 0` before, `= 0` at `t`, so `R''(t) <= 0`). Else `R' > 0` on
`(tau, infinity)`, `R >= S1 >= L1`; if `R <= Rmax` then `R'' <= -K/(2Rmax^2) = -kappa`,
so `R'(t) <= R'(tau) - kappa(t - tau) <= 0` for `t - tau >= R'(tau)/kappa`, a
contradiction; so `R -> infinity`, `S >= R -> infinity`: `P`. The arithmetic is
`the_far_pull_is_at_least_a_fixed_amount`, `a_launch_with_no_later_turn_forces_P`.

**Fact 7.2. In `B`, (c) holds with `eps = c B / Smax`, `Smax = sup S < infinity`.** A
turn has `R <= S <= Smax` and `R >= S1 >= 8r`, so `ISW` gives `u Smax >= u R >= c B`
(`a_bounded_radius_gives_a_turn_margin`).

**Fact 7.3. In `O`, (c) fails for every `eps`.** Fix `eps > 0`, `Kc = C B / eps`,
`N` with `N - a >= max(S1, Kc + 1)`. Some excursion reaches `S >= N`. On it `R`
attains an interior maximum `>= N - a >= S1` — if the excursion is bounded, at the ends
`R <= 2a < N - a`; if unbounded, `liminf R <= liminf S < infinity`, so `R` comes back
down below `R(t2) >= N - a` — and by T3 that interior maximum is a turn. There
`R > Kc`, so `eps R > C B` (`a_peak_beats_every_turn_margin`), while `u >= eps` would
give `eps R <= C B` by `ISW`. So `u < eps`. (The peak of `S` is a peak of `R` by IFB:
`the_peak_of_the_size_is_a_peak_of_the_radius`.)

**Fact 7.4. (b) holds in `O` and in `B`** (7.1, neither is `P`); **(c) may hold or fail
in `P`**, not needed. **Fact 7.5. (a) in `B`:** `T_d` has `inf g = d` and (a) fails;
`B` minus `T_d` has `inf g > d`, so `eps1 = inf g - d > 0` works.

**Proof of F1.** UM gives (b) => not `P` (7.1), (c) => not `O` (7.3), hence `B`; and
(a) gives `inf g >= d + eps > d`, so not `T_d`. Conversely on `B` minus `T_d`, `eps =
min(eps1, c B / Smax)` works (7.1, 7.2, 7.5;
`the_margin_is_the_lesser_of_the_floor_and_turn_margins`). **F2** is the same without
(a): `not UM' = not (b) or not (c) = P or O`. QED.

**Correction.** The natural but **false** formulation `UM' fails iff x in O, P, or
T_d` is refuted by any point of `T_d`: it is in `B`, so not `O` and not `P`; it has
every launch turning (7.1) and turns with `u >= c B / Smax > 0` (7.2), so it satisfies
`UM'` (`a_floored_orbit_satisfies_the_turn_margin`). Its only failure is the strict
floor, which `UM'` does not carry. So within `B` the turn margin is automatic; the
task's list is correct for `UM` (F1) and wrong for `UM'` (F2).

## 8. Exact constants, one instance

`c = 1/2 - 32/343 - 2/343 = 275/686` (half the Kepler term, minus the far tide
`2/343`, minus the push `32/343`); `C = 1 + 2/343 = 345/343`. Both are exact positive
rationals (`the_turn_margin_constants_are_exact_and_positive`). The consumers take
`ISW` as a `given`, so they use `c` only through `c > 0` and `C` only through
`C < infinity`: the values are not load-bearing. One fully decidable instance
(`an_exact_rational_certificate_instance`): with `B = 1`, every turn radius `<= 100`,
and floor `1/200`, `ISW` gives `u >= (275/686)/100 = 275/68600 > 0`, below `1/200`, so
`eps = 275/68600` works in `UM` and `eps * 100 = 275/686 = c B` exactly.

## 9. What is shown, and what is not

* **Shown.** The failure table; Lemma 3.0 (the scalar bounds that make `K_N` bounded);
  Theorem D (`inf g` exists, by `settles`); the five class facts; F1, F2, C, F3;
  the exact constants and the instance — modulo **one** axiom COMP (section 4), the
  interfaces ISW and IFB, and the joins of section 1. The program's only `sorry` is
  `the_reals_have_no_gaps`.
* **Not shown.** COMP itself (section 5: not derivable in chemlean; needs a PR); ISW
  and IFB themselves (other leaves; ISW rests on three calculus `sorry`s);
  `int T_d = empty` and the exact stratum decision of `T_d` (carried by the r27 and
  r14 leaves); whether `T_d` is nonempty for a rational start (open); the three-pair
  version of M1 (changes only constants).
* **Corrections to the statement as posed.** (i) The turn margin `u` alone is not a
  failure-set term: the `UM'` failure set is `O union P`, without `T_d`. (ii) "Uniform
  margin" must be defined; the floor clause decides whether `T_d` fails (F1 vs F2).
  (iii) A launch is any time with `R >= S1`, `R' > 0`, not only a crossing of `S1`,
  else F1 fails on a `P` start beyond `S1`. (iv) F3 needs a strict gap floor
  `NOHIT(d)`, not merely "no collision".
* **Float runs:** none. Nothing here is numerical evidence.
* **Not made lax.** No theorem is weakened, no case dropped, no bound widened. The two
  interfaces are named; COMP is named though proved by hand; `H` is not assumed.

## 10. Check

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-compact-failure-set.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-compact-failure-set.chem.py
```

Both report `not finished (20 theorems; resting 6 on sorry, 12 on assumptions)`: the
one named `sorry` (`the_reals_have_no_gaps`) and its five waiters. `--sorries` lists
exactly that one gap, waiting on `a_closed_bounded_set_is_sequentially_compact`,
`the_intermediate_value_theorem`, `a_continuous_function_attains_its_maximum`,
`the_omega_limit_clause_given_completeness` and
`the_failure_set_given_completeness_and_the_interfaces`. `--evidence` shows
`the_least_gap_over_time_has_an_infimum` rests on assumptions only (the `settles`
call), not on the `sorry`. `ruff check` and `ruff format --check` are clean on the
program. `general_theorem.chem.py` was not touched, so its `--sorries` list is
unchanged (not re-run).
