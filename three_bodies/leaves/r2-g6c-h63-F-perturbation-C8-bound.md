# r2-g6c-h63-F-perturbation-C8-bound

Round 2 leaf serving H63 in [LEAF_B.md](../../LEAF_B.md), kind computation.
It makes precise the second half of [note 185](../notes/185-b-shrinking-band.md)
section 4, equation (6). Program:
[r2-g6c-h63-F-perturbation-C8-bound.chem.py](r2-g6c-h63-F-perturbation-C8-bound.chem.py).

## Sources and joins

- Note 185 sections 2 to 4: **read** (whole sections 2 to 4, not only
  the quoted part). Equations (1), (3), (4), (5) are used as stated.
- Notes 183, 184, 52: **not re-read for this leaf.** Only what note 185
  says of them is used (smooth bounded coefficients, regular slow
  rows, exponentially small F with derivatives on smaller domains).
- Gronwall and the Faa di Bruno variational equations: textbook, shown
  here in short form in section 3. No outside paper is used.

Joins by reading, not checked by any program (also named `sorry` in the
program):

- **P0.** The unperturbed slow entries move by o(1) in one circuit, so
  a box a fixed relative size larger than the band holds the
  unperturbed orbit with room r. (Note 185 section 4 last paragraph.)
- **P1.** The unperturbed slow rows of the theta-time system have C^9
  norm at most M0 on the box, **with no power of 1/eps**. (Note 185
  section 3: regular down to t = 0 with any finite number of
  derivatives in t,z; every term carries a positive power of xi. And
  j = t/d, so d/dj = d * d/dt only helps.)
- **P2.** The unperturbed lambda row has C^9 norm at most
  M1 eps^(-a1) on the box. Section 5 gives a1 = 11 under a stated
  assumption on how each derivative acts on W^-2.
- **P3.** The difference of the two vector fields (with F and without F),
  including the change of the energy root (3), has C^8 norm at most
  C0 eps^(-B2) exp(-b0/p^3) on the box. **B2 is not derived here.**
  Here b0 is the constant left after the Cauchy-estimate loss for the
  eight derivatives (a smaller b0 than that of F itself, still fixed).

## Verdict

**proved-conditional.** The statement is true in the form below, and
every step from P0 to P3 to the conclusion is shown. P0 to P3 are the
inputs from note 185 and are not shown here. No step is a float run.

Findings:

1. The claim has a real hypothesis that the note leaves implicit: **P1.**
   If the slow rows lost even one power of 1/eps in their C^9 norm,
   Gronwall over the fixed time 2 pi would give exp(C eps^-a), which is
   not a power of 1/eps. The scaling of the lift of lambda cannot
   remove a loss in the slow rows. It can only remove the twist in the
   lambda row. This is why the lemma needs P1 and P2 as separate premises.
2. The note says "provided this bound is sufficiently small". Written
   out, this is a condition on a: for d >= exp(-a/p^3) it holds for small
   p exactly when **a < b0 / B** (section 6). So the exponent B is not
   just a bookkeeping number. It fixes how large the width exponent a
   can be. This is what effective D2 needs.
3. The explicit exponent is B = 9 m + B2, with m the scaling power of
   the lift, m >= a1. With a1 = 11 this is B = 99 + B2.
4. "No exponential of the physical period": true. The only Gronwall
   time is the theta time 2 pi. The twist (size eps^-a1 in lambda per
   circuit) is removed by the scaling and appears only as the power
   eps^(-m) in section 4.
5. The C^8 norm is on the maps of (j, z, lambda) with lambda lifted. Both
   maps commute with lambda -> lambda + 1, so the difference is periodic
   and it suffices to take lambda in [0,1].

## 1. The statement made exact

Notation: eps = p d, band d <= t <= 6 d, j = t/d in [1,6], x = (j,z) in
R^n the slow variables, lambda in R the lifted inner longitude in turns,
theta in [0, 2 pi] the independent variable. The unperturbed (F omitted)
system is

    x' = X0(x,theta),        lambda' = L0(x,theta),

with no dependence on lambda (note 185 (1): U does not depend on
lambda). The system with F is

    x' = X0 + Yx(x,lambda,theta),    lambda' = L0 + Yl(x,lambda,theta),

where Y = (Yx, Yl) is the difference of the two fields and is
1-periodic in lambda. Let Phi0 and Phi1 be the time 2 pi maps (from
theta = 0 to theta = 2 pi) of the two systems, on the lifted domain.

