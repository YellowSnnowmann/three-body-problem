# h6-shared-join-39-h-j-coeff: the sigma relation and the D0 v definitions, proved once

Shared join **39** of the H cluster: the two definitional facts of the polar chart of note 183 (1)
that the consumer carries without proof. It closes, once, the cluster

    (S1)   sigma := nu sqrt(K)/(2 gamma),   hence   2 gamma sigma = nu sqrt(K);
    (S2)   with v := (C - sigma p)/p^2 and D0 X := (X_1 - X_0)/Delta,
           sigma p constant across a circuit gives    D0 v = D0 C / p^2.

The first half is the linear restatement of the definition of `sigma`. The second is the
unfolding of the definitions of `v` and of `D0` (whose `Delta` cancels). Neither uses any
dynamics, any estimate, or any value of `pi`.

Program: [h6-shared-join-39-h-j-coeff.chem.py](h6-shared-join-39-h-j-coeff.chem.py). It checks
five exact identities for every case, on unknowns and with no floats.

**Status: independently strict.** A second Sonnet agent returned `sound`, `strict_closed=true`,
and fresh coordinator checks passed. Every line below is shown, and the program checks the algebra exactly. There is no `sorry`, no join made only by reading, no open
reduction, no missing case, and no analysis base. The independent second-agent recheck that the
tree requires for a node's closure ([H-CLOSURE](H-CLOSURE.md), strict closure rule) returned
`sound`, `strict_closed=true`. No other leaf is edited and no claim is weakened.

## The shared statement

The chart is that of the consumer's section 1. Fix the structural constants: masses with
`K > 0`, `gamma > 0`, `nu > 0`, the small parameter `p > 0`, and the section spacing

    Delta := 2 pi a0 p^3,      a0 := 3 gamma/(4 sqrt(K)) > 0.

For a quantity `C` carried at the sections, put

    sigma := nu sqrt(K)/(2 gamma),      v := (C - sigma p)/p^2.

For a quantity `X` with value `X_0` at a section and `X_1` at the next section of the true flow,
put

    D0 X := (X_1 - X_0)/Delta.

**SS.**

1. **(SS1) sigma, linear form.** `2 gamma sigma = nu sqrt(K)` and `gamma sigma = nu sqrt(K)/2`.
2. **(SS2) normal-form coefficient.** For every real `W`, `(3/4) gamma sigma W^3 =
   (3/8) nu sqrt(K) W^3`.
3. **(SS3) static difference.** If `sigma p` has the same value at two sections, then
   `v_1 - v_0 = (C_1 - C_0)/p^2`; in particular `v_old - v* = (C_old - C*)/p^2` when
   `v_old = (C_old - sigma p)/p^2` and `v* = (C* - sigma p)/p^2`.
4. **(SS4) per-circuit increment.** If `sigma p` has the same value at two consecutive sections,
   then `D0 v = D0 C / p^2`, for every `Delta > 0` (in particular the consumer's `Delta`).
5. **(SS5) linearity of D0.** `D0 C_old - D0 C* = D0 (C_old - C*)`.

The shared statement has no hypotheses beyond those of the chart: `p > 0`, `K > 0`,
`gamma > 0`, `nu > 0`, and the equality of `sigma p` at the two sections. The mass constants
are used only through `sigma`; no relation among `K`, `gamma`, `nu` is assumed (in particular
`K = 1 + gamma` is not used).

**What is joined by reading.** Nothing. The only inputs are the definitions themselves, which
are the shared statement rather than a step joined by reading: that `sigma`, `v` and `D0` are as
written in the consumer's section 1, and that `sigma p` is constant across a circuit (`sigma` is
a function of the masses, `p` a parameter of the chart). These are not facts about the dynamics;
they are the chart's notation. The value `Delta = 2 pi a0 p^3` is used only as *some* positive
spacing: the program proves (SS4) for every `Delta > 0`, so substituting the consumer's `Delta`
is an instantiation of a universal statement, and needs no property of `pi`. In particular the
inexactness of chemlean's `pi` never enters the proof.

## Proof

Everything is coefficient algebra in a field of rational functions of the constants. The
program's `show` lines are these computations with the symbols.

### 1. (SS1): the linear form of the definition of sigma

By definition `sigma = nu sqrt(K)/(2 gamma)`. Since `gamma > 0`, `2 gamma != 0`, so

    2 gamma sigma = 2 gamma * nu sqrt(K)/(2 gamma) = nu sqrt(K).

Dividing the same identity by `2` (a nonzero integer) gives `gamma sigma = nu sqrt(K)/2`.
No sign or order question arises: both sides are exact products and quotients of the positive
constants `K, gamma, nu`.

### 2. (SS2): the normal-form coefficient

