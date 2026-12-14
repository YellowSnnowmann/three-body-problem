# h6-shared-join-30-h-j-trig: the exact trig cluster, proved once

Shared join **30** of the H cluster: the elementary trigonometric identities that the consumer
carried as the read join J-TRIG. It closes, once, the cluster

    cos 0 = 1,  cos pi = -1,  cos(pi + x) = -cos x,  sin 2 phi = 2 sin phi cos phi,

and the expansion of the bracket

    B(lam_0) = cos 2(lam_0 + A) - cos 2 lam_0 = (cA - 1) cos 2 lam_0 - sA sin 2 lam_0,

with `cA = cos 2A`, `sA = sin 2A`, and hence `B(0) = cA - 1`, `B(pi/2) = 1 - cA` and
`amplitude^2 = 2 - 2 cA`. Here `A` is the advance and `lam_0` the free inner phase.

Program: [h6-shared-join-30-h-j-trig.chem.py](h6-shared-join-30-h-j-trig.chem.py). It checks the
algebraic consequences for every case (polynomial identities in the unknowns) and the trig
identities at exact rational turns.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no join made only by reading, and no open reduction. The
cluster is no longer a read join: it is a theorem with a written proof. The base is the standard
power-series construction of `cos` and `sin` (Appendix A), stated and proved from the series
rather than quoted from a source. Chemlean cannot check real analysis, so by
[H-CLOSURE](H-CLOSURE.md) that analysis base bars strict closure, exactly as it bars
[h6-shared-join-6-h-real-slice-identity](h6-shared-join-6-h-real-slice-identity.md). No second
agent has rechecked this leaf; that recheck is owed by the tree, not by this file.

## The shared statement

Let `A, lam_0` be real, `cA = cos 2A`, `sA = sin 2A`, `c0 = cos 2 lam_0`, `s0 = sin 2 lam_0`.
Then, with `cos` and `sin` the usual real functions:

    (T1)   cos 0 = 1,   sin 0 = 0,
    (T2)   cos pi = -1,  sin pi = 0,
    (T3)   cos(pi + x) = -cos x          for every real x,
    (T4)   sin 2 phi = 2 sin phi cos phi for every real phi,
    (T5)   cos 2 phi = cos^2 phi - sin^2 phi,
    (T6)   cos^2 x + sin^2 x = 1,
    (T7)   B(lam_0) := cos 2(lam_0 + A) - cos 2 lam_0 = (cA - 1) c0 - sA s0,
    (T8)   B(0) = cA - 1,   B(pi/2) = 1 - cA,
    (T9)   amplitude^2 := max_{lam_0} B(lam_0)^2 = (cA - 1)^2 + sA^2 = 2 - 2 cA,
    (T10)  1 - cos 2A = 2 sin^2 A.

`amplitude` is `max |B| = sqrt(2 - 2 cA)`; `lam_0` ranges freely, so `(c0, s0)` ranges over the
unit circle. `(T1)`-`(T6)` are the elementary identities; `(T7)`-`(T10)` are their consequences.
Nothing here uses the dynamics of the consumer; `A` and `lam_0` are arbitrary reals.

## Consumers

Only one consumer is listed in the task.

