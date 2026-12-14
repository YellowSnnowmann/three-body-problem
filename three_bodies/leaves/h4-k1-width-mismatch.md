# H4 K1: the width mismatch — is hypothesis S reachable at `sigma = 1/24`?

Leaf `h4-k1-width-mismatch`. Kind: reduction and obstruction. Serves
`r3-k1-data-d-free-induction-constants` and, through it,
`r2-g1-h21-induction-and-p-analyticity`. It settles one question only: whether the exact
consumer hypothesis S at the consumer's fixed width can be reached from the proved input.

Read for this leaf: [h4-k1-reverse-time-tube.md](h4-k1-reverse-time-tube.md) (the whole file,
with its [review](h4-k1-reverse-time-tube.review.md) and [recheck](h4-k1-reverse-time-tube.recheck.md)),
[r3-k1-data-saturated-tube.md](r3-k1-data-saturated-tube.md) (claims (i),(ii), sections 3 and 4),
[r3-k1-data-d-free-induction-constants.md](r3-k1-data-d-free-induction-constants.md) (sections 1,
2, 5, 6, 7), [r3-k1-data-s4a-chart-transfer.md](r3-k1-data-s4a-chart-transfer.md) (sections 1 and
3, and line 150), and [r3-k1-data-relative-cauchy.md](r3-k1-data-relative-cauchy.md) (section 1).

**Status: strict_closed = false.** No program accompanies this leaf; everything below is hand
arithmetic on constants already proved elsewhere. The reviewed arithmetic core of the
reverse-time leaf (`C_A`, `tau_*`, the same-width counterexample) is taken as read and is not
re-derived. The huge Gronwall constant is kept explicit: `C = exp(2 pi Lambda)` with
`Lambda <= 900`, so `C ~ 10^2456` and `C^2 ~ 10^4911`.

## 1. The exact consumer statements

The d-free induction, section 1, assumes:

> **(S1)** `T_tau` is invariant under `g_t`, `t` real, and `g_t` leaves `(Y', V', c)`'s outer
> part alone. **(S2)** Cauchy: if `z` is in `T_(tau - delta)(c)`, the closed polydisc about `z`
> with radii `delta a_x(c)` lies in `T_tau(c)`.

The tube is N there: per coordinate `|q_i - q_ri| <= tau a_q`, `|u_i - u_ri| <= tau a_u`,
`|Y'_i - y_i| <= tau |y|`, `|V'_i - v_i| <= tau c_m |y|^(-1/2)`, with `0 < tau <= sigma`
and `sigma = 1/24`. S4a uses the same S2 at `sigma/2` with margin `sigma/4` (line 150 of
[r3-k1-data-s4a-chart-transfer.md](r3-k1-data-s4a-chart-transfer.md)).

Two facts separate the two clauses.

**S2-literal is width-free.** If `z in T_(tau-delta)(c)` and `|q'_i - z_i| <= delta a_q`, then
`|q'_i - c_qi| <= delta a_q + (tau - delta) a_q = tau a_q`, and likewise in the other three
coordinates. This is a triangle inequality. It holds for **every** tube, every width, with no
flow and no reverse time. The exact S2 the consumer writes is therefore true at `sigma = 1/24`
already, and its only constraint is `delta <= tau`.

**S1-literal is false.** The reverse-time leaf, section 5, computes the linearisation of
`X_I = a^(3/2)(u, -q/r^3)` at the circular point and finds `d(X_I)_{q_2} = 3 dq_1 + 4 a^(3/2) du_2`.
Along the corner `b = (0, tau a_q, 0, tau a_u, 0, 0)`,

    (g_t z)_{q_2} - (g_t c)_{q_2} = tau a_q + 4 t a^(3/2) tau a_u + O(t^2) > tau a_q,

and the opposite corner gives the negative, so the `q_2`-extent of `g_t(T_tau(c))` strictly
exceeds `2 tau a_q` for small `t > 0`. Every polydisc `T_tau(c')`, whatever its centre, has
`q_2`-extent exactly `2 tau a_q`. Hence `g_t(T_tau(c))` is not contained in any same-width
polydisc, at any width `tau > 0`, with any centre. This is a genuine counterexample, not a gap:
the exact consumer S1 is false. The counterexample is hand arithmetic (the derivative above);
the review and recheck both confirmed it.

Consequently the literal hypothesis S at fixed width is settled, and negatively: S1 fails.
The consumer itself says the literal S is not what the saturated-tube leaf proves and repairs it
by taking the norm on the saturation. The rest of this leaf decides whether that repaired S is
reachable at fixed width.

## 2. The repaired need, and the exact reverse-time threshold

