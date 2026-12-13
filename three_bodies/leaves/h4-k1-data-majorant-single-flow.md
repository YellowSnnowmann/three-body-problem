# h4-k1-data-majorant-single-flow: direct one-shot Lie recursion on a fixed scale

Round 4 attack on the H21/k1 data. Program:
[h4-k1-data-majorant-single-flow.chem.py](h4-k1-data-majorant-single-flow.chem.py).

**Status: proved-conditional, not strictly closed.** This version does not use a logarithm of the
composite, CBH convergence, or the sequence of Lie flows. It constructs one polynomial generator
directly from the coefficients of one Lie series. All its analytic steps are written below. The
remaining conditions are the interaction data D1-D3 and the identification of the real set K.
Two assertions in the preceding version are corrected in section 8: Kepler-circle
equivariance of the generator is false, and the claimed uniqueness and polynomial identification in
its autonomous analytic logarithm are unjustified. The intended H21 equivariance is simultaneous
rotation equivariance, and that is proved here.

## Sources and joins by reading

Read in this pass:

* `r3-k1-data-d-free-induction-constants.md`, in full. Used for the relative norm, the bracket
  constants, and the statement of the S1/S2 problem, not for its sequential induction.
* `r3-k1-data-relative-cauchy.md`, in full. D1 is conditional there on its Schwarz and branch
  inputs. Its higher Taylor estimates in `p`, only noted in its section 7, are derived in section 3
  below and are exactly what the direct recursion uses.
* `r2-g1-h21-circle-action-complex-tube.md`, in full. Used for the Lagrange `f,g` formula and the
  complex Kepler strip. Section 2 below adds the Jacobian formula and writes the S1/S2 repair.
* `r3-k1-data-saturated-tube.md`, in full. Used for the real inner set and the first integrals.
  Its Gronwall saturation constant is not used.
* `r2-g1-h21-lie-step-cauchy-weights.md`, in full, and
  `r2-g1-h21-assembly-displacement-inverse-cm.md`, in full. Used as checks on bracket conventions
  and the inverse domain, not as a proof of the present construction.
* `r3-k1-data-reality-of-generators.md`, in full. Its star calculus is reproved where needed.
* `h21-equivariant-normal-form.md`, sections 1 to 4. This is the source of the intended rotation
  equivariance; it does not claim invariance under the inner Kepler action.
* `r2-g2-normal-form-domain-contains-arc.md`, sections 1 to 4, and
  `r3-k1-data-outer-relative-chart.md`, sections 1 to 6. Used to distinguish the Cartesian tube in
  this leaf from the refuted d-free outer chart.
* `H-ROUND3.md`, sections k1 and the final synthesis, and `LEAF_B.md`, sections H/H6/H7, read.

No paper or external web source is used. The Lagrange formulas are taken from the repository file
above, which says that Danby and Battin were recalled rather than read; nothing here claims to have
read those books. All numbers below are exact bounds, not float evidence.

The only joins not reproved are: **D1** (`Psi = p^6 psi(q,Y',p^2)`, holomorphic with the stated
relative Cauchy bound), **D2/D3** (the shape of `rho B` and the frozen-`p` bracket, including
rotation invariance), and **K** (the formulas and compact bounds for the real set). They are stated
as hypotheses in section 1 and are the sorries in the program. No conclusion about H6 or H7 is
claimed from this leaf alone.

## 1. Exact statement and data

Coordinates are `(q,u,Y',V') in C^12`; `p` is a complex parameter. Write
`E = H0 + rho B - Psi`, `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`, and `ad_G F = {F,G}_p`.
The inner circle action is `g_t`, with period `2 pi`, and

    A F = (1/(2 pi)) integral_0^(2 pi) F o g_t dt,
    {H0, chi F} = -(F - A F),       A chi F = 0.