* **h4-k4-cnew-physical-per-circuit-impossible**
  ([file](h4-k4-cnew-physical-per-circuit-impossible.md)) and its
  ([program](h4-k4-cnew-physical-per-circuit-impossible.chem.py)), **read in full**. The task
  names sections 3 and 9. The places that use the cluster are:
  - section 3, (3.1) and (3.2): `B(0) = cos 2A - cos 0 = cA - 1` and
    `B(pi/2) = cos(pi + 2A) - cos pi = -cA + 1 = 1 - cA`, using `cos 0 = 1`, `cos pi = -1`,
    `cos(pi + x) = -cos x`. These are `(T1)`, `(T2)`, `(T3)`, `(T8)`.
  - section 3, the `lam_0`-dependence: "the addition formula gives
    `B = (cA - 1) c0 - sA s0`", and "its amplitude squared on `c0^2 + s0^2 = 1` is
    `(cA - 1)^2 + sA^2 = 2 - 2 cA`". These are `(T6)`, `(T7)`, `(T9)`.
  - section 3, the quarter turn: `cA = -1`, so `1 - cos 2A = 2` and `|B| = 2`. This is `(T9)`.
  - section 9: `rho_A = 1 - cos 2A = 2 sin^2 A`. This is `(T10)`.
  - section 5: `J = C0 B` and `J(0) = -2 C0`, `J(pi/2) = +2 C0` at a quarter turn; these are
    `(T8)` at `cA = -1`.
  - the program: `nondegenerate_advance_gives_both_signs_of_the_bracket` and
    `the_lam0_dependence_vanishes_exactly_at_a_multiple_of_pi` take `cA = cos 2A` as an unknown
    and check only the sign and amplitude algebra. They consume the *values* `(T8)`, `(T9)`;
    this file supplies them.
  The consumer's record of J-TRIG (its "Joins made by reading", J-TRIG) lists exactly
  `cos 0 = 1`, `cos pi = -1`, `cos(pi + x) = -cos x`, `sin 2 phi = 2 sin phi cos phi`; all four
  are `(T1)`-`(T4)` here. The other two identities the task names, `(T7)` and `(T9)`, are the
  section-3 consequences the consumer derived from them.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full**, all sections, the joins list, and the checks. Sections 3, 5 and 9 are the
  places that use the cluster.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read**, the block "The bracket `B = cos 2 lam_1 - cos 2 lam_0` and its two exact phases" and
  the theorems named above (program lines 104 to 165).
* [h6-shared-join-6-h-real-slice-identity](h6-shared-join-6-h-real-slice-identity.md): **read**
  the status and strict-closure sections, for the convention that a leaf with a standard
  analysis base reports `proved` and not strictly closed.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule (section 1 and the rule at the
  top).
* chemlean's `docs/specs/language.md` (the words `unknown`, `given`, `show`, `turn`, `sin`,
  `cos`) and the source of `turn` and of `cos`/`sin`: **read**, to know that `turn(s)` is exact
  and `cos`/`sin` of a non-turn are inexact. No outside paper, no textbook, no float run.

## Joins made by reading

