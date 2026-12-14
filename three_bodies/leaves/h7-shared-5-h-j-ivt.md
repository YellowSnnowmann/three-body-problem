# h7-shared-5-h-j-ivt: a continuous advance of spread at least `pi` attains a quarter turn

Shared exact join **H-J-IVT** of the H cluster, synthesized from the independent attempts
[a1](h7-shared-5-h-j-ivt-a1.md), [a2](h7-shared-5-h-j-ivt-a2.md), [a3](h7-shared-5-h-j-ivt-a3.md)
and the prior [h6-shared-join-35](h6-shared-join-35-h-j-ivt.md). Exact statement, as the task
gives it:

    A is continuous in e, and an advance spread of length >= c0/p^3 >= 2 pi > pi > 0
    contains a value pi/2 + k pi, so A mod pi attains a quarter turn.

Program: [h7-shared-5-h-j-ivt.chem.py](h7-shared-5-h-j-ivt.chem.py).
`uv run chemlean` on it: `ok (10 theorems; resting 7 on assumptions)`, exit 0.
`uv run chemlean --sorries`: the same line, no sorry listed, exit 0.
`uv run ruff check` and `uv run ruff format --check`: both clean, exit 0.

**Status: proved-conditional; `strict_closed = false`.** The rule is proved in full in section
5: a continuous real function on a closed interval whose two values differ by at least `pi`
attains every residue modulo `pi`, in particular a quarter turn. The proof covers both endpoint
orders, both signs of the difference, the endpoint-hit branch, every real residue `r` and every
integer `k`; it has no `sorry`, no missing case and **no read join**. Its only non-algebraic
input is the completeness of the reals (B0), from which the sign-change step is derived; B1
(ceiling) and B2 (sequential continuity) are the rest. These are the standard-analysis base,
not readings of any note or leaf. Strict closure is barred for three precise reasons given in
section 9: chemlean cannot state the completeness input (the tree's own proof is
[b4-p-parabolic-a2](b4-p-parabolic-a2-validated-prefix-soundness.md) sections 5 and 8); the
consumer's instance discharges the rule's two hypotheses through the read joins J-CONT,
J-KEPLER and the open J-ATTAIN; and no independent second agent has checked this file, which
[H-CLOSURE](H-CLOSURE.md) requires. The statement is not weakened to dodge any of the three.

**Joins made by reading, at the top.**

* **J-CONT** — continuity of `e |-> A(e)`: note 183 section 1, "smooth dependence through one
  revolution" and its differentiated error estimates. This is the consumer's input; the rule
  takes continuity as a hypothesis and does not use J-CONT.
* **J-KEPLER** — the consumer's outer-Kepler limit and the elementary ellipse integral,
  `A = 2 pi/(p^3 sqrt(K)(1-e^2)^(3/2))(1+O(p^2))`. Used only to derive the instance's spread
  in section 7.2; the rule does not rest on it.
* **J-ATTAIN** — that the band actually realizes an eccentricity interval with positive
  `f`-spread. This is **open**, recorded by
  [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md) section 3. Containment
  `d <= e <= 1-d` does **not** give it; the window value `c(d)` is an upper, not a lower,
  bound on a subinterval's spread.
* **J-NFLAM** — the consumer's read that `A = lam_1 - lam_0` is a real slow lift, not a circle
  element. A definitional reading of note 183 (1).
* **B0, B1, B2** — completeness, the ceiling property, sequential continuity. These are the
  proof's own analysis base, not read joins.

## 0. What this synthesis keeps and corrects

The three attempts agree on the rule and differ in emphasis; this file takes the strongest
pieces of each.

1. **Proof of the rule: the ceiling target plus the sign-change lemma.** From a1 and a3: place
   the least representative `t = r + k pi` at or above the lower advance, then get a zero of
   `A - t` from a sign change. Section 5 gives it once. It uses completeness only in the
   sign-change lemma.
2. **Adversarial pass: every candidate fails a hypothesis.** From a2, section 4: a constant
   advance has spread zero; a discontinuous one is excluded by continuity; a spread of exactly
   `pi` on an open value set misses its own endpoints; a decreasing advance is handled by
   ordering the endpoints; an `A` with no real lift is excluded by J-NFLAM. No counterexample
   survives, and the consumer's `>= 2 pi` slack makes the conclusion robust even if only the
   diameter of the value set is known.
