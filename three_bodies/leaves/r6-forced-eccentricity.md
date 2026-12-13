# Lemma r6-forced-eccentricity

Status: **proved-conditional** (algebra exact; order and coefficient rest on sorries A, B; spatial form and equal-mass lower bound weaker, see 3 and 6).

Serves node R of `LEAF_B.md`. Kind: computation. Companion program:
`r6-forced-eccentricity.chem.py` (`uv run chemlean FILE`; `--sorries` lists three).

## Reading and joins

**Read.** `LEAF_B.md`, the node-R row and the tree (only those parts). Note 41, section 1
and the start of section 2 (conventions: G times total mass is one, `q,u`, `Y,V`, `A`).
Note 182, lines 1 to 30 (the threshold `R^(-1/2-delta)`). `r1-parabolic-asymptotics.md`,
only the lines on the rate `R^(-3/2)` (greps, not the whole file). Note 183 was not read.

**Not read, nothing rests on them.** Kozai 1962, Lidov 1962, Ford-Kaula-Tremaine 2000,
Naoz 2016. The octupole order and the mass factor were recalled in the task. Here both are
derived (section 2) and the recollection is only confirmed, not used.

**Joins by reading (no program checks them).**

1. J1. The tidal force on the pair vector, its Taylor expansion in `q`, and the use of the
   pair centre as origin. The program checks the binomial series of `F(Y) = Y/|Y|^3`, not
   that it is the three-body force.
2. J2. The formula `e' = (1/kappa)[2(v.f)q - (q.v)f - (q.f)v]` for
   `e = (v x h)/kappa - q/r`. A direct computation, not rechecked.
3. J3. The first-order Kepler expansion in `e` (stated in the program).
4. J4. Three named sorries (section 7): averaging remainder, outer-orbit corrections, and
   the equal-mass case beyond finite order.
5. J5. `K = G(m + m3)`, as in note 41 (where it is `1`). Only the coefficient table needs it.
6. J6. The float run in section 8 is evidence only.

## 0. The statement, and what is wrong with it as given

The task statement is mostly right. It needs five corrections.

1. **"e = 0 is invariant at that order" is true for the secular (inner-averaged) rate, not for
   the osculating `e`.** The quadrupole makes the osculating `e` oscillate with amplitude of
   order `R^-3`. So `e` is never exactly 0 at a finite `R`. The mean is what is invariant.
2. **The octupole factor is `(m2 - m1)/m`** with `q = x1 - x2`. The sign flips with the
   labelling. The modulus is `|m1 - m2|/m`.
3. **"Rational function of masses" is true for the square of the coefficient.** The
   coefficient has `sqrt(kappa/K) = sqrt(m/(m+m3))`.
4. **The coefficient depends on the outer direction only through the direction of the vector,
   in the plane.** Its size does not depend on the angle. In space it depends on the angle
   `iota` between the outer direction and the inner angular momentum, through `1 - 5 cos^2 iota`.
5. **"Codimension one" is wrong.** The limit `e_inf` is a vector in the inner plane, two real
   numbers. Circular means both are zero: codimension two (section 6).

## 1. Setting

Inner pair `m1, m2`, `m = m1 + m2`, `a = m2/m`, `b = m1/m`, `q = x1 - x2`, `kappa = G m`.
Third mass `m3`, `Y` = third body minus pair centre, `R = |Y|`, `Yhat = Y/R`. Outer orbit
parabolic limit: `R(t) = (9K/2)^(1/3) t^(2/3) (1 + O(1/R))`, `R'^2 = 2K/R`. Inner orbit near
circular, semi-major axis `a`. The mass ratios are written `a_m = m2/m`, `b_m = m1/m` in
this section and in section 2, so as not to clash with `a`.

Inner equation: `q'' = -kappa q/|q|^3 + f`, with

    f = G m3 [ F(Y - a_m q) - F(Y + b_m q) ],     F(Y) = Y/|Y|^3.

