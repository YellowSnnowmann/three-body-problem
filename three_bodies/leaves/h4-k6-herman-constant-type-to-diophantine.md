# h4-k6-herman-constant-type-to-diophantine: the constant-type dictionary, the exact golden constant, and the obstruction at the interface

Round 4 leaf, under core `k6-herman`, escalation pass. Program:
[h4-k6-herman-constant-type-to-diophantine.chem.py](h4-k6-herman-constant-type-to-diophantine.chem.py)
(27 theorems, none false, 1 named `sorry` **T**, waited for by the note and the collecting theorem).

This leaf supplies the number theory of the "independent finite-smoothness twist engine": it proves
the dictionary between *constant type* and the *Diophantine condition*, and computes the exact
Markoff constant of the frequency the h43 map uses. It records the one analytic input the strategy
needs (a smallness threshold `eps0 > 0`), and, this pass, it states and proves the **obstruction at
the interface** between that input and the parent's conclusion.

**Verdict: proved-conditional, strict closure = no.** Everything number-theoretic is proved, with no
`sorry` and no read join. The leaf cannot be `strict_closed`: the eps0 note asserts the *positivity*
of the smallness constant of the finite-smoothness twist theorem **T**, and that positivity is exactly
**T**'s existence content; a read proof is itself a read join. Sections 3 to 6 prove the arithmetic.
Section 7 states, precisely, why the analytic input is irreducible and exactly what the lemma can and
cannot hand the parent.

**What this escalation changed (beyond the previous pass).**

1. **The continued-fraction core is now checked for every `n`, not only `n = 1, 2`.** The previous
   program verified the determinant identity and the error formula at `n = 1, 2` and left "holds for
   every `n`" as a hand join. The program now proves, by induction (`repeats`), the determinant
   identity `p_n q_{n-1} - p_{n-1} q_n = (-1)^{n-1}` **and** the sign/error identity
   `q_{n-1} beta_n - q_n beta_{n-1} = (-1)^n` for every `n`
   (`the_convergent_recurrence_and_sign_for_every_n`). Only the tail value formula (which needs a
   division by an unknown) stays a hand step.
2. **`Int` is now proved by an explicit finite descent**, not by "the roots are irrational" (section 5).
3. **The exact constant is turned into a licensed gain.** Using the exact Markoff constant `g0` rather
   than the admissible `1/4` multiplies the theorem's threshold `C1 gamma^2` by `(4 g0)^2 > 2`
   (section 5, `the_threshold_gain_from_the_exact_markoff_constant`).
4. **The obstruction is stated and machine-checked.** The constant-shear family is exact,
   area-preserving, in the h43 normal form, with frequency `g0`, with an arbitrarily small
   displacement, with a *translated* graph (so **T is not contradicted**) and with **no** invariant
   graph. So (a) `eps0 > 0` is a genuinely dynamical quantity the arithmetic cannot supply, and (b)
   the lemma's translated-graph output does **not** by itself give the parent an invariant circle —
   the intersection-property input is indispensable, with an explicit witness (section 7).
5. **A first-hand source correction, and the finite-smoothness alternatives are located.** Liu–Wang
   arXiv:2502.10969 is read first-hand this pass and is **model-specific** (Theorem 1.1 is stated only
   for the special generating functions (2)); so it does not state the general theorem. The obtainable,
   published, finite-smoothness KAM theorems for Hamiltonian systems (Salamon; Koudjinan; Bounemoura)
   and the twist-map-to-Hamiltonian suspension are located and recorded as **leads**, with the exact
   unread step named and nothing rested on them (section 7).

## 1. What the lemma is, and why it is needed

The strategy "independent finite-smoothness twist engine" runs the h43 return map

```
F_p(theta, r) = (theta + gamma0 + r, r + phi_p(theta, r)) on T x [-1, 1],   gamma0 = (sqrt 5 - 1)/2
```

through a finite-smoothness invariant-curve theorem for exact area-preserving twist maps. That
theorem has a number-theoretic hypothesis (the frequency `alpha` must be of constant type, with
Markoff constant `gamma`) and a smallness threshold `eps0 > 0`. The lemma's job is the number theory:
(a) show that "constant type" and the Diophantine condition are the same thing, so the hypothesis can
be stated in either form; (b) compute the exact Markoff constant `g0` of `gamma0`; and (c) record how
`eps0` depends on the data, so that only its positivity enters. This is what makes the numeric
constants `5.8 / 0.081`, the threshold `29/80` and the pair `5 / 0.154` irrelevant: with the theorem
in existential form only `eps0 > 0` is used.

## 2. Definitions

Let `alpha` be irrational.

