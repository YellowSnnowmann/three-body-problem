# h6-shared-join-7-h-ode-uniqueness: the ODE uniqueness rule, proved once

Shared join **H-ODE-U** (an analytic rule, not a chemlean rule): two solutions of one holomorphic
ODE that agree at one time agree on their whole common connected interval. It closes, once, the
fifth bullet of section 10 of
[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md), which the consumer calls
**T-uniqueness** and uses only to glue flow pieces and to obtain the group law. This file completes
the paused draft recorded in commit `c340747`.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no join made only by reading, no open reduction, and no missing
case. The base is the standard analysis of section B: holomorphic maps are real `C^1` and analytic,
the fundamental theorem of calculus and the mean value inequality, the completeness and supremum
properties of `R`, power-series algebra, and connectedness. Chemlean cannot check a proof about an
interval of real times, a complex disc, a derivative, a limit, or a clopen connectedness argument,
so by [H-CLOSURE](H-CLOSURE.md) the node is barred from strict closure exactly as the consumer
already records for its own section-10 inputs. The join itself is no longer a read join: it is a
theorem with a written proof. The independent second-agent check is the one closure step outside
this file.

## The shared statement

The task words the rule with a real interval. The consumer's flow is holomorphic in a **complex
time**, so the file proves both the real form and the holomorphic form. They are the same uniqueness
rule on the two kinds of time the tree uses; neither is assumed, and neither is a weakening of the
other.

**H-ODE-U (real time).** Let `N >= 1`. Let `D` be an open subset of `C^N` and `Z: D -> C^N`
holomorphic. Let `I` be a nonempty **connected** interval in `R` and `t_0 in I`. Let
`z_1, z_2: I -> D` be continuous and satisfy the integral form of the ODE,

    z_i(t) = z_i(t_0) + int_{t_0}^{t} Z(z_i(s)) ds,        t in I.

If `z_1(t_0) = z_2(t_0)`, then `z_1(t) = z_2(t)` for every `t in I`.

**H-ODE-U-C (complex time).** Let `Omega` be a nonempty connected open subset of `C`. Let
`D` be an open subset of `C^N` and `Z: D -> C^N` holomorphic. Let `z_1, z_2: Omega -> D` be
holomorphic and satisfy `z_i'(t) = Z(z_i(t))` for every `t in Omega`. If `z_1(t_0) = z_2(t_0)` at
one `t_0 in Omega`, then `z_1 = z_2` on `Omega`.

The norm is the Euclidean norm on `C^N` viewed as `R^{2N}`; the integral is the ordinary
finite-dimensional Riemann integral. The scalar case `N = 1` is included, and so is a real domain
`D subset R^N` with `Z: D -> R^N` of class `C^1` (the same proof as H-ODE-U, with the real
derivative).

**The differential form, real time.** If `z_i` is `C^1` on `I` and `z_i'(t) = Z(z_i(t))`, the
displayed identity holds by the fundamental theorem of calculus (B2), so H-ODE-U applies.
Conversely, if `z_i` is continuous and satisfies the identity, the right side is `C^1` in `t` with
derivative `Z(z_i(t))` (B2), so `z_i` is `C^1` and solves the differential equation. Thus "solves
the ODE" is unambiguous. The consumer's flow is `C^1` and holomorphic, so it meets both readings.

**Why this is not a weakened statement.** Neither form assumes smallness, an explicit Lipschitz
constant, boundedness of the time set, an interior point `t_0`, real-valuedness, or more than a
single time of agreement. H-ODE-U-C is neither a weakening nor a strengthening of H-ODE-U: it is
the same uniqueness rule for the time domain the consumer's flow uses (a connected domain in `C`
rather than an interval in `R`). It is proved below, not assumed. The proof derives the Lipschitz
constant from compactness of a ball in the open domain; it is not put into either claim.

## Consumer

Only one consumer is listed in the task.

