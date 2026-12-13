# b4-x-integration-source-halting: the halting-reduction sorries, re-audited

Group `x-integration` of the non-H fleet. Inventory residual **x-integration-r92** (notes
23-26 and 39). This leaf re-audits the six `sorry`s of the lemma
[t3-rational-halting-reduction](t3-rational-halting-reduction.md), after reading notes 23,
24, 25, 26, 27 and 39 in full this session, and records the note-39 `2^171` Lam constant as
a witness of computability, not of use. Program:
[b4-x-integration-source-halting.chem.py](b4-x-integration-source-halting.chem.py)
(`--sorries` lists exactly four; 13 theorems, 4 on sorry, 1 on a `given`).

**Status: reduced. `strict_closed = false`.** This pass does not repeat the first pass. It
changes two dispositions and sharpens a third:

- **`count_upper_bound` is discharged** in the order form the notes need: the number of
  admissible children per symbol is at most `2 (eps u)^(-3/2)`. The integer count is one
  named hand join; the band facts and the arithmetic are exact theorems in the program.
- **`alekseev_measure_zero` is removed from the load-bearing set.** No proposition and no
  step of the reduction uses it. Its one use, t3 Remark 5, has a follow-on step that is
  separately corrected as invalid ([r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md)).
  The name is kept only for the record.
- **The measure-zero remark is sharpened.** The nullity of a FIXED code needs only note 27's
  relative-length bound (a hand join), not the count; the count is needed only for the "kept
  fraction `< 1`" step, which reduces to a condition on the single constant `B` of note 23
  section 5.

The **four load-bearing `sorry`s** left are J1, H27, EX and TAIL. Nothing is weakened, no
bound widened, no case dropped, and no refutation is treated as closure. No rational start is
decided. No H theorem is assumed. No float run is used.

## 0. Sources, and whether I read them

| Source | Read status |
| --- | --- |
| note 23 (`23-b-long-flight.md`) | **read in full this session.** Hand proof; its header says it needs review. |
| note 24 (`24-b-steering.md`) | **read in full this session.** Hand proof + interval checks; header says it needs review. |
| note 25 (`25-b-unbounded-returns.md`) | **read in full this session.** Hand proof; header says it needs review. |
| note 26 (`26-b-uniform-twist.md`) | **read in full this session.** Hand proof; header says it needs review. |
| note 27 (`27-b-return-codes.md`) | **read in full this session.** The return-code tower; header says the infinite reduction is by hand. |
| note 39 (`39-b-reentry.md`) | **read in full this session.** The re-entry phase and the flux argument. |
| note 5 (`5-is-there-a-method-for-every-start.md`) sections 2b, 2c, 4 | **not read here.** Quoted through the t3 leaf and `b4-x-integration-source-library` section 11. |
| Alekseev 1969 (null measure of oscillatory motions) | **not read**, here or in the t3 leaf. |
| Moore 1990; Guardia-Martin-Paradela-Seara; Smith 2006; Tao | **not read.** Named only. Nothing here rests on them. |
| t3-rational-halting-reduction; r2-g9-t3-hardness-or-collapse; r2-g9-t3-flow-computable; r2-g9-t3-rational-points-on-thin-sets; r2-g8-o-n39-explicit-const; b4-o-oscillatory-cycle-n39 | **read.** Sibling leaves. |

Nothing here rests on a source I only quoted. Where a needed consequence is not shown, it
stays a named `sorry`. No float run is used.

## 1. The six sorries, and the disposition of each

The lemma `t3-rational-halting-reduction` defines **(RED)**: a total computable
`f : M -> x_M`, every `x_M` a rational start in `X` (`E < 0`, no hit, no positive-speed
escape), with `x_M` in `B` iff `M` halts and in `O` otherwise. It proves three hand
propositions and reduces the statement to six named `sorry`s (its section 7). This leaf's
disposition of the six:

| # | Sorry | Disposition |
| --- | --- | --- |
| 1 | `flow_computable_on_X` (J1) | **kept**, reduced to the companion leaf `r2-g9-t3-flow-computable` |
| 2 | `note27_tower` (H27) | **kept**, the source hand proof; read, not re-derived |
| 3 | `count_upper_bound` | **discharged** (order form, A = 2); sections 2 and 3 |
| 4 | `alekseev_measure_zero` (AL) | **removed from the load-bearing set**; section 4 |
| 5 | `rational_point_on_the_limit_set` (EX) | **kept**, open core; section 5 |
| 6 | `programmable_rational_tails` (TAIL = UM) | **kept**, open core; section 5 |

