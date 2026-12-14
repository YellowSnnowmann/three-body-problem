# H4 K1: reverse time and the saturated tube — the S1/S2 repair

Leaf `h4-k1-reverse-time-tube`. Kind: reduction (a repair of hypothesis S of the d-free
induction). Serves `r3-k1-data-d-free-induction-constants` and, through it,
`r2-g1-h21-induction-and-p-analyticity`. Program:
[h4-k1-reverse-time-tube.chem.py](h4-k1-reverse-time-tube.chem.py).

**Status: proved-conditional.** The two implications below (S1 and the saturated S2) are
proved by hand from one analytic input, the Gronwall Lipschitz bound of the saturated-tube
leaf. That input, the ODE facts behind it, and the real period are named as antecedents in
section 8 and are `sorry` in the program. Nothing here is strict. The program checks only the
scalar bookkeeping. Two corrections to the proposed repair are found (section 6): the
dilation factor is `C_A = C A / a_min`, not `C`, and the start radius is `delta0/(2 A C^2)`,
not `delta0/C`. The literal S2 is trivial and needs no reverse time; the reverse time is
needed for the saturated Cauchy once S1 is repaired. A same-width, same-inner-centre S1 is
false (counterexample, section 5). The proved range `0 < tau <= tau_*` is about `10^4913` times
below the induction's working width `sigma = 1/24`, so S1/S2 do not instantiate hypothesis S at
the consumer's width without rescaling the data tube (section 6(C), section 8 item 7).

## 1. Setting, and the one analytic input

Inner phase space `C^6` with coordinates `(q,u)` and the Hermitian norm `|.|`. The outer
scaled variables `(Y',V')` are frozen by the flow. Fix positive d-free widths `a_q, a_u` and a
d-free `c_m`; put

    A = (3 (a_q^2 + a_u^2))^(1/2),   a_min = min(a_q,a_u),   a_max = max(a_q,a_u).

`K_in` is the compact real inner set `{a in [7/10, 13/10], e <= 3/10}` of the saturated-tube
leaf. A **centre** is `c = (c_in, y, v)` with `c_in in K_in` real and `|y| >= r0 = 1/16`.

**(LIP) — the analytic input.** From [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md),
claim (ii) and section 4 (**read**, proved-conditional there on the ODE facts T1): with
`delta0 = 1/100`, `C = exp(2 pi Lambda) >= 1`, `Lambda <= 900`, `sigma_1 = delta0/C`,

> for every `z0 in K_in`, every real `t`, and every `z` with `|z - z0| <= sigma_1`,
>     `|g_t z - g_t z0| <= C |z - z0|`,     and     `g_t z0 in K_in` for real `z0 in K_in`.

The same Gronwall argument, run for the difference of two solutions, gives the **two-point
form**: for any real `s` and any `a, b` lying in a common ball `B(z0, sigma_1)` with `z0 in
K_in`, `|g_s a - g_s b| <= C |a - b|`. This is the form used in Lemma T. `g_t` is the flow of
`X_I = w^3 (u, -q/r^3)`, `w = a^(1/2)`, and it acts on the inner variables only. `C` and `sigma_1` are free of `d` and of the outer scale.

We also use, as antecedents, that `g_t` is complete and holomorphic on the neighbourhoods
below, that `g_{s+t} = g_s g_t` and `g_{2 pi} = id` (GRP), and that `g_t` fixes `Y', V'`
exactly. These are T1, the identity theorem and the real period of the saturated-tube leaf;
they are not reproved.

## 2. The tubes and the exact statements

Fix `tau > 0`. The per-centre relative polydisc is

    T_tau(c) = { (q,u,Y',V') : |q_i - c_{q,i}| <= tau a_q,  |u_i - c_{u,i}| <= tau a_u,
                              |Y'_i - y_i| <= tau |y|,  |V'_i - v_i| <= tau c_m |y|^(-1/2) }.

Write `a_x(c)` for the four widths `(a_q, a_u, |y|, c_m |y|^(-1/2))`; the inner two are
constant, the outer two depend on `|y|` only. Let

    W_tau = union_c T_tau(c)                (the plain tube),
    Sigma_tau = union_c union_{t in R} g_t(T_tau(c))   (its inner saturation).