- **Continued fraction**: the algorithm `x_0 = alpha`, `a_n = floor(x_n)`,
  `x_{n+1} = 1/(x_n - a_n)`; convergents `p_n/q_n` with `p_{-1} = 1, q_{-1} = 0`, `p_0 = a_0, q_0 = 1`,
  and `p_n = a_n p_{n-1} + p_{n-2}`, `q_n = a_n q_{n-1} + q_{n-2}`. The **tail** is `theta_n = x_{n+1}`.
  Write `beta_n = q_n alpha - p_n`.
- **Constant type**: `alpha` is of constant type when the partial quotients `a_1, a_2, ...` are
  bounded, equivalently when `|alpha - p/q| >= gamma/q^2` for all `p/q` and some `gamma > 0`
  (section 4).
- **Markoff constant**: `gamma(alpha) = inf_{p/q, q >= 1} q^2 |alpha - p/q| = inf_{q >= 1, p} q |q alpha - p|`.
  The infimum includes `q = 1`; for `alpha = gamma0` it is attained at `q = p = 1` and equals `g0`
  (section 5). The classical `1/sqrt 5` is a *limit* along the convergents and does **not** satisfy
  the "for all `q >= 1`" condition (it fails at `q = 1`, since `|gamma0 - 1| = g0 < 1/sqrt 5`).
- **Diophantine condition**: `|q alpha - p| >= gamma/q` for all `p in Z`, `q >= 1`. It holds for a
  given `gamma` iff `0 < gamma <= gamma(alpha)`.

## 3. The continued fractions, proved, with no limit

**Lemma C1 (the algorithm never stops; the tail is above one).** For every `n`, `x_n` is irrational
and `x_n - a_n in (0, 1)`. For `n >= 0`, `theta_n = x_{n+1} > 1`; for `n >= 1`, `x_n > 1` and
`a_n >= 1`. *Proof.* `x_0 = alpha` irrational, so `{alpha} in (0,1)` is irrational, so
`x_1 = 1/{alpha} > 1` is irrational. Inductively `x_n` irrational gives `x_n - a_n in (0,1)`
irrational, so `x_{n+1} = 1/(x_n - a_n) > 1` irrational, and `x_n > 1` for `n >= 1` gives
`a_n = floor(x_n) >= 1`. QED.

**Lemma C2 (denominators grow).** `1 = q_0 <= q_1 <= q_2 < q_3 < ...` and `q_n -> infinity`; so for
every `q >= 1` there is `n >= 0` with `q_n <= q < q_{n+1}`. *Proof.* `q_0 = 1`, `q_1 = a_1 >= 1`. For
`n >= 3`, `q_n = a_n q_{n-1} + q_{n-2} >= q_{n-1} + 1 > q_{n-1}`; and `q_2 = a_2 a_1 + 1 > q_1`. So
`q_n` is strictly increasing from `n = 1`, hence unbounded. QED.

**Lemma C3 (finite value identity).** For every `n >= 0`,
`alpha = (p_n theta_n + p_{n-1}) / (q_n theta_n + q_{n-1})`. *Proof.* Induction. `n = 0`:
`(a_0 x_1 + 1)/x_1 = a_0 + (alpha - a_0) = alpha`. Step: `x_{n+1} = a_{n+1} + 1/x_{n+2}` turns the
`n`-formula into the `n+1`-formula after multiplying numerator and denominator by `x_{n+2} > 0`. QED.
(Program: the cross-multiplied identity at `n = 1, 2`.)

**Lemma C4 (determinant).** `p_n q_{n-1} - p_{n-1} q_n = (-1)^{n-1}` for every `n >= 0`.
*Proof.* With `v_k = (q_k, p_k)`, `v_n = a_n v_{n-1} + v_{n-2}`, so `det(v_n, v_{n-1}) = det(v_{n-2}, v_{n-1}) = -det(v_{n-1}, v_{n-2})`:
the sign flips each step; `det(v_0, v_{-1}) = q_0 p_{-1} - q_{-1} p_0 = 1`. QED.

**Lemma C5 (error formula and signs).** For every `n >= 0`,
`beta_n = q_n alpha - p_n = (-1)^n / (q_n theta_n + q_{n-1})`; the signs of `beta_n` and
`beta_{n+1}` are opposite, and `|beta_n| = 1/(q_n theta_n + q_{n-1})`. *Proof.* From C3,
`alpha - p_n/q_n = (q_n p_{n-1} - p_n q_{n-1}) / (q_n (q_n theta_n + q_{n-1})) = (-1)^n / (q_n (q_n theta_n + q_{n-1}))`
by C4; multiply by `q_n > 0`. The sign `(-1)^n` alternates. Equivalently, using `theta_n = -beta_{n-1}/beta_n`
(which follows from C3), the formula reads `q_{n-1} beta_n - q_n beta_{n-1} = (-1)^n`. QED.

