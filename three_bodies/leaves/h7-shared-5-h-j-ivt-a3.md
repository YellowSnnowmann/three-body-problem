# h7-shared-5-h-j-ivt-a3: a continuous advance with a large spread attains a quarter turn

Shared exact join **H-J-IVT** (type: analytic, the intermediate value theorem; not a chemlean
rule). Third independent attempt (**a3**). It closes the read step that
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
carries in section 4, lines 235 to 257, especially line 255: "Since `A` is continuous in `e`
(the slow data), `A mod pi` covers all of `[0, pi)` and attains `pi/2`."

**Exact statement.** `A` is continuous in `e`, and an advance spread of length
`>= c0/p^3 >= 2 pi > pi > 0` contains a value `pi/2 + k pi`, so `A mod pi` attains a quarter
turn. Stated as the rule **SJ-IVT** in section 1 and proved in section 2; the consumer's
instance is section 4.

Program: [h7-shared-5-h-j-ivt-a3.chem.py](h7-shared-5-h-j-ivt-a3.chem.py).
`uv run chemlean` on it: `ok (9 theorems; resting 6 on assumptions)`, exit 0.
`uv run chemlean --sorries`: the same line, no sorry listed, exit 0.
`uv run ruff check` and `uv run ruff format --check`: both clean, exit 0.

**Status: proved-conditional; not strictly closed.** The rule is proved below, and its
instance is proved from the consumer's named inputs, with no `sorry`, no open reduction, no
missing case and no new read join. The label is conditional on one named non-algebraic fact,
the **completeness of the reals** (B0), from which the intermediate value theorem is derived
in section 2.1. That fact cannot be stated in chemlean, and the tree has already proved this
in [b4-p-parabolic-a2](b4-p-parabolic-a2-validated-prefix-soundness.md) sections 5 and 8: the
theorem is existential, chemlean's `show` is a quantifier-free universal comparison, and the
statement fails over the rationals. The instance's continuity of `e |-> A(e)` is the
consumer's own reading **J-CONT** (section 5), not derived here. Strict closure also needs a
separate second-agent check of this file, which a single author pass cannot supply. The
remaining bar is in section 8.

**Joins made by reading (this file).** J-CONT, continuity of the advance in the eccentricity,
read from note 183 section 1's "smooth dependence through one revolution" and its
"same error estimates ... with any preassigned finite number of derivatives". J-KEPLER, the
consumer's outer-Kepler limit and ellipse integral, used only to derive the instance's spread
in section 4.2. J-BAND/J-ATTAIN, the band's eccentricity window and its realisation, the open
join recorded by [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md); the IVT rule itself
does not rest on it. The rule rests on B0 and B1 only (sections 6 and 8).

## 0. What this third attempt adds, and the errors it avoids

I read the sibling [h6-shared-join-35-h-j-ivt](h6-shared-join-35-h-j-ivt.md) and its program
in full this pass, and the consumer in full. I did not edit either. This attempt differs in
five places.

1. **A derivative constant in the sibling is false, and is corrected.** h6-35 section C.3
   writes `m_1 = 3 d (d(2-d))^(-5/2)` and asserts `f'(e) >= m_1` for
   `f(e) = (1-e^2)^(-3/2)` on the window `[d, 1-d]`. But
   `f'(e) = 3e (1-e^2)^(-5/2)` is strictly increasing (its derivative is
   `3(1+4e^2)(1-e^2)^(-7/2) > 0`), so its minimum on the window is at `e = d`:
   `f'(d) = 3d (1-d^2)^(-5/2)`. Since `d(2-d) < 1 - d^2` for `0 < d < 1/2`, the reciprocal
   powers reverse, `(d(2-d))^(-5/2) > (1-d^2)^(-5/2)`, and h6-35's `m_1` is **larger** than
   `f'(d)`. The inequality `f'(e) >= m_1` is therefore false at `e = d`. The conclusion
   survives with the correct constant `m_1 = 3d(1-d^2)^(-5/2)`, which this leaf uses. The
   program checks the exact algebraic cause, `0 < d(2-d) < 1 - d^2`, at
   `the_two_kepler_endpoint_bases_are_strictly_ordered` and at the exact sample `d = 1/4`.
