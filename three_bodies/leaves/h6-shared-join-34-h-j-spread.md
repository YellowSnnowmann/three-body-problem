# h6-shared-join-34-h-j-spread: the eccentricity factor of the advance is smooth, strictly increasing, and its band spread is `Theta(p^-3)`

Shared join **h-j-spread** (an elementary real-analysis rule, not a chemlean rule). It closes once
the exact step that [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
draws at section 4, lines 248 to 260: the factor `(1 - e^2)^(-3/2)` is smooth and strictly
increasing on the band `[d, 1-d]`; its endpoint values differ by a positive `c(d)` of order
`d^(-3/2)`; so the advance `A` has range at least `(2 pi/(p^3 sqrt K)) c(d) (1 - o(1))` over the
band, which is `Theta(p^-3)` and exceeds `pi` for small `p`. The consumer asserts these three
sentences and its program checks only the final arithmetic `c0/p^3 >= pi`. This leaf proves them
once, with no consumer statement changed.

Program: [h6-shared-join-34-h-j-spread.chem.py](h6-shared-join-34-h-j-spread.chem.py).
`uv run chemlean` on it: exit 0, `ok (6 theorems; resting 6 on assumptions)`. `--sorries`: the
same line, and no sorry listed. `uv run ruff check` and `uv run ruff format --check` on the
program: both clean.

**Status: proved, conditional only on the consumer's existing advance form; not strictly closed.**
Every analytic step is shown below. There is no `sorry`, no new read join, no open reduction, and
no case dropped. The one non-elementary input is equation (4.1) of the consumer, the explicit
advance `A = (2 pi/(p^3 sqrt K))(1 - e^2)^(-3/2)(1 + O(p^2))`. That equation is the consumer's
existing read join **J-KEPLER** (the outer-Kepler limit of note 183 (1)); this leaf displays where
it comes from but does not re-derive the outer limit, so it does not claim to remove that reading.
By [H-CLOSURE](H-CLOSURE.md) strict closure also needs an independent second-agent check, which
this one-pass leaf does not have. The join itself is no longer a read join: the monotonicity, the
endpoint difference, its order and the spread bound are proved here.

## 0. Corrections to the task statement

The task states the claim to close as "`(1-e^2)^(-3/2)` is smooth and strictly increasing on
`[d,1-d]`; endpoint values differ by `c(d) = (1-d^2)^(-3/2) - (1-(1-d)^2)^(-3/2) > 0`, of order
`d^(-3/2)`". Three corrections are needed. None weakens anything.

1. **The displayed sign of `c(d)` is negative for `0 < d < 1/2`.** Write
   `f(e) = (1 - e^2)^(-3/2)`. On `0 < d < 1/2` one has `d < 1 - d`, and `f` is strictly increasing
   (proved in section A), so `f(d) < f(1-d)`. Hence the displayed difference
   `(1-d^2)^(-3/2) - (1-(1-d)^2)^(-3/2) = f(d) - f(1-d)` is negative. The positive endpoint
   difference, the one the phrase "endpoint values differ by `c(d) > 0`" and the consumer's
   "the difference of the two is at least a positive constant `c(d)`" both mean, is

       c(d) := f(1-d) - f(d)
             = (1 - (1-d)^2)^(-3/2) - (1 - d^2)^(-3/2) > 0.                                  (0.1)

   The magnitude is the same, and every consequence below uses (0.1). The task's ordering would
   make `c(d) < 0` and the lower bound on `range(A)` empty; the intended and consumer-used
   statement is the positive one. The same ordering is displayed in the sibling band leaf
   [h6-shared-join-33-h-j-band](h6-shared-join-33-h-j-band.md) ("The window as a range", read);
   the positive quantity its window measures is (0.1).

2. **"Of order `d^(-3/2)`" is an asymptotic as `d` falls to `0`, not a claim at fixed `d`.** For
   each fixed `d in (0, 1/2)` the number `c(d)` is a positive constant. As `d` falls to `0` it is
   `Theta(d^(-3/2))`, with the explicit form (0.2): `c(d) = (2d)^(-3/2)(1 + O(d))`, and the
   two-sided bounds `(1/4) d^(-3/2) <= c(d) < d^(-3/2)` for `0 < d <= 1/8`.

3. **The advance's relative error needs only to tend to `0`.** The task's conclusion keeps the
   leading coefficient `(2 pi/(p^3 sqrt K)) c(d)` and a factor `1 - o(1)`. That is exactly what a
   uniform relative error `eps = o(1)` gives (section C). The consumer's (4.1) writes
   `1 + O(p^2)`; the derivation displayed there, through `H = sqrt(K)/p + O(1)`, gives
   `1 + O(p)`. Either is `o(1)`, and nothing below uses more than `o(1)`. This leaf does **not**
   assert `O(p^2)`.

## The shared statement

Fix `K > 0`, `0 < d < 1/2`, and `p > 0`. Let

    f(e) := (1 - e^2)^(-3/2),     e in [d, 1-d],     c(d) := f(1-d) - f(d) > 0,     (0.1)

and put `C_p := 2 pi/(p^3 sqrt K)`.

The band is `B(d,V)` of [r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1 (the domain of note 183
(1) cut to `d <= |A| <= 1-d`), with outer eccentricity `e = |A_ecc|`, `A_ecc = X f + Y1 g`. The
**band hypothesis H-BAND** is the sentence the task and the consumer use: as the slow data run
over `B(d,V)`, the eccentricity `e` runs over the whole fixed interval `[d, 1-d]`; in particular
there are band points with `e = d` and with `e = 1-d`. This is part of the setup of the band (the
consumer's "`e` runs over the fixed interval `[d,1-d]`"), not a statement about the dynamics.

**SJ-34 (h-j-spread).**

* **(E1) Smooth and strictly increasing.** `f` is `C^infinity` on `[d,1-d]` and strictly
  increasing there. Its derivative `f'(e) = 3e(1-e^2)^(-5/2)` is positive on `(d,1-d)`.
* **(E2) Endpoint difference and order.** `c(d) = f(1-d) - f(d) > 0`. For `0 < d <= 1/8`,

      (1/4) d^(-3/2) <= c(d) < d^(-3/2),                                                (0.2)

  and `c(d) = (2d)^(-3/2)(1 + O(d))` as `d` falls to `0`. In particular `c(d) = Theta(d^(-3/2))`
  in that limit.
* **(S) Range of the advance.** Let `A : B(d,V) -> R` satisfy, uniformly on the band,

      A(x) = C_p f(e(x)) (1 + eps(x)),        delta := sup_x |eps(x)|.                   (0.3)

  Then

      | range_B A - C_p c(d) | <= 2 C_p delta f(1-d).                                    (0.4)

  Consequently `range_B A = C_p c(d) (1 + O(delta))`. If `delta <= c(d)/(4 f(1-d))`, then

      (1/2) C_p c(d) <= range_B A <= (3/2) C_p c(d),          range_B A = Theta(p^-3).   (0.5)

  With the consumer's (4.1), `delta = o(1)`, so `range_B A = C_p c(d)(1 - o(1)) = Theta(p^-3)`.
  If in addition `p^3 < c(d)/sqrt(K)`, then `range_B A > pi`.

Here `range_B A := sup_B A - inf_B A`.

## Consumers

The task lists one consumer.

* **[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md).**
  **Read in full**, all twelve sections and the checks. Section 4 (lines 225 to 261) is the
  instance. It writes equation (4.1),

      A = 2 pi / (p^3 sqrt(K) (1 - e^2)^(3/2)) (1 + O(p^2)),

  with `e = |A_ecc|`, `A_ecc = X f + Y1 g` the outer eccentricity vector (distinct from the advance
  `A`). It then writes: "The factor `(1 - e^2)^(-3/2)` is smooth and strictly increasing in `e` on
  `[d, 1-d]`, from `(1-d^2)^(-3/2)` to `(1-(1-d)^2)^(-3/2)`; the difference of the two is at least a
  positive constant `c(d)` (it is `Theta(d^(-3/2))` for small `d`). So
  `range(A) >= (2 pi/(p^3 sqrt(K))) c(d) (1 - o(1)) = Theta(p^-3) >> pi` for small `p`." That
  paragraph is exactly (E1), (E2) and (S), with `c(d)` the positive difference (0.1).

  The consumer's program checks only the arithmetic of its theorem
  `the_kepler_period_spread_makes_the_advance_spread_exceed_pi`: `c0 > 0`, `p > 0`, `PI > 3`,
  `p^3 (2 PI) <= c0` imply `c0/p^3 >= PI`. It does not check the monotonicity, the positivity of
  the endpoint difference, its order, or the passage from (4.1) to the spread. Those are supplied
  here. The consumer's statement is unchanged; its `c(d)` is the positive difference, and its
  `(1 - o(1))` is the `O(delta)` of (0.4) with `delta = o(1)`.

  The consumer's remaining use, "since `A` is continuous in `e` (the slow data), `A mod pi` covers
  all of `[0,pi)`", is **not** part of SJ-34. Section D proves the interval fact it invokes
  (an interval of length at least `pi` meets every residue class); the continuity of `A` along the
  band remains the consumer's own statement.

* **[r3-k4-cnew-rows](r3-k4-cnew-rows.md)** is not a consumer. **Read**: the head, the verdict, and
  section 1 "The statement", including the domain `B(d,V)` with `d <= |A| <= 1-d` (lines 83 to 93)
  and correction 2 in the verdict (lines 24 to 26). It supplies the band used above.

## Sources actually read

**Read** means the named lines were opened this session. Nothing rests on a paper.

* [note 183](../notes/183-b-polar-torque.md), sections 1 to 3 (lines 1 to 197), and the opening of
  section 4 (lines 198 to 225). **Read.** Section 1:
  `0 < b0 <= -B/p^2 <= b1 < K/2`, `0 < |A| < 1` on the compact band, `A = X f + Y1 g`,
  `H = sqrt(K)/p + O(1)`, "in time `p^3` times physical time the slow equations ... their limit is
  the outer Kepler equation", and the normal form (1) free of the inner mean longitude. Section 2:
  the frame, `W = 1 + X x + Y1 y`, `R = Q/W`, `Q = H^2/K`, `d chi/dt = H/R^2`, `d theta/d chi = 1 -
  Omega` with `Omega = O(p^4)`, and the section `theta = 0 mod 2 pi`. Section 3: `dC/d theta` is
  quoted only, and nothing here uses it.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md).
  **Read in full**, including section 4 (equation (4.1) and the spread paragraph, lines 225 to
  261), section 12 (the J-KEPLER entry and the strict closure boundary), and the checks.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md). **Read**: head, verdict (corrections 1 to 3), and section 1,
  including `B(d,V)`.
* [h6-shared-join-11-h-kepler-period-closure](h6-shared-join-11-h-kepler-period-closure.md).
  **Read**: the head and the shared statement, and section A.4 with equations (A.8) and (A.9). Its
  theorem (A.9) is the ellipse integral `int_0^(2 pi) d theta/(1 + e cos theta)^2 =
  2 pi/(1-e^2)^(3/2)`. It is a proved theorem of this tree, not a read join; it is cited in
  section E.
* [H-CLOSURE](H-CLOSURE.md). **Read**: the strict closure rule (lines 6 to 16).
* [h6-shared-join-33-h-j-band](h6-shared-join-33-h-j-band.md). **Read**: the head, the shared
  statement and the section "The window as a range". It is a sibling of this cluster, not a
  consumer; it defines the same eccentricity window and displays `c(d)` in the task's ordering.
  Nothing here rests on it; the reference is only to fix the positive sign (0.1) across the
  cluster.
* No outside paper. No float run. The elementary analysis of sections A to C is standard and is
  written out; no textbook is quoted.

## Joins made by reading (none new)

This leaf introduces no new join. The spread corollary (S) is conditional on (0.3), and the only
non-elementary content of (0.3) is the consumer's existing equation (4.1). For completeness,
here is everything (4.1) rests on, marked as the consumer's readings, not as new ones:

* **I-183-SLOW (inherited).** Note 183 (1): the normal form is free of the inner mean longitude;
  in time `p^3` times physical time the slow equations have the outer Kepler equation as their
  limit, and `lam' = n = 1 + O(p^2)`. Read from note 183 section 1. This is the consumer's
  **J-NFLAM** and part of its **J-KEPLER**.
* **I-183-FRAME (inherited).** Note 183 section 2: `d chi/dt = H/R^2`, `R = Q/W`, `Q = H^2/K`,
  `H = sqrt(K)/p + O(1)`, `W = 1 + X x + Y1 y = 1 + e cos(theta - theta_0)`, and `Omega = O(p^4)`.
  Read. This is the rest of the consumer's **J-KEPLER**.
* **I-183-BAND (inherited).** Note 183 (1) `0 < |A| < 1` on the compact band, cut to
  `d <= |A| <= 1 - d` in [r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1. Read. This is the
  consumer's band.
* **H-BAND.** The image of `e` is the whole interval `[d,1-d]`. This is the task's "on the band `e`
  runs over the fixed interval `[d,1-d]`" and the consumer's same sentence. It is a property of
  the band setup, not a dynamical reading.

The ellipse integral is **not** read here: it is theorem (A.9) of
[h6-shared-join-11-h-kepler-period-closure](h6-shared-join-11-h-kepler-period-closure.md), a proved
leaf. Section E shows how (4.1) follows from I-183-SLOW, I-183-FRAME and (A.9), so that the only
unproved input inherited from the consumer is the outer-Kepler limit itself.

## A. `f` is smooth and strictly increasing (E1)

On `e in [d, 1-d]` with `0 < d < 1/2`,

    1 - e^2 >= 1 - (1-d)^2 = 2d - d^2 > 0,

and `1 - e^2 <= 1 - d^2 < 1`. So `1 - e^2` is a smooth positive function of `e` on the interval,
and `f(e) = (1-e^2)^(-3/2)` is the composition of `e |-> 1-e^2` with `s |-> s^(-3/2)`, which is
`C^infinity` on `(0, infinity)`. Hence `f` is `C^infinity` on `[d, 1-d]`.

Differentiate, with `u = 1-e^2` and `du/de = -2e`:

    f'(e) = (-3/2) u^(-5/2) * (-2e) = 3e (1 - e^2)^(-5/2).                                 (A.1)

For `e in (d, 1-d)` we have `e >= d > 0` and `1 - e^2 > 0`, so `f'(e) > 0`.

Now take `d <= e_1 < e_2 <= 1-d`. `f` is continuous on `[e_1,e_2]` and differentiable on
`(e_1,e_2)`, so the mean value theorem gives

    f(e_2) - f(e_1) = f'(xi) (e_2 - e_1)

for some `xi in (e_1,e_2)`. There `f'(xi) > 0` by (A.1) and `e_2 - e_1 > 0`, so
`f(e_2) > f(e_1)`. Hence `f` is strictly increasing on `[d, 1-d]`. In particular, since
`d < 1 - d` for `d < 1/2`, `c(d) = f(1-d) - f(d) > 0`, which is the sign in (0.1). This is (E1)
and the positivity half of (E2).

## B. The endpoint difference and its order (E2)

Since `1 - (1-d)^2 = 2d - d^2 = d(2-d)`,

    c(d) = (2d - d^2)^(-3/2) - (1 - d^2)^(-3/2)
         = d^(-3/2) (2-d)^(-3/2) - (1 - d^2)^(-3/2).                                       (B.1)

Multiplying by `d^(3/2) > 0`:

    d^(3/2) c(d) = (2-d)^(-3/2) - d^(3/2) (1 - d^2)^(-3/2).                                (B.2)

As `d` falls to `0`, `(2-d)^(-3/2) -> 2^(-3/2)` and `d^(3/2)(1-d^2)^(-3/2) -> 0`; hence
`d^(3/2) c(d) -> 2^(-3/2)`, i.e.

    c(d) = 2^(-3/2) d^(-3/2) (1 + O(d)) = (2d)^(-3/2) (1 + O(d)).                          (B.3)

**Explicit bounds for `0 < d <= 1/8`.** Upper first. By (B.1) and `f(d) > 0`,

    c(d) < (2d - d^2)^(-3/2) = d^(-3/2) (2-d)^(-3/2) < d^(-3/2),                           (B.4)

because `2 - d > 1` for `d < 1`. Lower. On one hand `2d - d^2 = d(2-d) <= 2d`, so

    (2d - d^2)^(-3/2) >= (2d)^(-3/2) = 2^(-3/2) d^(-3/2).                                  (B.5)

On the other hand `d <= 1/8` gives `1 - d^2 >= 1 - 1/64 = 63/64`, so

    f(d) = (1 - d^2)^(-3/2) <= (63/64)^(-3/2) = (64/63)^(3/2) < 11/10.                     (B.6)

The inequality `(64/63)^(3/2) < 11/10` follows by cubing both sides:
`(64/63)^3 = 262144/250047` and `(11/10)^3 = 1331/1000`, and `262144000 < 332812557`.
Combining (B.5) and (B.6),

    c(d) > 2^(-3/2) d^(-3/2) - 11/10.                                                      (B.7)

For `d <= 1/8`, `d^(3/2) <= (1/8)^(3/2) = 1/(16 sqrt 2) < 1/16`, so

    (11/10) d^(3/2) < 11/160 < (sqrt 2 - 1)/4 = 2^(-3/2) - 1/4,

where `11/160 < (sqrt 2 - 1)/4` is `sqrt 2 > 51/40`, true since `(51/40)^2 = 2601/1600 < 2`.
Dividing by `d^(3/2) > 0` and using (B.7),

    c(d) > 2^(-3/2) d^(-3/2) - (2^(-3/2) - 1/4) d^(-3/2) = (1/4) d^(-3/2).                 (B.8)

Together, (B.4) and (B.8) are (0.2). This is (E2). No case is dropped: (B.4) holds for all
`0 < d < 1`, and (B.8) for `0 < d <= 1/8`, which is all the order statement claims.

## C. The range of the advance (S)

Let `e_-, e_+ in B(d,V)` be band points with `e(e_-) = d` and `e(e_+) = 1-d` (H-BAND). Write
`f_min := f(d)`, `f_max := f(1-d)`, so `0 < f_min < f_max` by (E1), and `c(d) = f_max - f_min`.
By (0.3), with `C_p = 2 pi/(p^3 sqrt K)`,

    A(e_+) - A(e_-) = C_p [ f_max (1 + eps_+) - f_min (1 + eps_-) ]
                     = C_p [ c(d) + f_max eps_+ - f_min eps_- ].

Using `|eps_+|, |eps_-| <= delta`,

    C_p [ c(d) - delta (f_max + f_min) ] <= A(e_+) - A(e_-) <= C_p [ c(d) + delta (f_max + f_min) ].   (C.1)

Since `range_B A >= |A(e_+) - A(e_-)| >= A(e_+) - A(e_-)`, the left side of (C.1) bounds
`range_B A` below. For the upper bound, (0.3) and `f_min <= f(e) <= f_max` give

    sup_B A <= C_p f_max (1 + delta),      inf_B A >= C_p f_min (1 - delta),

so

    range_B A <= C_p [ c(d) + delta (f_max + f_min) ].                                      (C.2)

The lower bound from (C.1) and (C.2) combine into

    | range_B A - C_p c(d) | <= C_p delta (f_max + f_min) <= 2 C_p delta f(1-d),           (C.3)

which is (0.4). If `delta <= c(d) / (4 f(1-d))`, then the right side of (C.3) is at most
`C_p c(d)/2`, so

    (1/2) C_p c(d) <= range_B A <= (3/2) C_p c(d).                                          (C.4)

Since `C_p c(d) = 2 pi c(d)/(p^3 sqrt K)`, this is

    pi c(d)/(p^3 sqrt K) <= range_B A <= 3 pi c(d)/(p^3 sqrt K),                            (C.5)

which is `Theta(p^-3)` with constants depending only on `d` and `K`. With `delta = o(1)` the
threshold `delta <= c(d)/(4 f(1-d))` holds for all small `p`, and (C.3) gives
`range_B A = C_p c(d)(1 + O(delta)) = C_p c(d)(1 - o(1))`, the task's display.

The last claim of (S): if `delta <= c(d)/(4 f(1-d))` and `p^3 < c(d)/sqrt K`, then the left
inequality of (C.5) gives

    range_B A >= pi c(d)/(p^3 sqrt K) > pi.                                                 (C.6)

This is the arithmetic the consumer needs.

## D. The interval fact used by the consumer (a remark, not part of SJ-34)

The consumer needs that `A mod pi` meets `pi/2`, not merely that the range exceeds `pi`. The
missing elementary fact is:

**Lemma D.1.** Let `a < b` be real with `b - a >= pi`, and let `r` be real. Then there is
`x in [a,b]` with `x = r + k pi` for some integer `k`.

**Proof.** Let `k` be the unique integer with `r + k pi <= a < r + (k+1) pi` (the intervals
`[r + k pi, r + (k+1) pi)` tile the line). Then `x := r + (k+1) pi` satisfies
`a < x <= a + pi <= b`, so `x in [a,b]`. (If `r + k pi = a`, take `k` itself and `x = a`.) QED.

If `A` is continuous on a connected subset of the band that contains the two H-BAND points, its
image contains an interval joining `A(e_-)` and `A(e_+)`, whose length is at least `pi` by (C.6).
Lemma D.1 then supplies a point of that image with any prescribed residue, in particular `pi/2`.
The continuity and the connectedness are the consumer's statements about the slow data; SJ-34
itself claims only the range (C.5).

## E. The consumer's (4.1) and the instance

For completeness, here is how the consumer's (4.1) follows from the inherited readings and the
proved ellipse integral. By I-183-FRAME, `d chi/dt = H/R^2 = K^2 W^2/H^3`, and
`H = sqrt(K)/p + O(1)` gives `H^3 = K^(3/2) p^(-3)(1 + O(p))`. Hence

    dt/d chi = H^3/(K^2 W^2) = (1/(p^3 sqrt K)) W^(-2) (1 + O(p)).

Also `d chi/d theta = 1/(1 - Omega) = 1 + O(p^4)` by I-183-FRAME. Over one circuit,

    Delta t = int_0^(2 pi) (dt/d chi)(d chi/d theta) d theta
            = (1/(p^3 sqrt K)) int_0^(2 pi) d theta/W^2 (1 + O(p)).

With `W = 1 + e cos(theta - theta_0)` (I-183-FRAME; `X = e cos theta_0`, `Y1 = e sin theta_0`),
the integral is `2 pi/(1-e^2)^(3/2)` by (A.9) of
[h6-shared-join-11-h-kepler-period-closure](h6-shared-join-11-h-kepler-period-closure.md). The
advance is `A = int n dt = Delta t (1 + O(p^2))` by I-183-SLOW. Therefore

    A = (2 pi/(p^3 sqrt K)) f(e) (1 + O(p)),

which is the consumer's (4.1) with `O(p)` in place of its stated `O(p^2)`; either is `o(1)`. This
is the only place the inherited outer-Kepler readings enter, and they enter as the consumer's own
existing inputs. The integrand is uniform in `e in [d,1-d]` because `1 - e^2 >= 2d - d^2 > 0` on
the band, so `delta = E(d,K) p` for a constant `E` depending only on the band.

**The instance, term by term.** In the consumer's names:

* its `e = |A_ecc|` is the `e` of SJ-34, and its band `[d,1-d]` is H-BAND;
* its factor `(1-e^2)^(-3/2)` is `f`, and (E1) is its "smooth and strictly increasing in `e`";
* its `c(d)` is (0.1), and (E2) is its "difference ... at least a positive constant `c(d)` ... it
  is `Theta(d^(-3/2))` for small `d`";
* its `range(A) >= (2 pi/(p^3 sqrt K)) c(d)(1-o(1)) = Theta(p^-3)` is (C.3) and (C.5) with
  `delta = o(1)`;
* its `>> pi` for small `p` is (C.6) under `p^3 < c(d)/sqrt K`;
* its "since `A` is continuous in `e`" is its own step, supported by Lemma D.1.

No hypothesis is added and no constant is changed. The consumer's own program still checks only
`c0/p^3 >= PI`; this leaf's program repeats that check (`a_spread_at_least_two_pi_on_the_p_cube_scale_exceeds_pi`)
so the shared join carries it once, and checks the positivity and the two-sided range algebra.

## F. What is proved, and the exact boundary to strict closure

**Proved, every step shown modulo the inputs listed.** (E1) section A. (E2) section B, including
the explicit constants `1/4` and `1` and the asymptotics (B.3). (S) section C, the two-sided bound
(C.3) and the `Theta(p^-3)` form (C.5). Lemma D.1 section D. Provenance of (4.1) section E. The
companion program checks, on exact ordered-field arithmetic with no float: the ordering of the
squared endpoints, `1/v^3 - 1/u^3 > 0` from `0 < v < u` (the positivity of `c(d)` in the squared
variables), the exact two-sided range bound, the half and three-halves bounds under a small
relative error, and the `c0/p^3 >= PI` hand-off.

**Not a new read join.** The leaf's own statement has no reading. The only non-elementary input is
the consumer's (4.1), whose provenance is displayed in section E from note 183 (1) to (2) and the
proved ellipse integral (A.9). I list those readings as inherited in the joins section; I do not
add one.

**Why not strictly closed.** Two reasons, neither mathematical: (i) the outer-Kepler limit
(I-183-SLOW and I-183-FRAME) is a reading of note 183, inherited from the consumer, not proved
here; (ii) by [H-CLOSURE](H-CLOSURE.md) a second agent must check the assembled argument, and this
one-pass leaf has not had that check. There is no `sorry`, no open reduction, and no missing case.

**Checks.** On the two files written (the `.md` has no code; no other file was touched):

    uv run chemlean three_bodies/leaves/h6-shared-join-34-h-j-spread.chem.py
        -> three_bodies/leaves/...chem.py: ok (6 theorems; resting 6 on assumptions)
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-34-h-j-spread.chem.py
        -> the same line, no sorry listed
    uv run ruff check three_bodies/leaves/h6-shared-join-34-h-j-spread.chem.py
        -> All checks passed!
    uv run ruff format --check three_bodies/leaves/h6-shared-join-34-h-j-spread.chem.py
        -> 1 file already formatted

The "assumptions" are the `given` hypotheses of the six theorems (positivity of `d`, `u`, `v`,
`C`, `fmin`, `p`, `PI`, and the displayed bounds), not unproved steps. The full pytest suite and
`general_theorem.chem.py --sorries` were not run: this leaf imports nothing and edits no program
outside its own; the general theorem imports no H leaf. No chemlean rule, certificate, test or ADR
is needed, because no new proof rule is used.
