# h6-shared-join-7-h-ode-uniqueness: the ODE uniqueness rule, proved once

Shared join **H-ODE-U** (an analytic rule, not a chemlean rule): two solutions of one holomorphic
ODE that agree at one time agree on their whole common connected interval. It closes, once, the
fifth bullet of section 10 of
[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md), which the consumer calls
**T-uniqueness** and uses only to glue flow pieces and to obtain the group law.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no join made only by reading, no open reduction, and no missing
case. The base is the standard one-variable real analysis of section B (holomorphic implies `C^1`,
the fundamental theorem of calculus, the mean value inequality, completeness). Chemlean cannot
check a proof about an interval of real times, a limit, or a derivative, so by
[H-CLOSURE](H-CLOSURE.md) the node is barred from strict closure exactly as the consumer already
records for its own section-10 inputs. The join itself is no longer a read join: it is a theorem
with a written proof.

## The shared statement

Let `N >= 1`. Let `D` be an open subset of `C^N` and `Z: D -> C^N` holomorphic. Let `I` be a
nonempty **connected** interval in `R` and `t_0 in I`. Let `z_1, z_2: I -> D` be continuous and
satisfy the integral form of the ODE,

    z_i(t) = z_i(t_0) + int_{t_0}^{t} Z(z_i(s)) ds,        t in I.

**H-ODE-U.** If `z_1(t_0) = z_2(t_0)`, then `z_1(t) = z_2(t)` for every `t in I`.

The norm is the Euclidean norm on `C^N` viewed as `R^{2N}`; the integral is the ordinary
finite-dimensional Riemann integral. The scalar case `N = 1` is included, and so is a real domain
`D subset R^N` with `Z: D -> R^N` of class `C^1` (the same proof, with the real derivative).

**The differential form.** If `z_i` is `C^1` on `I` and `z_i'(t) = Z(z_i(t))` for every `t in I`,
the displayed identity holds by the fundamental theorem of calculus (section B, B2), so the theorem
applies. Conversely, if `z_i` is continuous and satisfies the displayed identity, the right side is
`C^1` in `t` with derivative `Z(z_i(t))` (B2 again), so `z_i` is `C^1` and solves the differential
equation. Thus "solves the ODE" is unambiguous below. The consumer's flow is `C^1`, so it meets
either reading.

**Why this is not a weakened statement.** The statement assumes no smallness, no explicit Lipschitz
constant, no boundedness of `I`, no interior point `t_0`, no real-valuedness, and no more than a
single time of agreement. It asks exactly what the consumer's sentence asks: the same holomorphic
field, one common connected interval, the same value at one time. The proof derives the Lipschitz
constant from the compactness of a ball in the open domain; it is not put into the claim.

## Consumer

Only one consumer is listed in the task.

* **[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md)**, section 10 fifth
  bullet: "T-uniqueness. Two solutions of a holomorphic ODE with the same initial datum agree on
  their common interval. (Glue the flow pieces; the group law.)" Its two uses are Lemma 4.1 (the
  gluing of local flow pieces) and Lemma 6.1 (the group law `g_s o g_t = g_{s+t}`). The instance is
  checked in section C: the field is `X_{H_inner}` (or `X_I = (1/omega) X_{H_inner}`), the domain
  is the fixed complex tube, the interval is a real interval of flow times, and the two branches
  are the flow maps. The complex-time gluing is not a separate case of H-ODE-U; it is H-ODE-U on
  the real slice followed by the identity theorem, which the consumer already carries as its
  fourth bullet `T-Identity'`.

## Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): the Statement, section 1
  (partly), sections 4, 5, 6, 10 and 11, and the header of its program. The fifth bullet of section
  10 is quoted above verbatim; the uses in Lemma 4.1 and Lemma 6.1 are read.
* [H-CLOSURE](H-CLOSURE.md) and [H-README](H-README.md): read for the strict-closure rule and for
  the existing "analysis base" bar.
* [h6-shared-join-real-slice-identity](h6-shared-join-real-slice-identity.md): read in full. It is
  the companion shared-join file in the same series and supplies the `T-Identity'` half of the
  consumer's complex gluing.
* No note of this tree and no external paper is used. The standard analysis of section B is
  recalled and stated, not read from a source.

## Joins made by reading (none)

No assertion of a note, leaf or paper is a premise. The only inputs are the base facts B1-B3 of
section B, which are general real analysis, stated precisely, not read from any source of this
tree. B2 and B3 are used only through the lemmas proved in section A; B1 supplies the local
smoothness that A.1 turns into a Lipschitz bound.

## A. The proof

### A.0 Notation

Write `|.|` for the Euclidean norm on `C^N = R^{2N}`, `B(a,r)` for the open ball, and `Bbar(a,r)`
for the closed ball. For a `C^1` map `F` into `C^N`, `DF` is its real derivative and
`||DF||` its operator norm.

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