The repair replaces `T_tau` by `Sigma_tau = union_c union_t g_t(T_tau(c))`, with inner widths
divided, and takes the norm on `Sigma_tau`. S1 then becomes exact at every width: for real `s`,
using the group law and `t` over all of `R`,

    g_s(Sigma_tau) = union_c union_t g_{s+t}(T_tau(c)) = Sigma_tau,

with no width loss. `g_s` fixes the outer coordinates, so "`g_t` leaves the outer part alone"
holds. This part of the repair is sound and width-free.

The surviving obligation is the **saturated** S2 at width `tau`: for `z in Sigma_tau`, find a
polydisc about `z` (inner radii `delta tau a_x(c)`, outer radii likewise) inside `Sigma_(K tau)`.
The only proved route is Lemma T of the reverse-time leaf: reverse the flow `g_t` and use the
two-point Lipschitz bound to pull a small ball about `z = g_t w` back near `w in T_tau(c)`.

With the **proved** Lipschitz input (LIP) — `|g_t z - g_t z0| <= C |z - z0|` for
`|z - z0| <= sigma_1 = delta0/C`, `delta0 = 1/100`, `C = exp(2 pi Lambda)`, `Lambda <= 900` —
Lemma T needs the transported offset `C A tau` and the target radius `A tau / C` both inside
`sigma_1`:

    A tau (C + 1/C) <= sigma_1 = delta0/C
      <=>  A tau (C^2 + 1) <= delta0
      <=>  A tau <= delta0 / (C^2 + 1),        (RT)

where `A = (3(a_q^2 + a_u^2))^(1/2)` and `A tau` is the physical (Hermitian) inner radius of the
tube. The value `tau_* = delta0/(2 A C^2)` of the reverse-time leaf satisfies (RT) because
`C^2 + 1 <= 2 C^2`. With `C ~ 10^2456` this gives `A tau_* ~ delta0/(2 C^2) ~ 10^-4914`.

The threshold (RT) is not about the relative width `tau` alone. It bounds the **physical inner
radius** `A tau`. The consumer's `sigma = 1/24` fixes the relative width; `A` is carried by the
inner widths `a_q, a_u`.

## 3. The obstruction: no Gronwall ball reaches the fixed width

The bound (RT) uses the particular ball radius `delta0 = 1/100` and the particular upper bound
`Lambda <= 900`. It could be an artifact of those choices. It is not. Write the same argument on
a general ball.

Let `delta > 0` and suppose `|DX_I| <= Lambda(delta)` on `union_{z0 in K_in} B(z0, delta)`, where
`B` is the Hermitian ball in `C^6`. Put `C(delta) = exp(2 pi Lambda(delta))`. The two-point
Lipschitz bound from the Gronwall step then holds for inputs within `delta / C(delta)` of a
centre (the difference trajectory must stay inside the `delta`-ball over one period). The
reverse-time step of Lemma T, run verbatim, needs

    A tau (C(delta) + 1/C(delta)) <= delta / C(delta)
      <=>  A tau (C(delta)^2 + 1) <= delta
      <=>  A tau <= delta / (C(delta)^2 + 1).       (RT-delta)

Now bound the right side over **all** admissible `delta`.

**(F1) Every admissible ball has `delta < 1`.** Take `z0 = (q0, u0) in K_in` with `|q0| = r0`.
The smallest `r0` on `K_in` is `49/100` (the worst case for this argument), and it is `< 1`.
The point `(0, u0)` has Hermitian distance `|q0| = r0` from `z0`, so it lies in `B(z0, delta)`
whenever `delta >= r0`; in particular `B(z0, 1)` contains it since `r0 < 1`. At `(0, u0)`,
`r = 0` and `X_I` is not holomorphic. Hence no holomorphic ball on which a derivative bound is
taken can have `delta >= 1` uniformly over `K_in`. (A sharper bound `delta < 49/100` exists;
`delta < 1` is all that is needed.)

**(F2) `C(delta) > 39` for every admissible `delta`.** `Lambda(delta)` is an upper bound for
`|DX_I|` on the ball, so it is at least the value at the real point `z0 in K_in`. There,
`X_{I,q} = a^(3/2) u`. Since `a = -1/(2 eps)` and `grad_u eps = u`, one has `grad_u a = 2 a^2 u`
and

    dX_{I,q}/du = a^(3/2) I + u (3 a^(5/2) u)^T = a^(3/2) ( I + 3 a u u^T ),

which is Hermitian positive definite with eigenvalues `a^(3/2)` and `a^(3/2)(1 + 3a|u|^2)`. So
`|dX_{I,q}/du| >= a^(3/2)`. Since `a(z0) in [7/10, 13/10]` on `K_in`,

    Lambda(delta) >= (7/10)^(3/2) > 0.5856,
    C(delta) = exp(2 pi Lambda(delta)) >= exp(2 pi * 0.5856) > 39.6.   (> 39 for short)

