# r2-g6a-tide-bound: the tide bound and the centre bound of note 89

Status: proved (segment hypothesis; endpoints-only version unsettled, see section 7), with three joins done by hand (J1 to J3 below). Every
step is shown in this file. The scalar steps are in
`r2-g6a-tide-bound.chem.py`; the vector steps are by hand.

## Joins made by reading, and sources

- J1: the equations of motion and the two identities for q'' and Y''
  (section 2). By hand here. No source needed.
- J2: the matrix DF and its operator norm (section 3). By hand here.
- J3: the mean value inequality for a C^1 vector map along a segment
  (section 3). Textbook. Proved here in one line from the fundamental
  theorem of calculus, so nothing rests on a citation.
- Note 41 (cited by note 89 for this bound): NOT read in this round.
  Nothing here rests on it. Its grep shows a bound |W| <= C/R^4 for a
  different quantity; that is not used.
- Note 89 sections 1 and 2 were read. The bound r < 2.04 is taken
  from note 89 (energy argument, "by maximizing 2r - rho r^2") and is
  NOT reproved here. It enters only as a hypothesis.

## 1. Setting

Units of note 89: m1 + m2 = 1, G = 1, and gamma = m3. Put m1, m2 >= 0.
Positions x1, x2, x3 in R^3 (the same proof works in R^n, n >= 2).
Let

    q = x1 - x2,   r = |q|,   b = m1 x1 + m2 x2   (pair centre),
    Y = x3 - b,    R = |Y|,   c = max(m1, m2),
    F(x) = (x3 - x) / |x3 - x|^3   for x != x3.

Equations of motion (G = 1):

    x1'' = m2 (x2 - x1)/r^3 + gamma F(x1),
    x2'' = m1 (x1 - x2)/r^3 + gamma F(x2),
    x3'' = -m1 F(x1) - m2 F(x2).

Check of the last line: the pull of body 1 on body 3 is
m1 (x1 - x3)/|x1 - x3|^3 = -m1 F(x1).

## 2. J1: the two identities

(a) Subtract the first two lines:

    q'' = -(m1 + m2) q/r^3 + gamma (F(x1) - F(x2)) = -q/r^3 + T,
    T := gamma (F(x1) - F(x2)).

So T is exactly the tide in note 89.

(b) The pair centre: b'' = m1 x1'' + m2 x2''. The internal terms
cancel: m1 m2 (x2 - x1)/r^3 + m2 m1 (x1 - x2)/r^3 = 0. So

    b'' = gamma (m1 F(x1) + m2 F(x2)).

Then Y'' = x3'' - b'' gives

    Y'' = -(1 + gamma) (m1 F(x1) + m2 F(x2)).             (Y)

## 3. J2 and J3: the tide

Claim T. Suppose every point of the segment [x2, x1] is at distance
>= D > 0 from x3. Then |T| <= (2 gamma / D^3) r.

Proof. Write v = x3 - x, rho = |v|, n = v/rho. F(x) = v rho^(-3).
Differentiating in x (so dv = -dx, d rho = -n.dx):

    dF = rho^(-3) dv - 3 rho^(-4) v d rho
       = -rho^(-3) dx + 3 rho^(-3) n (n.dx)
    so DF(x) = (3 n n^T - I) / rho^3.

The symmetric matrix 3 n n^T - I has eigenvalue 2 on n and -1 on the
two directions orthogonal to n. Its operator norm is 2, so

    ||DF(x)|| = 2/rho^3.                                         (J2)

Let x(s) = x2 + s q, s in [0,1]. F is C^1 on a neighbourhood of the
segment, because the segment misses x3. By the fundamental theorem of
calculus applied to each component,

    F(x1) - F(x2) = integral_0^1 DF(x(s)) q ds.

Taking norms,

    |F(x1) - F(x2)| <= integral_0^1 ||DF(x(s))|| |q| ds
                     <= (2/D^3) r,                               (J3)

