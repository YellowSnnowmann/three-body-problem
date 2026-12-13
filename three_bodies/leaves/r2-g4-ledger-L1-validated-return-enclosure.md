# Lemma L1: validated return enclosure

Serves node g4-ledger (S2.NEXT_LAUNCH, M1.REENTRY_LAUNCH, P1.LAUNCH of
`LEAF_B.md`), kind computation. Round 2.

Status: **proved-conditional, with a corrected statement.**
Review note (round 2 check): Theorems 1-3 stand. The routine's own wrapping
rate in Theorem 4 was stated with the original-field constant; corrected
below to say it is not derived for the augmented field.
Soundness (a success is never a false enclosure) and termination are shown
by hand from textbook facts that are named below. The algebra under them is
checked by `r2-g4-ledger-L1-validated-return-enclosure.chem.py`. The claim
"uniformly for any T" is **false for success** and true only for soundness.
Completeness is reduced to one named sorry. See "Problems with the statement".

## Joins made by reading, and sources

- Hand join: Picard-Lindelof on a closed box with a weighted (Bielecki) norm
  gives existence, uniqueness and inclusion (Part C). Textbook. Not read here.
- Hand join: the Lagrange remainder for a vector Taylor series, one
  component at a time. Textbook. Not read here.
- Hand join: the mean value form of a Jacobian bound on a convex set.
  Textbook. Not read here.
- Hand join: Gronwall for the width recursion (Part E). The product bound
  `prod (1 + a h_k) <= exp(a sum h_k)` is the textbook `1 + x <= e^x`.
- Hand join: the operator norm of `D(u/|u|^3)` is `2/|u|^3`. The cleared
  form is checked by the program for `D = 3`. The step from the cleared form
  to the norm (divide by `N^(5/2)`, take the root) is by hand.
- Hand join: outward rounding. Every rational interval operation returns an
  interval that contains the real result. This is the definition of the
  arithmetic, not a theorem here.
- Hand join: autonomy. The field has no time in it, so a window
  `[t0, t0+T]` is a window of relative time `s in [0,T]`. `t0` itself need not
  be rational, and is never used.
- Sources: Lohner, Moore, Tucker, Makino and Berz are **not read** in this
  session. They are named only as where the textbook facts are. Nothing rests
  on an unread source except the three named sorries.
- Repo leaves `s2-validated-segment-floor.md`, `p1-certified-prefix.md`: only
  the headers were read, plus the program of the first. The augmented field
  of Part A is the same idea as in them. This leaf does not call them.
- Float runs: none made. No number here is a float result.
- chemlean sorries: `picard_a_priori_enclosure_gives_existence_and_inclusion`,
  `lagrange_remainder_encloses_the_taylor_step`,
  `validated enclosure convergence` (the textbook sorry the task names).

## Problems with the statement as given

1. **"Uniformly for any T" holds for soundness, not for success.** A success
   is a proof about the true orbit, so no `T` is a problem. But the routine
   can only succeed if the true orbit stays at gaps above `d` on the window.
   If the true minimum gap on `[t0, t0+T]` is below `d`, no run succeeds,
   whatever the box (at exactly `d` the test `Gsq >= d^2` is not excluded by
   soundness alone, but only a zero-width box could pass). And for a fixed box `B0` of positive width, the boxes
   `B_k` can leave the gap `>= d` region once `T` is large. So the true claim
   is: for each `T` there is a width bound `eps(T)`, and it is not `T`
   independent. See Theorem 4.
2. **The hypothesis "every `B_k` stays at squared gaps `>= d^2`" is not a
   hypothesis on the orbit. It is the test the routine runs.** It is checked
   in exact rational arithmetic, and a failure is reported. Stated this way
   the lemma needs no assumption on the orbit at all, and a success proves
   there is no collision on the window (Theorem 2, item 3).
3. **The energy sign and the fixed start `x` are not used.** `E(x) < 0` and
   rationality of `x` do nothing. The only input is the box `B0`. If the
   window starts at time 0, `B0 = {x}` is an exact point of width 0. If it
   starts at a crossing time `t0`, then `t0` is generally irrational and
   `B0` has to come from somewhere else. The box `B0` and the crossing-time
   interval are the job of `s2-transversal-exit-section` and of the interval
   Newton step of `s2-validated-segment-floor` (both have a named sorry
   there). This leaf takes `B0` as given.
4. **"Finitely many exact rational operations" needs a step cap.** Without a
   smallest step `hmin` the halving loop need not stop. The routine below has
   `hmin`, so it always stops, with success or a reported failure.