Let `mu3 = m3/m`, `n = sqrt(kappa/a^3)`, `phi` the inner phase, `theta` the direction of `Yhat`
(planar). The eccentricity vector `E = e_x + i e_y` obeys exactly

    E' = (1/kappa) [ 2 (v.f) q - (q.v) f - (q.f) v ].           (1.1)

## 2. Multipole terms (checked: sections 1 and 2 of the program)

Write `F(Y + lambda q) = sum_j G_j lambda^j` with `|Y|` fixed. Then
`f = G m3 sum_j [(-a_m)^j - b_m^j] G_j / R^(2+j)`. Exact steps in the program:

- `a_m + b_m = 1` and `a_m^2 - b_m^2 = (m2 - m1)/m`.
- `G_1 = q - 3 (q.Yhat) Yhat`, so the **quadrupole force** (degree 1 in `q`, size `R^-3`) is
  `f_2 = (G m3/R^3) [3 (q.Yhat) Yhat - q]`.
- `G_2 = (1/2)[15 (q.Yhat)^2 Yhat - 6 (q.Yhat) q - 3 q^2 Yhat]`, so the **octupole force**
  (degree 2 in `q`, size `R^-4`) is `f_3 = G m3 ((m2 - m1)/m) G_2 / R^4`.
- Even degree `j` carries `a_m^j - b_m^j`, which is **zero at equal masses**. Odd degree
  carries `-(a_m^j + b_m^j)`, never zero.

The words "quadrupole" and "octupole" refer to degrees 1 and 2 in `q`. This is the usual
naming in hierarchical triples.

## 3. The circular orbit: Fourier series (checked: section 4 of the program)

Take `q = a e^(i phi)`, `phi = sigma n t` (`sigma = +1` or `-1`), `a = n = kappa = 1`.
Put `Yhat = e^(i theta)`. The bracket (1.1) is linear in `v`, and `q.v = 0`, so
`sigma = -1` gives exactly minus the `sigma = +1` series. Take `sigma = +1`. In units of
`mu3 n (a/R)^3` and `mu3 n d (a/R)^4`, with `d = (m2 - m1)/m` (`z = e^(i phi)`, `w = e^(i theta)`):

    quadrupole:  E' = -(i/2) z - (9i/4) z^-1 w^2 + (3i/4) z^3 w^-2                  (3.1)
    octupole:    E' = -(15i/16) [ 3 z^-2 w^3 + w + (1/5) z^2 w^-1 - z^4 w^-3 ]       (3.2)

The program checks both identities exactly in Gaussian-rational Laurent polynomials.

**Reading of (3.1).** The quadrupole has odd harmonics only. There is **no constant term**
in `z`. So at `e = 0` the averaged quadrupole rate is exactly zero. The frequencies in time
are `n`, `n - 2 Omega`, `3n - 2 Omega` up to sign (here `Omega = theta'`). Since `Omega -> 0`
they stay at least `n/2` away from zero. There is no resonance.

**The forced oscillation.** Integrating (3.1) over the inner phase (the program checks the
derivative) gives the non-secular quadrupole part of the eccentricity vector:

    E_osc = mu3 (a/R)^3 [ -(1/2) e^(i phi) + (9/4) e^(2 i theta - i phi) + (1/4) e^(3 i phi - 2 i theta) ].   (3.3)

Its size is at least `(9/4 - 1/2 - 1/4) = 3/2` and at most `1/2 + 9/4 + 1/4 = 3` times
`mu3 (a/R)^3` (triangle inequalities). The upper bound 3 is attained (at `phi - theta = pi/2`).
The lower bound 3/2 is **not** attained: the three phases obey `p2 + p3 = 2 p1`, so they are
not independent. A float scan of `|-(1/2)e^(iu) + (9/4)e^(-iu) + (1/4)e^(3iu)|` over `u = phi - theta`
gives a minimum near `1.8856` (looks like `4 sqrt2/3`; float, not proved). So the true range
is about `[1.886, 3]`, and `3/2` is a valid but non-sharp lower bound. The corrections for the slow change of `R` and `theta` are
of relative size `Omega/n + Rdot/(R n)`, which is `O(R^(-3/2))`. This is a bounded,
oscillating term of order `R^-3`, as asked. Hand join: the integration by parts with
`R` and `theta` varying (sorry A).

