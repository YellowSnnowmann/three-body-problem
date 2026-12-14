# H5 J3. Forward and inverse Lipschitz bounds on the extended cylinder

Parent: `h5-two-sided-zero-threshold-decay`, join **J3**. This note attacks only the
smoothing-extension gap identified in section B.4 of the direct source audit.

**Mathematical status: proved below, with explicit constants and thresholds.**
**strict_closed: true for this micro-lemma**, under the explicit fixed-band inputs (D1) and (G1).
The independent review checked the full hand proof; no chemlean program is needed for the
vector-calculus step, and no pending chemlean feature is used. The parent child remains open.

## Sources actually read

* [note 184](../notes/184-b-polar-band.md), all of sections 1 to 5 and the review boundary.
  Section 3 gives the graph map, its lift, the derivative bounds, and the smoothing extension;
  section 5 gives the base-orbit comparison on the extended cylinder.
* [h5-two-sided-zero-threshold-decay.md](h5-two-sided-zero-threshold-decay.md), sections 1 to 6,
  especially the exact (H4) hypothesis `bL < a`.
* [h5-two-sided-zero-threshold-decay-strict-assembly.md](h5-two-sided-zero-threshold-decay-strict-assembly.md),
  including its non-chemlean blockers and closure conditions.
* [h5-note184-source-audit.md](h5-note184-source-audit.md), especially sections B.3 and B.4.
* [h5-two-sided-zero-threshold-decay-strict-assembly.review.md](h5-two-sided-zero-threshold-decay-strict-assembly.review.md),
  for the earlier coordinate concern and the separate whole-child language blockers.
* [h43-herman-hypotheses-and-separation.md](h43-herman-hypotheses-and-separation.md), section 5,
  for the lift/Banach homeomorphism argument on the same extended cylinder.
* [r2-g2-graph-transform-d-dependent-constants.md](r2-g2-graph-transform-d-dependent-constants.md),
  sections 1 to 4, for the graph-size and graph-map derivative bookkeeping. Its other open inputs
  are not used here.
* [h4-k8-topology-centred-uniform-lipschitz.md](h4-k8-topology-centred-uniform-lipschitz.md), for
  the distinction between this fixed-`d` graph estimate and separate `d`-uniform questions. None
  of its unresolved `d`-uniform inputs is assumed here.

No external paper is used. No float computation is used.

## 1. Exact maps, domains, coordinates, and norms

Freeze `d` and then work for sufficiently small `p`, as note 184 does. Let `B` be the working
` t`-band and let `W` be the slightly wider fixed band used for the extension. The frequency and
return-map estimates of note 184 section 3 are available on `W`: its estimates are stated for
each fixed band, so choose `W` as that band before constructing the extension.

The unextended scaled return map on `W` is

    (x,y) |-> (F(x,y), D(T)y + r(x,y)),
    x = (lambda,T),   T = t/p^12,   y in R^4,   |y| <= 1.

Here `lambda` is the inner longitude modulo one. Its lift is real and has period one in the
perturbation. Put

    A(x,y) = F(x,y) - x.

The source's graph derivative hypothesis, written with one explicit fixed constant, is

    ||D_(lambda,T) A|| <= C_F p^9,       ||D_y A|| <= C_F p^9       (D1)

on the wider band and `|y| <= 1`. The constant `C_F = C_F(d,W)` is independent of `p`. If the
source norm is a maximum over entries rather than an induced operator norm, enlarge `C_F` by the
fixed dimension factor; this changes no exponent.

Choose a fixed smooth cutoff `sigma: W -> W` such that

* `sigma(t) = t` on `B`;
* `sigma` is constant on each outer collar of `W`;
* `|sigma'(t)| <= C_sigma` on `W`, with `C_sigma` independent of `p`.

The extension only changes the base increment to

    A~(lambda,T,y) = A(lambda, sigma(p^12 T)/p^12, y).

It is extended beyond `W` by those constant end values. This is exactly the effect of replacing
`t` in the increments by the smoothing function while leaving the base identity unchanged. The
normal coefficients `D` and `r` are smoothed in the same way for the graph iteration, but their
formulas are not needed for J3.

The invariant graph is `y = h(x)`, where `h` is periodic in `lambda` and, by note 184's graph
iteration on the extended cylinder,

    h in C^5,     ||h||_{C^5} <= p^M,       M sufficiently large and fixed.       (G1)

In particular `||Dh|| <= p^M <= 1` for `0 < p <= 1`. The map used in H5 is precisely the base map
on this graph,

    G(x) = F~(x,h(x)) = x + B(x),       B(x) = A~(x,h(x)),           (G)

not the full four-dimensional hyperbolic normal map. Its domain is the whole extended cylinder
`Z = S^1 x R_T`. Its lift, also called `G`, is on `R^2`, is periodic in the sense
`B(lambda+1,T) = B(lambda,T)`, and has bounded displacement `B`. On `B`, `G` agrees with the
unextended graph map.

Use the maximum norm on `R^2` and its induced operator norm. On `Z`, use the quotient metric:
the distance is the least lift distance over angular representatives. Derivative and Lipschitz
bounds are first proved on the convex lift and then descend by periodicity. This is the
maximum-component/derivative-norm convention of note 184 section 3.

## 2. Theorem (J3 with explicit constants)

Let

    K = C_F (2 + C_sigma),       c = 2K.