5. **The Lipschitz bound needs convexity.** The set `{gaps >= d}` is not
   convex. The mean value form is used on the box `B_k`, which is convex and
   which the test shows lies in `{gaps >= d}`. That is why the test is on
   the whole box and not on its centre.
6. **A box enclosure is of the flow of the whole box.** The lemma as given
   speaks of "the true state". The routine encloses the image of every state
   in `B0`. This is stronger, and it is what makes the Lipschitz estimate
   a statement about two orbits both inside the `B_k`.

## Setup

Bodies `i = 1,2,3`, masses `m_i > 0`, `G = 1` (a general `G` multiplies every
acceleration, and so multiplies `Lambda` below by `G`). Positions
`x_i in R^D`, `D = 2` or `3`. `M = m1+m2+m3`, `m_min = min m_i`.
Field, softening-free:

    x_i' = v_i,   v_i' = a_i = sum_{j != i} m_j (x_j - x_i) / |x_j - x_i|^3.

State `z = (x, v)`. Gap `r_ij = |x_i - x_j|`. The true orbit through a state
`z0` is the maximal solution. It may end at a collision. The lemma makes no
assumption that it does not.

## Part A. The polynomial field with no division

Add `rho_ij` for the three pairs, meant to equal `1/r_ij`. Put
`w = x_i - x_j`, `z' = v_i - v_j`:

    x_i' = v_i
    v_i' = sum_{j != i} m_j rho_ij^3 (x_j - x_i)
    rho_ij' = - rho_ij^3 (w . z').

This field `F` is polynomial of degree 4, on `R^(6D+3)`. It has no division
and no singularity. The constraint `c = rho^2 |w|^2 - 1` has
`c' = -2 rho^2 (w . z') c` (checked by the program for `D = 3`, theorem
`the_inverse_gap_constraint_is_invariant_in_space`). So `c = 0` at one time
gives `c = 0` for all time. On `c = 0`, `|w|^2 = 1/rho^2 > 0`: **a solution of
the augmented system that starts on the constraint never has a zero gap.**
This is used in Part C to get existence of the true orbit with no
assumption.

The Lie derivatives `F_j` (`F_0 = id`, `F_{j+1} = DF_j . F`) are polynomials
with rational coefficients. Their interval evaluation on a rational box uses
only `+`, `-`, `*` with outward rounding. Nothing else is needed. No square
root occurs, except in Part B step 4, where it is only a rational lower
bound.

## The routine V

Inputs, all rational: masses; a box `B0 = [z_lo, z_hi]` (and for the
augmented variables `rho_ij` the box `[1/r_hi, 1/r_lo]` with `r_lo, r_hi`
rational bounds on the gaps of `B0`); a floor `d > 0`; a horizon `T > 0`; an
order `p >= 1`; step bounds `0 < hmin <= hmax`.

Before starting, test the box `B0` at gaps `>= d` (step 4 below). If it
fails, report failure.

Loop with `Z_0 = B0`, `s_0 = 0`. While `s_k < T`:

1. Set `h = min(hmax, T - s_k)`.
2. **A priori box.** Find a rational box `B` with `Z_k + [0,h] F(B) subset B`,
   where `F(B)` is the interval evaluation. The usual way is to start with
   `B = Z_k + [0,h] F(Z_k)`, widen by a factor `(1+eta)`, and test the
   inclusion. If the test fails, halve `h`. If `h < hmin`, report failure and
   stop.
3. **Taylor step.** Put

       Z_{k+1} = sum_{j<p} h^j F_j(Z_k)/j!  +  h^p F_p(B)/p!   (interval value).

4. **Gap test.** For each pair and each coordinate `a`, let `delta_a` be the
   interval for `w_a` over `B` and let `g_a` be the distance from 0 to it
   (zero if it contains 0). The squared-gap lower bound over the step is
   `Gsq = g_1^2 + ... + g_D^2`. This is rational. If `Gsq < d^2`, report
   failure. Else record the rational `lower_k = a rational q with q^2 <= Gsq`.
5. Set `s_{k+1} = s_k + h`. Output the pair `(B_k = B, [s_k, s_{k+1}])`.

When `s_k = T`, report **success** with the list of `(B_k, s_k, s_{k+1},
lower_k)`.

## Theorem 1 (termination, finitely many rational operations)

For every rational input, V stops. If it succeeds, it has done at most
`T/hmin + 1` accepted steps and at most
`(T/hmin + 1)(log2(hmax/hmin) + 2)` trials of step 2.

