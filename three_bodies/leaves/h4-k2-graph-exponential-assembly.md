# h4-k2-graph-exponential-assembly. Exponential shear chart by the symplectic lambda clock

Round 4 leaf, kind new-math and reduction. It serves k2-graph of subtree H of
[LEAF_B.md](../../LEAF_B.md) (H6, H64). Program:
[h4-k2-graph-exponential-assembly.chem.py](h4-k2-graph-exponential-assembly.chem.py).

**Verdict: proved-conditional. Strictly closed: no.** This pass does more than repeat the old
reduction to E1, E2 and E3. It proves those three statements from two named dynamical inputs,
CH-lambda and P-HAM, by an exact symplectic Lie normal form and a return comparison in the tau
clock. It also sharpens the comparison loss from `d^(-17/2)` to `d^(-5/2)`. Consequently the
`q = 4` condition improves from `a < 2 c0/29` to **`a < 2 c0/17`**. The original, weaker
`17/2` estimate follows a fortiori, and its threshold also remains satisfied at `N_H>=18`.

Two corrections to the round-4 siblings are essential.

* The return-comparison sibling bounds Gronwall over a lambda circuit of length at most `2 pi`.
  In the lambda clock an outer circuit has lambda-length comparable to the twist,
  `p^(-3) d^(-3/2)`, not `2 pi`. Used literally, that argument has a factor
  `exp(C d^(-3/2))`. Section 4 below uses `d tau = f d lambda`, whose circuit length is d-free,
  and thereby proves the required estimate without that factor.
* The graph-transform sibling's last transport step claims an `O(E_N)` correction from a
  Neumann series whose graph operator has gap `kappa p^5`. That estimate is not justified: the
  natural bound is `O(p^(-5) E_N)`, and the differentiated transport still has to be proved.
  This is a proof gap, not a counterexample to the graph. I therefore do **not** claim the
  d-uniform invariant graph. It remains the named input H-graph and the obstruction to
  `S4(EXCL)`.

The shear claims (a) to (d) are proved on the full range
`exp(-a/p^3) <= d <= d0`, with `p0` independent of `d`, given the named inputs. No polynomial
cutoff `d >= p^s` is introduced.

## Sources, and what was read

| Source | Status |
|---|---|
| [LEAF_B.md](../../LEAF_B.md), sections H, H6, H7 | **read** |
| [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md), [H-ROUND3.md](H-ROUND3.md) | **read in full** |
| [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md) | **read in full** |
| [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) | **read in full** |
| [r3-k2-graph-hyperbolic-m-ends-d-range-check](r3-k2-graph-hyperbolic-m-ends-d-range-check.md) | **read in full** |
| [r3-k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md) | **read in full** |
| [r3-k2-graph-faa-di-bruno-exponent-improvement](r3-k2-graph-faa-di-bruno-exponent-improvement.md) | **read in full** |
| [r3-k2-graph-twist-size-five-derivatives](r3-k2-graph-twist-size-five-derivatives.md) | **read** |
| [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md) | **read** |
| [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md) | **read in full** |
| [r2-g3-exact-return-on-graph-loops](r2-g3-exact-return-on-graph-loops.md) | **read in full**; not used on this route |
| [h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md) | **read in full** |
| [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md) | **read in full** |
| [h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md) | **read in full**; lambda-length error corrected here |
| [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) | **read in full**; transport gap recorded here |
| [h4-k2-graph-exact-twist-ratio](h4-k2-graph-exact-twist-ratio.md) | **read in full** |
| [h4-k2-graph-absolute-assembly](h4-k2-graph-absolute-assembly.md) | **read in full** |
| [note 185](../notes/185-b-shrinking-band.md), sections 1 to 7 | **read in full** |
| note 184 | **quoted through leaves, not read directly** |
| notes 52, 89, 95, 183; Neishtadt; Arnold-Kozlov-Neishtadt | **not read**; no result rests on them outside named joins |
| Herman's theorem | **not read**; only a fixed threshold `eps_H` is used |

All analytic arguments below are hand proofs. Chemlean checks scalar algebra, not derivatives,
integrals, Lie series or the dynamics. No float run is used.

## 1. Statement and the remaining inputs

Fix the masses. Put `y = p^(-3)`, `0 < d0 <= 1`, and

    exp(-a y) <= d <= d0,       a = c0/N_H,       N_H >= 18,
    q_RC = 5/2,                 beta_RC = c0 - q_RC a = c0 - 5a/2.

