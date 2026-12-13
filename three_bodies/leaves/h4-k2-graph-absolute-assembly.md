# h4-k2-graph-absolute-assembly. Assembling the chart from absolute smallness

Round 4 leaf, kind reduction. It serves the core k2-graph of
[LEAF_B.md](../../LEAF_B.md) section H and the H6 range `d = exp(-a/p^3)`.
Program: [h4-k2-graph-absolute-assembly.chem.py](h4-k2-graph-absolute-assembly.chem.py).

**Verdict: proved-conditional as an implication; strict closure not reached.**
The chart follows from seven named inputs. This continuation changes the previous
pass in four ways.

1. Note 185 (6), now read directly, gives a full `C^8(j,z)` comparison with loss
   `eps^(-B)`, not merely the older normal-form loss `d^(-17/2)`. The separate
   return-comparison leaf derives the sharper conditional loss `d^(-7/2)`.
2. Consequently the available comparison thresholds are `a < b0/B` for the note
   185 route and `a < 2c0/7` for the sharper route. The old `2c0/17` is only a
   historical upper bound on the admissible `a`. The old `M_tw^4` fallback now
   has threshold `2c0/19`, not `2c0/29`.
3. The graph sibling's new lambda-independent contraction does **not** prove the
   exact-map graph: a lambda-dependent comparison error takes the proposed
   invariant class outside itself at the first step. `(GRAPH)` therefore remains
   an open input, not a supplied conditional conclusion.
4. The earlier statement that `j=t/d` refutes every exponential-free proof was
   too strong. It refutes the use of a power-small `t`-drift, not every possible
   argument. Section 5.4 gives an exact-map model showing precisely what area
   preservation and zero flux do not supply: smallness of `e` itself.

The genuine gain remains exact: area preservation and zero flux remove `M_tw`
from the `C^1` estimate, and the twist-free calculus removes it from the `C^4`
estimate. No exponential remainder assumption is removed by that cancellation.
The target is not replaced by `d >= p^s`.

## Joins by reading, and sources

Read in full in this continuation: notes
[184](../notes/184-b-polar-band.md) and [185](../notes/185-b-shrinking-band.md);
[r3-k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md),
[r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md),
[r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md),
[r2-g6c-h63-F-perturbation-C8-bound](r2-g6c-h63-F-perturbation-C8-bound.md),
[h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md),
[h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md),
[h4-k2-graph-invariant-density](h4-k2-graph-invariant-density.md),
[h4-k2-graph-exact-twist-ratio](h4-k2-graph-exact-twist-ratio.md),
[h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md),
[h4-k2-graph-twist-free-c4](h4-k2-graph-twist-free-c4.md), and
[h4-k2-graph-absolute-graph-error](h4-k2-graph-absolute-graph-error.md).
The Herman consumer, sections 1 to 5 of
[r3-k2-graph-hyperbolic-m-ends-d-range-check](r3-k2-graph-hyperbolic-m-ends-d-range-check.md),
was read. The earlier pass also read the r3 exponent and obstruction leaves,
[h41-graph-transform-gap](h41-graph-transform-gap.md), and the r2 exact-return
and density leaves. Their statements used below were rechecked against the
present round-4 siblings.

Not read here: notes 183, 186 and 187; note 52; Herman's theorem or its proof.
No paper is used. The Herman input is only the existence of a fixed absolute
threshold, as stated in the consumer leaf. Nothing rests on a paper seen quoted.

Joins made only by reading:

- **J-chart.** The shear formula and claims (a),(b), including the inverse
  function theorem, from the shear leaf. The calculations in section 4.1 and 4.2
  were rechecked here.
- **J-LemmaC.** Lemma F and Lemma C of the decision leaf, including Stokes and
  the periodic oscillation bound. Read; only the arithmetic was rechecked.
- **J-C4F.** The twist-free calculus of the round-4 sibling. Its operator
  identities were read; the finite product-rule enumeration remains unexpanded.
- **J-ident.** The chart's `omega0,e1,e2` are the centred normal-form quantities
  on the exact graph. This is a join to the real return map.
- **J-Herman.** A fixed threshold exists; no numerical value or proof is used.
- **J-textbook.** MVT, IVT, inverse function theorem, Faa di Bruno, Stokes,
  `int min(x,1-x)=1/4`, and exponential domination of fixed powers, from memory.

