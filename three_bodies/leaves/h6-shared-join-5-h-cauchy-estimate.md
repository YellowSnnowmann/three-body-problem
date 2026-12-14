# h6-shared-join-5-h-cauchy-estimate: the polydisc Cauchy estimate, proved once

Shared join **polydisc Cauchy estimate** (an analytic rule, not a chemlean rule). It closes, once,
the derivative estimate that consumers were reading as standard analysis (T-Cauchy of the one
listed consumer). The slug is `h6-shared-join-5-h-cauchy-estimate`.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no join made only by reading, no open reduction, and no missing
case. The single input is the one-variable Cauchy integral formula, a textbook theorem of complex
analysis (C1 below). Chemlean cannot check it. By [H-CLOSURE](H-CLOSURE.md) an unshown analysis
base bars strict closure, exactly as H-CLOSURE says of the k7 clock family ("a complete hand proof
barred from closure only by the analysis base"). The join itself is no longer a read join: it is a
theorem with a written proof.

## The shared statement

Let `N >= 1`. Let `z_0 in C^N` and `s_1,...,s_N > 0`. Write

    P = P(z_0; s_1,...,s_N) = { z in C^N : |z_j - z_0j| < s_j for j = 1,...,N }

for the open polydisc, and let `f : P -> C` be holomorphic. Suppose

    M := sup_{z in P} |f(z)| < infinity.

**H-CAUCHY.** For each `i = 1,...,N`,

    |d_i f(z_0)| <= M / s_i.

Here `d_i = d/dz_i` is the complex partial derivative. The estimate is scalar; a vector-valued or
matrix-valued map is handled componentwise, and a `C^k` bound is the maximum over components of
the multi-index bounds below.

**H-CAUCHY', the multi-index form (proved with it).** For every multi-index
`alpha = (alpha_1,...,alpha_N) in N^N`,

    |d^alpha f(z_0)| <= alpha! M / s^alpha,     alpha! = prod_j alpha_j!,   s^alpha = prod_j s_j^{alpha_j}.

The first-order case `alpha = e_i` (`alpha_i = 1`, all other entries `0`) is H-CAUCHY exactly,
since `e_i! = 1` and `s^{e_i} = s_i`. H-CAUCHY' is not a weakening and not a different claim; it
is the same integral estimate before the multi-index is specialised.

**Meaning of `sup_P`.** The supremum is over the *open* polydisc. The proof never assumes it is
attained; it uses that the smaller torus `{|z_j - z_0j| = r_j}` with `r_j < s_j` lies inside `P`,
where `|f| <= M`.

**The hypothesis `M < infinity` is not redundant.** On the unit disc `P(0;1)` the function
`f(z) = 1/(1-z)` is holomorphic and `f'(0) = 1`, but `sup_P|f| = infinity`, so no finite `M`
exists and the estimate has no content. The theorem is stated only when `M` is finite.

## Consumers

Only one consumer is listed in the task.

* **h4-k3-twist-fixed-tube-majorant** (`h4-k3-twist-fixed-tube-majorant.md`), its section 10
  **T-Cauchy** bullet: "Cauchy's integral formula on a polydisc and its estimate
  `|d_i f(z_0)| <= sup_P |f| / s_i`. (Derivative bounds on `Phi_tau`, on `DX_chi`, on
  `d{G,chi}`; Corollary 8.2.)" The uses are:

  1. **`DZ` in Lemma 3.1** (section 3): `sup|DZ| <= M/(rho/2) = 2M/rho` on `B(z_0,rho/4)`,
     with `M = sup_{B(z_0,rho)} |Z|`.
  2. **`D^k_z Phi_tau` in Lemma 4.1** (section 4): `|D^k_z Phi_tau(z)| <= C_k` for `k <= r`, with
     `C_k` finite and fixed.
  3. **`DX_chi` in Lemma 8.1** (section 8): `sup|DX_chi| <= ||chi||/delta` on `T_delta`.
  4. **`d{G,chi}` at the displaced point in Lemma 8.1**: `|d{G,chi}(Phi^chi_s z)| <=
     (2/delta) sup_T |{G,chi}|`.
  5. **Corollary 8.2** (sections 8 and 10): the `C^r` version, "Cauchy-extended derivatives on the
     nested tubes".

  Section C below checks each instance. The consumer's own section 10 already lists T-Cauchy as a
  textbook fact and uses it; this file is its proof.

## Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): the head and the sources
  paragraph, and **sections 2 to 4, 8, 10, 11 and 12** in full. These contain the exact T-Cauchy
  bullet (section 10), every use of it (sections 3, 4, 8, 10), the status (section 11) and the
  checks (section 12). I did not read sections 1, 5, 6, 7; they do not state or use T-Cauchy.
* [H-CLOSURE](H-CLOSURE.md): the strict-closure rule (top of the file) and the analysis-base bar
  (sections 2 and 7). Used only to set the status convention, not as a mathematical premise.
* No note of this tree is read or used. No external paper or textbook is quoted or looked up. The
  only input is the standard one-variable complex analysis stated in section B.

## Joins made by reading (none)

No assertion of another leaf or note is a premise. H-CAUCHY and H-CAUCHY' are proved below from
their statement. The single input is C1, the one-variable Cauchy integral formula, stated
precisely and used, not read from a source of this tree. This is the same analysis base the
consumer's T-Cauchy bullet already points to; this file does not add a problem-specific read join.

## A. The proof

### A.1 The polydisc Cauchy integral formula

Fix `r_j` with `0 < r_j < s_j` for every `j`, and let

    T = T(r) = { zeta in C^N : |zeta_j - z_0j| = r_j, j = 1,...,N }

be the distinguished boundary, a product of `N` circles. Because `r_j < s_j`, `T` is a compact
subset of the open polydisc `P`. In particular `f` is continuous on `T` and `|f| <= M` there.

**Lemma A.1.** For every `z` with `|z_j - z_0j| < r_j`,

    f(z) = (1/(2 pi i)^N) int_T f(zeta) / prod_{j=1}^N (zeta_j - z_j)  dzeta_1 ... dzeta_N.    (A.1)

*Proof.* Induction on `N`.

*Base `N = 1`.* This is the one-variable Cauchy integral formula C1 applied on the disc
`{|zeta_1 - z_01| < s_1}`, with `|z_1 - z_01| < r_1 < s_1`.

*Step.* Assume the formula for `N-1`. Fix `z' = (z_2,...,z_N)` with `|z_j - z_0j| < r_j`. Define
`g(zeta_1) = f(zeta_1, z')` for `|zeta_1 - z_01| < s_1`. The function `g` is holomorphic on that
disc, because `f` is holomorphic and a restriction to a complex line is holomorphic. It is
continuous on the closed disc `|zeta_1 - z_01| <= r_1`, which lies inside the open disc. By C1 on
that disc,

    f(z_1, z') = g(z_1) = (1/(2 pi i)) int_{|zeta_1 - z_01| = r_1} f(zeta_1, z') / (zeta_1 - z_1) dzeta_1.

For each fixed `zeta_1` on the circle, the function `h(z') = f(zeta_1, z')` is holomorphic on the
polydisc `{|z_j - z_0j| < s_j : j >= 2}`, because `(zeta_1, z')` lies in `P` when
`|zeta_1 - z_01| = r_1 < s_1` and `|z_j - z_0j| < s_j`. The induction hypothesis (with the same
radii `r_2,...,r_N`) gives

    f(zeta_1, z') = (1/(2 pi i)^{N-1}) int_{T'} f(zeta_1, zeta_2,...,zeta_N)
                    / prod_{j=2}^N (zeta_j - z_j)  dzeta_2 ... dzeta_N,

where `T'` is the product of the circles `|zeta_j - z_0j| = r_j`, `j >= 2`. Substitute this into
the outer integral. The integrand on the product of circles is continuous, since `f` is continuous
on `P` and every denominator is bounded away from zero. Fubini (C2) therefore lets the `N-1`
integrals be taken outside the `zeta_1` integral, which gives (A.1). ∎

### A.2 Differentiation under the integral

**Lemma A.2.** The function defined by the right side of (A.1) is holomorphic in `z` on the
polydisc of radii `r`, and its derivatives are obtained by differentiating the kernel. For every
multi-index `alpha`,

    d^alpha f(z) = (alpha!/(2 pi i)^N) int_T f(zeta) / prod_j (zeta_j - z_j)^{alpha_j+1} dzeta.   (A.2)

*Proof.* It is enough to show one partial derivative; the general case is the same step repeated
`|alpha|` times. Fix a smaller polydisc `|z_j - z_0j| <= rho_j < r_j`. On `T`, `|zeta_j - z_j| >=
r_j - rho_j > 0`, and `|f| <= M`. For `h in C` with `|h|` small enough that `|z_i - z_0i| + |h| <
r_i`, the difference quotient in `z_i` is

    [1/h] [ f(zeta)/((zeta_i - z_i - h) prod_{j != i}(zeta_j - z_j))
            - f(zeta)/((zeta_i - z_i) prod_{j != i}(zeta_j - z_j)) ]
      = f(zeta) / ((zeta_i - z_i - h)(zeta_i - z_i) prod_{j != i}(zeta_j - z_j)).

As `h -> 0` this converges to `f(zeta)/((zeta_i - z_i)^2 prod_{j != i}(zeta_j - z_j))` uniformly
on the compact `T`: the numerator is bounded by `M`, both `|zeta_i - z_i - h|` and
`|zeta_i - z_i|` are bounded below by a positive constant, and the remaining factors are fixed.
The difference quotients therefore converge uniformly, so the limit passes through the integral
(C3), and the derivative equals the differentiated integral. The differentiated integral is
continuous in `z` by the same uniform bound, so it is the partial derivative `d_i f`. Repeating
gives (A.2) for every `alpha`. ∎

### A.3 The estimate

Set `z = z_0` in (A.2). On `T`, `|zeta_j - z_0j| = r_j`, so the denominator has modulus
`prod_j r_j^{alpha_j+1}`. Also `|f(zeta)| <= M`. The length measure of `T` is `prod_j (2 pi r_j) =
(2 pi)^N prod_j r_j`. Hence

    |d^alpha f(z_0)|
      <= (alpha!/(2 pi)^N) · M / prod_j r_j^{alpha_j+1} · (2 pi)^N prod_j r_j
      = alpha! M / prod_j r_j^{alpha_j}.                                                      (A.3)

This holds for **every** choice of radii `0 < r_j < s_j`.

### A.4 Passing the radii to `s_j`

Fix the radii in the coordinates where `alpha_j = 0`; the right side of (A.3) does not depend on
them because `r_j^0 = 1`. For a coordinate with `alpha_j > 0`, the right side is `alpha! M` times
`r_j^{-alpha_j}` and the other fixed factors, which is nonincreasing in `r_j` when `M >= 0`. So the
smallest right side over `0 < r_j < s_j` is the limit at `r_j = s_j`:

    inf_{0 < r_j < s_j} alpha! M / prod_j r_j^{alpha_j} = alpha! M / prod_j s_j^{alpha_j}.

Choose a sequence `r_j^{(n)}` increasing to `s_j` in each coordinate with `alpha_j > 0`, with the
other coordinates fixed. For every `n`, (A.3) gives `|d^alpha f(z_0)| <= alpha! M /
prod_j (r_j^{(n)})^{alpha_j}`. The left side is fixed. Letting `n -> infinity` gives

    |d^alpha f(z_0)| <= alpha! M / s^alpha.                                                    (A.4)

This is H-CAUCHY'. The case `alpha = e_i` gives H-CAUCHY: `|d_i f(z_0)| <= M/s_i`. ∎

### A.5 The `C^k` form used by the consumer

Put `s_min = min_j s_j`. For `|alpha| = k`, `s^alpha = prod_j s_j^{alpha_j} >= s_min^k`, and
`alpha! <= k!`. Therefore

    max_{|alpha| = k} |d^alpha f(z_0)| <= k! M / s_min^k.                                      (A.5)

For a polydisc with equal radii `s_j = R`, this is `k! M / R^k`. This is the form in which the
consumer's Lemma 4.1 reads a `C^k` bound, and the form its Corollary 8.2 uses on nested tubes. The
constant `k!` is fixed for fixed `k` and `N`; the consumer's `C_k` may be any larger fixed number.

### A.6 Sharpness

On the polydisc `P(0; s_1,...,s_N)` take `f(z) = z_i`. Then `sup_P |f| = s_i` (not attained in the
open polydisc, but the torus value at radius `s_i` is the supremum), and `d_i f = 1`. So
`|d_i f(0)| = 1 = M/s_i`: the constant `1` in H-CAUCHY cannot be improved.

For the multi-index form take `f(z) = z_i^k` on `P(0; s_1,...,s_N)`. Then `M = s_i^k` and
`d_i^k f(0) = k!`, so `|d_i^k f(0)| = k! = k! M / s_i^k`: the factorial `k!` in H-CAUCHY' is sharp
and cannot be dropped. The companion program checks both equalities with exact numbers.

## B. The standard analysis base (not read, stated)

The proof uses three textbook facts. They are the analysis base, not joins made by reading a
source of this tree.

* **C1 (one-variable Cauchy integral formula).** Let `g` be holomorphic on a disc
  `{|zeta - a| < R}` in `C` and continuous on a closed subdisc `{|zeta - a| <= r}` with `r < R`.
  Then for `|z - a| < r`,
  `g(z) = (1/(2 pi i)) int_{|zeta - a| = r} g(zeta)/(zeta - z) dzeta`. This is the standard
  one-variable theorem (Goursat's theorem plus the Cauchy integral formula).
* **C2 (Fubini on a product of circles).** A continuous function on a product of compact circles
  can be integrated in any order. Applied once in Lemma A.1.
* **C3 (differentiation under the integral).** If the difference quotients of an integral
  converge uniformly on the contour, the derivative of the integral is the integral of the limit.
  This is proved inline in Lemma A.2 for this kernel from uniform convergence; no theorem beyond
  uniform convergence of continuous functions is used.

C1 is the only genuinely analytic input. Lemmas A.1 and A.2 are the iterated formula and its
differentiation; A.3 and A.4 are the arithmetic and the limit. Nothing here is a claim about the
three-body problem.

## C. The consumer's instance, checked

Take the consumer's setting of [h4-k3-twist-fixed-tube-majorant]
(h4-k3-twist-fixed-tube-majorant.md). Throughout, "the scalar statement" is H-CAUCHY or
H-CAUCHY', applied componentwise; all norms are maxima over finitely many components and
multi-indices, and all constants are fixed.

1. **`DZ` in Lemma 3.1.** There, `Z : D -> C^N` is holomorphic, `B(z_0,rho) subset D`, and
   `M = sup_{B(z_0,rho)} |Z| < infinity`. Fix `z in B(z_0,rho/4)` and a coordinate `i`. The
   coordinate disc `{z + t e_i : |t| < rho/2}` stays in `B(z_0,rho)`, because
   `|z + t e_i - z_0| <= |z - z_0| + |t| < rho/4 + rho/2 = 3 rho/4 < rho`. On that disc each
   component `Z_l` is a holomorphic scalar function with supremum at most `M`. The one-variable
   case (`N = 1`, `alpha = 1`) of H-CAUCHY gives `|d_i Z_l(z)| <= M/(rho/2) = 2M/rho`. Taking the
   maximum over `l` gives the entrywise bound `sup|DZ| <= 2M/rho`; any equivalent fixed matrix
   norm changes this by a fixed factor `sqrt(N)`, which the consumer's fixed constants absorb.
   This is exactly the cited instance.
2. **`D^k_z Phi_tau` in Lemma 4.1.** `U` is relatively compact in `D`, and `Phi_tau(U)` stays in a
   fixed compact part of `D` for `|tau| <= T_*`. Shrink `U` if needed so that a closed
   `delta`-neighbourhood `U_delta = {w : dist(w,U) <= delta}` lies in `D`; it is compact, so
   `B_* := sup { |Phi_tau(w)| : w in U_delta, |tau| <= T_* } < infinity`. For `z in U` the
   polydisc `P(z; delta,...,delta)` lies in `U_delta`. Applying H-CAUCHY' to each component for
   every `|alpha| <= r` gives `|D^k_z Phi_tau(z)| <= C_k` with
   `C_k = max_{|alpha| <= k} alpha! B_* / delta^{|alpha|} < infinity`. This `C_k` depends only on
   `k`, `K`, the inner masses and the flow range, never on `p` or `d`, which is what Lemma 4.1
   claims.
3. **`DX_chi` in Lemma 8.1.** For `z in T_delta = {z in T : dist(z, T^c) > delta}`, a coordinate
   disc of radius `delta` at `z` stays in `T`, because `dist(z + t e_i, T^c) >= dist(z, T^c) -
   |t| > delta - delta = 0` for `|t| < delta`. On `T`, `|X_chi| <= ||chi||`. The scalar statement
   with radius `delta` gives `|d_i (X_chi)_l(z)| <= ||chi||/delta`, hence
   `sup|DX_chi| <= ||chi||/delta`, the consumer's line.
4. **`d{G,chi}` at the displaced point.** Lemma 8.1 enlarges the fixed `K` to `K >= 2`, so the
   displacement is `|Phi^chi_s z - z| <= delta/2` for `z in T_delta`, and `dist(Phi^chi_s z, T^c)
   > delta - delta/2 = delta/2`. A coordinate disc of radius `delta/2` at `Phi^chi_s z` lies in
   `T`, where `|{G,chi}| <= sup_T |{G,chi}|`. The scalar statement with radius `delta/2` gives
   `|d{G,chi}(Phi^chi_s z)| <= sup_T |{G,chi}| / (delta/2) = (2/delta) sup_T |{G,chi}|`, the
   consumer's line.
5. **Corollary 8.2, the `C^r` version.** Apply H-CAUCHY' to each component and each multi-index
   `|alpha| <= r` on the nested tubes `T_delta`. The `C^r` norm is a maximum of finitely many
   such bounds, so it is finite and has the same one-inverse-width form, with a constant `K_r`.
   This is the "Cauchy-extended derivatives on the nested tubes" of the corollary.

In every case the shared statement is the exact polydisc estimate the consumer cites. No instance
uses a different form or a stronger hypothesis. The open-polydisc supremum enters through A.1 to
A.3: each smaller torus lies in `P`, so `|f| <= M` there. It is never assumed to be attained, and
A.4 takes the radii to `s_j`.

## D. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo C1 to C3:** H-CAUCHY and H-CAUCHY', including the multi-index
  factorial, the `C^k` bound (A.5), and sharpness (A.6). No case is dropped: A.1 works for every
  `N >= 1`, A.3 handles every multi-index, and A.4 handles every choice of radii.
* **No `sorry`:** `--sorries` lists none.
* **No join made by reading:** no leaf or note is a premise. C1 to C3 are standard analysis,
  stated; C3 is proved inline.
* **No open reduction:** the proof is not reduced to another open obligation.
* **The exact blocker to `strict_closed`:** C1, the one-variable Cauchy integral formula, is
  analytic and is not checked by chemlean. This is the same analysis-base bar that
  [H-CLOSURE](H-CLOSURE.md) applies to the k7 clock family and that the consumer already records
  for its own T-Cauchy. No chemlean rule can remove it: chemlean's prover works with exact real
  arithmetic and order, and cannot quantify over holomorphic functions, contour integrals, uniform
  convergence of difference quotients, or a limit of radii. Therefore this file does not propose a
  chemlean PR, a `certificates.py` entry, a test, or an ADR. The right status is `proved` with
  `strict_closed = false`; the residual is C1.

## E. Checks

The companion program [h6-shared-join-5-h-cauchy-estimate.chem.py]
(h6-shared-join-5-h-cauchy-estimate.chem.py) checks only finite exact algebra:

* the angular measures `(w r_1)...(w r_N)` cancel with the kernel denominators to `1/r_i`, written
  symbolically for `N = 2` with `w = 2 pi`;
* the factorial `alpha!` is the exact derivative of the monomial `z^alpha`, for `alpha = (2,1)`
  and for `z^k` with `k = 2,3,4`;
* the consumer's work ball fits: `rho/4 + rho/2 = 3 rho/4 < rho`, and `M/(rho/2) = 2M/rho`;
* the displaced ball gives `M/(delta/2) = 2M/delta`;
* a larger radius gives the sharper bound: `0 < r <= s`, `M >= 0` imply `M/r >= M/s`.

It does not check A.1's iteration, A.2's uniform convergence, A.3's integral, or A.4's limit;
those are the hand proof. No float run is made.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-5-h-cauchy-estimate.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-5-h-cauchy-estimate.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-5-h-cauchy-estimate.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-5-h-cauchy-estimate.chem.py

Results of these runs:

    three_bodies/leaves/h6-shared-join-5-h-cauchy-estimate.chem.py: ok (6 theorems; resting 1 on assumptions)
    three_bodies/leaves/h6-shared-join-5-h-cauchy-estimate.chem.py: ok (6 theorems; resting 1 on assumptions)   [--sorries]
    All checks passed!   [ruff check]
    1 file already formatted   [ruff format --check]

`--sorries` lists no `sorry`. The one theorem "resting on assumptions" is
`a_larger_radius_gives_the_sharper_bound`, whose `given(r <= s)` is the genuine hypothesis of
A.4, not an unproven step. No full test-suite run and no `general_theorem.chem.py --sorries` run
is made here; those full-repo checks belong to the final judge.