* **[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md)**, section 10 fifth
  bullet: "T-uniqueness. Two solutions of a holomorphic ODE with the same initial datum agree on
  their common interval. (Glue the flow pieces; the group law.)" Its two uses are:

  1. **Lemma 4.1** (section 4), the gluing of the local flow polydiscs into the global complex flow
     `Phi` on `Theta = {(z,tau) : Phi_tau(z) exists}`. The text says "gluing, `Theta` is open and
     `Phi` is holomorphic on `Theta` (T-Weierstrass, and T-uniqueness for the gluing)".
  2. **Lemma 6.1** (section 6), the group law `g_s o g_t = g_{s+t}` for `g_s = Phi_{s/omega}`.

  The field is `X_{H_inner} = (p/mu, -mu q/|q|^3)` (or `X_I = X_{H_inner}/omega`), the domain is
  the fixed complex tube where `q != 0`, the time is complex (`1/omega` is a **non-constant**
  holomorphic function of `H_inner`, consumer section 2), and the two branches are the flow maps.
  The consumer's `T-Identity'` (section 10 fourth bullet) is a different input, used for
  `g_{2pi}=id`; the present file does not use it. Section C checks each instance.

## Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): the Statement and header;
  sections 1 and 2 where they define `H_inner`, the field, `omega`, the domain `D` and the tube;
  section 3 (Lemma 3.1, the local Picard flow); section 4 (Lemma 4.1 and Remark 4.2); section 5
  (Lemma 5.1); section 6 (Lemma 6.1); section 10 (all five bullets, the fifth quoted above); and
  part of section 11. Sections 7 to 9 and 12 were not read; they do not state or use
  T-uniqueness.
* [H-CLOSURE](H-CLOSURE.md): the strict-closure rule and the analysis-base bar. [H-README](H-README.md):
  the status convention. Used to set the status, not as a mathematical premise.
* [h6-shared-join-6-h-real-slice-identity](h6-shared-join-6-h-real-slice-identity.md) and its
  program: read in full as the companion shared-join file in the same series. Not a premise.
* chemlean `docs/specs/language.md` (the `@theorem`, `unknown`, `given`, `show` entries),
  `docs/specs/growth.md` and `docs/adr/0030-bound-how-fast-motions-drift-apart.md`: read to confirm
  that the `gronwall` rule is a strict-inequality bound for polygonal motions and is not an
  equality-at-zero uniqueness rule. Not a mathematical premise.
* No note of this tree and no external paper or textbook is quoted or used. The analysis of
  section B is recalled and stated, not read from a source.

## Joins made by reading (none)

No assertion of a note, leaf or paper is a premise. The only inputs to H-ODE-U and H-ODE-U-C are
the base facts B1-B6 of section B, which are general analysis, stated precisely. In the consumer
instance of section C, the conservation of `H_inner` and `omega = omega(H_inner)` are the
consumer's own stated facts (its sections 2 and 6), used only to identify the autonomous field of
`g_s`; they are not premises of the uniqueness theorem.

## A. The proof

### A.0 Notation

Write `|.|` for the Euclidean norm on `C^N = R^{2N}`, `B(a,r)` for the open ball, and `Bbar(a,r)`
for the closed ball. For a `C^1` map `F` into `C^N`, `DF` is its real derivative and `||DF||` its
operator norm.

### A.1 Local Lipschitz continuity of a holomorphic field

**Lemma A.1.** Let `a in D`. There are `r > 0` and `M < inf` with `Bbar(a,2r) subset D` and

    |Z(x) - Z(y)| <= M |x - y|        for all x, y in Bbar(a,r).

*Proof.* Since `D` is open, choose `rho > 0` with `Bbar(a,rho) subset D`. By B1, `Z` is real
`C^1`, so `DZ` is continuous; on the compact set `Bbar(a,rho)` it is bounded. Put
`M = sup_{Bbar(a,rho)} ||DZ|| < inf` and `r = rho/2`. Let `x,y in Bbar(a,r)`. The segment
`gamma(s) = x + s(y-x)`, `0 <= s <= 1`, lies in `Bbar(a,r)` because a ball is convex, hence in
`Bbar(a,rho) subset D`. By the chain rule, `(Z o gamma)'(s) = DZ(gamma(s))(y-x)`. By B2,

    Z(y) - Z(x) = int_0^1 DZ(gamma(s))(y-x) ds,