**Lemma C6 (Legendre identity).** `q_{n+1} |beta_n| + q_n |beta_{n+1}| = 1`. *Proof.* By C4 at `n+1`,
`q_n p_{n+1} - q_{n+1} p_n = (-1)^n`, so `q_{n+1} beta_n - q_n beta_{n+1} = (-1)^n`. By C5 the two
`beta`'s have opposite signs, so the left side has size `q_{n+1}|beta_n| + q_n|beta_{n+1}| = 1`. QED.

**Machine-checked for every `n` (new this pass).** The determinant identity C4 and the cross-multiplied
error formula C5 (in the form `q_{n-1} beta_n - q_n beta_{n-1} = (-1)^n`) are now proved for every `n`
by induction. The state is `(p_n, p_{n-1}, q_n, q_{n-1}, beta_n, beta_{n-1}, (-1)^{n-1})`, the step is
the recurrence `p_{n+1} = a_{n+1} p_n + p_{n-1}` (the same for `q` and `beta`) and `(-1)^n -> (-1)^{n+1}`,
and the two invariants kept are `m (p_n q_{n-1} - p_{n-1} q_n) = 1` and
`q_{n-1} beta_n - q_n beta_{n-1} = -m` with `m = (-1)^{n-1}`
(`the_convergent_recurrence_and_sign_for_every_n`; `repeats` takes it because it is polynomial). The
tail formula C3 itself stays a hand step, because `theta_{n+1} = 1/(theta_n - a_n)` divides by an
unknown and the prover has no division by an unknown.

The only other inputs are (i) that a nonzero irrational has a nonzero fractional part whose reciprocal
is irrational (C1), and (ii) induction. No limit, no convergence, and no quoted continued-fraction
theorem is used.

## 4. The dictionary, both directions

**Lemma B (best approximation of the second kind).** For every `n`, every `p in Z`, and every `q`
with `1 <= q < q_{n+1}`, `|q alpha - p| >= |beta_n|`, with equality only at `(p, q) = (p_n, q_n)`.
*Proof.* By C4, `det(v_n, v_{n+1}) = ±1`, so `{v_n, v_{n+1}}` is a `Z`-basis of `Z^2`: write
`(q, p) = u v_n + w v_{n+1}`, `u, w in Z`. Then `q = u q_n + w q_{n+1}` and
`q alpha - p = u beta_n + w beta_{n+1}`. By C5, `beta_n = s b` and `beta_{n+1} = -s c` with `s = ±1`,
`b = |beta_n| > 0`, `c = |beta_{n+1}| > 0`.
- `u >= 0, w >= 0`: `q = u q_n + w q_{n+1}` with `0 < q < q_{n+1}` forces `w = 0`, `u >= 1`, so
  `|q alpha - p| = u b >= b`, equality iff `(p, q) = (p_n, q_n)`.
- `u <= 0, w <= 0`: `q <= 0`, contradicting `q > 0`.
- opposite signs: `u b` and `-w c` share a sign, so `|u b - w c| = |u| b + |w| c >= b`. QED.

**Theorem D1 (constant type implies Diophantine, `gamma = 1/(A+2)`).** If `a_m <= A` for all
`m >= 1`, then `|q alpha - p| >= 1/((A+2) q)` for all `p in Z`, `q >= 1`. *Proof.* Fix `p, q`, choose
`n` maximal with `q_n <= q` (C2); then `q_n <= q < q_{n+1}`. By B, `|q alpha - p| >= |beta_n|`; by C5,
`|beta_n| = 1/(q_n theta_n + q_{n-1})`; by C3, `theta_n = a_{n+1} + 1/theta_{n+1} <= a_{n+1} + 1 <= A+1`
(C1); and `q_{n-1} <= q_n`. So `q_n theta_n + q_{n-1} <= (A+1) q_n + q_n = (A+2) q_n`, whence
`q_n |beta_n| >= 1/(A+2)` and `q |beta_n| >= 1/(A+2)`. As `p, q` were arbitrary, the bound holds with
`gamma = 1/(A+2)`. QED. (Program: `the_tail_and_denominator_give_the_diophantine_bound`.)