2. **The spread is taken at two endpoints, not as a range.** A "range at least `L`" statement
   speaks of a supremum and a minimum, and converting it to two attained values uses the
   extreme value theorem, another analysis base. The consumer's own estimate is the
   difference of the advances at the two eccentricities `e_-` and `e_+` (section 4). This leaf
   states the hypothesis as two values differing by at least `L`, so the interval step needs
   no compactness, no extreme value theorem and no supremum of a function image.
3. **The sharp hypothesis is a spread of at least `pi`, not `2 pi`.** The factor two in
   `c0/p^3 >= 2 pi` is slack. Section 2.2 proves the rule for every residue `r` from a spread
   of one `pi` step, and section 3 records why one step is what a guarantee for every residue
   costs: the consumer does not know the offset of its value interval, so it must cover a full
   turn to be sure of hitting `pi/2`.
4. **Continuity is separated from the interval step.** h6-35 folded continuity into the proof
   through a flow-continuity base. Here the rule takes continuity as a hypothesis, and the
   instance's continuity is named as the consumer's input J-CONT. That keeps the join's
   content exactly the implication the consumer's sentence uses: continuity plus spread give
   the quarter turn.
5. **The irreducible input is named exactly.** h6-35 says "standard analysis" and labels the
   leaf "proved". The tree has shown that the intermediate value theorem is not statable in
   chemlean and does not follow from its rules, so the honest label is
   `proved-conditional` modulo B0 (completeness), exactly as b4-p-parabolic-a2 does. The rule
   is complete mathematics; the program checks its scalar arithmetic, not its supremum.

One scope correction to h6-35 section C.1 is also recorded: it derives an eccentricity
interval from `b` running over `[b0, b1]` without noting that the band's realisation of the
window is the separate open join J-ATTAIN. This leaf takes the spread as a hypothesis of the
join and leaves J-ATTAIN where the instance needs it (sections 4 and 6).

## 1. The exact statement

**SJ-IVT (the rule).** Let `u < v` be real and `A : [u, v] -> R` continuous. Suppose there are
`x_1, x_2` in `[u, v]` with

    |A(x_2) - A(x_1)| >= L,        L >= pi > 0.                                    (1.1)

Then for every real `r` there are `x` in `[u, v]` and an integer `k` with

    A(x) = r + k pi.                                                               (1.2)

In particular `A mod pi` maps onto `[0, pi)`, and with `r = pi/2` the value `A(x)` is a
quarter turn `pi/2 + k pi`.