## 1. The assembled statement

Let `U = S^1 x I0`, `I0 = {|j-7/2| <= 2/5}`, and

    G(lambda,j) = (lambda + omega0(j) + e1, j + e2),
    r = omega0(j) + e1 - n - gamma0,       Psi = (lambda,r),
    F = omega0(j+e2) - omega0(j) + e1(G) - e1,   phi = F o Psi^-1.

Here `gamma0=(sqrt5-1)/2`, `e` is `C^5` and periodic in `lambda`, and

    N = |e1|+|e1_l|+|e1_j|+|e2|+|e2_l|+|e2_j|,
    m = min|omega0'|, M_tw = max_{1<=k<=5} sup|omega0^(k)|, kappa=M_tw/m.

The conclusion, uniformly for `0<p<p1` and `exp(-a/p^3)<=d<=d0`, is:

1. the exact section return has a `C^5` invariant graph;
2. `Psi` is a `C^5` diffeomorphism onto an open set containing `|r|<=2`, whose
   preimage lies in `|j-7/2|<=251/1000`;
3. `G` maps that preimage into `U`, and
   `Psi G Psi^-1=(lambda+gamma0+r mod 1,r+phi)`;
4. `||phi||_C1 <= 1/4`;
5. `||phi||_C4 <= C4(6)(||e||_C5+||rho/rho_min-1||_C4)`, below Herman's fixed
   threshold.

The h41 invariant surface in item 1 is not silently identified with the invariant
circle later produced by Herman.

## 2. The seven inputs

All statements are on the full H6 range, with constants free of `d` except for
the displayed powers used in section 5.

> **(GRAPH).** The exact return has a `C^5` invariant graph `M={z=h(lambda,t)}`,
> with the A1--A6 constants free of `d,p`, and the restricted return is `G` in
> the chart `j=t/d`.

> **(ERR).** There is a small real lift `e1`, with `|e1|<=1/100`, and
> `||e||_C5<=eps0`, with `N<=2eps0` under the sum norm.

> **(TW).** `M_tw<=6m` and `m>=11`.

> **(DEN0).** `G` preserves `rho dlambda^dj`, with `min rho=1` and
> `max rho<=1+delta`, `delta<=1/150`.

> **(DEN4).** `h=rho/rho_min` is `C^4` and `||h-1||_C4<=eps_rho`.

> **(FLUX).** The signed `rho`-flux vanishes through every circle
> `|j0-7/2|<=251/1000` used by the chart.

> **(C4F).** On `|r|<=2`,
> `||phi||_C4 <= C4(6)(||e||_C5+||rho/rho_min-1||_C4)`.

Their present sources are:

| Input | Present source and honest status |
|---|---|
| GRAPH | graph-transform sibling; direct A2 refuted; new lambda-independent contraction has the invariance gap of section 7.1 |
| ERR | note 185 (6) and return-comparison; both exponential and conditional on their analytic inputs |
| TW | exact-twist-ratio; conditional on ND and ROWS |
| DEN0, DEN4 | invariant-density; exact form and invariance shown, smallness conditional on NFR/S3 |
| FLUX | full-band-exactness; conditional on the graph, orbit and exactness joins |
| C4F | twist-free-c4; abstract calculus conditional on the real-map inputs and finite bookkeeping |

`(GRAPH)` and `(ERR)` are different. Existence of a `C^5` graph does not bound
the return error on it. `(TW)` bounds the ratio, not the size `M_tw`; only the
ratio enters the chart calculus.

## 3. Choice of `eps0` and `eps_rho`

Let `c_H>0` be the smaller of `1/4` and Herman's threshold in the same norm.
Choose positive `eps0,eps_rho` in the nonempty rectangle

    eps0 <= 1/840,  eps_rho <= 1/450,
    C4(6)(eps0+eps_rho) <= c_H.

For example `eps0=eps_rho=e` with
`e=min(1/840,c_H/(4(1+C4(6))))` works. The choice is free of `d,p`.

Then `N<=2eps0<=1/420`. Also `(DEN4)` directly gives

    delta = sup(rho/rho_min-1) <= eps_rho <= 1/450 < 1/150.

