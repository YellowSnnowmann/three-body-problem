# r2-g6c-h63-long-period-twist: the long period and its twist

Leaf of H63 ([note 185](../notes/185-b-shrinking-band.md) section 4, first half).
Kind: computation. Round 2. Status: **proved-conditional**. The statement is
true as written. Every step is shown except three inputs, I1 to I3, which
this leaf takes from note 185 and does not prove.

## Joins made by reading, and sources

* **Note 185 sections 2 to 4: read.** Used for (1), (3), (4), the frame rate,
  and the replacement of q0 by q_f. Nothing here rechecks its section 2
  or 3 estimates.
* **Note 184 section 3: read** (only via note 185). Used for the smoothness of
  the implicit zero z_*(t).
* **Kepler mean of 1/(1+e cos psi): textbook, quoted, not looked up here.**
  The step that reduces 1/W^2 to 1/W is checked by a rational identity
  (theorem 1 and 2 in the chem file). The mean of 1/W itself is the
  tangent half-angle integral; I redo it below by hand.
* **Chemlean `b_shrinking_band.chem.py`: read, not rerun.** The new chem
  file repeats its circle identity and adds more.
* **No paper is used.** No claim rests on a quoted source.

Inputs taken from note 185 and **not proved here** (named sorries in the chem file):

* **I1.** At fixed psi, the integrand of p^3 omega in psi is
  `q_f^(3/2) / (2 pi I^3 sqrt(K) W_f^2) * (1 + eps)` with `eps` smooth and
  `|d^k eps| <= C p^4` for all k <= 8, in derivatives of (j, z), uniformly
  in psi and in d. Here W_f = 1 + e_f cos psi. This packs note 185 section 3 (3),
  (4), the frame rate, dchi/dtime and the replacement W -> W_f, with the
  `W^3`, `W0/W_f` factors there. Section 3 below says what I1 asks for.
* **I2.** The range of psi over one circuit is `2 pi + delta(j, z)` with
  `|d^k delta| <= C p^4`, and at both ends W_f >= 1 (the section sits near
  periapsis, also in the opposition case with theta = pi).
* **I3.** z_*(t) has t-derivatives bounded through order 8, uniformly in p.
  Used only for the last statement (the limit on z_*(dj)).

## 1. Statement

Setting as in note 185 section 4: 0 < p < p0, |E+1/2| <= eta p^2, band
d <= t <= 6d with d <= d0, j = t/d, F omitted. Let omega(j, z) be the
increment in turns of the inner mean longitude over one section circuit.
Write I = I_inf + p^2 t, D(t) = t (I + I_inf) / (2 I^2 I_inf^2).

**Claim A.** `p^3 omega = (K/I^3) (rho/(2 D))^(3/2) (1 + r)`, where
`|d^k r| <= C p^4` for k <= 8 in (j, z), with C independent of p, d.

**Claim B.** On z = z_*(dj), `p^3 d^(3/2) omega -> K (rho/(2j))^(3/2)` in
C^8 of j in [1, 6] as p, d -> 0. The j-derivative of omega on z_*
satisfies `c1 p^-3 d^(-3/2) <= -d omega/dj <= c2 p^-3 d^(-3/2)`.

Claims A and B follow from I1 to I3 and the steps below. So the statement
reduces to I1 to I3, and they are strictly smaller.

## 2. Reduction to the frozen integral

By I1 and I2, with m(psi) = 1/W_f^2 and the constant
`c0 = q_f^(3/2) / (I^3 sqrt(K))` (a constant on the circuit, since I and q_f
are frozen and t is conserved when F is omitted):

    p^3 omega = c0 * (1/2 pi) * Int_{psi_0}^{psi_0 + 2 pi + delta} m (1 + eps) dpsi.

Write the integral as the full period mean of m, plus
`m(psi_end) delta` (period one, m is 2 pi periodic), plus
`Int m eps dpsi`. All three are treated below.

**The frozen mean.** Put x = cos psi, y = sin psi, e = e_f. Then
`(y/W)' = (x + e)/W^2` and `1/W - e (y/W)' = (1 - e^2)/W^2` (chem theorems 1, 2).
The derivative of the periodic function y/W has zero mean, so

    mean(1/W^2) = mean(1/W) / (1 - e^2).

The tangent half-angle substitution u = tan(psi/2) gives
`dpsi = 2 du/(1+u^2)` and `W = ((1+e) + (1-e) u^2)/(1+u^2)`, so
`mean(1/W) = (1/pi) Int du / ((1+e) + (1-e) u^2) = (1-e^2)^(-1/2)`.
So **mean(1/W^2) = (1-e^2)^(-3/2)**.