Combining (F1), (F2) and (RT-delta):

    A tau < 1 / (39.6^2 + 1) = 1/1569.2 < 6.4 * 10^-4      for every ball radius.   (OBS)

**The consumer's physical radius.** D1 is stated on the tube `U` of
[r3-k1-data-relative-cauchy.md](r3-k1-data-relative-cauchy.md): `|q - q_r| <= sigma Rq0` with
`Rq0 = 169/100`. For the induction's box `|q_i - q_ri| <= tau a_q` at `tau = sigma` to lie in
that `U`, the circumscribed Hermitian radius `sqrt(3) sigma a_q` must not exceed `sigma Rq0`,
so `a_q <= Rq0/sqrt(3) = 0.976`. At that data value (or any `a_q` of data scale), and any
`a_u > 0`,

    A sigma = sigma (3(a_q^2 + a_u^2))^(1/2) >= sqrt(3) sigma a_q = sigma Rq0 = 169/2400 = 0.0704.

So the fixed-width consumer tube at its data `q`-width has physical inner radius at least
`0.0704`, while (OBS) allows at most `6.4 * 10^-4`. The gap is at least a factor
`0.0704 / 6.4e-4 > 110`.

With the **proved** constant rather than the best possible Gronwall constant, the reachable
radius is `A tau_* = delta0/(2 C^2) ~ 10^-4914`, and the fixed-width data radius `0.0704`
exceeds it by about `10^4913`.

**This is the precise obstruction.** It is not that the reverse-time leaf did not try, or chose
`delta0 = 1/100` badly. For *every* ball radius, the reverse-time thickening must transport the
physical tube radius by the Gronwall constant and also fit the target radius inside the same
ball; (RT-delta) makes the reachable physical radius `delta/(C(delta)^2 + 1)`, and the two
bounds (F1) `delta < 1` and (F2) `C(delta) > 39` cap this at `< 6.4 * 10^-4`. The consumer's
data radius `0.0704` cannot be reached by any instance of this argument.

## 4. What a sound rescaling or rebasing can and cannot do

**It can produce a true statement on a smaller tube.** Choose the inner widths
`a_q', a_u'` (or the relative width `tau`) so that `A' tau <= delta0/(C^2 + 1)` — for the
proved constant, `A' tau <= ~10^-4914`. This is an absolute requirement on the numbers
`a_q, a_u, tau`; all of them are free of `d`, so the shrink is free of `d`. On that smaller
tube, (LIP) applies, Lemma T and the saturated S2 go through at relative width `tau` (in
particular at `tau = sigma = 1/24`), and the d-free induction can be re-run. Nothing in this
leaf contradicts that.

**It cannot reach the exact consumer hypothesis S.** The shrink replaces the tube with inner
`q`-width `a_q'` by a strictly smaller one. D1 still holds on it (a bound on a set restricts to
a subset), and the induction's constants are still d-free. But the consumer does not ask for
*some* tube: it asks for the tube of N at its widths, because (a) D1 is stated at
`|q - q_r| <= sigma Rq0`, and (b) S4a's chart transfer needs `Psi(T_(sigma')(x0))` inside
`T_(sigma/8)(c)` with the same `sigma` and the same inner widths (section 1 of
[r3-k1-data-s4a-chart-transfer.md](r3-k1-data-s4a-chart-transfer.md)). A shrink of the inner
widths by a factor `epsilon` forces `sigma'` to shrink by `epsilon` (the choice
`C_I sigma' <= sigma/8` becomes `C_I sigma' <= epsilon sigma/8`), so the chart tube covers only
an `epsilon`-fraction of the arc per chart. The constants stay d-free, but the fixed-width
uniform conclusion on the real arc is not recovered. That is a domain loss, not a reach.

Concretely, at data scale `epsilon >= 110` even under the optimistically small Gronwall
constant `39.6`, and `epsilon ~ 10^4913` under the proved `C`. Either way the consumer's stated
domain is not the domain on which the repaired S is proved.

**The sharp-constant route is not already justified, and does not reach it either.** The only
way to replace the Gronwall exponential by a modest constant is a direct bound on `sup |Dg_s|`
(or the closed form with Cauchy estimates). The saturated-tube leaf records a float estimate
`~11-12` and calls it a guess, and says the sharp route is `sorry` 2 and 3 of
[r2-g1-h21-circle-action-complex-tube.md](r2-g1-h21-circle-action-complex-tube.md); it is not
available here. Even granting it: on a collision-free ball `delta < 49/100` (the worst `r0`),
the reverse-time step still needs `A tau (C_sharp + 1/C_sharp) <= delta`, i.e. with
`C_sharp ~ 12` and `A tau = 0.0704`,

    A tau (C_sharp + 1/C_sharp) = 0.0704 * 12.08 = 0.85 > delta < 0.49,

