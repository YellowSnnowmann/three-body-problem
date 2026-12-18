# r2-g10-textbook-legendre-bernstein-gradient

**Status: proved-conditional.** The claim is true and the proof is short. It rests on one
recalled textbook formula (the Laplace first integral), which section 2 derives from two other
recalled facts. Nothing is weakened.

## Joins and sources (read this first)

Joins made by reading, checked by no program:

1. **Laplace first integral** `P_l(cos g) = (1/pi) int_0^pi (cos g + i sin g cos t)^l dt`.
   Source: Szego, *Orthogonal Polynomials* (Laplace's integrals); **recalled, not read**.
   The program checks it exactly at 39 rational points for l <= 30. That is evidence only.
2. The generating function `sum_l r^l P_l(x) = (1 - 2 r x + r^2)^(-1/2)` and the integral
   `int_0^pi dt/(A - B cos t) = pi/sqrt(A^2 - B^2)`: **recalled, not read**, used only in
   section 2.
3. Differentiation under the integral sign, and `|int f| <= int |f|`: standard calculus.
4. The vector-calculus reduction of section 1.
5. Bernstein's inequality (Zygmund) is **not used**. It was recalled only as the route this
   note avoids.

Float and grid numbers in the program are evidence, never proof.

## 0. The statement

For `l >= 0` let `T(g) = P_l(cos g)`. Claim: `|T'(g)| <= l` for every real `g`.

Since `T'(g) = -sin g * P_l'(cos g)`, this says `|P_l'(cos g)| sin g <= l` on `[0, pi]`,
the quantity the task names. The statement is well posed and true. It is sharp for `l = 1`
(`T = cos g`, `|T'| = |sin g|`, equal to 1 at `g = pi/2`). The exact grid run (l = 1..30,
`c = k/20`) shows `(|T'|/l)^2 <= 1` with the maximum 1 at `l = 1, c = 0`.

## 1. From the gradient to T'

Let `e` be the fixed unit vector, `f(q) = |q|^l T(g)` with `cos g = q.e/|q|`. In spherical
coordinates about `e`, away from the axis:

    grad f = l |q|^(l-1) T(g) q_hat + |q|^(l-1) T'(g) g_hat,

with `q_hat` radial and `g_hat` the unit vector of increasing `g`. They are orthogonal, and
`q x q_hat = 0`, `|q x g_hat| = |q|`. So

    |q x grad f| = |q|^l |T'(g)| = |q|^l |P_l'(cos g)| sin g.

On the axis (`g = 0` or `pi`), `f` is a polynomial (a harmonic polynomial), `grad f` is
parallel to `e` there by symmetry about the axis, so `q x grad f = 0`. This equals the
limit of the formula, because `T'(g) = -sin g P_l'(cos g) -> 0`. Hence

    |q x grad f| <= l |q|^l    for all q != 0, given |T'| <= l.

The task wrote `l |q|^l sup|P_l|`. With `sup |P_l| = 1` on `[-1, 1]` that is the same bound.
(Join 4: the spherical gradient formula is standard and not re-derived.)

## 2. The Laplace integral (join 1, from recalled facts)

Put `z = cos g + i sin g cos t`. For small `r` take `A = 1 - r cos g`, `B = i r sin g`. Then
`1 - r z = A - B cos t`, and `|B| < |A|` for small `r`, so

    (1/pi) int_0^pi sum_l r^l z^l dt = (1/pi) int_0^pi dt/(A - B cos t) = 1/sqrt(A^2 - B^2).

`A^2 - B^2 = 1 - 2 r cos g + r^2 cos^2 g + r^2 sin^2 g = 1 - 2 r cos g + r^2`. This is the
generating function of `P_l(cos g)`. Compare the coefficients of `r^l` (the series in `r`
converges uniformly in `t` for small `r`, so it may be integrated term by term). This gives
the Laplace integral. The branch of the square root is the one equal to 1 at `r = 0`; it is
fixed by continuity in `r`.

## 3. The proof of |T'| <= l

The integrand `z^l` is a polynomial in `cos g`, `sin g`, `cos t`, so it is smooth in `(g, t)`
on `R x [0, pi]`. Differentiate under the integral sign:

    T'(g) = (1/pi) int_0^pi l z^(l-1) w dt,    w = dz/dg = -sin g + i cos g cos t.

Two moduli, with `u = cos t`, `c = cos g`, `s = sin g`, `c^2 + s^2 = 1`:

    |z|^2 = c^2 + s^2 u^2 = 1 - s^2 (1 - u^2) <= 1,
    |w|^2 = s^2 + c^2 u^2 = 1 - c^2 (1 - u^2) <= 1,

because `u^2 <= 1`. The program proves both identities as polynomial identities
(`the_base_has_modulus_at_most_one`, `the_base_derivative_has_modulus_at_most_one`).
Therefore `|z^(l-1) w| <= 1` and

    |T'(g)| <= (1/pi) * l * pi = l.

For `l = 0`, `T` is constant and `T' = 0`. For `l = 1`, `z^0 = 1` and the same bound holds.
This is the whole proof. No Bernstein inequality and no bound `|P_l| <= 1` is needed
(that bound is itself the same estimate `|z| <= 1` without the derivative).

## 4. What this replaces

At `m1o-equal-mass-octupole-vanishing.totum.py` line 687 (line 602 before 2026-12-17) the sorry reads "Bernstein:
|d/dg P_l(cos g)| <= l, so |q x grad(|q|^l P_l)| <= l |q|^l; term-by-term gradient of the
Legendre series". This note settles the first half (sections 1 and 3). The second half,
"term-by-term gradient of the Legendre series", is **not** shown here. It is a separate
claim about interchanging the gradient and the sum over `l`, and it stays a sorry there.

## 5. What the program does

`uv run totum three_bodies/leaves/r2-g10-textbook-legendre-bernstein-gradient.totum.py`
passes. `--sorries` lists three, all named:

- `d/dg cos = -sin` and `d/dg sin = cos` (elementary, not encoded);
- the Laplace integral (join 1);
- the differentiation under the integral and the modulus bound (section 3, shown by hand).

Exact checks, in `fractions.Fraction`, grid `c = k/20`, `k = -19..19`, `l <= 30`:

- the Laplace sum `sum_k C(l,2k) c^(l-2k) (-(1-c^2))^k C(2k,k)/4^k` equals `P_l(c)` from the
  recurrence, at every grid point (evidence for join 1; the moments
  `(1/pi) int cos^(2k) t dt = C(2k,k)/4^k` are textbook, recalled);
- `(1 - c^2) P_l'(c)^2 <= l^2` at every grid point (evidence for the claim, not a proof, since
  the grid is finite).

## 6. Status and gaps

- Proved by hand, given join 1: `|T'(g)| <= l` for all `g`, `l`.
- Open reading joins: join 1 (and its derivation in section 2), join 4.
- If join 1 is wanted as a checked fact, the cheapest route is a polynomial identity:
  both sides are polynomials in `cos g` of degree `l`, and the Laplace sum satisfies the
  Legendre recurrence. That is not done here.
