# r3-k7-clock-tide-field-bound: |T| <= 2 gamma r / D^3 in note 95 units

Status: **proved-conditional**. The polynomial and scalar steps are run in
`r3-k7-clock-tide-field-bound.chem.py` (9 theorems, three named sorries J1 to J3).
J1 to J3 are shown by hand below. The statement as given is correct. One
precision is added (section 6). Kind: computation.

## Joins by reading, sources

- J1. The inner equation in note 95 units, q'' = -q/r^3 + T, with
  T = gamma (f(Y - beta q) - f(Y + alpha q)). Made by hand here in section 2,
  from Newton. It agrees with `r2-g6a-units-dictionary.md` sections 1 to 3, which
  I **read** (sections 1 to 5). No program checks J1.
- J2. The derivative of the field, Dg(z) = (3 z z^T/|z|^2 - I)/|z|^3. Calculus,
  by hand (section 3). The chemlean file checks the algebra that follows it, not
  the differentiation.
- J3. The mean value inequality along a segment. Shown by hand in one line from
  the fundamental theorem of calculus (section 4). So no citation is needed.
  Rudin, Principles, thm 5.19 is **not read** and nothing rests on it.
- `r2-g6a-tide-bound.md` sections 3 to 7: **read**. It proves the same bound in
  the units of note 89. This leaf does not rest on it; it redoes the steps in note 95
  units and with the weights shown. Notes 89 and 95 themselves were not opened
  here (the dictionary leaf read them).
- Float evidence: none used.

## 1. The claim, in exact terms

Masses m1, m2, m3 > 0. M = m1 + m2, alpha = m1/M, beta = m2/M (so alpha + beta = 1),
gamma = m3/M. Let x1, x2, c3 = x3 in R^3, q = x1 - x2, r = |q|, and suppose

    |x - c3| >= D > 0   for every x on the segment [x1, x2].

Units: lengths in any unit L, time in sqrt(L^3/mu), mu = G M. Note 95 takes
L = d (the floor). Note 89 takes L = a (the axis). Both are the same case
(next section). In these units the tide is

    T = gamma ( g(x1 - c3) - g(x2 - c3) ),     g(z) = -z/|z|^3.

**Claim.** |T| <= 2 gamma r / D^3.

## 2. J1: where gamma and the weights come from

Newton, with f(X) = X/|X|^3 and g(z) = -f(z):

    x1'' = G m2 f(x2 - x1) + G m3 f(c3 - x1),
    x2'' = G m1 f(x1 - x2) + G m3 f(c3 - x2).

Subtract. The mutual terms add to -G (m1 + m2) q/r^3 = -mu q/r^3. The third
body terms are G m3 (f(c3 - x1) - f(c3 - x2)) = G m3 (g(x1 - c3) - g(x2 - c3)),
because f(c3 - x) = -f(x - c3) = g(x - c3). Divide by mu/L^2 (acceleration
unit). Because f(L X) = f(X)/L^2, the third-body term becomes

    (G m3/mu) (g(X1) - g(X2)) = gamma (g(X1) - g(X2))

in lengths measured in L. So the only mass coefficient in T is gamma = m3/M.
The same equation gives the Kepler term with coefficient 1.

**Where alpha and beta enter.** With the pair centre xc = alpha x1 + beta x2 and
Y = c3 - xc, one has x1 = xc + beta q and x2 = xc - alpha q, so

    x1 - c3 = -(Y - beta q),     x2 - c3 = -(Y + alpha q).

This is the form of note 95: T = gamma ( f(Y - beta q) - f(Y + alpha q) ) in the
sign q = x1 - x2 (note 95's q-hat = -q gives the same with alpha and beta swapped;
the dictionary leaf, section 3). The segment [x1, x2] is {x2 + s q : 0 <= s <= 1}.
Seen from Y it is {Y + s q : -beta <= s <= alpha} up to the sign of the whole
vector. Every point has offset |s| r <= c r from Y, c = max(alpha, beta). That is
theorem `segment_offset_from_centre_is_at_most_c_r`. So the weights decide
**where the segment lies**, and whether the hypothesis "distance >= D" holds
(for example R - c r >= D, where R = |Y|). They do **not** enter the constant.

## 3. J2 and the eigenvalue bound

For z != 0, rho = |z|, rr = rho^2:

    g(z) = -z rho^-3,
    Dg(z) = -rho^-3 I + 3 rho^-5 z z^T = (3 z z^T/rr - I)/rho^3.

For a direction u:

    Dg(z) u = v / (rr rho^3),   v := 3 (z.u) z - rr u.

The chemlean file works with w for z and z for u. It checks, over the rationals,
as polynomial statements in six free variables, with no hypothesis except as shown:

1. `jacobian_numerator_square_norm_identity`:
   |v|^2 = 3 rr (z.u)^2 + rr^2 |u|^2. An exact identity.
