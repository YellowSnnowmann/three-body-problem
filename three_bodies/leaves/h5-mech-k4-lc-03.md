# h5-mech-k4-lc-03: uniqueness of the zero-mean primitive along the inner Kepler flow

Leaf of k4-cnew (Lemma U). It is the elementary uniqueness step quoted in
[h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md) section 2 (Lemma U) and in
[h4-k4-cnew-map-covariance-sign](h4-k4-cnew-map-covariance-sign.md) section 2 (the cohomological
equation of the circle action). Program:
[h5-mech-k4-lc-03.chem.py](h5-mech-k4-lc-03.chem.py).

`uv run chemlean` on it: `not finished (7 theorems; resting 1 on sorry, 3 on assumptions)`.
`--sorries` lists exactly one theorem, `the_circle_mean_is_the_open_obligation`, and the gap it
names. The 3 "on assumptions" are the `given` hypotheses of the three conditional theorems.

**Status: open. Not expressible in chemlean as it stands; the precise missing certificate is
named below.** The derivative half of Lemma U is checked exactly, and the final algebraic step is
checked conditionally on the one missing rule. The obligation is not weakened, not replaced by
cases, and not closed. `strict_closed = false`.

## Joins that no program checks

* **J-flow.** `{chi, H_kep} = -F` is `D_M chi = -F`: the Poisson bracket is the derivative along
  the inner Kepler flow, and the fast angle `M` is rescaled by its own rate to frequency one, so
  the nonzero factor `dM/dt` is divided out (map-covariance-sign section 2). A reading of the
  source, not a chemlean step.
* **J-model.** A function of the fast angle on the connected circle is read as a function of `M`
  on the universal cover; any two points of `S^1` are joined by an arc `[0, L]` with `L >= 0`.
  This is how the connectedness used by A12 enters the motion. No program checks it; it is the
  encoding of "on the circle", stated here and not hidden.
* **J-mean.** The circle-mean functional `<rho> = int_{S^1} rho dM`, with linearity and
  `<c> = c` on constants. This is the **open obligation**, not a join granted: no program checks
  it because it cannot be written in the language. The named `sorry` stands for it.
* **J-min.** That the mean functional is the smallest missing rule for Lemma U, and that the
  A12 step in this instance is not a second missing rule, is a reading of the prover's source and
  of [h5-mech-k7-d08u](h5-mech-k7-d08u.md). A claim about the tool, not a missing step.

## 0. The obligation, verbatim

From map-covariance-sign section 2. On `C^1_0(S^1)`, the `C^1` functions on the circle with zero
mean `<rho> = int_{S^1} rho dM`, let `(D_M chi)(M) = chi'(M)`.

> **Lemma (solvability, unit bound).** For every `rho in C^k_0(S^1)` there is a unique
> `chi in C^k_0(S^1)` with `D_M chi = rho` ...
> Uniqueness: if `D_M chi_1 = D_M chi_2 = rho`, then `(chi_1 - chi_2)' = 0` and `chi_1 - chi_2`
> is constant on the connected circle; if both have zero mean the constant is `0`.

The task's phrasing, with `rho = -F`: if `F` has zero mean over the fast angle `lam`, and
`{chi, H_kep} = -F`, then among functions with zero `lam`-mean `chi` is unique. Two solutions
differ by `K` with `dK/dlam = 0` (`K` independent of `lam`); a `lam`-independent `K` with zero
mean over the circle is `0`.

The hypothesis `<F> = 0` is used only for **existence** (the primitive of a zero-mean function is
periodic). **Uniqueness does not use it**: what the argument needs is `<chi_1> = <chi_2> = 0`.

## 1. The complete hand proof of Lemma U (exact, no float)

Let `M` in `S^1 = R/Z`, `<rho> = int_{S^1} rho dM`, `D_M = d/dM`. Suppose `<F> = 0` and let
`chi_1, chi_2 in C^1(S^1)` satisfy `<chi_1> = <chi_2> = 0` and `D_M chi_j = -F` for `j = 1, 2`.