`g_t` does not move the outer coordinates, so a point of `Sigma_tau` lies in `T_tau(c)` for the
outer part, and only its inner part has been moved. For `0 < tau <= tau_*`, where

    tau_* = delta0 / (2 A C^2),          so that   A tau_* = delta0/(2 C^2),

we prove the following. Let `C_A = C A / a_min`.

**Theorem S1 (invariance, same outer centre).**
(a) For every real `s`, `g_s(Sigma_tau) = Sigma_tau`, and `g_s` fixes `Y', V'`.
(b) For every centre `c` and real `t`, `g_t(T_tau(c))` is contained in
`T_{C_A tau}((g_t c_in, y, v))`: the same outer centre `(y,v)`, the inner centre carried to
`g_t c_in in K_in`, and the width dilated by `C_A`.
(c) `Sigma_tau` is contained in `W_{C_A tau}`, with the same outer centres.

**Theorem S2 (nested Cauchy on the saturation).**
Put `delta = 1/(2C)` and `K = 2 A / a_min`. For every `z in Sigma_tau` and every representation
`z = g_t w` with `w in T_tau(c)`, the closed polydisc about `z` with inner radii
`delta tau a_q, delta tau a_u` and outer radii `delta tau |y|, delta tau c_m |y|^(-1/2)` is
contained in `Sigma_{K tau}`. Its outer coordinates lie within `(1+delta) tau a_x(c)` of `c`'s
outer part `(y,v)`, and `(1+delta) <= K`, so its outer part lies in the outer part of
`T_{K tau}(c)`. Its outer **centre** is `z`'s outer part, which is only within `tau a_x(c)` of
`(y,v)`; it is not `c`'s outer part.

**Remark S2-literal.** The statement written in the d-free leaf — "if `z in T_(tau-delta)(c)`,
the closed polydisc about `z` with radii `delta a_x(c)` lies in `T_tau(c)`" — is a
coordinate-wise triangle inequality and is **true for every tube, with no flow and no reverse
time**: `|q'_i - c_{qi}| <= |q'_i - z_i| + |z_i - c_{qi}| <= delta a_q + (tau-delta) a_q = tau a_q`,
and likewise in the other three coordinates. It is what s4a uses at
[r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md) line 150. The nested Cauchy
that needs reverse time is the **saturated** version S2 above, which appears once S1 is
repaired to the saturation.

## 3. Proof of S1

**(b).** Let `z in T_tau(c)`. Its inner displacement `d = z_in - c_in` obeys

    |d|^2 = sum_i |d_{q,i}|^2 + sum_i |d_{u,i}|^2 <= 3 tau^2 a_q^2 + 3 tau^2 a_u^2 = (A tau)^2,

so `|d| <= A tau <= delta0/(2C) <= sigma_1`. Apply LIP at the real point `c_in in K_in`:

    |g_t z_in - g_t c_in| <= C |d| <= C A tau.

Each Hermitian coordinate is at most the norm, so in every inner coordinate the displacement is
at most `C A tau`. Since `a_q >= a_min` and `a_u >= a_min`,

    C A tau = C_A tau a_min <= C_A tau a_q    and    <= C_A tau a_u,

i.e. the inner conditions of `T_{C_A tau}(g_t c_in)` hold. The outer coordinates are unchanged
by `g_t`, so they satisfy the same `T_tau(c)` outer conditions, hence the wider
`T_{C_A tau}` ones (`C_A >= 1`). The new centre is `(g_t c_in, y, v)`; `g_t c_in in K_in` by the
second half of LIP. This is (b).

**(a).** `Sigma_tau` is a union of full flow images. For real `s`, using the group law,

    g_s(Sigma_tau) = union_c union_t g_s g_t(T_tau(c)) = union_c union_t g_{s+t}(T_tau(c))
                   = Sigma_tau,

because `t` runs over all of `R`. `g_s` fixes `Y',V'` pointwise. This holds for every `tau`,
with no width loss: the set equality is exact.

**(c).** Immediate from (b): every `g_t(T_tau(c))` lies in a polydisc of the wider width
`C_A tau`, with the outer part of `c`.

No constant above depends on `d` or on the outer scale. QED.

## 4. Proof of S2

We first isolate the reverse-time thickening.