The source note list for the lemma is "notes 23-26 (rational halting reduction)"; the t3 leaf
read note 27 but did **not** read notes 23-26. This leaf reads them. The result is unchanged in
substance: notes 23-26 and 27 give a halting reduction for **program (computable-real) inputs**
(note 25 section 3, note 27 section 4), and none reaches exact rational starts. So the two
cores stay open.

## 2. What notes 23-26 and 27 give (read this session)

- **note 23.** Over a distant flight the slow coordinates `(b, z, phi)` change by bounded,
  C^1-controlled amounts; the derivatives do not grow with the flight duration (section 3,
  the last-row estimate `|d(delta l)/dR| <= C[(R^(-1/2) + eps R^(3/2)) D + eps R^(-5/2) |delta l|]`).
  Section 5 gives the volume/determinant bounds and the two-sided phase bound
  `0 < c_0 <= |d alpha / d phi| <= C_0`. Section 6 gives permanent fast escape below `-beta/2`.
  It fixes `beta` first, then `S`, `lambda`, `eps`, and says "no uniformity as `beta` goes to
  zero is needed".
- **note 24.** A rational launch curve; a Cantor set of bounded parameters; rational
  parameters giving `k` complete flights then escape (section 7). Sections 5-6 build the graph
  and the two passages.
- **note 25.** Section 1: on any continuous arc from `b = 2 beta` to `b = -2 beta` there is a
  boundary orbit escaping with speed tending to zero. Section 3: for a **program** input,
  `t = t_0*` if `M` never halts and `t = t_n` if `M` first halts at step `n`; "a terminating
  decision procedure ... would decide nonhalting". Its own last paragraph: this is not a
  reduction for fractions.
- **note 26.** The uniform derivative estimates as the turning radius goes to infinity at
  fixed masses: (1) `|D(a-b)| <= C/S^2 + o(1)`, `|D(Z-z)| = O(eps)`; the two-sided (4)
  `0 < c_0 <= |d alpha / d phi| <= C_0` at fixed `a, Z`. This is H27's derivative bound.
- **note 27.** The return-code tower: after a setup trip, any symbol sequence is realised with
  trip `k` peaking in `[4^{n_k} R_0, 2 * 4^{n_k} R_0]`; every trip returns; all distances stay
  above `1/1000`. It rests on note 26 and the two passages of note 24. Section 2 gives the count
  only as "**at least** `c (eps u)^(-3/2)`".

So the chain 23 -> 24 -> 25/26 -> 27 is a program-input reduction. The bit that separates
"some later symbol is 0" from "no later symbol is 0" lives in an input program, never in a
finite rational. That is the finite-prefix obstruction (the program's
`two_codes_agreeing_on_a_finite_prefix_can_differ_later`).

## 3. `count_upper_bound`, discharged

Exact statement (the t3 program): the number of admissible integers (children) per symbol is
at most `A (eps u)^(-3/2)`.

**The band.** Note 27 section 2: the matching condition is

    Q = (eps u)^(3/2) [alpha_out - alpha_in] = 2 pi k (eps u)^(3/2),   k integral,

with `Q = 2P(s) + o(1)`, `s` in the band `[3/5, 4/5]`, and `P(s) = pi (2s)^(-3/2)`. Each
integer `k` whose right side lands in a closed interval `J` strictly inside the range of `2P`
gives one solution, hence one child. So the children are the integers `k` with
`2 pi k x` in `J`, where `x = (eps u)^(3/2)`. (**Reading join J-mod.**)

**The band lies inside `(0, 1)`.** `2P(s) = 2 pi (2s)^(-3/2)` is strictly decreasing, so on
`3/5 <= s <= 4/5` its image is `[2 pi (5/8)^(3/2), 2 pi (5/6)^(3/2)]`. Divided by `2 pi`:

    k x in [(5/8)^(3/2), (5/6)^(3/2)] subset (0, 1),
    since (5/8)^(3/2) > 0 and (5/6)^(3/2) < 5/6 < 1.