The chart is `U = S^1 x I0`, `I0 = {|j-7/2| <= 2/5}`, with

    G(lambda,j) = (lambda + omega0(j) + e1, j + e2),
    r = omega0 + e1 - n - gamma0,       Psi = (lambda,r),
    N = ||e1||_C1 + ||e2||_C1,           M_tw = max_{k<=5} sup |omega0^(k)|,
    F = omega0(j+e2)-omega0(j)+e1(G)-e1, phi = F o Psi^(-1).

The remaining inputs are exactly these.

* **CH-lambda (open FT).** The lambda-clock data `f,Ghat` are holomorphic, real and periodic on
  a full polydisc of mass-only width about the real band; `f` is lambda-free,
  `|f| <= C_f p^3`, `|Ghat| <= g0`, and the theta component of its mean is `1+O(p^3)`. All fixed
  Cauchy norms are d-free. The lambda-tube leaf proves the `f` part; the field-tameness part FT
  of `Ghat` is open.
* **P-HAM (read join).** The Poincare Hamiltonian on `{H=E}` gives the same section return as
  the lambda-clock flow. On the reduced cylinder it has `K=K0(t)+K1(lambda,t)`, with
  `c_* <= K0' <= c^*`, `|K1| <= mu = C_T p^3`, and mass-only analytic widths and frequency
  bounds. The reduction and this decomposition are read through the Poincare and h42 leaves.
* **TW-data (read joins).** SLOW, N185-4 and ETA_SMOOTH of the exact-twist-ratio leaf, in their
  d-free `C^5` forms. They are the pointwise slow-field, energy-root and longitude-rate inputs.
* **H-graph (open).** A `C^5` d-uniform invariant graph, including I3: its `C^5` derivative
  bounds in `j` are d-free. This supplies the domain of `G` and the composition in the twist
  estimate. It is not supplied by the chart algebra and remains open for `S4(EXCL)`.
* **J-q4 and CHART (hand proofs read).** The proved shear chart (a)-(c), and
  `||phi||_C4 <= C4 M_tw^4 ||e||_C5` from the `q=4` Faa-di-Bruno leaf.
* **Herman threshold.** A fixed `eps_H > 0`; only `W^(3,2) <= C C^3 <= C C^4` is used.

**Conclusion.** Given these inputs there is `p0`, independent of `d`, such that for `p<p0` and
every `d` in the range:

    ||e||_C5 <= C_e p^(-3) exp(-beta_RC y),
    M_tw N <= 1/12,       N <= 1/100,       ||e||_C5 <= 1/100,
    C4 M_tw^4 ||e||_C5 <= eps_H,

and claims (a)-(d) hold on `|r|<=2`, with preimage
`|j-7/2|<=251/1000`. The sufficient condition is `beta_RC>6a`, equivalently `a<2c0/17`;
the H6 cutoff meets it.

## 2. The symplectic Lie normal form: E1 and E2

### 2.1 One canonical step

After taking the lambda mean, write `K=K0(t)+K1(lambda,t)` with `<K1>=0`, `|K1|<=mu`, and
`c=K0' >= c_*>0`. Define the periodic zero-mean primitive

    chi(lambda,t) = -(1/c(t)) integral_0^lambda K1(s,t) ds.

Then `chi_lambda=-K1/c` and `{chi,K0}=-K1`. The time-one flow of `chi` is canonical. Its Lie
series gives

    K o Phi = K + {chi,K} + (1/2){chi,{chi,K}} + ... .

The first-order oscillation cancels exactly. Every remaining term contains at least two
factors `K1` or two brackets of its primitive. Cauchy estimates on a polydisc of width `rho`
therefore give, for a constant `C` depending only on the dimension,

    K o Phi = K0 + <correction> + R,       |R| <= C mu^2/(c_* rho^2),
    |Phi-id|_t <= C mu/c_*,                |Phi-id|_lambda <= C mu/(c_* rho).

CH-lambda supplies d-free Cauchy bounds on `f` and all cofactors. In particular the Poisson
identity

    {fA,fB}=f( f{A,B}+A{f,B}+B{A,f} )

keeps every correction in the `f`-module; no division by `f` or by `Df/f` is used. The
first-order and second-order cofactor expressions and their explicit d-free bounds are those
written out in section 4 of the nf-chart-bounds leaf. Thus the Lie ratio is
`eta = C1 mu/(c_* rho^2)`, with a mass-only constant.