**Theorem D2 (Diophantine implies constant type, `A <= 1/gamma`).** If `|q alpha - p| >= gamma/q` for
all `p in Z`, `q >= 1`, then `a_m <= 1/gamma` for all `m >= 1`. *Proof.* Apply the condition to the
convergents `(p_n, q_n)` and `(p_{n+1}, q_{n+1})` and put both into C6:
`1 = q_{n+1}|beta_n| + q_n|beta_{n+1}| >= gamma (q_{n+1}/q_n + q_n/q_{n+1}) >= gamma q_{n+1}/q_n`, so
`q_{n+1}/q_n <= 1/gamma`; and `q_{n+1} = a_{n+1} q_n + q_{n-1} >= a_{n+1} q_n` gives `a_{n+1} <= 1/gamma`.
As `n` was arbitrary, the partial quotients are bounded. QED. (Program:
`the_diophantine_bound_bounds_the_partial_quotient`.)

Thus `a_m <= A` gives the condition with `gamma = 1/(A+2)`, so `1/(A+2) <= gamma(alpha)`; and the
condition with `gamma` gives `a_m <= 1/gamma`. In particular `gamma(alpha) > 0` iff `alpha` is of
constant type iff the partial quotients are bounded iff the Diophantine condition holds for some
`gamma > 0`. D2 uses only the finite Legendre identity (no tail).

## 5. The exact Markoff constant of the golden mean

Let `s = sqrt 5`, and take the h43 frequency and constant

```
alpha = gc = (s - 1)/2 = [0; 1, 1, 1, ...],   g0 = (3 - s)/2 = 1 - gc,   gc' = -(s + 1)/2.
```

**Elementary facts.** `gc + gc' = -1`, `gc - gc' = s`, `gc gc' = (1 - s^2)/4 = -1` at `s^2 = 5`;
`g0 in (0.3819, 0.382)`, so `g0 > 1/4`; `g0 (g0 + s) = (9 - s^2)/4 = 1` at `s^2 = 5`. (Program:
`the_golden_constant_g0_lies_in_the_stated_interval`, `the_golden_conjugate_identities`.)

**Resultant identity.** For integers `p, q`,
`(q gc - p)(q gc' - p) = p^2 + p q - q^2 + q^2 (5 - s^2)/4`; at `s^2 = 5` the last term vanishes, so
the product is `p^2 + p q - q^2` (program: `the_golden_product_identity`).

**Lemma Int (proved this pass by finite descent).** `p^2 + p q - q^2 != 0` for every integer `p`
and every integer `q >= 1` (the descent below needs no sign on `p`); hence `|p^2 + p q - q^2| >= 1`. *Proof.* Suppose `4(p^2 + p q - q^2) = (2p+q)^2 - 5 q^2 = 0`,
so `(2p+q)^2 = 5 q^2` with `q >= 1`. Then `5 | (2p+q)^2`, so `5 | (2p+q)` (`5` is prime); write
`2p+q = 5 r`. Then `25 r^2 = 5 q^2`, so `5 | q^2`, hence `5 | q`; write `q = 5 s`. Then `25 s^2 = 5 r^2`,
so `5 | r`. Finally `2p = 5r - q = 5r - 5s = 5(r - s)`, so `5 | p`. Substituting `p = 5p'`, `q = 5q'`
into `(2p+q)^2 = 5 q^2` gives `(2p'+q')^2 = 5 q'^2`, so `(p', q')` is another solution with
`1 <= q' = q/5 < q`. Infinite descent in the positive integer `q` is impossible. QED.
(The previous pass wrote "the roots `(-1 ± s)/2` are irrational"; that is equivalent but needs the
irrationality of `sqrt 5`. The descent above is elementary and needs nothing about `sqrt 5`.)

**Theorem 5.1.** `gamma(gc) = inf_{q >= 1, p} q |q gc - p| = g0`. *Proof.*
- *Lower bound.* Let `e = |gc - p/q|`, `e' = |gc' - p/q|`, `w = g0 + s`. Then `gc - gc' = s` gives
  `e' <= e + s`, and `g0 w = 1` (hand, `s^2 = 5`); by the resultant identity and Int, `e e' q^2 >= 1`.
  If `e >= g0`, then `q^2 e >= g0`. If `e < g0`, then `e' <= e + s < g0 + s = w`, so
  `q^2 e w > q^2 e e' >= 1 = g0 w`, whence `q^2 e > g0`. Either way `q |q gc - p| >= g0`. (Program
  `the_golden_markoff_lower_bound` checks the abstract real lemma: `g > 0, w > g, g w <= 1, q >= 1,
  u > 0, v > 0, v <= u + (w - g), u v q^2 >= 1` imply `q^2 u >= g`.)
- *Attainment.* At `q = p = 1`, `q |q gc - p| = 1 - gc = g0`
  (program `the_golden_markoff_attains_g0_at_q_one`). So the infimum is exactly `g0`. QED.

