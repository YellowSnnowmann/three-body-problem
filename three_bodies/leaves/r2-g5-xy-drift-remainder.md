# r2-g5-xy-drift-remainder

Leaf of round 2 on G5 (serves G5-p4-terms). Companion program:
[r2-g5-xy-drift-remainder.chem.py](r2-g5-xy-drift-remainder.chem.py).

## Verdict

**proved-conditional.** The claim is true as stated. Everything exact is proved: the full
tilted force, the exact rate of the eccentricity vector, the exact assembly, the frame rate.
What is left is three named size bounds (S1 to S3) that rest on the band hypotheses B1 to B5.
Those hypotheses are quoted from note 183, not proved here. The hand proofs of S1 and S2 are
in section 6, but they are not in the program, so they are named `sorry`.

Two findings change the picture of the statement:

* The tilt correction is **O(c^2)**, not O(c). There is no term linear in c in the in-plane
  field. The part linear in c lies along m and never reaches dX, dY1.
* The O(p^5) is **sharp**, and its source is not in the list (a) to (e). It is the second
  term of c = sigma p + p^2 v in the frame rate Omega. All of (a), (c), (d), (e) are O(p^6)
  or smaller. So (F,G) is complete at order p^4, and E has an explicit leading part at p^5
  (section 5), which the circuit mean does not see at p^4.

## Joins made by reading (no program checks them)

* J1. Standard formulas, **from memory, not looked up**: the ring potential
  Phi = nu a^2 (3 (k.N)^2 - 1)/(4 R^3); the relative acceleration -K grad Phi; the rate
  de/dt = (a x h + v x (r x a))/K; the torque ds/dt = -k x dU/dk; the Legendre expansion of
  a point-mass potential with Bonnet's recurrence; the Cauchy estimate for harmonic
  functions, |grad w| <= (3/r) sup |w| on a ball of radius r in R^3.
* J2. Band hypotheses B1 to B5 (section 1), taken from note 183 sections 1, 2.
* J3. S1: the size of the rest acceleration (section 6).
* J4. S2: the torque remainder (section 6).
* J5. S3: the normal form remainder acceleration (section 6).
* J6. Conservation L = s + rho h and the formula ds/dchi (the leading ring torque), as in
  h23 section 3, used here as inputs.

## Sources, read or quoted

* [h23 outer eccentricity drift](h23-outer-eccentricity-drift.md) sections 2, 3, 5: **read**.
  Its program checks the algebra of F, G.
* [Note 183](../notes/183-b-polar-torque.md) sections 1, 2, 3: **read**. Note 100: **not
  re-read**; nothing here rests on it. Note 95: not re-read.
* [r2-g5-multipole-parity-table](r2-g5-multipole-parity-table.md): **read** (sections 1 to 3).
  Used only for a remark; the proof here does not need it.
* `r2-g5-scale-factors-frozen` does not exist in this worktree. Its "hypotheses" are
  replaced by B1 to B5 below, which I wrote from note 183 section 2.
* No outside paper or book was read. Textbook facts in J1 are from memory.
* Sympy (1.14) was used in a scratch run to double check the force, the cross product and
  the vector identity of section 3. That is a computer check outside the repo, not a proof.

## 1. Setting and hypotheses

Units, notation and the frame (f, g, m) are those of note 183 sections 1, 2. N = x f + y g is
the unit vector to the third body, (x, y) = (cos theta, sin theta), k = s/|s| the ring axis,
m = h/H, c = k.m, l = sqrt(1 - c^2), so k = l f + c m. e is the osculating eccentricity vector
of the outer relative orbit, with parameter K, and A = X f + Y1 g is its expression in the frame.
Q = H^2/K, W = 1 + X x + Y1 y. Omega := g.df/dchi, dchi/dt = H/R^2.

The words "circle" in h23 mean the unit circle of directions (x^2 + y^2 = 1). That is exact:
N is a unit vector. It is not an approximation to a circular outer orbit.

Band (all constants depend only on the compact band, as in note 183):

