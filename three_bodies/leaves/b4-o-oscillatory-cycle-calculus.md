# b4-o-oscillatory-cycle-calculus: the cycle calculus behind O1-O3

Serves the O group of `LEAF_B.md` (rows O1, O2, O3): the shared calculus
that every later O lemma uses. It supplies H (the visit estimate on R''),
the non-Zeno time estimate, the peak/binding conversion, and the elementary
hand joins. It does **not** by itself prove O1, O2 or O3: those still need
the existence of the exact rational start and of the infinite itinerary
(see `o7-rational-start-on-the-infinite-orbit.md` and `r2-g8-o-*`).

Program: `b4-o-oscillatory-cycle-calculus.chem.py`. `uv run chemlean` on it
prints `ok (15 theorems; resting 12 on assumptions)` and `--sorries` prints
nothing; that is, the program holds no `sorry`. The program checks the exact
algebra (parts 2, 3, 6 and the constants); the analysis (parts 1, 4, 5) is
proved by hand here.

## Sources and joins

Sources actually opened and read (nothing rests on anything unopened):

* `three_bodies/notes/41-b-matched-limits.md` sections 1, 2, 4. **Read.**
  Used: the Jacobi equations (56), the force bound (57), the acceleration
  bound (58), the speed bound (66), the definition of a visit and its one
  maximum (63-64). Their proofs are note 41's; the one step not
  re-derived is flagged J-force below.
* `three_bodies/notes/37-b-transit.md` section 2. **Read.** Used: the
  perturbation expansion `Y'' = -K Y/R^3 + W` with `|W| <= C/R^4`,
  `C = 3 K nu a^2/(1-a/S)^4` (lines 90-101), and the range (110). Its
  derivation (expand at the pair centre, as in note 15) is not re-derived.
* `three_bodies/notes/38-b-critical-time.md` section 1. **Read.** Used:
  the normalisation, `beta = -F`, and `beta M -> 1` (eq. (2)). Its proof
  is not used; this file gives an explicit two-sided form.
* `three_bodies/notes/39-b-reentry.md` sections 1-2. **Read.** Used: the
  binding and the coordinates `E, beta, Z, alpha` "at the maximum".
* Sibling leaves `o2-visit-peak-time-lower-bound.md`,
  `o6-peaks-diverge-along-cycle.md`, `o7-rational-start-on-the-infinite-orbit.md`.
  **Read.** The named joins J1-J3 of o1/o2, J1-J2 of o6, and Lemma 4 of o7
  are checked here (parts 1, 2, 4, 6).

Joins no program checks, named:

* **J-force.** The visit estimate `-2/R^2 <= R'' <= -1/(2R^2)` is derived
  below from the Jacobi identity (★) together with `|W| <= C/R^4` of note 37
  section 2 and the smallness `H^2/S + C/S^2 < 1/2` of note 41 section 1.
  The bound on `W` itself (the third-body expansion) is a read-only join:
  it is note 37's, not re-derived here.
* **J-beta.** The Beta integral value `pi/2` and the remainder bound
  `G(y) <= (2 sqrt2/3) y^(3/2)` are complete hand proofs (parts 3 and 4).
  They are not joins.
* **J-const.** Carrying the positive constants `pi` and `sqrt2` through the
  duration bound, and the monotonicity of `x -> x^(3/2)`, are hand steps.
  The pure-rational skeleton is checked in the program (lemmas 4-5 there).
* **J-int.** The integrality of `a q - b p` is a complete hand proof
  (part 6). Not a join.
* **J-ODE.** A solution with a global gap floor exists and is `C^1` for all
  `t >= 0` (the right side is smooth where gaps are positive and a floor
  prevents blow-up). Standard ODE; also o1 join J3.

## Setting and normalisation

Units with `G` times total mass equal to one, as in note 41. Jacobi
variables: `q, u` the pair displacement and velocity; `Y, V` the third body
relative to the pair centre; `r = |q|`, `R = |Y|`, `e = Y/R`, `v = R'`,
`h = Y x V`. Fix a level with energy `E < 0`. Choose `a > P/(-E)` with `P`
the sum of `G m_i m_j`, and `H` a bound on `|h|` valid whenever the pair is
nearest (note 41 section 1). Take the section radius `S` so large that

    S > 4a,   S > initial diameter,   H^2/S + C/S^2 < 1/2,   C = 3 a^2/(1-a/S)^4.

