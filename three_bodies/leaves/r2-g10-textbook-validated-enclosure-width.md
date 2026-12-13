# r2-g10-textbook-validated-enclosure-width

Serves g10-textbook. Program:
[`r2-g10-textbook-validated-enclosure-width.chem.py`](r2-g10-textbook-validated-enclosure-width.chem.py).

**Status: reduced.** The statement as given is ill-posed in two places (section 1). The corrected
statement (Theorem 3) is proved by hand from three textbook steps S0, S1, S2. The discrete part
(Gronwall by induction, the bootstrap step, the need for n eps to vanish) is checked by chemlean.
S0, S1, S2 and one fact about exp are named `sorry`s, and each has a hand proof or a textbook
name below. Nothing here is a float run.

## Sources and joins

Sources, none read: Lohner 1987, Makino and Berz, Tucker 2011 "Validated Numerics", Neumaier
"Interval Methods for Systems of Equations". All are recalled from memory and were **not read**.
Nothing rests on them. The proofs below are my own, from calculus. Gronwall is textbook.

Joins by reading, checked by no program (the same list is at the top of the program):

- J1. S2 (the width recursion of the step) follows from the form of the step, section 2.
- J2. S0 (a priori enclosure) is a Picard argument, shown in section 3.
- J3. S1 (Taylor remainder in the hull) is the integral form of Taylor, shown in section 3.
- J4. `E = exp(lambda h)` gives `E >= 1 + lambda h` and `E^N = exp(lambda T)`. Textbook.
- J5. Theorem 2 is one step. The induction over k with the guard is by reading (section 5).
- J6. The choice of h0, rho, theta in Theorem 3 is plain epsilon-delta, section 5.
- J7. That a real implementation (interval arithmetic with rational endpoints) meets the
  hypotheses of section 2 is by reading. The model of the step is an abstraction of the
  methods named above, and I did not check it against their papers.

## 1. What is wrong with the statement as given

The lemma says: width after N steps is at most `exp(L T)(delta + N eps + C h^p T)`, and this
tends to 0 as `(delta, eps, h) -> 0`. Two problems.

**(a) `eps` alone is not enough.** The term `N eps` equals `T eps / h`. It tends to 0 only if
`eps / h -> 0`. This is not a defect of the proof. It is necessary. If each step widens the box
by at least `eps` (outward rounding does exactly that), the width after N steps is at least
`delta + N eps`. The program shows this by induction (`rounding_alone_forces_n_eps`). So
"tends to 0 as (delta, eps, h) -> 0" is false for `eps = h^0.5`, say, even with delta = 0:
the width is at least `T h^(-1/2)`, which blows up. **Corrected:** the limit is taken with
`eps / h -> 0`, or equivalently with `N eps -> 0`.

**(b) The factor `1 + L h` is not what the mean value form gives.** The recursion
`w_{k+1} <= (1 + L h) w_k + C h^(p+1) + eps` would need the one step map to have Lipschitz
constant at most `1 + L h`. The Taylor polynomial map `Phi_p(x) = x + h f + ... + h^p f^[p]`
has Jacobian `I + h Df + O(h^2)`, so its norm is `1 + L h + C2 h^2`, not `1 + L h`. And the
mean value form `Phi_p(m) + J(X)(X - m)` has an enclosure `J(X)` of the Jacobian over the
whole box X, which adds a term proportional to the width of X. So the width recursion is
quadratic: `w' <= (1 + (L + C2 h) h + K h w) w + b` (S2 below). I do not claim the literal bound
with `L` is false. I claim it does not follow from the stated data, and I do not have a proof
of it. **Corrected:** `L` is replaced by `L + eta` for any `eta > 0`, once h and the data are
small enough. The limit statement is unchanged, and the bound is sharp as `eta -> 0`.

**(c) A precision.** "C bounds the (p+1)-st Taylor coefficient" is too loose. The remainder
enters the enclosure as an interval, the hull of `f^[p+1]` over the a priori box, times
`h^(p+1)`. Its width is at most `2 sup |f^[p+1]|` (sup norm), so take `C := 2 sup_V |f^[p+1]|`.
Also `eps` must be defined as the widening of the width per step (two endpoints rounded by
`eps/2` each, or one by `eps`). With rounding `eps` on each side, use `2 eps`.