3. **Sharp hypothesis is `pi`, not `2 pi`.** From a3: the factor two in `c0/p^3 >= 2 pi` is
   slack. One `pi` step is exactly what a guarantee for every residue costs, because the
   consumer knows the spread but not where its value interval sits modulo `pi`.
4. **The spread is taken at two endpoints, not as a range.** From a3: the consumer's estimate
   is the difference of the advances at two named eccentricities `e_-`, `e_+`. Stating the
   hypothesis that way avoids needing the extreme value theorem to turn a range into attained
   values. If "spread" is read as `max - min`, the two-point form follows from the extreme
   value theorem, itself a consequence of completeness and so not a new base beyond B0.
5. **Two errors of h6-35 are corrected, and neither weakens the rule.** Section 8 records
   them: a reversed derivative constant, and a spread read off the band definition without the
   separate J-ATTAIN premise.

The rule therefore does not inherit either error. The errors were in h6-35's *instance*, not in
its proof of the rule.

## 1. The exact rule

**SJ-IVT.** Let `u < v` be real and `A : [u,v] -> R` continuous. Suppose there are `x_1, x_2`
in `[u,v]` with

    |A(x_2) - A(x_1)| >= L,        L >= pi > 0.                                     (1.1)

Then for every real `r` there are `x` in `[u,v]` and an integer `k` with

    A(x) = r + k pi.                                                                (1.2)

In particular `A mod pi` maps onto `[0, pi)`; with `r = pi/2` the value `A(x)` is a quarter
turn `pi/2 + k pi`.

**SJ-IVT-spread (the consumer's chain).** If `c0 > 0`, `p > 0`, `pi > 3`,
`p^3 (2 pi) <= c0`, and two values differ by at least `c0/p^3`, then (1.1) holds with
`L = c0/p^3 >= 2 pi > pi > 0`, so SJ-IVT applies.

**What the rule does not claim.** Nothing about the sign of the difference, nothing outside
`[u,v]`, nothing about uniqueness: an interval of spread at least `pi` contains a
representative of every residue, possibly several. It does not prove continuity, the spread,
or that `A` has a real lift; those are separate inputs.

## 2. Consumer

The task lists **one** consumer, and a search of the leaves found no other file that uses
H-J-IVT; the sibling `h7-shared-*` files are other joins.

* **[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md).**
  Read in full this pass. The relevant passages:
  * header, lines 27 to 29: "on the band `e` runs over the fixed interval `[d, 1-d]`, so `A`
    runs over `Theta(p^-3) >> pi` and `A mod pi` attains every residue";
  * section 4, lines 235 to 256, especially line 255: `A = 2 pi/(p^3 sqrt(K)(1-e^2)^(3/2))
    (1+O(p^2))`, `range(A) >= Theta(p^-3) >> pi`, and then "Since `A` is continuous in `e`
    (the slow data), `A mod pi` covers all of `[0, pi)` and attains `pi/2`";
  * section 5: the saddle `s = X Y1 = 0`, `phi in pi Z`, `v = 0`, `D0 v* = O(p^3)`.

The consumer's symbols are SJ-IVT's: its `A` is the circuit advance `lam_1 - lam_0`; its `e`
is `|A_ecc|` with `A_ecc = X f + Y1 g`; its band is `B(d,V)` of
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1; its `s` is `X Y1`; its slow field (5) is
`phi' = v`, `v' = Lambda X Y1`. The identification of note 183's eccentricity vector `A` with
the consumer's `e` is a renaming. No consumer statement is changed, no hypothesis is added to
it, and no bound is widened. The join upgrades the consumer's read sentence into a proved
implication.

## 3. Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full** this pass, all sections, the source list, the join list and the checks; its
  program was read for the Kepler-spread and quarter-turn theorems.
* [h7-shared-5-h-j-ivt-a1](h7-shared-5-h-j-ivt-a1.md), [a2](h7-shared-5-h-j-ivt-a2.md),
  [a3](h7-shared-5-h-j-ivt-a3.md) and their programs: **read in full** this pass.
* [h6-shared-join-35-h-j-ivt](h6-shared-join-35-h-j-ivt.md) and its program: **read in full**.
  Section 8 records the two instance corrections.
* [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md), sections 0 and 3: **read**, for
  J-ATTAIN and the containment-versus-attainment distinction.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md), section 1: **read**, the band `B(d,V)` and its
  `d <= |A| <= 1 - d` constraint; status `reduced`.