Lemma A.2 on `[t_0, beta]`, with `beta = min(t_0 + epsilon, sup I)` (when `beta = t_0` there is
nothing to prove), gives `F = 0` on that piece.

For `t <= t_0`, the same computation with the orientation reversed gives
`F(t) <= M int_t^{t_0} F(s) ds`. Put `Ftilde(tau) = F(t_0 - tau)` for `tau >= 0`. Then
`Ftilde(tau) <= M int_0^tau Ftilde(u) du`, so Lemma A.2 gives `Ftilde = 0`. Hence `F = 0` on the
left piece as well. Combining the two pieces proves the claim.   QED

### A.4 A nonempty clopen subset of an interval is the interval

**Lemma A.4.** Let `I subset R` be a nonempty connected interval. If `S subset I` is nonempty, open
in `I` and closed in `I`, then `S = I`.

*Proof.* Suppose `S != I`. Pick `a in S` and `b in I \ S`; after exchanging the names assume
`a < b`. Then `T = S cap [a,b]` is nonempty (`a in T`) and bounded above by `b`, so
`c = sup T` exists by B3. Since `a <= c <= b` and `I` is an interval, `c in I`.

For each `n >= 1`, the number `c - 1/n` is not an upper bound of `T`, so there is
`s_n in T` with `c - 1/n < s_n <= c`; hence `s_n -> c`. Each `s_n` lies in `S`, and `S` is
closed in `I`, so `c in S`. Since `S` is open in `I`, there is `delta > 0` with
`(c-delta,c+delta) cap I subset S`. Choose
`c' = c + min(delta/2, (b-c)/2)`. Then `c < c' < b`, and `c' in (c-delta,c+delta) cap I`
because `c' in (c,b] subset I`. Hence `c' in S cap [a,b] = T`, contradicting `c = sup T`.
Therefore `S = I`.   QED

### A.5 The theorem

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

## B. The analysis base (not read, stated)

The proof uses three textbook facts. They are the analysis base, not joins made by reading a source
of this tree.

* **B1 (holomorphic implies smooth).** A holomorphic map on an open set of `C^N` is real `C^1`,
  with continuous real derivative `DZ` (indeed it is locally a convergent power series, by Cauchy's
  integral formula). This is what makes the local Lipschitz bound available.
* **B2 (fundamental theorem of calculus, mean value inequality, integral norms).** For a `C^1`
  curve `gamma: [0,1] -> C^N`, `gamma(1) - gamma(0) = int_0^1 gamma'(s) ds`; for continuous `F`,
  `d/dt int_alpha^t F(s) ds = F(t)`; and `|int_a^b f| <= int_a^b |f|`. The first two give the mean
  value inequality `|Z(y)-Z(x)| <= sup ||DZ|| |y-x|` used in A.1.
* **B3 (complete ordered field).** `R` is a complete ordered field: every nonempty subset bounded
  above has a supremum, and the mean value theorem holds for differentiable functions on an
  interval. A.2 uses the monotonicity consequence of the mean value theorem; A.4 uses the
  supremum.

B3 also contains the statement that an interval is connected; A.4 proves the clopen form used here
from the supremum property, so connectedness is not an extra read join. Nothing in B1-B3 is a
claim about the three-body problem.

## C. The consumer's instance

Take the setting of [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md).

1. **The field and the domain.** `D` is the domain of the holomorphic inner Kepler field
   `X_{H_inner} = (p/mu, -mu q/|q|^3)` on the fixed complex tube; `q != 0` there, so the field is
   holomorphic (section 2 of the consumer). The generator `X_I = (1/omega) X_{H_inner}` is also
   holomorphic because `1/omega` is (sections 2 and 6). This is the `Z` of H-ODE-U.
2. **The group law (Lemma 6.1).** Fix `z in T` and real `s, tau` with `s`, `tau` and `s+tau` in
   the two-period range. Define `u(tau) = Phi_{s+tau}(z)` and `w(tau) = Phi_tau(Phi_s(z))`. Both
   are `C^1` flow branches in `D` on their common interval of `tau`; `u` is the flow from `z` at
   time `s+tau`, and `w` is the flow from the point `Phi_s(z)` at time `tau`, so both solve the same
   equation `x' = Z(x)`. They agree at `tau = 0`:
   `u(0) = Phi_s(z) = w(0)`. H-ODE-U gives `u = w`, that is
   `Phi_{s+tau}(z) = Phi_tau(Phi_s(z))`. With `g_s = Phi_{s/omega}` and constant `omega`, this is
   `g_s o g_t = g_{s+t}` for real `s, t`. This is exactly the "group law" half of the consumer's
   parenthetical.
