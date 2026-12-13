# r3-k7-clock-turn-integrals: integrals over a turn (serves k7-clock, kind textbook)

Status: **proved-conditional.** Every statement (i) to (iv) is true as posed and has a
complete hand proof below. The one quoted fact is pi < 3.1416. The program
[r3-k7-clock-turn-integrals.chem.py](r3-k7-clock-turn-integrals.chem.py) checks the
arithmetic exactly. chemlean has no integral, so the calculus stays four named sorries.
`chemlean` says "not finished (8 theorems; resting 4 on sorry, 1 on assumptions)". `--sorries`
lists exactly these four: `sorry_integral_of_cos_sin_over_a_period`,
`sorry_integral_of_abs_sin_over_a_turn`, `sorry_integral_of_one_minus_cos`,
`sorry_nonnegative_integrand_monotone_in_the_end_point`.

## Joins by reading, and sources

* **Source.** [r2-g6a-clock-lemma.md](r2-g6a-clock-lemma.md) section 4 and the program
  `sorry_integrals_over_a_turn`: **read**. Nothing else was used. No outside paper.
* **J1.** pi < 3.1416 is classical (Archimedes gives pi < 22/7). **Quoted, not proved.**
  Nothing here depends on it except the numbers 6.53 and 7 in section 6.
* **J2.** The calculus is textbook: fundamental theorem of calculus, the integral of a
  continuous function over a period, and monotonicity of the integral. It is used as known
  and written out by hand below. The program does not check it (four sorries).
* **J3.** Reading: the arithmetic in section 6 is the same arithmetic as in the clock lemma
  (`4 * 39.2 < 157`, `2 pi (1 + .0392) < 6.53 < 7`). The step from these numbers to (b) and
  (c) of the clock lemma is the consumer's, not shown here.
* No float is used anywhere.

## The statement

For real a, b and every tau in [0, 2 pi]:

* (i) int_0^{2 pi} (1 + a cos u + b sin u) du = 2 pi.
* (ii) int_0^{2 pi} |sin u| du = 4, hence int_0^tau |sin u| du <= 4.
* (iii) int_0^tau (1 - cos u) du = tau - sin tau <= 2 pi.
* (iv) if k >= 0 is integrable on [0, 2 pi], then int_0^tau k <= int_0^{2 pi} k.

Also: pi < 3.1416.

Nothing is false or ill-posed. A remark: (iv) needs only integrability and k >= 0, not
continuity. In the use, k(tau) = 1 + (r0 - 1) cos tau + y0 sin tau is continuous, and
k >= 0 is a separate fact of the clock lemma (it uses e0 <= 1), not shown here.
Part (i) alone needs no sign.

## 1. Tools

* **FTC.** If F is C^1 on [0, T], then int_0^T F' = F(T) - F(0).
* **Periodicity.** sin and cos have period 2 pi, so sin(2 pi) = sin 0 = 0 and
  cos(2 pi) = cos 0 = 1.
* **Monotone integral.** If g >= 0 is integrable on [c, d], then int_c^d g >= 0, and
  int_a^d g = int_a^c g + int_c^d g (additivity).

## 2. Part (i)

An antiderivative of 1 + a cos u + b sin u is F(u) = u + a sin u - b cos u. Check:
F'(u) = 1 + a cos u + b sin u. By FTC,

    int_0^{2 pi} (1 + a cos u + b sin u) du = F(2 pi) - F(0)
        = (2 pi + a * 0 - b * 1) - (0 + a * 0 - b * 1) = 2 pi.

The a and b terms vanish because sin and cos return to their starting values after a turn.
(Program: `sorry_integral_of_cos_sin_over_a_period`.)

## 3. Part (ii)

On [0, pi], sin u >= 0, so |sin u| = sin u there. On [pi, 2 pi], sin u <= 0, so
|sin u| = -sin u. An antiderivative of sin is -cos. By FTC and additivity,

    int_0^{2 pi} |sin u| du = int_0^pi sin u du + int_pi^{2 pi} (-sin u) du
        = (-cos pi + cos 0) + (cos 2 pi - cos pi) = (1 + 1) + (1 + 1) = 4.