**Statement S.** Assume P0 to P3 on a box Q (defined in section 2).
Put delta = exp(-b0/p^3), m a fixed integer with m >= a1, and

    B = 9 m + B2.

There are constants C, c > 0 depending only on n, M0, M1, C0, a1, B2 and
the box size (not on p, d, eps) such that, whenever

    C0 eps^(-B2) delta eps^(-8 m) <= c,

the maps Phi0, Phi1 are defined on the band (in lambda, in [0,1]) and

    || Phi1 - Phi0 ||_{C^8} <= C eps^(-B) delta.

The C^8 norm is the sup over the band of all partial derivatives in
(j,z,lambda) up to order 8, of all components, with lambda not rescaled.

## 2. Scaling of the lift

Put Lambda = eps^m lambda. The system in y = (x, Lambda) is

    x' = X0(x,theta) + Yx(x, eps^-m Lambda, theta)
    Lambda' = eps^m L0(x,theta) + eps^m Yl(x, eps^-m Lambda, theta).

So G0(y,theta) = (X0, eps^m L0) and G1(y,theta) = (Yx, eps^m Yl)(x,
eps^-m Lambda, theta). Estimates, for eps <= 1:

- C^9 norm of G0: slow rows at most M0 by P1. Lambda row: x-derivatives
  of eps^m L0 are at most M1 eps^(m - a1) <= M1 by P2 and m >= a1; there
  is no Lambda dependence. So |D^i G0| <= M := max(M0, M1) for
  1 <= i <= 9. Also |G0| <= M on Q, by the same bounds (P1, P2 with
  i = 0).
- C^8 norm of G1: one derivative in Lambda is eps^-m times one in
  lambda. So a mixed derivative of order i has at most i Lambda
  derivatives, and
  |D^i G1| <= eps^(-8 m) |Y|_{C^8} <= eps^(-8 m) C0 eps^(-B2) delta
  =: eta for 0 <= i <= 8. The extra factor eps^m in the lambda row only
  helps.

Box. The initial lambda is in [0,1], so Lambda in [0, eps^m]. Along the
unperturbed orbit the slow entries stay in the band's enlargement with
room r (P0). Lambda(2 pi) is at most eps^m (1 + 2 pi M1 eps^(-a1)) <=
1 + 2 pi M1. Let Q be the convex box: the enlarged slow set (a box in
(j,z), taken convex) times the interval [-1, 2 + 2 pi M1] in Lambda.
Then the unperturbed orbit from every initial point of the band lies in
Q with distance at least r to the boundary. (The program checks the
arithmetic of the Lambda range.)

## 3. Lemma A (flow perturbation)

**Lemma A.** Let Q in R^N be a convex open set, T > 0, k an integer,
G0, G1 continuous in theta and C^(k+1) and C^k in y respectively. Let
M >= 1, 0 < eta <= 1 with

    |G0| <= M,  |D^i G0| <= M (1 <= i <= k+1),  |D^i G1| <= eta (0 <= i <= k)

on Q for all theta in [0,T]. Let phi0, phi1 be the flows from theta = 0
of G0 and G0 + G1 started at y. Let y be in a set S such that the orbit
phi0(theta, y) stays at distance at least r from the boundary of Q for
theta in [0,T]. Then there are A(k,N,M,T) and C(k,N,M,T) such that, if
C eta <= r, the orbit phi1 exists up to T, stays in Q, and for
0 <= i <= k

    sup over S of |D^i phi1(T,.) - D^i phi0(T,.)| <= C(k,N,M,T) eta.

The constants depend on k, N, M, T only.

*Proof.* Write u = phi1 - phi0.

*Order 0.* u' = G0(phi1) - G0(phi0) + G1(phi1). While phi1 stays in Q,
the segment between phi1 and phi0 is in Q (convex), so by the mean
value inequality |G0(phi1) - G0(phi0)| <= M|u|. Hence |u|' <= M|u| +
eta, u(0) = 0, and Gronwall gives |u(theta)| <= eta (e^(M theta) - 1)/M
<= eta T e^(MT). If eta T e^(MT) < r, then phi1 cannot leave Q: it
would have to cross the distance r while the bound holds. (Continuation
argument: the first exit time would have |u| >= r, contradicting the
bound valid up to that time.) So phi1 exists on [0,T] and the bound
holds. Put C_0 = T e^(MT).