so the fixed data radius still fails by a factor of at least about 2 (more if the true local
constant is `20-50`, as "a few times more on a `delta`-neighbourhood" suggests). A direct
Lipschitz route would therefore also need an absolute shrink, though a modest one, and it is
unproved besides. No already-justified argument reaches the fixed width at the data widths.

## 5. Dependencies

1. **(LIP)** and its two-point form, the group law, completeness, holomorphy, the real period
   `g_(2 pi) = id`, and the `K_in` facts: all read from
   [r3-k1-data-saturated-tube.md](r3-k1-data-saturated-tube.md) (claims (i),(ii); sections 2-4),
   proved-conditional there on ODE theory (T1) and the identity theorem (T2), which are `sorry`.
   Not reproved here.
2. **`delta0 = 1/100`, `C = exp(2 pi Lambda)`, `Lambda <= 900`.** The saturated-tube leaf,
   section 3. The lower bound `Lambda >= (7/10)^(3/2)` is a direct evaluation of the explicit
   `X_I` at a real point of `K_in`; it needs no antecedent.
3. **`sigma = 1/24`, `Rq0 = 169/100`, and the tube `U`.** [r3-k1-data-relative-cauchy.md](r3-k1-data-relative-cauchy.md)
   section 1, which reads them from the branch/Schwarz leaves.
4. **S4a's use of S2 and of the chart tube.** [r3-k1-data-s4a-chart-transfer.md](r3-k1-data-s4a-chart-transfer.md)
   line 150 and section 1 (`C_I sigma' <= sigma/8`, inner part `JI`).
5. **The same-width counterexample.** Reverse-time leaf, section 5 (hand derivative arithmetic);
   independently confirmed in its review and recheck. This leaf does not re-run it.
6. **Arithmetic.** Hand and exact: `(7/10)^(3/2) = 0.5857`; `exp(2 pi * 0.5857) = 39.64`;
   `39.64^2 + 1 = 1572.3`; `1/1572.3 = 6.36 * 10^-4`; `sigma Rq0 = 169/2400 = 0.07042`;
   `0.07042 / 6.36e-4 = 110.7`; `C = exp(1800 pi) = 10^2455.9`; `C^2 = 10^4911.8`;
   `A tau_* = delta0/(2 C^2) = 10^-4914.1`. No float enters the proof; the float estimate `~12`
   is quoted only as the leaf's own guess and is labelled as such.

## 6. Verdict

* **The exact consumer S2** (nested Cauchy on the plain tube, `z in T_(tau-delta)(c)` implies the
  `delta a_x(c)` polydisc lies in `T_tau(c)`) is **true at `sigma = 1/24`**, unconditionally, by a
  coordinate triangle inequality; it needs no flow, no reverse time and no width bound. It is not
  the obstruction.
* **The exact consumer S1** (same-width invariance of `T_tau`) is **false at every width**, by the
  derivative counterexample. So the literal hypothesis S cannot be reached at all; the
  saturation repair is mandatory.
* **The repaired (saturated) S at fixed width** requires the saturated S2. The only justified
  derivation (reverse-time Gronwall with `C = exp(2 pi Lambda)`, `Lambda <= 900`, `C ~ 10^2456`)
  reaches physical inner radius at most `delta/(C(delta)^2+1)`, and (F1)+(F2) cap this below
  `6.4 * 10^-4` for **every** ball radius. The consumer's data-scale physical radius
  `A sigma >= 0.0704` exceeds this by a factor `> 110`, and by about `10^4913` with the proved
  constant. **No Gronwall-ball argument reaches the fixed width at the data widths.**
* **A sound rebasing exists only by shrinking the absolute inner widths** (or the relative
  width) so that the physical radius obeys (RT); it is d-free and yields a correct saturated
  S1/S2 at `tau = 1/24` on the smaller tube. It does not instantiate the exact fixed-width
  hypothesis: it is a strict domain loss, and S4a's chart width shrinks by the same absolute
  factor. The d-freeness conclusion can survive on the shrunken tube; the consumer's stated
  fixed-width tube and arc coverage do not.
* **The sharp-constant route** is unproved (`sorry` in the circle-action leaf) and, on the
  realistic float estimate, still needs an absolute shrink of the data radius. It is not an
  already-justified escape.

**strict_closed = false.** The width mismatch is real and structural, not a loose constant: the
reverse-time saturation is a Gronwall construction, its constant is `exp(2 pi Lambda)`, and the
same constant must transport the physical tube radius before the target radius can fit. At the
consumer's fixed width and data inner widths this is impossible for every admissible ball. The
proved statement holds only on an absolutely shrunken tube. No claim is weakened and the huge
Lipschitz constant is not hidden.