Only the `C^0` part of `(DEN4)` is used here. This avoids an incorrect shortcut
in the density sibling: `||rho/rho_min-1||_C4` is not bounded by the scalar
spread `delta`, because derivatives of the variable minimum `rho_min` occur.
Indeed a global minimum of a smooth family need not be `C^4`, or even `C^1`, so
smoothness of `rho` alone does not make this quotient differentiable. The
separate `(DEN4)` estimate is genuinely needed.

## 4. The assembly

### 4.1 The chart

By `(TW)` and `(ERR)`, `|r_j|>=m-N>=11-1/420>10`. Thus `r(lambda,.)` is strictly
monotone and `Psi` is a `C^5` diffeomorphism onto its image. Choose `n` nearest
to `omega0(7/2)-gamma0`; then

    |r(lambda,7/2)| <= 1/2+|e1| <= 51/100.

At either end of `I0`, MVT gives `|r-r(lambda,7/2)|>=10*(2/5)=4`, so both ends
exceed `4-51/100=349/100>2` in modulus with opposite signs. IVT gives every
`|r|<=2`. If `|r|<=2` and `h=|j-7/2|`, then

    10h <= |r-r(lambda,7/2)| <= 2+51/100 = 251/100,

hence `h<=251/1000`. This is item 2.

### 4.2 The shear conjugacy

On the preimage, `|j+e2-7/2|<=251/1000+1/420=5321/21000<2/5`, so `G` maps into
`U` and `[j,j+e2]` stays in `I0`. The first coordinate is exactly
`lambda+n+gamma0+r`. The second satisfies `r(G)-r=F`. This proves item 3 with
no bound on `M_tw`.

### 4.3 The `C^1` bound

At `kappa<=6`,

    N <= 1/420 = 1/(60*6+60),  delta <= 1/150 = 1/(25*6),
    M_tw |Flux|/rho_min = 0.

Lemma C therefore gives `||phi||_C0+sup|phi_l|+sup|phi_r|<=1/4`. Its exact-map
form of Lemma F also gives

    M_tw sup|e2| <= (Y+2.01X)/2 <= 37/1000,                (4.1)

where `X<=1001/60000`, `Y<=1001/25000`. The program checks the exact total
`<=3/20<1/4`.

### 4.4 The `C^4` bound and uniformity

By `(C4F)`,

    ||phi||_C4 <= C4(6)(eps0+eps_rho) <= c_H <= 1/4.

All chart constants are free of `d`: `m>=11`, `kappa<=6`, `N<=1/420`,
`delta<=1/150`, `C4(6)`, and `c_H`. The only `d`-dependence is in proving the
inputs. No step assumes `d>=p^s`.

## 5. What supplies absolute smallness

### 5.1 The direct note 185 estimate

Write `y=p^-3`, `eps=pd`. Note 185 section 4 (6), read directly, states that the
exact and `F`-free maps differ in `C^8(j,z)` by

    ||D||_C8 <= C eps^(-B) exp(-b0 y),                         (5.1)

provided this bound is sufficiently small. Its variational proof is reduced in
[r2-g6c-h63-F-perturbation-C8-bound](r2-g6c-h63-F-perturbation-C8-bound.md) to
P0--P3, with `B=9m+B2`; P3 and the numerical `B2` are not derived there. The
exact-twist-ratio sibling independently derives the same shape from ND.

On `d>=exp(-ay)`,

    eps^(-B) <= p^(-B) exp(aB y),
    ||e||_C5 <= C p^(-B) exp(-(b0-aB)y).                       (5.2)

Thus `aB<b0` gives every fixed `eps0` for small `p`, uniformly in `d`. The
`sufficiently small` proviso is part of this condition, not an extra power
floor. H6's stronger choice `a(B+J+10)<b0` also supplies the required
`o(eps^J)` graph accuracy. Restriction to the graph and the shear identification
cost only fixed powers (note 185 section 5, read; J-ident), absorbed into `C,B`.
The small lifted angle difference gives the required real representative `e1`.
Equation (5.1) is already in `(j,z)` coordinates: there is no justification for
charging another `d^-1` for `j=t/d` on top of it.

### 5.2 The sharper normal-form comparison

The return-comparison leaf derives, conditionally on Theorem L and CH-lambda,

    ||e||_C5 <= C p^-6 d^(-7/2) exp(-c0 y).                   (5.3)