**Lemma T (thickening).** Under the hypothesis of section 2, for `c_in in K_in`, `w in T_tau(c)`
and real `t`, the Hermitian ball `B(g_t w, A tau / C)` is contained in `Sigma_{K tau}` with
`K = 2 A / a_min`, inside the outer part of `c`.

*Proof.* Put `z = g_t w`. Take `q` with `|q - z| <= A tau/C`.

1. `|w - c_in| <= A tau` (as in section 3), so by LIP `|z - g_t c_in| <= C A tau`.
2. Hence `|q - g_t c_in| <= A tau/C + C A tau = A tau (C + 1/C)`. By the choice of `tau_*`,
   `A tau (C + 1/C) <= delta0/C = sigma_1` (checked in the program: it reduces to `C^2 >= 1`).
3. The point `g_t c_in` is in `K_in`. Both `q` and `z = g_t w` lie within `sigma_1` of
   `g_t c_in` (for `q`: step 2; for `z`: `C A tau <= C sigma_1/(2C) = sigma_1/2`). Apply the
   two-point form to the flow `g_{-t}` (a real flow time, so LIP applies; `g_{-t} = g_{2 pi-t}`)
   on the common ball about `g_t c_in`:

       |g_{-t} q - w| = |g_{-t} q - g_{-t}(g_t w)| <= C |q - z| <= C (A tau/C) = A tau.

   Since `w in T_tau(c)` has `|w - c_in| <= A tau`, we get `|g_{-t} q - c_in| <= 2 A tau`, so
   `g_{-t} q in T_{K tau}(c)` with `K = 2 A / a_min` (a Hermitian ball of radius `2 A tau` lies in
   the per-coordinate polydisc of width `(2 A/a_min) tau a_x`, because `a_x >= a_min`).
4. Thus `q = g_t(g_{-t} q) in g_t(T_{K tau}(c)) subset Sigma_{K tau}`, with the outer part of `c`.

QED.

*Remark.* Step 2 is exactly where the `C^2` in `tau_*` comes from: the transported offset
`C A tau` and the target radius `A tau/C` must both fit inside `sigma_1`. Starting at
`delta0/C` would leave no room for the target radius.

**Proof of S2.** Write `z = g_t w`, `w in T_tau(c)`. The polydisc about `z` with inner radii
`delta tau a_q, delta tau a_u` has circumscribed Hermitian radius

    ( 3 (delta tau a_q)^2 + 3 (delta tau a_u)^2 )^(1/2) = delta tau A = A tau / (2C) < A tau / C,

so its inner part lies in the ball `B(z, A tau/C)` of Lemma T. Take any point `(q, x)` of the
polydisc, with inner part `q` and outer part `x`. By Lemma T the reverse flow gives
`g_{-t} q in T_{K tau}(c)` inner-wise.

For the outer coordinates: `g_t` fixes them, so `z`'s outer part equals `w`'s outer part and is
within `tau a_x(c)` of `c`'s outer part `(y,v)`. The point `x` is within `delta tau a_x(c)` of
`z`'s outer part, hence within

    tau a_x(c) + delta tau a_x(c) = (1 + delta) tau a_x(c)

of `(y,v)`, coordinatewise. Since `delta = 1/(2C) <= 1/2`, `1 + delta <= 3/2`, while
`K = 2A/a_min >= sqrt(3) > 3/2`; so `(1 + delta) tau a_x(c) <= K tau a_x(c)`, and `x` lies in the
outer part of `T_{K tau}(c)`. Thus `g_{-t}(q, x) = (g_{-t} q, x)` (the flow fixes `x`) lies in
`T_{K tau}(c)`, and `(q, x) = g_t(g_{-t}(q,x))` lies in `g_t(T_{K tau}(c))`, hence in
`Sigma_{K tau}`. The outer **centre** of the polydisc is `z`'s outer part, not `c`'s; the
containment in `T_{K tau}(c)` is exactly where the slack `1 + delta <= K` is used. QED.

## 5. A counterexample to the same-width, same-inner-centre form