On mean-zero functions `chi` is bounded by `c_chi = pi c_omega`. The real set has `|y| >= r0 = 1/16`
and `|y| <= Ymax/d`; `Ymax` and every tube constant below are mass-only. The interaction satisfies
D1 on a plain relative tube of width `sigma_D`; `Psi` is independent of `u,V'`, real, and rotation
invariant. Also `rho B = rho p^2 J'(Y',V')`, with the derivative bounds J of the relative induction.

For a centre orbit `[c]`, the plain relative tube `T_tau([c])` uses fixed inner widths `a_q,a_u`,
outer widths `tau |y|` and `tau c_m |y|^(-1/2)`, and centres `g_t c`. Section 2 replaces it by an
invariant tube `That_tau([c])` without changing any of these scales. The weighted norm is

    ||F||_(a,tau) = sup |F(z,p)| |y|^3 |p|^(-a),

the supremum being over centre orbits, `z in That_tau([c])`, and the fixed `p`-disc.

**Claim proved below from D1-D3 and K.** For every `n >= 7` there are d-free `p0(n), C_n` and a
polynomial in `p`,

    Gamma^(n) = sum_(s=6)^(n-1) Gamma_s,       Gamma_s = O(p^s),   A Gamma_s = 0,

such that its time-one map `Phi^(n)` exists on `That_(sigma/2)` for `|p| < p0(n)`, with inner and
scaled outer displacements `C_n |p|^6` and `C_n |p|^7`. On that tube

    E o Phi^(n) = H0 + rho B - Psibar + M_n + Z_n,
    A M_n = M_n, A Z_n = 0,
    |M_n| <= C_n |p|^12 |y|^-3,     |Z_n| <= C_n |p|^n |y|^-3.

The map is canonical for `{,}_p`, real for real `p`, simultaneous-rotation equivariant, and preserves
`L`. Its inverse exists on `That_(3 sigma/8)` with the same displacement bounds. It is real analytic
on a Cartesian tube `U_(c sqrt d)(K)`, with `c` and the upper cutoff for `d` free of `d`.
Section 8 explains why the stronger assertion `Phi^(n) o g_t = g_t o Phi^(n)` is false in general.

## 2. D4 from the Lagrange formula, and the missing S1/S2 proof

### 2.1 An algebraic Jacobian bound, not Gronwall

On the real inner set `a in [7/10,13/10]`, `e <= 3/10`, put
`r0 = (q.q)^(1/2)`, `sg = q.u`, `a = -1/(2 eps)`, `w = sqrt a`, `A0 = 1-r0/a`, `B0 = sg/w`.
The complex Kepler root `x` and the radius `r` satisfy

    x - A0 sin x + B0(1-cos x) = s,       Q := 1-A0 cos x+B0 sin x = r/a,
    r = a+(r0-a)cos x+w sg sin x.

Writing `c=cos x` and `sn=sin x`, the Lagrange coefficients are

    f  = 1-(a/r0)(1-c),       G  = w r0 sn+a sg(1-c),
    F  = -w sn/(r r0),        Gd = 1-(a/r)(1-c),
    g_s(q,u) = (f q+G u, F q+Gd u).

On the fixed strip of the circle-action leaf, `|Q-1| <= L < 1`, `r = aQ` is nonzero, and the root
is a uniform limit of explicit iterates. Periodicity follows from `x(s+2 pi) = x(s)+2 pi`; no
identity theorem is needed. The formula is also checked rather than merely quoted: differentiation
of the Kepler equation gives `x'=a/r`, and direct product-rule differentiation, using
`q.q=r0^2`, `q.u=sg`, `u.u=2/r0-1/a`, gives

    (f q+G u).(f q+G u) = r^2,
    d_s(f q+G u) = w^3(F q+Gd u),
    d_s(F q+Gd u) = -w^3(f q+G u)/r^3.

At `s=0` one has `(f,G,F,Gd)=(1,0,0,1)`. These are the two components of the Kepler ODE, so `g_s`
is the flow and conserves its energy and angular momentum.

Implicit differentiation gives the algebraic Jacobian of the root:

    x_A0 = sin x / Q,       x_B0 = -(1-cos x)/Q,
    dA0 = -dr0/a + r0 da/a^2,       dB0 = dsg/w - sg dw/w^2.