**Independent route over `q >= 2`** (sibling [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) §2).
For `q >= 2` take `p` the nearest integer, so `e = |q gc - p| <= 1/2`, and let `v = |q gc' - p| <= e + q s`.
Then `e v = |p^2 + p q - q^2| >= 1` (Int), so `q e >= q/(1/2 + q s) >= 2/(1/2 + 2 s) > (3 - s)/2`. This
route needs no `q = 1` case and confirms the `q >= 2` half. (Programs `the_markoff_constant_for_q_at_least_two`
and `markoff_constant_of_the_golden_number_for_q_equal_one` for the `q = 1` half: `p <= 0` gives
`|gc - p| >= gc > g0` by `s > 2`; `p >= 1` gives `|gc - p| >= 1 - gc = g0`.) The two routes partition
`q` into `q = 1` and `q >= 2` and agree; `the_golden_markoff_constant_is_exactly_g0` collects them.

**Corollary (the frequency is Diophantine with constant `1/4`).** Since `gamma(gc) = g0 > 1/4`, for
every `p, q >= 1`, `|q gc - p| >= (1/4)/q` (program `the_golden_number_is_diophantine_with_constant_a_quarter`).

**Corollary (gain, new this pass).** The theorem's threshold is `C1 gamma^2`. Using the exact Markoff
constant `gamma = g0` instead of the admissible `1/4` multiplies it by `(g0/(1/4))^2 = (4 g0)^2 > 2`
(program `the_threshold_gain_from_the_exact_markoff_constant`: `s < 9/4` gives `16 g0^2 = 4(3-s)^2 > 2`).
So the exact constant does not merely have the right order; it buys a factor above two in the licensed
smallness. This is what the parent should cite: `gamma = g0`, `delta = 1`, threshold `C1 g0^2 > 2 C1/16`.

## 6. The smallness constant, read from the theorem

The statement used, in the form the h43 map needs (read from the Numdam text of the printed page; the
sibling [h4-k6-herman-read-russmann-finite-smooth](h4-k6-herman-read-russmann-finite-smooth.md) reads
and transcribes the proof body):

**Theorem T (Herman, Astérisque 103–104 (1983), ch. IV, Théorème 5.4, and 5.6 for `k = 3`).** Let
`k >= 4` (resp. `k = 3`), `0 < beta < 1`, and let `alpha` be of constant type with Markoff constant
`gamma`. There are constants `C1, C2 <= 1`, depending only on `k + beta`, such that if `2 >= delta >= gamma`
and `F(theta, r) = (theta + r + alpha, r + phi(theta, r))` on `T x [-delta, delta]` is of class
`C^{k+beta}` with `||phi||_{C^{k+beta}} <= C1 gamma^2`, then `F` **translates** a circle `C`, the graph
of `psi in C^{k-1+beta}(T)`, by some `lambda in R`, with
`||psi||_{C^{k-1+beta}} + |lambda| <= C2 gamma^{-1} ||phi||_{C^{k+beta}}`.

The threshold is therefore `eps0 = C1 gamma^2`, `C1 = C1(k + beta) in (0, 1]`.

**The dependence set.** The printed 5.4 is stated for the **normalized form** (`theta + r + alpha`,
twist exactly `1`); its data are `(k + beta, gamma)`, together with the strip bound `delta` (fixed at
`1` for h43; `delta >= gamma` holds since `1 > g0`). The **general** theorem, Herman's Scolie 5.3(b),
is stated for `F_1(theta, r) = (theta + t(r) + alpha + phi_1, r + phi_2)` with twist bounds
`tau0 <= t' <= M0` (and the intersection property); its data are
`(k + beta, tau0, M0, delta, alpha's Diophantine data)`, which is the task's list
`(gamma, tau, tau0, M0, a, b, r)`. The h43 map `F_p` is **already in the normalized form**
(`phi_1 = 0`, twist exactly `1`), so only `(k + beta, gamma, delta = 1)` enter for it.

**Why `eps0 > 0`.** The constant `C1` is *positive*, not merely `<= 1`: a value `C1 <= 0` would make
the hypothesis `||phi|| <= C1 gamma^2` force `phi = 0` and the theorem vacuous. So `eps0 > 0` is
exactly the theorem's existence content — a *read* fact.

**The scalar consequences, proved.** With `C1 > 0` and `gamma > 0`, `eps0 > 0`; and if
`gamma1 >= gamma2 > 0` then `eps0(gamma1) >= eps0(gamma2)` (pure scalar facts,
`the_smallness_constant_is_positive_and_increasing_in_gamma`). **Caveat:** this monotonicity is proved
from the *displayed* form `eps0 = C1 gamma^2` of the special (normalized) theorem. The general Scolie
5.3(b) threshold may carry a different dependence on `gamma` and on `tau0, M0`; that dependence is
only *read*, not proved here. For the h43 map the special form is the one that applies, so the
monotonicity used by the parent is the shown one.

