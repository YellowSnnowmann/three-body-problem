# Independent review: H5 J3 extended-cylinder Lipschitz bounds

Review of [h5-extended-cylinder-lipschitz.md](h5-extended-cylinder-lipschitz.md), for that
micro-lemma only. The proof was not edited, no agent was launched, and no commit was made.

## Verdict

**Sound, conditional on the explicitly named fixed-band return-map and graph inputs.**
**strict_closed: true** for this micro-lemma after independent review.

The smoothing derivative, graph composition, global Banach inverse, inverse Lipschitz constant,
and descent to the cylinder are all correct. The constant
`bL = 2 C_F (2 + C_sigma) p^9` and the strict margin are valid. I found no hidden `O_d` constant,
no missing collar or exterior case, no inverse-norm conversion error, and no stronger smallness
hypothesis beyond the stated `K p^9 <= 1/2`.

There are two non-blocking source/notation corrections and one minor threshold wording issue,
listed under Findings. None is used to hide a mathematical step. This verdict does not prove the
return-map estimates or graph existence, does not close the whole H5 child, and does not promote
any parent.

## Sources actually read

* [note 184](../notes/184-b-polar-band.md), all 443 lines. In particular, lines 190-191 give the
  fixed-band exact-map estimates; lines 248-272 define `T = t/p^12`, the scaled return map and its
  extension; lines 274-306 give the graph map, iteration and limit; lines 393-423 give the base
  comparison on the extended cylinder.
* [h5-extended-cylinder-lipschitz.md](h5-extended-cylinder-lipschitz.md), all 215 lines.
* [h5-note184-source-audit.md](h5-note184-source-audit.md), all 314 lines, especially B.3-B.4.
* [h5-two-sided-zero-threshold-decay.md](h5-two-sided-zero-threshold-decay.md), all 200 lines,
  especially (H3)-(H4), the constant comparison and the remaining J3 join.
* [h41-graph-transform-gap.md](h41-graph-transform-gap.md), all 385 lines, to check the actual
  graph regularity, operator-norm convention, bounded-displacement input and inverse argument.
* [h43-herman-hypotheses-and-separation.md](h43-herman-hypotheses-and-separation.md), all 354
  lines, especially section 5's global contraction argument on the cylinder.
* [r2-g2-graph-transform-d-dependent-constants.md](r2-g2-graph-transform-d-dependent-constants.md),
  all 336 lines, to check which constants depend on `d` and which graph bounds are conditional.
* [h5-two-sided-zero-threshold-decay-strict-assembly.md](h5-two-sided-zero-threshold-decay-strict-assembly.md)
  and its review, read in full, to separate this micro-lemma from the whole-child blockers.
* [h4-k8-topology-centred-uniform-lipschitz.md](h4-k8-topology-centred-uniform-lipschitz.md), read
  in full. Its separate `d`-uniform centred-chart problem is not an input to this fixed-`d` lemma.

No external paper was used. No float computation was used.

## Independent checks

### 1. Domain and availability of the wider-band inputs

Note 184 states its exact-map estimates for each fixed band (lines 190-191), and its scaled return
map has base `x = (lambda,T)`, `T = t/p^12`, and normal domain `|y| <= 1` (lines 248-260). Choosing
the slightly wider fixed band `W` before applying those estimates is therefore legitimate. Its
constant may depend on `d` and `W`; the leaf names it `C_F(d,W)` and freezes it before taking `p`
small. This is exactly the fixed-`d` scope of the parent, not an unannounced `d`-uniform claim.

A fixed smooth cutoff between fixed nested bands `B` and `W`, constant on outer collars, has a
finite fixed derivative bound `C_sigma`. Extending by its two end values covers both unbounded
ends of the `T`-cylinder. There is no missing domain at a collar or outside `W`.

The graph bound includes the uniform norm, so `|h| <= p^M <= 1`; hence evaluation of `A` at
`(x,h(x))` stays in the stated normal domain. Only the first derivative of `h` is needed.

### 2. Smoothing and scaling

With `s(T) = sigma(p^12 T)/p^12`,

    d s / dT = sigma'(p^12 T).

Consequently the `T`-partial of the smoothed increment is multiplied by `sigma'`, with no
`p^-12` factor. The lambda-partial is unchanged and the normal partial is unchanged. In induced
operator norms this gives

    ||D_x A~|| <= C_F (1 + C_sigma) p^9,
    ||D_y A~|| <= C_F p^9,

uniformly on the working band, transition collars and constant ends. The derivative of the base
identity is not smoothed, matching note 184 lines 267-272.

### 3. Graph composition and norms

Differentiating `B(x) = A~(x,h(x))` gives

    DB = D_x A~ + (D_y A~) Dh.

Thus

    ||DB|| <= C_F (1 + C_sigma + p^M) p^9
            <= C_F (2 + C_sigma) p^9 = K p^9.

The product `(D_y A~) Dh` is an operator product, so submultiplicativity is valid. If the source's
componentwise maximum derivative convention is used instead of an induced operator norm, conversion
costs only factors of the fixed dimensions 2 and 4. Absorbing those factors once into `C_F` adds no
`p`- or `d`-dependence. The graph term is `O_d(p^(9+M))`, not an unestimated `O_d(p^9)` with a new
constant.