### 2.2 Iteration and exponential rate

Iterate on a fixed final tube, with the total displacement chosen below half the initial
margin. At step `j`, `mu_(j+1) <= eta mu_j`; the mean correction has `t`-derivative at most
`C mu_j/rho`, whose geometric sum is small compared with `c_*`. Hence the frequency hypothesis
persists. The total displacement and every fixed Cauchy norm are bounded by the geometric sum
of the first-step bounds. This uses a fixed domain loss, not a loss growing with `n`.

After `n` steps,

    K o Phi_n = K_nf(t) + R_n,       |R_n| <= 2 mu eta^n,
    Phi_n canonical,                ||Phi_n-id||_Ck <= C_k rho^(-k) mu.

Here `K_nf` is exactly lambda-free. Since `mu=C_T p^3`, write `eta=theta p^3`. Choose
`n=floor(c0/p^3)`. For sufficiently small `p`, the elementary logarithm estimate in the
symplectic-lie leaf gives `n log(1/eta) >= c0/p^3`. Hence

    |R_n| <= C p^3 exp(-c0 y),        c0 mass-only.                  (E1)

This replaces the open Newton/AVG route. MOD-est is not an extra premise here: CH-lambda and
the displayed cofactor recursion supply it.

### 2.3 Exact zero action drift

Hamilton's equations for `K_nf(t)` are

    lambda' = K_nf'(t) = omega(t),    t' = -d K_nf/d lambda = 0.

The second identity is exact. The normal-form return map is consequently

    G_NF(lambda,j) = (lambda + omega0(j),j).                         (E2)

Area preservation alone would allow a constant action drift; the autonomous lambda-free
Hamiltonian excludes it. J-flux is not used.

## 3. The tau-clock field comparison

Write the transformed real and normal fields as

    lambda'=1, x'=f(Fhat(x)+Rhat(lambda,x)),
    lambda'=1, x'=f Fhat(x),

respectively, where `Fhat` is lambda-free and CH-lambda gives d-free bounds. By (E1) and the
`f`-module estimate,

    ||Rhat||_C5 <= C exp(-c0 y).                                     (3.1)

Now put `d tau = f(x) d lambda`. Both systems become

    d lambda/d tau = 1/f(x),       dx/d tau = Fhat(x)+Rhat(lambda,x),
    d lambda/d tau = 1/f(xbar),    dxbar/d tau = Fhat(xbar).          (3.2)

The theta row gives `d theta/d tau = Fhat^theta+Rhat^theta`, respectively `Fhat^theta`, both
near `1`. Thus one outer circuit has tau-length at most a mass-only constant. Gronwall and
Cauchy on a smaller fixed initial-data tube give

    ||x-xbar||_C5 <= C ||Rhat||_C5,                                   (3.3)

with `C` free of `d`. There is no lambda-circuit Gronwall factor.

**Orbit containment.** The normal form has `t'=0`, hence `t` is fixed along its tau orbit. While
the real orbit remains in the tube, (3.3) bounds its action error by `C||Rhat||`. At the floor,
`||Rhat||/d <= C exp(-(c0-a)y) -> 0`; the threshold below implies `c0>a`. A continuation
argument therefore keeps the real orbit in the band for the whole circuit. This proves
ORBIT-IN-X as part of the comparison, not as an extra assumption.

For the action row `e2=delta t/d`, the identity `d/dj=d d/dt` gives

    ||e2||_C5(lambda,j) <= C d^(-1)||Rhat||_C5.                       (3.4)

Positive `j`-derivatives gain a factor `d`, so the worst term is the value.

## 4. The return-time row and the sharper loss

Let `T,T0` be the tau return times. Changing the integration variable to theta in (3.2) gives
the lambda advances

    Lambda  = integral [ f(x)(Fhat^theta(x)+Rhat^theta) ]^(-1) d theta,
    Lambda0 = integral [ f(xbar) Fhat^theta(xbar) ]^(-1) d theta.      (4.1)

The denominator difference contributes exactly

    1/(f(F+R))-1/(fF) = -R/(fF(F+R)),        F=Fhat^theta, R=Rhat^theta.

Since `f >= c p^3 u^2`, `F>=1/2`, and `u=1+e cos(theta-phi)`, this part is bounded by

    C p^(-3)||Rhat|| integral u^(-2)d theta.                           (4.2)

The part from `x-xbar` uses (3.3) and a derivative of `1/(fF)`, and is bounded by

    C p^(-3)||Rhat|| integral u^(-3)d theta.                           (4.3)

