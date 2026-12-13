# r2-g10-textbook-validated-enclosure-width

Serves g10-textbook. Program:
[`r2-g10-textbook-validated-enclosure-width.chem.py`](r2-g10-textbook-validated-enclosure-width.chem.py).

**Status: refuted as stated; the corrected statement is reduced.** This is the second pass.

- The literal inequality `w_N <= exp(L T)(delta + N eps + C h^p T)` is **false** for the
  standard mean value form, with `L` the Lipschitz constant of f. Section 2 gives a counterexample
  in the plane, with one step, any order p, any valid interval Jacobian, and exact numbers. It
  fails at every box width `delta > 0` once h is small.
- The limit "width -> 0" is false unless `N eps -> 0` (pass 1, kept, checked by chemlean).
- The corrected theorem (section 4) has an explicit factor that tends to `exp(L T)`:
  `w_N <= exp(T (L + D h^p + K rho)) (delta + N eps + C h^p T)`. The `K rho` term is needed:
  the counterexample is exactly that term at work. The induction over all N steps, and the
  arithmetic that turns its invariant into the a priori guard, are now checked by chemlean (pass 1
  checked one step and joined the induction by reading).

Nothing here is a float run. The numbers in section 2 are exact or carry rigorous bounds
(chemlean's `sqrt` and `exp`, compared only where their bounds settle the question).

## Sources and joins

Sources, none read: Lohner 1987, Makino and Berz (Taylor models), Tucker 2011 "Validated
Numerics", Neumaier 1990 "Interval Methods for Systems of Equations". All are recalled from
memory and were **not read**. Nothing rests on them. "Standard mean value form" is taken to be the
step of section 1; I did not check it against their papers. The proofs are my own, from calculus.

Joins by reading, checked by no program (the same list is at the top of the program):

- J1. The width of the mean value form, row by row, is `sum_j mag(J_ij) w_j` (section 1).
- J2. The closed form of the flow of `f = (r, 0)` and of its Taylor polynomial (section 2).
- J3. S0 (Picard box) and S1 (integral Taylor remainder in the hull), section 3. Textbook.
- J4. `1 + x <= exp(x) <= 1 + x + x^2` for `0 <= x <= 1`, and `exp(a)^N = exp(N a)`. Textbook.
- J5. S3: `|D Phi_p(x)| <= exp(h L)(1 + D h^(p+1))` (section 3, short proof).
- J6. Hypotheses H-ext and H-rem on the interval extensions (section 3). These are assumptions on
  the method, not theorems.
- J7. The real sequence of widths meets the `each` of `guarded_gronwall_up_to_n` at step k,
  given its keeps at step k (section 4). The arithmetic of this is checked; the order of the
  argument is by reading.

## 1. The step and its width

Sup norm on R^n throughout. For a box X (a product of intervals) with midpoint m and widths
`w_j`, `w(X) = max_j w_j`. `f` is C^(p+1) on open U. Put `f^[1] = f` and
`f^[j+1] = (1/(j+1)) D f^[j] f`, so `f^[j](x)` is the j-th Taylor coefficient of `t -> phi_t(x)`.
The Taylor map is `Phi_p(x) = x + sum_{j=1..p} h^j f^[j](x)`.

The standard mean value form step is

```
S_h(X) = round( Phi_p(m) + J(X) (X - m) + h^(p+1) R )
```

where `J(X)` is any interval matrix that contains `D Phi_p(x)` for every x in X, `R` is an
interval vector that contains `f^[p+1]` of an a priori box `B~` (a box that holds `phi_s(X)` for
`0 <= s <= h`), and `round` widens outward by at most `eps` in width.

**J1 (width, by reading).** `X - m` has row j equal to `[-w_j/2, w_j/2]`. For an interval
`J_ij`, `J_ij [-a, a] = [-mag(J_ij) a, mag(J_ij) a]`, where `mag` is the largest absolute value
in it. Widths of a sum of intervals add. So row i of `S_h(X)` has width at least
`sum_j mag(J_ij) w_j`, and at most that plus `w(h^(p+1) R_i)` plus the width of `Phi_p(m)` as
computed plus `eps` (put the last two together into `eps`).

## 2. The counterexample to the literal inequality

**Data.** n = 2, `U = R^2 minus {0}`, `f(x, y) = (r, 0)` with `r = sqrt(x^2 + y^2)`. f is
C-infinity on U. Sup norm.

- Lipschitz constant. `|r(P) - r(Q)| <= |P - Q|_2 <= sqrt(2) |P - Q|_inf`, so `L <= sqrt 2` on
  all of R^2, on any V. (With the Euclidean norm L = 1, which only makes the claim harder.)
- Flow (J2). y stays fixed. `r' = x x'/r = x`, so `x'' = x` and
  `phi_t(x, y) = (x cosh t + r sinh t, y)`. Check: the derivative at t = 0 is `(r, 0)`, and
  `r(t) = x sinh t + r cosh t` keeps `r(t)^2 = x(t)^2 + y^2`.
- Taylor coefficients. Read off the series in t: `f^[j] = (x/j!, 0)` for even j and
  `(r/j!, 0)` for odd j. So `Phi_p = (c_p x + s_p r, y)` with `c_p = sum_{even j<=p} h^j/j! >= 1`
  and `s_p = sum_{odd j<=p} h^j/j! >= h`.
- Jacobian. `d/dx Phi_p,1 = c_p + s_p x/r` and `d/dy Phi_p,1 = s_p y/r`.
- C. `|f^[p+1]| <= r/(p+1)! <= 2.13/2 < 1.1` on the compact set `V = [1/2, 3/2]^2`, which holds
  the flow of the box below for `t <= 1/100` (speed `r <= 1.8`). The hull of `f^[p+1]` over V has
  width at most 2.2. Any honest reading of "C bounds the (p+1)-st coefficient" gives `C <= 4`. The
  program allows any `0 <= C <= 10`.

**The step.** `K = B = X = [3/4, 5/4]^2`, `delta = 1/2`, `N = 1`, `h = T = 1/100`, any `p >= 1`,
any `0 <= eps <= 1/10000`. Any valid `J(X)` contains the Jacobian at every point of X, so

- `mag(J_11) >= c_p + s_p (x/r)(5/4, 3/4) >= 1 + h 5/sqrt(34)`,
- `mag(J_12) >= s_p (y/r)(3/4, 5/4) >= h 5/sqrt(34)`.

The corner where `x/r` is largest is not the corner where `y/r` is largest. By J1, row 1 of
`S_h(X)` has width at least `(1 + h 5/sqrt 34) delta + (h 5/sqrt 34) delta = delta (1 + h c)`
with `c = 10/sqrt(34) = 1.7149...`. But `L <= sqrt 2 = 1.4142...`. The claim with `N = 1` reads
`w_1 <= exp(L h)(delta + eps + C h^(p+1))`, and

```
delta (1 + h c)                          >= 0.50857
exp(sqrt2 / 100)(1/2 + 1/10000 + 10/10^4) <= 0.50829
```

So the claimed inequality is false. The program checks this twice:
`one_step_beats_the_claimed_bound` with chemlean's bounded `sqrt` and `exp`, and
`one_step_beats_the_claimed_bound_symbolically` from `c >= 1.71`, `s <= 1.415` and
`exp(x) <= 1 + x + x^2` (J4), with no evaluation of exp. The two bounds come from `c^2 >= 50/17`
and `s^2 <= 2` (`the_corner_slope_is_above_171_hundredths`, `root_two_is_below_283_two_hundredths`). `the_corner_slopes_beat_the_lipschitz_constant`
checks `10/sqrt34 > sqrt2`.

**Every box width fails.** Take the box `[1 - d, 1 + d]^2` on the diagonal, `0 < d < 1`,
`delta = 2d`. The two corners `(1+d, 1-d)` and `(1-d, 1+d)` give
`c(d) = 2 (1 + d) / sqrt(2 (1 + d^2))`, and `c(d)^2 > 2` since `(1 + d)^2 > 1 + d^2`
(`the_diagonal_box_has_slope_above_sqrt2`). Let `g = c(d) - sqrt 2 > 0`. Then
`every_small_box_on_the_diagonal_fails_for_small_h` shows: if `h <= 1/10`, `eps <= h^2`, and
`h (2 delta + 2 (1 + C)) < g delta`, the one-step width `delta (1 + h c)` is above
`exp(L h)(delta + eps + C h^(p+1))`. So for every `delta > 0` the literal bound fails for all
small h. Since `g` is about `sqrt(2) d = delta / sqrt 2`, it fails once `h` is below about
`delta^2 / (4 (1 + C))`.

**What goes wrong.** L is a pointwise quantity: the row sum of `|Df|` at one point. The interval
Jacobian takes the largest entry of each row over the whole box, and those maxima sit at
different points. The excess is of the order of the width times the variation of `Df`, so it is
a term `K h w` in the rate, as in pass 1. It cannot be absorbed into `C h^p T`. It is not a
defect of a particular interval extension: the exact range does it.

**What the counterexample does not refute.**

- The limit statement in its corrected form (section 4): the excess tends to 0 with the width.
- Methods that are not the plain mean value form, such as Lohner's QR preconditioning or Taylor
  models with a linear part kept symbolically. Their widths are measured differently. I did not
  study them (sources not read).
- A fixed T with `h -> 0` and many steps. The same corner effect is there at each step, but I
  have not written out a fixed-T counterexample. Only `N = 1` (so `T = h`) is shown, which the
  lemma allows ("T > 0, T = N h").

## 3. The one-step facts

Let `K0` be the compact set of initial boxes, `Gamma = { phi_t(x) : x in K0, 0 <= t <= T }`,
which is compact in U by hypothesis. Pick `r > 0` with the closed `2r`-neighbourhood `V2` of
`Gamma` inside U, and let `V` be the closed `r`-neighbourhood. On `V2` put `M = sup |f|`,
`L = sup |Df|` (operator norm for sup norm), `D = sup |D f^[p+1]|`. `f^[p+1]` uses p derivatives
of f, so `D f^[p+1]` is continuous: this is where C^(p+1) is used.

**S0 (Picard box, textbook, J3).** If X is within `r/2` of Gamma and `h M <= r/2`, then
`B~ = X + [-hM, hM]^n` lies in V and holds `phi_s(X)` for `s in [0, h]`. Proof: a solution from
x in X moves at speed at most M while it is in V2, so it cannot reach distance more than `hM`
from x before time h; the first exit time argument of pass 1.

**S1 (validity, textbook, J3).** Taylor with integral remainder for `u -> phi_u(x)`:

```
phi_h(x) = Phi_p(x) + h^(p+1) int_0^1 (p+1)(1-s)^p f^[p+1](phi_{sh}(x)) ds.
```

The weight integrates to 1, so the integral lies in the convex hull of `f^[p+1](B~)`, inside R.
The mean value theorem row by row puts `Phi_p(x)` in `Phi_p(m) + J(X)(x - m)` (X is convex). So
`phi_h(X)` lies in `S_h(X)`.

**S3 (Jacobian of the Taylor map, J5).** For x within `r/2` of Gamma and `hM <= r/2`:
`|D Phi_p(x)| <= exp(hL)(1 + D h^(p+1))`.

*Proof.* `Y(s) = D phi_s(x)` solves `Y' = Df(phi_s(x)) Y`, `Y(0) = I`, and the arc stays in V
(S0). So `|Y(s)| <= 1 + int_0^s L |Y|`, and Gronwall gives `|Y(s)| <= exp(sL)`. Differentiate
the remainder of S1 in x, under the integral (the integrand is C^1 in x):
`D(phi_h - Phi_p)(x) = h^(p+1) int_0^1 (p+1)(1-s)^p Df^[p+1](phi_{sh} x) Y(sh) ds`, of norm at
most `h^(p+1) D exp(hL)`. Then `|D Phi_p| <= |Y(h)| + h^(p+1) D exp(hL)`. QED.

This replaces pass 1's bound `1 + hL + C2 h^2`. That bound was correct but loose: it put an `h^2`
error into the rate, where the true error is `h^(p+1)`.

**H-ext (assumption on the method).** For boxes X in V of width at most r,
`max_i sum_j w(J_ij(X)) <= K h w(X)`. It holds for the natural interval extension of
`I + sum_j h^j D f^[j]` (the identity is exact, and natural extensions of Lipschitz expressions
have width at most a constant times the box width). The last fact is standard interval analysis
(Neumaier, recalled, not read).

**H-rem (assumption on the method).** `w(R) <= C` whenever `B~` lies in V. If R is the exact hull,
`C = 2 sup_V |f^[p+1]|`.

**S2' (width recursion, by J1, S3, H-ext, H-rem).** Since `mag(J_ij) <= |d_j Phi_p,i(m)| + w(J_ij)`,

```
w(S_h(X)) <= ( exp(hL)(1 + D h^(p+1)) + K h w(X) ) w(X) + C h^(p+1) + eps.
```

## 4. The corrected theorem

**Theorem 4.** Under section 3, let `h <= 1`, `hM <= r/2`, `N h = T`, `B0` in K0 a box of width
`delta`, and put `theta = delta + N eps + C h^p T`. Let `0 < rho <= r/2` and

```
Lam = L + D h^p + K rho,    and suppose    exp(Lam T) theta <= rho.
```

Then every box `X_k` (k = 0..N) is defined, lies within `r/2` of Gamma, contains
`phi_{kh}(B0)`, and

```
w(X_k) <= exp(Lam k h)(delta + k (eps + C h^(p+1)))  <=  exp(Lam T) theta  <=  rho.
```

In particular `w(X_N) <= exp(L T) exp(T (D h^p + K rho)) (delta + N eps + C h^p T)`.

*Proof.* Put `A = exp(hL)(1 + D h^(p+1))`, `kap = K h`, `b = eps + C h^(p+1)` (so
`N b = N eps + C h^p T`), `E = A + kap rho`. By J4 (`1 + x <= exp x`),
`E <= exp(hL) exp(D h^(p+1)) exp(K h rho) = exp(Lam h)` (using `exp(hL) >= 1`), so
`QN := E^N <= exp(Lam T)` and `QN theta <= rho`. Also `E >= A >= 1`.

The program's `guarded_gronwall_up_to_n` is an induction over the steps with `Q_k = E^k`,
`R_k = E^(N-k)`. It keeps `w_k >= 0`, `Q_k >= 1`, `R_k >= 1`, `Q_k R_k = QN`, `Q_k <= QN`,
`0 <= k <= N` and `w_k <= Q_k (delta + k b)`. Its `each` says that the step is
`w_{k+1} <= G_k w_k + b` with `0 <= G_k <= E`, and that `R_{k+1} >= 1`, `E R_{k+1} = R_k`
while `k + 1 <= N`. Two more theorems turn the keeps at step k into the guard:
`the_invariant_keeps_the_box_in_the_guard` gives `w_k <= rho` (from `QN (delta + N b) <= rho`),
and `the_guard_gives_the_growth_factor` gives `A + kap w_k <= E`.

J7 (by reading): the `each` holds for the real sequence at step k, given the keeps at step k.
`R_{k+1} = E^(N-k-1) >= 1` and `E R_{k+1} = R_k` are plain. For the recursion: the keeps give
`w_k <= rho <= r/2` (first guard theorem). `X_k` contains `phi_{kh}(B0)`, a point of Gamma, so
`X_k` lies within `r/2` of Gamma. Then S0 gives the a priori box in V, S1 gives
`phi_{(k+1)h}(B0)` in `X_{k+1}`, and S2' gives `w_{k+1} <= G_k w_k + b` with
`G_k = A + kap w_k`, which is at most E (second guard theorem). The induction step from k to
k + 1 uses only the keeps at k and the `each` at k, so this order of proof is sound.

At k = N: `w_N <= QN (delta + N b) <= exp(Lam T) theta`. QED, given S0, S1, S3, H-ext, H-rem, J4, J7.

**Corollary (the limit).** Take `rho = 2 exp(LT) theta`. The hypothesis of Theorem 4 becomes
`exp(T (D h^p + 2 K exp(LT) theta)) <= 2` and `2 exp(LT) theta <= r/2`. Both hold once h and
theta are small. Then

```
w(X_N) <= exp(L T) * exp(T (D h^p + 2 K exp(LT) theta)) * theta,
```

and the middle factor tends to 1. So `w(X_N) -> 0` as `delta -> 0`, `h -> 0` and
`N eps = T eps / h -> 0`, with T fixed. This is the statement the three sorries need.

Compared with pass 1: the rate is `L + D h^p + K rho` instead of `L + eta`, with each excess term
explicit, and the induction with its guard is checked by chemlean rather than by reading.

## 5. Which terms are necessary

- `N eps -> 0` is necessary: `rounding_alone_forces_n_eps` (each step widens by at least eps).
- The width term `K rho` (or something like it) is necessary: section 2 is exactly this term.
  On the diagonal box the excess rate `c(d) - sqrt 2` is about `delta / sqrt 2`, a constant times
  the width.
- Whether `D h^p` is necessary I do not know. For small boxes it is of the size of the
  `C h^p T` term already present. I make no claim.

## 6. What the chemlean program checks

Part A (section 2): `the_corner_slopes_beat_the_lipschitz_constant`,
`one_step_beats_the_claimed_bound`, `the_corner_slope_is_above_171_hundredths`,
`root_two_is_below_283_two_hundredths`, `one_step_beats_the_claimed_bound_symbolically`,
`the_diagonal_box_has_slope_above_sqrt2`, `every_small_box_on_the_diagonal_fails_for_small_h`.
The algebra from the flow to `delta (1 + h c)` (J1, J2) is by reading.

Part B (section 4): `guarded_gronwall_up_to_n`, `the_invariant_keeps_the_box_in_the_guard`,
`the_guard_gives_the_growth_factor`, `rounding_alone_forces_n_eps`.

`uv run chemlean` on the program: `not finished (14 theorems; resting 3 on sorry, 9 on
assumptions)`. The assumptions are the `given` and `each` hypotheses, which is how a theorem
with hypotheses is reported. `--sorries` lists exactly the three named below.

Named `sorry`s: `jacobian_of_the_taylor_map_is_near_the_flow` (S3),
`a_priori_enclosure_and_taylor_remainder` (S0 and S1), `exp_facts` (J4). Each has the hand proof
or textbook name above.

## 7. Consequences for the three sorries it serves

- `validated_enclosure_converges` (a7) and `validated_enclosure_width_tends_to_zero` (s2): use the
  Corollary. Any text of theirs that says the width is at most `exp(LT)(delta + C h^p T)` with L
  the Lipschitz constant of f is false as written (section 2). It is true with the factor
  `exp(T (D h^p + K rho))`, which tends to 1. Only the limit is safe to use.
- Any use in a5 or s2 with a fixed rounding eps per step must take `eps = o(h)`, such as
  `eps = h^2`. A fixed working precision does not give convergence as `h -> 0`.

## 8. Remaining unshown

1. S0, S1, S3, J4: hand proofs above, textbook calculus. Named sorries.
2. H-ext and H-rem are assumptions on the interval method. Natural extensions satisfy them;
   that is standard interval analysis, recalled, not read.
3. J1, J2, J7 are by reading.
4. The identification of "the standard mean value form" with section 1 (no source read).
