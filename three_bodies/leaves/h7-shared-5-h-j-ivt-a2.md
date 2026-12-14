# h7-shared-5-h-j-ivt-a2: a continuous advance of a full turn attains a quarter turn

Shared join **H-J-IVT** of the H cluster. Independent attempt 2 of 3. The exact statement, as the
task gives it:

    A is continuous in e, and an advance spread of length >= c0/p^3 >= 2 pi > pi > 0
    contains a value pi/2 + k pi; so A mod pi attains a quarter turn.

Consumer: [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
section 4 (lines 235 to 256) and section 5, with the reviewer's implicit join **(b)**. The
consumer writes "Since `A` is continuous in `e` (the slow data), `A mod pi` covers all of `[0, pi)`
and attains `pi/2`"; this leaf proves that sentence as a rule of real analysis.

Program: [h7-shared-5-h-j-ivt-a2.chem.py](h7-shared-5-h-j-ivt-a2.chem.py).
`uv run chemlean` on it: `ok (8 theorems; resting 7 on assumptions)`, exit 0; the seven
assumptions are the explicit `given(...)` hypotheses of seven conditional theorems.
`uv run chemlean --sorries`: the same line, no sorry listed, exit 0.
`uv run ruff check` and `uv run ruff format --check`: both clean.

**Status: proved-conditional; `strict_closed = false`.** The implication itself is proved for
every case and every value of the free parameters: both signs of the spread, both endpoint
orders, every real residue `r`, every integer `k`, and attainment at an endpoint as well as in
the interior. There is **no `sorry`, no join made only by reading, no open reduction, and no
missing case**. The label is conditional on the analysis base B0 to B2 of section 8 — the
nested-interval (completeness) property, the floor property of the integers, and sequential
continuity — which is standard analysis that chemlean cannot check, and on the consumer's two
hypotheses (continuity of `A` in `e`, and the spread), which the exact statement supplies and
this leaf does not re-derive. Strict closure is also barred by the independent second-agent
check that [H-CLOSURE](H-CLOSURE.md) requires and a single attempt cannot supply for itself. The
result is not weakened to dodge either bar. This is the same boundary
[h6-shared-join-35-h-j-ivt](h6-shared-join-35-h-j-ivt.md) records for the earlier proof of the
same rule; the proof of record here is different and the instance section corrects two errors of
that leaf (section 6).

## 0. Adversarial pass, before proving

The task asks for a counterexample search first. Each candidate either fails a hypothesis or is
not a counterexample.

* **A constant advance.** Spread `0`, so `>= 2 pi` fails. Not a counterexample.
* **A discontinuous advance.** Excluded by "`A` is continuous in `e`". A step function with a
  spread of `2 pi` jumps over the quarter turn without attaining it; continuity is exactly what
  rules this out, so it is a witness to the necessity of the hypothesis, not to its falsity.
* **A spread of exactly `pi` on an open value set.** `(pi/2, 3pi/2)` has length `pi` and contains
  no number `pi/2 + k pi`; `pi/2` and `3pi/2` are its excluded ends. This is why the hypotheses
  matter and why the closed-interval, attained-endpoint form is proved: a continuous image of a
  closed interval is closed, and an endpoint value `>= pi` above the other includes one target.
  The consumer supplies `>= 2 pi`, so the conclusion survives even the weaker reading where only
  the diameter of the value set (not its closed attainment) is known: an interval of length
  strictly greater than `pi` always has a target strictly inside, since two consecutive targets
  lie exactly `pi` apart (section 4).
* **A decreasing or sign-reversed advance.** The statement uses `|A(a) - A(b)|`; the proof orders
  the two sampled points, so both signs are covered.
* **`e` running backwards.** The proof orients the interval by `u_0 = min(a,b)`,
  `v_0 = max(a,b)`; the direction of `e` is irrelevant.
* **A circle-valued advance with no real lift.** The consumer's `A = lam_1 - lam_0` is a real
  accumulated phase, an integral of `n = 1 + O(p^2)` along the circuit, not an angle defined only
  modulo `2 pi` (J-NFLAM, consumer section 4). If `A` were given only as a point of the circle,
  a lift would be an extra hypothesis; it is not needed here, and this is stated rather than
  assumed.
* **An interval of `e` on which `A` is not defined.** The statement restricts to the segment of
  the band where `A` is defined; `A` is the return-map advance there (consumer section 4).

No counterexample survives. The claim, as stated, is true; section 3 proves it.

## 1. The shared statement

**HJ-IVT (the rule).** Let `u < v` be real and `A : [u,v] -> R` continuous. Suppose there are
`a, b` in `[u,v]` with

    |A(a) - A(b)| >= pi .                                                              (1.1)

Then there is `x` in `[u,v]` and an integer `k` with

    A(x) = pi/2 + k pi .                                                              (1.2)

**HJ-IVT-residue.** Under the same hypotheses, for every real `r` there is `x` in `[u,v]` and an
integer `k` with `A(x) = r + k pi`. Hence `A mod pi` is onto `[0, pi)`.

**HJ-IVT-concrete.** Let `c0 > 0`, `p > 0` and `p^3 (2 pi) <= c0`. Then `c0/p^3 >= 2 pi > pi > 0`,
and a continuous `A` with a spread `>= c0/p^3` attains `pi/2 + k pi` for some integer `k`.

**What the rule does not claim.** It does not prove that the spread exists, that `A` is
continuous, or that the quarter turn is unique. Those are separate inputs: the spread is the
consumer's J-KEPLER together with the band's variation (J-ATTAIN of
[h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md)); continuity is the consumer's "`A` is
continuous in `e`", derived from the `C^1` flow and transversality (analysis base B2). The rule
is the last step only, and it is exactly the step the task names.

## 2. Sources read this pass

* **The consumer**, [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full** (about 500 lines). Used: header lines 27 to 29 (the quarter-turn program
  theorem), section 4 lines 235 to 256 (the `A` continuity and `A mod pi` sentence), section 5
  (the saddle `s = X Y1 = 0`, `phi in pi Z`, `v = 0`), and the joins section (J-NFLAM, J-KEPLER,
  S-SHIFT, S-ROWS).
* **The earlier proof**, [h6-shared-join-35-h-j-ivt](h6-shared-join-35-h-j-ivt.md) and its
  program: **read in full**. Its rule proof (supremum of a sublevel set plus the ceiling step) is
  sound; section 7 keeps it as a second proof. Its instance section contains the two errors
  corrected in section 6.
* [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md): **read**, especially its J-ATTAIN join
  and its identification of the reversed `c(d)` sign in the h6-band sibling. Its J-ATTAIN is the
  separate premise that the window is actually attained; H-J-IVT takes the spread as a
  hypothesis and does not absorb J-ATTAIN.
* [h7-shared-2-h-j-avg-a1](h7-shared-2-h-j-avg-a1.md), [h7-shared-4-h-j-exponent-a3](h7-shared-4-h-j-exponent-a3.md):
  headers and status sections, **read** for the tree's convention on analysis-base joins.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1: **read**. The band `B(d,V)` and its
  constraints `0 < b0 <= -B/p^2 <= b1 < K/2` and `d <= |A| <= 1 - d`.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule and the second-agent requirement.
* Chemlean's [language.md](../../../chemlean/docs/specs/language.md): **read** before writing the
  program.
* **Note 183 was not read this pass.** The formula `A = 2 pi/(p^3 sqrt(K) (1-e^2)^{3/2})(1+O(p^2))`
  is quoted from the consumer's section 4 and is the consumer's J-KEPLER. Nothing in this leaf
  rests on note 183 beyond that quotation, and the spread is a hypothesis, so the rule is
  independent of it.

No outside paper or textbook. The two proofs of the rule in sections 3 and 7 use only the
standard-analysis base of section 8. No float run.

## 3. Proof of record: floor target plus bisection

### 3.1 Target placement (floor step)

**Lemma 3.1.** Let `alpha <= beta` be real with `beta - alpha >= pi > 0`, and let `r` be real.
Then there is an integer `k` with

    alpha < r + k pi <= alpha + pi <= beta .                                          (3.1)

*Proof.* Put `c = (alpha - r)/pi`. By the floor property (B1) there is a unique integer `n` with

    n <= c < n + 1 .

Set `k = n + 1`. From `n <= c`, multiplying by `pi > 0`, `n pi <= alpha - r`, so
`r + n pi <= alpha`, hence `r + k pi = r + n pi + pi <= alpha + pi`. From `c < n + 1`,
`alpha - r < (n+1) pi = k pi`, so `alpha < r + k pi`. Therefore `alpha < t <= alpha + pi`, where
`t = r + k pi`; and `alpha + pi <= beta` because `beta - alpha >= pi`. This is (3.1). `[]`

The two strict/non-strict signs are deliberate: the target is strictly above the lower endpoint
and at most one `pi` above it, so if it is not the upper endpoint it is strictly below it. The
program checks the arithmetic of (3.1) as `the_floor_target_strictly_enters_the_spread`
(`alpha < t`, `t - alpha <= PI`, `beta - alpha >= PI` give `alpha < t <= beta`); the existence of
`k` is the floor property, which chemlean cannot check.

### 3.2 The intermediate value theorem, by bisection

**Lemma 3.2.** Let `F : [u,v] -> R` be continuous with `F(u) < 0 < F(v)`. Then there is `x` in
`[u,v]` with `F(x) = 0`.

*Proof.* Construct nested closed intervals `[u_n, v_n]` with

    u_0 = u,  v_0 = v,  F(u_n) < 0 < F(v_n),  v_n - u_n = (v-u)/2^n .                (3.2)

Given `[u_n, v_n]`, let `m = (u_n + v_n)/2`. If `F(m) = 0`, stop with `x = m`. If `F(m) < 0`, set
`[u_{n+1}, v_{n+1}] = [m, v_n]`; if `F(m) > 0`, set `[u_n, m]`. In both cases the signs of (3.2)
persist, and the length halves. The intervals are nested, closed, nonempty, and their lengths
tend to zero. By the nested-interval property (B0) there is a real `x` lying in every `[u_n,v_n]`,
and `u_n -> x`, `v_n -> x`. Each `F(u_n) < 0`, so by sequential continuity (B2)
`F(x) = lim F(u_n) <= 0`; each `F(v_n) > 0`, so `F(x) = lim F(v_n) >= 0`. Hence `F(x) = 0`. `[]`

The same statement with the signs reversed follows by applying the lemma to `-F`. The endpoint
cases `F(u) = 0` or `F(v) = 0` are trivial.

### 3.3 The rule

**Theorem 3.3 (HJ-IVT).** Let `A : [u,v] -> R` be continuous and suppose (1.1) holds for some
`a, b` in `[u,v]`. Then (1.2) holds for some `x` in `[u,v]` and some integer `k`.

*Proof.* Let `alpha = A(a)`, `beta = A(b)`. Reversing the names of `a` and `b` if necessary, assume
`alpha <= beta`; then (1.1) gives `beta - alpha >= pi`. Apply Lemma 3.1 with `r = pi/2`, obtaining
an integer `k` and `t = pi/2 + k pi` with

    alpha < t <= alpha + pi <= beta .                                                 (3.3)

Define `F(x) = A(x) - t` on `[u,v]`, continuous. Orient `u_0 = min(a,b)`, `v_0 = max(a,b)`; the
values `F(u_0)`, `F(v_0)` are `alpha - t` and `beta - t` in some order. By (3.3),
`alpha - t < 0`. If `beta - t = 0`, then the endpoint among `a, b` with value `beta` already
satisfies `A = t`, and we are done with `x` that endpoint. Otherwise `beta - t > 0`, so
`F(u_0) < 0 < F(v_0)`, and Lemma 3.2 gives `x` with `F(x) = 0`, i.e. `A(x) = t = pi/2 + k pi`.
Every case is covered: both endpoint orders by the orientation, both signs of `A(a) - A(b)` by
the renaming, and the hit at an endpoint by the separate `beta = t` branch. `[]`

**Theorem 3.4 (HJ-IVT-residue).** Under the hypotheses of Theorem 3.3, for every real `r` there
is `x` in `[u,v]` and an integer `k` with `A(x) = r + k pi`.

*Proof.* Identical to Theorem 3.3 with `r` in place of `pi/2` in the application of Lemma 3.1.
`[]`

Taking `r = pi/2` gives (1.2); taking every `r` in `[0, pi)` gives that `A mod pi` is onto
`[0, pi)`. The consumer's stronger sentence "covers all of `[0, pi)`" is exactly Theorem 3.4.

## 4. The concrete constants

The program checks `the_advance_spread_is_at_least_two_pi` and
`the_advance_spread_exceeds_pi_and_is_positive`: from `c0 > 0`, `p > 0`, `PI > 3` and
`p^3 (2 PI) <= c0`, it verifies `c0/p^3 >= 2 PI`, `c0/p^3 >= PI`, `c0/p^3 > 0`, `2 PI > PI`,
`PI > 0`. It also checks `a_whole_turn_of_slack_covers_both_endpoint_orders`: a spread
`beta - alpha >= 2 PI` is at least `PI`, and the slack `2 PI - PI = PI` is positive.

So the chain `c0/p^3 >= 2 pi > pi > 0` supplies the hypothesis `|A(a)-A(b)| >= pi` of Theorem 3.3
with `L = c0/p^3`. The factor two is not needed by the rule; it is the consumer's slack. The value
`pi > 3` is used only to make `pi` positive; it is the standard `pi`.

## 5. The instance on the consumer's band

The consumer's symbols are used as in its section 4. The advance is `A = lam_1 - lam_0`, a
function of the slow data alone (J-NFLAM), with the outer-Kepler form (4.1). The eccentricity is
`e = |A_ecc|`, `A_ecc = X f + Y1 g`; the band is `B(d,V)` of r3-k4-cnew-rows section 1; the slow
field is note 183 (5) `phi' = v`, `v' = Lambda X Y1`.

Two inputs are supplied to H-J-IVT, not proved by it.

* **Continuity.** `A` is continuous in `e` along the segment of the band at fixed remaining slow
  entries. This is the consumer's own sentence. It follows from the `C^1` normal form of note
  183 (1), the transversality `d theta/dt = n = 1 + O(p^2) >= 1/2` of the section, continuous
  dependence of the flow on the initial point, and the implicit function theorem for the return
  time; it is analysis base B2. The earlier leaf proves this as its C.2; this leaf takes it as
  the stated hypothesis "`A` is continuous in `e`" and does not re-derive it.
* **Spread.** The consumer's J-KEPLER gives `A = 2 pi/(p^3 sqrt(K) (1-e^2)^{3/2})(1 + O(p^2))`
  and its band variation gives a positive constant `c(d)`; with the window attained, the spread
  is `>= c0/p^3 >= 2 pi` for small `p`. The attainment of the window is J-ATTAIN of
  [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md), and the constant is the consumer's. This
  leaf does not prove the spread and does not need its explicit value: it needs only that some
  segment of `e` has `|A(a)-A(b)| >= pi`.

With those, Theorem 3.3 gives `e_*` in the segment and an integer `k` with `A(e_*) = pi/2 + k pi`.
At that band point, with the eccentricity direction `phi = 0`, we have `Y1 = 0`, so `s = X Y1 = 0`,
`phi = arg(X + i Y1) = 0 in pi Z`, and `v = 0`. That is the fixed point (saddle) of the slow field
(5) used in the consumer's section 5, and `A mod pi = pi/2` is the quarter turn its section 3
needs. No consumer statement changes, no hypothesis is added to it, and no bound is widened. The
program checks the residue identification
(`a_quarter_turn_plus_k_pi_is_the_quarter_turn_residue`: `A = PI/2 + k PI` gives
`(A - PI/2)/PI = k`) and the target spacing (`the_targets_are_exactly_pi_apart`).

## 6. What this attempt corrects in the earlier leaf

Both items are in the **instance** section of [h6-shared-join-35](h6-shared-join-35-h-j-ivt.md),
not in its rule proof. I did not edit that file.

1. **A reversed inequality in the derivative bound.** That leaf's (C.4) writes

       f'(e) = 3 e (1-e^2)^(-5/2) >= 3 d (d(2-d))^(-5/2) =: m_1 > 0 ,

   with `f(e) = (1-e^2)^(-3/2)` on `[d, 1-d]`. This is false at `e = d`. Since `0 < d < 1/2`,
   `1 - d^2 > d(2-d) = 2d - d^2` (the difference is `1 - 2d > 0`), and raising to the negative
   power `-5/2` reverses the order:

       (1-d^2)^(-5/2) < (d(2-d))^(-5/2) ,  hence  f'(d) = 3d(1-d^2)^(-5/2) < 3d(d(2-d))^(-5/2) .

   So the displayed `m_1` is strictly larger than the true minimum of `f'` and is not a valid
   lower bound. The correct positive lower bound is the minimum at `e = d`,

       m_1 := 3d (1-d^2)^(-5/2) > 0 ,                                                   (6.1)

   and the mean value theorem (or the integral of `f'`) gives
   `f(e_+) - f(e_-) >= m_1 (e_+ - e_-)`. The conclusion `c0 > 0` is unaffected, but that leaf's
   displayed constant `c0 = (pi m_1 delta_e)/sqrt(K)` must use (6.1), not its reversed `m_1`.
   This is the same kind of ordering slip that
   [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md) found in the h6-band leaf's `c(d)`.
2. **The instance's fixed positive spread is not supplied by the band definition.** That leaf's
   (C.1) defines `delta_e := (b1-b0)/(2K) > 0` and reads `e_+ - e_- >= delta_e`. But the band
   definition (r3-k4-cnew-rows section 1) says only `0 < b0 <= -B/p^2 <= b1 < K/2`, which allows
   `b0 = b1`. Along the `b`-parametrized family the two endpoints of `I_e` then coincide and
   `delta_e = 0`, so that particular derivation gives `c0 = 0`. A positive fixed spread would
   need another source of variation of `e` (or a controlled higher-order one) that the band
   definition does not state; this is the J-ATTAIN premise, not a consequence of the containment
   `d <= e <= 1-d`. H-J-IVT avoids this by taking the spread as a hypothesis; the earlier leaf
   used a positive spread without naming this premise.

Neither correction weakens the rule. It is why this attempt states the rule for an arbitrary
continuous `A` with an arbitrary spread `>= pi` and treats the numerical spread as the consumer's
input. No `sorry` hides either correction.

## 7. Independent cross-check: the supremum proof

The earlier leaf proves the same rule by a different construction. It is sound, and it is included
so the rule does not rest on a single proof method. With `F = A - t` and `F(u) < 0 < F(v)`, let
`S = {x in [u,v] : F(x) < 0}`. Then `S` is nonempty and bounded above; `x_* = sup S` exists by
the least-upper-bound property. A sequence `s_n` in `S` with `s_n -> x_*` gives `F(x_*) <= 0` by
sequential continuity. Since `F(v) > 0`, `x_* < v`; a sequence `t_n` decreasing to `x_*` from
above stays outside `S`, so `F(t_n) >= 0` and `F(x_*) >= 0`. Thus `F(x_*) = 0`. The target is
chosen there with the ceiling of `(A(a) - r)/pi` instead of the floor. The two proofs use
different constructions (supremum of a sublevel set versus bisection of nested intervals) and
different extremal integer steps (ceiling versus floor), and both consume the same completeness
of `R`. This attempt's proof of record is the bisection one, because its two arithmetic
obligations (target placement and midpoint halving) are the ones the program can check most
directly.

## 8. Analysis base

* **B0. Nested intervals.** Every nested sequence of nonempty closed bounded intervals
  `[u_n,v_n]` with `v_n - u_n -> 0` has a common point, and the endpoints converge to it.
  Equivalently, every nonempty subset of `R` bounded above has a least upper bound. Used in
  Lemma 3.2 (and, in the cross-check, for `sup S`).
* **B1. Floor.** For every real `c` there is a unique integer `n` with `n <= c < n + 1`; `pi > 0`.
  Used in Lemma 3.1 to place the target.
* **B2. Sequential continuity.** A continuous `F` maps a convergent sequence to a convergent
  sequence, with the limit `F` of the limit. Used in Lemma 3.2.
* **B3. Flow continuity (instance only).** A `C^1` vector field has a `C^1` local flow depending
  continuously on the initial point and time, and the return time and return map of a transverse
  section are continuous on a compact set with a positive transversality margin. Used only to
  supply the consumer's continuity hypothesis in section 5; the rule does not use it.

None of B0 to B3 is a theorem of this tree; each is standard analysis. Chemlean has no
completeness, no integers and no limits, so it cannot check them. They are stated so the bar to
strict closure is visible and not hidden. The mean value theorem is **not** used in the rule;
item (6.1) of section 6 mentions it only to repair the earlier instance's constant, which this
leaf does not rely on.

## 9. Joins made by reading

The leaf introduces **no new read join for the rule**; its only inputs are B0 to B2.

* **J-KEPLER** (the consumer's own read join): the outer-Kepler limit and the ellipse integral,
  giving the advance form and the spread's order. Read from the consumer's section 4; note 183 was
  not read this pass. Not proved here.
* **J-ATTAIN** ([h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md)): the band's eccentricity
  actually runs over the fixed window (or over a subinterval with positive `f`-spread). Not
  proved here; it is the premise under which the spread is positive.
* **J-DOMAIN**: the identification of the window `[d, 1-d]` with the eccentricity constraint of
  `B(d,V)` in r3-k4-cnew-rows section 1. A definitional reading, containment only.
* **J-NFLAM** (the consumer's): `A` is a slow function and a real lift, not a circle element.
* **B3** supplies continuity; it is analysis, not a reading.

None of these is claimed as proved. The rule stands if they are granted; the consumer already
grants them.

## 10. What is covered, and what is not

**Covered.** The full implication "continuous on a closed interval and spread at least `pi`
implies a quarter turn, in fact every residue". Both endpoint orders, both signs of the spread,
the endpoint-hit branch, every real `r`, every integer `k`. The concrete chain
`c0/p^3 >= 2 pi > pi > 0` is checked. The instance's continuity and spread inputs are identified
precisely and separated from the rule.

**Not claimed.**
1. The spread is not proved: it is J-KEPLER plus J-ATTAIN, the consumer's own joins.
2. Continuity of `A` in `e` is not machine-checked and is not re-derived: it is the consumer's
   hypothesis, supported by B3.
3. Not uniquely a quarter turn: an interval of spread `>= 2 pi` contains at least two targets
   (indeed every residue), and the proof asserts existence only.
4. Nothing outside `[u,v]`, nothing at large `p`, nothing about the number of quarter-turn points.
5. This is not strict closure: B0 to B2 are uncheckable standard analysis and no independent
   second agent has re-read the leaf. No claim is weakened to avoid this.
6. Excursion beyond the band, and an `A` given only modulo `2 pi` without a lift, are outside the
   statement.

## Checks

```sh
uv run chemlean three_bodies/leaves/h7-shared-5-h-j-ivt-a2.chem.py
#   ok (8 theorems; resting 7 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h7-shared-5-h-j-ivt-a2.chem.py
#   ok (8 theorems; resting 7 on assumptions)   -- no sorry listed
uv run ruff check three_bodies/leaves/h7-shared-5-h-j-ivt-a2.chem.py
#   All checks passed!
uv run ruff format --check three_bodies/leaves/h7-shared-5-h-j-ivt-a2.chem.py
#   1 file already formatted
```

The program checks, on exact arithmetic with no floats: the spread threshold and its positivity;
the target placement `alpha < t`, `t - alpha <= PI`, `beta - alpha >= PI` implies
`alpha < t <= beta`; the midpoint halving and strict ordering; the positivity and decrease of a
halved length; the exact `PI` spacing of targets; and the quarter-turn residue `(A - PI/2)/PI = k`.
The existence of `k` (floor), the nested-interval limit, and continuity are the hand analysis
stated in section 8; the program does not and cannot check them, and claims nothing it cannot
check.

The parent check was run and lists only the open problem, so this leaf adds no parent sorry:

```sh
uv run chemlean --sorries three_bodies/general_theorem.chem.py
#   not finished (10 theorems; resting 1 on sorry, 9 on assumptions)
#   line 328: theorem 'what_is_left_is_open'
```

The general theorem imports none of the H leaves; the single sorry is `what_is_left_is_open`
itself. Only this leaf's two files were written; nothing else was edited and nothing was
committed.