* [Note 183](../notes/183-b-polar-torque.md), sections 1 and 2: **read**. Section 1: the
  compact band, the normal form (1), "smooth dependence through one revolution"; section 2:
  `A = X f + Y1 g`, `phi = arg(X + i Y1)`, and the slow field (5).
* [b4-p-parabolic-a2](b4-p-parabolic-a2-validated-prefix-soundness.md), sections 5 and 8:
  **read**, the tree's own derivation of the IVT from completeness and its proof that IVT is
  not statable in chemlean and fails over the rationals. The non-expressibility claim is
  cited from that leaf; I did not re-read chemlean's prover source.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule and the second-agent requirement.
* Chemlean's [language.md](../../../chemlean/docs/specs/language.md): **read** before writing
  the program. No outside paper or textbook. No float run.

## 4. Adversarial pass, before proving

Each candidate either fails a hypothesis or is not a counterexample.

* **A constant advance.** Spread `0`, so `>= 2 pi` fails.
* **A discontinuous advance.** Excluded by "`A` is continuous in `e`". A step function with
  spread `2 pi` jumps over the quarter turn; continuity is exactly what rules it out, so it
  witnesses the necessity of the hypothesis, not its falsity.
* **A spread of exactly `pi` on an open value set.** `(pi/2, 3 pi/2)` has length `pi` and
  contains no `pi/2 + k pi`; `pi/2` and `3 pi/2` are its excluded ends. This is why the
  closed-interval, attained-endpoint form is proved. The consumer supplies `>= 2 pi`, so even
  the diameter-only reading survives: an interval of length greater than `pi` always has a
  target strictly inside, since consecutive targets are exactly `pi` apart.
* **A decreasing advance.** The proof orders the two sampled points; both signs are covered.
* **`e` running backwards.** The proof orients the interval by `u_0 = min(a,b)`,
  `v_0 = max(a,b)`; the direction of `e` is irrelevant.
* **A circle-valued advance with no real lift.** `A = lam_1 - lam_0` is a real accumulated
  phase, not an angle defined only modulo `2 pi` (J-NFLAM). If `A` were given only as a point
  of the circle, a lift would be an extra hypothesis; it is not needed here.
* **An interval of `e` on which `A` is not defined.** The statement restricts to the segment
  of the band where `A` is the return-map advance.

No counterexample survives. The claim, as stated, is true; section 5 proves it.

## 5. Proof of the rule

### 5.1 The sign-change lemma

**Lemma 1.** Let `F : [u,v] -> R` be continuous and `F(u) <= 0 <= F(v)`, or the same with the
endpoints interchanged. Then some `x` in `[u,v]` has `F(x) = 0`.

*Proof.* If `F(u) = 0` or `F(v) = 0`, done. Assume `F(u) < 0 < F(v)`; the other order follows
by applying the argument to `-F`. Let

    S = { x in [u,v] : F(x) < 0 }.

`S` is nonempty (`u` belongs) and bounded above (`v`), so `x_* := sup S` exists and lies in
`[u,v]` by completeness (B0). There is a sequence `s_n` in `S` with `s_n -> x_*`; each
`F(s_n) < 0`, so sequential continuity (B2) gives `F(x_*) <= 0`. If `x_* = v` then
`F(x_*) = F(v) > 0`, a contradiction, so `x_* < v`. Take a sequence `t_n` with
`x_* < t_n <= v` and `t_n -> x_*`. Each `t_n` exceeds `sup S`, so it is not in `S`, hence
`F(t_n) >= 0`; continuity gives `F(x_*) >= 0`. Therefore `F(x_*) = 0`. `[]`

This is the only place completeness is used. No derivative, no mean value theorem, no
connectedness of an image, no compactness and no maximum.

### 5.2 Every residue is attained

**Lemma 2 (SJ-IVT).** Let `A : [u,v] -> R` be continuous and
`A(v) - A(u) >= L >= pi > 0`, or the same with `u` and `v` interchanged. Then for every real
`r` there are `x` in `[u,v]` and an integer `k` with `A(x) = r + k pi`.

*Proof.* Swap `u` and `v` if needed so that `A_0 := A(u) <= A(v) =: A_1`, and then
`A_1 - A_0 >= L`. Fix `r`. By the ceiling property of the integers (B1) applied to
`c = (A_0 - r)/pi`, there is a unique integer `k` with

    k - 1 < (A_0 - r)/pi <= k.

Multiplying by `pi > 0` gives `r + (k-1) pi < A_0 <= r + k pi`. Put `t = r + k pi`. Then
`t >= A_0`. The strict left inequality also gives `A_0 - r > (k-1) pi`, hence

    t = r + k pi < A_0 + pi <= A_0 + L <= A_1.