### 4. Convex lift and forward estimate

The lift domain is all of `R^2`, hence convex. The mean value inequality applied to `B` gives
`Lip(B) <= ell`, where `ell = K p^9`. The triangle inequality then gives
`Lip(G) <= 1 + ell`. The proof states the looser forward constant `1 + 2ell`, which is valid and is
the constant needed simultaneously for the inverse.

### 5. Global inverse and inverse norm conversion

For each target `z`, `x |-> z - B(x)` is a contraction of the complete space `R^2`, with constant
`ell <= 1/2`. Its unique fixed point is exactly the unique solution of `G(x) = z`. This proves
global bijectivity, not merely local invertibility.

The reverse triangle inequality gives

    |G(u)-G(v)| >= (1-ell)|u-v|.

Substitution of `u = G^-1(w)`, `v = G^-1(z)` yields the genuine global metric estimate

    |G^-1(w)-G^-1(z)| <= (1-ell)^-1 |w-z|.

There is no conversion from a matrix norm to a vector norm left implicit. Finally,

    (1-ell)^-1 = 1 + ell/(1-ell) <= 1 + 2ell

because `ell <= 1/2`. Therefore both maps are `(1 + 2K p^9)`-Lipschitz. Inverse continuity also
follows from this estimate, so the lift is a homeomorphism.

### 6. Descent to the cylinder

Periodicity gives `G(lambda+n,T) = G(lambda,T) + (n,0)` for every integer `n`, and the unique
inverse lift has the same equivariance. For any two cylinder points, choose lift representatives
attaining the shortest angular distance, apply the lift estimate, and project. The same operation
works for the inverse. The global lift Lipschitz constants descend unchanged to the quotient
metric; no small-angle or local-chart restriction is needed.

Bounded displacement is also consistent with the construction: the smoothed base increments are
periodic in lambda and their `T`-arguments range over the fixed image of `sigma`, while `h` is
bounded. It is not being used as a substitute for bijectivity; Banach has already supplied that.

### 7. Margin and constants

Here `c = 2K = 2 C_F(2+C_sigma)`. Dividing

    2 C_F (2+C_sigma) p^9 < kappa_1 p^5

by `p^5 > 0` gives exactly

    2 C_F (2+C_sigma) p^4 < kappa_1.

This is the displayed condition (M), and it implies `bL < a` without changing the parent's rate.
The child's non-strict sufficient condition `2 c p^4 <= kappa_1`, with one common enlarged `c`, is
stronger and yields `bL <= a/2`; it is compatible with this lemma.

## Findings

### 1. Non-blocking notation correction: `D_(lambda,t)` must be `D_(lambda,T)`

Lines 51-57 of the leaf call (D1) the source's hypothesis but write `D_(lambda,t) A`. Note 184's
small `O_d(p^9)` derivatives at lines 248-260 are in the scaled variables `x = (lambda,T)` and `y`,
not unscaled `t`. The rest of the leaf correctly uses `D_x`, `x = (lambda,T)`, and obtains the
cutoff factor `sigma'` in the `T` column.

So the mathematical proof uses the correct source bound. Nevertheless, the label in (D1) should be
read and corrected as `D_(lambda,T)`. A literal `t`-derivative bound would not justify the same
`T`-derivative bound without a factor `p^12`; no such literal conversion is needed or used in the
actual proof.

### 2. Non-blocking source correction: the final graph is `C^5`, not `C^6`

The leaf's (G1) attributes `||h||_{C^6} <= p^M` to note 184. The iteration ball is `C^6`, but note
184 lines 299-302 explicitly say that compactness gives a **`C^5` limit** with the same bounds.
H41 says the same. Thus the available final-graph statement is

    h in C^5,    ||h||_{C^5} <= p^M

(up to the sharper fixed-point bound, which is not needed here). This does not weaken any step of
J3: only `|h| <= 1` and `||Dh|| <= p^M` are used. No extra graph regularity is smuggled into the
estimate, but the source attribution in (G1) overstates the regularity by one order.

### 3. Minor `K = 0` wording in the example threshold

The example says to omit “the second entry” if `K = 0`, but both displayed expressions involving
division by `K` are then undefined. For `K = 0`, omit both and require only `0 < p < 1`; the claims
then hold with `bL = 0`. For `K > 0`, the displayed strict threshold is correct.

## Closure boundary

For this micro-lemma, all steps after (D1) and the actually available `C^5` graph bound are shown
and independently checked. There is no `sorry`, open reduction, float argument, missing domain case,
or unproved composition inside the micro-lemma. Its strict closure is **true**.

The fixed-band return-map estimates and existence of the invariant graph remain named source inputs,
not results proved here. The whole two-sided H5 child still has its separately documented read joins
and chemlean language blockers. This review closes no parent or other child.

No chemlean run was needed: the review adds only this Markdown file and changes no program or proof
file. No proof, ledger, parent statement or canonical theorem was edited.
