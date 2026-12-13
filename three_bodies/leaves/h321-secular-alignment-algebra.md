# h321. The secular alignment algebra, with a quantitative bound

Leaf of H32 in [LEAF_B.md](../../LEAF_B.md). Status: **proved** as the
algebraic lemma stated in section 1, with the joins listed below.
The statement of the task needed two added hypotheses (section 5).

## Joins and sources

Joins made by reading, checked by no program:

1. The limit model is the one of
   [note 100](../notes/100-b-polar-alignment.md) sec. 3: m and A are
   constant, A is nonzero and orthogonal to m (A is an eccentricity vector
   in the outer plane), k is a unit vector, c = k.m, and
   k' = c k x m. I read note 100 sec. 3. I did not re-derive that limit,
   and nothing here supports it.
2. The residual is the one of
   [note 184](../notes/184-b-polar-band.md) sec. 2. I read that formula
   and did not re-derive it from the equations of motion.
3. The trigonometric steps of sections 3 and 4 (a two-point identity for
   sin squared, and concavity of sin on [0, pi/2]) are by hand in this
   file. The program checks their polynomial parts only.
4. Passing from this exact model to the real orbit (errors in m, A, the
   rotation rate, and the residual) is not part of this lemma. Section 6
   says what that step needs.

Checked by the program
[h321-secular-alignment-algebra.chem.py](h321-secular-alignment-algebra.chem.py):
the vector components in section 2, the norm identity, the floor
F^2 + c^2 G^2 >= 1/16, the near-target inequality, the two-point identity and
the two-point bound. It has no `sorry`. Ten theorems pass. Five of them rest
on the `given` hypotheses they state.
No source outside the repo is used.

## 1. Statement

Let m be a unit vector and A a vector with A.m = 0 and |A| = alpha > 0.
Let k(t) be a unit vector with c = k.m constant and
k' = c k x m on a window [t0, t0 + T], T > 0. So k turns about m at angular
speed -c, with 0 <= |c| <= 1. Put

    F = (1 - 5c^2)/4,    G = (11 - 15c^2)/4,    beta = 5/2,

    R(t) = k x [ F A + beta (k.A)(k - c m) ],
    S = sup over the window of |R(t)| / alpha,
    d = |k(t0) x A| / alpha     (sine of the angle from k(t0) to the line of A).

**Lemma.** For every such state,

    S^2 >= kappa(T) d^2,     kappa(T) = min( 1/64, T^2/(160 pi^2) ).

In particular |c| <= d <= S / sqrt(kappa(T)). If R = 0 on a window of positive
length then d = 0, so c = 0 and k = +A/|A| or -A/|A|. Conversely both hold
exactly when R vanishes at t0 with c = 0.

The constant depends on T and must. At c^2 = 11/15 and k(t0) = A/|A| we have
G = 0 and R(t0) = 0, but d is about 0.86. Only the motion of k over the
window rules this state out.

## 2. Reduction to three scalars

Take m = e3 and A = alpha e1. Write k = (x, y, c) with x^2 + y^2 = 1 - c^2.
Since k x k = 0,

    R = F k x A - beta c (k.A) k x m.

Computing the cross products (the program checks this with k.A = alpha x
and W = F A + beta (k.A)(k - c m)):

    R / alpha = ( -beta c x y,  c (F + beta x^2),  -F y ).

Also |k x A|^2 / alpha^2 = c^2 + y^2, so d^2 = c^2 + y^2.

Put l = sqrt(1 - c^2) and x = l cos(e), y = l sin(e), where e is the angle
of the horizontal part of k from A. Since k turns at speed -c, e(t) = e0 - c t.
Let s = sin^2 e. The program checks, from x^2 = (1-c^2)(1-s) and
y^2 = (1-c^2) s, the polynomial identity

    |R|^2 / alpha^2 = F^2 s + c^2 G^2 (1 - s) =: Q.            (1)

(Here G = F + beta(1 - c^2) appears from F + beta l^2.) Also
d^2 = c^2 + (1 - c^2) s. At c = +-1 we have x = y = 0, s drops out
(F^2 = G^2 = 1) and Q = 1, which agrees with |R| = alpha |F c| = alpha.

So the two outer-plane components of the note have multipliers F and
c G on the rotating axes (the axes along u and m x u, with u the
horizontal part of k), and the m-component is a third one, equal to
-F l sin e. Formula (1) says the squared size is

    F^2 sin^2 e + c^2 G^2 cos^2 e.

## 3. Case A: c^2 <= 1/10. One time is enough

Here F >= 1/8 and G >= 1/8, since F and G fall as c^2 rises and
F(1/10) = 1/8, G(1/10) = 19/8. The program checks that for 0 <= s <= 1,

    F^2 s + c^2 G^2 (1 - s) >= (1/64)( s + c^2 (1 - s) ).

Now s + c^2(1-s) = c^2 + (1 - c^2) s, which is exactly d^2 at t0. Hence
S^2 >= Q(t0) >= d^2 / 64. No dependence on T.

## 4. Case B: c^2 > 1/10. Two times and the turning of k

Put P = c^2 G^2. By the identity
16 (F^2 + P) = 1 + c^2 (111 - 305 c^2 + 225 c^4) and the fact that the
quadratic 225 x^2 - 305 x + 111 has discriminant 305^2 - 4*225*111 =
-6875 < 0, we have

    F^2 + P >= 1/16 for every real c.                          (2)

(This is the exact statement that F and G, hence the two multipliers, never
vanish together, in the strong form with a floor. G - F = beta (1 - c^2).)