Proof. Every accepted step has length at least `hmin` except possibly the
last, which has length `T - s_k > 0`. So `k hmin <= T` for the steps before
the last (program: `at_most_T_over_hmin_steps...`). Each step halves `h` at
most `log2(hmax/hmin)+1` times before the cap `h < hmin`. Each trial is a
finite number of rational additions and multiplications on interval
endpoints, since the `F_j` are fixed polynomials with rational coefficients.
Nothing is read from the orbit. QED

The bit size of the endpoints grows with `k`. A rounding to a bounded
denominator, always outward, keeps the proof unchanged. This is a cost
remark, not part of the lemma.

## Theorem 2 (soundness for every T)

Suppose V reports success on `B0` with horizon `T`. Let `z0` be **any**
state in `B0`, with `rho0 = 1/r0`. Then:

1. the true three-body orbit `z(s)` through `z0` exists on `[0, T]` (relative
   time);
2. `z(s)` lies in `B_k` for `s in [s_k, s_{k+1}]`, and `z(s_k) in Z_k`;
3. `min over pairs of r_ij(s) >= lower_k` for `s in [s_k, s_{k+1}]`. In
   particular the orbit has no collision on `[0,T]`, and every gap is
   `>= d` there.

This holds for any `T`, any masses, any `E(x)`. Failure never has a
conclusion. A false enclosure is not reachable.

Proof, by induction on `k`. Take `B0` to contain the lift of `z0`
(`B0` contains `z0` and its `rho` is in the `rho` interval, since `rho =
1/r` and the interval is outward). Assume the lift `y(s_k)` of the true state
(the augmented state with `rho = 1/r`) lies in `Z_k`, and the true orbit
exists up to `s_k` (for `k = 0` this is the given).

Existence and inclusion on `[s_k, s_{k+1}]`: `B` is a closed convex box and
`F` is polynomial, so Lipschitz on `B` with some constant `L_B`. Let
`T` map `C([0,h], B)` to functions by
`(T u)(t) = y(s_k) + int_0^t F(u)`. The inclusion
`Z_k + [0,h]F(B) subset B` makes `T u` take values in `B`. With the norm
`sup_t e^{-2 L_B t} |u(t)|` the map is a contraction of ratio `1/2`. So it has
a unique fixed point `u`, a solution of the augmented system on `[0,h]` with
`u(0) = y(s_k)`, valued in `B`. This is theorem
`picard_a_priori_enclosure_gives_existence_and_inclusion` (a named sorry in
the program, textbook).

The solution `u` satisfies the constraint (it holds at 0, and Part A). So
`|w|^2 = 1/rho^2 > 0` on `[0,h]`: `u` projects to a collision-free solution
of the 3-body field. The true orbit through `z(s_k)` agrees with it where
both exist (uniqueness for a locally Lipschitz field, off collisions), and the
maximal orbit extends over `[s_k, s_{k+1}]` since a solution exists there.
This gives item 1 and the first part of item 2.

Taylor step. For each component `c` of `y`, Lagrange gives
`y_c(s_k + t) = sum_{j<p} t^j y_c^{(j)}(s_k)/j! + t^p y_c^{(p)}(xi_c)/p!`
with `xi_c in [s_k, s_k+t]`. Here `y_c^{(j)} = F_{j,c}(y)`, a polynomial of the
state, and `y(xi_c) in B`. So `y_c^{(p)}(xi_c) in F_{p,c}(B)`, and
`y_c^{(j)}(s_k) in F_{j,c}(Z_k)`. Outward interval arithmetic then gives
`y(s_{k+1}) in Z_{k+1}`. This is theorem
`lagrange_remainder_encloses_the_taylor_step` (named sorry, textbook). It
completes the induction for item 2.

Gap bound. Let `w` be the true `x_i - x_j` at a time in the step. Its
component `a` lies in the interval over `B`, so `|w_a| >= g_a`. Then
`|w|^2 >= g_1^2 + ... + g_D^2 = Gsq >= d^2` (program: `a_positive_lower_end...`,
`a_negative_upper_end...`, `the_box_gap_test_implies_the_true_gap_above_d`).
This is item 3. QED

Consequence. A success is a proof, in exact rational arithmetic, that the
true orbit exists on the window and keeps all gaps `>= d`. This is the form
that S2, M1 and P1 can use.

## Theorem 3 (Lipschitz bound, in terms of 1/d^3 and the masses)