The derivatives of `r0,sg,a,w` are again explicit algebraic functions of `(q,u)`. Differentiating
`f,G,F,Gd` by the product and quotient rules therefore writes every entry of `Dg_s` as an explicit
rational function of `(q,u,cos x,sin x)` divided by powers of the nonzero quantities `r0,a,w,r,Q`.
On a fixed compact complex tube, the Kepler-strip bounds and the real-set bounds give positive lower
bounds for every denominator and finite upper bounds for every numerator. Let `C_g` be the resulting
maximum in the weighted inner norm, enlarged to at least 1. It depends only on the mass-only tube,
not on `d,p`, and no time integral or Gronwall inequality enters. On each centre ball, convexity gives

    |g_s(z)-g_s(z')|_a <= C_g |z-z'|_a       for real s.

This is the required algebraic D4/tube estimate. Collecting a numerical value for `C_g` is not
needed for uniformity; the displayed function defines it explicitly.

### 2.2 Invariant tubes with nested Cauchy radii

Let `N` be the fixed neighbourhood on which the preceding bound holds. Make one fixed initial
shrink so that every tube used below, and every segment used in a Lipschitz estimate, lies in `N`.
Define

    That_tau([c]) = { z in N : g_t(z) in T_tau([c]) for every real t }.

Then `g_s That_tau = That_tau` exactly, by the group law and periodicity. The outer centre `y` is
unchanged. Moreover

    T_(tau/C_g)([c]) subset That_tau([c]) subset T_tau([c]).

For the first inclusion, if `z` is within `tau/C_g` of `g_u c`, then `g_t z` is within `tau` of
`g_(t+u)c`. The second inclusion is evaluation at `t=0`.

**S2.** If `z in That_(tau-delta)([c])` and `|h|_a < delta/C_g`, then for every `t`,
`g_t(z)` lies in `T_(tau-delta)([c])` and `|g_t(z+h)-g_t(z)|_a < delta`. Hence `z+h` lies in
`That_tau([c])`. Thus the inner polydisc of radii `delta a_q/C_g, delta a_u/C_g` about `z` is
contained in `That_tau`; outer radii need no change. This is exactly the nested Cauchy property S2.

**S1 and averaging.** By invariance, `||A F||_(a,tau) <= ||F||_(a,tau)`. The formula for `chi`
contains only the invariant factor `I^3` and the same real-time integral, so
`||chi F||_(a,tau) <= c_chi ||F||_(a,tau)`. Reality and rotation invariance are preserved because
real `g_t` preserves real points and commutes with simultaneous rotations. The D1 estimate is used
on the larger plain tube, which contains `That_tau`. This closes the specific S1/S2 gap identified
in H-ROUND3; there is no reverse-time Gronwall step.

The sandwich also prevents a silent loss of domain in the final claim. The result proved below on
`That_tau` holds on the plain tube `T_(tau/C_g)`. To recover the literal final tubes `T(sigma/2)`
and `T(3 sigma/8)` of the assembly, start the argument with scale `C_g sigma` inside D1's plain
tube. The enlargement and all resulting constants are fixed and d-free.

## 3. The direct one-generator recursion

### 3.1 Data coefficients, including every needed `p`-derivative

D1 gives `psi(q,Y',t)` on `|t| <= t*`, with `|psi| <= M |y|^-3`. Cauchy in `t` on a fixed smaller
disc gives, for `t = p^2`,

    psi = sum_(j>=0) t^j psi_j,       ||psi_j|| |y|^3 <= M_j,
    M_j = M (t*)^(-j)  (up to the fixed Cauchy shrink).

Consequently `Psi_(6+2j) = p^(6+2j) psi_j`, odd coefficients vanish, and
`||A Psi_(6+2j)|| <= M_j`, `||Z^0_(6+2j)|| <= 2M_j`, where
`Z^0_l = -(Psi_l - A Psi_l)`. These are all the higher and mixed `p`-coefficient bounds used below.
They follow from D1; no extra convergence assumption is hidden.

### 3.2 Solving all homological equations in one Lie series

Truncate all data coefficients at order `n`; tails will be put in the final remainder. Suppose
`Gamma_s` has been constructed for `6 <= s < k`, and write `Gamma_(<k) = sum_(s<k) Gamma_s`.
Define `R_k` to be the coefficient of weight `k` in

    Z^0 + sum_(j>=1) (1/j!) ad_(Gamma_(<k>))^j (H0 + rho B - Psibar + Z^0).   (R)

This is a finite expression in earlier generators and the data coefficients. Then set

    Z_k = (1-A) R_k,          Gamma_k = chi Z_k.

The only new weight-`k` term produced by `Gamma_k` in the full Lie series is
`{H0,Gamma_k} = -Z_k`: every bracket with a positive-weight base term has weight greater than `k`.
Hence the oscillatory part at weight `k` is `(1-A)R_k - Z_k = 0`. The mean `A R_k` is retained.
Induction from `k=6` through `n-1` constructs one polynomial `Gamma^(n)`. No time-one map is formed
during this recursion, and no analytic logarithm or CBH series appears.

For `k < 12`, the only terms other than the mean-zero data `Z^0_k` are `{rho B,Gamma_(k-3)}`
(when `k >= 9`). Their means vanish because `rho B` is `g`-invariant, `g_t` is symplectic, and
`A Gamma_s = 0`. The first possible nonzero means are therefore at weight 12, from
`ad_Gamma^2 H0` or `ad_Gamma Psibar`. This proves the stated `p^12` start of `M_n`.

## 4. One fixed-scale majorant

The relative bracket estimates, with the S2 radii of section 2, are

    ||{F,G}||_(a+b,tau-delta) <= (beta/delta^2) ||F||_(a,tau)||G||_(b,tau),
    ||{rho B,G}||_(b+3,tau-delta) <= (beta_B/delta) ||G||_(b,tau).

Here `beta,beta_B` differ from those of the sequential leaf only by fixed powers of `C_g`.
They are free of `d`. Put

    K = ceil(n/6),   D = 2K+2,   delta = sigma/(4D),   tau_j = sigma-j delta.

Thus `tau_D = 3 sigma/4`. One fixed `delta` is used for every Cauchy estimate; no tube or `p`-disc
is chosen successively. The first `K` margins pay for construction of the low-order generator. Once
`Gamma^(n)` is built, another `K` margins pay for differentiating the *whole* generator in the exact
Taylor remainder, including its high-weight terms. One further margin is for its vector field and
one is spare.

The majorant is the literal norm version of (R). For each ordered word `(s_1,...,s_j)` and each base
piece whose weights sum to `k`, take `1/j!` times the product of the corresponding majorants and the
bracket constants above. For `H0`, the first bracket is replaced exactly by `-Z_(s_1)`, so no norm
of `H0` occurs and only `j-1` general bracket factors are needed. For `rho B`, the first factor is
`beta_B/delta`; all later factors are `beta/delta^2`. Summing these finitely many expressions gives
`r_k`, and section 2 gives

    ||Z_k||_(k) <= z_k := 2 r_k,       ||Gamma_k||_(k) <= g_k := c_chi z_k.

A word of weight `k` has at most `floor(k/6)` brackets. Constructing a generator of weight `s` and
then adjoining `j` outer brackets costs at most `floor(s/6)+j <= floor(k/6)` margins, so every term
of order `< n` exists on `tau_K`. This is a finite, explicit recursion on d-free constants, on one
preallocated Banach scale. It is the one-shot majorant; it is not the sequential H21 induction in
new notation, because the unknown is the coefficient of a single exponential from the outset.

For the later whole-generator estimates, regard `Gamma^(n)` as one function of weight 6 on
`tau_K`, rather than expanding its coefficients again. Applying the two bracket estimates `K`
times therefore lands on `tau_(2K)`, with no reference to the degrees of the individual words.
The field is taken on `tau_(2K+1)` and the Taylor remainder is bounded there.

Finally, for `|p| <= min(1,p_*)`,

    |Gamma^(n)| <= G_n |p|^6 |y|^-3,        G_n = sum_(s=6)^(n-1) g_s p_*^(s-6).

The same sum with one Cauchy loss bounds its field by `Theta_n |p|^6/delta` in inner scaled width,
and by `Theta_n |p|^7/(rho delta)` in outer scaled width. Choose `p0(n)` so both are below the fixed
margins `sigma/16` and `sigma/8`, respectively after the factor `|y|^-3` is estimated by `r0^-3`.
This `p0(n)` is a sixth root of a d-free expression.

## 5. One flow and the exact remainder

For `z0 in That_(sigma/2)`, consider the maximal real-time solution of `z' = X_Gamma(z,p)`. While it
stays in `That_(3 sigma/4)`, the velocity bound of section 4 holds. S2 gives a ball of fixed radius
about every point of the smaller tube inside the larger one. If a first exit occurred at `|t| <= 1`,
the integral of the velocity would be smaller than that radius, a contradiction. Hence the solution
exists for `|t| <= 1` and remains in `That_(3 sigma/4)`. The displacement is the integral of the
field, giving the two stated orders. Picard iterates are holomorphic in `(z,p)` and converge locally
uniformly on this fixed tube, so the flow is holomorphic. The same velocity estimate for negative
time proves the inverse statement on `That_(3 sigma/8)`: the reverse trajectory ends in
`That_(sigma/2)`, and its time-one forward image is the initial point.

For `K = ceil(n/6)`, Taylor with integral remainder gives exactly

    E o Phi^(n) = sum_(j<K) (1/j!) ad_Gamma^j E
      + integral_0^1 (1-t)^(K-1)/(K-1)! (ad_Gamma^K E) o Phi^t dt.            (T)

The minimum weights in `ad_Gamma^K` are `6K` for `H0`, `6K+3` for `rho B`, and at least `6(K+1)`
for `Psibar` and the interaction. All are at least `n`. The finite terms of weight `< n` are exactly
those cancelled in section 3; data tails of weight `>= n` are simply included here. Splitting (T)
by `A` therefore yields `M_n,Z_n` with the stated orders and means. The majorant bounds every term,
and composition along the flow loses no centre or additional width on `That_(3 sigma/4)`.

## 6. Canonicity, reality, rotation equivariance, and the Cartesian tube N0

**Canonicity and `L`.** For two functions `F,G`, both `{F o Phi^t,G o Phi^t}` and
`{F,G} o Phi^t` solve the same first-order equation with derivative given by `ad_Gamma`, and agree
at `t=0`. Uniqueness proves pullback canonicity. Since every data term and every operation
`A,chi,{,}` preserves `{L,.}=0`, `{L,Gamma}=0`; hence `L o Phi^t = L`.

**Reality.** The star operation is `F*(z,p) = conjugate F(conjugate z,conjugate p)`. Real `g_t`,
real coefficients in the bracket, and real weights in `A,chi` commute with star. Induction on (R)
gives `Gamma* = Gamma`. Then `w(t) = conjugate Phi^t(conjugate z0,conjugate p)` solves the same ODE
as `Phi^t(z0,p)`, so the flow maps real points to real points for real `p`.

**Rotation equivariance.** `g_t` commutes with simultaneous rotations, so `A,chi` preserve rotation
invariant functions. Every `Gamma_s` is invariant. For a linear symplectic rotation `R`, the curve
`R Phi^t(R^-1 z)` has the same vector field and initial data as `Phi^t(z)`, proving
`R o Phi^t = Phi^t o R`.

**N0 in Cartesian coordinates.** On `K`, `|y| >= 1/16` and `|y| <= Ymax/d`. Thus a Cartesian ball
of radius `c sqrt d` fits inside the fixed inner and `Y'` widths for all sufficiently small `d`, and
inside the `V'` width once

    c sqrt d <= (sigma/(8 C_g)) c_m |y|^(-1/2),

which follows from `c <= sigma c_m/(8 C_g sqrt(Ymax))`. Make `c` smaller to meet the remaining three
width inequalities and the tube-sandwich constant. Then `U_(c sqrt d)(K)` lies in
`That_(sigma/2)`. Restriction of the holomorphic `Phi^(n)` proves real analyticity there. This is a
Cartesian statement. It does not assert the d-free outer Kepler chart refuted in
`r3-k1-data-outer-relative-chart`, and no such chart is used.

## 7. Why this is not the previous CBH reduction

The recursion (R) directly solves for the coefficients of one exponential. The previous version
first formed the sequential composite and then asserted an analytic logarithm. That extra object is
unnecessary, and the stated uniqueness is false already for the identity map: a nonconstant
autonomous Hamiltonian whose flow has period one also has the identity as its time-one map.
Existence was only quoted, and convergence of CBH in an infinite-dimensional normed function space
needs an analytic proof, not merely finite word counting. The old Construction A also identified
the full convergent CBH logarithm with its finite truncation; those are different generators, and
only the truncated one is a polynomial. None of these objects is needed for (R), which is finite
order by order and uses only the exact Taylor formula (T). No general counterexample to existence
of an autonomous logarithm is claimed here.

The direct construction also avoids every intermediate flow and every intermediate `p`-disc. There
is exactly one continuation argument and one remainder integral. D4 is obtained by differentiating
the explicit Kepler solution rather than integrating a differential inequality.

## 8. Two precise obstructions in the preceding statement

**Inner-circle equivariance is false.** If a generator `Gamma_6` were both `g_t`-invariant and a
solution of `{H0,Gamma_6} = -Z_6`, then the left side would be zero, forcing `Z_6 = 0`. There are
admissible rotation-invariant data with nonzero `Z_6`. Take, on a noncircular inner orbit,

    Psi = p^6 (q.q)/|Y'|^3.

It is real, simultaneous-rotation invariant, independent of `u,V'`, holomorphic on the tube, and has
the required weight. On a Kepler ellipse of semimajor axis `a` and eccentricity `e`, with eccentric
anomaly `E`, one has `q.q = a^2(1-e cos E)^2`. This is nonconstant for `0 < e < 1`; for example at
`a=1,e=1/4` its values at `E=0` and `E=pi/2` are exactly `9/16` and `1`. The circle action covers
both anomalies in one period. Hence `Z_6 = -(Psi-Psibar)` is nonzero, so neither the generator nor
its flow is inner-circle equivariant in general. The program checks the two exact radii. This does
not change the original H21 statement, whose equivariance is simultaneous rotation equivariance.

**The old 'plain sum is refuted at weight 13' argument was not a refutation of H21.** A lowest
possible CBH weight does not prove that its coefficient is nonzero in the actual H21 algebra; there
may be cancellation. The Heisenberg calculation was only a toy illustration. The present leaf makes
no such nonvanishing claim. It simply bypasses the issue by constructing the correct generator
without CBH.

## 9. Remaining conditions, sorries, and checks

The program has one closing theorem with three named sorries, corresponding exactly to the external
inputs D1, D2/D3, and K in section 1. The direct recursion, the tube repair, the flow, the remainder,
reality, canonicity, rotation equivariance, the inverse, and Cartesian N0 are proved above and are
not listed as unshown steps. Their analytic content is hand proof; chemlean checks only scalar and
combinatorial identities.

Still open for strict closure:

* Prove D1 from the physical interaction without relying on the conditional Schwarz/branch chain.
* Re-derive D2/D3 and the real-set identification K from the original coordinates.
* Obtain an independent second-agent check of this whole argument. This pass is not such a check.

No old outer chart is revived, no case is dropped, and no claim about H6/H7 is made beyond supplying
the same H21 data interface. The previous autonomous-log and inner-circle-equivariance routes are
obstructed as stated; the direct one-generator route proves the intended finite-order statement
conditionally on the three data joins above.