By (3) of note 185 with F and U dropped in the frozen form (the U part, and e - e0 = O(p^4 W^3), are not shown here; they sit inside I1),
`1 - e_f^2 = 2 q_f D(t)/(rho K)`. Then

    c0 mean(m) = q_f^(3/2)/(I^3 sqrt K) * (rho K/(2 q_f D))^(3/2) = (K/I^3)(rho/(2D))^(3/2).

The q_f powers cancel. Chem theorem 3 checks this after squaring, which is
exact because everything is positive. This is the main term of Claim A.

## 3. The error terms, with eight derivatives

All derivatives are in (j, z) at fixed psi. Put S = (1 - e_f^2)^(-3/2),
which is the scale of the main term. We need `|d^k (error)| <= C p^4 S`.
The relative form is what makes the twist survive differentiation.

**Step 3a. W_f is comparable to d + 1 + cos psi.** With e = e_f, since
t > 0 and d small, 1 - e^2 = 2 q_f D/(rho K) is comparable to d j, and
`e in [1/2, 1)`. Then `W_f = (1-e) + e(1 + x)`, so `W_f >= 1 - e >= (1-e^2)/2`
(chem theorem 7). So W_f >= c d on all of psi.

**Step 3b. Derivatives of e_f are O(d).** e_f^2 = 1 - u with
`u = 2 q_f D(t)/(rho K)`. In j, `D = d j g(j)` with g smooth and its
derivatives bounded. q_f depends on z with bounded derivatives (it is
p^2 H^2/K at entry, smooth in p and C, note 185 section 3). So every
derivative of u of positive order in (j, z) is O(d), because the
j-derivative of `d j g` costs a factor d relative to j-powers, and the
z-derivatives of q_f multiply D = O(d). The same holds for e_f = sqrt(1-u),
since e_f is bounded below by 1/2 and sqrt is smooth there.
Hence every derivative of positive order of W_f = 1 + e_f cos psi
is O(d) = O(W_f).

**Step 3c. Derivatives of 1/W_f are O(1/W_f).** By Faa di Bruno,
`d^k (1/W_f)` is a sum of terms `prod_i d^(a_i) W_f / W_f^(m+1)`, with m
factors of positive order. Each such factor is O(W_f), by 3b and 3a.
So each term is O(W_f^m / W_f^(m+1)) = O(1/W_f). Chem theorems 5 and 6
check the first and second cases. Likewise `d^k (1/W_f^2) = O(1/W_f^2)`
(same argument with W_f^2, or product rule).

**Step 3d. Error from eps.** The integrand has `m eps` with
`|d^k eps| <= C p^4` by I1. The Leibniz rule and 3c give
`|d^k (m eps)| <= C p^4 / W_f^2`. Integrating over psi in [0, 2 pi],
`Int dpsi / W_f^2 = 2 pi S` as in section 2, so this term is O(p^4 S).
The derivative may be taken inside the integral because the domain in psi
is fixed (a derivative of the endpoints is the next step).

**Step 3e. Endpoint term.** `m(psi_end) delta`: here W_f >= 1 at psi_end
(I2), so `m` and its derivatives (3c) are O(1) there. The factor delta has
C^8 norm O(p^4) by I2. If psi_end itself depends on (j, z) (it does,
through the apsidal angle), the chain rule adds only bounded factors,
because psi_end ranges where W_f >= 1 and its derivatives are bounded
(I2). So this is O(p^4) = O(p^4 S) since S >= 1 for e in [0, 1).

**Step 3f. The prefactor c0.** It is not constant in j and z in general,
and is better handled by dividing it out. With the frozen mean, the factor
q_f^(3/2) cancels exactly (section 2), so no z-dependence from q_f is left
in the main term. The factor I^(-3) depends only on j, through
I = I_inf + p^2 d j: its j-derivatives are O(p^2 d). The factor
`(rho/(2D))^(3/2) = (rho/(2 d j g))^(3/2)` has the form `d^(-3/2)` times a smooth
function of j, whose derivatives are bounded.

Putting 3d, 3e, 3f together: the sum of the error terms is O(p^4 S)
with eight derivatives, divided by the main term (K/I^3)(rho/(2D))^(3/2)
= S * (K/I^3 * ...) up to constants: a relative error r with
`|d^k r| <= C p^4`. The multiplicative form is by the quotient rule: the
main term and its derivatives are comparable to itself (it is a
nowhere vanishing smooth function of j times d^(-3/2)). This proves
**Claim A**, given I1 to I3.