* B1. 0 < p <= p0 and |A| <= alpha0 < 1. So 1 - alpha0 <= W <= 2.
* B2. c = sigma p + p^2 v + O(p^3) with v bounded (note 183 section 2). So |c| <= C p.
* B3. p^2 Q = 1 + O(p^2). So R = Q/W lies between C^-1 p^-2 and C p^-2, and H^2 = K Q.
* B4. a = I^2 = 1 + O(p^2), |b| <= C p^2, |s| = I sqrt(1 - |b|^2) = 1 + O(p^2).
* B5. In the normal form coordinates of note 183 (1), the outer relative acceleration is
  `-K N/R^2 + a_Phi + a_nf`. Here a_Phi = -K grad Phibar, where Phibar is the mean over
  the inner mean anomaly of the potential of the two inner point masses (per unit pair mass),
  with its monopole removed; |a_nf| <= C p^12 (S3). And ds/dchi = tau_ring + tau_rest with
  tau_ring = -(3 gamma a^2/(2 H Q)) W (k.N) k x N and |tau_rest| <= C p^5 (S2). And
  rho dh = -ds (L = s + rho h is exact).

Sign conventions of Phi are those of h23: Phi is the gravitational potential per unit
pair mass, and the acceleration is -K grad Phi. (Check: it is the equator-heavy ring. The
average of P2 over a ring of axis k is P2(0) P2(k.N) = -P2(k.N)/2, so
-c2 a^2 <P2>/R^3 = +nu a^2 (3 (k.N)^2 - 1)/(4 R^3).)

## 2. The exact quadrupole force at tilt c (program: theorem 1, 2, 3)

Let q, r, z be coordinates along f, g, m, and rho = |(q, r, z)|. Since k.Y = l q + c z,

    3 (k.Y)^2 - rho^2 = (3 l^2 - 1) q^2 - r^2 + (3 c^2 - 1) z^2 + 6 l c q z.

Put phi = that over rho^5, which is homogeneous of degree -3. Then a_ring = (K nu a^2/(4 R^4)) T,
with T = -grad phi at the point (x, y, 0) of the unit sphere. The program differentiates by rules
on monomials q^a r^b z^d rho^-n and gets, with l^2 = 1 - c^2:

    T1_c = x (15 l^2 x^2 - 6 l^2 - 3)  = T1 + c^2 (6 x - 15 x^3),
    T2_c = y (15 l^2 x^2 - 3)          = T2 - 15 c^2 x^2 y,
    T3_c = -6 c l x.

(Sympy gave the same.) Meaning:

* The in-plane field depends on k only through l^2, because the potential is even in k and at
  z = 0 the term 6 l c q z has no q or r derivative. So the in-plane tilt correction is
  c^2 times a fixed polynomial: relative O(c^2) = O(p^2). Not O(c).
* The linear-in-c force is T3_c along m. By section 3 it does not enter dX or dY1.
* x T2_c - y T1_c = 6 l^2 x y = 6 (1 - c^2) x y.

The h23 phrase "tilt gives an in-plane field of relative O(c) in the m direction" is right
for the m direction, and the full vector is exact above.

## 3. The exact rate of A (program: theorem 4, 5)

Exact facts about osculating elements with parameter K (none is an approximation):

* e = (v x h)/K - N, so e.h = 0 and e = X f + Y1 g. Also e.r = H^2/K - R gives
  R = Q/(1 + e.N) = Q/W exactly.
* h x (v x h) = H^2 v gives v = (K/H) m x (e + N) = (K/H)(-(Y1 + y), X + x, 0).
* de/dt = (a x h + v x (r x a))/K, with a the full perturbing acceleration, as in J1.

Take a = (a_q, a_r, a_z) in (f, g, m). With hat vectors in units H, R, K/H:

    a x m                 = (a_r, -a_q, 0)
    vhat x (rhat x a)     = ((x a_r - y a_q)(X + x), (x a_r - y a_q)(Y1 + y), a_z (x Y1 - y X)).

(The program proves these by polynomial cross products, with a_z a free symbol.) So:

**The f and g components of de/dt depend on (a_q, a_r) only.** a_z enters only the m
component, and that component is -e.dm/dt, a consistency identity (e.m = 0), not part of dX
or dY1.

Frame. dX/dt = de/dt.f + e.df/dt, and e.df/dt = Y1 g.df/dt since e.m = 0 and f.df = 0.
Likewise dY1/dt = de/dt.g - X g.df/dt. With Omega = g.df/dchi these are the h23 terms
+Omega Y1 and -Omega X, exactly. Next, N x dN/dt . m = H/R^2 exactly (h = R^2 N x dN/dt), and
N x dN/dt . m = dtheta/dt + g.df/dt. So

    dtheta/dchi = 1 - Omega                                                    (exact).