**The octupole oscillating part** is the three terms of (3.2) with `z^k`, `k != 0`. Their
integral over the phase is bounded by `sum |c_k|/|k| = 111/64` times `|d| mu3 (a/R)^4` (checked).
So it is `O(R^-4)`, smaller than `R^-3`.

## 4. The two secular sources at e = 0

**4.1 The quadrupole.** The constant term of (3.1) is zero. This holds for `sigma = +-1`.
To first order in `e` (Kepler orbit `x = cos M - e(1 + sin^2 M)`, `y = sin M + e sin M cos M`,
`e` along the x-axis; checked, program section 5), the average over `M` is

    <E'> = i mu3 n (a/R)^3 [ (3/4) E + (15/4) e^(2 i theta) conj(E) ] + O(e^2),     (4.1)

after rotating to a general direction of `E`. It is **linear in `E`**, so `E = 0` is a
fixed point of the averaged quadrupole flow. The map `E -> (3/4)E + (15/4) e^(2 i theta) conj(E)`
has determinant `(3/4)^2 - (15/4)^2 < 0`, so it is invertible. The rate is integrable:
`int_t^inf R^-3 ds = (2/3)(2K)^(-1/2) R^(-3/2)`. So by Gronwall the linear flow can
amplify a vector by a factor `1 + O(R^(-3/2))` and no more (sorry A for the full closure).

**4.2 The octupole.** The constant term of (3.2) is `-(15i/16) w`. So in the plane

    <E'>_oct = - i sigma (15/16) d mu3 n (a/R)^4 e^(i theta).                   (4.2)

This is **not zero** at `e = 0` when `d != 0`. It is a constant vector forcing,
perpendicular to the outer direction. In space (checked, program section 6), with `iota`
the angle between `Yhat` and the inner angular momentum `hhat`, and `d` as above:

    <E'>_oct = - (15/16) d mu3 n (a/R)^4 (1 - 5 cos^2 iota) (hhat x Yhat).        (4.3)

This is `(15/16) d (1 - 5 y3^2) (y2, -y1, 0)` in a frame where the inner orbit runs
counter-clockwise; replacing `hhat` by `sigma e3` removes `sigma`. In the plane
`cos iota = 0`, and (4.3) is (4.2). It vanishes at `cos^2 iota = 1/5` (checked), a special
direction where the leading order below is lost and the next one takes over.

**4.3 Other degrees at e = 0** (checked, program section 3). Degree 3: zero. Degree 4: not zero,
size `R^-6`. A general argument: a degree-`j` force has harmonics of parity `j`; the bracket of
(1.1) adds one degree from `v` and one from `q`; the constant term needs `j` even. So every
odd degree has no secular source at `e = 0`.

## 5. The result

**Claim (conditional on sorries A and B).** Let the inner orbit tend to a circle: `E_inf = 0`,
semi-major axis `a_inf`. Let `d = (m2 - m1)/m != 0` and in space `cos^2 iota_inf != 1/5`.
Then as `R -> inf`:

    E(R) = i sigma (3 sqrt 2/16) d mu3 sqrt(kappa/K) (a_inf/R)^(5/2) e^(i theta_inf) (1 + O(R^(-1/2)))      (planar)
    E(R) = (3 sqrt 2/16) d mu3 sqrt(kappa/K) (1 - 5 cos^2 iota_inf) (a_inf/R)^(5/2) (hhat x Yhat)_inf (1 + O(R^(-1/2)))   (space)

**Modulus, planar, with K = G(m + m3):**

    e(R)^2 = C^2 (a_inf/R)^5,   C^2 = (9/128) (m1 - m2)^2 m3^2 / ( m^3 (m + m3) ).    (5.1)