The S1 above dilates the width to `C_A tau`. It is not possible to keep the width at `tau` and
the inner centre at `g_t c`, and this is not a defect of the estimate. Work at the real
circular-orbit point `c` with `q = (a,0,0)`, `u = (0,a^(-1/2),0)`, `a in [7/10,13/10]`, which
lies in `K_in` (`e = 0`). In the `(q_1,q_2,u_1,u_2)` block (the third coordinate decouples),
the linearization of `X_I` at `c` is

    dX_I = [ 0,            0,   a^(3/2),        0        ]
           [ 3,            0,   0,              4 a^(3/2) ]
           [ *,            0,   0,             -3         ]
           [ 0,   -a^(-3/2),   0,              0        ],

in particular `d(X_I)_{q_2} = 3 dq_1 + 4 a^(3/2) du_2`. Take the corner `z = c + b` of
`T_tau(c)` with `b = (0, tau a_q, 0, tau a_u, 0, 0)` (both `q_2` and `u_2` at their maxima).
For small `t > 0`,

    (g_t z)_{q_2} - (g_t c)_{q_2} = tau a_q + 4 t a^(3/2) tau a_u + O(t^2) > tau a_q.

The `q_2`-extent of `g_t(T_tau(c))` is therefore `2 tau a_q + O(t) > 2 tau a_q` (the opposite
corner `b = (0,-tau a_q,0,-tau a_u,0,0)` gives the negative of the same displacement), while
**every** polydisc `T_tau(c')`, whatever its inner centre `c'`, has `q_2`-extent exactly
`2 tau a_q`. A translate cannot change an extent. Hence `g_t(T_tau(c))` is not contained in any
same-width polydisc, for any centre. So the same-width same-inner-centre S1 is false; and an argument that
fixes the inner centre and keeps the width cannot be repaired — only the saturation, or the
division of the inner widths by `C_A`, is available. This is the reason S1 is stated on
`Sigma_tau`. (The counterexample is a real-arithmetic computation of the derivative of `X_I`;
the program does not check it, and it is written out by hand here.)

## 6. The micro-implication to the d-free induction, with factors

The d-free induction needs three things of the flow; each is supplied, with the constants.

* **(M) mean.** `A F = (1/2 pi) int_0^(2 pi) F o g_t dt`. If `F` is holomorphic on
  `Sigma_tau`, then by S1(a) `g_t z in Sigma_tau`, `|y|` is unchanged (`g_t` fixes the outer
  coordinates), and `||A F||_{Sigma_tau} <= ||F||_{Sigma_tau}`. **The norm must be taken on
  `Sigma_tau`**, since that is the set S1 makes invariant. The per-centre plain-tube form fails
  (section 5); a plain-union same-width invariance is not implied by LIP and is not needed.
* **(C) Cauchy.** At a point `z in Sigma_tau`, S2 gives a polydisc of radii `delta tau a_x(c)`
  inside `Sigma_{K tau}`, with `delta = 1/(2C)`. Hence for a holomorphic `F`,

      |d_x F(z)| <= ||F||_{Sigma_{K tau}} |p|^a |y|^(-3) / (delta tau a_x(c))
                 = 2 C ||F||_{Sigma_{K tau}} |p|^a |y|^(-3) / (tau a_x(c)).

  The factor `2C/tau` is d-free. The nested scheme must take the norm on `Sigma_{K tau_s}` and
  the next working width `tau_{s+1} <= tau_s/K`; this expands the `delta = sigma/(6n)` budget of
  the d-free leaf by the fixed factor `K`, which is d-free.

  **But the start of the nested scheme is not at the induction's width.** S1 and S2 hold only
  for `0 < tau <= tau_* = delta0/(2 A C^2)`. With `C = exp(2 pi Lambda)` and `Lambda <= 900`,
  `C` is about `10^2456`, so `tau_*` is about `10^-4914` for `A` of order one, roughly
  `10^4913` times below the induction's working width `sigma = 1/24`. All constants are d-free,
  but S1/S2 as proved do not instantiate hypothesis S at `sigma = 1/24`: one must first rescale
  the whole data tube down by about `1/C^2` in absolute terms (a fixed astronomical domain loss,
  not a `K`-loss). The leaf does **not** claim the consumer's fixed width is reached.

* **(P) primitive.** `chi F` uses `A`, the group law and `omega^(-1) = I^3 <= c_omega` (S3 of
  the d-free leaf), all on `Sigma_tau` by S1(a); `||chi F|| <= pi c_omega ||F||`.

