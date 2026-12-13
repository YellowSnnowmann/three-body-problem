# H4 k1. Fixed weighted data, saturated nesting, and a finite one-flow majorant

Lemma `h4-k1-data-majorant-data`, kind computation. Serves G1-H21, G2-N0 and
H6-S4. Program: [h4-k1-data-majorant-data.chem.py](h4-k1-data-majorant-data.chem.py).

**Status: proved-conditional.** This pass changes the previous reduction in four ways.
First, D1 and its all-orders estimates are derived from the explicit interaction, rather
than quoted through three leaves. Second, the missing saturated-tube nesting argument is
written out and lemmas C/M/P/B1/B2 are proved on that scale. Third, the one-flow theorem
is proved directly by a **contracting fixed point for the truncated Lie pullback**. It
uses neither stage generators nor CBH, and it supplies an explicit final radius. Fourth,
the old G8 demand is shown to be unnecessary for fixed `n`; the old recursion also
cannot prove its `n`-uniform form (section 7). Strict closure is still not claimed:
J-H, J-tube, J-arc and the named textbook facts remain.

Two errors in the previous version are corrected. Its proposed point of `K` had
`|Y'| = 2 rho K/d`, which gives `tau = -d/2`, not `d`; section 5 gives a valid point
with nonzero outer angular momentum. Its formula for `d_p^k psi` was really a formula
for `d_t^k psi`; section 2 proves the `p`-derivative estimates separately.

## 0. Sources and joins

All repository sources below were **read in full in this pass**, except where a section
is named. No external paper is used.

* **J-H (read join).** The physical interaction and scaling identities are taken from
  [r2-g1-h21-data-exact-weights](r2-g1-h21-data-exact-weights.md): with `t = p^2`,
  `Y' = p^2 Y`, `V' = V/p`,

      Psi_p = lambda p^2 (Y'.Y')^(-1/2) F,
      F = alpha f_beta + beta f_(-alpha) - 1,
      f_c = (1 + w_c)^(-1/2),  w_c = 2 c t s + c^2 t^2 m,
      s = Y'.q/(Y'.Y'),  m = q.q/(Y'.Y'),

  and `{Y,V} = 1/rho`, hence `{Y',V'}_p = p/rho`. That leaf read note 95 lines 48-49
  and note 183 section 1. I did not reopen those notes. The formula, not its origin, is
  the join. Everything after it in sections 1 to 3 is derived here.
* **J-tube (read join).** The Lagrange `f,g` closed Kepler flow is real and `2 pi`
  periodic, and the saturated-tube estimate supplies a d-free `C` with
  `|g_t z - g_t z0| <= C |z-z0|` over one period, after the fixed domain restrictions.
  Also `g_t` is inner-only and `0.60 <= |omega| <= 2.16`. Read:
  [r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md) and
  [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md). The new nested Cauchy
  consequence S2* is proved in section 3, not assumed.
* **J-arc (read join).** The exact arc lies in the explicitly listed arc set `A` of
  [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md).
  This is its H1, proved there through h41 section 3, which I did not independently
  rederive. Lemma A's margin calculation is repeated with an explicit `c_1` in section 5.
* **T (textbook, not looked up).** Polydisc Cauchy, maximum modulus, holomorphic
  parameter integrals, removable singularity, the principal square root on the right
  half plane, existence/uniqueness plus holomorphic parameter dependence for ODEs, and
  Banach's contraction theorem. No CBH theorem, finite or convergent, is used.