So `t` lies in `[A_0, A_1]`. Apply Lemma 1 to `F = A - t` on `[u,v]`: `F(u) = A_0 - t <= 0`
and `F(v) = A_1 - t > 0`, so some `x` has `A(x) = t = r + k pi`. `[]`

Taking `r = pi/2` gives the quarter turn; since `r` is arbitrary, `A mod pi` is onto `[0,pi)`,
which is the consumer's stronger sentence. The strict inequality `t < A_1` shows the attained
point is not lost at an endpoint. For the absolute-value form (1.1), apply the lemma on the
subinterval between `x_1` and `x_2`, swapping the two if needed.

**Why one `pi` step is the sharp sufficient hypothesis.** The proof finds the least `t` in
`r + pi Z` at or above `A_0` and needs `t < A_1`; this holds whenever `A_1 - A_0 >= pi`, since
`t < A_0 + pi`. A smaller spread could leave the least representative of some residue above
`A_1`, so `A` could avoid it. The consumer does not control the offset of its value interval,
so a guarantee for every residue needs a full `pi` of spread. The factor two in `2 pi` is
unused.

**Range form.** If "spread" is `sup A - inf A >= L`, then on the compact interval the
continuous `A` attains its maximum and minimum by the extreme value theorem, which is itself a
consequence of completeness (B0) and sequential compactness; so `A_1 - A_0 = range A >= L` and
Lemma 2 applies. This is a remark, not a new base: the proof of record uses the two-point form
of the consumer's estimate and needs no attainment of a supremum.

## 6. The arithmetic the program checks

The program has ten theorems: seven implications resting on their `given` antecedents and
three exact evaluations. None is a sorry. It checks, on exact ordered-field arithmetic with no
float:

* `a_two_point_spread_has_the_absolute_value_form`: from `A_2 - A_1 >= L`, `L >= PI`,
  `PI > 0`, the difference is positive and at least `PI`.
* `the_advance_spread_is_at_least_two_pi`: from `c0 > 0`, `p > 0`, `PI > 3`,
  `p^3 (2 PI) <= c0`, the chain `c0/p^3 >= 2 PI > PI > 0`.
* `the_least_target_above_the_lower_value_is_within_one_pi_step`: `a <= t`, `t < a + PI`
  give `0 <= t - a < PI`.
* `a_target_within_one_pi_step_of_the_lower_value_lies_inside_the_value_interval`: `a <= t`,
  `t < a + PI`, `a + PI <= b` give `a <= t < b`, the placement Lemma 2 consumes.
* `consecutive_targets_are_exactly_pi_apart`: `(r + (k+1) PI) - (r + k PI) = PI` for free
  reals `r, k` and free `PI`.
* `a_quarter_turn_advance_has_double_cosine_minus_one`: at `A/PI = 1/2 + k`, the exact
  amplitude `turn(A/PI)` has real part `-1`, so `cos 2A = -1` at `k = 0..4`. The identity for
  every integer `k` is the addition formula, a hand step; the consumer's section 3 proves the
  downstream sign consequence.
* `the_error_arithmetic_keeps_the_difference_of_two_lower_models`: the instance's error
  absorption `delta - 2 eps`.
* `half_the_spread_survives_an_error_at_most_a_quarter_of_it`: `0 <= eps <= delta/4`,
  `delta > 0` give `delta - 2 eps >= delta/2 > 0`.
* `the_two_kepler_endpoint_bases_are_strictly_ordered` and
  `the_endpoint_bases_at_the_exact_sample_d_equals_a_quarter`: `0 < d(2-d) < 1 - d^2 < 1`
  and the exact sample `d = 1/4` with `7/16 < 15/16`.

Chemlean cannot check the ceiling step's existence, the supremum, or continuity. The program
checks only the scalar arithmetic the hand proof feeds to those steps, and claims nothing it
cannot check.

## 7. The instance on the band

### 7.1 Continuity of the advance in the eccentricity (J-CONT, consumer's input)

The consumer's `A` is the accumulated phase over one circuit,
`A = lam_1 - lam_0 = int_0^T n(z(s)) ds`, with `T` the return time to the section
`theta = 0 mod 2 pi`. Note 183 section 1 states that its normal form keeps "the same error
estimates ... with any preassigned finite number of derivatives on a smaller domain" and that
"smooth dependence through one revolution, followed by Taylor expansion in `p`, gives the
differentiated estimates". On the compact band this gives `C^1` dependence of the return map
and return phase on the slow entries, hence continuity of `e |-> A(e)` on the realized
eccentricity interval.

