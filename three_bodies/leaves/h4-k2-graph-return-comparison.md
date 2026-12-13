# h4-k2-graph-return-comparison. Canonical averaging and an angular-clock comparison

Leaf `h4-k2-graph-return-comparison`, kind new-math. Program:
[h4-k2-graph-return-comparison.chem.py](h4-k2-graph-return-comparison.chem.py).
The program checks the scalar estimates and has no `sorry`.

**Verdict: proved-conditional on one named analytic hypothesis, CH-H. Not strictly closed.**
This version removes the previous Theorem L reduction. Section 2 proves the canonical Lie
normal form, including its exponential remainder and the module-free chart estimates.
Section 3 proves a new comparison in the angular clock. It does not use an `f`-module
Gronwall argument and contains no factor `exp(C n p^3 d^(-5/2))`. The normal-form action is
exactly conserved. Both rows, all mixed derivatives through order five, the small lift of
`e1`, both patched sections, and ORBIT-IN-X follow. The conservative loss obtained here is
`d^(-5)`, stronger than the assigned `d^(-17/2)` because `0 < d < 1`; sharpness is not claimed.

CH-H says that the explicit reduced Hamiltonian and angular chart have the stated holomorphic
bounds on a `d`-free relative tube. It is the remaining content of CH_strip/CH_rates/CH-lambda
in the earlier leaves. It is not replaced by a quotation and is not proved here. There are no
other unshown reductions and no joins made only by reading. Standard calculus steps used in
the proof are written inline.

## Sources and read status

