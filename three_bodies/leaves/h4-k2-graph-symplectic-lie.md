# h4-k2-graph-symplectic-lie. A symplectic Lie normal form with exact zero action drift

Round 3 leaf, kind new-math. It serves the k2-graph core and
[r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md).
Program: [h4-k2-graph-symplectic-lie.chem.py](h4-k2-graph-symplectic-lie.chem.py).

**Status: proved-conditional. Strict closure: no.**

This pass changes the proof, not the target. It makes four corrections to the preceding version.

1. The old fixed-tube iteration is not a valid Cauchy induction. Every composition needs domain
   room. The repair below uses the summable losses `delta_j = rho/(4(j+1)^2)`. Their sum is less
   than `rho/2`, while the polynomial Cauchy loss at step `j` is dominated by the geometric gain.
   Thus `n ~ p^-3` still gives `exp(-c0/p^3)`; there is no loss depending on `n`.
2. The raw Hamiltonian `(H-E) f/(1+delta_l/n)` generates the chi clock, not the lambda clock. Its
   fast derivative is `H/R^2` on the energy level and has no mass-only positive lower bound. The
   Lie theorem is instead applied to the Poincare Hamiltonian `K=(H-E)/H_t`. On `{H=E}` its flow
   is the physical flow with `lambda'=1`, so it has exactly the same first return map. This is not
   a change of target.
3. MOD-est is proved, not left open. The cofactors contain `Df` and `D^2 f`, never `Df/f`. The
   previous worry came from dividing by `f` at a shifted point. No such division occurs.
4. The two-section comparison is proved from the triangular tau-clock system. Its full relative
   `C^5` loss is `d^(-15/2)`, improving the conservative read value `d^(-17/2)`. The extra old
   factor `d^-1` belongs only to the action row, not to the longitude row.

The abstract Lie theorem, exact zero normal-form drift, module recursion and comparison are shown
below. The application still has four named inputs: CH-lie, P-HAM, J-graph and J-twist. The full
range `exp(-a/p^3) <= d <= d0` is kept.

## Sources, and what was read

- [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md),
  [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md),
  [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md),
  [r3-k2-graph-faa-di-bruno-exponent-improvement](r3-k2-graph-faa-di-bruno-exponent-improvement.md),
  [r3-k2-graph-twist-size-five-derivatives](r3-k2-graph-twist-size-five-derivatives.md): **read
  in full**. E1 to E3, the graph and twist inputs, and `q=4` come from these leaves. The exponent
  arithmetic is redone here with the sharper comparison loss.
- [r2-g2-one-frequency-averaging-explicit](r2-g2-one-frequency-averaging-explicit.md),
  [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md),
  [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md): **read in full**.
  The periodic primitive, the lambda and tau clocks, the conic estimate and the module algebra are
  checked here rather than accepted as a finished Lie proof.
- Notes [95](../notes/95-b-forced-pair.md), [183](../notes/183-b-polar-torque.md) and
  [185](../notes/185-b-shrinking-band.md), and [h42-exact-reduced-return](h42-exact-reduced-return.md):
  **read in full**. Note 95 supplies the physical Hamiltonian; note 183 supplies the one-fast-angle
  normal-form setting; note 185 supplies the centred action and the two sections. Their open
  dynamical identifications are not promoted to proofs here.
- [LEAF_B.md](../../LEAF_B.md), [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md) and
  [H-ROUND3.md](H-ROUND3.md): **read**.
- Neishtadt 1984, Arnold-Kozlov-Neishtadt and note 52: **not read**. Nothing rests on them.
  Cauchy estimates, Taylor with integral remainder, Gronwall, variation of parameters and
  `sum k^-2 = pi^2/6` are standard and the uses are written inline.

**Joins made only by reading.** CH-lie, P-HAM, J-graph and J-twist, stated precisely in section 9.
There is no longer a MOD-est or J-loss join.

## 1. Hypotheses and corrected statement

Use canonical coordinates `(lambda,t,q,p)`, where `lambda` is the inner mean longitude, `t` its
centred action, and `(q,p)` are the remaining slow canonical pairs. For `s>0`, let `D_s` be the
complex tube of width `s` about the real band in all these variables, with `lambda` on the complex
`2 pi`-cylinder. Constants called mass-only may depend on the masses and `rho`, but not on `d,p,n`.