Let `B` be a convex set of states with `r_ij >= d` at every point, in the
original (not augmented) field. For states `z, z'` in `B` put
`dx = x - x'`, `dv = v - v'` and, with `|.|_inf` the maximum over bodies of the
Euclidean length,

    Lambda = 4 (M - m_min) / d^3,   L = sqrt(Lambda) = 2 sqrt(M - m_min) / d^(3/2),
    ||dz||_L = max( L |dx|_inf , |dv|_inf ).

Then `||F(z) - F(z')||_L <= L ||dz||_L`. Hence two orbits that stay in `B`
for a time `s` have `||dz(s)||_L <= e^{L s} ||dz(0)||_L`.

Proof.
(a) `a_i = sum_{j != i} m_j f(x_j - x_i)` with `f(u) = u/|u|^3`. Its Jacobian
is `Df(u) = (I - 3 u^ u^T)/r^3`. Cleared of `r`, `B = N delta - 3 (u.delta) u`
has `|B|^2 = N^2 |delta|^2 + 3 N (u.delta)^2` and
`4 N^2 |delta|^2 - |B|^2 = 3 N |u x delta|^2 >= 0` (program, `D = 3`,
theorems `the_square_of_the_cleared_jacobian_image`, `lagrange_identity`,
`the_jacobian_image_is_at_most_twice_the_vector_over_the_cube`). So
`|B| <= 2 N |delta|`, and `|Df(u) delta| = |B|/N^(5/2) <= 2 |delta|/r^3`.
The bound is sharp: along `u`, `B = -2 N u`
(program, `the_two_eigenvalues_are_one_and_minus_two`).
(b) The segment between `z` and `z'` lies in `B` (convex), so the mean value
integral form gives
`da_i = sum_j m_j int_0^1 Df(u_ij(t)) (dx_j - dx_i) dt`, and with `r >= d` on
the segment,
`|da_i| <= sum_{j != i} m_j (2/d^3)(|dx_j| + |dx_i|) <= 4 (M - m_i) |dx|_inf / d^3`.
The row sum of masses is `M - m_i` (program `the_row_sum_of_masses...`).
So `|da|_inf <= Lambda |dx|_inf`.
(c) `|dx'| = |dv|` and `|dv'| <= Lambda |dx|`. In the weighted norm,
`L |dx'| <= L |dv| <= L ||dz||_L` and `|dv'| <= L (L |dx|) <= L ||dz||_L`.
(d) For two solutions, the difference satisfies `dz' = A(t) dz` with `A` the
integral of the Jacobians, `||A||_L <= L`. So `||dz||_L` is differentiable
a.e. with derivative at most `L ||dz||_L`. Gronwall gives the factor
`e^{L s}`. (Named hand join. The scalar case of Gronwall is in chemlean;
the vector flow is not run in the program.) QED

So the explicit rate is `L = 2 sqrt(M - m_min) d^(-3/2)`, scaled by `sqrt(G)`
for a general `G`. For equal masses `m`, `M - m_min = 2m`, and
`L = 2 sqrt(2m) d^(-3/2)`. It is a bound, not an estimate of the actual rate.

**Rate in the routine, which is larger.** The interval Jacobian is not the
exact Jacobian. In coordinate max-norm each row of `|Df|` sums to at most
`(1 + 3 sqrt(D))/r^3` (entries `|delta_ab - 3 u^_a u^_b| <= 1 + 3 |u^_a| |u^_b|`
and `sum_b |u^_b| <= sqrt(D)`). The same count gives
`Lambda_alg = 2 (1 + 3 sqrt(D)) (M - m_min) / d^3`
and `L_alg = sqrt(Lambda_alg)`. For `D = 3` this is `Lambda_alg <= 12.4 (M -
m_min)/d^3`, about 3.1 times `Lambda`. The wrapping growth below uses `L_alg`.

**Caveat (added in review).** `L_alg` above is a bound for the interval Jacobian
of the *original* acceleration field only. The routine works on the augmented
field `F` with `rho`. Its Jacobian has entries such as `d rho'/d w = rho^3 z'`,
which is of size `|v_rel|/d^3` and so depends on a speed bound, not only on
`d` and the masses. So the rate of the routine's own width growth is **not**
derived here. Theorem 3 (true field) is unaffected. In Theorem 4 read
`L_alg` as a rate `L_F` of the augmented interval Jacobian on the a priori
box, with constants depending also on a velocity bound. That is part of the
named sorry.

## Theorem 4 (width growth and completeness, conditional)

Fix a rational `B0` of coordinate width `w_0` (in the weighted norm), and
suppose the true image of `B0` has all gaps `>= g* > d` on `[0,T]`, with
`kappa = g* - d`. Then for every `eta > 0` there are `p`, `hmax`, `hmin` and
a width bound `eps > 0` such that, if `w_0 <= eps`, V succeeds, and every
accepted box has

    width(B_k) <= e^{(L_alg + eta) s_k} ( w_0 + C h^p s_k ).