**SJ-IVT-spread (the consumer's chain).** If `c0 > 0`, `p > 0`, `pi > 3`,
`p^3 (2 pi) <= c0`, and the two values differ by at least `c0/p^3`, then (1.1) holds with
`L = c0/p^3 >= 2 pi > pi > 0`, so SJ-IVT applies.

The endpoint form (1.1) is the operational meaning of "a spread of length at least `L`". If
"spread" is read as `max A - min A`, then (1.1) follows only after the maximum and minimum are
known to be attained, which is the extreme value theorem (also derived from completeness),
another analysis base. The consumer's estimate is the difference of the advances at two named
eccentricities `e_-` and `e_+`, so it supplies (1.1) directly and needs no attainment. This is
deliberate: it keeps the join's hypotheses to exactly what the consumer proves.

**SJ-IVT-instance (the consumer's instance).** On the band `B(d, V)` of
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1, with `0 < d < 1/2`, fix `p <= p0`. Let
`e = |A_ecc|`, `A_ecc = X f + Y1 g`, and suppose:

1. there is an interval `I_e = [e_-, e_+]` of eccentricities in the band's window
   `d <= e_- < e_+ <= 1 - d` on which `e |-> A(e)` is continuous (J-CONT);
2. the advance at its ends differs by at least `c0/p^3`, with `c0 > 0` fixed by the band data
   and `c0/p^3 >= 2 pi` (J-KEPLER and the band realisation, section 4.2).

Then some `e_*` in `I_e` has `A(e_*) = pi/2 + k pi`; and at that point, with the direction
`phi = 0` so `Y1 = 0`, one has `s = X Y1 = 0`, `phi in pi Z`, `v = 0`, which is the fixed
point (the saddle) of the slow field (5) of note 183.

## 2. Proof of the rule

### 2.1 The intermediate value theorem from completeness

**Lemma 1 (sign change).** Let `F : [u, v] -> R` be continuous and
`F(u) <= 0 <= F(v)`, or `F(v) <= 0 <= F(u)`. Then some `x` in `[u, v]` has `F(x) = 0`.

*Proof.* If `F(u) = 0` or `F(v) = 0`, done. Otherwise assume `F(u) < 0 < F(v)`; the other
order follows by applying the same argument to `-F`. Let

    S = { x in [u, v] : F(x) < 0 }.

`S` is nonempty (`u` is in it) and bounded above (`v` is an upper bound), so
`x_* := sup S` exists and lies in `[u, v]` by completeness (B0). Since `x_*` is the
supremum, there is a sequence `s_n` in `S` with `s_n -> x_*`. Each `F(s_n) < 0`, so
continuity gives `F(x_*) <= 0`. If `x_* = v`, then `F(x_*) = F(v) > 0`, a contradiction;
hence `x_* < v`. Take a sequence `t_n` with `x_* < t_n <= v` and `t_n -> x_*`. Every
`t_n` is greater than the supremum of `S`, so `t_n` is not in `S`; hence `F(t_n) >= 0`, and
continuity gives `F(x_*) >= 0`. Therefore `F(x_*) = 0`. `[]`

Only completeness, order and sequential continuity are used. There is no derivative, no mean
value theorem, no connectedness of an image, no compactness and no maximum.

### 2.2 Every residue is attained

**Lemma 2.** Let `A : [u, v] -> R` be continuous and `A(v) - A(u) >= L >= pi > 0`, or the same
with `u` and `v` interchanged. Then for every real `r` there are `x` in `[u, v]` and an
integer `k` with `A(x) = r + k pi`.

*Proof.* Swap `u` and `v` if needed so that `A_0 := A(u) <= A(v) =: A_1`, and then
`A_1 - A_0 >= L`. Fix `r`. By the ceiling property of the integers (B1) applied to
`c = (A_0 - r)/pi`, there is a unique integer `k` with

    k - 1 < (A_0 - r)/pi <= k.

Multiplying by `pi > 0` gives `r + (k-1) pi < A_0 <= r + k pi`. Put `t = r + k pi`. Then
`t >= A_0`. The strict left inequality gives `A_0 - r > (k-1) pi`, hence

    t = r + k pi < A_0 + pi <= A_0 + L <= A_1.

So `t` lies in `[A_0, A_1]`. Apply Lemma 1 to `F = A - t`: `F(u) = A_0 - t <= 0` and
`F(v) = A_1 - t > 0`, so some `x` has `A(x) = t = r + k pi`. `[]`

Taking `r = pi/2` gives the quarter turn. Because `r` is arbitrary, `A mod pi` is onto
`[0, pi)`, which is the consumer's stronger sentence. The strict inequality `t < A_1` shows
the attained point is not lost at an endpoint. For the absolute-value form (1.1), apply the
lemma on the subinterval between `x_1` and `x_2`, swapping the two if needed.

**Why one `pi` step is the sharp sufficient hypothesis.** The proof finds the least `t` in
`r + pi Z` at or above `A_0`, and needs `t < A_1`. That holds whenever
`A_1 - A_0 >= pi`, since `t < A_0 + pi`. If the spread were smaller, the least representative
of some residue would lie above `A_1`, and `A` could avoid that residue. The consumer does
not control the offset of its value interval (it knows the spread, not where `A_0` sits
modulo `pi`), so a guarantee for every residue, in particular for `pi/2`, needs a full
`pi` of spread. The factor two in `2 pi` is unused.

## 3. What the program checks

The program has nine theorems. Six rest on assumptions, meaning their `given` antecedents are
implications; three are exact evaluations. None is a sorry. It checks:

* `the_error_arithmetic_keeps_the_difference_of_two_lower_models`: from
  `A_plus >= f_plus - eps`, `A_minus <= f_minus + eps`, `f_plus - f_minus >= delta` and
  `eps >= 0`, the conclusion `A_plus - A_minus >= delta - 2 eps` (section 4.2).
* `half_the_spread_survives_an_error_at_most_a_quarter_of_it`: from `delta > 0`,
  `0 <= eps <= delta/4`, the conclusion `delta - 2 eps >= delta/2 > 0`.
* `the_advance_spread_is_at_least_two_pi`: from `c0 > 0`, `p > 0`, `PI > 3`,
  `p^3 (2 PI) <= c0`, the chain `c0/p^3 >= 2 PI > PI > 0`.
* `a_target_within_one_pi_step_of_the_lower_value_lies_inside_the_value_interval`: the
  placement `a <= t`, `t < a + PI`, `a + PI <= b` gives `a <= t < b`; this is Lemma 2's
  target placement with no supremum.
* `consecutive_targets_are_exactly_pi_apart` and
  `the_least_target_above_the_lower_value_is_within_one_pi_step`: the spacing and overshoot
  arithmetic, for free reals `r, k` and free `PI`.
* `a_quarter_turn_advance_has_double_cosine_minus_one`: at the exact turns
  `A/PI = 1/2 + k`, the exact amplitude `turn(A/PI)` has real part `-1`, so `cos 2A = -1`.
  These are spot checks at `k = 0, 1, 2, 3, 4`; the identity for every real quarter turn is
  the addition formula, a hand step.
* `the_two_kepler_endpoint_bases_are_strictly_ordered` and
  `the_endpoint_bases_at_the_exact_sample_d_equals_a_quarter`: `0 < d(2-d) < 1 - d^2 < 1` for
  `0 < d < 1/2`, and the exact values `7/16 < 15/16` at `d = 1/4`.

The program does not and cannot prove continuity, the existence of the attained value, or the
supremum. It checks the scalar arithmetic that the hand proof of section 2 feeds to those
steps.

## 4. The instance on the band

### 4.1 Continuity of the advance in the eccentricity (J-CONT, consumer's input)

The consumer's `A` is the accumulated phase over one circuit,
`A = lam_1 - lam_0 = int_0^T n(z(s)) ds`, with `T` the return time to the section
`theta = 0 mod 2 pi`. Note 183 section 1 states that its normal form (1) keeps "the same
error estimates ... with any preassigned finite number of derivatives on a smaller domain",
and that "smooth dependence through one revolution, followed by Taylor expansion in `p`,
gives the differentiated estimates". On the compact band this gives a `C^1` dependence of the
return map and the return phase on the slow entries, hence continuity of `e |-> A(e)` on the
realised eccentricity interval.

This is a **reading** of note 183 section 1, the consumer's J-CONT. It is not proved here and
is not part of SJ-IVT, which takes continuity as a hypothesis. The section is transverse
because `d theta/dt = n = 1 + O(p^2) >= 1/2` for small `p`; that is the same reading.

### 4.2 The spread (J-KEPLER plus the band; the corrected constant)

J-KEPLER, the consumer's read join, is the outer-Kepler limit of note 183 (1) and (2) with
the elementary ellipse integral:

    A(e) = T_K(e) (1 + eta(e)),      T_K(e) = 2 pi / (p^3 sqrt(K) (1 - e^2)^(3/2)),
    |eta(e)| <= C p^2,                                                             (4.1)

uniformly on the compact band, with `C` fixed by the band data. Let
`f(e) = (1 - e^2)^(-3/2)`. On `[d, 1-d]`:

    f'(e) = 3 e (1 - e^2)^(-5/2) >= 3 d (1 - d^2)^(-5/2) =: m_1 > 0,
    f(e) <= (d(2 - d))^(-3/2) =: M_1,                                              (4.2)

The first bound holds because `f'` is strictly increasing on the window (its derivative is
`3(1+4e^2)(1-e^2)^(-7/2) > 0`), so its minimum is at `e = d`, where `1 - e^2 = 1 - d^2`. The
second holds because `f` is increasing and `1 - e^2 >= d(2-d)` on the window, so its maximum
is at `e = 1 - d`. The first bound is the corrected one: the
minimum of `f'` uses the base `1 - d^2`, not `d(2-d)` (section 0, item 1). The program checks
the base ordering that makes the distinction exact: `0 < d(2-d) < 1 - d^2`.

With `eta` bounded by (4.1), the two advances obey

    A(e_+) >= T_K(e_+) (1 - C p^2),      A(e_-) <= T_K(e_-) (1 + C p^2).

Hence, for `e_+ > e_-`,

    A(e_+) - A(e_-)
      >= (2 pi/(p^3 sqrt(K))) [ f(e_+) - f(e_-) - C p^2 (f(e_+) + f(e_-)) ]
      >= (2 pi/(p^3 sqrt(K))) [ m_1 (e_+ - e_-) - 2 C M_1 p^2 ].                  (4.3)

The first scalar step is the program's
`the_error_arithmetic_keeps_the_difference_of_two_lower_models` with
`f_plus = T_K(e_+)`, `f_minus = T_K(e_-)`, common error
`eps = C p^2 M_1 (2 pi/(p^3 sqrt(K)))`, and
`delta = (2 pi/(p^3 sqrt(K))) m_1 (e_+ - e_-)`; it gives the difference of the two advances at
least `delta - 2 eps`. The second uses (4.2).

Take a realised eccentricity interval with `e_+ - e_- >= delta_e > 0`, fixed by the band
(this is the band's realisation of its window, J-BAND/J-ATTAIN; see section 6). Choose
`p_1 > 0` with `2 C M_1 p_1^2 <= m_1 delta_e / 2`, i.e. `C M_1 p_1^2 <= m_1 delta_e / 4`
(the program's `half_the_spread_survives_an_error_at_most_a_quarter_of_it`). For
`0 < p <= p_1`:

    A(e_+) - A(e_-) >= (2 pi/(p^3 sqrt(K))) (m_1 delta_e / 2) =: c0 / p^3,
    c0 := (pi m_1 delta_e) / sqrt(K).                                              (4.4)

The constant `c0` depends only on the band data (`d, b0, b1, K` and the constant `C`), not
on `p` or `V`. Then choose `p_2 > 0` with `c0/p_2^3 >= 2 pi`, i.e. `p_2^3 <= c0/(2 pi)`.
For `0 < p <= min(p0, p_1, p_2)`,

    A(e_+) - A(e_-) >= c0/p^3 >= 2 pi > pi > 0.                                    (4.5)

The program's `the_advance_spread_is_at_least_two_pi` checks exactly (4.5)'s last two
inequalities from `p^3 (2 pi) <= c0` and `pi > 3`. The epsilon estimate (4.3) and the choice
of `p_1` are hand analysis; no float is used. The exact endpoint formula agrees:
`f(1-d) - f(d) = (d(2-d))^(-3/2) - (1-d^2)^(-3/2) > 0`, whose positivity is the strict
ordering of the same two bases, checked at `d = 1/4` as `7/16 < 15/16`.

### 4.3 The quarter turn at the saddle

Apply Lemma 2 on `I_e = [e_-, e_+]`, where `A` is continuous by 4.1 and the spread obeys
(4.5). With `r = pi/2`, there are `e_*` in `I_e` and an integer `k` with

    A(e_*) = pi/2 + k pi.                                                          (4.6)

At the corresponding band point the direction was fixed at `phi = 0`, so `Y1 = 0` and

    s = X Y1 = 0,        phi = arg(X + i Y1) = 0 in pi Z,        v = 0.           (4.7)

The slow field (5) of note 183 is `phi' = v`, `v' = Lambda X Y1`, so (4.7) is its fixed
point, the saddle of the consumer's section 5. The advance being a quarter turn gives
`cos 2A = -1 < 1`, the non-degenerate case used downstream by the consumer's section 3. That
downstream use is the consumer's, not this leaf's.

## 5. Consumer

Only one consumer is listed. I read
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
in full this pass (500 lines, sections 1 to 12, its join list and its checks).

* Section 4, lines 235 to 257, especially line 255: the consumer writes
  `range(A) >= Theta(p^-3) >> pi` and then "Since `A` is continuous in `e` (the slow data),
  `A mod pi` covers all of `[0, pi)` and attains `pi/2`." The reviewer's implicit join (b)
  is the step from the spread and continuity to the attained quarter turn. This leaf proves
  that step as Lemma 2.
* Section 1, part (iii): "On the band there is a slow point with `s = 0` and `A` a quarter
  turn". The point is (4.7).
* Section 5: the pointwise impossibility uses the saddle and the quarter turn. Unchanged.
* Section 12: the consumer's own blockers are S-SHIFT, S-ROWS, J-NFLAM and J-KEPLER. This
  leaf adds none of them; it removes the IVT step from the proof's hand steps, while those
  four remain, so the consumer stays proved-conditional.

No consumer statement is changed, no hypothesis is added, and nothing is weakened. The
consumer's `A` (the advance), `e = |A_ecc|`, `B(d, V)`, `s = X Y1` and slow field (5) are
matched symbol for symbol. The consumer's program theorem checks only `c0/p^3 >= pi`; this
leaf checks the stronger `c0/p^3 >= 2 pi` chain that the task states, and the interval step
needs just the weaker of the two.

## 6. What is joined by reading, and the analysis base

* **J-CONT (read).** Continuity of `e |-> A(e)` on the realised interval, from note 183
  section 1's smooth dependence through one revolution and its differentiated error
  estimates. It is the consumer's input; SJ-IVT takes it as a hypothesis. It is not proved
  here, and this leaf does not claim it.
* **J-KEPLER (read, the consumer's join).** The outer-Kepler limit (4.1) and the ellipse
  integral, from note 183 (1), (2). Used only in 4.2.
* **J-BAND / J-ATTAIN (read, open elsewhere).** The band's window `d <= e <= 1 - d` is the
  domain definition of r3-k4-cnew-rows section 1 (containment). That the band actually
  realises an eccentricity interval of length `delta_e` is J-ATTAIN, the open reading
  recorded by [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md) section 3. The rule
  SJ-IVT does not rest on it: at the join level the spread is a hypothesis. The consumer's
  spread derivation does need it, and this leaf records that rather than hiding it.
* **B0. Completeness of the reals.** Every nonempty subset of `R` bounded above has a least
  upper bound. The one non-algebraic input, used once in Lemma 1. Not provable in chemlean;
  see section 8.
* **B1. Ceiling property.** For every real `c` there is a unique integer `k` with
  `k - 1 < c <= k`; and `pi > 0`. Used once in Lemma 2.
* **B2. Sequential continuity.** A continuous `F` maps a convergent sequence to a
  convergent sequence with limit the value at the limit. Used in Lemma 1.

No other reading enters the rule. In particular the rule uses no differentiability, no mean
value theorem, no extreme value theorem, no compactness and no topology of images.

## 7. Sources actually read

* The consumer, in full this pass: header, sections 1 to 12, joins J-NFLAM, J-KEPLER,
  J-TRIG, J-DEF, J-CLASS-C, J-H3, the section 12 closure blockers, and the program theorem
  `the_kepler_period_spread_makes_the_advance_spread_exceed_pi`.
* [h6-shared-join-35-h-j-ivt](h6-shared-join-35-h-j-ivt.md) and its `.chem.py`, in full.
  This is the prior proof; nothing rests on it, and its constant error is corrected in
  section 0.
* [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md), in full, for J-ATTAIN and for the
  current state of the band join.
* [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4, read in full this pass (238
  lines). Used: the band `0 < b0 <= -B/p^2 <= b1 < K/2`, the normal form (1) and its
  differentiated error statement, the frame and `A = X f + Y1 g`, `W`, `R = Q/W`, the
  outer-Kepler limit, and the slow field (5).
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md), statement and section 1. Used: `B(d, V)` with
  `0 < d < 1/2` and `d <= |A| <= 1 - d`.
* [b4-p-parabolic-a2](b4-p-parabolic-a2-validated-prefix-soundness.md), sections 4, 5, 8
  and 9, read this pass. Used: the tree's own derivation of IVT from completeness, and its
  proof that IVT is not statable in chemlean and fails over the rationals. That leaf also
  read chemlean's `prover.py`, `every-case.md` and ADR 25; I did not re-read those three,
  and the non-expressibility claim is cited from that leaf, not independently checked here.
* [H-CLOSURE](H-CLOSURE.md) and [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md), read in full.
* Chemlean's [language.md](../../../chemlean/docs/specs/language.md), read before writing
  the program. No outside paper and no textbook. Nothing here is quoted without a read
  status. No float run.

## 8. Exact blockers to strict closure

1. **Completeness of the reals is not a chemlean claim.** IVT is existential; chemlean's
   `show` proves a quantifier-free universal comparison. The theorem fails over `Q`
   (`t^2 - 2` on `[1,2]` has no rational root), so it does not follow from the ordered-field
   rules. Removing this needs a new chemlean proof rule, a change to chemlean with its own
   tests and ADR, which is outside this leaf and forbidden here.
2. **The instance's continuity is read, not derived (J-CONT).** It is note 183 section 1's
   smooth-dependence sentence, the consumer's input. A proof would need a flow-smoothness
   analysis base, no better than the reading.
3. **The instance's spread rests on J-KEPLER and on J-ATTAIN.** The outer-Kepler limit is
   the consumer's read join, and the realised eccentricity interval is the open reading of
   the band. At the join level both are hypotheses; naming them is the honest scope.
4. **No independent second-agent check of this file.** [H-CLOSURE](H-CLOSURE.md) requires
   one; a single author pass cannot certify itself, and this is attempt a3 of an independent
   series, not a separate reviewer's verdict.

There is no `sorry`, no open reduction, no missing case and no new read join in the rule.
The exact statement is proved; the honest status is `proved-conditional`, with
`strict_closed = false`.

## 9. Checks and exact outputs

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-5-h-j-ivt-a3.chem.py
    uv run chemlean --sorries three_bodies/leaves/h7-shared-5-h-j-ivt-a3.chem.py
    uv run ruff check three_bodies/leaves/h7-shared-5-h-j-ivt-a3.chem.py
    uv run ruff format --check three_bodies/leaves/h7-shared-5-h-j-ivt-a3.chem.py

Exact outputs:

    h7-shared-5-h-j-ivt-a3.chem.py: ok (9 theorems; resting 6 on assumptions)
    h7-shared-5-h-j-ivt-a3.chem.py: ok (9 theorems; resting 6 on assumptions)
    All checks passed!
    1 file already formatted

Both chemlean lines exit 0 and `--sorries` lists no sorry. The six resting on assumptions are
the six implication theorems; the three exact theorems (the spacing identity, the quarter-turn
spot check, and the endpoint sample) rest on nothing. `pytest` and `--sorries` on
`general_theorem.chem.py` were not run: this leaf imports no other program and edits no file
that program uses. Only the two owned files were written; no other file was edited, chemlean
was not touched, and no commit was made.