Its `d^(-7/2)` comes from the apocentre integral and the centred `j` derivatives;
it improves the older conservative `d^(-17/2)`. At the floor,

    ||e||_C5 <= C p^-6 exp(-(c0-7a/2)y).                      (5.4)

Hence `(ERR)` follows for `a<2c0/7`. With the old generic
`||phi||_C4<=C4 M_tw^4||e||_C5` and `M_tw<=Cp^-3d^(-3/2)`, the exponent is
`c0-(7/2+6)a=c0-19a/2`, giving `a<2c0/19`. The twist-free `(C4F)` needs only
`a<2c0/7`. For comparison, the old `17/2` ledger gave `2c0/17`, `2c0/29`, and
`2c0/113` for powers `0,4,32`; the sharper corresponding numbers are
`2c0/7`, `2c0/19`, and `2c0/103`.

These are alternative conditional comparisons, not identifications of `b0` and
`c0`. The H6 cutoff `a=c0/(B+J+11)`, with `B+J+11>=18`, satisfies both
`a<2c0/7` and `a<2c0/19`. The note 185 cutoff remains subject to its own `B,J`.

### 5.3 What the twist-free gain actually is

The old route multiplies the comparison loss by `M_tw^4`; `(C4F)` removes that
factor. It does not remove the exponential remainder in (5.1) or (5.3).
Accordingly the substantive absolute-smallness work is still the analytic input
behind those estimates, not a consequence of zero flux.

### 5.4 A precise limit of the zero-flux argument

The earlier draft said that `j=t/d` proved the no-exponential premise false.
That was too broad: from `e2=delta t/d`, a power bound on `delta t` is indeed
useless on the exponential floor, but this is not a lower bound on the real
`delta t` and does not rule out a different proof.

What can be proved is that area preservation and zero flux, even with bounded
twist ratio, do not by themselves force `e` to be small. For any `M>=11` and
small fixed `delta`, put on a local annulus

    e1(lambda) = delta sin(2 pi lambda),
    e2(lambda) = (delta/M) sin(2 pi lambda),
    G(lambda,j) = (lambda+Mj+e1(lambda), j+e2(lambda)).        (5.5)

Then `omega0(j)=Mj`, so `m=M_tw=M` and `kappa=1`. The Jacobian is

    [[1+2 pi delta cos(2 pi lambda), M],
     [(2 pi delta/M) cos(2 pi lambda), 1]],

whose determinant is exactly `1`. For `delta` small the angular reparametrisation
is a degree-one diffeomorphism. The signed area between a horizontal circle and
its image is zero: changing back to the old angle gives

    (delta/M) int sin(2 pi lambda)(1+2 pi delta cos(2 pi lambda)) dlambda = 0.

This is an area-preserving, zero-flux shear model, not a claim about the
three-body return. Yet `||e1||_C5` is a fixed nonzero multiple of `delta`,
independent of `M`, and the shear error `phi` has the same fixed oscillatory
size. Area preservation and zero flux therefore cannot replace `(ERR)` or `(DEN4)`;
they only make the chart estimate linear in those inputs. This is the precise
obstruction to obtaining absolute smallness from flux alone, not a refutation of
the real dynamics.

## 6. The old lower-bound obstruction `(L)`

The obstruction leaf assumes `M_tw>=m0p^-3d^(-3/2)` and a per-circuit `t`-drift
at least `Lp^-5exp(-b0y)`, so `sup|e2|>=Lp^-5exp(-b0y)/d`. For `a>=2b0/5`,

    M_tw sup|e2| >= m0 L p^-8 exp(((5/2)a-b0)y) >= m0 L p^-8.  (6.1)

For small `p` this exceeds `37/1000`, contradicting (4.1) under `(DEN0)` and
`(FLUX)`. Thus `(L)` cannot coexist with exact zero flux in this regime. It is
an unproved, source-less lower bound and describes only the failure of the old
relative-hypothesis method, not an obstruction to this assembly.

## 7. Critical review of the remaining inputs

### 7.1 `(GRAPH)`: the proposed lambda-independent class is not invariant

The graph sibling correctly refutes direct A2: in the `T=t/p^12` chart,
`partial_T omega=p^9 Omega_0'(t)=O(p^9d^(-5/2))`, not `O(p^9)` uniformly in `d`.
Its replacement argument restricts to `h=h(j)` so that the twist entry multiplies
`partial_lambda h=0`.

