# h9-i-vector-tide: the pointwise three-dimensional tide estimate

Program: [h9-i-vector-tide.chem.py](h9-i-vector-tide.chem.py).

**Joins made by reading (no program checks these).** None inside the vector estimate. The final
chemlean theorem starts with six arbitrary vector components, the displayed norm-square definitions,
and the definition of `Psi`. Its theorem instances are checked with `where`/`using`; no vector
bound is supplied as a premise. Joining this pointwise result to either H8 coordinate package remains
a consumer substitution, not a claim made here. This leaf does no averaging and makes no note 183/185
action identification.

**Result: `sound; strict_closed = true` for the pointwise vector-tide micro-obligation only.** An
independent Sonnet reviewer re-derived every step, checked the final `using` chain and evidence, and
found no blocker. Fresh coordinator chemlean, `--sorries`, ruff and format checks also pass. This
does not close H8, averaging, fibre uniformity, consumer substitution, or any parent. There is no
`sorry` or open reduction.

## 1. Exact statement and the H8 constant

Let `Y=(Y1,Y2,Y3)` and `q=(q1,q2,q3)` be real vectors. Put

    D = Y.q = Y1 q1 + Y2 q2 + Y3 q3,
    R^2 = Y1^2 + Y2^2 + Y3^2,       R > 0,
    r^2 = q1^2 + q2^2 + q3^2,       r >= 0,
    A^2 = R^2 + 2 beta D + beta^2 r^2,   A > 0,
    B^2 = R^2 - 2 alpha D + alpha^2 r^2, B > 0.

Thus `A=|Y+beta q|` and `B=|Y-alpha q|` on the nonnegative norm branch. Assume
`alpha,beta,lambda>0`, `alpha+beta=1`, and `r<=R/2`. Define exactly

    Psi = lambda (alpha/A + beta/B - 1/R).

The proved conclusion is the two-sided inequality

    -18 alpha beta lambda r/R^2 <= Psi <= 18 alpha beta lambda r/R^2.       (V)

**Source verification.** H8 section 5, lines 145-151, uses exactly the scalar bound
`|Psi| <= 18 alpha beta lambda r/R^2`. It does **not** state `18 alpha beta lambda r^2/R^3`.
Accordingly (V) retains H8's `r/R^2`; no stronger quadratic-radius claim is substituted. H8 then
uses `r<=rmax`, `Rp^2>=c`, and `0<p<=1` to obtain its `Lambda p^2` estimate. Those later band steps
are outside this leaf.

## 2. Cauchy's inequality from the three component squares

Lagrange's identity in three dimensions is the finite polynomial equality

    R^2 r^2 - D^2 = (Y1 q2-Y2 q1)^2 + (Y1 q3-Y3 q1)^2
                    + (Y2 q3-Y3 q2)^2 >= 0.                                  (C1)

For completeness, the passage from squares to the two signed bounds includes the zero case. Put
`s=Rr>=0` and `L=s^2-D^2>=0`. If `s>0`, then

    s-D = ((s-D)^2+L)/(2s) >= 0,
    s+D = ((s+D)^2+L)/(2s) >= 0.

If `s=0`, (C1) says `-D^2>=0`, so `D=0`. In every case

    D <= Rr,       -D <= Rr.                                                  (C2)

The program theorem `the_three_dimensional_cauchy_schwarz_identity` checks (C1) and both claims in
(C2). It uses no component bound and no assumed Cauchy inequality.

## 3. The denominator lower bounds, without a triangle join

From positivity and `alpha+beta=1`, `0<alpha,beta<=1`. Hence `R-beta r>=R/2>0`. The exact square
expansion and (C2) give

    A^2-(R-beta r)^2 = 2 beta(D+Rr) >= 0.

Dividing by the positive sum `A+R-beta r` gives the fully finite identity

    A-(R-beta r) = 2 beta(D+Rr)/(A+R-beta r) >= 0,

so `A>=R-beta r>=R/2`. Replacing `beta` by `alpha` and `D` by `-D` gives `B>=R-alpha r>=R/2`.
These are program conclusions in `the_shifted_denominators_are_at_least_half_R`, obtained using the
checked Cauchy theorem instance.

## 4. Difference of squares and reciprocal differences

Write `t=beta`. The definitions imply

    R-A = -(2tD+t^2r^2)/(R+A),       A-R = (2tD+t^2r^2)/(R+A).

Both signs of `D<=Rr`, together with `R+A>=3R/2` and `r/R<=1/2`, give the two signed estimates

    +/-(R-A) <= (2tRr+t^2r^2)/(R+A)
             <= (4/3)tr + (2/3)t^2r^2/R
             <= (4/3)tr + (1/3)t^2r
             <= (4t+t^2)r.                                                     (D1)

The same calculation with `t=alpha` and `B` gives the other pair. No absolute-value or triangle
step is hidden: (D1) asserts both signs separately, and each displayed comparison is a scalar
quotient or product comparison. Program theorem `the_distance_differences_have_the_h8_bounds`
checks all four signs.