The last is `2 H^2 < S` once `C/S^2 < 1/2 - H^2/S`. **A visit** (note 41)
is a connected time interval with a fixed strictly nearest pair and `R > S`;
it has one maximum, at radius `M >= S`. On its closure `R >= S`, `|h| < H`.

## 1. The visit estimate (supplies H of o2)

The outer equation (note 41 (56), note 37 (93)) is

    Y'' = -e/R^2 + W,        |W| <= C/R^4.                                      (1)

Differentiate `R^2 = Y . Y`: `v = R' = e . Y'`. Then

    R'' = (|Y'|^2 - v^2)/R + e . Y'' = |Y_perp'|^2/R + e . Y'',

and `|Y_perp'| = |h|/R` because the tangential outer speed is `|h|/R`.
With `e . Y'' = -1/R^2 + e . W` this is the identity

    R'' = -1/R^2 + e . W + h^2/R^3.                                            (★)

*Upper bound.* `|e . W| <= |W| <= C/R^4`. On the visit `R >= S`, `|h| < H`,
so

    R'' <= -1/R^2 + C/R^4 + h^2/R^3 <= -1/R^2 + (C/S^2 + H^2/S) / R^2
        <  -1/R^2 + (1/2) / R^2 = -1/(2R^2).

*Lower bound.* `R'' >= -1/R^2 - C/R^4 >= -1/R^2 - (C/S^2)/R^2`. Since
`C/S^2 < 1/2 < 1`, the right side exceeds `-2/R^2`.

Hence on every visit

    -2/R^2 <= R'' <= -1/(2R^2).                                                 (2)

This is H of `o2-visit-peak-time-lower-bound.md`, re-derived here from (1).
Only `|W| <= C/R^4` is taken from the dynamics (J-force); note 37 section 2
derives (2) directly with `K = 1` and its `j_- , j_+` conditions, which are
the same two inequalities `H^2/S < 1/2`, `C/S^2 < 1/2` used above.

Two consequences used constantly. First, `R'' < 0`, so `R'` is strictly
decreasing and `R` is strictly concave on a visit; with `R = S` at both
ends and `R > S` inside there is exactly **one** maximum (o1 join J2, o6
"one maximum"). Second, o2's inequality (E) follows by integrating (2) from
the maximum: with `J(R)^2 = 1/R - 1/M`,

    J(R)^2 <= v(R)^2 <= 4 J(R)^2,     i.e.   v^2 <= 4/R.                       (3)

## 2. The peak/binding identity and the sandwich

At the maximum (`R' = 0`) the outer speed is all tangential: `|V| = |h|/M`.
The outer specific Kepler energy at the turn is `|V|^2/2 - 1/M =
h^2/(2M^2) - 1/M`. Define the **binding** as its negative (note 38 section 1,
note 39 section 1; o6 join J1):

    beta = 1/M - h^2/(2 M^2).                                                   (4)

Equivalently, multiplying (4) by `2 M^2`,

    2 beta M^2 = 2 M - h^2.                                                     (5)

The program `the_binding_is_the_flipped_energy` checks that (4) and (5) are
the same statement. (The scaling to note 39's scaled units, in which the
binding is `S` times (4), is a hand join; it does not affect the product
`beta M`, since the factors `S` and `1/S` cancel.)

**Proposition 1 (o6 Proposition 1).** On every visit,

    3/4 <= beta M <= 1,     and sharper    1 - H^2/(2M) <= beta M <= 1.

*Proof.* From (5) and `h^2 >= 0`: `beta M^2 <= M`, so `beta M <= 1`
(program `the_binding_is_at_most_one_over_the_peak`).
For the lower bound use `h^2 < H^2 < S/2 <= M/2` (note 41 section 1: the
visit smallness gives `2H^2 < S`; o6 join J2). Then
`2 beta M^2 >= 2M - M/2 = 3M/2`, so `beta M >= 3/4` (program
`the_binding_is_at_least_three_quarters_over_the_peak`). The sharper form
is `beta M = 1 - h^2/(2M) >= 1 - H^2/(2M)` (program
`the_sharper_peak_lower_bound`). QED

**Corollary 2 (choice of binding bound; o6 Corollary 2).** Fix `T > 0` and
put `b0 = 3/(4T)`. Every visit with `0 < beta < b0` has `M > T`.

*Proof.* `4 beta M >= 3 = 4 b0 T > 4 beta T`, so `M > T`
(program `a_small_enough_binding_forces_a_high_peak`). QED

## 3. The Beta integral (o2 hand join 1)

**Lemma 3.** `F(0) = integral_0^1 sqrt(x/(1-x)) dx = pi/2`.

*Proof.* Substitute `x = sin^2(theta)`, `theta` from `0` to `pi/2`. Then
`dx = 2 sin(theta) cos(theta) d(theta)` and `sqrt(x/(1-x)) =
sin(theta)/cos(theta)`, so the integrand times `dx` is `2 sin^2(theta)
d(theta)`. Hence `F(0) = integral_0^(pi/2) 2 sin^2(theta) d(theta)`. Use
`2 sin^2(theta) = 1 - cos(2 theta)`:

    F(0) = integral_0^(pi/2) (1 - cos 2 theta) d theta
         = [theta - sin(2 theta)/2]_0^(pi/2) = pi/2 - 0 = pi/2.   QED

This is exact; no step is a `sorry`. It replaces the "hand join 1" of o2.

## 4. The two-sided visit-duration bounds

Let `T_up` be the time from the visit's start to its maximum. On the ascent
`R` runs once from `S` to `M` and `v > 0`, so `T_up = integral_S^M dR/v(R)`,
an improper integral at `M`. By (3), `1/(2 J) <= 1/v <= 1/J` with
`J = sqrt(1/R - 1/M)`, and `1/J` is integrable at `M`, so the integral
converges (o2 hand join 2, justified here). Therefore

    (1/2) I <= T_up <= I,        I = integral_S^M dR / sqrt(1/R - 1/M).

Put `R = M x`: `I = M^(3/2) F(S/M)` with `F(y) = integral_y^1
sqrt(x/(1-x)) dx`.

**Upper.** `F` is decreasing, so `F(y) <= F(0) = pi/2` (Lemma 3), and

    T_up <= I <= (pi/2) M^(3/2) = c2 M^(3/2),      c2 = pi/2.                   (6)

**Lower.** Write `F(y) = pi/2 - G(y)`, `G(y) = integral_0^y
sqrt(x/(1-x)) dx`.

*Case M >= 2S.* Then `y = S/M <= 1/2`. For `0 <= x <= 1/2`, `1/(1-x) <= 2`,
so `sqrt(x/(1-x)) <= sqrt2 sqrt(x)` and `G(y) <= sqrt2 * (2/3) y^(3/2) =
(2 sqrt2/3) y^(3/2)`. Thus

    I >= (pi/2) M^(3/2) - (2 sqrt2/3) S^(3/2),
    T_up >= I/2 >= (pi/4) M^(3/2) - (sqrt2/3) S^(3/2).

*Case S < M < 2S.* Then `c1 M^(3/2) < (pi/4)(2S)^(3/2) = (pi/4) 2^(3/2)
S^(3/2) = (pi sqrt2/2) S^(3/2) = C0`, so `c1 M^(3/2) - C0 < 0 <= T_up`.

In both cases, with `c1 = pi/4` and `C0 = (pi sqrt2/2) S^(3/2)`,

    c1 M^(3/2) - C0 <= T_up <= c2 M^(3/2).                                     (7)

The identity `(pi/4) 2^(3/2) = pi sqrt2 / 2` is exact
(`the_radical_identity`, `the_radical_identity_squared` in the program), and
`pi > 0` is `pi_lies_between_three_and_four`.

**Descent and duration.** Hypothesis (2) is unchanged under `t -> -t`, so
the descent obeys the same bound. Hence the total duration `D = T_up +
T_down` satisfies

    2 c1 M^(3/2) - 2 C0 <= D <= 2 c2 M^(3/2),
    equivalently    (pi/2) M^(3/2) - 2 C0 <= D <= pi M^(3/2).                   (8)

Since `2 c1 = pi/2` and `2 c2 = pi`, (8) is the task's
`tau >= (pi/2) M^(3/2) - 2 C0` together with the matching upper bound.
Sharper form on `M >= 2S`: `C0` may be replaced by `(sqrt2/3) S^(3/2)`,
because `(sqrt2/3) <= (pi sqrt2/2)` is `pi >= 2/3`, true.

The constant carrying of `pi` and `sqrt2` through (7)-(8) is J-const; the
program checks the rational skeleton (`peak_below_twice_section_is_cubed_
below_eight`, `multiply_an_inequality_by_a_positive`, `a_product_is_
monotone`), and the exact radical identity.

## 5. The o1/o2 joins, checked

* o2 **Hypothesis H** is (2), derived in part 1 (J-force only).
* o2 **join 1** (`F(0) = pi/2`) is Lemma 3, a complete proof.
* o2 **join 2** (change of variable, improper integral at the peak) is
  part 4: the change `R = M x` is exact and `1/J` is integrable at `M`.
* o2 **join 3** (= H) is part 1.
* o1 **J1** (a continuous function on `[0,T]` is bounded; triangle
  inequality): standard; used only in o1, not needed here.
* o1 **J2** (a visit is a connected interval with one maximum): from
  `R'' < 0`, `R` is strictly concave, so (part 1) there is exactly one
  maximum.
* o1 **J3** = J-ODE: global existence and `C^1`.
* o6 **J1** (binding at the peak) is (4); o6 **J2** (visit bounds
  `M >= S`, `h^2 <= H^2`, `S > 2H^2`) is part 1's smallness.

**Non-Zeno (o2 item 3, o1).** From (8), if `M_k -> infinity` then
`D_k >= (pi/2) M_k^(3/2) - 2 C0 -> infinity`. Two visits are disjoint
intervals, and the time between the starts of successive chosen visits is at
least the duration of the first; so the return times have no finite
accumulation point. This is the non-Zeno time estimate the O fleet uses.

## 6. The integrality lemma (o7 Lemma 4)

**Lemma 4.** Let `a/b` and `p/q` be rationals with `b, q > 0` and
`a/b != p/q`. Then `|a/b - p/q| >= 1/(b q)`.

*Proof.* Put `m = a q - b p`. It is a whole number. It is nonzero, because
`a/b = p/q` would give `a q = b p`. A nonzero whole number has absolute
value at least 1: `|m|` is a positive integer, and no positive integer is
below 1 (`0 < m < 1` with `m` a whole number is impossible). Hence
`|m| >= 1`. Now

    |a/b - p/q| = |a q - b p| / (b q) = |m| / (b q) >= 1/(b q).   QED

The program checks only the algebraic reduction
(`distinct_fractions_are_far_apart`): from `(a q - b p)^2 >= 1` it shows
`((a/b - p/q)(b q))^2 >= 1`. The integrality step `|m| >= 1` is the hand
proof above (J-int), so **no arithmetic `sorry` remains** — this discharges
the named `sorry` `nonzero_integer_is_at_least_one` of
`o7-rational-start-on-the-infinite-orbit.chem.py`.

## 7. What is shown, what is not

Shown: the visit estimate (2) (part 1); the peak/binding identity (4)-(5)
and the sandwich `3/4 <= beta M <= 1` with the sharper form (part 2); the
Beta integral `pi/2` (part 3); the two-sided duration bounds (7)-(8),
including `tau >= (pi/2) M^(3/2) - 2 C0` (part 4); every o1/o2/o6 join
(part 5); the integrality lemma (part 6).

Not shown, and not claimed: O1 (that infinitely many returns happen), O2
(that peaks diverge), O3 (that the transitions, including changes of pair,
are valid). Those need the existence of the exact rational start and of the
infinite itinerary (`o7`), and the passage rule (`r2-g8-o-*`). This file is
their shared calculus, not a proof of them.

Interface to the rest of the tree: parts 1-4 give the O-side of M (the
"binding at the peak" conversion o6 uses) and the time lower bound
(non-Zeno) used by o1/o2/o3 and by the H fleet's time estimates. Where an
H-side theorem needs the peak/binding conversion, this file supplies
(4)-(5) and the sandwich; nothing here depends on H.

**Status: proved-conditional.** Every step is shown except the single
read-only join **J-force** (the third-body force bound `|W| <= C/R^4` of
note 37 section 2, taken as the input from the dynamics). With that input,
parts 1-6 are complete, with no `sorry`, no open reduction and no missing
case. `strict_closed = false`, because J-force is a join made by reading.