3. **The gluing (Lemma 4.1).** On an overlap of two local flow polydiscs, the two branches agree at
   every real point `(z, tau)` of the overlap by H-ODE-U (for real `z` and real `tau` both branches
   solve the same ODE with the same value). Their difference is holomorphic in `(z,tau)`, and the
   real slice is a real form, so the consumer's `T-Identity'` extends the agreement to the overlap.
   This is the "glue the flow pieces" half. The identity theorem is a separate section-10 input of
   the consumer, already supplied by the companion
   [h6-shared-join-real-slice-identity](h6-shared-join-real-slice-identity.md); the ODE part is
   H-ODE-U. (The Picard contraction of the consumer's Lemma 3.1 gives the same local agreement
   directly; either way, the fact the consumer names as T-uniqueness is the statement proved here.)
4. **What is not assumed.** No smallness of the field, no explicit `M`, and no `p,d`-dependence
   enters H-ODE-U. The consumer's constants stay `p,d`-free because `M` is built from the fixed
   compact ball and the fixed field, exactly as its Lemma 4.1 already does.

The statement is generic, so it would serve any other leaf that quotes the same T-uniqueness. The
task lists one consumer, and only that instance is checked here.

## D. Sharpness: the hypotheses that cannot be dropped

1. **Connectedness of `I` is necessary.** Take `N = 1`, `D = C`, `Z = 0` (holomorphic),
   `I = (-2,-1) union (1,2)` (not connected), `t_0 = 3/2`, `z_1(t) = 0`, and
   `z_2(t) = 0` on `(1,2)`, `z_2(t) = 1` on `(-2,-1)`. Both are `C^1` on `I` and solve `z' = 0`;
   they agree at `t_0` and differ at `-3/2`. So the word "connected" in the claim is not decoration.
2. **Continuity of the field alone is not enough; the holomorphic (locally Lipschitz) hypothesis is
   used.** The scalar real field `f(x) = 2 sqrt(|x|)` is continuous but not Lipschitz at `0`. The
   two `C^1` functions `x_1 == 0` and `x_2(t) = 0` for `t <= 0`, `x_2(t) = t^2` for `t >= 0`, both
   solve `x' = f(x)`, agree at `0`, and differ for every `t > 0`. The field is not holomorphic at
   `0`, so there is no conflict with H-ODE-U. Holomorphy enters only through B1, which gives the
   local Lipschitz bound of A.1.
3. **One time is the weakest nonvacuous hypothesis and is enough.** Agreement on an open set, on a
   sequence approaching `t_0`, or on one side would each give a point of agreement to which A.3
   applies. No separate "propagation" hypothesis is hidden.

## E. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo B1-B3:** H-ODE-U, including the local Lipschitz lemma, the
  integral Grönwall lemma, one-sided time reversal, endpoint cases, and the connectedness
  propagation. The sharpness examples show that neither connectedness nor a Lipschitz field can be
  removed.
* **No `sorry`:** the companion program has none, and `--sorries` lists none.
* **No join made by reading:** no note, leaf or paper is a premise. B1-B3 are general analysis,
  stated.
* **No open reduction:** the proof is not reduced to another open obligation.
* **The exact blocker to `strict_closed`:** B1-B3 are analytic and are not checked by chemlean.
  Chemlean's prover works with exact arithmetic and `lasts`-style rates; it has no rule for a
  continuous interval of real times, a derivative, an integral, a limit, or the supremum property,
  and its `gronwall` rule is deliberately a strict-inequality bound for polygonal motions, not an
  equality-at-zero uniqueness rule (chemlean `docs/specs/growth.md`, ADR 0030, read). This is the
  same "bar from an unshown analysis base" that [H-CLOSURE](H-CLOSURE.md) applies to the k7 clock
  family and that the consumer already records for its own section-10 inputs. No new chemlean rule
  is *essential* for this task: the route chosen is the standard uniqueness proof, and it closes the
  read join. For completeness, a kernel-checked version would require a genuinely new chemlean rule
  (a continuous ODE uniqueness / comparison principle) with its part in `certificates.py`, its
  tests, and an ADR; that would be a separate chemlean pull request, and it is not proposed or
  needed here. This file does not edit chemlean.
* **Status:** `proved`, `strict_closed = false`, residual B1-B3 and the absent independent
  second-agent check in this pass.

## F. Checks

The companion program [h6-shared-join-7-h-ode-uniqueness.chem.py]
(h6-shared-join-7-h-ode-uniqueness.chem.py) checks only finite exact scalar algebra: the
factorisation `b^2 - a^2 = (b-a)(a+b)` and the squared-norm Lipschitz bound on a disc, the two
sharpness counterexamples at exact rational points, a linear-field instance, and the rational
arithmetic of the circle-action times. It proves no ODE statement; the hand proof above is the
proof.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-7-h-ode-uniqueness.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-7-h-ode-uniqueness.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-7-h-ode-uniqueness.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-7-h-ode-uniqueness.chem.py

Results are recorded at the bottom of this file after the runs.

## G. Run results

(Filled after the final runs; see below.)
