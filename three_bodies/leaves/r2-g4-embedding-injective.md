# r2-g4: the twist-plus-small-perturbation map on the annulus is an embedding

Status: **proved** (hand proof in this file; no chemlean program, see the end).

Serves: h43-herman-hypotheses-and-separation, hypothesis (a). It replaces the
read join "F is an embedding because f_h is a homeomorphism" by a direct argument.

## Joins made by reading

None of these is checked by a program. They are all textbook facts.

- J1. Mean value inequality on a convex set for a C^1 function.
- J2. An injective immersion of a compact manifold with boundary into a manifold
  is an embedding (a continuous bijection from a compact space to a Hausdorff
  space is a homeomorphism onto its image).
- J3. A C^1 function on the closed strip R x [-1,1] has one-sided derivatives at
  the boundary which are continuous, so J1 holds on the closed strip.

## Sources

Elementary; own argument. Nothing was quoted from a paper. J1 to J3 are
standard (any analysis text) and were not looked up for this note.

## Statement

Let A_1 = T x [-1,1], with T = R/Z. Let phi : A_1 -> R be C^1 and let
eps be in [0, 1/4]. Assume

    |d_theta phi| + |d_r phi| <= eps    at every point of A_1.

Let gamma be real. Define

    F(theta, r) = ( theta + gamma + r  mod 1 ,  r + phi(theta, r) ).

Then F : A_1 -> T x R is C^1, its differential is invertible everywhere, and F
is injective. Hence (J2) F is an embedding.

Remarks on the hypotheses.

- The bound |phi| <= 1/2 is not used. It only says the image lies in
  T x [-3/2, 3/2].
- The proof works for every eps < 1, not only eps <= 1/4. The value 1/4 is
  not needed. (Shown at the end of step 3.)
- The statement is well posed and true as written. Nothing needs correcting.

## Proof

### Step 1. F is C^1

Both components are sums of C^1 functions. The first is a translate of
theta + r, which is well defined mod 1. So F is C^1 into T x R.

### Step 2. The differential is invertible

In the coordinates (theta, r) on the source and (theta, s) on the target,

    DF = [ 1        1       ]
         [ phi_t    1+phi_r ]

where phi_t = d_theta phi and phi_r = d_r phi. The determinant is

    det DF = 1 + phi_r - phi_t  >=  1 - (|phi_r| + |phi_t|)  >=  1 - eps  >=  3/4.

This is at least 1/2, as the leaf asks, and it is positive. So F is an
immersion at every point, including the boundary r = +-1 (J3).

### Step 3. F is injective

Lift to the strip S = R x [-1,1]. Write phi also for the lift. It is C^1 and
periodic in theta with period 1. S is convex.

Suppose F(x) = F(y) with x, y in A_1. Choose lifts x = (t, r) and y = (t', r')
in S. Both coordinates of F being equal means:

    (i)  r + phi(x) = r' + phi(y),
    (ii) (t + r) - (t' + r') is an integer k.   (gamma cancels)

Replace the lift y by y + (n, 0) for a suitable integer n. This does not
change phi(y), r', or the point of A_1. It changes k by an integer. Choose n so
that

    |dt| <= 1/2,   where dt = t - t'.

Put dr = r - r'. Then (ii) says dt + dr = k for some integer k (new k).

**Lipschitz bound.** The segment from y to x lies in S. Let m = max(|dt|,|dr|).
By J1 there is a point z on the segment with

    phi(x) - phi(y) = phi_t(z) dt + phi_r(z) dr,

so
    |phi(x) - phi(y)| <= (|phi_t(z)| + |phi_r(z)|) m <= eps m.

By (i), dr = -(phi(x) - phi(y)), hence

    (L)   |dr| <= eps m.

**Case 1: m = |dr|.** Then (L) reads |dr| <= eps |dr|. As eps < 1, dr = 0.
Then m = 0, so dt = 0 too.

**Case 2: m = |dt| > |dr|.** Then (L) gives |dr| <= eps |dt| <= eps/2 <= 1/8.
So
    |k| = |dt + dr| <= 1/2 + 1/8 < 1.

Since k is an integer, k = 0. Then dt = -dr, so |dt| = |dr|, which contradicts
|dt| > |dr|. So Case 2 does not occur.

(With eps < 1 only, the same chain gives |k| <= 1/2 + eps/2 < 1.)

Hence dt = dr = 0: the two lifts coincide, so x = y in A_1. F is injective.

### Step 4. Conclusion

A_1 is a compact manifold with boundary, F is C^1, injective, and an immersion
(steps 1 to 3). By J2, F is a homeomorphism onto the compact image F(A_1)
in T x R, so it is an embedding. QED.

## What this changes in h43

- Hypothesis (a) of the leaf needs only: phi is C^1 on A_1 with
  sup(|d_theta phi| + |d_r phi|) <= eps <= 1/4. The global homeomorphism f_h and
  the chart no longer enter for injectivity. This note does not say how the
  leaf's chart produces phi with that bound; that stays whatever the leaf says.
- The result is independent of H41. It uses no dynamics.
- One check for the leaf: the leaf must give phi as periodic in theta (a
  function on T x [-1,1]). If phi has a different period, rescale theta first
  and recompute the bound on eps; this note does not treat that case, and
  nothing here rests on it. The leaf's normalisation is period 1.

## Hand joins and sorries

- No `sorry`. Every step of the argument is written above.
- Joins by reading: J1, J2, J3 only.
- No chemlean file was written. The proof is a real-analysis inequality chain
  (mean value theorem, integer rounding), and chemlean has no part of the
  prover for it that would check more than a restatement of the steps. Writing
  one with the inequalities as `sorry` would add nothing. Run `--sorries` is
  therefore not applicable here.
- This is a proof, not a float run. No numbers were computed.