(The note says O(p^4) of the frozen integrand and then the same for ω. In
fact several terms are absolute O(p^4), not relative, and so give even
better relative error O(p^4 d^(3/2)). The relative O(p^4) quoted is the
safe common bound. Nothing hangs on the difference.)

## 4. Claim B

Let g(j) = (I + I_inf)/(2 I^2 I_inf^2), so D = d j g and (chem theorem 9)
g = (2 I_inf + p^2 d j)/(2 I^2 I_inf^2). Then

    p^3 d^(3/2) omega = K I^-3 (rho/(2 j g))^(3/2) (1 + r).

Because |E + 1/2| <= eta p^2, I_inf = 1 + O(p^2), and I = I_inf + p^2 d j
= 1 + O(p^2). So I -> 1, g -> 1, uniformly. The j-derivatives of I^-3 and g
are O(p^2 d) (via I = I_inf + p^2 d j), hence tend to 0. So `I^-3 g^(-3/2) -> 1`
in C^8 of j, and the main term tends to K (rho/(2j))^(3/2) in C^8, with
rate O(p^2). Add r = O(p^4) in C^8 (Claim A).

On the graph z = z_*(dj), the main term does not depend on z, so only r
sees the graph. Chain rule on r(j, z_*(dj)): the z-derivatives of r are
O(p^4) and the j-derivatives of z_*(dj) are d^k z_*^(k) = O(d^k) by I3.
So the composition has C^8 norm O(p^4) as well. This proves the limit of
Claim B (the rate is O(p^2) + O(p^4)).

For the twist, take d/dj of log of the main term. It equals
`-3/(2j) + s` with `s = O(p^2 d)` from I^-3 and g^(-3/2) (chem theorem 10:
negative for |s| < 1/100 and j <= 6). Since j <= 6 the first term is at most
-1/4. So `d/dj p^3 d^(3/2) omega` is bounded between two negative multiples
of itself, once the C^1 part of r (O(p^4)) is absorbed. Hence the twist is
nowhere zero in j on the band, and comparable to p^-3 d^(-3/2) in absolute
value, with constants c1 < c2 that depend on K, rho, and the band 1 <= j <= 6.
This proves **Claim B**, given I1 to I3.

## 5. Where this could fail, and what I checked

* **Sign and exponent.** The leading term is exactly
  `K/I^3 (rho/(2D))^(3/2)`. I rederived it. The mean power is -3/2, from
  (1-e^2)^(-3/2) with 1 - e^2 proportional to D, matching (5) of the note.
* **Is the relative error really relative?** It needs eps to have
  O(p^4) derivatives at fixed psi in (j, z), not only O(p^4) in value. Near
  psi = pi the integrand is of size d^-2 on a psi-interval of size sqrt(d),
  and a derivative in j acts as `d d/dt`; the note's treatment is that the
  W-dependence of every correction is through smooth multiplicative factors
  in W0/W_f etc. I have **not** reproved this. It is I1. It is the weakest
  join: if some correction had a pole at W = 0 of order 1/W, the relative
  claim would be off by a factor of 1/d near psi = pi. The note's section 3
  argues against this: corrections to dtime/dpsi come with "a factor xi"
  and e - e0 = O(p^4 W^3). So I1 holds if note 185 section 3 does.
* **The mean of 1/W is exactly the Kepler integral.** Hand rederived in section 2.
* **q_f frozen.** The replacement costs O(p^4 d) in 1 - e^2, relative O(p^4)
  (chem theorem 8). The cost is relative, not absolute, as needed.
* **Frame rotation.** The frame moves at O(p) per unit chi, which adds O(p^4)
  to p^3 omega at most. Absolute O(p^4) is covered by 3e and I1.
* **No claim about F.** Restoring F is the second half of H63 (note 185
  equation (6)). This leaf is silent on it.

## 6. What remains

The three inputs I1 to I3. I1 is the one that needs real work: a statement
and proof in C^8 of the time-change and rate corrections at fixed psi,
uniformly through W = d. A suitable next leaf would take note 185
section 3 (3), (4) and prove I1 as its own lemma with the explicit list of
correction terms (frame rate, dchi/dtime, e - e0, U), each with its
power of W.

`sorries` list: three, I1, I2, I3, all named in the chem file.
`uv run chemlean three_bodies/leaves/r2-g6c-h63-long-period-twist.chem.py`:
13 theorems, none fails; 3 rest on sorry and 8 on stated hypotheses
(the `given` clauses). No float runs are used.