Let Delta = min( |c| T, pi/2 ) and g = cos Delta, so 0 <= g <= 1. Put
t1 = t0 and t2 = t0 + Delta/|c|, which lies in the window. The angles
satisfy e2 = e1 -+ Delta. Let s_i = sin^2 e_i and write Q_i = F^2 s_i + P (1 - s_i).

*Two-point identity.* With e2 = e1 + D (swap roles for the other sign),

    s1 + s2 = 1 - cos D cos(e1 + e2),    |cos(e1 + e2)| <= 1.

The program checks the polynomial form: from sin^2 + cos^2 = 1 for e1 and
D it follows that sin(e2)^2 + cos(e2)^2 = 1, that
s1 + s2 = 1 - cos D (cos e1 cos e2 - sin e1 sin e2), and that
(cos e1 cos e2 - sin e1 sin e2)^2 + (cos e1 sin e2 + sin e1 cos e2)^2 = 1.
Since cos D = g >= 0 we get

    1 - g <= s1 + s2 <= 1 + g.

*Two-point bound.* Q1 + Q2 = F^2 (s1+s2) + P (2 - s1 - s2) is linear in
s1 + s2, so on the interval [1-g, 1+g] it is at least its smaller end value.
Both end values are at least (1 - g)(F^2 + P) because F^2 and P are
nonnegative. The program checks this step. Hence

    S^2 >= (Q1 + Q2)/2 >= (1 - cos Delta)(F^2 + P)/2
         = sin^2(Delta/2) (F^2 + P) >= sin^2(Delta/2)/16     by (2).

*Concavity.* sin is concave on [0, pi/2], so it lies above its chord:
sin y >= 2y/pi there. With y = Delta/2 <= pi/4 this gives
sin(Delta/2) >= Delta/pi. Now |c| > 1/sqrt(10), so
Delta >= min( T/sqrt(10), pi/2 ) and

    sin^2(Delta/2) >= min( T^2/(10 pi^2), 1/4 ).

Therefore S^2 >= min( T^2/(160 pi^2), 1/64 ) >= kappa(T) d^2, using d <= 1.

Cases A and B together prove the lemma. Then c^2 <= d^2 follows from
d^2 = c^2 + y^2. If S = 0 then d = 0, so c = 0 and y = 0, and with c = 0 we
get x = +-1, which is k = +-A/|A|.

## 5. What the statement needed

The statement as given in the task is true with these additions, and
false or ill-posed without them.

1. **A orthogonal to m.** The m-component of the bracket is F (A.m).
   Without A.m = 0 the "outer plane components" are not the whole residual.
   The note takes A in the outer plane, so this is the right hypothesis.
   It is needed: take A = m and k = m. Then c = 1, k' = 0, and
   R = m x [-m] = 0 for all time, yet c is not 0. So the conclusion fails
   without A.m = 0. (Added in review; checked by hand.)
2. **A nonzero.** If A = 0 then R = 0 for every k. The quantitative form
   scales by alpha, so alpha must stay away from zero. In the use, |A| -> 1.
3. **c is k.m.** The two multiplier formulas use that k - c m is the
   horizontal part of k. If c were an independent rate the algebra changes.
4. **Constants depend on the window length T.** See the example in section 1.
   The dependence is polynomial, T^2, for T below about 5, and
   does not degrade as c -> 0 (Case A).

The note's argument about the two multipliers is correct. Its case split
is as follows. If |c| = 1 then F = -1 and |R| = alpha.
If 0 < |c| < 1 then F and G do not vanish together, and where one of them
does, the other component still turns through the window. Formula (1)
shows this in one line. A weaker route also works: the component along
the fixed direction A is -beta c l^2 sin e cos e alpha, whose zero set on a
window is isolated for c != 0. So R = 0 on a window of positive length
already forces c = 0 (when 0 < |c| < 1), and |c| = 1 is excluded since
|R| = alpha there.

## 6. What this does not give, and what H32 still needs

* The lemma is exact for the frozen model. The real orbit has errors in
  m, A, the rotation rate and in the residual. A stability step is needed:
  if along the window |k' - c k x m|, |m' |, |A'| and the neglected terms
  of the averaged torque are at most epsilon, then the true residual
  differs from R of the frozen model by at most C epsilon with C absolute,
  because R is polynomial in (k, A, c, m) with bounded coefficients on
  bounded sets. I did not write that estimate here. It is the join to the
  statement in note 184 that errors tend to zero uniformly.
* With the lemma, "choosing the tested circuit arbitrarily" is not needed:
  any window of length T >= T0 gives d <= S / sqrt(kappa(T0)) with one
  constant. Compactness of the family of limits is not used.
* The note also concludes k stays near the line of A on the whole window.
  Suppose d <= 1/2. Then |c| <= d, l >= 0.86 and |sin e0| <= 1.2 d, so
  |sin e(t)| <= |sin e0| + |c| T <= d (1.2 + T) and
  d(t)^2 <= c^2 + sin^2 e(t) <= d^2 (1 + (1.2 + T)^2) at every time of the
  window. This is a hand estimate.
* Float runs were done as a sanity check only (random states, many T). The
  ratio S^2 / (kappa d^2) stayed above 3.6. This is evidence for the
  constant and not part of the proof.

## 7. Check commands

    uv run chemlean three_bodies/leaves/h321-secular-alignment-algebra.chem.py
    uv run chemlean --sorries three_bodies/leaves/h321-secular-alignment-algebra.chem.py

The second lists no sorries.