1. **The difference has zero derivative.** `K = chi_1 - chi_2` is `C^1` on `S^1`, and `D_M` is
   linear, so
   `D_M K = D_M chi_1 - D_M chi_2 = (-F) - (-F) = 0`.
2. **Zero derivative makes it constant.** `S^1` is connected. A `C^1` function on a connected
   interval with zero derivative is constant (the mean value theorem, A12). Applied on the arc
   between any two points of `S^1`, `K` takes the same value at them. So `K = c` for one real
   constant `c`.
3. **The mean of a constant is the constant.** `<c> = int_{S^1} c dM = c`, since the circle has
   total measure one in the normalised measure `dM`.
4. **The zero mean kills `c`.** The mean is linear, so
   `<K> = <chi_1 - chi_2> = <chi_1> - <chi_2> = 0 - 0 = 0`. By step 3, `<K> = <c> = c`. Hence
   `c = 0`.
5. Therefore `K = 0`, that is `chi_1 = chi_2` on `S^1`. QED.

Nothing is asymptotic, no small divisor or resonance enters, and the slow data is held fixed: the
equation is solved and compared along one inner orbit. Existence, for completeness, is the source's
construction: given `<F> = 0`, put `P(M) = int_0^M (-F)(s) ds`, which is periodic because
`<F> = 0`, and `chi = P - <P>`; then `D_M chi = -F` and `<chi> = 0`. Uniqueness, the claim of this
leaf, is steps 1 to 5 and does not use `P`.

Steps 1, 2 and 3-4 each fall on a different tool:

* Step 1 is formula differentiation, and chemlean's `change` does it exactly.
* Step 2 is the A12 instance "zero derivative gives a constant", and chemlean's motion rule
  `lasts` carries it for the **declared** flow `D_M K = 0`, `M' = 1`, exactly as
  [h5-mech-k7-d08u](h5-mech-k7-d08u.md) carries the oscillator energy step with `lasts`.
* Steps 3-4 need the **circle-mean functional**. chemlean has no mean, no integral, and no
  function of a circle; this is the one missing rule.

## 2. The precise missing certificate

The language first needs syntax, then one rule:

**Syntax the rule presupposes** (a language extension, not a proof rule).

1. a term former for a function of the fast angle on `S^1`, or of `M` on its cover, that is not a
   polynomial in unknowns;
2. a mean term `<rho>` for such a function, with the normalised measure `dM` on `S^1` (`int_{S^1}
   dM = 1`);
3. the derivative `D_M rho` of such a function, so that the equation `D_M chi = -F` can be stated.

**The certificate.** A mean functional with the two algebraic facts, for functions of the fast
angle and real constants `a, b, c`:

* **(M1) linearity:** `<a rho + b sigma> = a <rho> + b <sigma>`, hence `<chi_1 - chi_2> = <chi_1> - <chi_2>`; and
* **(M2) normalisation:** `<1> = 1`, hence `<c> = c` for every constant `c`.

For **uniqueness** these two facts, together with the A12 instance carried by `lasts`, are the
whole missing input. (For **existence**, the same rule needs the converse: a zero-mean `rho` has
a `C^1` primitive `chi` with `<chi> = 0`; that is the source's solvability half and is a different
obligation, not needed here.)

A mean functional is not a rule of proof so much as a term former with defining laws; adding it to
chemlean belongs there, with its part in `certificates.py`, its tests, and an ADR, and goes there
as a pull request. This leaf invents no lax rule and does not weaken the claim to a finite sample
or a finite Fourier truncation.

**Why not a finite Fourier model.** One could restrict to trigonometric polynomials, where the
mean is the zeroth coefficient and `D_M` is diagonal, and prove uniqueness by finite linear
algebra. That is a *smaller* claim than Lemma U, which is stated on `C^k(S^1)`, and the normal-form
functions are not assumed to be finite Fourier polynomials. Restricting would be weakening the
obligation, which the task forbids, so it is not used.

## 3. The program, theorem by theorem

[h5-mech-k4-lc-03.chem.py](h5-mech-k4-lc-03.chem.py) has seven theorems. All arithmetic is exact;
no float appears.

