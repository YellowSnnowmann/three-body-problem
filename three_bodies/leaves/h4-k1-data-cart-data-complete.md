# h4-k1-data-cart-data-complete. Cartesian data D1 to D3

Lemma `h4-k1-data-cart-data-complete`, kind textbook. Program:
[h4-k1-data-cart-data-complete.chem.py](h4-k1-data-cart-data-complete.chem.py).

**Status: proved. Strict closure is not claimed: an independent second-agent review is still
required.** The proof below starts from the Newtonian Hamiltonian and the definition of the real
set. It derives the interaction, the Jacobi bracket, the real-set bounds, and D1 to D3. The analytic
facts used are proved in section 8. There is no named `sorry` and no join made only by reading.
No chart is used: there is no `Lambda` band, eccentricity frame, `tau` or `theta` coordinate in the
construction of the normal-form data. (`tau` occurs only as part of the definition of the real set.)
This separates D1 to D3 from the arc-only S4a transfer and does not use the refuted global chart.

## 0. Sources and what is taken from them

Read in full for this revision:

* [note 95](../notes/95-b-forced-pair.md), section 1 for notation;
  [note 183](../notes/183-b-polar-torque.md), section 1 for the scaled variables;
  [r2-g6a-units-dictionary](r2-g6a-units-dictionary.md), especially sections 1 and 4;
  [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md), section 2 for
  the real set `K`.
* [r2-g1-h21-data-exact-weights](r2-g1-h21-data-exact-weights.md),
  [r3-k1-data-relative-branch](r3-k1-data-relative-branch.md),
  [r3-k1-data-schwarz-relative-weight](r3-k1-data-schwarz-relative-weight.md),
  [r3-k1-data-relative-cauchy](r3-k1-data-relative-cauchy.md),
  [r3-k1-data-real-set-constants](r3-k1-data-real-set-constants.md), and
  [r3-k1-data-real-identification](r3-k1-data-real-identification.md).

These files were checked against the argument. Nothing below rests on quoting them: sections 1 and
2 repeat the physical derivation, sections 3 to 6 prove the estimates, and section 8 proves the
complex-analysis lemmas. Earlier h4 versions of this file were also read. No paper is cited. No
float run is used. The program uses exact rational arithmetic and exact polynomial arithmetic.

## 1. The interaction and the bracket from the Newtonian Hamiltonian

Let the masses be positive and put `M12 = m1 + m2`,

    alpha = m1/M12,  beta = m2/M12,  gamma = m3/M12,  nu = alpha beta,
    K = 1 + gamma,   lambda = gamma/nu,   rho = lambda/K = gamma/(nu K).

Thus `alpha + beta = 1` and `rho = mu_out/mu_in`, where

    mu_in = m1 m2/M12,       mu_out = m3 M12/(M12 + m3).

In the centre-of-mass frame use Jacobi positions and velocities

    q = x2 - x1,   Y = x3 - (alpha x1 + beta x2),   u = q_dot,   V = Y_dot.

Direct expansion of `sum_i m_i |x_i_dot|^2/2` in these relative coordinates removes the centre-of-mass
part and leaves the kinetic energy `mu_in |u|^2/2 + mu_out |V|^2/2`. The conjugate Jacobi momenta are
`mu_in u` and `mu_out V`, so the change from the canonical Cartesian variables is canonical. In the
units of note 95 (length `d`, time `sqrt(d^3/(G M12))`, energy `G m1 m2/d`), this gives

    {q_i,u_j} = delta_ij,       {Y_i,V_j} = rho^(-1) delta_ij,     (1.1)

with all other brackets zero. Indeed the energy-times-time unit is `mu_in` times the unit of
`q.u`; the outer coefficient is therefore `mu_out/mu_in = rho`.

Also `x3-x1 = Y + beta q` and `x3-x2 = Y - alpha q`. Adding and subtracting `G m3 M12/|Y|`
in the Newtonian potential and dividing the Hamiltonian by `G m1 m2/d` gives

    E = eps + rho B - Psi,       eps = |u|^2/2 - 1/|q|,
    B = |V|^2/2 - K/|Y|,
    Psi = lambda [ alpha/|Y + beta q| + beta/|Y - alpha q| - 1/|Y| ].       (1.2)

The coupling constant is `(G m3 M12)/(G m1 m2) = gamma/nu = lambda`. This derives the three
formulas that the previous version read as J-def and J-bracket.