Other sources read and used for checking, not as unexamined analytic shortcuts:
[r3-k1-data-relative-branch](r3-k1-data-relative-branch.md),
[r3-k1-data-schwarz-relative-weight](r3-k1-data-schwarz-relative-weight.md),
[r3-k1-data-relative-cauchy](r3-k1-data-relative-cauchy.md),
[r3-k1-data-real-identification](r3-k1-data-real-identification.md),
[r3-k1-data-real-set-constants](r3-k1-data-real-set-constants.md),
[r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md),
[r3-k1-data-reality-of-generators](r3-k1-data-reality-of-generators.md),
[r2-g1-h21-induction-and-p-analyticity](r2-g1-h21-induction-and-p-analyticity.md),
[r2-g1-h21-assembly-displacement-inverse-cm](r2-g1-h21-assembly-displacement-inverse-cm.md),
[r2-g1-h21-lie-step-cauchy-weights](r2-g1-h21-lie-step-cauchy-weights.md),
[r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md),
[r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), and the sibling
[h4-k1-data-majorant-single-flow](h4-k1-data-majorant-single-flow.md). The sibling's
infinite analytic-logarithm step is not used here. Nor is its assertion that the
primitive generators are `g`-invariant: `chi` makes them mean zero, not averaged.

## 1. D1 from the explicit interaction

Here `alpha,beta >= 0` and `alpha+beta = 1`. Put `sigma = 1/24`, `r0 = 1/16`,
`Rq0 = 169/100`, and

    T(y) = |y|/(20 Rq0),   t* = T(r0) = 5/2704,   p* = sqrt(t*).

Let `U(y)` be the tube `|q-q_r| <= sigma Rq0`, `|Y'-y| <= sigma |y|`, with real centres
`|q_r| <= Rq0`, `|y| >= r0`. On it, `|q| <= (1+sigma)Rq0`,
`|Y'| <= (1+sigma)|y|`, and

    |Y'.Y' - |y|^2| <= (2 sigma + sigma^2)|y|^2 = (49/576)|y|^2.

Thus `|Y'.Y'| >= (527/576)|y|^2`, its principal root is holomorphic, and
`|(Y'.Y')^(-1/2)| <= 1.05/|y|`. For `|t| <= T(y)` and `c` equal to `beta` or `-alpha`,

    |w_c| <= (625/527)(2u+u^2),   u = |t|Rq0/|y| <= 1/20,
    |w_c| <= 1025/8432 < 1/7.

Consequently `|f_c| < 1.09` and `|F| < 2.1`. These are direct triangle and
Cauchy-Schwarz estimates; no upper bound on `|y|` occurs.

Expanding `(1+x)^(-1/2)` gives `F(0) = F_t(0) = 0`: the constant cancels by
`alpha+beta = 1`, and the linear terms are `-alpha beta s + beta alpha s = 0`.
Define

    G = integral_0^1 (1-r) F_tt(rt) dr,   psi = lambda (Y'.Y')^(-1/2) G.