so the norm inequality of B2 gives

    |Z(y) - Z(x)| <= int_0^1 ||DZ(gamma(s))|| |y-x| ds <= M |y-x|.   QED

### A.2 The integral Grönwall comparison

**Lemma A.2.** Let `alpha < beta`, let `F: [alpha,beta] -> [0,inf)` be continuous, and let `K >= 0`
with

    F(t) <= K int_alpha^t F(s) ds        for all t in [alpha,beta].

Then `F(t) = 0` for all `t in [alpha,beta]`.

*Proof.* Put `G(t) = int_alpha^t F(s) ds`. By B2, `G` is `C^1`, `G(alpha) = 0`, `G >= 0` and
`G' = F <= K G`. Put `H(t) = exp(-K(t-alpha)) G(t)`. Then `H` is `C^1` and

    H'(t) = exp(-K(t-alpha)) (G'(t) - K G(t)) <= 0.

By the mean value theorem (B3), a function with nonpositive derivative on an interval is
nonincreasing. Hence `H(t) <= H(alpha) = 0` for `t >= alpha`. But `exp(-K(t-alpha)) > 0` and
`G >= 0`, so `H >= 0`. Therefore `H = 0`, `G = 0`, and `F = G' = 0`.   QED

### A.3 Local uniqueness at a point of agreement

**Lemma A.3.** In the setting of H-ODE-U, let `t_0 in I` with `z_1(t_0) = z_2(t_0) = a`. There is
`epsilon > 0` such that `z_1(t) = z_2(t)` for every `t in I` with `|t - t_0| < epsilon`.

*Proof.* Take `r, M` from Lemma A.1. By continuity of `z_1, z_2` at `t_0` and `z_i(t_0) = a`,
there is `epsilon > 0` with `|z_i(t) - a| <= r` whenever `t in I` and `|t - t_0| <= epsilon`.

First take `t in I` with `t_0 <= t <= t_0 + epsilon`. Then `d = z_1 - z_2` satisfies
`d(t_0) = 0` and, by the integral equations,

    d(t) = int_{t_0}^t [Z(z_1(s)) - Z(z_2(s))] ds.

Put `F(t) = |d(t)|`. On the segment of times, both `z_i(s)` lie in `Bbar(a,r)`, so Lemma A.1
applies at each `s`. The norm inequality of B2 gives

    F(t) <= int_{t_0}^t |Z(z_1(s)) - Z(z_2(s))| ds <= M int_{t_0}^t F(s) ds.

Lemma A.2 on `[t_0, beta']`, for any `beta' in I` with
`t_0 < beta' < min(t_0 + epsilon, sup I)`, gives `F = 0` on `[t_0, beta']`; every
`t in I cap [t_0, t_0 + epsilon)` is at most such a `beta'`, so `F(t) = 0`. (If no such `beta'`
exists, the one-sided piece is a single point.)

For `t <= t_0`, the same computation with the orientation reversed gives
`F(t) <= M int_t^{t_0} F(s) ds`. Put `Ftilde(tau) = F(t_0 - tau)`. Then
`Ftilde(tau) <= M int_0^tau Ftilde(u) du` for `tau` with `t_0 - tau in I`; Lemma A.2 on the closed
pieces `[0, beta'']` inside that set gives `Ftilde = 0` at every such `tau`, hence `F = 0` on the
left piece as well. Combining the two pieces proves the claim.   QED

### A.4 A nonempty clopen subset of an interval is the interval

**Lemma A.4.** Let `I subset R` be a nonempty connected interval. If `S subset I` is nonempty, open
in `I` and closed in `I`, then `S = I`.

*Proof.* Suppose `S != I`. Pick `a in S` and `b in I \ S`. We treat `a < b`; the case `a > b` is
the mirror image, written after it. Assume `a < b`. Then `T = S cap [a,b]` is nonempty (`a in T`)
and bounded above by `b`, so `c = sup T` exists by B3. Since `a <= c <= b` and `I` is an interval,
`c in I`.