| Source | Status and use |
|---|---|
| [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md) | **Read in full.** Source of the lambda-clock factorisation and of the open NF-ham problem. Its reduction is not reused. |
| [r2-g2-one-frequency-averaging-explicit](r2-g2-one-frequency-averaging-explicit.md) | **Read in full.** The kernel formula is checked independently in Section 2.1. Its noncanonical Newton iteration is not used. |
| [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) | **Read in full.** It identifies CH-lambda and NF-ham as open. The present Lie induction and angular comparison replace those two reductions. |
| [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md) | **Read in full.** Source of the explicit formulas appearing in CH-H and of the observation that the tide has no negative power of `u`. Its three chart sorries are collected in CH-H, not cited as proved facts. |
| [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md) | **Read in full.** Source of the target interface and of the warning that area preservation alone permits constant drift. |
| [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 4 | **Read.** It motivates the centred action, the two periapsis sections, and the use of the angular clock. The proofs below do not quote its estimates. |
| [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md) | **Read in full after the first version of this leaf.** Its weight table was a useful check. The induction below is written out independently; no hypothesis of that leaf is imported. |
| Notes 52, 89, 95, 100, 183, 184 | **Not read for this proof.** Nothing rests on them. |
| Neishtadt, Arnold--Kozlov--Neishtadt, Sanders--Verhulst--Murdock | **Not read.** Nothing rests on them. |

No float run is used. The exact-return and twist leaves cited by the former version are not
needed for Lemma RC, so they are not joins here.

## 0. Statement and notation

Let `y = p^(-3)`, `0 < p < p1`, and `exp(-a y) <= d <= d0 < 1`. The centred action is `t`,
with `j = t/d` in `[2,5]`; `lambda` is the inner mean longitude and `theta` the outer angular
coordinate. Write `x = (theta,t,z)` for the slow variables. On the real band put

    u = 1 + e cos(theta - phi),       f = K^2 u^2/(H^3 n(a)),       |f| <= Cf p^3.

The lambda-clock field has `lambda' = 1` and `x' = f G(lambda,x)`. The two return sections are
`theta = 0` and `theta = pi`, patched as in Section 5. The symbol `C` denotes a constant
independent of `d,n,p`; a subscript on `C` is only a reminder of the parameters it depends on.

> **Lemma RC.** Assume CH-H and `a < 2 c0/29`, where `c0` is the rate of Theorem C below.
> For both patched sections, every real orbit over one circuit remains in the normal-form
> chart and its analytic tube. If `e = (e1,e2)` is the difference between the real and
> canonical-normal-form returns, with `e1` the small real lift modulo one, then
>
>     ||e||_{C^5(lambda,j)} <= C p^(-6) d^(-5) ||R_n||
>                            <= C p^(-6) d^(-17/2) ||R_n||
>                            <= C p^(-3) d^(-17/2) exp(-c0/p^3).
>
> The full mixed norm is meant. In particular the assigned bound holds with `m = 6`, and
> `||e||_{C^5} <= K exp(-beta/p^3)` with `beta = c0 - 17a/2 > 6a`.

The proof gives the sharper intermediate exponent `beta0 = c0 - 5a`; the last displayed
form is the one consumed by the parent, so its threshold remains `a < 2c0/29`.

## 1. CH-H: the only unproved input

**CH-H (named sorry).** There is a canonical rotation-reduced chart, real on the real band,
with the following properties for every `0 < d <= d0`, after shrinking the mass-only tube
constants if necessary.

1. On a complex relative tube `U` of mass-only width, saturated by the inner Kepler action,
   the Hamiltonian on the fixed energy level is

       K = K0(I) + A(x) + P(lambda,x),       K0(I) = -I/2 - E I^3,
       n(a) = I^(-3),                        K0'(I) = 1 on K = 0.

   Here `A` is autonomous and `P` is `2 pi`-periodic. In exterior coordinates
   `P = p^6 xi^3 psi`, `xi = 1/(p^2 R)`, with `psi` and its first twelve derivatives bounded
   by mass-only constants on `U`. The same bounds hold for the explicit chart functions and
   for `A` after division by the angular rate below.
2. The lambda-clock slow field is `f G`, with `f` independent of `lambda`, `G` holomorphic on
   `U`, and mass-only bounds through order twelve. Its angular cofactor satisfies
   `1/2 <= G^theta <= 3/2` on the real band. The autonomous normal field obtained by deleting
   the oscillating tide has the same properties.
3. In the angular clock the autonomous slow field `B = G^x/G^theta` has mass-only bounds
   through order eleven. On the real circuit `u` is comparable to `w = d + y^2` near
   apocentre (`y` the signed angle from apocentre), and is bounded below away from apocentre.
   On the initial polydisc `|Im lambda|, |Im j|, |Im z| <= sigma0` one has `|u| >= c w`.
   Also `|f| <= Cf p^3`, `|Df| <= C p^3`, and `|f G^theta| >= c p^3 w^2`.
4. The tube has a fixed margin around the real band and the autonomous normal orbit, and
   contains the polydiscs needed for the Lie flows and Cauchy estimates below. No containment
   of the real orbit is assumed. The explicit Kepler identities `1/R = K u/H^2`,
   `1-e^2 = -2 B H^2/K^2`, and the formula for `f` hold on it.

The first clause is the holomorphic `xi^3` bound on the explicit tide; the next two are the
holomorphic chart/rate bounds. The arc-field leaf proves the Kepler-root bound
`e^2 >= 5/12` on a smaller strip and explains why no negative power of `u` occurs in the tide.
It leaves the full chart and rate assertions open. CH-H is therefore an honest hypothesis,
not a claim of completion.

## 2. Theorem C: canonical Lie averaging, proved here

> **Theorem C.** Assume CH-H. There are `c0,C > 0`, independent of `d`, and for every small
> `p` an integer `n ~ p^(-3)` and a real canonical near-identity diffeomorphism `Psi_n` such
> that, on a smaller `d`-free tube,
>
>     K o Psi_n = K0(I) + A_n(x) + Z_n(lambda,x),
>     Z_n = p^6 xi^3 z_n,       |D^k z_n| <= C 32^(-n/3)   (k <= 10).
>
> The chart and its inverse have `d`-free `C^10` bounds and `|Psi_n-id| <= C p^6`.
> After extraction of `xi^3`, all bounds are uniform in `d`. Consequently the lambda-clock
> remainder `R_n` has `||R_n||_{C^9} <= C p^3 exp(-c0/p^3)`. On the zero-remainder flow
> `I`, hence `t` and `j`, is constant, and the normal angular rate has the form in CH-H.

The integer indexing below counts orders of `p`, while the displayed `32^(-n/3)` is only a
convenient way to write the exponential rate; no particular numerical optimality is claimed.

### 2.1 The homological inverse and the saturated tube

For a `2 pi`-periodic zero-mean `g`, define

    (K g)(mu) = (1/2pi) int_0^(2pi) (s-pi) g(mu+s) ds.                       (1)

Integration by parts gives `d_mu Kg = g`, `<Kg> = 0`, and `|Kg| <= (pi/2) sup|g|`.
Real shifts preserve the strip and reality. Since `K0' = 1` on the energy level and is within
`O(p^3)` of one on the tube, division by `K0'` is bounded. Thus the generator of the Lie step
exists, is real and periodic, loses no angular width, and has the same `p^s xi^3` weight as the
remainder. This is the complete proof of the homological step; there is no small divisor.

For the tube, let `g_s` be the inner Kepler action. Its vector field has a `d`-free Lipschitz
constant `Lambda` on the chosen tube. If `z(s)` and `z0(s)` are two solutions, Gronwall gives
`|z(s)-z0(s)| <= exp(Lambda |s|)|z(0)-z0(0)|`. Running it forward shows that the saturation
of a width-`delta/C` ball has width at most `delta`, `C = exp(2 pi Lambda)`. Running it backward,
using `g_(-s) = g_(2pi-s)`, gives the reverse inclusion. Hence the per-coordinate polydisc
about every saturated point, with the reduced inner widths, stays in the original tube.
This proves the nested-tube property used by Cauchy; it is not an additional assumption.

### 2.2 One Lie step and the weight recursion

At stage `s`, with `s = 6 mod 3`, write

    K_s = K0 + A_s + M_s + Z_s,       Z_s = p^s xi^3 z_s,
    A_s autonomous, M_s autonomous of order at least s+3,
    Z_s of zero inner mean.

Let `G_s` be the primitive from Section 2.1 and `Phi_s` its time-one Hamiltonian flow. The
homological choice makes `{G_s,K0}` cancel `Z_s`. Taylor's formula along the flow is

    F o Phi_s = F + {F,G_s} + int_0^1 (1-r) {{F,G_s},G_s} o Phi_s^r dr.        (2)

The autonomous part is put into `A_(s+3)`, the new mean into `M_(s+3)`, and the new zero-mean
part into `Z_(s+3)`. Only the following weights occur.

* `{rho B,G_s}` has weight `s+3`: the scaled outer bracket supplies `p^3`.
* Brackets with the accumulated mean have weight at least `s+6`.
* Every second-order term in (2) has weight at least `s+6`.
* Differentiation uses the relative Cauchy widths of Section 2.1, never a width proportional
  to `d`. Extracting `xi^3` is preserved by products, brackets, means and composition.

If each step is allotted margin `sigma/(2n)`, Cauchy and (2) therefore give, with `s = 6+3k`
and `n = 6+3k` at the last step,

    w_(k+1) <= C(s+1) w_k,          w_0 <= C.                                (3)

where `w_k` bounds `z_(6+3k)` on the next tube. The constant in (3) collects the finite bracket
sums and Cauchy factors. The time-one flow moves each coordinate by at most half the stage
margin for small `p`, so it exists and is holomorphic. Reversing the flow gives the inverse.
The displacement is `O(p^6 xi^3)` in inner rows and has the corresponding exterior weights;
after composition it is `O(p^6)` with `d`-free bounds. Cauchy on the final tube gives all ten
derivatives. Reality follows because every generator and flow is real on the real tube.

### 2.3 Optimal depth and zero action drift

Put `q_s = C(s+1)p^3` and iterate (3) while `q_s <= 1/2`. Combining the factor `p^s` with the
recursion shows that after `k` steps the remainder is bounded by

    C p^6 xi^3 product_(6 <= s < 6+3k, s = 6 mod 3) q_s.                        (4)

Choose the largest admissible `k` with `C(6+3k)p^3 <= 1/(2e)`. Then every factor in (4) is at
most `1/(2e)`, and `k = floor(c/p^3)` for a mass-only `c`. Hence (4) is at most
`C p^6 xi^3 exp(-c0/p^3)` after the fixed loss from the floor is put into `C`. Increasing `C`
and decreasing `c0` slightly writes this as `C 32^(-n/3)` with `n = 6+3k`. The accumulated
autonomous means converge by the same geometric estimate. This proves the Hamiltonian part of
Theorem C.

The clock multiplication is pointwise. An inner remainder row carries `p^s |y|^-3`; an outer
row carries `p^(s+1)` times `|y|^-3`, `|y|^-7/2`, or `|y|^-9/2`, as follows by differentiating
the explicit exterior chart functions in CH-H. Multiplying by the clock
`R^2/H = O(p^(-3)|y|^2)` therefore gives respectively `p^(s-3)|y|^-1` or
`p^(s-2)` times a negative power of `|y|`. Since `|y|` has a `d`-free positive lower bound on
the relative tube, the lambda-clock remainder has the stated `C p^3 exp(-c0/p^3)` bound;
Cauchy gives `C^9` on a smaller tube. No `d` enters.

Finally `K0 + A_n` is independent of `lambda`, so `{I,K0+A_n} = 0`. Therefore `I`, `t`, and
`j` are exact first integrals of the normal flow. This is not inferred from area preservation:
it follows from the canonical Hamiltonian just constructed.

## 3. A module-free comparison in the angular clock

Write `eps = ||R_n||_{C^9}`. On the complex initial polydisc of CH-H, integrate with `theta`
as independent variable over exactly one turn. This avoids a scalar hitting-time root.

For the normal flow, CH-H gives the slow field `B(x) = G^x/G^theta` with a `d`-free Lipschitz
constant. The real slow field differs by a term whose numerator is `O(eps)` and whose angular
denominator is at least `c p^3 w^2`. If `delta x` is the difference at equal `theta`, then

    d(delta x)/dtheta = DB(xbar) delta x + O(eps p^(-3) w^(-2)) + O(|delta x|^2).  (5)

The quadratic term is absorbed into the Lipschitz constant on the small compared tube.
Gronwall over `0 <= theta <= 2pi` and the apocentre estimate

    int w^(-2) dtheta <= C d^(-3/2)                                             (6)

give, uniformly on a slightly smaller complex initial polydisc,

    |delta x| <= C eps p^(-3) d^(-3/2).                                         (7)

The exponent is `exp(2 pi ||DB||)`, with no `d` and no `n`. In particular
`|delta j| <= C eps p^(-3) d^(-5/2)`.

For the lambda row, let `v0 = f G_n^theta` and `v` be the real angular rate. Along the two
paths, CH-H and (7) imply

    |v-v0| <= C eps + C p^3 |delta x|,        |v0| >= c p^3 w^2.                 (8)

The right side is at most `|v0|/2`: this requires `eps p^(-3) d^(-7/2) -> 0`, which follows
from `eps <= C p^3 exp(-c0 y)` and `c0 > 7a/2`. The range `a < 2c0/29` is more than sufficient.
The lambda advance over one turn is `T = int dtheta/v`. Hence

    |T-T0| <= C int (eps + p^3 |delta x|) p^(-6) w^(-4) dtheta.                  (9)

Using `int w^(-4) dtheta <= C d^(-7/2)` and (7), the two terms are respectively

    C eps p^(-6) d^(-7/2),       C eps p^(-6) d^(-5).                            (10)

The second is the conservative term; no attempt is made to optimise it. The same estimates
hold on the complex initial polydisc, because CH-H gives `|u| >= c w` there. Cauchy in the
initial variables `(lambda,j,z)`, on a polydisc of `d`-free radius, now proves every mixed
derivative through order five with the same powers of `p,d`. It also bounds the difference of
the chart pullbacks, whose `C^10` norms are `d`-free. Therefore

    ||e1||_{C^5} <= C p^(-6) d^(-5) eps,   ||e2||_{C^5} <= C p^(-3) d^(-5/2) eps. (11)

Since `d < 1`, (11) implies the first two inequalities of Lemma RC. The last follows from
Theorem C. At the `d`-floor, `eps d^(-5) <= C p^3 exp(-(c0-5a)y)`, so the real lift of `e1`
tends to zero. For small `p` it is below `1/100`; its representative in `(-1/2,1/2]` is the
same lift, and Cauchy bounds its derivatives. The assigned weaker loss gives
`beta = c0-17a/2`, and `beta > 6a` exactly when `a < 2c0/29`.

## 4. ORBIT-IN-X

Start the normal orbit at the real initial point. Its `j` is exactly constant by Section 2.3.
The real deviation before rescaling is at most (7), so

    |t_real-t_normal|/d <= C eps p^(-3) d^(-5/2)
                        <= C exp(-(c0-5a/2-o(1))y) -> 0.                       (12)

Thus the real `j` stays in `[1,6]`, and in particular in the chart band around `[2,5]`. Its
other slow coordinates remain within `o(1)` of the normal orbit by (7). The normal orbit is in
the `d`-free tube by CH-H; shrinking the initial tube gives a fixed margin, and (7) is smaller
than that margin for small `p`. A continuation argument over `theta` shows that no exit can
occur first: before any proposed first exit, (5) to (7) apply and force a smaller deviation.
This proves containment for the entire circuit, in both the real band and the analytic tube.
No recentering beyond choosing the normal orbit through the real initial point is needed.

## 5. The two patched sections

At `theta = 0` and `theta = pi`, the values of `u` are `1+e cos phi` and `1-e cos phi`.
Their maximum is `1+e|cos phi| >= 1`, so at least one has `u >= 1` and angular rate bounded
below by `c p^3`, independently of `d`. Use the section with `u >= 1` at entry. This is an
exhaustive choice and avoids making the return cut at apocentre.

Sections 3 and 4 integrate over the whole angular circuit, so their bounds are independent of
which endpoint is used. Moving the endpoint from one candidate section to the other is an
angular restriction of the same integrals; away from apocentre all fields and chart maps have
`d`-free bounds. Composition with the canonical chart and its inverse also costs only `d`-free
factors by Theorem C. Hence (11) and (12) hold on the patched section with unchanged powers.
No case at `phi` near `0` or `pi` is omitted.

## 6. Status and consequences for the parent

**Proved here, given CH-H:** the canonical Lie chart and exponential remainder; exact zero
normal action drift; the module-free `C^5` comparison; both rows and all mixed derivatives;
the small lift; one-circuit containment; and the exhaustive two-section patch. The previous
NF-ham/L2, J-exact, CMP-lambda-row and textbook-exp gaps are not present in this version.

**The sole named sorry is CH-H.** It includes the full holomorphic chart/rate bounds and the
relative `xi^3` bound on the explicit tide. If the available analytic strip in `j` had to
shrink with `d`, the induction constants and the exponential rate would acquire that power of
`d`; Section 2 would then not give a `d`-free `c0`. This is a precise obstruction to the
present analytic route, not evidence against the truth of Lemma RC.

This leaf supplies ORBIT-IN-X and CMP-k. It does not construct the all-time invariant graph
of H41/J5 or prove S4(EXCL); those remain separate parent obligations. It also does not prove
the twist-size or Faa-di-Bruno inputs used farther downstream. The `q = 4` threshold quoted
in Lemma RC is only exponent arithmetic once those inputs are supplied, not a proof of them.

## 7. Checks

The program checks the apocentre exponents, the sum producing `d^(-5)`, the `j` rescaling,
the comparison with the assigned `d^(-17/2)`, containment, and the two threshold equivalences.
It contains no `sorry`. Exact output of

    uv run chemlean three_bodies/leaves/h4-k2-graph-return-comparison.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-return-comparison.chem.py

is recorded in the returned structured result. No full-repository tests were run, and no other
file was edited.