**CH-lie (the open analytic input).** There are mass-only `rho,c_*,c^*,C` such that for every
`0<d<=d0` the following hold on `D_rho`. The Poincare Hamiltonian `K` is holomorphic, real on the
real set and `2 pi`-periodic in `lambda`. Put `K_0=<K>_lambda` and `P=K-K_0`. Then

    |P| <= mu,              mu = C_T p^3,
    c_* <= |d_t K_0| <= c^*,

and the slow field is one-fast-frequency: the derivatives of `K_0` in the slow `(q,p)` variables
are at most `C mu`. Moreover `f` is lambda-free, `|f| <= C_f p^3`, `P=f Phat`, those slow
derivatives of `K_0` are `f`-multiples, and `f,Phat` and all fixed-order cofactors used below have
mass-only bounds on `D_rho`. In particular `f,Df,D^2 f` are bounded there; no lower bound on
`|f|` is assumed on the complex tube.

This is the lambda-clock strengthening of CH-lambda, including the one-fast-frequency and module
clauses. It remains a `sorry`; section 9 separates its known and unproved parts.

**Theorem A (symplectic Lie normal form).** Assume CH-lie. There are mass-only `q in (0,1)` and
`p_1>0` such that, for `p<p_1` and every `n`, there are Hamiltonian time-one maps
`phi_j:D_{j+1}->D_j`, `0<=j<n`, with `D_j=D_{rho_j}`, `rho_j>rho/2`, and
`Phi_n=phi_0 o ... o phi_{n-1}:D_n->D_rho`, canonical and real on the real set, such that

    K o Phi_n = K_nf,n + R_n,       d_lambda K_nf,n = 0,
    |R_n| <= mu q^n,                ||R_n||_{C^k} <= C_k mu q^n,
    ||Phi_n-id||_{C^k} <= C_k mu

on a fixed smaller tube, for each fixed `k`. The `C^k` constants are mass-only. The inverse chart
has the same form of bound. Every `R_n` is an `f`-multiple with a mass-only cofactor bound.

The requested d-free `C^9` estimate is in these lambda-clock coordinates. After the relative
rescaling `j=t/d`, the `C^0` action displacement is `O(mu/d)`, while every positive
`j`-derivative gains a factor `d` and remains d-free. Theorem C includes this single `d^-1`;
it is not hidden or counted again.

**Theorem B (exact zero normal-form drift).** The normal-form Hamiltonian flow has `t'=0`
identically. On the graph supplied by J-graph its reduced return is exactly

    G_NF(lambda,j) = (lambda + omega_0(j),j).

**Theorem C (two-section comparison).** Assume CH-lie and P-HAM. On the two sections `theta=0`
and `theta=pi`, the real and normal return maps, written in `(lambda,j=t/d,z)`, satisfy

    ||G_real-G_NF||_{C^5} <= C p^-m d^(-15/2) exp(-c0/p^3).

The same bound holds after patching the two sections. Here `m` is fixed and mass-only. At `C^1`
the loss is `d^(-7/2)`; the action row alone loses only `d^-1` at `C^0` and gains, not loses, a
factor for each positive `j`-derivative.

**Corollary D (exponential range).** For `n=floor(kappa/p^3)` with mass-only `kappa`, one can
choose mass-only `c0>0` so that `|R_n|<=C p^3 exp(-c0/p^3)`. Thus Theorem C holds throughout
`exp(-a/p^3)<=d<=d0`; no floor `d>=p^s` is introduced.

## 2. Poincare normalization: which Hamiltonian is averaged

Let `H` be the physical Hamiltonian and `H_t=dH/dt`. On `{H=E}`, for `K=(H-E)/H_t`,

    dK = dH/H_t,       X_K = (1/H_t) X_H,       lambda' = H_t/H_t = 1.

So the `K`-flow is the lambda-clock reparameterization of the physical flow and has the same
return map to a transverse section. For the raw `K_raw=(H-E)g`, `g=f/(1+delta_l/n)`, the same
calculation gives `X_{K_raw}=g X_H=g H_t X_K`. Its lambda rate on the energy level is

    g H_t = f n(a) = H/R^2.

This is the chi clock. In particular the old hypothesis `c_*<=d_t<K_raw>` with mass-only `c_*`
is false in the required small-`d` regime. The repair is to average `K`, not to assign `K_raw` a
fictitious frequency bound. Since `g H_t>0`, both Hamiltonians have the same oriented energy-level
orbits and return map. This proves the formal part of P-HAM. The construction of the canonical
reduced coordinates, positivity and transversality on the whole band remain in P-HAM.

## 3. One Lie step, including the slow brackets