But with a lambda-dependent comparison error, the transform has the shape

    n(h)(lambda,j) = D(j) h(j-e2(lambda,j))
                     + r(lambda,j-e2(lambda,j),h(j-e2(lambda,j))).       (7.1)

Even when `h` is lambda-independent, `n(h)` generally is not. The displayed ball
`B_R={h=h(j)}` is therefore not invariant after the first nonzero comparison
step. The valuewise contraction estimate does not repair this, and no `C^6`
contraction on all lambda-dependent graphs is supplied. Section 5.5 of that
sibling then asserts a Neumann correction without specifying the operator or its
`C^5` derivative estimate.

So the lambda-free **normal-form** graph may be contracted when the comparison
error is omitted; the exact graph does not follow by the written argument. This
is a gap in the proof, not a counterexample to existence. `(GRAPH)` remains open
through Theorem L/L2, CH-lambda, RC, and now the missing lambda-dependent graph
step.

### 7.2 `(ERR)`: two exponential routes, no polynomial shortcut

Note 185 (6) and the return-comparison estimate both give absolute smallness only
after absorbing a `d`-power into an exponential rate. The direct `T`-chart graph
transform is not an alternative: its A2 hypothesis fails exponentially at the
floor. A multi-step shear transform is suggested in the absolute-graph-error
leaf but is not written.

### 7.3 `(DEN0),(DEN4)`: the density quotient still matters

The invariant-density sibling proves the exact restricted form and its
invariance. Its smallness estimate is conditional on NFR and S3. Moreover its
scalar spread estimate does not by itself estimate the `C^4` norm of
`rho/rho_min`: differentiating the variable minimum introduces additional terms.
Those terms must be included in the NFR quotient estimate. No such completed
quotient bookkeeping is used as a proof here.

### 7.4 `(TW),(FLUX),(C4F)`

`(TW)` is reduced by exact-twist-ratio to ND and ROWS. `(FLUX)` is reduced by
full-band-exactness to the graph, one-circuit containment and exactness joins.
`(C4F)` is supplied abstractly by the commuting operators
`A=r_j^-1d_j`, `B=d_lambda-(r_lambda/r_j)d_j`; the twist cancels in `A G_1=1`
and `B G_1=1`. Its real-map hypotheses are exactly the other inputs here, and
its finite high-order enumeration remains a named hand join.

All constants are ineffective unless `C4(6)`, `c_H`, `b0`, `c0`, `B`, `J` and
the primitive mass constants are extracted.

## 8. What is shown, what is not, and checks

Shown here by hand and exact arithmetic:

- the chart and shear conjugacy from `(ERR),(TW)`;
- the `C^1` bound from `(DEN0),(FLUX)` and the `C^4` bound from `(C4F)`;
- the epsilon choice, including the corrected direct `delta<=eps_rho` step;
- the note 185 and sharper comparison exponent ledgers;
- incompatibility of `(L)` with zero flux for `a>=2b0/5`;
- the non-invariance calculation (7.1), and the exact model (5.5) showing that
  zero flux does not imply absolute error smallness.

Not shown, and still named sorries in the program:

- `(GRAPH)`: the exact `C^5` invariant graph, including the missing
  lambda-dependent transform step and Theorem L/L2, CH-lambda, RC;
- `(ERR)`: the analytic normal-form/comparison estimates P0--P3 or ND and the
  return-comparison inputs;
- `(TW)`: ND and ROWS;
- `(DEN0),(DEN4)`: NFR/S3 and the complete differentiated density quotient;
- `(FLUX)`: the graph/orbit/exactness joins on the full strip;
- `(C4F)`: its real-map inputs and finite product-rule enumeration.

Thus the assembly is a complete implication, not strict closure. It does not
repeat the claim that `(GRAPH)` or `(ERR)` has been supplied unconditionally.

Run:

    uv run chemlean three_bodies/leaves/h4-k2-graph-absolute-assembly.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-absolute-assembly.chem.py
    uv run ruff check three_bodies/leaves/h4-k2-graph-absolute-assembly.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k2-graph-absolute-assembly.chem.py

Exact outputs are reported in the structured result. No float run is used as
proof. Full-repo tests and `general_theorem --sorries` belong to the final judge.