For each `n >= 1`, the number `c - 1/n` is not an upper bound of `T`, so there is
`s_n in T` with `c - 1/n < s_n <= c`; hence `s_n -> c`. Each `s_n` lies in `S`, and `S` is
closed in `I`, so `c in S`. Since `S` is open in `I`, there is `delta > 0` with
`(c-delta,c+delta) cap I subset S`. Choose
`c' = c + min(delta/2, (b-c)/2)`. Then `c < c' < b`, and `c' in (c-delta,c+delta) cap I`
because `c' in (c,b] subset I`. Hence `c' in S cap [a,b] = T`, contradicting `c = sup T`.

If `a > b`, put `T = S cap [b,a]` and `c = inf T`; it exists by B3 since `T` is nonempty and
bounded below by `b`, and `c in I` because `b <= c <= a`. For each `n >= 1`, `c + 1/n` is not a
lower bound, so there is `s_n in T` with `c <= s_n < c + 1/n`; then `s_n -> c`, and `c in S` by
closedness. Openness gives `delta > 0` with `(c-delta,c+delta) cap I subset S`; choose
`c' = c - min(delta/2, (c-b)/2)`, so `b < c' < c` and `c' in I cap S cap [b,a] = T`, contradicting
`c = inf T`. In both cases `S != I` is impossible. Therefore `S = I`.   QED

### A.5 The real-time theorem

*Proof of H-ODE-U.* Let `S = {t in I : z_1(t) = z_2(t)}`.

* *S is nonempty:* `t_0 in S` by hypothesis.
* *S is closed in I:* `z_1 - z_2` is continuous on `I`, and `S` is the preimage of the closed set
  `{0}`.
* *S is open in I:* let `t in S`. Lemma A.3 gives `epsilon > 0` with
  `z_1 = z_2` on `I cap (t-epsilon, t+epsilon)`. That relative interval is a neighbourhood of `t`
  in `I` contained in `S`.

By Lemma A.4, `S = I`. Hence `z_1 = z_2` on `I`.   QED

No case was dropped: `I` may be open, closed, half-open, bounded, unbounded or a single point; `t_0`
may be an endpoint; the argument is one-sided there and Lemma A.4 still applies. Time reversal is
handled inside Lemma A.3.

### A.6 The complex-time theorem

*Proof of H-ODE-U-C.* Let `S = {t in Omega : z_1(t) = z_2(t)}`.

*S is nonempty:* `t_0 in S`. *S is closed in Omega:* `z_1 - z_2` is continuous and `S` is the
preimage of `{0}`. It remains to show `S` is open.

Let `t_* in S` and `a = z_1(t_*) = z_2(t_*)`. Choose `R > 0` with `Bbar(a,3R) subset D`.
By continuity, choose `rho > 0` with `Bbar(t_*,rho) subset Omega` and `|z_i(t) - a| < R` for
`t in Bbar(t_*,rho)`. Put `w = z_1 - z_2`. Then `w` is holomorphic on `B(t_*,rho)`, `w(t_*) = 0`,
and `|w(t)| < 2R` there. For `t` in this ball the whole segment
`z_2(t) + u w(t)`, `0 <= u <= 1`, lies in `Bbar(a,3R) subset D`, because
`|z_2(t) + u w(t) - a| <= |z_2(t)-a| + |w(t)| < R + 2R = 3R`. Hence

    B(t) = int_0^1 DZ(z_2(t) + u w(t)) du

is defined and holomorphic in `t` on `B(t_*,rho)`: for each `u` the integrand is holomorphic in
`t`, and the `u`-integral of a continuous family of holomorphic functions is holomorphic (expand in
a power series and integrate term by term, B4). By the chain rule and the fundamental theorem of
calculus along the segment (B5),

    w'(t) = Z(z_1(t)) - Z(z_2(t)) = B(t) w(t).

Choose `m in (0,rho)` so that the power series of `w` and `B` about `t_*` converge on
`|t-t_*| < m`. Write

    w(t) = sum_{n>=0} w_n (t-t_*)^n,        B(t) = sum_{n>=0} b_n (t-t_*)^n.