Both endpoint facts are exact, checked in the program
(`the_range_of_two_P_lies_in_the_unit_band`). The monotonicity of `2P` in `s` is the hand part
of J-mod. (`x <= 1`, since `eps u <= 1` in the chosen regime.)

**The count.** Distinct integers in a half-open band of width `w` number at most `w + 1`
(**hand join J-band**, an elementary pigeonhole: the spread of `n` distinct integers is at
least `n - 1`). Here the band has width `< 1`, so if the children are `n` distinct integers
with `k x` in `(0, 1)`:

    (n - 1) x <= (k_hi - k_lo) x < 1,   so   n x < 1 + x <= 2.

This is the theorem `the_child_count_is_at_most_two_over_the_band_width`; the program proves
the arithmetic by combining the given facts. Hence `n < 2 / x = 2 (eps u)^(-3/2)`. So **A = 2
works**, and the sharp constant is `A = (5/6)^(3/2) - (5/8)^(3/2) + 1 < 2` (checked:
`the_count_constant_A_is_below_two`), matching the first pass's value.

**What is now shown and what is not.** The order bound `A (eps u)^(-3/2)` with a fixed `A` is
discharged, conditional on the two named hand joins J-mod (the children are those integers —
note 27 section 2) and J-band (the pigeonhole). Note 27 states only the lower bound, so the
upper bound is not in the notes; it is elementary from the model. This does **not** decide
(RED) and does not touch the two cores. The name `count_upper_bound` no longer appears in
`--sorries`.

**What is left of it.** The t3 Remark 4 uses the count through the product `A B u` (kept
fraction). The count fixes `A < 2`; `B` is the relative-length constant of note 23 section 5 and
is **not** fixed by the notes (their constants "may depend on `beta`"). So the residual
effective quantity is the single constant `B`, not the count. Section 4 locates where it
matters.

## 4. `alekseev_measure_zero`, removed from the load-bearing set

Exact statement (AL): oscillatory motions form a Lebesgue-null set (Alekseev 1969).

**It is not load-bearing.** In the t3 leaf, AL appears in exactly one place, **Remark 5**. No
proposition uses it: Prop 1 (no hypothesis), Prop 2 (J1), Prop 3 (J1), and Remarks 1, 2, 3, 4,
6 do not. Remark 5's own first step (null `=>` `O` has empty interior) is valid, but its
follow-on step (from "empty interior and null" to "no rational point, by counting") is
separately corrected as false: a null set can contain every rational point unless it is
non-open, and `O` is dense in itself ([r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md)).
So AL supports nothing on the path to (RED) or to T3 coverage. It is kept named for the record
only, and it is not one of the four load-bearing `sorry`s.

**The measure-zero remark, sharpened.** Note 27 gives each child length at most `B e u`
relative to the parent, `e = (eps u)^(3/2)`, `u = beta / 4^n`, and "the upper bound can be taken
below 1/2" (its section 3). Call this **J-null**.

- For a **fixed** code `c` (the object the reduction produces), the nested intervals satisfy
  `|I_n| <= |I_0| prod_{j<=n} (B e_j u_j)`, where the factor at step `j` is the relative child
  length for the chosen symbol `n_j`: `B e_j u_j = B (eps u_j)^(3/2) u_j` with `u_j = beta / 4^{n_j}`.
  By J-null every factor is below `1/2`, so `|I_n| <= |I_0| 2^{-n} -> 0` and `T(c)` is a single
  point (measure zero). This uses **only J-null**, not the count and not AL.
- For the **whole** limit set (the note-27 family, a Sitnikov-type `O` candidate), the depth-`n`
  measure is at most `prod_{j<=n} (A B u_j)`, and the largest factor is at the symbol `n_j = 0`,
  `A B u_j = A B beta`. So its nullity needs the depth-`0` kept fraction `< 1`, i.e.
  `A B beta < 1`, i.e. `B beta < 1/2` (since `A < 2`). **This is the precise, single place the
  count's effective side enters**, and it reduces to the constant `B`, which the notes do not
  bound. (For every later level `u_j -> 0`, so those factors are `< 1` for free.)

So the first pass's "the OPEN content is the effective product inequality `A B u <= 1/2`" is
sharpened here: the count `A < 2` is discharged, the fixed-code nullity needs no count, and the
whole-family nullity needs only `B beta < 1/2` on the single note-23 constant `B`. None of this
is needed by (RED); it is the Alekseev/EX side.