2. `lagrange_identity_gap_is_a_sum_of_squares`:
   rr |u|^2 - (z.u)^2 = |z x u|^2.
3. `jacobian_norm_is_at_most_two_over_rho_cubed` (for rr > 0):
   |v|^2 <= 4 rr^2 |u|^2.
   Proof: by 1 and 2, (z.u)^2 <= rr |u|^2, so
   |v|^2 <= 3 rr^2 |u|^2 + rr^2 |u|^2.
   Dividing by (rr rho^3)^2: |Dg(z) u|^2 <= (2/rho^3)^2 |u|^2.
4. `jacobian_norm_two_is_attained`: for u = z, |v|^2 = 4 rr^3, equality.
5. `jacobian_eigenvalue_minus_one_on_orthogonal_directions`: for z.u = 0,
   |v|^2 = rr^2 |u|^2, so the eigenvalue is -1 (over rho^3).

So the spectrum of Dg(z) is {2, -1, -1}/rho^3 and the operator norm is exactly
2/rho^3. (Items 4 and 5 check only the norms |v|; the signs of the eigenvalues
come from the formula Dg(z) = (3 z z^T/rr - I)/rho^3 by hand, J2. The bound
needs only the norm.) This is the polynomial inequality asked for. (The first attempt, on the
unit sphere with the constraint n.n = 1, was too slow for the prover. The
unnormalised form needs no constraint. Nothing was weakened.)

## 4. J3 and the proof of the claim

Put X(s) = x2 + s q - c3, s in [0,1]. By hypothesis |X(s)| >= D, so g is C^1 near
the segment, and s -> g(X(s)) is C^1 with derivative Dg(X(s)) q. By the
fundamental theorem of calculus, componentwise,

    g(x1 - c3) - g(x2 - c3) = integral_0^1 Dg(X(s)) q ds.

Take norms (the norm of an integral of a vector function is at most the integral
of the norm, by pairing with the unit vector along the integral and Cauchy-Schwarz):

    |g(x1 - c3) - g(x2 - c3)| <= integral_0^1 ||Dg(X(s))|| r ds
                                <= integral_0^1 2 r/|X(s)|^3 ds <= 2 r/D^3.

The last step uses |X(s)| >= D, so 1/|X(s)|^3 <= 1/D^3 (scalar step
`hessian_norm_bound_is_monotone_in_distance` of the g6a leaf). Multiply by
gamma > 0 (theorem `tide_constant_with_mass_weights`, checking the constant 2
survives the factor gamma and does not depend on alpha, beta):

    |T| <= 2 gamma r / D^3.   QED

## 5. Checks of the factor 2 and of the units

- **Sharp.** Take c3 on the line through x1 and x2, beyond x1, x1 at distance D,
  and let r -> 0. Then |T|/r -> 2 gamma/D^3 (section 3, item 4). So 2 is the best
  constant for this hypothesis.
- **Scale.** `scale_invariance_of_the_bound`: if all lengths are scaled by k, the
  bound scales as 1/k^2, like an acceleration. So the same statement holds in
  units of the axis (note 89) and of the floor (note 95), with the same gamma.
  The constant 2 and gamma carry no unit; D and r are in the same length unit.
- **Weights.** The factor is gamma and not gamma alpha or gamma beta. That is
  right: T is a difference of two accelerations, each of which is G m3 times a
  field, with no mass of the pair in it. The pair masses enter only through
  alpha, beta in the placement of the segment, hence in the hypothesis.
- **Mismatch to avoid.** The coupling lambda_95 = gamma/(alpha beta) of note 95 is
  a coefficient in the energy (divided by G m1 m2/d). It is **not** the tide
  coefficient. In the tide, gamma alone appears. Note 89 calls 2 gamma/D^3 "lambda".

## 6. A precision on the hypothesis

The proof needs the **whole segment** at distance >= D, not just the endpoints.
Whether endpoints alone are enough is not settled (g6a leaf, section 7; a float
search gave sup 1.9988, a guess). A use in the drift step (J5) must supply the
segment hypothesis. A sufficient test, in terms of the pair centre:

    R - c r >= D, with R = |Y|, c = max(alpha, beta)

(theorem `distance_to_third_body_stays_at_least_D` of the g6a leaf, same scalar
step: |c3 - x| >= R - |x - xc| >= R - c r). Without a hypothesis the claim is
false: if the segment passes through c3, T is undefined.

## 7. What is left

Nothing beyond the three hand joins. The vector calculus (J2 differentiation,
J3 integral norm) is by hand; the algebra of the eigenvalue bound is run. Not
upgraded to "proved" because J1 to J3 are named sorries.

`uv run chemlean --sorries` lists J1, J2, J3 and nothing else.