## 2. The setting, made precise

Norm: sup norm on R^n. `f` is C^(p+1) on open `U`, `p >= 1`. Notation `f^[1] = f` and
`f^[j+1] = (1/(j+1)) Df^[j] f`. Then `f^[j]` needs `j - 1` derivatives of f. The flow satisfies
`(1/j!) d^j/dt^j phi_t(x) = f^[j](phi_t(x))`.

`K0` is compact in `U`. `Gamma = { phi_t(x) : x in K0, t in [0,T] }` is compact in `U`
(continuity of the flow on its open domain; this is the hypothesis "phi_t(K) is a compact
subset of U" made explicit as "defined on [0,T] and in U"). Pick `r > 0` such that the closed
`2r`-neighbourhood `V2` of `Gamma` is in `U`. Let `V` be the closed `r`-neighbourhood. These are
compact. On `V2`:

- `M = sup |f|`.
- `L = sup |Df|` (operator norm for the sup norm). If `x, y` are in V and `|x - y| <= r`, the
  segment lies in `V2`, so `|f(x) - f(y)| <= L |x - y|`. (This is the Lipschitz constant used.
  It is a Lipschitz constant on V for nearby pairs, which is all that is used.)
- `C = 2 sup |f^[p+1]|` (needs only C^p, so f in C^(p+1) is more than enough here).
- `C2 = sum_{j=2}^{p} sup_V |D f^[j]|` (zero if p = 1). Since
  `D Phi_p = I + sum_{j=1}^{p} h^j D f^[j]`, we get `|D Phi_p(x)| <= 1 + h L + C2 h^2` for
  `x in V` and `0 < h <= 1`.
- `K` is a constant with `Lip(D Phi_p) <= K h` on V2 for `h <= 1`, and with the interval
  extension `J` of `D Phi_p` having `w(J(X)) <= K h w(X)` for boxes X in V. This uses that
  `D^2 Phi_p` is continuous (it involves `p + 1` derivatives of f, which is where C^(p+1) is
  used) and that the interval extension used is Lipschitz (a natural extension of a
  composition of arithmetic operations and of derivatives of f is). That the implemented
  extension is Lipschitz in this sense is hypothesis H-ext. It holds for natural interval
  extension and for automatic differentiation of such. **It is a hypothesis, not shown.**

**The step.** For a box `X` in V of width `w`, with midpoint `m`:

```
S_h(X) = round_eps( Phi_p(m) + J(X) (X - m) + h^(p+1) R )
```

where `B~` is a box with `phi_s(X) in B~` for `s in [0,h]` and `B~` in `V2` (the a priori
enclosure), `R` is an interval vector containing `f^[p+1](B~)` and of width at most `C`,
and `round_eps` widens the box by at most `eps` in width. Then:

- S0 (a priori enclosure). If `h M <= r` a box `B~` in `V2` exists. See section 3.
- S1 (validity). `phi_h(X) in S_h(X)`. See section 3.
- S2 (width). `w(S_h(X)) <= (1 + (L + C2 h) h + K h w) w + C h^(p+1) + eps`.

**Proof of S2 (hand join J1).** For an interval matrix `J` and a box `X - m` of radius `w/2`,
`w(J (X - m)) = sum_j |J_ij| w_j <= |J|_inf w` in sup norm. `|J|_inf` (the largest absolute
value in each entry, row sums) is at most `sup_X |D Phi_p| + w(J) <= 1 + hL + C2 h^2 + K h w`.
The remainder box adds its own width, at most `C h^(p+1)`, and the rounding adds `eps`.
Widths of sums of boxes add. This gives S2. QED, by reading.

## 3. S0 and S1 (textbook, short proofs)

**S0.** Let `X` be a box in V and `h M <= r`. Put `B~ = X + [-hM, hM]^n`. Then `B~` is in `V2`
(it is within `hM <= r` of V), and it is compact. Let `y(s) = phi_s(x)` with `x in X`. Suppose
`y` leaves `B~` and let `s* <= h` be the first exit time. On `[0, s*]`, `y` is in `B~` in `V2`,
so `|y'| <= M` and `|y(s*) - x| <= s* M <= h M`. So `y(s*)` is in `B~`, and it is not on the
exit side, which contradicts the choice of s* (the exit needs a point at distance more
than `hM` from x, by continuity). So `y` stays in `B~` on `[0, h]`, and the flow exists there
because `B~` is compact in U (no blow up). QED.

**S1.** Taylor with integral remainder for `s -> phi_s(x)` (C^(p+1) in s):
`phi_h(x) = sum_{j<=p} h^j f^[j](x) + h^(p+1) int_0^1 (p+1) (1-s)^p f^[p+1](phi_{sh}(x)) ds`.
The weight `(p+1)(1-s)^p` integrates to 1, so the integral lies in the convex hull of
`f^[p+1](B~)`, which lies in the interval hull `R`. This is the sup-norm vector form of the
remainder (no Lagrange-form point is used, since that is false for vectors). Then the mean
value theorem on `Phi_p`: for `x in X`, `Phi_p(x) in Phi_p(m) + J(X)(x - m)` (rows of the
interval Jacobian contain the Jacobian along the segment, and X is convex). QED.

## 4. What chemlean checks

Variables: `w` is the width, `lh = lambda h`, `b` the per step addition, `E` a growth factor,
`Q` a row with `Q_0 = 1`, `Q_{k+1} = E Q_k`.

1. `discrete_gronwall_by_induction`. Given `lh >= 0`, `b >= 0`, `w0 >= 0`, `E >= 1 + lh`, and
   the step `w' = (1 + lh) w + b - s` with `0 <= s <= (1 + lh) w + b`, the invariant
   `w_k <= Q_k (w0 + k b)` (with `w_k >= 0`, `Q_k >= 1`) holds for all k. Shown by `repeats`.
   The slack `s` is how an inequality is turned into a step; `each` is assumed, and it is the
   hypothesis `0 <= w_{k+1} <= (1 + lh) w_k + b`. This is stronger than the lemma asked for
   in one way: it needs no `lambda > 0` and no division by `lambda h`. The lemma's
   `(e^{LT} - 1)/(L h)` form is replaced by the weaker-looking but simpler
   `e^{lambda T} N b`, which is what the lemma's summed form says anyway. (The sharper
   `b (e^{lambda T} - 1) / (lambda h)` is at most this, since `e^x - 1 <= x e^x`.)