Write `<g>` for the lambda-mean and let `I g` be the zero-mean periodic primitive:

    (I g)(lambda) = (1/2pi) integral_0^{2pi} (s-pi) g(lambda+s) ds,
    d_lambda I g = g-<g>,       <I g>=0,       |I g| <= (pi/2) sup|g|.

Real shifts lose no angular width. At a step write `K=K_0+P`, `<P>=0`, and define

    chi = -(I P)/(d_t K_0).

Then `d_lambda chi=-P/(d_t K_0)`. In all the canonical pairs,

    {chi,K_0}+P = S := sum_slow (chi_q K_0_p - chi_p K_0_q).

The old draft suppressed `S` by assuming `K_0=K_0(t)`. CH-lie's one-fast-frequency clause is the
correct hypothesis: `D_chi=O(mu/delta)` and the slow derivatives of `K_0` are `O(mu)`, so
`S=O(mu^2/delta)`. It is second order, not an uncancelled first-order term.

Let `phi^s` be the flow of `chi`. Taylor's formula with integral remainder gives

    K o phi^1 = K_0 + Q,
    Q = S + {chi,P} + integral_0^1 (1-s) {chi,{chi,K}} o phi^s ds.

Split each margin `delta` into four equal margins. On `D-delta`, Cauchy gives
`|D chi|<=C mu/delta`, `|D^2 chi|<=C mu/delta^2` and `|DP|<=C mu/delta`. Hence

    |Q| <= A mu^2/delta^2.

If `A mu/delta^2` is sufficiently small, the time-one flow moves by at most `delta/4`, all the
Taylor paths stay in the intermediate tube, and `phi:D-delta->D` is canonical. Put
`!K_0=K_0+<Q>` and `!P=Q-<Q>`. Then

    |!P| <= 2A mu^2/delta^2,       |!K_0-K_0| <= A mu^2/delta^2.

After one further Cauchy margin, the derivative of the mean correction is at most
`A mu^2/delta^3`. All occurrences of `A` are enlarged finitely many times to include dimension,
the primitive constant and `c_*`; this changes no exponent.

## 4. Summable shrinking, not a fixed-tube induction

Take `q=1/2` (any fixed `q<1` works) and

    delta_j = rho/(4(j+1)^2),       rho_j = rho - sum_{i<j} delta_i.

Since `sum_{k>=1}k^-2=pi^2/6<2`, the total loss is below `rho/2`. Suppose `mu_j<=mu q^j`.
Section 3, with `delta_j` in place of `delta`, gives

    mu_{j+1} <= A mu_j^2/delta_j^2
             = [16 A rho^-2 mu_j (j+1)^4] mu_j.

The sequences `(j+1)^4 q^j` and `(j+1)^6 q^(2j)` are bounded; this follows by the ratio test,
and in the first case the maximum is `81/2`. Therefore a mass-only smallness condition on `mu`
implies

    16 A rho^-2 mu (j+1)^4 q^j <= q

for every `j`. Induction gives `mu_j<=mu q^j` and `mu_{j+1}<=q mu_j`. The same smallness gives
the flow side condition. The accumulated derivative of the mean corrections is at most a fixed
multiple of

    mu^2 sum_j q^(2j)(j+1)^6,

so `c_*<=|d_t K_{0,j}|<=c^*` and the slow-gradient hypothesis persist after replacing `c_*` by
`c_*/2` and enlarging `C` once. There is no circular dependence on `n`.

For the charts, Cauchy and the flow estimate give

    |phi_j-id| <= C mu_j/delta_j,       ||D phi_j-I|| <= C mu_j/delta_j^2.

The second terms have a finite sum. Products of `D phi_j` therefore have a uniform bound.
Since `Phi_{j+1}=Phi_j o phi_j`,

    |Phi_{j+1}-Phi_j| <= C mu_j/delta_j,

whose sum is `O(mu)`. Thus `Phi_n-id` is uniformly `O(mu)` on the common tube of width `rho/2`.
Cauchy on a further fixed margin proves every fixed `C^k` bound. Holomorphic dependence also
gives complex-neighbourhood control for the remainder. Every finite chart is exactly canonical
because it is a composition of Hamiltonian flows; its inverse is the reverse composition.

Finally choose `n=floor(kappa/p^3)`. For small `p`,

    q^n <= exp(-(c0/log(1/q)) (n+1) log(1/q)) <= exp(-c0/p^3)

with `c0=(kappa/2) log(1/q)`, after enlarging the outer constant once. This proves Theorem A and
Corollary D with mass-only `q,c0` and a final analytic tube independent of `n,d`.

## 5. Exact zero drift and the module recursion