**The threshold in `p`.** If `||phi_p||_{C^5} <= K p` for `0 < p <= 1` (sibling
[r3-k6-herman-c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md)) and a `C^5` norm bounds
the `C^{4+beta}` norm by a factor three (sibling `read-russmann-finite-smooth` §10), then with
`p0 = min(1, eps0/(3K)) > 0` we have, for `0 < p <= p0`, `||phi_p||_{C^{4+beta}} <= 3 K p <= eps0`. This
is `d`-free and `p`-free (`a_positive_threshold_survives_the_smallness_constant`).

## 7. The precise status of the analytic input, and the obstruction at the interface

This is the escalation's new content. It has three parts.

**(A) What is genuinely a read join, and what is not.** Parts (a) and (b) of the lemma, and all the
scalar content of (c), are *shown* — sections 3 to 6, machine-checked where the prover can carry it,
hand-proved otherwise. Part (c)'s *positivity* is **T**, a read statement. The Herman route reads
Astérisque 103–104 IV.5.4 down to Herman's own chapter II–III cohomological lemmas and Schauder–Tychonoff
(named `sorry` in the sibling). The one genuinely *independent* finite-smoothness engine is Rüssmann's,
and both Rüssmann sources remain **unobtained** (re-searched this pass: Rüssmann 1970 is not
digitised — GDZ stops before 1900 — and LNM 1007 is behind the Springer paywall). So there is no
obtainable source with a *read complete proof*; reading a proof would in any case still be a read join.