## 5. The two cores, and the two kept source sorries

### 5.1 `flow_computable_on_X` (J1) — reduced to a companion leaf

J1: one program `F` with `F(x,t,n)` a rational within `2^-n` of `size(x,t)` for every rational
`x` in `X`. Notes 23-26 do not bear on it. The companion leaf
[r2-g9-t3-flow-computable](r2-g9-t3-flow-computable.md) proves it from a finder over validated
Taylor chains, conditional on six textbook `sorry`s (Taylor recurrence, Picard containment,
interval enclosure, blow-up alternative, linear uniqueness, a width recursion). Kept named.

### 5.2 `note27_tower` (H27) — the source hand proof, read, kept

H27: note 27 sections 1-4 — the tower of graphs, the two-sided derivative bound, two children
per symbol. Read against notes 23-26 this session, the t3 statement matches the notes: note 24
sections 5-6 give the graph and the two passages; note 26 sections 1-4 give (1) and the
two-sided (4) as the turning radius grows; note 23 section 6 gives the escape branch; note 27
assembles the tower. The estimates are a long hand proof with existential constants; I do
**not** re-derive them. Kept named, and it is what notes 23-27 actually claim.

### 5.3 `rational_point_on_the_limit_set` (EX) — open

EX: some rational start in `X` is in `O`. Necessary for (RED) by t3 Prop 3(a). Notes 23-26 and
27 give real (program-input) starts and rational neighbours of a bounded parameter (note 24
section 7), but no rational start on the unbounded-return limit set. Note 24: "we have no proof
that any bounded parameter is rational" and "the exact rational decision problem remains open".
Note 5 section 2b (quoted): no reason known for or against. Open.

### 5.4 `programmable_rational_tails` (TAIL = UM) — open

TAIL: the flow itself runs `M` from finite rational data after the total computable `f` has
stopped (the `UM` of [r2-g9-t3-hardness-or-collapse](r2-g9-t3-hardness-or-collapse.md) section 2).
Notes 23-26 shift along a code read from a parameter; the code is supplied by an input program,
symbol by symbol, for ever (note 27 section 4). A rational is a finite object fixing finitely
many leading symbols, so it cannot hold the running bit (the exact finite model is in the
program). To move the reduction to fractions, the flow would have to **be** a universal machine
driven by finite rational data and kept in `X`. Open; the interface to the H fleet (the
all-time margin that would keep such an orbit in `X`) is left to that fleet.

## 6. The note-39 Lam constant: `2^171` is computability, not use

The Lam covector of the O-side test (note 39 estimate 1; sibling
[r2-g8-o-n39-explicit-const](r2-g8-o-n39-explicit-const.md)) is bounded by an explicit
`C(E,L,d)`. Its region-II part freezes `K_xi = K_zeta = 2^171` from a crude Gronwall step on
`M/16 <= r <= M`: coefficient `a = (41/20) 16^3 = 41984/5 <= 8400`, `omega = 92`,
`omega s = 92 (6/5) = 552/5`, and `e^110.4 <= 2^161`, giving `K_xi = K_zeta = 2^171`.

Recorded as the task asks. `2^171` is an **exact integer**
(`2993155353253689176481146537402947624255349848014848`, about `3 * 10^51`) and so a witness
that `C` is a **computable rational**. It is **not usable**: no O validator can run with a
constant of that size. The sibling [b4-o-oscillatory-cycle-n39](b4-o-oscillatory-cycle-n39.md)
section 3 replaces the crude freeze by a variable-coefficient bound: exponent
`(36/25)(73/100)(21/5) = 13797/3125 = 4.41504 < 4.42`, `e^... < 83`, giving `K_xi < 2^25` and
`K_zeta < 2^20` (its looser round-up is `2^26`, `2^21`). Even that is not runnable until the
single numerical input — the Kepler derivative constants `kappa_0..kappa_3, omega_1` on the
compact Kepler set (item S2 of `r2-g8-o-n39-explicit-const` section 6) — is evaluated. The
program checks the scalar steps both ways: `the_two_to_the_171_constant_is_exact`,
`the_crude_freeze_scalar_steps`, `the_improved_bound_arithmetic`. So note 39 supplies
**computability of a constant, not a usable constant**. Nothing in the four remaining sorries
rests on `2^171`; the O-side evidence rests on it only as a computability witness.