since |x(s) - x3| >= D gives 2/|x(s)-x3|^3 <= 2/D^3 (scalar step
`hessian_norm_bound_is_monotone_in_distance`). Multiply by gamma >= 0:
|T| <= (2 gamma/D^3) r = lambda r. QED.

The constant 2 cannot be lowered. Put x3 on the line through x1, x2,
beyond x1, with x1 at distance D from x3 and x2 farther. On that line
F is the scalar 1/(d - t)^2, with derivative 2/(d - t)^3. As r -> 0,
|T|/r tends to 2 gamma/D^3, so no constant below 2 works.

## 4. The centre bound

Claim Y. If |x3 - x1| >= D and |x3 - x2| >= D, then
|Y''| <= (1 + gamma)/D^2.

Proof. |F(xi)| = 1/|x3 - xi|^2 <= 1/D^2. By (Y) and the triangle
inequality,

    |Y''| <= (1 + gamma)(m1 |F(x1)| + m2 |F(x2)|)
          <= (1 + gamma)(m1 + m2)/D^2 = (1 + gamma)/D^2.

(scalar step `centre_acceleration_is_a_convex_combination`). QED.

This uses only the two endpoints, not the segment. The "two
individual pulls" in note 89 are F(x1) and F(x2), weighted by m1, m2.

## 5. Which offsets are at most c r

The pair centre is b = x2 + m1 q (because b = m1 x1 + m2 x2 and
m1 + m2 = 1). So, for x(s) = x2 + s q with s in [0,1],

    x(s) - b = (s - m1) q.

In particular

    x1 - b = m2 q,   x2 - b = -m1 q.

Since 0 <= s <= 1 and m1 + m2 = 1, we get -m1 <= s - m1 <= m2, so

    |x(s) - b| <= max(m1, m2) r = c r                  (scalar step
                      `barycentre_offset_is_at_most_c_times_r`).

So the offsets of body 1 and body 2 are m2 r and m1 r; the larger is
c r, and EVERY point of the segment is at offset <= c r from the pair
centre. This is the statement needed for the hypothesis of Claim T.

## 6. The link to the hypothesis (1) of note 89

If r <= 2.04 (note 89, section 2, taken as given) and R >= D + 2.04 c,
then for every point x of the segment

    |x3 - x| >= R - |x - b| >= R - c r >= R - 2.04 c >= D

(scalar step `distance_to_third_body_stays_at_least_D`). So the
hypotheses of Claim T and Claim Y both hold, in particular the
endpoint distances. Hence note 89's two lines are correct as written,
once the constant 2.04 is read as "2.04 c bounds the largest offset",
and the 2 in lambda is the norm of DF.

## 7. Precise corrections and cautions

- The bound |T| <= lambda r is PROVED here under the hypothesis that the
  whole SEGMENT is at distance >= D. Whether endpoints alone suffice is
  NOT settled here. An earlier draft claimed a counterexample (x3 near
  the midpoint of a long segment, endpoints far away). That was wrong:
  the endpoints then lie on opposite sides of x3, |F(x1) - F(x2)| is
  about 2/D^2 while lambda r is about 4 gamma/D^2 (r about 2D), so the
  bound still holds. A float search (2 million random planar
  configurations, endpoints at distance >= 1) found sup |F(x1)-F(x2)|/r
  of about 1.9988 <= 2. That is a float guess, not a proof; nothing
  rests on it. In note 89 the segment condition is supplied by
  section 5 and r < 2.04, so it is not needed.
- The bound |Y''| <= (1+gamma)/D^2 needs only the endpoints.
- Both claims use m1 + m2 = 1 and G = 1 (the rescaled units).
  In other units the constants are G times what is stated.
- r < 2.04 is not proved here. It follows in note 89 from
  rho = 2/r - |u|^2 near 1; that step is outside this leaf.

## 8. What is left

Nothing in this lemma. The lemma depends on: the equations of motion
(J1), the matrix computation (J2), the fundamental theorem of
calculus (J3), and the hypothesis r <= 2.04 (a separate leaf).
`uv run chemlean --sorries` on the .chem.py lists exactly J1, J2, J3
as named sorries; they are shown above by hand.