Since `A,R>0` and `AR>=R^2/2`, the exact identity `1/A-1/R=(R-A)/(AR)` turns (D1) into

    +/-(1/A-1/R) <= (8 beta+2 beta^2)r/R^2,
    +/-(1/B-1/R) <= (8 alpha+2 alpha^2)r/R^2.                                  (D2)

Program theorem `the_inverse_distance_differences_have_the_h8_bounds` checks these four inequalities.

## 5. First-order cancellation and the weighted sum

The exact first-order cancellation is

    alpha/A + beta/B - 1/R
      = alpha(1/A-1/R) + beta(1/B-1/R) + (alpha+beta-1)/R
      = alpha(1/A-1/R) + beta(1/B-1/R).                                        (W1)

Applying the two signs in (D2), with `alpha,beta>0`, gives

    +/-[alpha(1/A-1/R)+beta(1/B-1/R)]
      <= [alpha(8 beta+2 beta^2)+beta(8 alpha+2 alpha^2)]r/R^2
      = [16 alpha beta+2 alpha beta(alpha+beta)]r/R^2
      = 18 alpha beta r/R^2.                                                   (W2)

This is a pair of scalar weighted-sum bounds, not an unproved vector triangle step. Program theorem
`the_weighted_inverse_differences_cancel_to_the_h8_constant` checks (W1) and both signs of (W2).
Multiplying by `lambda>0` and substituting the definition of `Psi` gives (V).

## 6. What the six program theorems do

1. `the_three_dimensional_cauchy_schwarz_identity`: proves Lagrange's identity and both signs of
   `|D|<=Rr` from the component definitions.
2. `the_shifted_denominators_are_at_least_half_R`: instantiates Cauchy and proves the sharp shifted
   lower bounds `A>=R-beta r`, `B>=R-alpha r`, hence both `R/2` bounds.
3. `the_distance_differences_have_the_h8_bounds`: proves all four signed distance-difference bounds.
4. `the_inverse_distance_differences_have_the_h8_bounds`: proves all four signed reciprocal bounds.
5. `the_weighted_inverse_differences_cancel_to_the_h8_constant`: proves exact cancellation and the
   coefficient `18 alpha beta`.
6. `the_pointwise_vector_tide_has_the_exact_h8_bound`: starts only from the section 1 definitions and
   proves both signs of (V), using the preceding checked theorem instances.

`chemlean --evidence` lists only the section 1 hypotheses for the final theorem. In particular, its
assumptions do not include (C2), a denominator lower bound, (D1), (D2), (W1), (W2), or any desired
tide estimate. The auxiliary scalar theorems display their own local givens; the final theorem proves
those givens through the `using` chain. The example `Y=(2,0,0)`, `q=0`, `R=A=B=2`, `r=0`, and
`alpha=beta=1/2` only establishes consistency of the hypotheses. No float or numerical proof is used.

## 7. Sources actually read

* [H8 markdown](h8-i-close-to-one-normal-form.md), **read in full**, including section 5, section 8's
  vector-join residual, and the independent-review status at the top.
* [H8 program](h8-i-close-to-one-normal-form.chem.py), **read in full**. Used to verify the exact
  inverse-distance and weighted-sum constants and the later `Lambda p^2` assembly.
* [a1 markdown](h7-shared-1-h-i-close-to-one-a1.md), **read in full**, including section B and its
  independent verdict. Used only to compare the earlier hand proof; no conclusion is imported.
* Chemlean [language spec](/home/ubuntu/work/chemlean/docs/specs/language.md) and
  [every-case spec](/home/ubuntu/work/chemlean/docs/specs/every-case.md), **read in full** before
  writing the program. Used for `unknown`, `given`, `show`, `where`, and `using`.
* The existing `CS_the_overlap_of_Y_and_q_is_at_most_R_times_r` proof pattern in
  `b4-m2-transfers-a1-turn-sandwich.chem.py`: **read** at lines 231-263 as a chemlean syntax example.
  Its estimate is not imported.

No outside paper and no note 183/185 action statement is used.

## 8. Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h9-i-vector-tide.chem.py
    uv run chemlean --sorries three_bodies/leaves/h9-i-vector-tide.chem.py
    uv run chemlean --evidence three_bodies/leaves/h9-i-vector-tide.chem.py
    uv run ruff check three_bodies/leaves/h9-i-vector-tide.chem.py
    uv run ruff format --check three_bodies/leaves/h9-i-vector-tide.chem.py
    uv run chemlean --sorries three_bodies/general_theorem.chem.py

The H9 chemlean and `--sorries` commands exit `0` and print

    explicit three-dimensional pointwise vector tide bound
    three_bodies/leaves/h9-i-vector-tide.chem.py: ok (6 theorems; resting 6 on assumptions)

`--sorries` lists no sorry. The general-theorem check exits `0` and reports
`not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`. Its only listed sorry remains
`what_is_left_is_open` at line 328, the original open decision problem. Ruff and format checks pass.
Only the two H9 files are created by this pass; no old file or chemlean source is edited.