**The exact corrections to the proposed route.**

1. **Dilation factor `C_A = C A / a_min`, not `C`.** The LIP bound is a Hermitian-norm bound;
   the relative tube is a per-coordinate polydisc. The inflation is `A = sqrt(3(a_q^2+a_u^2))`,
   and the tight coordinate adds `A/a_min >= sqrt(3) > 1` (program, theorem
   `inflation_is_at_least_three_amin_squared`). Dividing the inner widths by `C` leaves the
   tight coordinate short by the factor `A/a_min`; the correct division is by `C_A`.
2. **Start `tau_* = delta0/(2 A C^2)`, not `delta0/C`.** The reverse-time step needs both the
   transported offset `C A tau` and the target radius `A tau/C` inside `sigma_1 = delta0/C`; the
   condition is `A tau (C + 1/C) <= delta0/C`, i.e. `tau <= delta0/(A(C^2+1))`. The value
   `tau_* = delta0/(2 A C^2)` satisfies it because `2 C^2 >= C^2 + 1`. The proposed `delta0/C`
   satisfies it only if `A <= C/(C^2+1) < 1`, which fails for the actual widths. The program
   checks the arithmetic (`the_start_radius_is_delta0_over_two_a_c_squared`).
3. **S2-literal is trivial; S2-saturated is the one that needs reverse time.** See section 2.
4. **S1 must be the saturated/dilated form.** The plain same-width form is false; see section 5.

None of these costs a power of `d` or `p`: `A`, `a_min`, `C`, `K`, `delta` are all functions of
the d-free widths, `delta0`, and `Lambda`.

## 7. Time direction, endpoints, and periodicity

* **All real `t`.** S1(a) uses only the group law and that `t` ranges over `R`. Lemma T and S2
  use LIP at the real flow time `-t`; since `g` is `2 pi`-periodic, `g_{-t} = g_{2 pi - t}` with
  `2 pi - t mod 2 pi in [0, 2 pi)`, where LIP was proved.
* **Endpoints.** At `t = 0`, `g_0 = id`, `S1(b)` is `T_tau(c) = T_tau(c)` (with `C_A >= 1`), and
  Lemma T is trivial with the full radius `A tau >= A tau/C`. At `t = 2 pi`, `g_{2 pi} = id` (the
  real period), the same as `t = 0`. In `Sigma_tau` the union over `t in [0,2 pi)` already equals
  the union over `R`, because `g_{t + 2 pi} = g_t`; so the closed endpoint `2 pi` adds nothing
  new and no case is lost.
* **Degenerate widths.** `tau > 0` is required (a zero-width tube is a real set and has no
  Cauchy room). `delta = 1/(2C) > 0`. The inequality `delta <= 1/2` holds since `C >= 1`.
* **`C_A >= 1`.** `C >= 1` and `A/a_min >= sqrt(3)`, so `C_A >= sqrt(3) > 1`; the width can only
  grow under the dilation, never shrink, so no `T_tau` point is lost in S1(c).

## 8. Remaining blockers, stated as antecedents

Everything the implication rests on that is not proved here:

1. **(LIP) and its flow facts.** The Gronwall Lipschitz bound, completeness, holomorphy,
   group law, and `g_t` fixing the outer variables. Proved-conditional in
   [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md) on ODE theory (T1) and the identity
   theorem (T2), which are `sorry` there. Not reproved here. The **two-point form** used in
   Lemma T, `|g_s a - g_s b| <= C |a - b|` on a common ball `B(z0, sigma_1)` with `z0 in K_in`,
   is a derived consequence of the same Gronwall argument run on the difference of two
   solutions; it is recorded here as an added antecedent, not quoted as if it were claim (ii).
2. **Real period `g_{2 pi} = id`** on `K_in`, read in
   [r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md).
3. **`K_in` is compact, real-flow invariant, and the inner projection of the centre set `K`.**
   The invariance is the saturated-tube leaf step 1; the projection is its J2/J3, a hand join.
