# r2-g10: Taylor remainder for F(z) = z/|z|^3 with the norms 2, 6, 24

Serves `s1-tidal-force-and-potential-bounds-general`. Kind computation.
Status: **reduced** to one named textbook `sorry` (Taylor with integral remainder, vector
valued). The derivative norms (part a) are proved by program from the explicit series, with
three joins by reading. The statement is well posed and the constants 2, 6, 24 are true and sharp.

## Joins made by reading, and sources

- J1. `F(z+th) = (z+th) p^(-3/2)`, `p = 1 + 2ct + t^2`, for `|z| = |h| = 1`, `c = z.h`. Hand
  algebra from `|z+th|^2`.
- J2. The Taylor series of `p^(-3/2)` at 0 is the only power series `S` with `S(0) = 1` and
  `S^2 p^3 = 1 + O(t^4)`. The program checks the polynomial identity `S^2 p^3 - 1 = t^4 Q`
  for the stated `S`; that this fixes the series is analytic uniqueness, read.
- J3. `D^kF(z)[h,...,h] = k! x (coefficient of t^k in F(z+th))`, and homogeneity
  `D^kF(lambda z) = lambda^(-(k+2)) D^kF(z)` for `lambda > 0`, with `|h|`-homogeneity of degree k.
  Read.
- J4. Taylor's theorem with integral remainder, and `|int v| <= int |v|` for a vector integral.
  This is the one named `sorry` in the program (`segment_and_integral_remainder_steps`).
  Textbook, not read in a text.
- J5. Float evidence, not proof: a numerical maximisation (60 random Nelder-Mead starts) of the
  full symmetric multilinear norms `sup |D^2F[h1,h2]|` and `sup |D^3F[h1,h2,h3]|` over unit
  vectors, at `z = e3`, gave 6.000000 and 24.000000, equal to the diagonal values. See the
  remark in section 5; nothing rests on it.
- Sources: `s1-tidal-force-and-potential-bounds-general.md` sections 2 to 3 (read). No paper.

## 1. Pinned statement

`F(z) = z/|z|^3` on `R^3 \ {0}`. For `h` a vector write `D^kF(z)[h^k]` for the k-th derivative
applied to `h` k times (the diagonal value). This is the form used in the s1 proof; no
polarisation to distinct arguments is needed there.

**(a)** For `z != 0` and every `h`:

    |DF(z)[h]|    <= 2  |h|   / |z|^3,
    |D^2F(z)[h^2]| <= 6  |h|^2 / |z|^4,
    |D^3F(z)[h^3]| <= 24 |h|^3 / |z|^5.

Equality holds when `h` is parallel to `z`. So `c_1, c_2, c_3 = 2, 6, 24` are the true
(diagonal) constants. They are not weaker than needed and not false.

**(b)** Let `|h| <= theta |z|`, `0 <= theta < 1`, `s = 1 - theta`. Then `|z + u h| >= s|z|` for
`u in [0,1]`, and

    (A) |F(z+h) - F(z) - DF(z)h| <= (1/2) sup_u |D^2F(z+uh)[h^2]| <= 3 |h|^2 / (s|z|)^4,
    (B) |F(z+h) - F(z) - DF(z)h - (1/2) D^2F(z)[h^2]| <= (1/6) sup_u |D^3F(z+uh)[h^3]|
        <= 4 |h|^3 / (s|z|)^5,
    (C) |F(z+h) - F(z)| <= sup_u |DF(z+uh)| |h| <= 2 |h| / (s|z|)^3.

Part (i) of the task text, `|F(z+h) - F(z)| <= 2|h|/((1-theta)^3|z|^3)`, is (C). It is true.
The "precise form" `3|h|^2/((1-theta)^4|z|^4)` is (A), for the remainder after the linear term.
Both match section 3 of the s1 note. Nothing in the task text is false or ill posed; only the
two displays were run together.

## 2. Part (a) by hand, with what the program checks

Take `|z| = |h| = 1`, `c = z.h in [-1,1]`. By homogeneity (J3) this is enough.
With `a2 = (15c^2-3)/2`, `a3 = (15c-35c^3)/2`, put `S = 1 - 3ct + a2 t^2 + a3 t^3`.

Step 1 (program `gegenbauer_series_is_correct_to_order_three`). The identity
`S^2 (1+2ct+t^2)^3 - 1 = t^4 Q(t,c)` holds, `Q` an explicit polynomial. So the t^1, t^2, t^3
coefficients of `S^2 p^3` vanish and `S = p^(-3/2) + O(t^4)` (J2).

Step 2. `F(z+th) = (z+th) S + O(t^4)`. The coefficients are:

    t^1:  h - 3c z                 (so DF(z)h = h - 3c z)
    t^2:  a2 z - 3c h              (so D^2F[h^2] = 2 a2 z - 6c h = (15c^2-3) z - 6c h)
    t^3:  a3 z + a2 h              (so D^3F[h^3] = 6 (a3 z + a2 h))

Step 3 (programs `first_`, `second_`, `third_derivative_norm_squared`). With `|z|=|h|=1`:

    |h - 3cz|^2          = 1 + 3c^2                       <= 4,
    |(15c^2-3)z - 6ch|^2 = 45c^4 - 18c^2 + 9              <= 36,
    |a3 z + a2 h|^2     = a3^2 + 2c a2 a3 + a2^2         <= 16.