Multiply `gamma sigma = nu sqrt(K)/2` by `(3/4) W^3`:

    (3/4) gamma sigma W^3 = (3/4) * (nu sqrt(K)/2) * W^3 = (3/8) nu sqrt(K) W^3.

`W` is any real; the identity is a scalar multiple of (SS1) and carries no hypothesis on its sign.
This is the coefficient the consumer's section 2 obtains "using `2 gamma sigma = nu sqrt K`" from
`(3/4) P0 c` with `P0 = gamma p^6 W^3` and `c = sigma p`.

### 3. (SS3): the static difference

Let `v_old = (C_old - sigma p)/p^2` and `v* = (C* - sigma p)/p^2`, and let `sp_old`, `sp_star`
be the respective values of `sigma p` at the two quantities. If `sp_old = sp_star = sp`, then

    v_old - v* = (C_old - sp)/p^2 - (C* - sp)/p^2
               = [(C_old - sp) - (C* - sp)]/p^2
               = (C_old - C*)/p^2.

The step is the distributive law over a common denominator `p^2`, with `p > 0` so `p^2 != 0`;
the `sp` terms cancel exactly. For two sections `0, 1` carrying the same `sp` this reads
`v_1 - v_0 = (C_1 - C_0)/p^2`, the general form listed in (SS3).

### 4. (SS4): the per-circuit increment

Keep the notation of proof step 3, now at two consecutive sections with the same `sp = sigma p`.
By the definition of `D0` and then proof step 3 applied to the two section values,

    D0 v = (v_1 - v_0)/Delta
         = [ (C_1 - sp)/p^2 - (C_0 - sp)/p^2 ] / Delta
         = [ (C_1 - C_0)/p^2 ] / Delta
         = (C_1 - C_0)/(Delta p^2)
         = [ (C_1 - C_0)/Delta ] / p^2
         = (D0 C)/p^2.

The third line cancels `sp`; the fifth regroups the product `Delta p^2` in the denominator
(`Delta > 0`, `p > 0`, so both are nonzero and the quotients are legal). Division by `Delta`
and by `p^2` commute because `p` and `Delta` are constants of the chart, not section-dependent.
Nothing uses the value of `Delta`; the identity holds for every `Delta > 0`, so in particular
for `Delta = 2 pi a0 p^3`.

### 5. (SS5): the linearity of D0

With `D0 X = (X_1 - X_0)/Delta`,

    D0 C_old - D0 C* = (C_old1 - C_old0)/Delta - (C*1 - C*0)/Delta
                     = [ (C_old1 - C*1) - (C_old0 - C*0) ] / Delta
                     = D0 (C_old - C*).

This is the difference-quotient linearity that the consumer's (2.2) uses to write
`D0 C_old - D0 C* = (1/Delta)(delta_1 - delta_0)` with `delta = C_old - C*`, and that its
section 8 sums. It follows from the same definition of `D0`; no new input.

## Consumers

The task lists one consumer.

