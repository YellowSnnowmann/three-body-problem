# r2-g6a-bootstrap. The first-exit bootstrap of note 89 section 2

Serves G6a. Checks: [r2-g6a-bootstrap.chem.py](r2-g6a-bootstrap.chem.py).

**Status: proved by hand, with the scalar arithmetic checked by chemlean.**
The vector steps (J1, J2) and the continuity argument (J3) are hand joins,
named as `sorry` in the file (chemlean reports the file as not finished: 1 sorry, 3 given-assumptions). No step is unproved by hand. Round 2 adversarial check found no false step. One small correction:
the exact product is 14.112 lambda, not 14.1 lambda. It still closes.

## Sources and joins

* [Note 89](../notes/89-b-binary-clock.md) sections 1 and 2. **Read.** No
  outside source. The continuity argument is textbook.
* Joins by reading, checked by no program:
  * **J1.** The equations of motion in the units of note 89, and the
    formulas for T and Y'' below (section 1 here, by hand).
  * **J2.** The norm of the derivative of the inverse square field, the
    mean value step, and R'' >= -|Y''| (section 2 here, by hand).
  * **J3.** The first-exit argument (section 4 here, by hand).
  * **J4.** Time reversal (section 5 here).
* The inequalities between numbers are checked in the .chem.py with exact
  rationals. No float is used.

## 0. Statement

Units: G(m1+m2) = 1. Put mu_i = m_i/(m1+m2), so mu1+mu2 = 1, and
gamma = m3/(m1+m2) > 0, c = max(mu1, mu2). Let q be the pair vector,
u = q', Y the position of body 3 relative to the pair centre, V = Y',
r = |q|, R = |Y|, w0 = Y0.V0/R0,

    rho = 2/r - |u|^2,    lambda = 2 gamma / D^3.

**Lemma.** Let D > 0 satisfy (1) of note 89:

    R0 + 7 min(0,w0) - 2.04 c > D + 49(1+gamma)/(2 D^2),   lambda <= .001.

Let rho(0) = 1. Let a solution of the three-body problem exist on [0,7]
with all three gaps >= d > 0 there. Then for all t in [0,7]:

1. |rho - 1| < 15 lambda <= .015;
2. r < 2.04 and r|u| < 1.008;
3. |T| <= lambda r and |B| <= lambda r^2, where T is defined in section 1
   and B = q.T;
4. R - 2.04 c > D, and every point of the pair segment is farther than D
   from body 3.

**Same on [-7,0].** Under the hypothesis with min(0,w0) replaced by
min(0,-w0), all four conclusions hold on [-7,0] (section 5). On all of
[-7,7] it is enough to assume (1) with 7 min(0,w0) replaced by -7|w0|.

Remarks. The strict "<" in item 1 needs lambda > 0, that is m3 > 0. If
m3 = 0 then T = 0, rho is constant, and item 1 holds with "<=". The gap
hypothesis is used only so that the solution is a C^2 collision-free
solution on [0,7] (r >= d > 0, and the distances to body 3 stay positive).

## 1. The equations (J1)

Place the pair centre at the origin of the relative frame. Then
x1 = mu2 q and x2 = -mu1 q are the positions of body 1 and 2, because
mu1 x1 + mu2 x2 = 0 and x1 - x2 = q. So |x_i| <= c r. Put

    F(z) = (Y - z)/|Y - z|^3.

Body 3 pulls body i with acceleration m3 F(x_i), in the units where the
pair parameter is 1: gamma F(x_i). The mutual pull gives
q'' = -q/r^3 (the inner parameter is G(m1+m2) = 1). Subtracting,

    q'' = -q/r^3 + T,    T = gamma ( F(x1) - F(x2) ).

The pair centre has acceleration gamma (mu1 F(x1) + mu2 F(x2)). Body 3
has acceleration -(mu1 F(x1) + mu2 F(x2)). Hence

    Y'' = -(1+gamma)(mu1 F(x1) + mu2 F(x2)).

Also rho' = -2 u.T: indeed d/dt(2/r) = -2 q.u/r^3, and
d/dt |u|^2 = 2u.q'' = -2 q.u/r^3 + 2 u.T.

## 2. Two estimates that need only distance > D (J2)

**Claim A.** Suppose |Y - z| >= D for every z on the segment [x2, x1].
Then |T| <= lambda r and |Y''| <= (1+gamma)/D^2.

*Proof.* Put W = Y - z and G(W) = W/|W|^3. Then
DG = I/|W|^3 - 3 W W^T/|W|^5. On W the eigenvalues are -2/|W|^3 and,
twice, 1/|W|^3. So the operator norm is 2/|W|^3 <= 2/D^3, and
F(z) = G(Y - z) has |DF| <= 2/D^3. The segment is in the domain, where F
is C^1. So

    |F(x1) - F(x2)| <= (2/D^3)|x1 - x2| = (2/D^3) r,

and |T| <= 2 gamma r/D^3 = lambda r.
Next, |F(x_i)| = 1/|Y - x_i|^2 <= 1/D^2. A convex combination of two
vectors of length at most 1/D^2 has length at most 1/D^2. So
|Y''| <= (1+gamma)/D^2. QED.

**Claim B.** Where R > 0, R'' >= -|Y''|.