This is a **reading** of note 183 section 1, the consumer's J-CONT. It is not proved here and
is not part of SJ-IVT, which takes continuity as a hypothesis. The section is transverse
because `d theta/dt = n = 1 + O(p^2) >= 1/2` for small `p`; that too is the reading.

### 7.2 The spread (J-KEPLER plus the band; corrected constant)

J-KEPLER, the consumer's read join, is the outer-Kepler limit of note 183 (1) with the
elementary ellipse integral:

    A(e) = T_K(e)(1 + eta(e)),   T_K(e) = 2 pi/(p^3 sqrt(K)(1-e^2)^(3/2)),
    |eta(e)| <= C p^2,                                                               (7.1)

uniformly on the compact band, `C` fixed by the band data. Let `f(e) = (1-e^2)^(-3/2)`. On
`[d, 1-d]`,

    f'(e) = 3 e (1-e^2)^(-5/2) >= 3 d (1-d^2)^(-5/2) =: m_1 > 0,
    f(e) <= (d(2-d))^(-3/2) =: M_1.                                                 (7.2)

The first bound holds because `f'` is strictly increasing (`f'' = 3(1+4e^2)(1-e^2)^(-7/2) > 0`),
so its minimum on the window is at `e = d`, where `1-e^2 = 1-d^2`. The second holds because
`f` is increasing and `1-e^2 >= d(2-d)` on the window, so its maximum is at `e = 1-d`. With
(7.1), for `e_+ > e_-`,

    A(e_+) - A(e_-)
      >= (2 pi/(p^3 sqrt(K))) [ f(e_+) - f(e_-) - C p^2 (f(e_+) + f(e_-)) ]
      >= (2 pi/(p^3 sqrt(K))) [ m_1 (e_+ - e_-) - 2 C M_1 p^2 ].                   (7.3)

The first scalar step is the program's error-absorption theorem; the second uses (7.2). Take a
realized eccentricity interval with `e_+ - e_- >= delta_e > 0`, fixed by the band. This is
J-ATTAIN, the separate premise; see section 9. Choose `p_1 > 0` with `C M_1 p_1^2 <= m_1
delta_e / 4`. For `0 < p <= p_1`,

    A(e_+) - A(e_-) >= (2 pi/(p^3 sqrt(K))) (m_1 delta_e / 2) =: c0/p^3,
    c0 := pi m_1 delta_e / sqrt(K).                                                 (7.4)

The constant `c0` depends only on the band data (`d, b0, b1, K` and `C`), not on `p` or `V`.
Then choose `p_2 > 0` with `c0/p_2^3 >= 2 pi`, i.e. `p_2^3 <= c0/(2 pi)`. For
`0 < p <= min(p_0, p_1, p_2)`,

    A(e_+) - A(e_-) >= c0/p^3 >= 2 pi > pi > 0.                                     (7.5)

The program checks (7.5)'s last two inequalities and the base ordering that makes (7.2)'s
constant exact. The epsilon estimate (7.3) and the choice of `p_1` are hand analysis; no float
is used. The exact endpoint formula agrees:
`f(1-d) - f(d) = (d(2-d))^(-3/2) - (1-d^2)^(-3/2) > 0`, whose positivity is the strict
ordering of the same two bases.

### 7.3 The quarter turn at the saddle

Apply Lemma 2 on `I_e = [e_-, e_+]`, where `A` is continuous by 7.1 and the spread obeys
(7.5). With `r = pi/2`, there are `e_*` in `I_e` and an integer `k` with

    A(e_*) = pi/2 + k pi.                                                           (7.6)

At the corresponding band point the eccentricity direction is fixed at `phi = 0`, so `Y1 = 0`
and

    s = X Y1 = 0,   phi = arg(X + i Y1) = 0 in pi Z,   v = 0.                       (7.7)

The slow field (5) `phi' = v`, `v' = Lambda X Y1` has `phi' = 0` and `v' = 0` there: its fixed
point, the saddle of the consumer's section 5. The advance being a quarter turn gives
`cos 2A = -1 < 1`, the non-degenerate case the consumer's section 3 uses. That downstream use
is the consumer's, not this leaf's.

## 8. The two corrections to h6-35