* **h4-k4-cnew-physical-per-circuit-impossible**
  ([file](h4-k4-cnew-physical-per-circuit-impossible.md)) and its
  ([program](h4-k4-cnew-physical-per-circuit-impossible.chem.py)), **read in full** (the file is
  500 lines; all sections and the joins list were read) and the program **read** at the
  coefficient block, the `v`/`D0` block and the collecting theorem, with every occurrence of
  `sigma` checked. The task's "Section 1 definitions; sections 2 and 6" is the consumer's own
  numbering, and each place is covered:

  - **section 1 (lines 132 to 140), the definitions.** `sigma = nu sqrt K/(2 gamma)`,
    `v* = (C* - sigma p)/p^2`, `v_old = (C_old - sigma p)/p^2`, `Delta = 2 pi a0 p^3`, and
    `D0` as "the increment between consecutive sections of the true flow divided by `Delta`".
    These are the hypotheses of the shared statement; (SS1) makes the first explicit.
  - **section 2 (line 178), the per-circuit step.** "Since `D0 v = D0 C/p^2` (`sigma p` is
    constant)" — this is (SS4), with `C` either `C_old` or `C*`. The line feeds (2.3),
    `D0 v_old = D0 v* + p^2 J + O(p^3)`.
  - **section 2 (lines 186 to 188), the normal-form coefficient.** "`{C,G} = (3/4) gamma sigma
    W^3 p^7 cos 2 lam = (3 nu sqrt K/8) W^3 p^7 cos 2 lam`, using `2 gamma sigma = nu sqrt K`".
    This is (SS1) and (SS2).
  - **section 2 (line 167) and section 8 (lines 356 to 362), the difference of increments.**
    `D0 C_old - D0 C* = (1/Delta)(delta_1 - delta_0)` with `delta = C_old - C*`; the telescoping
    sum is over the increments of `delta`. This is (SS5).
  - **section 6 (line 320), the static statement.** `v_old - v* = (C_old - C*)/p^2`; section 8
    (line 352) calls the same quotient "the increment of the ripple `delta = C_old - C*` divided
    by `p^2`". This is (SS3).
  - **the program.** `the_leading_coefficient_is_nu_K_over_four_pi_gamma` and
    `the_per_circuit_ripple_coefficient_is_nu_K_over_four_gamma_times_W_cubed` check the
    pi-free identity `3 nu sqrt K/(16 a0) = nu K/(4 gamma)` with `a0 = 3 gamma/(4 sqrt K)`, and
    `the_total_shift_in_v_is_bounded_by_the_two_end_values` uses `v = (C - sigma p)/p^2`
    (line 340). The program does **not** check the two facts of this leaf: it takes `sigma`,
    `v` and `D0` as definitions and checks only the `a0/Delta` coefficient. This leaf supplies
    the definitions' algebra, so together the coefficient chain
    `(3/4) gamma sigma W^3 = (3/8) nu sqrt K W^3` (here) and
    `3 nu sqrt K/(16 a0) = nu K/(4 gamma)` (there) is exact and pi-free.
  - **the consumer's named joins and sorries are untouched.** S-SHIFT and S-ROWS remain the
    consumer's own blockers; J-DEF, J-NFLAM and J-KEPLER are separate reads. None of them is
    used in this leaf, and none is discharged by it. The consumer's verdict stays
    `proved-conditional` on its own sorries.

No other file uses this cluster. The task names one consumer, and the statement above covers
each of its instances, as listed.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full**, all sections, the joins list and the checks. Sections 1, 2 and 6 are the
  definition and the three use sites above.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read**, the header (lines 1 to 120) and the block from section 5 to the collecting theorem
  (lines 300 to 445), plus a search for every `sigma`, `D0 v` and `/p^2` occurrence in the file.
* [r3-k4-cnew-definition](r3-k4-cnew-definition.md), sections 1, 2 and 8 (lines 82 to 155 and
  258 to 320): **read**. It records the same definitions, `C = sigma p + p^2 v` and
  `D0 f = [f(P z) - f(z)]/(2 pi a0 p^3)`, and confirms that the local parameter and `sigma` are
  structural constants, not section-dependent quantities. It is a corroborating read, not a
  dependency: nothing here rests on its named sorries.
* [h4-k4-cnew-exact-section-ripple](h4-k4-cnew-exact-section-ripple.md), section 8 (lines 195 to
  225): **read**. It checks the same coefficient `(3/4) gamma sigma = (3/8) nu sqrt K` in
  `the_section_ripple_constant_is_three_eighths_nu_sqrtK`. Corroboration only; no dependency.
* [H-CLOSURE](H-CLOSURE.md), section 1 and the strict closure rule: **read**, for the
  second-agent convention in the status line.
* [h6-shared-join-29-h-g-series-legendre](h6-shared-join-29-h-g-series-legendre.md) and
  [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md): **read** the heads and status
  paragraphs, for the shared-join file convention.
* chemlean's `docs/specs/every-case.md` and `docs/specs/language.md` (the editable checkout that
  `pyproject.toml` names): **read**, for `unknown`, `given`, `show`, `sqrt`, and the rule that
  `pi` is inexact.
* Note 183 itself was **not** reopened for this leaf. Its definitions are quoted from the
  consumer's section 1, which is the source the task names; nothing beyond that quotation rests
  on it. No outside paper. No float run.

## Checks

`uv run chemlean three_bodies/leaves/h6-shared-join-39-h-j-coeff.chem.py`: exit 0,
`ok (5 theorems; resting 5 on assumptions)`. The `@main` function prints the five identities.

`uv run chemlean --sorries three_bodies/leaves/h6-shared-join-39-h-j-coeff.chem.py`: exit 0,
the same `ok` line, and it lists **no** sorry.

`uv run ruff check three_bodies/leaves/h6-shared-join-39-h-j-coeff.chem.py`: All checks passed
(exit 0). `uv run ruff format --check` on the same file: 1 file already formatted (exit 0).

What the program checks, on exact arithmetic with no floats: `2 gamma sigma = nu sqrt K` and
`gamma sigma = nu sqrt K/2`; the coefficient `(3/4) gamma sigma W^3 = (3/8) nu sqrt K W^3`;
`v_old - v* = (C_old - C*)/p^2`; `D0 v = D0 C/p^2` for arbitrary positive `Delta`; and
`D0 C_old - D0 C* = D0(C_old - C*)`. The full pytest suite and the general theorem's
`--sorries` were not run: the checks asked for a new program are the program's own chemlean
run, its `--sorries`, and ruff. Only the two owned files were written; no other file was
edited; nothing was committed.