For a fixed real `p > 0`, define

    Y' = p^2 Y,       V' = V/p,       t = p^2.                              (1.3)

This is a definition, not an additional canonicality assumption. Its use for complex `p` is the
holomorphic continuation at fixed `(q,u,Y',V')`, not a physical complex position.

## 2. The real centres and their `d`-free bounds

The real set in the domain leaf is

    K = { a in [7/10,13/10], |b| <= 3/10, |c| <= 3/4,
          |Y'| >= 1/16, tau in [d/4,8d] },
    s = q x u,  b = u x s - q/r,  r = |q|,  1/a = 2/r - |u|^2,
    tau = rho (K/|Y'| - |V'|^2/2).                                          (2.1)

The last line follows from (1.2) and (1.3). No property of the arc is assumed here.

**Inner radius.** Write `e = |b|` and `m = r^2|u|^2 - |s|^2 = (q.u)^2 >= 0`. From
`s.(u x s) = |s|^2`, `|u x s| = |u||s|`, and `|b|^2 = 1 - |s|^2/a`, direct expansion gives

    a^2 e^2 - (r-a)^2 = a m >= 0.

Consequently `a(1-e) <= r <= a(1+e)`. On `K`,

    49/100 <= r <= (13/10)(1+3/10) = 169/100 =: Rq0.                         (2.2)

The lower bound is not needed for D1 but shows that the centres stay away from inner collision.
Put `r0 = 1/16`. Thus every real `(q,Y')` coming from `K` is a centre with
`|q| <= Rq0`, `|Y'| >= r0`. The definition of `K` itself supplies the second inequality.

**Outer compactness.** Since `tau >= d/4` and `rho > 0`,

    |Y'| <= 4 rho K/d,       |V'|^2/2 < K/|Y'| <= 16 K.                      (2.3)

Only the second bound is used below, and only on real points. It gives `|V'| <= sqrt(32K)`.
The first bound contains `d`; none of the D1 constants uses it.

## 3. The Cartesian tube and the three roots

For the analytic estimates, allow `alpha,beta in [0,1]` with sum one and `lambda > 0`; positive
masses are needed only for section 1. Set

    sigma = 1/24,   t* = r0/(20 Rq0),   p* = sqrt(t*),
    T(y) = |y|/(20 Rq0),   Q0 = Y'.Y',
    Qc = (Y' + c t q).(Y' + c t q) = Q0 + 2 c t Y'.q + c^2 t^2 q.q,

where `c in {beta,-alpha}`. Products are bilinear, while `|z|` is the Hermitian norm.

A centre is real `(q_r,y)` with `|q_r| <= Rq0`, `|y| >= r0`. Its closed base tube is

    B(q_r,y) = { |q-q_r| <= sigma Rq0,  |Y'-y| <= sigma |y| }.

The full data tube is `U = { (q,Y',t): (q,Y') in B(q_r,y), |t| <= t* }` for some centre. Its half
 tube has both base widths and the `t` radius halved. The letter `D` below means the open union of
the base balls, without any `t` coordinate.

For each centre let `wc = 2ct Y'.q/Q0 + c^2t^2 q.q/Q0` and define

    Omega(q_r,y) = { |t| < 2T(y), |Q0/|y|^2 - 1| < 1/7,
                     |w_beta| < 1/4, |w_(-alpha)| < 1/4 }.

This is open and contains the closed base tube with `|t| < 2T(y)`. On that closed base tube,
`Y' = y + eta`, `|eta| <= sigma |y|`, so

    |Q0 - |y|^2| <= (2 sigma + sigma^2)|y|^2 = (49/576)|y|^2.                (3.1)

Also `|Y'| <= (1+sigma)|y|`, `|q| <= (1+sigma)Rq0`, and `|Q0| >= (527/576)|y|^2`. Hence,
with `v = |t|Rq0/|y|`,

    |wc| <= (625/527)(2v+v^2).                                             (3.2)

For `|t| < 2T(y)`, `v < 1/10`, so (3.2) is at most `525/2108 < 1/4`. For `|t| <= T(y)`,
`v <= 1/20`, so

    |wc| <= (625/527)(41/400) = 1025/8432 < 1/7.                            (3.3)

By section 8.1, `Q0^(-1/2)` and `fc := (1+wc)^(-1/2)` are jointly holomorphic on `Omega`.
Both factors have argument less than `pi/6` after normalisation, so
`Qc^(-1/2) = Q0^(-1/2)fc`. On `U`,

    |Q0^(-1/2)| <= (576/527)^(1/2)/|y| < 1.05/|y|,
    |fc| <= (7/6)^(1/2) < 1.09.                                             (3.4)

At real points all three `Q` are positive, and section 8.1 gives the positive square root. Thus
(1.2), (1.3) yield, for real `p > 0`,

    Psi_p := lambda p^2 [ alpha Q_beta^(-1/2) + beta Q_(-alpha)^(-1/2) - Q0^(-1/2) ]
           = lambda p^2 Q0^(-1/2) F,
    F := alpha f_beta + beta f_(-alpha) - 1.                                (3.5)

The last expression defines the holomorphic continuation for complex `p`.

## 4. D1: weight six, reality, size, and every derivative

### 4.1 Exact cancellation and joint holomorphy

Put `s = Y'.q/Q0`, `m = q.q/Q0`, so `wc = 2cst+c^2mt^2`. The binomial series gives

    fc = 1 - cst + (3c^2s^2-c^2m)t^2/2 + O(t^3).

Since `alpha+beta=1`, the constant and linear coefficients of `F` vanish identically, and

    F = [alpha beta(3s^2-m)/2]t^2 + O(t^3).                                (4.1)

The program checks these as polynomial identities in `alpha,s,m`, including a nonzero quadrupole.
For each centre, `Omega(q_r,y)` is star-shaped in `t`: replacing `t` by `rt`, `0<=r<=1`, only
decreases the right side of (3.2). Define

    G(q,Y',t) = integral_0^1 (1-r) (d^2F/dt^2)(q,Y',rt) dr,
    psi = lambda Q0^(-1/2) G.                                               (4.2)

Section 8.2 proves `F=t^2G` and joint holomorphy of `G`; no removable-singularity theorem is
needed. Therefore, on the open set pulled back by `(q,Y',p) -> (q,Y',p^2)`,

    Psi_p = p^6 psi(q,Y',p^2).                                              (4.3)

This includes `p=0`, where `psi` is the explicit quadrupole from (4.1).

### 4.2 The `|y|^(-3)` bound

On the closed base tube and `|t| <= T(y)`, (3.3) and (3.4) give

    |F| <= alpha(1.09)+beta(1.09)+1 < 2.1.

The closed disc `|t| <= T(y)` lies inside the open `t`-disc of `Omega`. Section 8.4 (maximum
modulus, proved there) gives

    |G| <= 2.1/T(y)^2 = 840 Rq0^2/|y|^2.

Together with (3.4), on `U`,

    |psi| <= M |y|^(-3),       M = 2.1(1.05)(400) lambda Rq0^2
                                = 882 lambda Rq0^2.                         (4.4)

In particular `|psi| <= M r0^(-3)` and `|Psi_p| <= M p*^6 r0^(-3)` for `|p| <= p*`.
Only `|y| >= r0` was used. No upper bound on `|y|` enters.

### 4.3 Reality and reflection

The `Q` polynomials have real coefficients. Section 8.1 shows that the principal root commutes
with complex conjugation in the right half-plane. Thus `F(conj z)=conj F(z)`. For `t != 0`,
`G=F/t^2` has the same symmetry, and continuity extends it to `t=0`. Hence

    psi(conj q,conj Y',conj t) = conj psi(q,Y',t),
    Psi_(conj p)(conj q,conj Y') = conj Psi_p(q,Y').                         (4.5)

At real points these are real. Every `t`-Taylor coefficient is reflection-symmetric by its Cauchy
integral; in particular the leading coefficient is the real quadrupole

    psi_0 = lambda alpha beta [3(Y'.q)^2-(q.q)Q0]/(2 Q0^(5/2)).              (4.6)

### 4.4 All `q,Y',t` derivatives

Let `z=(q,Y',t)` be in the half tube with centre `(q_r,y)`. Use coordinate radii

    rq = sigma Rq0/(2 sqrt3),   rY = sigma |y|/(2 sqrt3),   rt = t*/2.

A polydisc with three `q` radii `rq`, three `Y'` radii `rY`, and one `t` radius `rt` lies in the
full tube: a coordinate displacement of norm `sqrt3 rq` is `sigma Rq0/2`, and similarly for `Y'`.
It is a compact subset of the open `Omega` of section 3. The iterated Cauchy formula of section
8.3 and (4.4) give, for multi-indices `a,b` and `k>=0`,

    |d_q^a d_Y'^b d_t^k psi| <= a!b!k! (2 sqrt3/(sigma Rq0))^|a|
        (2 sqrt3/sigma)^|b| (2/t*)^k M |y|^(-3-|b|).                        (4.7)

With `n=|a|+|b|+k` and `kappa=max(1,2 sqrt3/(sigma Rq0),2 sqrt3/sigma,2/t*)`,

    |d_q^a d_Y'^b d_t^k psi| <= n! kappa^n M |y|^(-3-|b|).                  (4.8)

Here `a!b!k! <= n!` because the multinomial coefficient is an integer at least one.

### 4.5 Every mixed `p` derivative

Now take `(q,Y')` in the half base tube and `|p| <= p*/2`. Use the same `rq,rY` and `rp=p*/2`.
The closed polydisc in `(q,Y',p)` lies in the open domain of (4.3): throughout it,
`|p'| <= p*`, hence `|p'^2| <= t*`, and the base point stays in the full base tube. On this
polydisc (4.4) gives `|Psi_p| <= M p*^6 |y|^(-3)`. Therefore, for every `a,b,m`,

    |d_q^a d_Y'^b d_p^m Psi_p|
      <= a!b!m! (2 sqrt3/(sigma Rq0))^|a| (2 sqrt3/sigma)^|b|
         (2/p*)^m M p*^6 |y|^(-3-|b|)
      <= n! kappa_p^n M p*^(6-m) |y|^(-3-|b|),                              (4.9)

where `n=|a|+|b|+m` and `kappa_p=max(1,2 sqrt3/(sigma Rq0),2 sqrt3/sigma,2/p*)`.
This is valid for every `m`, not just `m<=6`. The base tube and the `p` disc are separate here;
no illegal product with the `t`-dependent set `U` is used.

Finally `Qc` contains neither `u` nor `V'`. Thus every `u` or `V'` derivative of `psi` and `Psi_p`
is zero. All D1 bounds hold with those variables unrestricted. D1 needs no `V'` width and no `u`
width.

## 5. D2 and D3

**D2.** Define `J'(Y',V')=V'.V'/2-K Q0^(-1/2)`. At real `p>0`, (1.3) gives

    |V|^2 = p^2 |V'|^2,       1/|Y| = p^2/|Y'|,
    rho B = rho p^2 J'(Y',V').                                              (5.1)

The right side is its holomorphic continuation in `p`. This is all the weighted induction uses.
For boundedness, take any fixed `varpi>0` and the complex `varpi`-neighbourhood of the real set
`|V'| <= sqrt(32K)`. There

    |V'| <= sqrt(32K)+varpi,    |K Q0^(-1/2)| <= 1.05 K/|y| <= 16.8 K,
    |J'| <= (sqrt(32K)+varpi)^2/2 + 16.8 K.                                 (5.2)

This corrects the earlier draft, which had applied the real inequality (2.3) at complex `V'`.
D1 does not need this `V'` neighbourhood; D2 does.

**D3.** For real `p>0`, the scaling (1.3) fixes `(q,u)` and has outer Jacobian
`M=diag(p^2 I3,p^(-1)I3)`.
A Poisson bivector transforms by `omega -> M omega M^T`. Starting with (1.1),

    M (1/rho) [[0,I3],[-I3,0]] M^T = (p/rho) [[0,I3],[-I3,0]].               (5.3)

The inner block is unchanged and no cross block appears. Hence, with `p` held fixed,

    {F,G}_p = {F,G}_in + (p/rho){F,G}_out.                                  (5.4)

The program checks (5.3) as an exact polynomial identity, not at sample values.

## 6. Constants on the actual set `K`

For `r0=1/16`, `Rq0=169/100`,

    t* = 5/2704,   p* = sqrt5/52,   M = 882 lambda (169/100)^2,
    kappa = 5408/5,             kappa_p = 48 sqrt3.                           (6.1)

The two maxima are checked exactly in the program by squaring the positive candidates. Every
constant in (4.4), (4.7) to (4.9), and (5.2) is a fixed function of the masses and the chosen
`varpi`. None depends on `d`. The `d`-dependent upper bound on `|y|` in (2.3) is not used.

Thus D1, D2 and D3 hold on the anisotropic Cartesian tube of every centre of `K`, uniformly as
`d` shrinks. The normal form's separate D4 circle action, the weighted Lie induction, its J8
constant recursion, reality of the later generators, and S4a transfer are not asserted here.

## 7. Status and checks

There are no read-only joins. Sections 1 and 2 derive J-def, J-scale, J-bracket and J-set from the
Newtonian Hamiltonian and (2.1). Sections 8.1 to 8.4 prove the analytic facts that the previous
program named as `sorry`. Out-of-scope consumer obligations are listed in section 6; none is a
hidden premise of D1 to D3. Strict closure awaits an independent second-agent check of this whole
chain.

Run:

    uv run chemlean three_bodies/leaves/h4-k1-data-cart-data-complete.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-cart-data-complete.chem.py

The exact output is recorded in the structured result for this revision. No other file was edited,
no commit was made, and no full-repo check was run.

## 8. The four analytic lemmas, proved

### 8.1 Principal square root on the right half-plane

For `Re z>0`, define `Log z = integral_1^z dzeta/zeta` along the straight segment. The segment
stays in the right half-plane, and differentiation gives `(Log z)'=1/z`. Then

    d/dz [z exp(-Log z)] = 0,       z exp(-Log z)|_(z=1)=1,

so `exp(Log z)=z`. Hence `z^(1/2)=exp(Log z/2)` is holomorphic and squares to `z`, and
`z^(-1/2)=exp(-Log z/2)` is holomorphic. For real `x>0`, `Log x=integral_1^x ds/s` is real, so
the root is positive. Conjugating the integration path gives `Log(conj z)=conj Log z`, which
proves reflection symmetry. A disc `|z-1|<r<1` lies in this half-plane. This proves every root
statement in section 3, including the root product there because the two arguments add to an
angle of magnitude less than `pi/3`.

### 8.2 Taylor division and the parameter integral

For holomorphic `F(t)`, two integrations by parts give

    F(t) = F(0)+tF'(0)+t^2 integral_0^1 (1-r)F''(rt) dr.

This is (4.2) after (4.1). The integrand is continuous in `(r,q,Y',t)` and holomorphic in every
complex variable. Its complex difference quotients are locally uniformly bounded by the one-variable
Cauchy estimate, so differentiation under the integral is justified. Thus the integral is
continuous and separately holomorphic. Iterating the one-variable Cauchy formula shows that a
continuous separately holomorphic function is jointly holomorphic and satisfies the polydisc
formula. No Hartogs or removable-singularity theorem is invoked.

### 8.3 Cauchy formula and estimate on a polydisc

For one variable, `f(zeta)/(zeta-z)` has zero anti-holomorphic derivative away from `zeta=z`.
Stokes on the disc minus a small disc about `z`, followed by shrinking the small circle, gives

    f(z) = (2 pi i)^(-1) closedIntegral f(zeta)/(zeta-z) dzeta.

Iterating this identity in the seven coordinates gives, for `z` inside a closed polydisc `P`,

    d^alpha f(z) = alpha!/(2 pi i)^7 closedIntegral_(|zeta_j-z_j|=r_j, all j)
        f(zeta)/product_j (zeta_j-z_j)^(alpha_j+1) dzeta.

Differentiation under the integral is again justified by local uniform bounds. The product of the
contour lengths is `(2 pi)^7 product r_j`; the denominator has modulus `product r_j^(alpha_j+1)`.
Therefore

    |d^alpha f(z)| <= alpha! sup_P|f| / product_j r_j^(alpha_j).             (8.1)

The same argument in `(q,Y',p)` proves the estimate used in (4.9).

### 8.4 Maximum modulus on a disc

Suppose `f` is holomorphic near a closed disc and `|f|` attains its maximum at an interior `z0`.
Expand `f(z0+w)=sum a_n w^n`. Orthogonality of the exponentials on `|w|=r` gives

    sum_n |a_n|^2 r^(2n) = (2 pi)^(-1) integral_0^(2 pi) |f(z0+re^(i theta))|^2 d theta
                          <= |a0|^2.

All terms with `n>=1` therefore vanish for every small `r`, so `f` is constant near `z0`. The set
where `f=f(z0)` is closed; the same argument at any of its points shows it is open. The disc is
connected, so `f` is constant. For nonconstant `f`, the maximum is on the boundary. Apply this to
`G` on `|t|<=T(y)`; on the boundary `G=F/t^2`, which gives section 4.2.