Near apocentre, `u >= c(d+s^2)` after a regular angular coordinate change; elsewhere `u` has a
d-free positive lower bound. For every integer `k>=1`,

    integral (d+s^2)^(-k) ds <= C_k d^(1/2-k),                         (4.4)

by splitting at `|s|=sqrt(d)` and scaling the inner integral. Thus (4.2) costs `d^(-3/2)` and
(4.3) costs `d^(-5/2)`.

The same computation after `m` differentiations in `t` costs `d^(-5/2-m)`. A `j`-derivative
multiplies by `d`; lambda derivatives are controlled by CH-lambda and (3.3) without a new
`d`. Therefore, for every mixed derivative through order five,

    ||e1||_C5(lambda,j) <= C p^(-3) d^(-5/2)||Rhat||_C5.              (4.5)

Apply the same return-time computation **separately** to the sections `theta=0` and
`theta=pi`; no composition with a change-of-section map is needed. At least one section has
`u>=1`, and the full-circuit integral already includes the apocentre passage at either section.
This proves the comparison on both members of the two-section patch and avoids the unbounded
lambda-length that a change-of-section composition would introduce.

Combining (3.1), (3.4) and (4.5),

    ||e||_C5 <= C p^(-3) d^(-5/2) exp(-c0 y)
               <= C p^(-3) exp(-beta_RC y).                           (E3)

In particular the small real representative of `e1` modulo one is eventually below `1/100`.
The original bound with `d^(-17/2)` follows since `d<=1`. This is a proof of E3 from CH-lambda
and P-HAM, not a new primitive hypothesis.

## 5. The centred twist

The exact-twist-ratio leaf derives the following from TW-data and H-graph; I checked its main
cancellation. Write

    omega0(j)=p^(-3)d^(-3/2)P(j)(1+R(j)),       P(j) comparable to j^(-3/2).

The only possible pole is `(W0-Wf)/Wf`. Its numerator is
`(e0-ef)cos psi = O(p^4 d)` in `C^5`, because `e0^2-ef^2=2(qf-q0)D/(rho K)` and `D=d j g(j)`.
Also `Wf>=c d`, and induction on `Wf(1/Wf)=1` gives every derivative of `1/Wf` of order at most
five the size `O(1/Wf)`. Leibniz hence gives

    ||(W0-Wf)/Wf||_C5 <= C p^4 (d/Wf) <= C'p^4,

with no negative power of `d`. The other factors in the time integrand have d-free `O(p^4)`
relative remainders. Integration and composition with H-graph/I3 give `||R||_C5<=Cp^4`.
Consequently, for small `p`,

    M_tw <= C_tw p^(-3)d^(-3/2),    |omega0'| >= 11,    M_tw/min|omega0'| < 6. (5.1)

This replaces the old bare J-size and J-low sorries by a derivation, conditional only on
TW-data and H-graph.

## 6. Exponent arithmetic and choice of p0

From (E3) and (5.1),

    ||e||_C5 <= C_e p^(-3) exp(-beta_RC y),                            (6.1)
    M_tw N <= C p^(-6) d^(-(3/2+5/2)) exp(-c0y)
             <= C p^(-6) exp(-(beta_RC-3a/2)y),                        (6.2)
    M_tw^4||e||_C5 <= C p^(-15)d^(-(6+5/2))exp(-c0y)
             <= C p^(-15)exp(-(beta_RC-6a)y).                          (6.3)

Now

    beta_RC-6a   = c0-17a/2 = c0(1-17/(2N_H)) >= 19c0/36,
    beta_RC-3a/2 = c0-4a    = c0(1-4/N_H)     >= 7c0/9,
    beta_RC      = c0-5a/2  = c0(1-5/(2N_H))  >= 31c0/36.             (6.4)

Thus all three exponents are positive at `N_H>=18`. More generally
`beta_RC>6a` iff `a<2c0/17`, iff `N_H>17/2`.

For a fixed `K`, choose an integer `r>K/3`. Positivity of the exponential series gives
`exp(x)>=x^r/r!`; with `x=eta y` this absorbs `p^(-K)` into `C exp(eta y)`. Apply this to the
fixed powers in (6.1)-(6.3), with `eta` smaller than the three margins. Choose `p0`, free of
`d`, so the resulting bounds are below `1/100`, `1/100`, `1/12`, and `eps_H/C4`.