Assembly. Put a = a_ring + a_rest, a_ring = (K nu a^2/(4 R^4)) (T1_c, T2_c, T3_c). With
R = Q/W, H^2 = K Q the program checks the scalar factors:

    (R^2/H)(1/K) H (K nu a^2/(4 R^4))          = nu a^2 W^2 /(4 Q^2),
    (R^2/H)(1/K)(K R/H)(K nu a^2/(4 R^4))      = nu a^2 W   /(4 Q^2).

Hence, **exactly**, with S := a^2 (p^2 Q)^-2 / (1 - Omega) and

    4 F_c = W^2 T2_c + 6 (1 - c^2) W x y (X + x),
    4 G_c = -W^2 T1_c + 6 (1 - c^2) W x y (Y1 + y),

    dX/dtheta  = nu p^4 S F_c + Omega Y1/(1 - Omega) + L_1[a_rest],
    dY1/dtheta = nu p^4 S G_c - Omega X/(1 - Omega) + L_2[a_rest],

where L[a_rest] is the same linear map applied to (a_rest,q, a_rest,r):

    L[a] = (R^2/(K (1 - Omega))) (a_r, -a_q)
         + (R^3/(H^2 (1 - Omega))) (x a_r - y a_q) (X + x, Y1 + y).

Nothing neglected so far except what is inside a_rest and Omega. In particular the outer
orbit is not assumed circular and the Kepler part is exact (item (e) below).

## 4. The tilt, and the size of S - 1 (theorem 6, 7)

The program proves

    4 (F_c - F_0) = -c^2 (15 W^2 x^2 y + 6 W x y (X + x)),
    4 (G_c - G_0) = -c^2 (W^2 (6 x - 15 x^3) + 6 W x y (Y1 + y)),

and that F_0 plus the frame term O0 Y1 is the note's F (same for G), with O0 = -3 W x^2/4.
On the band |W| <= 2, |x|, |y| <= 1, |X|, |Y1| <= 1: |F_c - F_0| <= 21 c^2 and
|G_c - G_0| <= 15 c^2 (hand count: 15 W^2 + 6 W (|X| + 1) <= 84; 9 W^2 + 6 W (|Y1| + 1) <= 60;
and 4 in the denominator). By B2, c^2 <= C p^2, so the tilt costs nu p^4 O(p^2) = O(p^6).

S - 1: a^2 = 1 + O(p^2) (B4), (p^2 Q)^-2 = 1 + O(p^2) (B3), 1/(1 - Omega) = 1 + O(p^4)
(section 5). So S - 1 = O(p^2) and nu p^4 (S - 1) F_c = O(p^6). This also handles item (d): the
variation of Q and H in a circuit. The formula is pointwise in the instantaneous Q, so the
variation only changes S by a relative O(p^2) bound; no circuit constant is needed here.

## 5. The frame rate (theorem 8)

Omega = g.df/dchi, with f = (k - c m)/l and g perp to k and to m:

    Omega = (g.dk/dchi - c g.dm/dchi)/l,   g.dk = g.ds/|s|.

In (f, g, m): k = (l, 0, c), N = (x, y, 0), so k x N = (-c y, c x, l y) and k.N = l x. The program
checks (k.N)(k x N)_g = c l x^2. Then from tau_ring (B5):

    g.ds/dchi = -(3 gamma a^2/(2 H Q)) W c l x^2 + g.tau_rest.

Also 1/(HQ) = K/H^3 and H = sqrt(K Q) = sqrt(K) p^-1 (1 + O(p^2)) by B3, so 3 gamma/(2 H Q) = 2 a0 p^3 (1 + O(p^2)),
a0 = 3 gamma/(4 sqrt K) (program: 3 gamma/(2 s) = 2 a0 with H = s/p, K = s^2).

The term c g.dm: rho dm = -(ds)_perp/H, so |g.dm/dchi| <= |ds/dchi|/(rho H) <= C p^3 p = C p^4,
using only |ds/dchi| <= C p^3 (B5) and 1/H <= C p. Then |c g.dm| <= C p^5. (The finer count in
note 183, dm = O(p^5) and so this term is O(p^6), needs the c factor of the perpendicular
part; it is not needed.)