Here `C` depends on `d`, the masses, `p`, and sup bounds of the `F_j` on a
`kappa/2` neighbourhood of the true image. The constants `C` and `eps` are
**not derived here**. This is the named sorry `validated enclosure
convergence`.

What is shown by hand, and what is not.

- Shown (outline). Interval evaluation of a polynomial on a box of width
  `w` has width at most `lambda_j w`, where `lambda_j` is a bound on the
  absolute Jacobian of `F_j`. So the Taylor part of step 3 has width at most
  `w_k (1 + L_alg h + O(h^2))`, and the remainder part has width
  `h^p/p! * width(F_p(B))`. Since `B` is a box that contains `Z_k + [0,h]F(B)`,
  its width is `w_k + O(h)`, so the remainder adds `C h^{p+1}` per step, not
  zero when `w_k = 0`. After `T/h` steps this is `C h^p T`. The product of
  `(1 + (L_alg + eta) h)` over the steps is at most `e^{(L_alg+eta)T}`, by
  `1 + x <= e^x`.
- Not shown. That `C` does not blow up. It needs the `F_j` bounded on the
  neighbourhood: true by compactness and the gaps `>= d` there, but the
  explicit size, and the existence of an a priori box with `eta` small for
  every step, are the textbook part. They are the sorry.
- Result for exact starts. If `w_0 = 0` (the window starts at time 0 with
  rational `x`), no `eps` is needed. For any `kappa > 0` the choice
  `h` with `e^{(L_alg + eta) T} C h^p T < kappa/2` succeeds.

**Wrapping.** The factor `e^{L_alg T}` is not an artefact of the argument.
An axis-aligned box that contains a sheared or rotated image is larger than
the image. The routine as written has this loss at every step. Lohner's
QR scheme or Taylor models reduce it. They are not needed for the lemma.
(Hand remark, evidence only: in the Kepler problem, boxes of fixed width in
the semi-major axis shear linearly in `T`. This is the mean anomaly
`n = a^(-3/2)`. Not proved here and not used.)

## What follows for the users

1. **Certificate for one window.** For an exact start `x` and any `T`, a
   success of V proves, in exact rational arithmetic: no collision, all gaps
   `>= d`, on `[0,T]`. Theorem 2.
2. **Recognition in the limit.** For rational `x` and `T`, "the true minimum
   gap on `[0,T]` exceeds `d`" is recognized in finitely many rational
   operations, in the sense that some parameter triple makes V succeed
   (Theorem 4, `w_0 = 0`). The search over `(p, hmax, hmin)` is the
   dovetail over parameters. This needs the sorry. The boundary
   `g* = d` is never recognized. That is not a flaw: a grazing minimum
   is exactly the case no gap-floor certificate can settle.
3. **Window from a crossing time.** `B0` must contain the state at `t0`.
   If `t0` is only known to lie in a rational interval `[tau-, tau+]`, `B0`
   must contain the states over the whole interval, which is a union that
   widens `B0` by the time spread times the speed. This is a cost of the
   chain, not of this lemma. Autonomy makes the offsets `s_k` relative to
   `t0` regardless.
4. **No `T`-uniform success.** Use `eps(T)` from Theorem 4. For chains of
   many launches, the widths multiply by `e^{L_alg T_i}` at each window,
   unless `B0` for the next window is re-derived from a smaller object
   (for example by intersecting with an energy shell `E = E(x)` or a
   section). That is not part of this lemma.

## What is open

- Constants `C`, `eps` in Theorem 4. The sorry names them. A reader who
  accepts Makino and Berz or Lohner as a black box can close the sorry.
  Nothing in S2, M1 or P1 is supplied beyond what Theorem 2 gives.
- The choice of `B0` at a crossing time (item 3 above).
- The 3-body field has no extra singularity once `d > 0`, so no regularisation
  is needed here. Near-collision windows (small `d`) are where
  `Lambda` is large, and then `hmin` has to be small.

## Checks

```sh
uv run chemlean three_bodies/leaves/r2-g4-ledger-L1-validated-return-enclosure.chem.py
uv run chemlean --sorries three_bodies/leaves/r2-g4-ledger-L1-validated-return-enclosure.chem.py
```

The first reports 13 theorems with three resting on `sorry` (the three
named above) and five on assumptions (`given` inequalities). The second lists
only those three sorries.