*A priori bounds.* For s = 0,1 let Gs-tilde = G0 + s G1. Then
|D G-tilde| <= M + 1. The first variation Dphi_s solves
(Dphi_s)' = DG-tilde(phi_s) Dphi_s, so |Dphi_s| <= e^((M+1)T) =: A_1.
For i >= 2 the i-th derivative solves the variational equation

    (D^i phi)' = DG-tilde(phi) D^i phi
        + sum over r >= 2 and i_1 + ... + i_r = i, each i_a < i, of
          c(i_1..i_r) D^r G-tilde(phi)[D^(i_1) phi, ..., D^(i_r) phi]   (V_i)

(the Faa di Bruno formula for the derivative of G-tilde composed with
phi; the c are fixed combinatorial integers). The forcing contains only
D^l phi with l < i and D^r G-tilde with 2 <= r <= i <= k. By induction
on i and Gronwall, |D^i phi_s| <= A_i(k,N,M,T). The initial data are
D phi = identity and D^i phi = 0 for i >= 2, the same for s = 0, 1.

*Order i, 1 <= i <= k.* Let w_i = D^i phi1 - D^i phi0. Subtract (V_i)
for s = 0 from the one for s = 1:

    w_i' = DG0(phi0) w_i
         + [DG0(phi1) - DG0(phi0)] D^i phi1 + DG1(phi1) D^i phi1
         + (forcing difference).

The three terms after the first are bounded as follows.

- |DG0(phi1) - DG0(phi0)| <= M |u| by the mean value inequality and
  |D^2 G0| <= M (this is where C^(k+1) is used at i = 1).
- |DG1(phi1)| <= eta.
- The forcing in (V_i) is a finite sum of multilinear expressions
  D^r G-tilde(phi)[D^(i_1) phi, ..., D^(i_r) phi]. For two multilinear
  expressions with the same structure,
  |a(b_1..b_r) - a'(b'_1..b'_r)| <= |a - a'| prod|b| +
  |a'| sum_a |b_a - b'_a| prod_(other)|b|. Here a = D^r G-tilde(phi1)
  and a' = D^r G-tilde(phi0), so |a - a'| <= |D^r G0(phi1) - D^r G0(phi0)|
  + |D^r G1(phi1)| <= M|u| + eta (uses |D^(r+1) G0| <= M, r <= i <= k,
  so at most order k+1), and |b_a - b'_a| = |w_(i_a)| with i_a < i.

All A_l are bounded (a priori bounds), so for a constant K_i(k,N,M,T)

    |w_i|' <= M |w_i| + K_i ( eta + |u| + sum_(l < i) |w_l| ),   w_i(0) = 0.

By Gronwall |w_i| <= K_i T e^(MT) sup( eta + |u| + sum_(l<i) |w_l| ).
Induction on i, starting from |u| <= C_0 eta, gives |w_i| <= C_i eta
with C_i depending only on k, N, M, T. Take C = max_(i <= k) C_i and
require C eta < r. This proves Lemma A. (The matrix and multilinear
norms are any fixed operator norms; changing them changes only
constants depending on N, k.) QED

Remark. The Lipschitz constant M enters the exponent e^(MT) with
T = 2 pi. If M depended on 1/eps, C(M,T) would be exp(c eps^-a). That
is the content of finding 1.

## 4. Proof of Statement S

Apply Lemma A with N = n + 1, k = 8, T = 2 pi, Q and S as in section 2
(S = band times Lambda in [0, eps^m]). The hypotheses hold with M the
constant of section 2 and eta = C0 eps^(-B2 - 8m) delta, and the
smallness hypothesis of the lemma is C eta <= r, which is the
assumption of S (with c = r / C). Therefore for the scaled maps
Phi-tilde_s = (x-part, Lambda-part) of the time 2 pi flow

    || Phi-tilde_1 - Phi-tilde_0 ||_{C^8, y} <= C(8, n+1, M, 2 pi) eta.

Back to unscaled coordinates. Write the maps in (x, lambda). The x
component is the same function of (x, lambda) as of (x, Lambda), and a
lambda derivative is eps^m times a Lambda derivative, so the C^8 norm of
the x difference in (x, lambda) is at most the scaled one (eps <= 1).
The lambda component of the difference is eps^(-m) times the Lambda
component, and its derivatives in lambda are eps^m times a Lambda
derivative, so the C^8 norm of the lambda difference in (x, lambda) is
at most eps^(-m) times the scaled one. Altogether

    || Phi1 - Phi0 ||_{C^8} <= eps^(-m) C eta
        = C C0 eps^(-m - 8 m - B2) delta = C' eps^(-B) delta,
    B = 9 m + B2.