2. `bootstrap_step_keeps_the_a_priori_bound`. With `w <= rho`, `E >= 1 + lh + kap rho`, the
   quadratic step `w1 <= (1 + lh + kap w) w + b` keeps `w1 <= (E Q)(w0 + (n+1) b)`.
3. `rounding_alone_forces_n_eps`. See 1(a).

Unshown, named `sorry`s: S2, S0, S1 (as above, shown by hand) and
`power_of_the_growth_factor_is_exp_lambda_T` (J4: `exp(x) >= 1 + x`, `exp(a)^N = exp(N a)`).
`--sorries` lists exactly these four and no other. The program does not use the proofs in
sections 2 and 3.

## 5. The corrected theorem and its proof

**Theorem 3.** Let f, K0, T, p, r, M, L, C, C2, K be as in section 2 and let the validated
step satisfy S0, S1, S2 (the step of section 2 does). For every `eta > 0` there are `h0 > 0`
and `theta > 0` such that for every `h <= h0` with `N h = T`, every `eps >= 0`, and every box
`B0` in K0 of width `delta`, whenever

```
theta_data := delta + N eps + C h^p T  <=  theta,
```

the iterated boxes `X_0 = B0, X_{k+1} = S_h(X_k)` are all defined (an a priori enclosure exists
each time), contain `phi_{kh}(B0)`, and have width

```
w(X_N) <= exp((L + eta) T) (delta + N eps + C h^p T).
```

In particular the width tends to 0 as `delta -> 0`, `h -> 0`, `N eps = T eps/h -> 0`, with T fixed.

*Proof.* Choose `rho = min(r/2, eta/(2K))` and `h0` so that: `C2 h0 <= eta/2`, `K rho <= eta/2`,
`h0 M <= r/2`, `h0 <= 1`. Put `lambda = L + eta`, so `L + C2 h + K rho <= lambda`. Choose
`theta` with `exp(lambda T) theta <= rho`.