Therefore, dividing by l = 1 + O(p^2) and |s| = 1 + O(p^2),

    Omega = -2 a0 p^3 c W x^2 (1 + O(p^2)) + O(p^5)  (from tau_rest and c g.dm).

Insert c = sigma p + p^2 v + O(p^3). With 2 a0 sigma = 3 nu/4 (program, exact in gamma, nu, K):

    Omega = nu p^4 O0 - 2 a0 v p^5 W x^2 + (other terms, each O(p^5) by the crude bounds).

Honest count: the term -2 a0 v p^5 W x^2 is of order p^5, and tau_rest and c g.dm are also
allowed to be O(p^5) by the crude hypotheses. So the clean statement is
**Omega = nu p^4 O0 + O(p^5)**, with the p^5 part bounded but not identified, apart from the
visible v term. This is exactly the claim "Omega = nu p^4 O0 + O(p^5) gives the frame terms
exactly": Omega/(1 - Omega) = Omega + O(p^8) = nu p^4 O0 + O(p^5).
The frame terms in F, G are +O0 Y1, -O0 X with O0 = -3 W x^2/4, including the factor W
that comes from 1/R = W/Q and is exact.

## 6. The rest acceleration and the torque (S1, S2, S3)

Needed: |a_rest| <= C p^9, because |L[a]| <= C R^2 |a| <= C p^-4 |a| (R^3/H^2 = R^2 R/(K Q) =
R^2/(K W) is bounded by B1). Then L[a_rest] = O(p^5). In fact the sizes below give O(p^6).

a_rest = a_nf + (a_Phi - a_ring). The m component of a_rest is irrelevant (section 3).

**(a) and (c): S1.** The pair potential is -alpha/|Y - beta q| - beta/|Y + alpha q|, which has
the Legendre expansion -sum c_n |q|^n P_n(qhat.N)/R^(n+1), with c_n = alpha beta^n + beta (-alpha)^n.
The program checks c_1 = 0, c_2 = nu, c_3 = nu (beta - alpha), c_4 = nu (1 - 3 nu).
Average over the inner mean anomaly.

* Quadrupole. For the ellipse of semi-major axis a, with b = e bhat and weight (1 - e cos E) dE/2pi,
  the program computes exactly: <q q^T> = a^2 [ (1/2 + 2 e^2) bhat bhat^T + (1/2 - e^2/2) fhat fhat^T ].
  So the traceless quadrupole is the ring value plus a tensor
  Delta M = a^2 (2 b b^T - (k x b)(k x b)^T/2), which is **quadratic** in b (no linear term).
  The potential change is -(nu/(4 R^3)) (3 N.DM.N - tr DM), and its gradient is at most
  C |DM|/R^4 <= C p^4 /R^4. In acceleration: K C p^4 p^8 = O(p^12).
* Tail n >= 3. The function w = Phibar - (monopole) - (n = 2 term) is a mean of harmonic
  functions on |Y| > |zeta| (zeta = the point mass position, |zeta| <= 3). For R >= 4 |zeta|
  and |Y| >= R/2, summing the geometric bound gives |w| <= 2 m |zeta|^3/|Y|^4 <= 32 m |zeta|^3/R^4.
  Cauchy's estimate on the ball of radius R/2 about the point gives |grad w| <= (6/R) * 32 m |zeta|^3/R^4
  = 192 m |zeta|^3/R^5. So |a_tail| <= C K p^10. This uses no smallness of b. (With b, the
  parity table gives p^12 for n = 3; not needed.)

Both are at most C p^9, in fact C p^10. **Hand join: S1** (the arithmetic of the Cauchy estimate and the
termwise summation are written above; they are not in the program).

**(e): a_nf.** In the coordinates of note 183 (1) the Hamilton equations of E have outer
variables scaled as p^2 Y, V/p with bracket factor p/rho. A term p^12 D contributes
dVhat/dt = O(p^13) (Vhat = V/p, bracket factor p/rho). Then V = p Vhat, so the acceleration is O(p^14).
The bound C p^12 used below is weaker and still true. (An earlier draft wrote V = Vhat/p, which is the wrong way round; the conclusion did not change.) The remainder O(p^n)
with n >= 14 is smaller. This uses "any finite number of derivatives" of note 183 section 1.
**Hand join: S3**, read from note 183, not rederived.