1. `difference_of_two_primitives_has_zero_rate` — with the two equations declared as the rates
   `chi_1' = -F`, `chi_2' = -F`, `change(chi_1 - chi_2, rates) == 0` exactly. This is step 1. It
   rests on nothing but its own numbers.
2. `the_difference_is_independent_of_the_angle` — on the arc `[0, L]`, `L >= 0` arbitrary, with
   the clock `M' = 1`, the claims `K - c >= 0` and `c - K >= 0` have rate `0 >= 0` and are shown
   true at the start from `K == c`; `lasts` carries them, so `K == c` on `[0, L]`. This is step 2
   in motion form. It rests on the motion model (J-model) as assumptions, listed by `--evidence`.
3. `a_constant_with_zero_circle_mean_is_zero` — from `K == c`, `<K> == c`, `<K> == 0` (the
   certificate M1, M2 as `given`), `K == 0`. Pure substitution; steps 3-4.
4. `the_two_zero_mean_primitives_agree_given_the_certificate` — the same derivation with
   `K = chi_1 - chi_2`: from `chi_1 - chi_2 == c`, `<K> == c`, `<K> == 0`, it shows
   `chi_1 - chi_2 == 0`. This is the last step of Lemma U, conditional on the certificate.
5. `the_circle_mean_is_the_open_obligation` — the named `sorry`, the whole gap of section 2, and
   nothing smaller. `--sorries` lists exactly this theorem.
6. `no_candidate_mean_name_is_in_the_surface` — a bounded name-level witness: it checks every name
   in the running `chemlean.__all__` (253 here) against a fixed list of seven candidate spellings
   (`mean`, `average`, `integral`, `integrate`, `circle_mean`, `S1`, `circle`), and requires the
   surface to be non-empty so the check is not vacuous. It does **not** prove that the language
   cannot express a mean: a mean could be spelled in a way the list lacks. That the mean is the
   smallest missing rule is the reading J-min, not this check.
7. `change_echoes_a_declared_rate_and_never_integrates` — `change(F, [(F, r)]) == r`: `change`
   reads a declared rate and cannot go the other way to produce a primitive, which is what a mean
   or integral rule would have to do.

Theorems 1, 6 and 7 rest on nothing but their own numbers. Theorems 2, 3 and 4 rest on their
`given` assumptions, which are exactly the model and the certificate. Theorem 5 is the open gap.

## 4. What closes, and what stays open

* **Machine-checked, complete.** The exact derivative `D_M(chi_1 - chi_2) = 0` (theorem 1); the
  A12 instance "a zero rate on the declared flow keeps `K` constant on any arc", carried by
  `lasts` (theorem 2); the algebra of the mean step from the two mean facts to `K = 0`
  (theorems 3 and 4).
* **Open.** The circle-mean functional `<rho> = int_{S^1} rho dM` with linearity and
  normalisation. It cannot be stated in chemlean, so Lemma U is not proved, refuted, or reduced
  in the prover. The theorem `the_circle_mean_is_the_open_obligation` is the named gap and
  `--sorries` lists it.

This leaf discharges the derivative half of Lemma U and isolates the genuinely analytic half to a
single named certificate. It does **not** close Lemma U, the `sorry` of
[r2-g5-label-covariance](r2-g5-label-covariance.md), or J1/N1 of the covariance leaves; those
leaves may treat Lemma U as proved only conditional on this certificate.

## 5. Sources, read or not

* [h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md) section 2, Lemma U. **Read.**
  The statement and the elementary argument.
* [h4-k4-cnew-map-covariance-sign](h4-k4-cnew-map-covariance-sign.md) section 2. **Read.** The
  operator on `C^k_0(S^1)`, the mean `<rho> = int_{S^1} rho dM`, and the solvability/uniqueness
  lemma whose uniqueness half is this obligation.
* [h5-mech-k7-d08u](h5-mech-k7-d08u.md) and [h5-mech-k7-a11](h5-mech-k7-a11.md). **Read.** The
  `lasts` motion form of the zero-derivative step, and the boundary statement that a general A12
  has no function symbol; the one-instance use here follows d08u.
* `chemlean/docs/specs/language.md` and `docs/specs/sorry.md`. **Read.**
* No outside paper. No float run.