Suppose `0 < p <= 1`, `K p^9 <= 1/2`, and the fixed-band and graph bounds (D1), (G1) above.
Then the extended graph base map `G: Z -> Z` is a homeomorphism, and both `G` and `G^{-1}` are
globally `(1 + c p^9)`-Lipschitz.

Consequently, with H5's growth rate `a = kappa_1 p^5`, the required strict margin is

    bL = c p^9 < a

whenever, in addition,

    2 C_F (2 + C_sigma) p^4 < kappa_1.                              (M)

For example, all the smallness conditions hold when

    p < min(1, (2K)^(-1/9), (kappa_1/(2K))^(1/4)),

with both `K`-denominator entries omitted if `K = 0`, in which case only `0 < p < 1` is required.
This neither weakens nor replaces `bL < a`; it gives an
explicit sufficient threshold for exactly that inequality. If the same symbol `c` is used for the
base defect `bD` and `bL`, enlarge it to the maximum of the two source constants and then impose
`2 c p^4 <= kappa_1`, as in the child leaf.

## 3. Proof

### 3.1 Differentiate the smoothing extension

The chain rule gives

    d_T [sigma(p^12 T)/p^12] = sigma'(p^12 T).

Thus smoothing does **not** introduce a factor `p^-12`: the two scalings cancel exactly. For
every point of the extended lift,

    ||D_x A~(x,y)||
       <= C_F (1 + C_sigma) p^9,
    ||D_y A~(x,y)|| <= C_F p^9.                                  (1)

The first estimate includes both base columns. On the working band `sigma' = 1`, and on each end
collar `sigma' = 0`, but these formulas are not needed: the uniform bound by `C_sigma` covers
the working band, the transition collars, and both constant ends in one estimate.

Differentiating (G) now gives

    DG - I = D_x A~(x,h(x)) + D_y A~(x,h(x)) Dh(x).

By (1) and (G1),

    ||DG - I||
       <= C_F (1 + C_sigma + p^M) p^9
       <= K p^9.                                                    (2)

Set `ell = K p^9 <= 1/2`. Since the lift is convex, the mean value inequality applied to
`B = G - I` yields

    ||B(u) - B(v)|| <= ell ||u-v||,
    ||G(u) - G(v)|| <= (1 + ell) ||u-v||                            (3)

for all `u,v` in the lift. Periodicity and the quotient metric give the same forward bound on
`Z`. This proves the forward estimate with excess at most `K p^9`, hence also with excess
`c p^9 = 2K p^9`.

### 3.2 Global inverse and its Lipschitz bound

The inverse is global, not a collection of local inverse-function-theorem cases. For each fixed
`z` in the lift, the map

    x |-> z - B(x)

is a contraction with constant `ell < 1`, by (3). It has a unique fixed point `x`, which is the
unique solution of `G(x) = z`. Thus the lift is bijective. It descends to a homeomorphism of `Z`
because `B` is bounded and periodic. This is also the Banach argument already recorded for this
cylinder in h43 section 5.

For the inverse estimate, (3) and the reverse triangle inequality give

    ||G(u) - G(v)|| >= ||u-v|| - ||B(u)-B(v)||
                     >= (1-ell) ||u-v||.

Taking `u = G^{-1}(w)` and `v = G^{-1}(z)` therefore gives

    ||G^{-1}(w) - G^{-1}(z)|| <= (1-ell)^(-1) ||w-z||.

Finally `ell <= 1/2` implies

    (1-ell)^(-1) = 1 + ell/(1-ell) <= 1 + 2 ell = 1 + c p^9.        (4)

Periodic descent again preserves this bound. Equations (3) and (4) prove both claims of the
theorem. The margin (M) is immediate division by `p^5 > 0`. QED.

## 4. Coverage and remaining obligations

This proves the entire J3 statement on the extended cylinder, including both directions and all
points in the smoothing collars. It does not assume that the comparison orbit stays in `B`, and
it does not restrict to local cases. The just-proved global homeomorphism supplies the orbit
existence used in Part B: forward and backward iterates of `G` are defined everywhere.

The earlier source gap was the missing differentiation of `sigma`. Section 3.1 supplies that
step; the key cancellation is `p^12 * p^-12 = 1`. The only estimate inherited from note 184 is
(D1) on the slightly wider fixed band, together with its graph slope bound (G1). These are the
appropriate existing fixed-band inputs, not a new asymptotic claim and not a weakened domain.

For an independent reviewer, the exact checks are:

1. Verify that note 184's phrase “replace `t` in the coefficients and increments” gives the
   displayed `A~`, with `T = t/p^12` and no other change to the identity part.
2. Verify the two operator-norm terms in (1), including the graph term `C_F p^(9+M)`.
3. Verify the global Banach inverse and the factor `2` in (4), rather than merely a local
   derivative inverse.
4. Verify descent from the lift to the cylinder using shortest angular representatives.
5. Verify that `C_F` and `C_sigma` are frozen before `p -> 0`, so (M) gives `bL < a` without
   changing `a = kappa_1 p^5`.

No further mathematical estimate is missing for J3 under these fixed-band source inputs.
Independent review passed the micro-lemma and confirmed that only the `C^5` graph bound is needed.
The separate strict assembly of the whole two-sided child remains blocked by its already documented
language features and other read joins; this note does not claim to close that child.