The "non-Keplerian, noncircular" part of the outer motion needs no separate term. The Kepler
part is exact: R = Q/W, v = (K/H) m x (e + N) are identities for osculating elements, and
x, y are direction cosines, so T1, T2 are evaluated exactly, not on a circular orbit.

**Torque S2.** tau_rest is the torque of the n >= 3 terms and of the DM part. The torque on the
pair is a rotational derivative of the same harmonic terms; the same Cauchy estimate gives
at most C/R^4 per unit time for n >= 3, and C p^4/R^3 for DM. Per dchi we multiply by R^2/H:
n >= 3: C/(R^2 H) = O(p^5); DM: C p^4/(R H) = O(p^7). So |tau_rest| <= C p^5. **Hand join: S2.**

## 7. The theorem and its proof

**Theorem (conditional on B1 to B5, S1 to S3).** On the band, with (F, G) as in note 183 section 3,

    d(X, Y1)/dtheta = nu p^4 (F, G) + E,    |E| <= C p^5,

with C depending only on the band. More precisely E is the sum of

    E_S    = nu p^4 (S - 1) (F_c, G_c)                         O(p^6)   (section 4)
    E_c    = nu p^4 (F_c - F_0, G_c - G_0)                     O(p^6)   (section 4, c^2)
    E_Om   = (Omega/(1 - Omega) - nu p^4 O0) (Y1, -X)          O(p^5)   (section 5)
    E_rest = L[a_rest]                                         O(p^6)   (section 6)

and the only p^5 source with an explicit form is -2 a0 v p^5 W x^2 (Y1, -X), from the second term of c.

Proof: add the exact formula of section 3 and the bounds of sections 4 to 6. QED, given B1 to B5, S1 to S3.

**Conclusion asked for.** Nothing besides (F, G) with the p^4 coefficient nu enters
d(X, Y1)/dtheta at order p^4. The octupole and hexadecapole are O(p^6) in E (a relative p^2 and
p^4 to the quadrupole force 1/R^4), the inner b is O(p^12) in force, the tilt gives O(c^2),
and the Kepler part is exact.

## 8. What this does and does not give the next lemma

* It does give: (F, G) is the complete p^4 vector field, with remainder O(p^5) uniform on the band.
  Hence the primitive of F, G enters the p^4 circuit mean with an error p^3 * p^5 = p^8 in dC/dtheta
  (h23 J5), as that leaf needs.
* The O(p^5) is **not** O(p^6). The visible p^5 term is -2 a0 v p^5 W x^2 (Y1, -X), from v in c.
  If the next lemma wants error p^6 in (X, Y1), it must keep this term, and bound tau_rest to
  p^6 (the octupole part is p^7 by the parity table, which is in the r2 leaf, but is not shown here).
* The p^4 variations of the scale factors (J5 of h23, the content of the sorry there) are not shown here.
  This leaf shows only the vector field of (X, Y1). Scale factors of C are a different statement.

## 9. Smaller statements this reduces to

1. S1. The Cauchy estimate and tail sum of section 6, as a written inequality chain with constants.
2. S2. |tau_rest| <= C p^5 (and the refinement to p^7 via parity and DM).
3. S3. Normal form of note 183 (1) gives |a_nf| <= C p^12 in physical units. This is read, not proved.
4. B1 to B5, in particular B5's form of the acceleration. Taken from note 183.

## 10. Check list of what the program proves

* Tilted force at z = 0 (3 components) and the c^2 form of the in-plane part.
* x T2_c - y T1_c = 6 (1 - c^2) x y.
* The f, g components of the vector expression in de/dt depend on (a_q, a_r) only.
* Scalar prefactors nu a^2 W^2/(4 Q^2) and nu a^2 W/(4 Q^2).
* 4 (F_c - F_0), 4 (G_c - G_0), and F_0 plus the frame term is the note's F.
* (k.N)(k x N)_g = c l x^2, 2 a0 sigma = 3 nu/4, the p^5 split of the frame term, the torque constant.
* Exact ellipse moments, with no linear term in e.
* c_1 = 0, c_2 = nu, c_3, c_4 = nu (1 - 3 nu).

Three `sorry` remain (S1, S2, S3). Run `uv run chemlean --sorries` on the program.