By B4, `w'` has the series `sum_n (n+1) w_{n+1}(t-t_*)^n` and `B w` the convolution series. Since
`w' = B w` as functions, the coefficients agree:

    (n+1) w_{n+1} = sum_{k=0}^{n} b_{n-k} w_k        for every n >= 0.

Now `w_0 = w(t_*) = 0`. If `w_0 = ... = w_n = 0`, then the right side is `0`, so `w_{n+1} = 0`.
By induction, `w_n = 0` for every `n`, and therefore `w = 0` on `B(t_*,m)`. Thus `S` is open in
`Omega`.

So `S` is a nonempty subset of the connected set `Omega` that is both open and closed in `Omega`.
By B6, `S = Omega`. Hence `z_1 = z_2` on `Omega`.   QED

## B. The analysis base (not read, stated)

The proof uses six textbook facts. They are the analysis base, not joins made by reading a source of
this tree.

* **B1 (holomorphic implies smooth and analytic).** A holomorphic map on an open set of `C^N` is
  real `C^1`, with continuous real derivative `DZ`; and about each point it is the sum of a
  convergent power series (Cauchy's integral formula in each variable). A.1 uses the `C^1` part;
  A.6 uses the power series.
* **B2 (fundamental theorem of calculus, mean value inequality, integral norms).** For a `C^1`
  curve `gamma: [0,1] -> C^N`, `gamma(1) - gamma(0) = int_0^1 gamma'(s) ds`; for continuous `F`,
  `d/dt int_alpha^t F(s) ds = F(t)`; and `|int_a^b f| <= int_a^b |f|`. The first two give the mean
  value inequality `|Z(y)-Z(x)| <= sup ||DZ|| |y-x|` used in A.1.
* **B3 (complete ordered field).** `R` is a complete ordered field: every nonempty subset bounded
  above has a supremum, and the mean value theorem holds for differentiable functions on an
  interval. A.2 uses the monotonicity consequence of the mean value theorem; A.4 uses the
  supremum.
* **B4 (power-series algebra).** About a point of its domain a holomorphic function has a
  convergent power series; the product of two such series is the convolution series; term by term
  differentiation gives the series of the derivative; and a convergent power series that vanishes
  on a neighbourhood of its centre has all coefficients zero. Used in A.6 (and only there).
* **B5 (chain rule and FTC along a complex segment).** If `F` is holomorphic on an open set
  containing the segment from `x` to `y`, then
  `F(y) - F(x) = int_0^1 DF(x+u(y-x))(y-x) du`, and for holomorphic `F` the real derivative `DF`
  acts as multiplication by the complex derivative. A.6 uses this; A.1 uses the real case, which is
  B2.
* **B6 (connectedness).** A nonempty subset of a connected topological space that is both open and
  closed is the whole space; a nonempty connected subset of `R` is an interval. A.6 uses the first;
  A.4 proves the interval form from the supremum property of B3, so connectedness of an interval is
  not an extra read join.

Nothing in B1-B6 is a claim about the three-body problem.

## C. The consumer's instance

Take the setting of [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md).

1. **The field and the domain.** `D` is the complex tube where `q != 0`, so
   `X_{H_inner} = (p/mu, -mu q/|q|^3)` is holomorphic on `D` (section 2). On the same tube
   `1/omega = 1/omega(H_inner)` is holomorphic and bounded by `1/omega_min` (sections 2 and 6), so
   `X_I = X_{H_inner}/omega` is holomorphic. These are the `Z` of H-ODE-U and H-ODE-U-C.

2. **The gluing in Lemma 4.1.** Lemma 3.1 gives, at every base point, a holomorphic local
   solution of `d_tau Psi = X_{H_inner}(Psi)` on a product polydisc, with a prescribed value at the
   base time. H-ODE-U-C is exactly the local uniqueness that makes these pieces consistent. First,
   two charts based at time `0` agree on their whole product overlap: their common `z`-ball is
   convex and hence connected, their common `tau`-disc contains `0`, and for each fixed `z` in the
   common ball the two maps `tau |-> Psi_i(z,tau)` are holomorphic solutions on that disc with the
   same value `z` at `tau = 0`, so H-ODE-U-C gives equality. Second, fix `z`. The time-domain of
   the flow from `z` is covered by overlapping discs on each of which a local solution is defined.
   At each overlap the two local solutions agree at the shared time: the continuation is started
   from the value already reached. H-ODE-U-C identifies them on the overlap. Hence the value at
   `(z,tau)` does not depend on the chain, and `Phi` is well defined. Holomorphy is local, from the
   charts. The consumer's compactness argument on `K_* x [-T_*,T_*]` supplies the finite covering
   used in Lemma 4.1; the local step that makes the gluing consistent is H-ODE-U-C.

3. **The group law in Lemma 6.1.** The consumer's section 6 records that `H_inner` is conserved
   along `Phi` and that `omega = omega(H_inner)`; hence `omega` is constant along the flow and
   `g_s = Phi_{s/omega}` satisfies `d g_s/ds = X_I(g_s)` with `X_I = X_{H_inner}/omega`
   holomorphic. Fix `z in T` and real `s,t` in the two-period range. Consider the two functions of
   the complex variable `sigma`,

       u(sigma) = g_{sigma+t}(z),        w(sigma) = g_sigma(g_t(z)).

   On the common connected domain where both are defined, both are holomorphic in `sigma` (they are
   `Phi` at a holomorphic time), take values in `D`, and solve the same holomorphic ODE
   `y' = X_I(y)`. The domain covers the real segment from `0` to `s`: for `z in T_r`, the
   consumer's `phi(z) < r` puts `g_t(z)` in `{dist(.,K) < r} subset U` for the two-period range, so
   Lemma 4.1 gives the flow from `g_t(z)` as well (this is the consumer's section-5 placement of
   the orbit, not the group law). They agree at `sigma = 0`: `u(0) = g_t(z) = w(0)`. H-ODE-U-C
   gives `u = w`.
   At `sigma = s` this is `g_{s+t}(z) = g_s(g_t(z))`, the group law. The real-time H-ODE-U is not
   needed separately here: real `sigma` is a point of the complex domain. The conservation of
   `H_inner` used in this item is the consumer's own premise, not a premise of the uniqueness
   theorem.

4. **What is not assumed.** No smallness of the field, no explicit `M`, and no `p,d`-dependence
   enters either form. The consumer's constants stay `p,d`-free because `M` is built from the fixed
   compact ball and the fixed field, exactly as its Lemma 4.1 already does.

The statement is generic, so it would serve any other leaf that quotes the same T-uniqueness. The
task lists one consumer, and only that instance is checked here.

## D. Sharpness: the hypotheses that cannot be dropped

1. **Connectedness of the time set is necessary.** Take `N = 1`, `D = C`, `Z = 0` (holomorphic),
   `I = (-2,-1) union (1,2)` (not connected), `t_0 = 3/2`, `z_1(t) = 0`, and
   `z_2(t) = 0` on `(1,2)`, `z_2(t) = 1` on `(-2,-1)`. Both are `C^1` on `I` and solve `z' = 0`;
   they agree at `t_0` and differ at `-3/2`. So the word "connected" in both claims is not
   decoration. The companion program checks the values exactly.
2. **Continuity of the field alone is not enough; the holomorphic (locally Lipschitz) hypothesis is
   used.** The scalar real field `f(x) = 2 sqrt(|x|)` is continuous but not Lipschitz at `0`, and
   not holomorphic. The two `C^1` functions `x_1 == 0` and `x_2(t) = 0` for `t <= 0`,
   `x_2(t) = t^2` for `t >= 0`, both solve `x' = f(x)`, agree at `0`, and differ for every `t > 0`.
   This does not conflict with H-ODE-U: the real form requires `Z` of class `C^1`, and the
   holomorphic form requires `Z` holomorphic. Holomorphy enters through B1, which gives the local
   Lipschitz bound of A.1.
3. **One time is the weakest nonvacuous hypothesis and is enough.** Agreement on an open set, on a
   sequence approaching `t_0`, or on one side each gives a point of agreement to which A.3 or A.6
   applies. No separate "propagation" hypothesis is hidden.
4. **The complex form cannot be replaced by the real form on a single real line.** Two holomorphic
   solutions could agree on one real line and differ elsewhere only if the difference vanished on a
   set with an accumulation point, which power-series uniqueness (B4) forbids on a connected
   complex domain; that is precisely what A.6 proves. The real form is kept because a real `C^1`
   solution need not be given as a holomorphic function of a complex time.

## E. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo B1-B6:** H-ODE-U (local Lipschitz lemma, integral Grönwall
  lemma, one-sided time reversal, endpoint cases, connectedness propagation) and H-ODE-U-C (local
  linearisation, power-series recurrence, clopen connectedness). The sharpness examples show that
  neither connectedness nor a Lipschitz field can be removed.