Why sin >= 0 on [0, pi] and <= 0 on [pi, 2 pi]: standard. sin is positive on (0, pi) and
sin(u + pi) = -sin u, so sin is non-positive on [pi, 2 pi].

For tau in [0, 2 pi]: |sin| >= 0, so the tail int_tau^{2 pi} |sin| >= 0 (section 1), and
int_0^tau |sin| = 4 - int_tau^{2 pi} |sin| <= 4.
(Program: `sorry_integral_of_abs_sin_over_a_turn`.)

## 4. Part (iii)

An antiderivative of 1 - cos u is G(u) = u - sin u. By FTC,
int_0^tau (1 - cos u) du = G(tau) - G(0) = tau - sin tau.

For the bound, G' = 1 - cos >= 0 everywhere, so G is non-decreasing (mean value theorem, or
the integral form: G(2 pi) - G(tau) = int_tau^{2 pi} (1 - cos) >= 0). Hence for tau <= 2 pi,
G(tau) <= G(2 pi) = 2 pi - sin(2 pi) = 2 pi.

Do not argue with "tau <= 2 pi and sin tau >= 0". That is false for tau in (pi, 2 pi),
where sin tau < 0. The monotone argument is the right one. (Check: tau = 3 pi / 2 gives
tau - sin tau = 3 pi / 2 + 1, about 5.71, below 2 pi, about 6.28.)
(Program: `sorry_integral_of_one_minus_cos`.)

## 5. Part (iv)

Let k >= 0 be integrable on [0, 2 pi] and tau in [0, 2 pi]. By additivity,
int_0^{2 pi} k = int_0^tau k + int_tau^{2 pi} k. The second term is >= 0, because k >= 0
(section 1). So int_0^tau k <= int_0^{2 pi} k. This is the same argument as in (ii) and
in the first line of (iii). It is the one used there with k = |sin|.
(Program: `sorry_nonnegative_integrand_monotone_in_the_end_point`.)

Combined with (i): if k(u) = 1 + a cos u + b sin u >= 0 on [0, 2 pi], then
int_0^tau k <= 2 pi.

## 6. The numbers

All exact rationals, checked by the program (no sorry):

* `four_times_39_2_below_157`: 4 * 39.2 = 156.8 < 157.
* `two_pi_clock_time_below_7_with_pi_3_1416`: with pi < 3.1416 (J1),
  2 pi (1 + 39.2 * .001) < 2 * 3.1416 * 1.0392 = 6.52950... < 6.53 < 7. The monotone step
  (a smaller pi gives a smaller product) is trivial: all factors are positive.
* `two_pi_clock_time_below_7_for_all_lambda_up_to_001`: the same for every 0 < lam <= .001,
  so the bound 6.53 is for lam = .001 and the bound 7 is for all lam in range.
* `two_pi_clock_time_below_7_with_pi_22_over_7`: with pi < 22/7 the product is
  (44/7)(1.0392) = 6.5322... . That is **not** below 6.53, but it is below 7, and 7 is all
  the clock lemma needs. So if one takes the 22/7 route, "6.53" must be replaced by "6.54"
  or just "< 7". This is the one place where the task text's "redo the 6.53 arithmetic"
  matters. The program shows t < 7 and t > 6.53 for 22/7.

## What is checked, what is by hand

* **Checked by program (exact):** the three numerical inequalities of section 6.
* **By hand, named sorries:** sections 2 to 5 (four sorries). Each is a one-line FTC or
  additivity argument. Nothing is left open, but the program does not see it.
* **Quoted:** pi < 3.1416 (J1).

So the leaf is "proved" in the sense of a complete hand proof, and is marked
**proved-conditional** for the program: four sorries stand for the textbook calculus, and
J1 is quoted. Taken with the sibling leaf, it closes the by-hand content of
`sorry_integrals_over_a_turn` in `r2-g6a-clock-lemma.chem.py`. That file was not edited.