Equivariance: lambda -> lambda + 1 commutes with both flows, since Y is
1-periodic in lambda and L0, X0 do not depend on lambda. So a bound for
lambda in [0,1] holds on the whole line. QED (given P0 to P3).

## 5. The exponents a1 and B2

**a1, from the notes.** The lambda rate per unit theta is the physical
inner rate 1/(2 pi I^3) + O(p^6 xi^3) divided by dtheta/dtime. By note
185 section 3, dtheta/dtime = (1 + O(p^4)) sqrt(K q0) p^3 xi^2, with
q0 near 1 and xi = W/q0. So

    L0 is of size p^-3 W^-2,   and W >= c d  on the band by (4).

The program shows p^-3 d^-2 = d (p d)^-3 = d eps^-3, so for i = 0 the
size is at most d0 eps^-3.

For derivatives, I **assume** the worst case: each derivative in
(j,z,theta) of W^-2 costs a factor 1/W, hence at most 1/d. (This is
safe: by the product rule applied to W (1/W) = 1, as in note 185
section 4, derivatives of 1/W are O(1/W) in j, and in z and theta the
loss is at most 1/W each.) Then after 9 derivatives the size is at most
C p^-3 d^-11 = C p^8 eps^-11 <= C eps^-11 (checked in the program). So
a1 = 11 is **safe** for P2, and m = 11 is allowed. The assumption on
how derivatives hit W is hand math, not shown against the explicit
formulas of notes 52 and 183, which I did not re-read here. If the
true loss is less, a1 and B drop.

**B2, not derived.** Y = field(F) - field(0). Two sources: the
explicit F terms in the Hamilton equations (size delta xi^3 times
smooth, after dividing by the clock rate a factor xi, note 185 section
3), and the change of the root e in (3), which solves
e^2 = 1 - 2 q0 D/(rho K) - 2 q0 (U + F)/(rho K p^2) with derivative
bounded below. The factor 1/p^2 in the F term costs p^-2 <= d0^2 eps^-2.
Each of up to 9 derivatives on the root and on W^-1 costs again at most
1/W. A conservative count is B2 of order 10 to 20, but I do not claim a
value. **P3 is the only place where the actual number must be computed
from the explicit field.** Everything else is explicit.

## 6. What this gives for the width

Let d >= exp(-a/p^3) and s = p^-3. Then eps = p d >= p exp(-a s), so
eps^-B <= p^-B exp(a B s) and

    eps^(-B) delta <= p^(-B) exp(-(b0 - a B) s).

(The program checks the exponent algebra a B s - b0 s = -(b0 - aB)s.)
The same bound with B replaced by B + 8 m holds for the smallness
hypothesis of S (the hypothesis has exponent B2 + 8m <= B).

- If a < b0 / B this tends to 0 as p -> 0, faster than any power of p.
  So S applies for small p, and the difference is exponentially small.
- With a = b0 / (2 B) the rate is b0 / 2 (checked): the difference is
  at most C p^-B exp(-b0/(2 p^3)).
- If a >= b0 / B, nothing is claimed.

So effective D2 may use any fixed a < b0/B. Note 185 H64 needs only
"a fixed power accuracy": a power of eps^M for M > 12, which is
guaranteed since the right side is below every power of p (and eps is at
least p exp(-a s), so eps^M is also exponentially small, but with the
exponent M a: the comparison needs b0 - aB > M a, i.e. a < b0/(B+M)).
This last comparison is **new** and must be used in H64: the target
accuracy is eps^M, not p^M.

## 7. What is shown and what is not

Shown: Lemma A for all k, N, M, T, by hand, with constants
depending only on those. Statement S given P0 to P3. The explicit
exponent B = 9 m + B2, the safe a1 = 11, the condition a < b0/B and
the stronger a < b0/(B+M) needed for H64.

Not shown (named in the program as `sorry`): P0, P1, P2, P3, and the
lemma as a theorem of the program (the calculus is only in the
markdown). The key risk is P1. If a reader finds a power of 1/eps in
the slow rows C^9 norm, S is false as stated and the corrected
statement has exp(C eps^-a) in place of the power.

Command: `uv run chemlean three_bodies/leaves/r2-g6c-h63-F-perturbation-C8-bound.chem.py`
runs clean: 11 theorems, 4 on `sorry`, 6 resting on assumptions only.