Both are in h6-35's **instance**, not in its proof of the rule, and neither weakens the rule.
h6-35 was not edited.

1. **A reversed derivative constant.** h6-35 (C.4) writes
   `f'(e) = 3e(1-e^2)^(-5/2) >= 3d(d(2-d))^(-5/2) =: m_1` on `[d, 1-d]`. This is false at
   `e = d`. Since `0 < d < 1/2`, `1 - d^2 > d(2-d) = 2d - d^2` (difference `1 - 2d > 0`);
   raising to the negative power `-5/2` reverses the order, so
   `(1-d^2)^(-5/2) < (d(2-d))^(-5/2)` and `f'(d) = 3d(1-d^2)^(-5/2) < 3d(d(2-d))^(-5/2)`.
   The displayed `m_1` exceeds the true minimum of `f'` and is not a lower bound. The correct
   positive lower bound is (7.2)'s `m_1 = 3d(1-d^2)^(-5/2)`, used here. The conclusion
   `c0 > 0` is unaffected; only the displayed constant changes.
2. **The fixed positive spread is not supplied by the band definition.** h6-35 (C.1) defines
   `delta_e := (b1-b0)/(2K) > 0` from `b` running over `[b0,b1]` and reads `e_+ - e_- > 0`.
   But the band definition ([r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1) states only
   `0 < b0 <= -B/p^2 <= b1 < K/2`, which allows `b0 = b1`; along that family the two ends
   coincide and `delta_e = 0`. A positive realized spread needs another source of variation of
   `e`, or the controlled higher-order one, that the band definition does not state. That is
   J-ATTAIN, the open reading recorded by
   [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md) section 3. Also, containment
   `d <= e <= 1-d` only bounds a subinterval's spread **above** by the window value `c(d)`;
   it is not a lower bound, and it permits a band on which `e` is constant. H-J-IVT takes the
   spread as a hypothesis; it does not derive it from containment. This file records J-ATTAIN
   rather than hiding it.

## 9. What is proved, and the exact blockers to strict closure

**Proved.** SJ-IVT in full: a continuous real function on a closed interval with a two-point
spread at least `pi` attains every residue modulo `pi`, in particular a quarter turn; and its
consumer instance is stated symbol for symbol. The proof covers both endpoint orders, both
signs, the endpoint-hit branch, every real `r` and every integer `k`. The rule uses no read
join, no `sorry`, no open reduction and no missing case.

**Blockers to `strict_closed = true`.**

1. **Completeness of the reals is not a chemlean claim.** IVT is existential; chemlean's
   `show` proves a quantifier-free universal comparison, and the statement fails over `Q`
   (`t^2 - 2` on `[1,2]` has no rational root). Removing this needs a new chemlean proof rule,
   with its own tests and ADR, which is outside this leaf and forbidden here. The tree proves
   this in [b4-p-parabolic-a2](b4-p-parabolic-a2-validated-prefix-soundness.md) sections 5
   and 8.
2. **The instance's hypotheses are the consumer's read inputs.** Continuity of `e |-> A(e)`
   is J-CONT, a reading of note 183 section 1; the spread rest on J-KEPLER (the consumer's
   read) and on J-ATTAIN (open in
   [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md)). At the rule level both are
   hypotheses; at the instance level they are not proved here, and J-ATTAIN is open.
3. **No independent second-agent check of this file.** [H-CLOSURE](H-CLOSURE.md) requires one;
   a single author pass cannot certify itself, and a synthesis of three attempts is not a
   separate reviewer's verdict.

No claim is weakened to avoid these bars. The honest status is `proved-conditional` with
`strict_closed = false`.

## 10. Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/h7-shared-5-h-j-ivt.chem.py
#   ok (10 theorems; resting 7 on assumptions), exit 0
uv run chemlean --sorries three_bodies/leaves/h7-shared-5-h-j-ivt.chem.py
#   ok (10 theorems; resting 7 on assumptions), exit 0; no sorry listed
uv run ruff check three_bodies/leaves/h7-shared-5-h-j-ivt.chem.py
#   All checks passed!, exit 0
uv run ruff format --check three_bodies/leaves/h7-shared-5-h-j-ivt.chem.py
#   1 file already formatted, exit 0
```

The seven "resting on assumptions" are the `with given` implications; none is a `sorry`, and no
theorem rests on a sorry. This leaf imports no other program and edits no file the general
theorem uses. Only the two owned files were written; no other file was edited, chemlean was not
touched, and nothing was committed.