## 7. The finite-prefix obstruction behind (TAIL)

`two_codes_agreeing_on_a_finite_prefix_can_differ_later` models the obstruction exactly: for
every `N`, the codes `1^N 0` (halts) and `1^{N+1}` (runs on) agree on the first `N` symbols
and have opposite fate. So the running bit is not a function of any finite prefix, and a
rational — a finite object — cannot encode it. The flow must run the machine, not shift along a
tape. This is why notes 23-26 give program-input hardness and not rational hardness, and why
(TAIL) is the right name for the missing step.

## 8. Joins made by reading (no program checks them)

| Join | Statement | Source |
| --- | --- | --- |
| J1 | `size(x,t)` is a computable real for a rational `x` in `X` (sorry) | reduced in `r2-g9-t3-flow-computable` |
| H27 | note 27 sections 1-4: tower, derivative bound (1)/(4), two children (sorry) | note 27, from notes 23-26 |
| J-mod | the children are the integers `k` with `2 pi k x` in the range of `2P` on `s` in `[3/5,4/5]`, and `2P` is decreasing | note 27 section 2 |
| J-band | distinct integers in a band of width `w` number at most `w + 1` | elementary pigeonhole (hand) |
| J-null | each child length is at most `B e u` relative to the parent, `< 1/2` for all `n` | note 27 section 3 |
| J-23 | the C^1 phase and slow-coordinate control over a flight, no growth with duration | note 23 sections 3-5 |
| J-24 | the Cantor set and the rational neighbours on the same launch curve | note 24 sections 5-7 |
| J-25 | the return-to-escape crossing; the program-input reduction | note 25 sections 1, 3 |
| J-26 | the uniform bound (1) and the two-sided bound (4) as `M -> infinity` | note 26 sections 1, 4 |
| J-27 | the tower and the "at least `c (eps u)^(-3/2)`" count | note 27 sections 1-4 |
| J-39 | the note-39 estimate-1 constant and the flux argument | note 39 sections 1-3 |
| J-EX, J-TAIL | the two open cores | notes 23-27, read; no rational reduction |

## 9. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-source-halting.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-source-halting.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-source-halting.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-source-halting.chem.py
```

Exact results. The first prints
`b4-x-integration-source-halting: re-audited; count discharged.` and the line
`not finished (13 theorems; resting 4 on sorry, 1 on assumptions)`, exit 0. `--sorries` lists
exactly four: `flow_computable_on_X`, `note27_tower`, `rational_point_on_the_limit_set`,
`programmable_rational_tails`. The one "on assumptions" is the `given` block of
`the_child_count_is_at_most_two_over_the_band_width` (the band facts and the integer spread,
joins J-mod and J-band). `ruff check` and `ruff format --check` pass. No float literal and no
float run is used; the two `sqrt` endpoint values are decided by their error bounds, not
guessed (`chemlean --evidence` reports `the_range_of_two_P_lies_in_the_unit_band` and
`the_count_constant_A_is_below_two` as "rests on nothing but its own numbers"). `pytest` and
`--sorries` on `general_theorem.chem.py` belong to the final judge. Nothing here modifies
chemlean or any old leaf; no other file is written.

## 10. What this does and does not do

**Shown.** The count bound `A (eps u)^(-3/2)` with a fixed `A < 2` is discharged from note 27's
model (the two named hand joins J-mod and J-band); its band endpoint facts and arithmetic are
exact program theorems. AL is not load-bearing for any proposition of t3 or for (RED), and is
removed. The fixed-code nullity needs only note 27's relative-length bound; the whole-family
nullity reduces to the single constant `B`. The `2^171` Lam constant is exact and enormous:
computability, not use. The source reading: notes 23-26 and 27 give a halting reduction for
program inputs only.

**Kept open (four named `sorry`s).** J1 (reduced to a companion leaf); H27 (source hand proof);
EX and TAIL (the two cores). Plus the one `given` of the count theorem.

**Not done.** No rational start is decided. No node is closed. (RED) is neither proved nor
refuted. The effective constant `B` of note 23 section 5 is not bounded by the notes. The four
sorries are exactly the non-count, non-AL part of the t3 six, now read against notes 23-26 and
39; none is discharged by the sources.
