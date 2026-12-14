# h6-shared-join-6-h-real-slice-identity: the real-slice identity theorem, proved once

Shared join **real-slice identity** (an analytic rule, not a chemlean rule). It closes, once,
the real-open identity step that the consumer read as a standard-analysis fact.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step
is shown below. There is no `sorry`, no join made only by reading, and no open reduction. The
base facts are the standard power-series development of a holomorphic function of several
variables and the continuity of its derivatives (B1-B2 below). Chemlean cannot check those, so
by [H-CLOSURE](H-CLOSURE.md) the
leaf is barred from strict closure exactly as the consumer
[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md) is barred for its own
T-Identity'. The join itself is no longer a read join: it is a theorem with a written proof.

## The shared statement

Let `N >= 1`. Let `Omega` be a nonempty connected open subset of `C^N`. Let `V` be a **real
form** of `C^N`: a real linear subspace with `dim_R V = N` and `V cap iV = {0}`. Let `Sigma`
be a nonempty subset of `Omega cap V` that is **relatively open in `V`**: for each
`z_0 in Sigma` there is `r > 0` with
`z_0 + {v in V : |v| < r} subset Sigma`.

**RSI.** If `f : Omega -> C` is holomorphic and `f = 0` on `Sigma`, then `f = 0` on `Omega`.

**What "full real dimension" means here.** The task and the consumer say "a nonempty
relatively open piece of full dimension". Read precisely, this means `Sigma` is relatively
open in a real `N`-plane `V` that is a real form of `C^N`. The plane has the full real
dimension `N` of a real slice of `C^N`; the condition `V cap iV = {0}` is what makes it a
slice rather than a complex subspace. The weaker reading "`Sigma` is any real `N`-dimensional
relatively open subset" is false (section D), so it cannot be the shared statement: the
consumer's zero set lies in `V = R^{2n}`, a real form. Nothing is weakened; the real-form
hypothesis is part of the statement the consumer uses, and it is necessary.

**The usual open-set form.** If `Sigma` is open in `C^N` and nonempty, pick `w in Sigma` and
`r > 0` with the complex ball `B(w,r) subset Sigma`. Its intersection with the affine real
plane `w + V` is the relatively open neighbourhood `(w + V) cap B(w,r)` of `w`, and `f` vanishes
there. Translating `w` to `0` (replace `f(z)` by `f(w+z)` and `Omega` by `Omega - w`) puts this
in the form RSI with the real form `V` and the point `0 in V`; hence RSI contains the standard
several-variable statement "a holomorphic function vanishing on a nonempty open set is zero". The
real-slice form is the one needed here, because the consumer's zero set has real dimension `N`,
not `2N`.

## Consumers

The task lists one.

* **h4-k3-twist-fixed-tube-majorant** (h4-k3-twist-fixed-tube-majorant.md), section 10
  T-Identity', used in Remark 4.2 and Lemma 6.1 (sections 4 to 6). Its instance is checked
  in section C: `Omega` is a connected component of the fixed complex tube, `V = R^{2n}`,
  and `Sigma` is the real elliptic set. That is exactly RSI.

I also read the same real-open statement, in the same form (an open piece of a real form),
in the following files. They are not task consumers; they are additional users of the one
theorem, and the statement below covers each.

* [h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md), section 7: `g_{2 pi} = id`
  on the real elliptic set, "an open full-dimensional piece of `U`", extended by the
  identity theorem; the naive limit-point form is explicitly rejected.
* [r3-k1-data-reality-of-generators](r3-k1-data-reality-of-generators.md), T2 and Lemma 1
  item 6: every component of the tube contains a real open ball of `R^N`, and `F* - F = 0`
  on it gives `F* = F` by the identity theorem.
* [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md), section 4 item 2 and section 7:
  the identity theorem on a ball, with vanishing on the real open set `V`.