Theorem B is immediate but exact: `K_nf,n` is lambda-free, so in canonical coordinates

    lambda' = d_t K_nf,n,       t' = -d_lambda K_nf,n = 0.

No averaging error or area-preservation argument is involved. The normal form cannot have the
constant nonzero flux of the decision leaf's counter-model.

For the module, inductively suppose `P=f phat`, `chi=f what` and the slow derivatives of `K_0`
are `f`-multiples. The homological formula preserves this because `f` and `d_t K_0` are
lambda-free. The Poisson identity is

    {f A,f B}=f( f{A,B}+A{f,B}+B{A,f} ).                                      (1)

The slow residual `S` is an `f`-multiple by the same product rule. Taylor composition preserves
it by the exact identity

    f(x+f(x)w)-f(x) = f(x) integral_0^1 Df(x+s f(x)w).w ds.                    (2)

Only `Df` on the original d-free tube appears on the right. The second-order difference similarly
uses `D^2 f`. No factor `1/f(x+f w)` and no `Df/f` occurs. Equation (2) is the point the previous
version missed. Consequently every `Q`, mean correction and remainder is an `f`-multiple, and its
cofactor obeys the same Cauchy recursion with a larger mass-only `A`. This is MOD-est, proved
from CH-lie. If `f` had only a `d`-dependent tube or derivative bounds, the failure would be in
CH-lie, not in a hidden division by `f`.

## 6. Triangular tau-clock comparison

After the Lie chart, normalize the fast row of both the real and normal lambda-clock fields to
one. This positive orbit reparameterization does not change either return map. Put
`d tau=f d lambda` and write `x=(t,theta,z)`. The module gives

    lambda' = 1/f(x),
    x' = F_n(x) + Rhat_n(lambda,x)        (real),
    lambda' = 1/f(x),
    x' = F_n(x)                            (normal),

with `F_n` lambda-free and `Rhat_n` having all derivatives through the required finite order
bounded by `C exp(-c0/p^3)` on a d-free tube. The `t` row of `F_n` is exactly zero. The theta row
is bounded above and below by mass-only positive constants, so both section return times have
`tau`-length `O(1)`.

The system is triangular in the useful direction: the normal slow field does not depend on
`lambda`, and the real-minus-normal forcing is simply bounded. One does **not** insert the large
longitude error into a Gronwall exponent. For the slow variables,

    |delta x'| <= L |delta x| + 2 sup|Rhat_n|.

Gronwall over `O(1)` time proves the `C^0` slow error. Its variational equations have the same
form: lambda derivatives occur only multiplied by derivatives of `Rhat_n`, hence are part of the
small forcing. Induction on derivative order gives every fixed-order slow variation with d-free
constants. The return-time equations are transverse with d-free denominators, so their errors
have the same bounds.

The longitude is forced after the slow problem is solved. At `C^0`,

    delta lambda = integral (1/f(x_real)-1/f(x_normal)) dtau.

For derivative order `r`, Faa di Bruno gives terms containing at least one slow-error factor and
at most `r+1` slow derivatives of `1/f`. Therefore

    ||delta lambda||_{C^r} <= C p^-m d^(-5/2-r) ||Rhat_n||_{C^{r+1}}.           (3)

Section 7 proves the integral behind (3). Evaluating at the two slightly different return times
adds only the weaker losses `d^(-2-r)`. The estimate is identical at `theta=0` and `theta=pi`;
each segment has at most one apocentre, and composing the two segment estimates changes only the
constant. Transport through the exact Lie chart and its inverse is d-free in `C^5`.

## 7. The apocentre integral and the sharp relative loss

Write `u=1+e cos psi`. On the band `nu:=1-e>=c d` and `e` is bounded away from zero. With
`y=psi-pi`,

    u = nu + e(1-cos y) >= c(d+y^2)

near apocentre, and `u` is bounded below away from apocentre. Also `1/f=p^-3 A_0 u^-2`, where
`A_0` and its fixed-order derivatives are mass-only. Since `D^j u=O(1)`,

    |D_x^j(1/f)| <= C_j p^-3 u^(-2-j).

On either section arc, `d tau` is comparable to `dy`. For `j>=2`, the exact scaling `y=sqrt(d)s`
gives

    integral (d+y^2)^(-j) dy = d^(1/2-j) integral (1+s^2)^(-j) ds.               (4)

Taking `j=r+3` proves the loss in (3): `d^(1/2-(r+3))=d^(-5/2-r)`.