The coefficient is `C = (3 sqrt 2/16) |m1 - m2| m3 / (m sqrt(m (m + m3)))`. It is an
algebraic function of the masses, rational after squaring. In space multiply `C^2` by
`(1 - 5 cos^2 iota)^2`. The program checks (5.1)'s arithmetic on samples:
masses `(1,2,3)` give `C^2 = 1/256`; `(2,2,5)` give 0.

**Derivation of the constant.** The rate is (4.2) with `R = R(t)`. The tail integral over `t`,
with `R'^2 = 2K/R`, is

    int_t^inf R(s)^-4 ds = int_R^inf R'^-4 dR'/sqrt(2K/R') = (2/5)(2K)^(-1/2) R^(-5/2) = sqrt 2/(5 sqrt K) R^(-5/2).

Also by `u = t^(1/3)`: `(3/5) c0^(-3/2) R^(-5/2)` with `c0^3 = 9K/2`. The program checks that
the squares agree. Then `E(R) = E_inf - int_R^inf <E'> dt` and `(15/16)(sqrt 2/5) = 3 sqrt 2/16`.

**Sizes and orders.**

| Term | Size in `E(R)` | Status |
| --- | --- | --- |
| Octupole secular tail (5.1) | `R^(-5/2)` | main term, shown above, up to sorry A, B |
| Quadrupole oscillation (3.3) | `R^-3`, between `3/2` (not sharp) and `3` `mu3 (a/R)^3` | planar, amplitude bounds exact, sorry A for the varying `R` |
| Octupole oscillation | `<= (111/64) |d| mu3 (a/R)^4` | amplitude checked |
| Degree-4 secular source | tail `R^(-9/2)` | rate shown nonzero; order by hand |
| Second-order quadrupole | tail `R^(-9/2)` | by hand, sorry A |
| `theta(t) - theta_inf` | relative `R^(-1/2)` | parabola: `pi - f = sqrt(2p/R)`; sorry B |
| `a(t) - a_inf` | relative `R^(-3/2)` crude | sorry A |

The osculating `e` therefore has the leading size `C (a/R)^(5/2)`, and the quadrupole
oscillation (order `R^-3`) is `R^(-1/2)` smaller. So `e(R) ~ C (a/R)^(5/2)` is sharp from
above and below, and **"best" `R^(-5/2)` is the actual order** when `d != 0`. It can not be
improved, and not worsened, in the circular limit.

## 6. Consequences for the nodes

**Note 41 and `r1`: the allowance `R^(-3/2)`.** The bound `|e - e_inf| <= c R^(-3/2)` comes
from `|E'| <~ R^-3` (crudely `H/R^2` in the note's variables) and is sharp only when
`E_inf != 0`: by (4.1) then `E(R) - E_inf = -i mu3 n a^3 (2/3)(2K)^(-1/2) R^(-3/2) [ (3/4) E_inf + (15/4) e^(2 i theta) conj(E_inf) ]`,
nonzero for `E_inf != 0`, to first order. In the circular limit the true order is
`R^(-5/2)` (section 5), a gain of exactly one power `R^-1`.

**Note 182: the threshold `R^(-1/2-delta)`.** In the circular limit with `d != 0`,
`e(R) ~ C R^(-5/2)`, and `5/2 > 1/2 + delta` for every `delta < 2`. So the hypothesis
`e >= R^(-1/2-delta)` fails at all late crossings that have a circular limit. For the
spatial form, `|Proj e|` is the same vector in the instantaneous plane, and the same
holds. This means note 182 gives no information at circular-limit departures; it does
not say anything is false there. At equal masses `e` is smaller still, section 6.1.

**Codimension.** `E_inf` lies in the inner plane: two real numbers (also in space, since
`E_inf` is perpendicular to `h_inf`). The circular limit is `E_inf = 0`: two equations.
This is codimension two among departures, **if** the map from departures to `E_inf` is a
submersion near zero. That is not proved here (the lemma only says the limit of the vector is a free
datum of the asymptotics; the map from the three-body departure set is not studied). If one counts `e_inf = |E_inf| >= 0` as one real
number, the circular limit is its boundary, and the "codimension one" in the task is a
count of one modulus, not of the vector. The vector count is the right one.

**Spatial case, not covered by the sorries.** In space the quadrupole secular torque at `e = 0`
is not zero (it rotates `hhat` at rate `~ mu3 n (a/R)^3 (hhat.Yhat)`), so `iota` and the plane
move by `O(R^(-3/2))` over the tail, and `E` must be carried with the plane. This changes the
spatial formula only by a relative `O(R^(-3/2))`, but that is argued here and not shown, and
sorry A does not list it. The spatial quadrupole oscillation amplitude was not computed (only
the planar (3.3)); the spatial claim `e ~ C (1 - 5 cos^2 iota) ...` is therefore conditional
on that too. The sign `sigma = -1` of (4.1) is not checked by the program.

Also `e(R) != 0` at every finite `R` in the circular limit when `d != 0`. The binary is never
exactly circular at a crossing. This kills any argument that needs `e = 0` exactly at `R`.

### 6.1 Equal masses

At `m1 = m2`: `d = 0`, every even-degree term vanishes (section 2), and every odd degree has
no secular source at `e = 0` (section 4.3). So **no secular source at `e = 0` exists at any
degree** in the tidal series. There is also an exact symmetry: for `m1 = m2` the force is
odd in `q`, so `q -> -q` maps solutions to solutions, and sends `E -> -E`; the averaged
rate is odd in `E`, so zero at `E = 0`. Then the mean of `E` stays 0, the osculating `e` is the
oscillation (3.3), and

    (3/2) mu3 (a/R)^3 (1 + O(R^(-3/2)))  <=  e(R)  <=  3 mu3 (a/R)^3 (1 + O(R^(-3/2))).

The lower constant 3/2 is not sharp (float minimum about 1.886, see section 3). This is
`O(R^-3)`, and not smaller, planar only. That the mean stays 0 to all orders in the adiabatic
expansion is **sorry C**: the formal symmetry argument is shown above, but control of the
remainder (`Omega/n ~ R^(-3/2)`) beyond every finite order is not.

The task wording "(m1 - m2)/m, vanishing at equal masses" is right: the whole octupole
source is that factor.

## 7. What is shown and what is not

Shown by exact program (rational and Gaussian-rational arithmetic, no floats): sections
2, 3, 4.1 (to first order in `e`), 4.2, 4.3 for degrees up to 4, the spatial factor,
the tail constant, the coefficient arithmetic.

Shown by hand in this file: the derivation of (1.1)-based averaging identities, the tail
integrals, the sizes of the table, the symmetry argument, the parity argument.

**Three sorries** (`--sorries` lists them):

- **A, averaging remainder.** Along the exact orbit, with `R, theta, a` slowly varying and
  the orbit near circular: `E(R) = (main term) + (3.3) + O(R^-4)`. Needs the integration by
  parts of the oscillating terms with variable frequency, the second-order quadrupole bound,
  and the Gronwall closure for the feedback (4.1). All of these are routine in kind and
  not written out.
- **B, the outer orbit.** `theta(t) = theta_inf + O(R^(-1/2))`, `R(t)` as given, and the
  inner back-reaction on `Y` only changes the main term by relative `O(R^(-1/2))`.
- **C, equal masses beyond finite order.** As in 6.1.

Status: **proved-conditional** (planar main result; spatial form and the equal-mass sharpness are weaker, see sections 3 and 6). The algebra (the three coefficients `-i/2`, `-9i/4`, `3i/4`,
the octupole `-15i/16`, the factor `1 - 5 cos^2 iota`, and `d`) is machine-checked. The
order `R^(-5/2)` and the coefficient rest on sorries A and B. Nothing here is a statement
about a specific orbit; every statement is for the limit `R -> inf`.

## 8. Float evidence (not proof)

A direct integration of the planar three-body problem (DOP853, `rtol 1e-12`), `G = 1`,
`(m1, m2, m3) = (1, 2, 3)`, `a = 1`, circular inner start, prograde, third body on a parabola
about the pair centre, start `R = 40`. Orbit-averaged `E` over one inner period at `R = 60,
100, 150, 250, 350`. The increments of the averaged `E` between those radii were compared
with the sum of the rate `(15/16) d mu3 n a^4 R^-4 (sin theta, -cos theta)` along the
**simulated** `Y(t)`:

| `R` interval | predicted `(Ex, Ey)` | measured `(Ex, Ey)` |
| --- | --- | --- |
| 60 to 100 | `(1.395e-6, -9.93e-7)` | `(1.315e-6, -8.73e-7)` |
| 100 to 150 | `(3.68e-7, -1.87e-7)` | `(3.59e-7, -1.95e-7)` |
| 150 to 250 | `(1.56e-7, -5.97e-8)` | `(1.62e-7, -7.24e-8)` |
| 250 to 350 | `(3.5e-8, -1.0e-8)` | `(4.0e-8, -1.2e-8)` |

Agreement to about ten percent, in sign and size, so a wrong sign or factor of `15/16` is
excluded. The remaining gap is of the size of the neglected terms at `a/R = 1/40`. With
`(1.5, 1.5, 3)` the measured increments are `~1e-8`, a hundred times smaller than for
unequal masses, consistent with zero source. The averaged `E` also shows a constant offset
`~3e-5` at the start: the oscillation (3.3) averaged by the initial phase. This is a float
run. The script was a scratch file and is not kept in the repo. An abridged sketch follows
(needs numpy and scipy); the last lines are described, not written out.

```python
import numpy as np; from scipy.integrate import solve_ivp
G=1.0; m1,m2,m3=1.0,2.0,3.0; m=m1+m2; K=G*(m+m3); n=np.sqrt(G*m)
def acc(x):
    r12=x[1]-x[0]; r13=x[2]-x[0]; r23=x[2]-x[1]; N=np.linalg.norm
    return np.array([G*m2*r12/N(r12)**3+G*m3*r13/N(r13)**3,
                    -G*m1*r12/N(r12)**3+G*m3*r23/N(r23)**3,
                    -G*m1*r13/N(r13)**3-G*m2*r23/N(r23)**3])
f=lambda t,s: np.concatenate([s[6:],acc(s[:6].reshape(3,2)).ravel()])
R0=40.; th=.7; p=.4*R0; fa=np.arccos(p/R0-1)          # parabola about pair centre
er=np.array([np.cos(th),np.sin(th)]); et=np.array([-er[1],er[0]])
Y=R0*er; V=np.sqrt(K/p)*(np.sin(fa)*er+(1+np.cos(fa))*et)
q=np.array([1.,0]); vq=np.array([0,n])
x=np.array([m2/m*q,-m1/m*q,Y]); v=np.array([m2/m*vq,-m1/m*vq,V])
M=m+m3; x-= (m1*x[0]+m2*x[1]+m3*x[2])/M; v-= (m1*v[0]+m2*v[1]+m3*v[2])/M
# integrate to R = 400, sample every 0.05, form E = (vq_y h/kappa - q_x/r, -vq_x h/kappa - q_y/r),
# average over windows of 2 pi/n, compare increments with the rate above along the simulated Y(t).
```

## 9. Smaller statements that remain

1. **A.** Averaging with variable `R, theta, a` along the exact orbit, with remainder
   `O(R^-4)` for `E_osc` and the second-order terms (section 7).
2. **B.** The outer orbit: direction and radius corrections, relative `O(R^(-1/2))`.
3. **C.** Equal masses: mean zero beyond every finite order.
4. **D (not attempted).** The map from three-body departures to `E_inf` is a submersion
   at `0`, which decides the codimension in the true departure set (section 6).