*Proof.* R = |Y| is a norm of a C^2 curve, and it is C^2 where R > 0.
R' = Y.V/R. R'' = (|V|^2 - R'^2)/R + Y.Y''/R. By Cauchy-Schwarz,
R'^2 = (Y.V)^2/R^2 <= |V|^2, so the first term is >= 0. The second is
>= -|Y''| because |Y.Y''| <= R|Y''|. QED.

(Using the vector Y'' instead would be wrong: Y itself can turn. Only
the scalar R has the one-sided bound.)

## 3. Consequences of rho >= .985 (checked)

Suppose rho >= .985 at some time. Then 2/r = rho + |u|^2 >= rho, so
r <= 2/rho <= 2/.985 < 2.04 (checked: `r_below_2_04`: 2 < 2.04 x .985).
Next r^2|u|^2 = 2r - rho r^2, and rho(2r - rho r^2) = 1 - (1 - rho r)^2
<= 1 (checked), so r^2|u|^2 <= 1/rho <= 1/.985 < 1.008^2
(checked: `speed_below_1_008`, 1 < 1.008^2 x .985 = 1.0008...). So
r|u| < 1.008. Both are strict.

## 4. The first-exit argument (J3)

Let P(s) be the pair of closed conditions

    |rho(s) - 1| <= 15 lambda   and   R(s) >= D + 2.04 c.

Let S = { t in [0,7] : P(s) holds for all s in [0,t] }.

*S is not empty.* P(0): rho(0) = 1, and R0 >= R0 + 7 min(0,w0)
> D + 2.04 c + 49(1+gamma)/(2D^2) > D + 2.04 c.

*S is closed.* rho and R are continuous in t (the solution is regular
by the gap hypothesis), so each condition is closed in s, and S is an
interval [0, T0] with T0 = sup S in S.

*On [0,T0] the bounds are strict.* Take t in [0,T0].

(a) By P and 15 lambda <= .015 we have rho >= .985 on [0,T0]. By
section 3, r < 2.04 and r|u| < 1.008 on [0,T0].

(b) Distance. For z on the segment, |z| <= c r < 2.04 c (J1, and c > 0).
So |Y - z| >= R - |z| > R - 2.04 c >= D, using P. (Checked in
`segment_distance_exceeds_D`.) So Claim A applies on [0,T0]:
|T| <= lambda r, |B| = |q.T| <= lambda r^2, and
|Y''| <= (1+gamma)/D^2 =: K.

(c) Drift of rho. |rho'| = 2|u.T| <= 2 lambda r|u| < 2.016 lambda on
[0,T0]. With rho(0) = 1,
|rho(t) - 1| <= 2.016 lambda t <= 14.112 lambda < 15 lambda (checked:
`rho_drift_below_15_lambda`; lambda > 0). Strict.

(d) Distance of body 3 from the centre. R > 0 on [0,T0] by P, so Claim B
gives R'' >= -K on [0,T0]. Integrating twice from 0,
R'(t) >= w0 - K t, R(t) >= R0 + w0 t - K t^2/2. The last is at least
R0 + 7 min(0,w0) - 49 K/2: if w0 >= 0, w0 t >= 0 and t^2 <= 49;
if w0 < 0, w0 t >= 7 w0. Then hypothesis (1) gives
R(t) > D + 2.04 c (checked in two cases: `radial_trial_bound_closes`).
Strict.

*Closing.* Suppose T0 < 7. Then (c) and (d) at T0 are strict, so by
continuity they still hold on [T0, T0 + epsilon], and P holds on
[0, T0 + epsilon]. That contradicts T0 = sup S. So T0 = 7.

Now (a) to (d) hold on all of [0,7]. They are items 1 to 4:
item 1 is (c), item 2 is (a), item 3 is (b), item 4 is (d) and (b). QED

## 5. Time reversal (J4)

Put q~(t) = q(-t), Y~(t) = Y(-t). Newton's equations have second
derivatives only, so they are unchanged. The data become
(q0, -u0, Y0, -V0). The quantities rho, r, |u|, R, T, B and the gaps are
the same at t and -t. Only w0 becomes -w0. So the lemma applied to the
reversed solution gives items 1 to 4 on [-7,0] under (1) with
min(0,-w0). For both sides at once, note min(0,w0) >= -|w0| and
min(0,-w0) >= -|w0|, so (1) with -7|w0| in place of 7 min(0,w0) suffices
for [-7,7].

## 6. Where the old text was thin

* "R'' >= -|Y''|": needs R > 0 and Cauchy-Schwarz; it is false without
  them in general for the vector. Done in Claim B.
* Strictness at the exit time: the set S is closed, so P holds at T0
  in the closed form, and (c), (d) are then strict, which is what lets
  the interval extend.
* 2/.985 < 2.04 and 1/sqrt(.985) < 1.008: checked.
* The exact drift is 14.112 lambda. A figure of 14.1 lambda is slightly
  too small; nothing depends on it (15 is what is used).
* The bound uses only the distance from body 3 to the pair segment, not
  the gaps >= d. The gap hypothesis is there for existence.

## 7. What is not shown

Nothing in the statement. The only sorries are the hand joins J1 to J4
above, each shown by hand in this file. `uv run chemlean --sorries` on
the .chem.py lists exactly these four.