4. **The outer part of a centre is real and the `V'` width.** That the centres of `K` have the
   stated `|y| >= r0` and `|v| <= c2 |y|^(-1/2)` is the same J2/J3. D1's source tube
   (`r3-k1-data-relative-cauchy`) has **no `V'` width**; the `V'` width `c_m |y|^(-1/2)` here is
   not tested by D1. It is harmless only because `Psi` has no `V'` dependence (a read), but it is
   an antecedent of the micro-implication to the induction, not a consequence of S1/S2.
5. **(S3).** `omega^(-1) = I^3 <= c_omega` on the tube; the saturated-tube claim (iv), with
   `c_omega = 5/3`. Used by (P), not by S1/S2.
6. **Textbook.** Cauchy on a polydisc. Named, not looked up.
7. **The induction's re-basing.** To use (M), (C), (P) the d-free leaf's norms and its shrinking
   sequence must be restated on `Sigma_tau` with the fixed loss `K`; its constants stay d-free,
   but this re-indexing is not carried out here. It must also include the width reset of section
   6(C): the starting width must satisfy `tau_0 <= tau_* = delta0/(2 A C^2)`, an absolute domain
   loss of about `1/C^2 ~ 10^-4912`, not merely a `K`-loss. The d-free induction assumes
   hypothesis S on `0 < tau <= sigma = 1/24` and concludes on `T_(sigma/2)`; those widths are
   not reached with the crude `C`, so the consumer's fixed-width domain is not recovered here.

The ODE/source joins are thus isolated as antecedents of the micro-implication; this leaf does
not claim the parent closed.

## 9. What the program checks

`uv run chemlean three_bodies/leaves/h4-k1-reverse-time-tube.chem.py` passes; `--sorries`
reports "not finished (8 theorems; resting 1 on sorry)" and lists the three antecedents of
section 8 (LIP including its two-point form, group law/period, `K_in` facts). The program
evaluates the scalar identities on **finite rational grids** (`ai, bi` ranges), so it is a spot
check, not a universal proof; the identities below are hand-verified for all positive widths and
it is that hand argument, not the grid, that establishes them.

* `A^2 >= 3 a_min^2`, so `A/a_min >= sqrt(3) > 1`;
* `C_A a_min = C A` exactly, and `C_A a_x >= C A` at the other coordinate; the naive `C` factor
  undershoots at the tight coordinate;
* `(A tau_*)^2 = delta0^2/(4 C^4) <= delta0^2/(C^2+1)^2`, the reverse-time condition;
* `delta = 1/(2C) <= 1/C` and `<= 1/2`, and the circumscribed radius `delta tau A <= A tau/C`;
* `(K a_x)^2 >= (2A)^2` for `K = 2A/a_min`, so the reverse-time ball of radius `2 A tau` sits in
  `Sigma_{K tau}` (the check uses the sharp `2A`, not the weaker `A`);
* the derivative constant `2C/(tau a_x)` is a function of d-free numbers.

Not checked: the derivative counterexample of section 5 (hand arithmetic, written out), the
reverse-time ball argument, and all of section 8.

## 10. Verdict

**Conditional.** Exact S1: `g_t(T_tau(c))` lies in `T_{C_A tau}` of `(g_t c_in, y, v)`, same
outer centre `(y,v)`, and `Sigma_tau` is exactly flow-invariant. Exact S2: every point of
`Sigma_tau` has a polydisc of radii `(1/(2C)) tau a_x(c)` inside `Sigma_{K tau}`; its outer part
lies within `(1+delta) tau a_x(c) <= K tau a_x(c)` of `c`'s outer part, though its outer centre is
`z`'s outer part, not `c`'s. Both hold for `0 < tau <= delta0/(2 A C^2)` and all real `t`; all
constants are d-free. The literal same-width S2 is trivial; the literal same-width S1 is false
(counterexample). The proposed route is valid **after** replacing `C` by `C_A = C A/a_min` and
`delta0/C` by `delta0/(2 A C^2)`, and after reformulating the induction's norms on the
saturation **and rescaling the data tube**: since `tau_*` is about `10^4913` times below
`sigma = 1/24`, S1/S2 as proved do not instantiate hypothesis S at the induction's width, and the
downstream fixed-width domain is not recovered with the crude `C`. The leaf is conditional on the
Gronwall Lipschitz input (including its two-point form) and the ODE/period facts; it does not
close the parent, does not reach the consumer width, and is not strict.