**(B) A first-hand source correction, and the finite-smoothness alternatives located.** Liu & Wang,
"Moser's twist theorem revisited" (arXiv:2502.10969; DCDS 2026), was **read first-hand this pass**.
Their Theorem 1.1 is stated **only** for the special generating functions
`G_n(x, x') = 1/2 (x - x')^2 + q_n^{-(4+eps)} V(q_n x')` (their equation (2)), i.e. a model family
depending on `alpha`; it is **not** a general twist-map theorem. This confirms the sibling's reading
(and the previous pass's note) by first hand, and confirms that nothing may rest on Liu–Wang for the
general theorem. The obtainable, published, readable finite-smoothness KAM results are for
**Hamiltonian systems**, not twist maps: Salamon (2004, single-torus, `l > 2d`); Koudjinan (JDE 2020,
`l > 2 nu > 2d >= 4`, so `d >= 2`); Bounemoura (JEP 2020, positive measure, `l > 2(tau+1)`). The
twist-map-to-Hamiltonian suspension is documented (Bounemoura, arXiv:1801.03343, "The case of a twist
map"; Schließauf's thesis, Köln 2022, citing Moser 1986): an exact symplectic twist map of the annulus
is the time-`2 pi` map of a periodic one-degree-of-freedom Hamiltonian, whose Legendre condition is
the twist; in the iso-energetic reading of the annulus this is the `d = 2` case of the Hamiltonian
statements (Koudjinan's own remark: Herman's annulus counterexample "corresponds in the Hamiltonian
context to `d = 2` and `l = 4 - iota`"). **These are recorded as leads only, and nothing rests on
them:** for the annulus (`d = 2`, `tau = 1` for constant type) the hypotheses read `l > 2 nu = 4`,
i.e. `C^5`, which is exactly the h43 interface — but whether Koudjinan's or Salamon's statements, so
read, apply verbatim (their Diophantine normalisation, the non-degeneracy, and the transfer of the
invariant *circle* through the suspension) is **not verified here**. Resolving this is the concrete
way to give **T** a *read* proof by a different author; it is left as the named lead.

**(C) The obstruction at the interface (new, machine-checked).** The constant-shear family

```
F_eps(theta, r) = (theta + r + gc, r + eps) on T x [-1, 1],   eps in R,
```

is an exact area-preserving twist map in the h43 normal form: its generating function is
`S(theta, theta') = (theta - theta')^2/2 + gc (theta - theta') + eps theta'`
(with `-d_1 S = theta' - theta - gc = r`, `d_2 S = theta' - theta - gc + eps = r'`, and the periodicity
defect `S(theta+1, theta'+1) - S(theta, theta') = eps`, a constant, so `r d theta - r' d theta'` is
exact); its derivative has determinant `1` (program
`the_constant_shear_is_area_preserving_and_drifts_vertically` checks `1*1 - 1*0 = 1`); and it is a
twist map (`d theta'/d r = 1 > 0`). Its displacement is the constant `phi = eps`, of `C^{k+beta}` norm
`|eps|`, which is arbitrarily small. Its orbits obey `r_k = r_0 + k eps` (program: the same theorem,
by `repeats`), so for `eps != 0` the vertical coordinate is unbounded.

Three exact consequences.

1. **T is consistent, not contradicted.** For any `|eps| <= C1 gamma^2`, T applies and gives a
   *translated* graph. Indeed the horizontal circle `C = {r = c}` satisfies
   `F_eps(C) = {r = c + eps} = L_eps(C)`: a translated graph with `psi ≡ c`, `lambda = eps`. So T's
   conclusion holds, and the shear is *not* a counterexample to T.
2. **`eps0 > 0` is a genuinely dynamical quantity.** Two maps with the *same* frequency `gc`, the
   *same* Diophantine data (`g0`), the *same* normal form and the *same* exactness — the identity
   `phi = 0` (invariant) and the shear `phi = eps` (no invariant circle) — differ in whether an
   invariant curve exists. So the existence of an invariant curve is not a consequence of the
   arithmetic (sections 3 to 5) together with the abstract form; it is exactly the input **T**
   supplies (a *translated* graph, which point 3 then upgrades with the intersection property).
   The number theory cannot produce `eps0 > 0`, and this is an obstruction, not a gap in bookkeeping.
3. **The lemma's output does not by itself give the parent its conclusion.** The parent needs an
   *invariant* essential circle. T gives a *translated* graph; the upgrade "translated `=> ` invariant"
   needs the intersection property, and for the shear it **fails**: if a bounded invariant graph
   `psi` existed, then with `g(theta) = theta + psi(theta) + gc` the invariance would read
   `psi(g(theta)) = psi(theta) + eps`, so `psi(g^n(theta)) = psi(theta) + n eps`, unbounded — impossible
   for bounded `psi` and `eps != 0`. Hence the parent's intersection-property input is indispensable,
   with an explicit witness. (This is the parent's own §8.3 obstruction; here it is turned into a
   statement about *this leaf's interface* and machine-checked where possible.)

So the honest residue is exactly two named items: the single read theorem **T** (section 6), and the
parent-side intersection property, which this leaf proves is not derivable from T.

## 8. Sources, with read/quoted status

"Read" means the text was opened and followed. It never means a proof was read unless stated.

| Source | Status | What was read |
|---|---|---|
| Herman, *Astérisque* 103–104 (1983), IV.5.4 (pp. 197–198), 5.6, Scolie 5.3(b) | **READ statement** (Numdam text; sibling corroborates) | `k >= 4`, `0 < beta < 1`, `alpha` of constant type with Markoff constant `gamma`, `C1, C2 <= 1` depending only on `k+beta`, `2 >= delta >= gamma`, `||phi||_{C^{k+beta}} <= C1 gamma^2`, **translated** graph in `C^{k-1+beta}`; the general twist Scolie. Proof body read only by the sibling. |
| Herman 103–104, IV.5.5 (proof, pp. 199–204) | **READ by the sibling** `read-russmann-finite-smooth`, not re-read here | Schauder–Tychonoff scheme; lands on Herman ch. II–III lemmas and the Rüssmann 1976 reduction. |
| Rüssmann, *Kleine Nenner I* (1970); LNM 1007 (1983) | **NOT obtained, NOT read** (re-searched this pass) | Not digitised / paywalled. The independent finite-smoothness engine remains unavailable. |
| **Liu & Wang, arXiv:2502.10969 (DCDS 2026)** | **READ FIRST-HAND (this pass)** | Their Theorem 1.1 is for the *special* generating functions `G_n` of their (2): model-specific, **not** a general twist-map theorem. Nothing rests on it. |
| Salamon, *Math. Phys. Electron. J.* 10 (2004); Koudjinan, *JDE* 269 (2020) (arXiv:1909.04099); Bounemoura, *J. Éc. polytech.* 7 (2020) | **statements read** (paper text via search) | Finite-smoothness single-torus / positive-measure KAM for Hamiltonian systems: `l > 2d` (Salamon), `l > 2 nu > 2d >= 4` (Koudjinan), `l > 2(tau+1)` (Bounemoura). **Leads only**; applicability to the annulus map at `C^5` not verified. |
| Bounemoura, arXiv:1801.03343, "The case of a twist map"; Schließauf, thesis, Köln 2022 | **paragraph read** | The generating-function form of an exact area-preserving twist map and the suspension to a periodic 1-dof Hamiltonian (citing Moser 1986). Lead only; not rested on. |
| Herman 103–104, §3.5 (constant type; Markoff constant), ch. IV introduction | **READ** | `gamma = inf q^2|alpha - p/q|`; bounded partial quotients; `gamma < 1`. |
| [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md), [r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) | **READ** | The `q >= 2` route (Q2) and the resultant route to `g0`; both agree with section 5. |

## 9. Joins, sorries, and program results

**Named `sorry` (read, not derived).**

- **T** `herman_103_104_iv_5_4_translated_curve_theorem` — the finite-smoothness twist theorem,
  Herman 103–104 IV.5.4 (and 5.6 for `k = 3`). Statement read (§8); proof read by the sibling, not here.

**Hand steps (proved in the markdown, not machine-checked).**

- Lemma C3 (§3): the finite value identity, by induction (needs `1/x_{n+2}`, a division by an unknown).
- Lemma B (§4): the best-approximation lemma, from the `Z`-basis `{v_n, v_{n+1}}` and the alternating signs.
- Lemma Int (§5): the finite descent modulo `5`.
- Lemma Inst (§5, §6): the abstract real lemmas instantiated at `g = g0`, `w = g0 + s`, `s^2 = 5`; and
  the theorem's data at the h43 values `(k, beta, gamma, delta) = (4, beta, g0, 1)`.
- The shear's exactness, twist and the drift consequence (§7): the generating function, `F_eps(C) = L_eps(C)`,
  and "no bounded invariant graph" are hand proof; the determinant `1` and the drift `r_k = r_0 + k eps`
  are program-checked.

**Shown in the program (exact arithmetic and the prover's induction/order search).** CF at `n = 1, 2`;
the determinant identity **and** the sign/error identity for **every `n`** by `repeats`; the tail bounds;
D1, D2; G1–G4; the `q = 1` and `q >= 2` Markoff routes; the direct `1/4` bound; the gain
`(4 g0)^2 > 2`; the scalar `eps0 = C1 gamma^2 > 0` and monotonicity; E1; the shear determinant and
drift. None of these is a `sorry`.

**Run** (branch `h-polar-leaves`).

```
uv run chemlean three_bodies/leaves/h4-k6-herman-constant-type-to-diophantine.chem.py
  -> cf core, dictionary, golden Markoff constant + gain, shear obstruction proved; T read
  -> not finished (27 theorems; resting 3 on sorry, 19 on assumptions)      [exit 0, no false theorem]
uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-constant-type-to-diophantine.chem.py
  -> lists exactly one sorry, at line 448: 'herman_103_104_iv_5_4_translated_curve_theorem'
     (Theoreme 5.4/5.6; statement read, proof not shown here), waited for by
     'the_note_about_the_smallness_constant' and 'the_lemma_h4_k6_constant_type_to_diophantine'  [exit 0]
```

No float run is used as proof. Every number is exact (`g0 in (0.3819, 0.382)` is an interval bound from
`2.23606 < sqrt 5 < 2.23607`) or a proved inequality. `ruff check` on the program reports only the two
classes already present throughout the leaves directory (E501 docstring line-length; SIM300 yoda
conditions, the same class as sibling leaves); no pyflakes finding.

## 10. What this gives the parent, and what is still open

- The dictionary join is a proof: constant type and Diophantine are equivalent with explicit constants,
  from elementary finite continued-fraction facts, now including the determinant and sign identities for
  every `n`. The golden mean's Markoff constant is exactly `g0`, by two independent routes, `g0 > 1/4`,
  and using the exact `g0` enlarges the theorem's threshold by `(4 g0)^2 > 2` over the admissible `1/4`.
- The numeric dispute `5.8 / 0.081` (or `5 / 0.154`, or `29/80`) is bypassed because the theorem is used
  in existential form; only `eps0 = C1 gamma^2 > 0` (with `C1 = C1(k+beta)`) enters.
- **The obstruction is precise and machine-checked.** `eps0 > 0` is not arithmetic: it is **T**'s
  existence content, and the constant-shear family has the same frequency and Diophantine data but no
  invariant circle. And the lemma's translated-graph output does **not** give the parent its invariant
  circle: the intersection property is indispensable, witnessed by the shear.
- **Still open:** a *read* proof of **T**. The named lead is the obtainable finite-smoothness KAM
  literature for Hamiltonian systems (Salamon, Koudjinan, Bounemoura) plus the twist-map-to-Hamiltonian
  suspension, whose applicability at the annulus interface (`d = 2`) and `C^5` is not yet verified. Until
  that (or a read Rüssmann/Herman proof) is in hand, no strictly-closed k6 node exists, and this leaf is
  the number-theory half of a conditional chain.

This leaf edits no file other than its own `.md` and `.chem.py`. No round-1/2/3 leaf was touched. No
commit was made.