Let `b = C h^(p+1) + eps`, so that `N b = C h^p T + N eps` (since `N h = T`), and
`w0 = delta`. Let `E = exp(lambda h)`; then `E >= 1 + lambda h >= 1 + (L + C2 h + K rho) h`
(J4), and `Q_k = E^k = exp(lambda k h)`.

Claim: for k = 0, ..., N, (i) `X_k` is defined and contains `phi_{kh}(B0)`, (ii)
`w_k <= Q_k (delta + k b)`. Induction on k (this is J5, by reading; each step is Theorem 2 of
the program with `kap = K h`, and the guard `rho` is given by the following).

- `k = 0`: `w_0 = delta <= theta <= rho` (as `Q_0 = 1`, `exp(lambda T) >= 1`).
- Step k to k+1 (k < N): by (ii), `w_k <= Q_k(delta + k b) <= Q_N(delta + N b) = exp(lambda T)
  theta_data <= rho <= r/2` (monotone in k since `Q` and `k b` do not decrease). So `X_k` is
  within `r/2` of the true trajectory point, which lies in Gamma, so `X_k` is in V and
  has width at most `r/2`. S0 gives the a priori enclosure, S1 gives (i), and S2 gives
  `w_{k+1} <= (1 + (L + C2 h) h + K h w_k) w_k + b`. The program's theorem
  2 with `lh = (L + C2 h) h`, `kap = K h`, `rho` as above and `E >= 1 + lh + kap rho` gives
  `w_{k+1} <= E Q_k (delta + (k+1) b) = Q_{k+1}(delta + (k+1) b)`. This is (ii).

At `k = N`: `w_N <= exp(lambda T)(delta + N b) = exp((L+eta)T)(delta + N eps + C h^p T)`.
The limit statement follows: the right side is at most `exp(lambda T)` times a quantity that
tends to 0 (note `C h^p T -> 0` since `p >= 1`). QED, given S0, S1, S2 and J4, J5, J6.

(The step "X_k within r/2 of Gamma" is the place the hypothesis that the enclosure stays inside
V is used. That is the "precise hypothesis" the lemma asked for. Here it is not assumed. It is
derived by the bootstrap, and it holds exactly when `theta_data <= theta`. For data above
`theta` the width may leave V and nothing is claimed.)

**What is not claimed.**
- Nothing about T growing, long time, or chaos: `exp(L T)` is huge and the theorem says
  nothing for fixed (delta, eps, h) as T grows.
- Nothing about boundary equality tests: a box that touches a boundary is undecided at every
  positive width, and the limit of width 0 says nothing about an exact boundary point.
- Nothing about the cost: `h0` and `theta` are not computed.
- The theorem is for the model of section 2, one family of validated steps. A different
  method (a Taylor model with preconditioning, say) has its own S2. Preconditioning changes
  the recursion, and the corrected theorem has to be redone for it. I did not.
- If `f` has a pole in `V2` (the three body field has one at a collision), `r` is limited by
  the distance to collision along `Gamma`, and so are `M, L, K, C`. The lemma is for the
  field's analytic part away from collision, and the hit distance of the problem fixes this.

## 6. Consequences for the three sorries it serves

- `validated_enclosure_converges` (a7), `validated_enclosure_width_tends_to_zero` (s2): use
  Theorem 3 with `eps / h -> 0`. Their statement `exp(L T)(delta + C h^p T)` has `eps = 0`;
  that case is covered, and `L` is replaced by `L + eta`. If their text says "exp(LT)" then the
  text is slightly off; with `eta` it is right. Their dependence on a priori enclosure is
  derived here, not assumed.
- Any use in a5 or s2 with a rational rounding `eps` per step must take `eps = o(h)`, for
  instance `eps = h^2`. A fixed working precision (fixed eps) does not give convergence as
  h -> 0, and the program shows the width grows like `T eps / h`.

## 7. Remaining unshown

1. Hypothesis H-ext (Lipschitz interval extension of `D Phi_p`) is a hypothesis on the
   implementation, shown for the natural extension only by reading.
2. J7: that the model step is what the named methods do. I did not read them.
3. The four named `sorry`s of the program have the hand proofs of sections 2 and 3, not a
   checked proof. J4 is textbook.