The old bookkeeping `beta_old=c0-17a/2` and `beta_old>6a` also remains satisfied at the H6
cutoff: `N_H>=18` gives `c0/a>=18>29/2`. (The new condition alone is weaker and does not imply
the old one away from that cutoff.)

## 7. Claims (a)-(d)

Take `n` nearest `omega0(7/2)-gamma0`. Then

    |r(lambda,7/2)| <= 1/2+||e1||_C0 <= 51/100,
    |r_j| >= 11-||e1||_C1 >= 10.

CHART now gives (a), (b), and `||phi||_C1<=2.1 M_tw N<=1/4`. J-q4 gives
`||phi||_C4<=C4 M_tw^4||e||_C5<=eps_H`. If `|r|<=2`, then
`10|j-7/2|-51/100<=2`, hence `|j-7/2|<=251/1000`.

All constants and thresholds are independent of `d`; the only use of the lower cutoff is
`d^(-5/2)<=exp(5ay/2)` and `d^(-6)<=exp(6ay)`.

## 8. What remains open, including the parent consequence

**CH-lambda/FT and P-HAM remain the dynamical inputs to E1-E3.** The full-polydisc analyticity
of `f` is proved in the lambda-tube leaf, but holomorphy and mass-only bounds of `X_x` and
`delta_l`, including the frame/slice inverse Jacobian, are not. P-HAM is a read join, not a
re-derivation of the physical reduction.

**TW-data remain read joins.** SLOW, N185-4 and ETA_SMOOTH must be supplied in the exact
d-free `C^5` form used in section 5.

**H-graph remains open, and blocks `S4(EXCL)`.** The normal-form graph idea removes the large
shear on lambda-independent graphs, but the sibling's transport back to the exact graph is not
yet a proof. If `T` is its graph transform with contraction gap `kappa p^5`, then
`||(I-T)^(-1)||` is naturally `O(p^(-5))`, not `O(1)`. One must prove a differentiated fixed
point estimate for the exact map and transport it through the Lie chart; the sentence
"delta=O(E_N) by a Neumann series dominated by the identity" does not do this. No graph claim
is made here. Consequently H64/S4 is not closed even though the chart core (a)-(d) is now
derived from fewer inputs.

**Herman's theorem and effectivity are untouched.** Only its fixed threshold is consumed.
The constants `c0`, `C_tw`, `C4` and the primitive H6 constants are not extracted.

## 9. Joins and named sorries

Joins by reading or by a hand proof in another leaf:

* **P-HAM:** Poincare level-set reduction and its `K0(t)+K1` decomposition.
* **TW-data:** SLOW, N185-4, ETA_SMOOTH; **H-graph/I3:** the d-uniform graph.
* **J-q4:** the `q=4` Faa-di-Bruno hand proof; **CHART:** the `C^5` shear hand proof.
* **J-Herman:** `eps_H` is a fixed threshold and the stated Sobolev norm comparison holds.
* **Textbook from memory:** Lie series and Hamiltonian-flow canonicity, Cauchy, Gronwall,
  mean-value and inverse-function theorems, Faa di Bruno, and the exponential series bound.

Named sorries in the program:

1. the exponential series bound (textbook; proof in section 6);
2. CH-lambda/FT (open field and chart tameness);
3. P-HAM (read dynamical reduction);
4. TW-data (three named slow-field inputs);
5. H-graph/I3 (open d-uniform invariant graph and its `C^5` bounds).

E1, E2, E3, J-size and J-low are no longer listed as primitive sorries: sections 2-5 derive
them from the five items above. The graph sorry is consumed when claims (a)-(d) are asserted
for the real graph return map; it is not used in the abstract shear algebra.

## Run

    uv run chemlean three_bodies/leaves/h4-k2-graph-exponential-assembly.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-exponential-assembly.chem.py

Both commands exit 0. Each prints:

    three_bodies/leaves/h4-k2-graph-exponential-assembly.chem.py: not finished
    (20 theorems; resting 6 on sorry, 12 on assumptions)

`--sorries` lists exactly the five items of section 9: CH-lambda/FT, P-HAM, TW-data,
H-graph/I3, and the exponential series bound. All five are waited on by
`the_sharper_assembly_holds_given_the_named_inputs`; the summary's count of six theorems is
those five plus that assembly theorem. No theorem fails.

Ruff reports `All checks passed!` and `1 file already formatted`.
Full-repo tests and `general_theorem --sorries` were not run; they belong to the final judge.
No other file was edited and no commit was made.