None. The cluster is not taken from another leaf or note. The single base is the real-analytic
development of `cos` and `sin` in Appendix A, proved there from their power series; it is
recalled, not looked up, and it is the same kind of analysis base the tree already carries (the
real-slice leaf's B1). Nothing below presupposes a result of another file.

## A. The analytic base: `cos` and `sin` from their power series

This appendix proves the base `(T1)`-`(T6)` and the endpoint values `(T2)` for every real angle,
in particular at `pi`. It is self-contained: it uses only the convergence and differentiation of
power series, the intermediate value theorem, and the definition of `pi` below.

### A.1 The definitions

For real `x` set

    C(x) = sum_{n>=0} (-1)^n x^{2n} / (2n)!,     S(x) = sum_{n>=0} (-1)^n x^{2n+1} / (2n+1)!.

Both series converge absolutely for every `x`: the ratio of consecutive term magnitudes tends to
`x^2/((2n+1)(2n+2)) -> 0`. So `C` and `S` are smooth, and a power series may be differentiated
term by term inside its radius of convergence (which is infinite here):

    C'(x) = -S(x),     S'(x) = C(x).

Directly from the constant terms, `C(0) = 1` and `S(0) = 0`, which is `(T1)`. From the series,
`C` is even and `S` is odd: `C(-x) = C(x)`, `S(-x) = -S(x)`.

### A.2 The Pythagorean identity `(T6)`

Proved at the end of A.3 from the addition formula with `y = -x`. (We prove the addition
formula first and read `(T6)` off it, so there is no circularity.)

### A.3 The addition formulas

Fix a real `y` and define, for real `x`,

    G(x) = C(x + y) - C(x) C(y) + S(x) S(y),
    H(x) = S(x + y) - S(x) C(y) - C(x) S(y).

Differentiate with the chain rule and `C' = -S`, `S' = C`:

    G'(x) = -S(x + y) + S(x) C(y) + C(x) S(y) = -H(x),
    H'(x) =  C(x + y) - C(x) C(y) + S(x) S(y) =  G(x).

Hence `(G^2 + H^2)' = 2 G G' + 2 H H' = 2 G (-H) + 2 H (G) = 0`, so `G^2 + H^2` is the constant
`G(0)^2 + H(0)^2`. At `x = 0`, using `C(0) = 1`, `S(0) = 0`,

    G(0) = C(y) - C(0) C(y) + S(0) S(y) = C(y) - C(y) = 0,
    H(0) = S(y) - S(0) C(y) - C(0) S(y) = S(y) - S(y) = 0.

So `G^2 + H^2 = 0`, and a sum of squares vanishes only if both vanish: `G(x) = H(x) = 0` for all
`x`. Therefore, for all real `x, y`,

    (B2a)   C(x + y) = C(x) C(y) - S(x) S(y),
    (B2b)   S(x + y) = S(x) C(y) + C(x) S(y).

**`(T6)`.** Put `y = -x` in (B2a): `C(0) = C(x) C(-x) - S(x) S(-x) = C(x)^2 + S(x)^2`, using
parity. Since `C(0) = 1`, `cos^2 x + sin^2 x = 1`.

### A.4 The double-angle formulas `(T4)`, `(T5)`

Put `y = x` in (B2a), (B2b):

    (T5)  C(2x) = C(x)^2 - S(x)^2,        (T4)  S(2x) = 2 S(x) C(x).

`(T5)` is `(T4)`'s companion; the task's `sin 2 phi = 2 sin phi cos phi` is `(T4)`. Also
`C(2x) = 2 C(x)^2 - 1 = 1 - 2 S(x)^2` by `(T6)`.

### A.5 The number `pi`, and the endpoint values `(T2)`

`C(0) = 1 > 0`. At `x = 2` write `C(2) = 1 + T` with
`T = sum_{n>=1} (-1)^n a_n`, `a_n = 2^{2n}/(2n)!`. The magnitudes `a_1 = 2 > a_2 = 2/3 >
a_3 = 4/45 > ...` decrease to `0`, so the alternating tail `T` lies between its first partial
sum `-a_1 = -2` and `-a_1 + a_2 = -4/3`. Hence `C(2)` lies between `-1` and `-1/3`; in
particular `C(2) < 0`. By the intermediate value theorem `C` has a zero in `(0, 2)`. Let `c` be the **least positive zero** of
`C` (it exists: the zero set is nonempty, closed, and bounded below by `0`). Define

    pi := 2 c.

This is the usual `pi`: it is twice the first positive zero of the cosine. By definition
`C(pi/2) = C(c) = 0`, and `(T6)` at `c` gives `S(c)^2 = 1`. Then, by `(T5)` and `(T4)` at `x = c`,

    cos pi = C(2c) = C(c)^2 - S(c)^2 = 0 - 1 = -1,
    sin pi = S(2c) = 2 S(c) C(c) = 0.

Together with `C(0) = 1`, `S(0) = 0`, this is `(T2)` and completes `(T1)`. The sign of `S(c)`
(equivalently `sin(pi/2) = +1`) is not needed anywhere below.

### A.6 The shift `(T3)`

Put `y = pi` in (B2a): `cos(pi + x) = C(pi) C(x) - S(pi) S(x) = (-1) C(x) - 0 = -C(x)`. This is
`(T3)` for every real `x`.

The base `(T1)`-`(T6)` and `(T2)` is now proved, not read.

## B. The bracket identity `(T7)`

Write `c0 = cos 2 lam_0`, `s0 = sin 2 lam_0`, `cA = cos 2A`, `sA = sin 2A`. By (B2a) with
`x = 2A`, `y = 2 lam_0`,

    cos 2(lam_0 + A) = C(2 lam_0 + 2A) = C(2 lam_0) C(2A) - S(2 lam_0) S(2A) = c0 cA - s0 sA.

Subtract `cos 2 lam_0 = c0`:

    B(lam_0) = c0 cA - s0 sA - c0 = (cA - 1) c0 - sA s0.                                        (T7)

Also `(T6)` at `2 lam_0` gives `c0^2 + s0^2 = 1`, and at `2A` gives `cA^2 + sA^2 = 1`. Program
`the_bracket_expands_to_the_addition_value` checks the rearrangement for independent unknowns.

## C. The two exact phases `(T8)`

At `lam_0 = 0`: `2 lam_0 = 0`, so `c0 = cos 0 = 1` and `s0 = sin 0 = 0` by `(T1)`. Then

    B(0) = (cA - 1) * 1 - sA * 0 = cA - 1.

At `lam_0 = pi/2`: `2 lam_0 = pi`, so `c0 = cos pi = -1` and `s0 = sin pi = 0` by `(T2)`. Then

    B(pi/2) = (cA - 1) * (-1) - sA * 0 = 1 - cA.

The second value also follows directly from `(T3)`: `B(pi/2) = cos(pi + 2A) - cos pi = -cA + 1`.
Program `the_bracket_at_zero_is_cA_minus_one` and
`the_bracket_at_the_half_turn_is_one_minus_cA` check both rearrangements for independent
unknowns, so every `cA, sA` is covered.

## D. The amplitude `(T9)`

By `(T7)`, `B(lam_0) = alpha c0 - beta s0` with `alpha = cA - 1`, `beta = sA`, and
`c0^2 + s0^2 = 1`. For any real `alpha, beta, c0, s0` with `c0^2 + s0^2 = 1`,

    (alpha c0 - beta s0)^2 + (alpha s0 + beta c0)^2 = alpha^2 + beta^2,                        (*)

because the cross terms cancel and each pair gives `(c0^2 + s0^2)`. Since a square is
nonnegative, `(alpha c0 - beta s0)^2 <= alpha^2 + beta^2`, so `|B| <= sqrt(alpha^2 + beta^2)`.
When `R = sqrt(alpha^2 + beta^2) > 0`, the bound is attained at the unit vector
`(c0, s0) = (alpha, -beta)/R`, where the second square in `(*)` vanishes. That unit vector is
`(cos 2 lam_0, sin 2 lam_0)` for some `lam_0`, and `lam_0` ranges freely (the advance `A` is a
function of the slow data and independent of the free inner phase, J-NFLAM of the consumer), so
the maximum is attained. Hence

    amplitude^2 = alpha^2 + beta^2 = (cA - 1)^2 + sA^2 = cA^2 - 2 cA + 1 + sA^2 = 2 - 2 cA,

the last step by `cA^2 + sA^2 = 1`. If `R = 0` then `alpha = beta = 0`, `B` is identically `0`,
and `2 - 2 cA = 0`; the formula still holds.

Program: `the_bracket_bound_is_a_square_identity` checks `(*)` for independent unknowns;
`the_bracket_is_at_most_the_amplitude` checks the inequality; and
`the_amplitude_squared_is_two_minus_two_cA` checks `(cA - 1)^2 + sA^2 = 2 - 2 cA` under
`cA^2 + sA^2 = 1`, for every case.

## E. The half-angle form `(T10)`

`(T5)` read backwards with `(T6)` gives `cos 2A = 1 - 2 sin^2 A`, i.e. `1 - cos 2A = 2 sin^2 A`.
Program `the_half_angle_form_is_two_sine_squared` checks it with `ca = cos A`, `sa = sin A`,
`ca^2 + sa^2 = 1`, and the expression `1 - (ca^2 - sa^2) = 2 sa^2`. The consumer's section 9
uses exactly `rho_A = 1 - cos 2A = 2 sin^2 A`.

## F. How the consumer's instances are covered

| Consumer place | Identity used | Clause here |
| --- | --- | --- |
| section 3, (3.1) `B(0) = cA - 1` | `cos 0 = 1` | `(T1)`, `(T8)` |
| section 3, (3.2) `B(pi/2) = 1 - cA` | `cos pi = -1`, `cos(pi + x) = -cos x` | `(T2)`, `(T3)`, `(T8)` |
| section 3, `B = (cA-1) c0 - sA s0` | addition formula | `(T7)` |
| section 3, `amplitude^2 = 2 - 2 cA` | `c0^2 + s0^2 = 1`, `cA^2 + sA^2 = 1` | `(T6)`, `(T9)` |
| section 3, quarter turn `cA = -1`, `|B| = 2` | `(T9)` at `cA = -1` | `(T9)` |
| section 5, `J(0) = -2 C0`, `J(pi/2) = +2 C0` | `(T8)` at `cA = -1` | `(T8)` |
| section 9, `rho_A = 1 - cos 2A = 2 sin^2 A` | double angle | `(T4)`, `(T10)` |
| program `nondegenerate_advance_gives_both_signs_of_the_bracket` | `B(0) < 0 < B(pi/2)` if `cA < 1` | `(T8)` |
| program `the_lam0_dependence_vanishes_exactly_at_a_multiple_of_pi` | `(cA-1)^2 + sA^2 = 2 - 2cA` | `(T9)` |

Every place the task names (sections 3 and 9) and every place the consumer's program uses is
covered by one of the clauses. No case is dropped: `A` and `lam_0` are arbitrary reals, the
endpoint identities hold for every real `x` (`(T3)`), and the amplitude bound holds for every
`c0, s0` on the unit circle.

## G. What is not claimed

* This file proves no dynamics. It does not prove J-NFLAM (that `A` is independent of `lam_0`
  and `lam_0` is free); the consumer already carries that join, and only its "`lam_0` ranges
  freely" clause is used in section D to say the amplitude is attained.
* It does not prove the section shift (S-SHIFT) or the rows (S-ROWS). The consumer's
  impossibility keeps those `sorry`s; this leaf removes only J-TRIG.
* It does not make the consumer strictly closed. Its other inputs are untouched.
* No float is used. The exact-instance checks in the program are `turn(s)`, exact algebraic
  numbers, not decimals.

## H. What bars strict closure

Two things, both owned by the tree, not by the statement:

1. **The analysis base.** The proof of `cos`, `sin` and their addition formulas in Appendix A is
   real analysis (power series, term-by-term differentiation, the intermediate value theorem).
   It is written out, not read, but chemlean cannot check it. By the strict-closure rule of
   [H-CLOSURE](H-CLOSURE.md) this is a standard analysis base and bars strict closure, as it does
   for [h6-shared-join-6-h-real-slice-identity](h6-shared-join-6-h-real-slice-identity.md).
2. **The second-agent recheck.** The strict rule asks for an independent second agent on every
   node; this pass is one agent and does not claim it.

The join itself is discharged: it is no longer a read join but a theorem with a complete written
proof, and the parts the consumer's program actually consumes are checked exactly for every case
by the companion program.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-30-h-j-trig.chem.py
    # ok (13 theorems; resting 5 on assumptions), exit 0

    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-30-h-j-trig.chem.py
    # ok (13 theorems; resting 5 on assumptions), exit 0; no sorry listed

    uv run ruff check three_bodies/leaves/h6-shared-join-30-h-j-trig.chem.py
    # All checks passed!, exit 0

    uv run ruff format --check three_bodies/leaves/h6-shared-join-30-h-j-trig.chem.py
    # 1 file already formatted, exit 0

The five "resting on assumptions" are the `with given` proofs of the algebraic consequences: the
amplitude identity, the square identity, the amplitude bound, the quarter-turn value, and the
half-angle form, each with its exact sample; the endpoint and rearrangement theorems and the
`turn` spot checks rest on none. `--sorries` on `general_theorem.chem.py` was not run: this leaf edits no file that program
imports. Only the two owned files were written; no other file was edited, and nothing was
committed.