Then `F = t^2 G`, and `G` is jointly holomorphic by the parameter-integral form of
removable singularity. Maximum modulus on `|t| = T(y)` gives
`|G| <= 2.1/T(y)^2`. Hence, on the smaller disc `|t| <= t*`,

    |psi| <= M |y|^-3,   M = 2.1 * 1.05 * 400 |lambda| Rq0^2
                              = 882 |lambda| Rq0^2,
    Psi_p = p^6 psi(q,Y',p^2),   |Psi_p| <= M |p|^6 |y|^-3.             (D1)

At real points all roots are positive roots, so `psi` is real. Its explicit polynomials
and the principal branch also give `psi(conj z) = conj psi(z)`; no separate reality leaf
is needed for this step.

## 2. All spatial, `p`, and mixed derivatives

First, for `psi(q,Y',t)` on the half tube, take polydisc radii
`r_q = sigma Rq0/(2 sqrt3)`, `r_Y = sigma |y|/(2 sqrt3)`, `r_t = t*/2`.
For multi-indices `a,b` and `k`, with `Nder = |a|+|b|+k`, Cauchy gives

    |d_q^a d_Y'^b d_t^k psi|
      <= a!b!k! M |y|^-3 /(r_q^|a| r_Y^|b| r_t^k)
      <= Nder! kappa_t^Nder M |y|^(-3-|b|),                                 (2.1)
    kappa_t = max(2 sqrt3/(sigma Rq0), 2 sqrt3/sigma, 2/t*).

The factor `sqrt3` passes from coordinate polydiscs to Hermitian balls, and
`a!b!k! <= Nder!` is the integrality of a multinomial coefficient.

Now the actual `p`-derivatives. Put `Psi(p) = p^6 psi(q,Y',p^2)` and restrict to
`|p| <= p*/4` and the half spatial tube. Use a `p`-disc of radius `p*/4`; on it
`|zeta| <= p*/2`, hence `|zeta^2| <= t*/4`, and `|Psi(zeta)| <= M(p*/2)^6 |y|^-3`.
Cauchy in the product polydisc, now with `r_p = p*/4`, yields

    |d_q^a d_Y'^b d_p^k Psi|
      <= Nder! kappa_p^Nder M(p*/2)^6 |y|^(-3-|b|),                         (2.2)
    kappa_p = max(2 sqrt3/(sigma Rq0), 2 sqrt3/sigma, 4/p*).

This covers every higher `p` and mixed derivative, including at `p = 0`. The induction
uses only `p` as a holomorphic parameter, but the stronger estimates are now available
for J6 and later `C^m` arguments. Both constants are independent of `d`.

## 3. D2, D3, reality, and the saturated Banach scale

**D2/D3.** From `Y' = p^2Y`, `V' = V/p`,

    rho B = rho p^2 J',   J' = |V'|^2/2 - K/|Y'|,
    {F,G}_p = {F,G}_in + (p/rho){F,G}_out.                                 (D2,D3)

These are the exact scaling identities of J-H. In particular `Psi` has no `(u,V')`
dependence, and `p` is a parameter, not a phase-space function.

**Reality.** `H0`, `J'`, `Psi` and the real Kepler flow are real. Conjugation obeys
`(d_jF)* = d_j(F*)`, so the bracket preserves reality. The mean
`AF = (2pi)^-1 int F o g_t dt` and primitive
`chi F = -omega^-1(G_0-AG_0)`, `G_0 = (2pi)^-1 int (t-pi)F o g_t dt`, have real weights
and preserve reality. Composition with a real ODE flow and Taylor integration preserve
it. Induction therefore makes every stage generator and remainder real. CBH brackets
have rational coefficients, so the finite generator of section 6 and its forward and
backward flows are real too.

**Saturated tubes.** Let `T_tau(c)` have inner coordinate widths `tau a_q`, `tau a_u`
and outer widths `tau|y|`, `tau c_m|y|^-1/2`. Put
`S_tau = union_{c,t} (g_t x id)(T_tau(c))`. Define

    ||F||_(a,tau) = sup |F(g_t z,p)| |y|^3 |p|^-a,                         (3.1)

the supremum over the same points, with the quotient at `p=0` understood by removable
singularity. Uniform limits of bounded holomorphic quotients make this a Banach space.

**S2* (the previously missing nested Cauchy proof).** Take `w = g_t z` with
`z in T_(tau-delta)(c)`. Let `a_min = min(a_q,a_u,1)` and let `w'` be an inner point
with `|w'-w| < delta a_min/C`. Apply the same flow estimate in reverse time, using
`g_(-t) = g_(2pi-t)`:

    |g_(-t)w' - z| <= C |w'-w| < delta a_min.

Since every coordinate margin at `z` is at least `delta a_min`, `g_(-t)w'` lies in
`T_tau(c)`, and hence `w' in S_tau`. A per-coordinate polydisc of radii
`delta a_min/(sqrt6 C)` fits in this ball; the factor `sqrt6` is absorbed once into the
inner widths. The outer blocks need no flow argument. Shrinking the initial tube so all
these points satisfy J-tube's fixed-domain hypothesis finishes the proof. Thus nested
Cauchy holds on `S_tau`, with inner widths divided by a fixed dimension multiple of `C`.
There is no further `n`- or `d`-dependent loss.

**C/M/P.** Cauchy on the nested polydisc gives, at weight `a`,
`|d_xF| <= ||F|| |p|^a |y|^-3/(delta a_x)` on `S_(tau-delta)`, with the adjusted inner
`a_x`. The mean has norm at most one by definition of `S_tau`. If `AF = 0`, integration
by parts gives `{H0,chi F} = -F`, `A chi F = 0`, and
`||chi F|| <= c_chi ||F||`, `c_chi = pi c_omega = 5pi/3`. Here
`int_0^(2pi)|t-pi|dt = pi^2`, the mean doubles the primitive bound, and
`|omega^-1| <= 5/3`.

**B1/B2.** Applying C once to each factor and summing the six products in each block
proves

    ||{F,G}||_(a+b,tau-delta) <= beta_0 delta^-2 ||F||_a ||G||_b,
    beta_0 = 6 r0^-3 (1/(a_q a_u) + (p*/rho)/(c_m r0^(1/2))).               (3.2)

The surviving powers after multiplication by `|y|^3` are `-3` inner and `-7/2` outer.
Similarly `{rho B,G} = p^3 {J',G}_out` gives

    ||{rho B,G}||_(b+3,tau-delta) <= beta_1 delta^-1 ||G||_b,
    beta_1 = 6 c_J max(1,1/c_m) r0^(-3/2).                                  (3.3)

Both products have surviving power `-3/2`. Explicitly, on `S_sigma`,
`|V'| <= (c2+c_m sigma)|y|^-1/2`. For the `Y'`-derivative, the complex bilinear square,
not the Hermitian norm, gives the sharp denominator:
`|Y'.Y'| >= eta_Y |y|^2`, `eta_Y = 1-2sigma-sigma^2`, while `|Y'| <= (1+sigma)|y|`.
Thus one may take

    c2 = sqrt(2K),   eta_Y = 1-2sigma-sigma^2,
    c_J = max(c2+c_m sigma, K(1+sigma)/eta_Y^(3/2)).                         (3.4)

Thus every constant in (3.1) to (3.4) is explicit and d-free. J-norm from the previous
version is no longer a read join.

## 4. The polynomial majorant norm and the one-time domain budget

Fix `N = max(n,12)`. On functions `Z = sum_(s=6)^(N-1) p^s Z_s(z)`, use the
polynomial majorant norm

    ||Z||_(tau,r) = sum_(s=6)^(N-1) (sup_(S_tau) |Z_s||y|^3) r^(s-6).         (4.1)

It is a Banach norm, and it bounds the requested sup norm:
`|Z(z,p)| <= ||Z||_(tau,r) |y|^-3 |p|^6` for `|p| <= r`. Cauchy in `p` gives the
finite-N equivalence in the other direction. Truncation below `p^N` has norm at most
one. B1/B2 become coefficient estimates: a bracket with `rho B` costs `r^3 beta_1/eta`,
and a bracket with a weight-six function of majorant `Q` costs
`r^6 beta_0 Q/eta^2`, relative to the weight-six majorant norm.

Put `E_0 = H0+rho B-Psibar`, `Psi~ = (1-A)Psi`, so `E = E_0-Psi~` and
`||Psi~|| <= 2M`. Every `W` below will be `chi Z` with `AZ = 0`, hence
`{H0,W} = -Z`. Define

    J_N = floor((N-1)/6),
    k_N = ceil((N-6)/3),   I_N = k_N+1,
    B_N = 2 I_N(J_N+1),    eta_N = tau0/(2 B_N).                              (4.2)

An iterated adjoint of weight at least `6j` is zero modulo `p^N` for `j>J_N`.
If two inputs agree below weight `k`, their outputs in the construction below agree
below weight `k+3`: subtracting `H0` removes the only unweighted term, and the first
remaining bracket is with `rho B`. Thus the increments beginning at weights
`6,9,12,...` terminate after `I_N` evaluations. The chosen `B_N` covers all Lie words
and comparison paths in that finite computation, with total spatial loss
`B_N eta_N = tau0/2`. This is one fixed domain budget, not a sequence of shrinking
`p`-discs.

## 5. Nonempty `K`, the arc margin, and Euclidean coverage

The real set is `K = {a in [7/10,13/10], |b| <= 3/10, |c| <= 3/4,
|Y'| >= 1/16, tau in [d/4,8d]}`. On `K`, `|q| <= 169/100`,
`1/16 <= |y| <= 4 rho K/d`, and `|V'|^2/2 <= K/|y| <= 16K`. The radius bound follows
from the inner Kepler identity `a^2e^2-(r-a)^2 = a(q.u)^2 >= 0`; the outer bounds follow
from `tau >= d/4`.

**A valid point of `K`.** Take `|y| = rho K/(2d)` and `|v|^2 = 2d/rho`, with `v`
perpendicular to `y`. Then `tau = rho(K/|y|-|v|^2/2) = d`, and the family condition
`24d <= rho K` puts `|y|` inside its window. Choose an inner circular orbit with
`a=1`, `b=0` and angular-momentum direction perpendicular to `m = y x v/|y x v|`.
Then `c = k.m = 0`, while `m` is well defined because `y x v != 0`. Hence `K` is
nonempty; neither the old `v=0` program point nor the old mis-scaled markdown point is
used.

**Arc margin.** The arc set `A` has `a in [4/5,6/5]`, `|b| <= 1/5`, `|c| <= 1/2`,
`r in [1/2,3/2]`, `|u| <= 2`, `|s| <= 11/10`, `|Y'| >= 1/8`,
`|V'| <= 4 sqrtK`, `|Y' x V'| >= sqrtK/2`, and `tau in [d/2,13d/2]`.
The estimates in Lemma A of the normal-form-domain leaf give

    c_1 = min( 1/(4 rho(70K+4 sqrtK+1)),
               sqrtK/(64(2 rho K+4 sqrtK+2)) ),
    delta_A = min(1/200, c_1 d).                                            (5.1)

The first line controls `tau`; the second controls `m`, hence `c`. The other blocks
cost only the absolute margin `1/200` (with `1/75` also sufficient for the final `c`
sum). Therefore J-arc's `A` lies in `K` with this explicit complex or real margin.

**Euclidean inclusion.** Let `U_r(K)` be the Hermitian neighbourhood. If `xi` is within
`r` of a centre in `K`, the binding tube inequality is the `V'` one:

    sigma c_m |y|^-1/2 >= sigma c_m sqrt(d/(4 rho K))
                         = [sigma c_m/(2 sqrt(rho K))] sqrt d.

The `Y'`, `q`, and `u` widths are at least `sigma r0`, `sigma a_q`, `sigma a_u`. Put

    c_E = min(sigma c_m/(2 sqrt(rho K)), sigma r0, sigma a_q, sigma a_u).    (5.2)

For every `r <= c_E sqrt d` (and `d <= 1`), `U_r(K)` lies in the Cartesian tube, hence
in its saturation. This proves the Cartesian N0 coverage independently of the refuted
outer-chart forward direction. No claim that the old chart's forward direction survives
is made.

## 6. The direct one-shot fixed point: one generator and one flow

This construction uses neither the stage generators nor CBH. For a polynomial `Z` with
`AZ = 0`, put `W = chi Z`, and define the truncated pullback and residual by

    calE_N(W) = Trunc_(<N) sum_(j=0)^(J_N) (1/j!) ad_W^j E,
    R_N(W) = Trunc_(<N) (calE_N(W)-E_0-{H0,W}),
    calT(Z) = Trunc_(<N) (1-A) R_N(chi Z).                                  (6.1)

If `Z` is a fixed point of `calT`, then (6.1) and `{H0,W} = -Z` give

    calE_N(W)-E_0 = {H0,W}+R_N(W) = A R_N(W).                                (6.2)

Thus the truncated transformed energy is exactly `g`-invariant. This is the homological
equation for all orders below `N`, written once.

**The contraction.** Let `z_* = 4M`, `w_* = c_chi z_*`, and take the closed ball
`||Z||_(tau,r) <= z_*`. Its image `W = chi Z` has majorant at most `w_*`. At `Z=0`,

    calT(0) = -Psi~,   ||calT(0)|| <= 2M = z_*/2.                             (6.3)

For `W` in the ball write `Q(W) = calE_N(W)-H0 = rho B+Q_6(W)`. Every term of `Q_6`
has weight at least six. The homological identity replaces `ad_W H0` by `-Z`; applying
B1/B2 to the finitely many remaining Lie words gives the explicit uniform bound
`||Q_6(W)||_(tau,r) <= Q_N(r)`, where

    Q_N(r) = M+z_*
      + sum_(j=2)^(J_N) (z_*/j!) (beta_0 w_*/eta_N^2)^(j-1) r^(6(j-1))
      + sum_(j=1)^(J_N) (1/j!) [
          (beta_1 w_*/eta_N) (beta_0 w_*/eta_N^2)^(j-1) r^(3+6(j-1))
          + M (beta_0 w_*/eta_N^2)^j r^(6j) ].                              (6.4)

The three lines respectively bound `H0`, `rho B`, and `-Psi` inside the Lie series.
Every coefficient is a finite d-free number, and `Q_N` is a polynomial with nonnegative
coefficients.

For two inputs `Z,Z'` in the ball, put `W_t = W+t(W'-W)`. Differentiating the
truncated Lie series gives the exact identity, modulo `p^N`,

    R_N(W')-R_N(W) = integral_0^1 {Q(W_t),W'-W} dt.                          (6.5)

The ball is convex, so (6.4) applies along it. Since `W'-W = chi(Z'-Z)`, B1/B2, the
factor two from `1-A`, and the path integral of mass one yield

    ||calT(Z')-calT(Z)||_(tau,r) <= L_N(r) ||Z'-Z||_(tau,r),
    L_N(r) = 2 c_chi ( r^3 beta_1/eta_N + r^6 beta_0 Q_N(r)/eta_N^2 ).        (6.6)

No estimate on `H0` is needed in (6.5): it was subtracted from `Q`.

Choose an explicit radius as follows. Put

    S_N = beta_1/eta_N + beta_0 Q_N(1)/eta_N^2,
    r_c = min(1, (4 c_chi S_N)^(-1/3)).                                      (6.7)

For `r <= r_c`, `Q_N(r) <= Q_N(1)` and `r^6 <= r^3`, so `L_N(r) <= 1/2`.
Consequently (6.3) and (6.6) give

    ||calT(Z)|| <= z_*/2 + (1/2)z_* = z_*,

so `calT` maps the ball into itself and is a contraction. Banach's theorem gives a
unique fixed point in the ball. Independently, the weight increment of section 4 shows
that iteration from zero stabilises after at most `I_N` evaluations; the finite domain
budget there covers this computation. The resulting `W_N = chi Z_N` is a polynomial in
`p` of degree `<N`, with

    |W_N(z,p)| <= w_* |y|^-3 |p|^6.                                           (6.8)

**One flow on one explicit disc.** With `delta_F = tau0/4`, the field estimate gives
time-one (and time-minus-one) existence whenever
`4 theta' w_* r^6 <= delta_F^2`. Thus take

    r_f = (delta_F^2/(4 theta' w_*))^(1/6),
    r_0(N) = min(p*, r_c, r_f).                                              (6.9)

This radius is positive and d-free. It is chosen once from the fixed-point majorant;
there is no old induction radius anywhere in the construction. Rotation invariance is
preserved by `A`, `chi`, every bracket, and truncation, so the fixed point is rotation
invariant and `{L,W_N} = 0`. The autonomous flow `Phi_N = phi^1_(W_N)` and its inverse
are holomorphic on the final tube, real for real `p`, canonical for the frozen bracket,
preserve `L`, and have inner displacement `O(p^6)` and outer displacement `O(p^7)`.
Section 5 supplies their Euclidean Cartesian domain.

**The remainder.** Actual ODE pullback and `calE_N(W_N)` have the same Taylor
coefficients below `p^N`, by repeated differentiation along the flow. Hence their
difference `R_tail` is `O(p^N)`, with the same removable-division estimate as in the
induction leaf. Using (6.2), write

    E o Phi_N = E_0 + A R_N(W_N) + R_tail,
    M'_N = A R_N(W_N)+A R_tail,   Z'_N = (1-A)R_tail.                        (6.10)

Then `A M'_N = M'_N`, `A Z'_N = 0`, and `Z'_N = O(p^N) = O(p^n)`. The mean of `R_N`
starts at weight 12: `A Psi~ = 0`, `A{rho B,W} = {rho B,AW} = 0`, and the first
remaining terms are `-A{Psi,W}` and `-A{Z,W}`, both of weight at least 12. Since
`N >= 12`, adding `A R_tail` preserves `M'_N = O(p^12)`. All functions are holomorphic
and real for real `p`.

This is the requested genuine alternative: one fixed-point solve produces all
homological coefficients simultaneously, one polynomial generator produces one flow,
and (6.7) and (6.9) give one explicit final disc. It does not assert a radius uniform
in `N`; `eta_N` and `Q_N` depend on the requested truncation order.

## 7. What happened to G8, and why the direct proof does not need it

The previous version asked for `C,Lambda`, independent of both `d` and `N`, bounding
all CBH coefficients geometrically. The direct fixed point in section 6 removes CBH
and the old stage recursion altogether, so G8 is not a hypothesis of this leaf.

For completeness, the old majorant also could not prove its own `N`-uniform form.
Its recursion has `z_(s+1) = beta_rho c_chi z_s + 2r_s` with `r_s >= 0`,
`beta_rho = 2 beta_1/delta`, and `delta = sigma/(6N)`. Therefore

    z_(s+1) >= A_N z_s,
    A_N = beta_rho c_chi = 12N beta_1 c_chi/sigma = 20 pi N beta_1/sigma,
    g_s = c_chi z_s >= 2M c_chi A_N^(s-6).                                   (7.1)

At `s = N-1` this lower bound grows like `(const*N)^(N-7)`, so the displayed old
majorant admits no `N`-independent geometric `C,Lambda`. This is an obstruction to the
previous proof strategy, not a lower bound on true normal-form coefficients: it does
not estimate cancellations. The direct theorem likewise makes no `N`-uniform claim;
its explicit radius (6.9) is for the fixed order required by H21.

Finally, a single sup norm is not a bounded-bracket Banach algebra, because
differentiation is unbounded on a fixed spatial domain. Section 6 does not pretend
otherwise: it uses the polynomial majorant (4.1) and pays the explicit finite spatial
budget (4.2). The `p`-radius is fixed once, and no infinite shrinking sequence occurs.

## 8. Checks, sorries, and verdict

`uv run chemlean three_bodies/leaves/h4-k1-data-majorant-data.chem.py` exits 0 and
prints `not finished (15 theorems; resting 1 on sorry)`. The other 14 theorems pass in
exact rational arithmetic. `uv run chemlean --sorries ...` lists the four gaps below.
The checks cover the branch constant `882`, Cauchy exponents and
`p`-disc radii, d-free bracket constants, the corrected nonempty point with nonzero
outer angular momentum, the explicit margins `c_1,c_E`, multinomial counts, fixed-point
weight increments and domain loss, contraction and flow thresholds, the `N`-slope in
(7.1), and the S4a ledger `beta_0(chart)=9`, `beta_1(chart)=0`, `b_0=36`.
No float run is used.

The program's named sorries are exactly:

1. **J-H**: the physical interaction formula and scaled bracket/chart identities (read).
2. **J-tube**: the periodic holomorphic Kepler flow, its distortion bound `C`, and the
   `omega` band (read); S2* and all subsequent norm lemmas are proved here.
3. **J-arc**: the exact arc lies in `A` (read); the margin from `A` to `K` is explicit.
4. **T**: the textbook complex-analysis and ODE facts listed in section 0.

**Verdict: proved-conditional, not strictly closed.** D1-D3, all higher and mixed
derivatives, reality, d-free constants, saturated nesting, nonemptiness, arc and
Euclidean coverage, and the fixed-order one-flow theorem are shown on those four named
inputs. There is no G8 sorry, no CBH reduction, and no inherited induction radius.
A second agent has not checked this new argument, the chart constants
`C_F,C_I,sigma_F,sigma_I` remain outside this Cartesian proof, and the stronger
`N`-uniform growth assertion is neither proved nor needed. These facts prevent strict
closure; none is hidden by a weaker claim.