* **No `sorry`:** the companion program has none, and `--sorries` lists none.
* **No join made by reading:** no note, leaf or paper is a premise. B1-B6 are general analysis,
  stated.
* **No open reduction:** the proof is not reduced to another open obligation.
* **The exact blocker to `strict_closed`:** B1-B6 are analytic and are not checked by chemlean.
  Chemlean's prover works with exact arithmetic and `lasts`-style rates; it has no rule for a
  continuous interval of real times, a complex disc, a derivative, an integral, a limit, or the
  supremum property, and its `gronwall` rule is deliberately a strict-inequality bound for
  polygonal motions, not an equality-at-zero uniqueness rule (chemlean `docs/specs/growth.md`,
  ADR 0030, read). This is the same "bar from an unshown analysis base" that
  [H-CLOSURE](H-CLOSURE.md) applies to the k7 clock family and that the consumer already records
  for its own section-10 inputs. No new chemlean rule is *essential* for this task: the route
  chosen is the standard uniqueness proof, and it closes the read join. For completeness, a
  kernel-checked version would require a genuinely new chemlean rule (a continuous ODE uniqueness
  or comparison principle) with its part in `certificates.py`, its tests, and an ADR; that would be
  a separate chemlean pull request, and it is not proposed or needed here. This file does not edit
  chemlean.