Now set `j=t/d`. For the action row, `e_j=e_t/d`, while `d/dj=d d/dt`. Hence its `C^0` loss is
`d^-1` and every positive `j`-derivative returns one power of `d`. For the longitude row, a
multi-index with `l` derivatives in `j` and total order `r` has loss at most
`d^l d^(-5/2-r)` in the notation above; the worst case is `l=0`. Thus at exact order `r` its loss
is `d^(-5/2-r)`. Taking the maximum over orders `0<=r<=5` gives `d^(-15/2)`, not `d^(-17/2)`.
The old extra `d^-1` would multiply the longitude row by an action-unit conversion that it does
not undergo. Theorem C follows. At `C^1` the full loss is `d^(-7/2)`.

## 8. What the parent receives

Let `y=p^-3` and absorb every fixed `p`-power into a slightly smaller positive rate. Theorem C
then gives

    ||e||_{C^5} <= C exp(-(c0-15a/2)y) =: C exp(-beta y),
    beta = c0-15a/2.

The `q=4` composition leaf and J-twist give

    ||phi||_{C^4} <= C_4 M_tw^4 ||e||_{C^5},
    M_tw <= C p^-3 d^(-3/2),

so the net exponent is `beta-6a`. Smallness therefore follows from

    c0 > 27a/2.                                                               (5)

If `a=c0/N`, (5) is `N>27/2`; the H6 value `N=B+J+11>=18` satisfies it. For the `C^1` route, the
absolute error needs `c0>7a/2`; the older twist-times-error test needs `c0>5a`. Both are weaker
than (5). Nothing in this arithmetic restricts `d` to a power of `p`.

E1 is Theorem A plus Corollary D. E2 is Theorem B, exactly. E3 is Theorem C with `q=15/2`.
Consequently the older conservative `d^(-17/2)` comparison and its `c0>29a/2` threshold also
hold a fortiori on `0<d<=1`; no downstream leaf that still uses that weaker ledger is broken.
The remaining parent inputs are the invariant graph and centred twist, not a lambda-free drift
assumption and not MOD-est.

## 9. The four open inputs, and strict verdict

1. **CH-lie** (`the_d_free_analytic_tube_and_the_bounds`). The arc-field leaf gives explicit
   reasons for the d-free tide strip: `u^2` cancels the dangerous denominator in the tide. It does
   not finish CH_strip, CH_rates or CH_p_analytic, nor the full polydisc around the enlarged real
   band. This leaf additionally needs the Poincare Hamiltonian's one-fast-frequency decomposition
   and module bounds. These are genuine analytic inputs, not proved by the Lie recursion.
2. **P-HAM** (`the_poincare_identification_on_the_level_set`). Section 2 proves the Hamiltonian
   identity. What is read is the construction of the global reduced canonical coordinates, the
   identification of centred `t`, and positivity/transversality of the two sections over one
   circuit. Notes 95, 183, 185 and h42 were read; their unproved dynamical assertions are not
   silently adopted as shown facts.
3. **J-graph** (`the_d_uniform_invariant_graph`). The d-uniform invariant graph, including
   `N>=max(M+7,J+65)`, is independent work in k3/k4 and is not supplied here.
4. **J-twist** (`the_centred_twist_and_its_five_derivatives`). The centred formula and five
   derivatives, including the pole-free remainder, remain an independent input.

The previous sorries MOD-est and J-loss are removed because sections 5 to 7 prove them from
CH-lie and P-HAM. The textbook exponential-versus-power step is also shown: for fixed `N`,
`exp(y)>=y^N/N!`, so any fixed power of `p` is absorbed by a strictly smaller positive exponential
rate.

**Strict closure: no.** CH-lie and P-HAM still block the real normal form, and J-graph/J-twist
block the parent application. No second agent has checked this revised argument. Conditional
progress is not closure. No claim is made that the raw chi-clock Hamiltonian has a d-free fast
frequency, that the real map has zero remainder, or that a float computation proves an estimate.

## 10. Program and checks

The program checks the Poincare/raw-clock distinction, the slow-bracket homological identity, the
Taylor coefficient, the module identities including (2) in a polynomial model, the summable-width
and geometric-gain scalar conditions, exact zero drift, the apocentre exponent, the `j`-scaling,
and the new thresholds `15/2`, `27/2` and `7/2`.

    uv run chemlean three_bodies/leaves/h4-k2-graph-symplectic-lie.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-symplectic-lie.chem.py

Exact outputs are recorded in the workflow result. No ruff, pytest or full-repo check was run, as
instructed. No float run is used as proof.
