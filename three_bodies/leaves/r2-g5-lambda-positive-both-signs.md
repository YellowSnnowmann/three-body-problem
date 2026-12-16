# r2-g5-lambda-positive-both-signs

Status: **proved**, as a statement of pure arithmetic about the three means.
Every step is shown, by the program and by the hand argument below.
The values of the three means are not re-derived here. They are taken from
a sibling leaf, which is itself conditional (see the joins).

Program: [r2-g5-lambda-positive-both-signs.totum.py](r2-g5-lambda-positive-both-signs.totum.py).
It runs clean: 7 theorems. `--sorries` lists nothing, because this leaf has no `sorry`.
The inherited `sorry` lives in the sibling leaf.

## Sources and joins made by reading

- [h24-slow-row-correction-terms.md](h24-slow-row-correction-terms.md), section 1.
  **Read.** It gives the means 5 nu/16 (from the rotation rate), 0, w^2 X Y1/32
  and 15 (1 - 3 nu) X Y1/32, and the sum Lambda = (15 - 35 nu + w^2)/32.
- No outside paper. Nothing else is quoted.

Joins that no program here checks:

1. **The three means and their sum.** The values above are the sibling leaf's.
   That leaf is **proved-conditional**: its completeness `sorry` says no other
   term of relative order p^4 enters. This leaf proves nothing about that.
   If a further term exists, Lambda changes and this lemma does not cover it.
2. **The meaning of the opposite sign.** Part (ii) is a hypothetical. It says: if the
   third mean were -w^2 X Y1/32 instead of +w^2 X Y1/32, what then. I do not claim
   the opposite sign occurs. The sibling leaf fixes the sign by reading
   (its join 3). This lemma shows the choice cannot matter for Lambda > 0.
3. **That w^2 is the only place the sign enters.** The third mean is
   (sign) w^2 X Y1/32. The sign of w itself drops out because the mean is
   quadratic in w. A sign flip of the row-1 / linear-potential coupling flips
   the whole mean, not w. I take this from the sibling leaf's formula for m3
   (`-w W^2 d_theta(...)`: one factor of w from the row, one from z = -w Y1/8).

## 1. The statement

Let 0 < nu <= 1/4, alpha + beta = 1, nu = alpha beta, w = -(5/4)(alpha - beta).

**(0)** w^2 = 25 (1 - 4 nu)/16.
Proof: (alpha - beta)^2 = (alpha + beta)^2 - 4 alpha beta = 1 - 4 nu, so
w^2 = (25/16)(1 - 4 nu). Program: `w_squared_from_alpha_beta`.
Also w^2 >= 0 and w^2 = 0 exactly when nu = 1/4 (alpha = beta = 1/2).

**(i)** Lambda_+ = 5 nu/16 + w^2/32 + 15 (1 - 3 nu)/32 = (15 - 35 nu + w^2)/32.
Check: 5 nu/16 = 10 nu/32, and 10 nu + 15 - 45 nu = 15 - 35 nu.
Insert (0): 15 + 25/16 = 265/16, and the nu term is
-35 nu - (25/4) nu = -(165/4) nu. Hence
Lambda_+ = (265/16 - (165/4) nu)/32 = (265 - 660 nu)/512.
Program: `lambda_plus_closed_form`.

**(ii)** Lambda_- = 5 nu/16 - w^2/32 + 15 (1 - 3 nu)/32 = (15 - 35 nu - w^2)/32.
Here 15 - 25/16 = 215/16 and -35 nu + (25/4) nu = -(115/4) nu, so
Lambda_- = (215 - 460 nu)/512.
Program: `lambda_minus_closed_form`.

**(iii)** Both are at least 100/512 = 25/128 > 0 on (0, 1/4], with equality
at nu = 1/4 in both.
One-line argument: each is an affine function of nu with negative slope
(-660/512 and -460/512), so on (0, 1/4] it is smallest at nu = 1/4, where
265 - 165 = 100 and 215 - 115 = 100. Since nu = 1/4 gives w = 0, the two signs
agree there, as they must.
Programs: `both_lambdas_at_least_100_over_512`, `equality_at_one_quarter`,
`the_affine_functions_are_decreasing`.
The bound is also true on the closed interval [0, 1/4], and the program's
hypothesis nu > 0 is not needed for it (it is kept to match the statement).

**(iv)** Lambda_+ - Lambda_- = w^2/16 = 25 (1 - 4 nu)/256 >= 0.
So the sign changes the value of Lambda by w^2/16, and nothing else.
Program: `the_two_signs_differ_by_w_squared_over_16`.

## 2. What follows for the saddle count

The saddle count in the H24 assembly needs only Lambda > 0 (and the size
Lambda >= 25/128 if a quantitative constant is wanted). Both signs give
Lambda >= 25/128 for 0 < nu <= 1/4. So the question of the sign of w
(gap `r2-g5-w-sign-derivation`) does not affect positivity or the count.
What it does affect is the exact value of Lambda:
(265 - 660 nu)/512 or (215 - 460 nu)/512. Any later use of the exact value
(for example a rate, not a sign) still needs that gap closed.

## 3. Honest limits

- This is cheap insurance, not a derivation of the sign. It does not settle
  which of Lambda_+ and Lambda_- is the true value.
- It covers only a flip of the third mean. If the sign of the other terms
  (5 nu/16 or 15 (1 - 3 nu)/32) were also in doubt, this lemma does not cover that.
  Only the two stated cases are proved.
- The theorem list does not depend on floats. All numbers are exact fractions.

## 4. Correction to the draft of the lemma text

None needed. The statement as given is true as written.
(One small note: the statement says "with equality at nu = 1/4 in both
cases". This is right, and the minimum 100/512 is attained only there.)