* **Status:** `proved`, `strict_closed = false`, residual B1-B6 and the independent second-agent
  check, which is outside this file.

## F. Checks

The companion program [h6-shared-join-7-h-ode-uniqueness.chem.py]
(h6-shared-join-7-h-ode-uniqueness.chem.py) checks only finite exact scalar algebra: the
disconnected-interval counterexample at exact rationals; the non-Lipschitz counterexample at exact
rationals, including the derivative identities; the first three coefficients of a solution of
`w' = B w` with `w(0) = 0`; the difference-of-squares factorisation behind the Lipschitz bound;
and the group-law time arithmetic `s/omega + t/omega = (s+t)/omega`. It proves no ODE statement;
the hand proof above is the proof. No float is used.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-7-h-ode-uniqueness.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-7-h-ode-uniqueness.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-7-h-ode-uniqueness.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-7-h-ode-uniqueness.chem.py

## G. Run results

This pass, in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    three_bodies/leaves/h6-shared-join-7-h-ode-uniqueness.chem.py: ok (5 theorems; resting 2 on assumptions)
    three_bodies/leaves/h6-shared-join-7-h-ode-uniqueness.chem.py: ok (5 theorems; resting 2 on assumptions)   [--sorries]
    All checks passed!                       [ruff check]
    1 file already formatted                 [ruff format --check]

`--sorries` lists no `sorry`. The 2 theorems "resting on assumptions" are the ones with `given`
hypotheses: the zero-initial recurrence (four `given`, all hypotheses of the algebraic shadow) and
the group-law time arithmetic (the `given omega != 0`). Those `given` are the hypotheses of the
finite checks, not unproven steps. No float is used.

The tree's general theorem check is unchanged by this file (which it does not import):

    three_bodies/general_theorem.chem.py: not finished (10 theorems; resting 1 on sorry, 9 on assumptions)
      three_bodies/general_theorem.chem.py:328: theorem 'what_is_left_is_open'
        to show: open: a finite calculation that tells, for every exact start with energy of 0 or below,
        whether the three stay within some size, or one leaves with no speed to spare, or one swings
        out for ever

The one `sorry` is the open problem itself, the same list recorded in [H-CLOSURE](H-CLOSURE.md).