The slack identities are `4 - (1+3c^2) = 3(1-c^2)`, `36 - (...) = 9(1-c^2)(5c^2+3)`,
`16 - (...) = (5/4)(1-c^2)(35c^4+2c^2+11)`. All three factors are nonnegative on `|c| <= 1`
(the program derives the bounds from `c^2 <= 1`, `c^2 >= 0`). Taking square roots (norm
is nonnegative): `|DF| <= 2`, `|D^2F| <= 6`, `|D^3F| <= 24`, for unit `z, h`.

Step 4 (program `constants_are_attained_at_c_equal_one`). At `c = 1`: `1+3 = 4`,
`45-18+9 = 36`, `a2 = 6`, `a3 = -10`, `(a3+a2)^2 = 16`. So the constants are attained, and are
the best possible. Matches `d^k/dt^k (1+t)^(-2) = (-1)^k (k+1)! (1+t)^(-k-2)`:
`2, 6, 24` at `t = 0`.

Step 5 (homogeneity, J3). For `|z| = rho`, `D^kF(z)[h^k] = rho^(-(k+2)) D^kF(z/rho)[h^k]`
since `F(lambda z) = lambda^(-2) F(z)`. Scaling `h` to unit length and using that
`D^kF[h^k]` is homogeneous of degree k in `h` gives (a).

## 3. Part (b) by hand (all of it is the textbook sorry J4 plus one line)

Segment. For `u in [0,1]`: `|z+uh| >= |z| - u|h| >= (1-theta)|z| = s|z|`. Reverse triangle
inequality. So `z + uh` stays away from 0, `F` is smooth on a neighbourhood of the segment,
and `g(u) = F(z+uh)` is smooth on `[0,1]` with `g^(k)(u) = D^kF(z+uh)[h^k]`.

Taylor with integral remainder, applied to each component of `g` (J4):

    g(1) - g(0) - g'(0)                = int_0^1 (1-u)   g''(u)  du,
    g(1) - g(0) - g'(0) - g''(0)/2     = int_0^1 (1-u)^2/2 g'''(u) du.

Then `|int v du| <= int |v| du` for a vector valued `v` (Euclidean norm; proof: pair with the unit
vector in the direction of the integral and use Cauchy-Schwarz). With `int_0^1 (1-u) du = 1/2`
and `int_0^1 (1-u)^2/2 du = 1/6`, and (a) at the point `z+uh` with `|z+uh| >= s|z|`:

    (A) <= (1/2)(6 |h|^2/(s|z|)^4) = 3|h|^2/(s|z|)^4,
    (B) <= (1/6)(24 |h|^3/(s|z|)^5) = 4|h|^3/(s|z|)^5,
    (C) <= int_0^1 |DF(z+uh)h| du <= 2|h|/(s|z|)^3.

The sup of `|D^kF|` over the segment is at the point of smallest `|z+uh|`, since the bound in
(a) decreases in `|z|`; the lower bound `s|z|` is all that is used.

## 4. What the program shows and what it does not

Shown by chemlean: Step 1 identity, the three squared-norm bounds (from `|c| <= 1`), the three
slack identities, sharpness at `c = 1`.

Run: `uv run chemlean three_bodies/leaves/r2-g10-textbook-taylor-remainder-force.chem.py`
reports 6 theorems, one on the `sorry`, three resting on the `given` assumptions `0 <= c^2 <= 1`
(the facts about `c`, not an unproved step). `--sorries` lists only
`segment_and_integral_remainder_steps`: "Taylor theorem with integral remainder and the norm of a
vector integral".

Not shown by any program (hand joins): J1, J2 (uniqueness), J3, J4, and the identification of the
squared norms with `|z|=|h|=1`, `z.h = c` (expanding `|a z + b h|^2 = a^2 + 2abc + b^2`; that
last line is inside the program as the displayed polynomial, but that the polynomial is the norm
is read).

## 5. Remark on the diagonal norm versus the full multilinear norm

The theorem uses the diagonal values `D^kF[h^k]` only. The full operator norm
`sup |D^kF[h_1,...,h_k]|` over unit `h_i` is the quantity "operator norm of the k-th derivative
tensor" in the task text. For a vector valued symmetric form it can in general exceed the
diagonal norm. Here the float run (J5) found no excess (6 and 24 again). That is evidence only;
no proof is given here that the two norms agree for F. It is not needed: the s1 proof,
inequalities (A), (B), (C) and the potential bound in its section 6, all use the diagonal form.
If a later leaf needs `|D^2F[h1,h2]| <= 6|h1||h2|/|z|^4` with distinct arguments, it is a
separate statement: the first-order case is an eigenvalue fact (`DF` is symmetric with eigenvalues
`1,1,-2` over `rho^3`), and the second and third orders are open here beyond the float check.

## 6. Verdict

Reduced to one textbook `sorry` (Taylor with integral remainder and the vector-integral norm
inequality), which the s1 program can adopt in place of `taylor_remainder_and_segment_steps`.
The sorry is smaller and precise: it contains no estimate on F. The estimates on F (a) are
shown by program from join J2/J3. Constants 2, 6, 24: true, sharp, not changed.