* [h4-k1-data-cart-normal-form](h4-k1-data-cart-normal-form.md), section 2: a holomorphic
  function vanishing on a real open ball has all derivatives zero there; connectedness gives
  the identity theorem.
* [h4-k1-data-cart-bidirectional-d4](h4-k1-data-cart-bidirectional-d4.md), section 5:
  `g_{2 pi}(z) - z` vanishes on the whole real open ball; all Taylor coefficients at `z_0`
  vanish; it vanishes on the complex ball.
* [c4-t3-s2-l3-codimension-two-strata](c4-t3-s2-l3-codimension-two-strata.md), K6: `R^2` is
  a uniqueness set in `C^2` (a holomorphic function on a connected open set that vanishes on
  an open part of `R^2` is zero).

I read the relevant section of each, not the whole file. No statement from any of them is a
premise.

## Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): **read in full**,
  including section 10 (where T-Identity' is stated and sketched), Remark 4.2, and sections
  1 and 4 to 6 (where it is used). This file proves exactly the statement used there.
* The six files listed under "Consumers": the named sections/lines **read**, as a check that
  the shared statement has the same form (an open piece of a real form `R^{2n}` or `R^2`).
* No paper or textbook is quoted. The only base is the standard analysis of section B,
  recalled and stated, **not looked up**.

## Joins made by reading (none)

No assertion of another leaf or note is a premise. RSI is proved below from its statement.
The single input is the standard power-series development B1, a textbook fact about
holomorphic functions, stated precisely. It is the same analysis base the consumer's section
10 already carries; this file adds no problem-specific read join.

## A. The proof

### A.1 Reduce to `V = R^N` and to a point `z_0 in Sigma`

Choose a real basis `v_1,...,v_N` of `V`. It is also a complex basis of `C^N`: if
`sum_j c_j v_j = 0` with `c_j = a_j + i b_j`, then `sum_j a_j v_j = -i sum_j b_j v_j` lies in
`V cap iV = {0}`, so `sum_j a_j v_j = 0` and `sum_j b_j v_j = 0`, hence all `a_j, b_j` are
`0` by real linear independence.

Let `A : C^N -> C^N` be the `C`-linear isomorphism with `A(v_j) = e_j`. Then `A(V) = R^N`;
`A(Omega)` is connected and open; `A(Sigma)` is nonempty and relatively open in `R^N`; and
`g = f o A^{-1}` is holomorphic on `A(Omega)` and vanishes on `A(Sigma)`. It is enough to
prove `g = 0`. So assume from now on `V = R^N` and fix a point `z_0 in Sigma` (necessarily
`z_0 in R^N`).

Set `U = {x in R^N : z_0 + x in Sigma}`. Since `Sigma` is relatively open in `R^N` and
`z_0 in Sigma`, `U` is an open subset of `R^N` **containing `0`**.

### A.2 The power-series development

By B1 there is `rho > 0` such that for `h in C^N` with `|h_j| < rho`,

    f(z_0 + h) = sum_{alpha in N^N} a_alpha h^alpha,        a_alpha = (1/alpha!) d^alpha f(z_0),

the series converging absolutely and uniformly. For real `x in R^N` with `|x_j| < rho`,
`h = x` gives

    F(x) := f(z_0 + x) = sum_{alpha in N^N} a_alpha x^alpha.        (A.1)

This is an absolutely convergent power series in `N` real variables. Moreover `F(x) = 0` for
every `x in U`, because `z_0 + x in Sigma`. Let `U' = U cap {x : |x_j| < rho}`; it is open in
`R^N`, contains `0`, and `F = 0` on `U'`.

### A.3 Rigidity of a real power series (Lemma)

**Lemma A.3.** Let `P(x) = sum_alpha b_alpha x^alpha` converge absolutely on a polydisc
`{|x_j| < rho}` about `0` in `R^N`. If `P = 0` on an open set `U'` containing `0`, then
`b_alpha = 0` for every `alpha`.

*Proof.* Suppose not. Let `m = min{|alpha| : b_alpha != 0}`, a nonnegative integer, and write

    P(x) = P_m(x) + R(x),     P_m(x) = sum_{|alpha| = m} b_alpha x^alpha,     R(x) = sum_{|alpha| > m} b_alpha x^alpha.

`P_m` is a nonzero homogeneous polynomial of degree `m`.

*Tail bound.* Absolute convergence at the point `(rho/2,...,rho/2)` gives a constant `C` with
`|b_alpha| (rho/2)^{|alpha|} <= C` for every `alpha`. Let `q = max_j |x_j|`. For `q <= rho/4`
and `|alpha| > m`,

    |b_alpha x^alpha| <= C (2/rho)^{|alpha|} q^{|alpha|} = C (2 q / rho)^{|alpha|}.

Put `r = 2 q / rho <= 1/2` and `N_k = #{alpha : |alpha| = k} = binom(k+N-1,N-1)`. Then

    |R(x)| <= C sum_{k > m} N_k r^k
           = C r^{m+1} sum_{j >= 0} N_{m+1+j} r^j
           <= C' q^{m+1} <= C' |x|^{m+1},

where `C' = C (2/rho)^{m+1} sum_j N_{m+1+j} 2^{-j} < infinity` (the count `N_{m+1+j}` is a
polynomial in `j`).

*Consequence.* Choose `delta in (0, rho/4)` with `{x : |x| < delta} subset U'`. Fix a unit
vector `v in S^{N-1}`. For `0 < t < delta`, `t v in U'`, so `P(t v) = 0`. Homogeneity of
`P_m` gives

    |P_m(v)| = |P_m(t v)| / t^m = |R(t v)| / t^m <= C' t.

Letting `t -> 0` gives `P_m(v) = 0` for every `v in S^{N-1}`. Every `x != 0` is `x = |x| v`
with `v in S^{N-1}`, and `P_m` is homogeneous of degree `m`, so `P_m(x) = |x|^m P_m(v) = 0`;
for `m >= 1` also `P_m(0) = 0`, and for `m = 0` the display already gives `P_0 = 0`. Hence
`P_m` vanishes on all of `R^N`.

By B3 a nonzero polynomial on `R^N` cannot vanish on all of `R^N`. Hence `P_m` is the zero
polynomial, contradicting the choice of `m`. Therefore all `b_alpha = 0`. ∎

### A.4 All Taylor coefficients of `f` at `z_0` vanish

Apply Lemma A.3 to (A.1), with `b_alpha = a_alpha`, `rho` the radius of A.2, and `U'` the
open set of A.2. The lemma gives `a_alpha = 0` for every `alpha`.

### A.5 `f` is identically zero on `Omega`

Define

    W = { z in Omega : d^alpha f(z) = 0 for every alpha in N^N }.

* `z_0 in W`, by A.4.
* `W` is open in `Omega`. If `z_1 in W`, the Taylor series of `f` at `z_1` is the zero series,
  and it converges on a complex polydisc about `z_1` (B1); so `f = 0` on that polydisc. All
  derivatives of `f` vanish on the polydisc, which is therefore contained in `W`.
* `W` is closed in `Omega`. If `z_n in W` and `z_n -> z in Omega`, then for each `alpha`,
  `d^alpha f(z_n) = 0`, and `d^alpha f` is continuous (B2), so `d^alpha f(z) = 0`. Hence
  `z in W`.
* `Omega` is connected, so the nonempty clopen subset `W` is all of `Omega`. Thus `f = 0` on
  `Omega`. ∎

This completes RSI.

## B. The standard analysis base (not read, stated)

The proof uses exactly three textbook facts. They are the analysis base, not joins made by
reading a source of this tree.

* **B1 (power-series development).** A holomorphic function `f` on an open set of `C^N` is,
  about each point `z_0`, the sum of a power series `sum_alpha a_alpha h^alpha` with
  `a_alpha = (1/alpha!) d^alpha f(z_0)`, converging absolutely and uniformly on some polydisc
  `{|h_j| < rho}`. This is the standard equivalence of holomorphic and analytic for several
  variables (Cauchy's integral formula in each variable, iterated).
* **B2 (smoothness).** A holomorphic function has continuous complex partial derivatives of
  every order; equivalently, the coefficients in B1 are continuous functions of the centre.
  This follows from B1.
* **B3 (polynomial rigidity, proved).** A nonzero polynomial on `R^N` does not vanish on all
  of `R^N`. Proof by induction on `N`. For `N = 1`, a nonzero polynomial has finitely many
  roots, so it is nonzero somewhere. For `N >= 2`, write `Q = sum_{k=0}^d Q_k(x') x_N^k`
  with `x' = (x_1,...,x_{N-1})`; if `Q` is nonzero, choose the largest `d` with `Q_d != 0`.
  By induction there is `x'` with `Q_d(x') != 0`; then `t |-> Q(x',t)` is a nonzero
  one-variable polynomial, which is nonzero for some `t`. ∎

B1 is the only genuinely analytic input. Lemma A.3 is the coefficient-rigidity step; A.5 is
the connectedness step. Nothing here is a claim about the three-body problem.

## C. The consumer's instance, checked

Take the consumer's setting of [h4-k3-twist-fixed-tube-majorant]
(h4-k3-twist-fixed-tube-majorant.md).

1. **The domain.** `U` from its Lemma 4.1 is open in `C^{2n}`, with `n = 2` or `3`, and
   contains `K`. Let `Omega` be one connected component of `U`. The consumer says the
   several-component case is handled componentwise with uniform constants.
2. **The real form.** `V = R^{2n} = {(q,p) : q, p in R^n}`. As a real subspace of `C^{2n}`,
   `dim_R V = 2n = N` and `V cap iV = {0}`. It is a real form.
3. **The zero set.** `Sigma = {z in Omega cap V : E(z) < 0, L(z) != 0}`, where `E = H_inner`
   and `L^2 = |q x p|^2`. On `V`, `E` and `L^2` are real-analytic (the formulas of the
   consumer's section 1 with real `q,p`), hence continuous, so `Sigma` is open in
   `Omega cap V`, hence relatively open in `V`. It is nonempty: every `z in K cap Omega` has
   `E(z) in [E_-,E_+] subset (-inf,0)` and `L(z) >= l_0 > 0`, so `z in Sigma`. (The
   component `Omega` contains a point of `K`: `U = K + B(0,rho_0)` is a union of balls centred
   at points of `K`.)
4. **The holomorphic function.** For each coordinate `j`, `f_j(z) = (g_{2 pi}(z))_j - z_j`.
   The consumer's Lemma 4.1 gives `g_{2 pi} = Phi_{2 pi/omega}` holomorphic on `U`, with
   `|2 pi/omega| <= 2 pi/omega_min < T_* = 4 pi/omega_min + 1`; so `f_j` is holomorphic on
   `Omega`.
5. **The vanishing.** On every **real elliptic state** `z in Sigma`, `omega(z)` is the mean
   motion and one Kepler period is `2 pi/omega(z)`. The consumer's `g_s = Phi_{s/omega}`, so
   `g_{2 pi}(z) = Phi_{2 pi/omega(z)}(z) = z`: the state returns after one period. Hence
   `f_j(z) = 0` for every `z in Sigma`.
6. **Conclusion.** RSI gives `f_j = 0` on `Omega` for every `j`. Now `U = K + B(0, rho_0)` is
   a union of balls centred at points of `K`, so every connected component of `U` contains a
   point of `K`; all of `K` lies in `Sigma` (item 3). Hence `g_{2 pi} = id` on every component
   of `U`, hence on `U`. Since `T = T_r subset U`, this gives `g_{2 pi} = id` on `T`. That is
   exactly the input used in the consumer's section 5 and Lemma 6.1.

The consumer's own Remark 4.2 says precisely this and cites T-Identity'; the present file is
the proof that was missing there.

## D. Sharpness: the two forms that must not replace RSI

Both counterexamples are the same function `f(z_1,z_2) = z_2` on `C^2`. The companion program
checks the exact values.

1. **"Vanishes on a set with a limit point" is false in several variables.** `f` vanishes on
   the complex line `{z_2 = 0}`, an infinite set with `(0,0)` as a limit point, but
   `f(0,1) = 1 != 0`. In one variable the limit-point form is true; in `C^N` with `N >= 2` it
   is not. RSI is not this form.
2. **"Vanishes on a real `N`-dimensional subset" is false.** The line `{z_2 = 0}` has real
   dimension `2 = N`, and `f` vanishes on all of it, but `f` is not zero. The line is complex,
   not totally real: it contains the complex direction `i(1,0) = (i,0)`, and its tangent space
   is closed under multiplication by `i`. The real-form hypothesis `V cap iV = {0}` is
   exactly what excludes this. A totally real real `N`-dimensional submanifold would suffice,
   but "real dimension `N`" alone does not.

So the statement proved is the shared real-slice statement, with the real-form hypothesis
made explicit; it is not a weaker or stronger claim.

## E. Checks

The companion program [h6-shared-join-6-h-real-slice-identity.chem.py]
(h6-shared-join-6-h-real-slice-identity.chem.py) checks only finite exact scalar and linear
algebra: the two counterexamples of section D; that the complex line is not totally real and
has complex determinant `0`; that a non-axis real form in `C^2` has real-linearly independent
generators with complex determinant `-2i != 0`; the homogeneity `P_m(t v) = t^m P_m(v)` in
degree two; a nonzero homogeneous quadratic vanishing on three non-collinear directions; a
nonzero homogeneous cubic vanishing on four directions; and the linear and quadratic
real-coefficient rigidity instances. It does not check A.3's limit, A.5's connectedness, or
B1; those are the hand proof.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-6-h-real-slice-identity.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-6-h-real-slice-identity.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-6-h-real-slice-identity.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-6-h-real-slice-identity.chem.py

Results (this pass):

    three_bodies/leaves/h6-shared-join-6-h-real-slice-identity.chem.py: ok (8 theorems; resting 5 on assumptions)
    three_bodies/leaves/h6-shared-join-6-h-real-slice-identity.chem.py: ok (8 theorems; resting 5 on assumptions)   [--sorries]
    All checks passed!                       [ruff check]
    1 file already formatted                 [ruff format --check]

`--sorries` lists no `sorry`. The 5 theorems "resting on assumptions" are the ones with
`given` hypotheses: the two real-form independence givens, the two coefficient-rigidity
givens, and the three-direction quadratic. Those `given` are the hypotheses of the algebraic
shadow, not unproven steps. No float is used.

## F. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo B1-B2:** RSI, with B3 proved inline. No case is dropped:
  the reduction A.1 uses the real-form hypothesis to make `V` a complex basis, A.3 handles
  every multi-index including `m = 0`, and A.5 handles every point of every connected
  component.
* **No `sorry`:** `--sorries` lists none.
* **No join made by reading:** no leaf or note is a premise. B1-B2 are standard analysis,
  stated.
* **No open reduction:** the proof is not reduced to another open obligation.
* **The exact blocker to `strict_closed`:** B1, the power-series development, is analytic and
  is not checked by chemlean. This is the same "bar from an unshown analysis base" that
  [H-CLOSURE](H-CLOSURE.md) applies to the k7 clock family and that the consumer already
  records for its T-Identity'. No chemlean rule can remove it: chemlean's prover works with
  exact real arithmetic and cannot quantify over holomorphic functions, convergent power
  series, a limit `t -> 0`, or connectedness. Therefore this file does not propose a
  chemlean PR, `certificates.py` entry, test, or ADR. The right status is `proved` with
  `strict_closed = false`, and the residual is B1.
