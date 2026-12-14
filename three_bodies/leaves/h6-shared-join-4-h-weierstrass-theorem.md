# h6-shared-join-4-h-weierstrass-theorem: the Weierstrass convergence theorem, proved once

Shared join **Weierstrass convergence** (an analytic rule, not a chemlean rule). The workflow task
routes it to a standard proof; this file gives that proof. It closes, once, the locally-uniform-limit
step that the consumer was reading as a standard-analysis fact.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is shown
below. There is no `sorry`, no join made only by reading, no open reduction, and no missing case. The
one analytic base is the one-variable Cauchy integral formula (B1), iterated to a polydisc and used to
differentiate the Cauchy transform; chemlean cannot check it. By [H-CLOSURE](H-CLOSURE.md) the node is
barred from strict closure exactly as the consumer [h4-k3-twist-fixed-tube-majorant]
(h4-k3-twist-fixed-tube-majorant.md) already records for its own T-Weierstrass. The join itself is no
longer a read join: it is a theorem with a written proof.

## The shared statement

Let `N >= 1`. Let `Omega` be a domain in `C^N`: a nonempty connected open set. Let `f_n : Omega -> C`,
`n = 1, 2, ...`, be holomorphic. Suppose `f_n -> f` **locally uniformly** on `Omega`: every point of
`Omega` has a neighbourhood on which the convergence is uniform, equivalently `f_n -> f` uniformly on
every compact subset of `Omega`. Then:

**W(i).** `f` is holomorphic on `Omega`.

**W(ii).** For every multi-index `alpha = (alpha_1,...,alpha_N) in N^N`, the derivative `D^alpha f_n`
converges locally uniformly on `Omega` to `D^alpha f`.

Here `D^alpha = d^{|alpha|}/dz_1^{alpha_1}...dz_N^{alpha_N}`, `|alpha| = alpha_1+...+alpha_N`, and
`alpha! = alpha_1!...alpha_N!`.

Two remarks on the form. Connectedness is not used: the proof is local and works for every nonempty
open `Omega`, so the connected-domain statement follows. The derivative statement is for every
multi-index, not only the first derivatives. Neither remark changes the claim; the proof below proves
the stated W.

**Why this is the shared statement.** The consumer's section 10 second bullet, T-Weierstrass, says:
"A locally uniform limit of holomorphic functions of several variables is holomorphic, and its
derivatives converge locally uniformly." W is that sentence with the domain, the quantifier and the
multi-index made explicit. It is not a weaker form: it keeps `N >= 1`, keeps every derivative, and
keeps local uniformity on the whole domain.

## Consumers

Only one consumer is listed in the task.

* **h4-k3-twist-fixed-tube-majorant** (h4-k3-twist-fixed-tube-majorant.md), section 10 T-Weierstrass,
  used in Lemma 3.1 (completeness of `X`), Lemma 4.1 (holomorphy of the flow by gluing) and section 7
  (holomorphy of `W` and `A D`). The consumer's own section 11 records that its proof is a hand
  argument over the standard analysis of section 10, Weierstrass among it. Section "The consumer's
  instance" below checks each use against W.

I read the consumer in full, including sections 3, 4, 7, 10 and 11, and its program header. I did not
read another consumer because the task lists none.

## Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): **read in full**. Section 10
  states T-Weierstrass; sections 3, 4 and 7 are the three places it is used; section 11 records the
  strict-closure bar. This file proves exactly the statement used there.
* [h4-k3-twist-fixed-tube-majorant.chem.py](h4-k3-twist-fixed-tube-majorant.chem.py): **header and the
  Weierstrass mentions read**. It says "Picard iteration, Weierstrass convergence, the Cauchy
  estimates, the identity theorem and compactness are hand proofs in the .md"; it does not check
  T-Weierstrass.
* [h6-shared-join-real-slice-identity](h6-shared-join-real-slice-identity.md): **read** for the
  shared-join format and the convention that an unshown standard-analysis base bars strict closure.
  It is not a premise.
* [H-CLOSURE](H-CLOSURE.md): **read** for the strict-closure rule, including "no bar from an unshown
  analysis base".
* No note of this tree is used. No external paper or textbook is quoted. The standard analysis of
  section B is recalled and stated, **not looked up**.

## Joins made by reading (none)

No assertion of another leaf or note is a premise. W is proved below from its statement. The single
analytic input is B1, the one-variable Cauchy integral formula, a standard theorem stated precisely in
section B. It is the same analysis base the consumer's section 10 already carries; this file does not
add a problem-specific read join.

## A. The proof

### A.0 Notation and the Cauchy integral on a polydisc

Translation and rotation in `C^N` are holomorphic isomorphisms, so a local statement may be written
for a polydisc about `0`. For `r = (r_1,...,r_N) in (0,inf)^N` put

    P = P(0,r) = { z in C^N : |z_j| < r_j for every j },
    cl(P) = { z : |z_j| <= r_j },
    T = boundary_0(P) = { zeta : |zeta_j| = r_j for every j }.

`T` is the distinguished boundary, a compact real `N`-torus. For a continuous `g : T -> C` write

    (C_T g)(z) = (1/(2 pi i)^N) int_T g(zeta) / prod_j (zeta_j - z_j) d zeta_1 ... d zeta_N,

the iterated contour integral over the `N` circles `|zeta_j| = r_j`, with
`d zeta_j = i r_j e^{i theta_j} d theta_j` on each. For `z in P` and `zeta in T` every denominator is
nonzero, so the integrand is continuous on the compact `T` and the integral is defined.

### A.1 The Cauchy formula for a holomorphic function (B1)

**Lemma A.1.** Let `h` be holomorphic on a neighbourhood of `cl(P)`. Then for every `z in P`,

    h(z) = (C_T h)(z).        (A.1)

*Proof.* This is the one-variable Cauchy formula iterated in the `N` variables. We show the iteration,
so the several-variable formula is not a separate black box; the only unshown input is B1, the
one-variable formula.

For fixed `z_2,...,z_N` with `|z_j| < r_j`, the function `zeta_1 |-> h(zeta_1,z_2,...,z_N)` is
holomorphic on a neighbourhood of the closed disc `|zeta_1| <= r_1`. The one-variable formula gives

    h(z_1,...,z_N) = (1/(2 pi i)) int_{|zeta_1|=r_1} h(zeta_1,z_2,...,z_N)/(zeta_1-z_1) d zeta_1.

Inside the integral, for fixed `zeta_1`, apply the one-variable formula in `z_2` to
`z_2 |-> h(zeta_1,z_2,z_3,...,z_N)`, which is holomorphic on a neighbourhood of `|z_2| <= r_2`; then in
`z_3`, and so on. After `N` steps the integrand is `h(zeta_1,...,zeta_N)/prod_j(zeta_j-z_j)`, and the
domain of integration is the product of the `N` circles, i.e. `T`. This is (A.1). Each one-variable
application is legitimate: the closed polydisc lies in the domain of `h`, so every slice is holomorphic
on a neighbourhood of its closed disc. ∎

### A.2 The Cauchy transform of a continuous boundary function

**Lemma A.2.** Let `g : T -> C` be continuous. Then `G = C_T g` is holomorphic on `P`, and for every
multi-index `alpha` and every `z in P`,

    D^alpha G(z)
      = (alpha!/(2 pi i)^N) int_T g(zeta) / prod_j (zeta_j - z_j)^{alpha_j+1}
          d zeta_1 ... d zeta_N.        (A.2)

*Proof.* For `z in P` and `zeta in T`, `|z_j/zeta_j| < 1`, and

    1/(zeta_j - z_j) = (1/zeta_j) sum_{k_j=0}^inf (z_j/zeta_j)^{k_j}.

The product over `j` is the multiple series

    1/prod_j(zeta_j - z_j) = sum_{alpha in N^N} z^alpha / zeta^{alpha+1},        (A.3)

where `z^alpha = prod_j z_j^{alpha_j}` and `zeta^{alpha+1} = prod_j zeta_j^{alpha_j+1}`. Fix a compact
`K` in `P`; choose `rho_j` with `sup_K |z_j| <= rho_j < r_j`. On `K x T` the series (A.3) is dominated by

    prod_j sum_{k_j=0}^inf (rho_j/r_j)^{k_j} = prod_j 1/(1 - rho_j/r_j) < inf,

so it converges absolutely and uniformly. Since `g` is continuous on the compact `T`, it is bounded;
term-by-term integration is therefore valid and gives

    G(z) = sum_{alpha in N^N} c_alpha z^alpha,
    c_alpha = (1/(2 pi i)^N) int_T g(zeta) / zeta^{alpha+1} d zeta_1 ... d zeta_N.

This is a power series converging uniformly on every compact subset of `P`, hence on every compact
sub-polydisc. By B2 it defines a holomorphic function on `P`, and its derivatives are obtained by
termwise differentiation. Differentiating the series and re-summing the resulting binomial/geometric
series gives (A.2): for each `j`,
`(1 - w_j)^{-(alpha_j+1)} = sum_{m_j>=0} binom(m_j+alpha_j, alpha_j) w_j^{m_j}` with `w_j = z_j/zeta_j`,
and `alpha! prod_j binom(m_j+alpha_j, alpha_j) = (m+alpha)!/m!` matches the coefficient of the
differentiated series. The same conclusion follows directly from uniform difference quotients: for
`|t| < delta_j/2`,

    [1/(zeta_j-z_j-t) - 1/(zeta_j-z_j)]/t = 1/[(zeta_j-z_j-t)(zeta_j-z_j)],

and the right side is bounded by `2/delta_j^2` on a compact sub-polydisc, so the difference quotients
converge uniformly and may be integrated; iterating gives every `alpha`. ∎

### A.3 The limit function

Fix `a in Omega`. Choose `r_j > 0` with `cl(P(a,r))` contained in `Omega`; this is possible because
`Omega` is open and `a in Omega`. Choose `r'_j` with `0 < r'_j < r_j`, write `P' = P(a,r')`, and put

    delta_j = r_j - r'_j > 0.

Then `cl(P')` is compact and contained in `Omega`, so the local uniform convergence gives

    sup_{z in cl(P')} |f_n(z) - f(z)| -> 0.

In particular `f_n -> f` uniformly on the compact distinguished boundary `T = boundary_0(P(a,r))`,
since `T` is contained in `cl(P(a,r))` and `cl(P(a,r))` is compact in `Omega`. Hence `f` is continuous
on `T` (a uniform limit of continuous functions), and the Cauchy transform

    F = C_T f

is defined. By Lemma A.2 with `g = f`, `F` is holomorphic on `P(a,r)` and its derivatives are given by
(A.2) with `g = f`.

For `z in P'` and `zeta in T`, `|zeta_j - z_j| >= delta_j`. By Lemma A.1 applied to the holomorphic
`f_n` (defined on all of `Omega`, hence on a neighbourhood of `cl(P(a,r))`),

    f_n(z) = (1/(2 pi i)^N) int_T f_n(zeta) / prod_j(zeta_j-z_j) d zeta_1 ... d zeta_N.

Subtract the definition of `F(z)` and estimate:

    |f_n(z) - F(z)|
      <= (1/(2 pi)^N) sup_{T}|f_n - f| prod_j (1/delta_j) prod_j (2 pi r_j)
      = sup_{T}|f_n - f| prod_j (r_j/delta_j).        (A.4)

The right side does not depend on `z in P'` and tends to `0`. Hence `f_n -> F` uniformly on `P'`. But
`f_n -> f` uniformly on `cl(P')`, because `cl(P')` is compact in `Omega`. Two uniform limits of the
same sequence on `P'` agree, so

    f = F on P'.        (A.5)

Since `F` is holomorphic on `P(a,r)`, and `P'` is an open neighbourhood of `a`, `f` is holomorphic on
`P'`, hence at the arbitrary point `a`. Therefore `f` is holomorphic on all of `Omega`. This proves
W(i).

### A.4 Derivatives converge

Fix a multi-index `alpha`. For `z in P'`, Lemma A.1 applied to `f_n` and Lemma A.2 applied to
`F = C_T f` give

    D^alpha f_n(z)
      = (alpha!/(2 pi i)^N) int_T f_n(zeta) / prod_j(zeta_j-z_j)^{alpha_j+1}
          d zeta_1 ... d zeta_N,
    D^alpha f(z) = D^alpha F(z)
      = (alpha!/(2 pi i)^N) int_T f(zeta) / prod_j(zeta_j-z_j)^{alpha_j+1}
          d zeta_1 ... d zeta_N,

where the second line uses `f = F` on `P'` from (A.5). Subtract and estimate as in (A.4):

    |D^alpha f_n(z) - D^alpha f(z)|
      <= alpha! sup_{T}|f_n - f| prod_j (r_j / delta_j^{alpha_j+1}).        (A.6)

The right side is independent of `z in P'` and tends to `0`. So `D^alpha f_n -> D^alpha f` uniformly
on `P'`. Since `a` was arbitrary, this is local uniform convergence on `Omega`. This proves W(ii), for
the fixed but arbitrary `alpha`.

### A.5 From one polydisc to every compact subset

Let `K` be a compact subset of `Omega`. For each `z in K` choose radii `r_j(z)` with
`cl(P(z,r(z)))` contained in `Omega`. The polydiscs `P(z,r(z)/2)` cover `K`; by compactness, finitely
many of them, say `P_1,...,P_m`, cover `K`. On each `P_i` the estimate (A.6) holds with its own
`delta`'s, so `D^alpha f_n -> D^alpha f` uniformly on `P_i`. Therefore

    sup_{z in K} |D^alpha f_n(z) - D^alpha f(z)|
      <= max_{i=1,...,m} sup_{z in P_i} |D^alpha f_n(z) - D^alpha f(z)| -> 0.

So the convergence is uniform on `K`. Since `K` was an arbitrary compact subset, it is locally uniform
on `Omega`. This completes W(ii) and the proof. ∎

This is the standard Weierstrass convergence proof: Cauchy's formula for the `f_n`, the Cauchy transform
of the limit, uniform estimates on a smaller polydisc, and a finite compact cover.

## B. The standard analysis base (not read, stated)

The proof uses exactly the following textbook facts. They are the analysis base, not joins made by
reading a source of this tree.

* **B1 (one-variable Cauchy integral formula).** If `h` is holomorphic on a neighbourhood of a closed
  disc `cl(D(a,r))` in `C`, then for `|z-a| < r`,
  `h(z) = (1/(2 pi i)) int_{|zeta-a|=r} h(zeta)/(zeta-z) d zeta`. This is the standard Cauchy theorem.
  A.1 iterates it to the polydisc formula (A.1). Only B1 is a genuinely analytic input; the iteration
  is shown.
* **B2 (power series).** A power series `sum_alpha c_alpha z^alpha` converging on a polydisc `P`
  defines a holomorphic function there, and its derivatives are the termwise differentiated series,
  which converge uniformly on compact sub-polydiscs. This is the standard Abel theorem for power
  series; it is also a consequence of B1 applied on a smaller polydisc and the geometric expansion of
  the Cauchy kernel. It is used only in Lemma A.2.
* **B3 (uniform convergence and integrals).** If continuous functions converge uniformly to `g` on a
  compact measure space, then `g` is continuous and the integrals converge to the integral of `g`.
  This is elementary; it is used in A.2, A.3 and A.4.

Nothing here is a claim about the three-body problem. No note or paper is quoted.

## C. The consumer's instance, checked

Take the consumer's setting of [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md).
The consumer uses T-Weierstrass in three places, all covered by W. W is stated for scalar functions; a
vector-valued function is holomorphic exactly when each coordinate is, and uniform convergence of the
vector-valued sequence gives uniform convergence of every coordinate. So W applies coordinatewise to
the consumer's `C^N`-valued functions, and no consumer is dropped for being vector-valued.

1. **Completeness of `X` in Lemma 3.1.** `X` is the set of holomorphic
   `Psi : B(z_0,rho/4) x {|tau| < tau_0} -> C^N` with `sup |Psi - z| <= rho/4`, in the uniform norm.
   A Cauchy sequence in `X` is uniformly Cauchy on the open domain; its limit `Psi` is continuous, and
   W(i) with `Omega = B(z_0,rho/4) x {|tau| < tau_0}` (an open subset of `C^{N+1}`) and `N` replaced
   by `N+1` says each coordinate of `Psi` is holomorphic. The bound `sup |Psi - z| <= rho/4` passes to
   the uniform limit. So `X` is complete. The derivative part W(ii) is not needed for completeness, but
   it is true on the same domain; the consumer's bullet states it.
2. **Holomorphy of the flow `Phi` in Lemma 4.1.** `Theta = {(z,tau) : Phi_tau(z) exists}` is open in
   `C^{2n} x C`. The local flows, or the Picard iterates, are holomorphic on polydiscs in `Theta` by
   Lemma 3.1; on overlaps they agree by T-uniqueness. The local limits are locally uniform limits of
   holomorphic functions, so W(i) gives a holomorphic local flow; holomorphy is local, so the glued
   `Phi` is holomorphic on `Theta`. The derivative part W(ii) is available and is what allows the
   Cauchy bounds on `D^k_z Phi_tau` to be read off on the nested tubes, although the consumer obtains
   those bounds directly from Cauchy's estimates. Either way, W covers the citation.
3. **Holomorphy of `W` and `A D` in section 7.** `T` is an open subset of `C^{2n}`. For each real
   `s`, `D o g_s` is holomorphic on `T` (composition of holomorphic maps). The average
   `A D = (2 pi)^{-1} int_0^{2 pi} D o g_s ds` is the uniform limit on compact subsets of `T` of its
   Riemann sums, which are finite sums of holomorphic functions; W(i) gives that `A D` is holomorphic.
   The same argument gives `W = (2 pi)^{-1} int_0^{2 pi} (s - pi) D o g_s ds`. The derivative part
   W(ii) would also justify differentiating under the integral; the consumer instead uses the Cauchy
   estimates of its section 10, which is consistent with the same base.
4. **The hypotheses match.** In every instance the functions are holomorphic on an open subset of a
   complex space `C^N` with `N >= 1` (`N = 2n` or `2n+1` for the flow), and the convergence is uniform
   on compact subsets: uniform Cauchy in Lemma 3.1, uniform Picard convergence in Lemma 4.1, uniform
   Riemann sums in section 7. W's conclusion is exactly the consumer's T-Weierstrass.

The consumer's own section 11 says the whole proof is a hand argument over the standard analysis of
section 10, with Weierstrass among the inputs. This file supplies that input as a theorem; it does not
change the consumer, and it does not claim the consumer's other inputs (ODE flow, Cauchy, contraction)
are proved here.

## D. Remarks on the hypotheses

* **`N = 1`.** The proof reduces to the classical one-variable theorem: A.1 is Cauchy's formula, A.2 is
  the Cauchy transform of a continuous boundary function, and A.6 is the Cauchy estimate. Nothing in
  the argument needs `N >= 2`.
* **Connectedness.** The theorem is stated for a domain to match the task and the consumer. The proof
  is local: it proves holomorphy and derivative convergence on a polydisc about each point, then covers
  compact sets by finitely many polydiscs. Connectedness is not used. Proving the connected-domain form
  is therefore not a weakening.
* **Local uniformity.** It is used at exactly two points: to make `f` continuous on the compact
  distinguished boundary `T`, and to make the boundary integrals in (A.4) and (A.6) converge uniformly.
  Neither step is available for a merely pointwise limit, so the theorem is not claimed in that form.
  The point here is only that the hypothesis is used, not decorative.
* **No new chemlean rule.** Chemlean's prover works with exact real algebra and cannot express a limit,
  an integral over a circle, or holomorphy. A new rule of proof would belong in chemlean with its part
  in `certificates.py`, its tests and an ADR, as a pull request. It is not essential here: the hand
  proof is complete modulo B1-B2, and the task explicitly says no new chemlean rule is required for
  the hand proof.

## E. Checks

The companion program [h6-shared-join-4-h-weierstrass-theorem.chem.py]
(h6-shared-join-4-h-weierstrass-theorem.chem.py) checks only finite exact algebra: the finite
geometric factorisation of the Cauchy kernel in one and two variables, the cleared difference-quotient
identity used when differentiating the kernel, and exact samples of the derivative estimate (A.6). It
does not check a limit, an integral, holomorphy or uniform convergence; those are the hand proof in A.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-4-h-weierstrass-theorem.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-4-h-weierstrass-theorem.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-4-h-weierstrass-theorem.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-4-h-weierstrass-theorem.chem.py

Results are recorded at the bottom of this file after the runs.

## F. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo B1-B2:** W(i) and W(ii), with B3 elementary. No case is dropped:
  A.3 handles an arbitrary point and arbitrary radii, A.4 handles every multi-index, and A.5 handles
  every compact subset.
* **No `sorry`:** `--sorries` lists none.
* **No join made by reading:** no leaf or note is a premise. B1-B2 are standard analysis, stated, and
  B1 is the only genuinely analytic input.
* **No open reduction:** the proof is not reduced to another open obligation. It does not use the
  consumer's other lemmas, and it does not assume its own conclusion.
* **The exact blocker to `strict_closed`:** B1, the one-variable Cauchy integral formula, and its
  consequence B2, the power-series theorem. They are analytic and are not checked by chemlean. This is
  the same "bar from an unshown analysis base" that H-CLOSURE applies to the k7 clock family and that
  the consumer already records for its T-Weierstrass. No chemlean rule can remove it: chemlean's prover
  works with exact real arithmetic and cannot quantify over a convergent power series, a contour
  integral, or a local uniform limit. Therefore this file does not propose a chemlean PR,
  `certificates.py` entry, test or ADR. The right status is `proved` with `strict_closed = false`, and
  the residual is B1-B2.

## G. Run results

Exact runs on 2026-12-14 in
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, on the companion program:

    uv run chemlean three_bodies/leaves/h6-shared-join-4-h-weierstrass-theorem.chem.py
    -> ok (8 theorems; resting 1 on assumptions)

    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-4-h-weierstrass-theorem.chem.py
    -> ok (8 theorems; resting 1 on assumptions); the --sorries listing is empty

    uv run ruff check three_bodies/leaves/h6-shared-join-4-h-weierstrass-theorem.chem.py
    -> All checks passed!

    uv run ruff format --check three_bodies/leaves/h6-shared-join-4-h-weierstrass-theorem.chem.py
    -> 1 file already formatted

The one theorem "resting on assumptions" is
`the_cauchy_derivative_bound_is_nonnegative`, proved under its own `given` hypotheses
`eps >= 0, r >= 0, delta > 0`; those are the stated assumptions of the estimate, not a sorry.
The `--sorries` check lists nothing, so the program has no named sorry. As section E records, the
program checks only finite exact algebra; the limit, the contour integral, holomorphy and uniform
convergence are the hand proof in A, and B1-B2 remain the analysis base.

The repo-level check on the same date,
`uv run chemlean --sorries three_bodies/general_theorem.chem.py`, reports
`not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`. It lists one open theorem,
`what_is_left_is_open` (line 328, the open finite-calculation question about the three-body
dichotomy). That sorry is the parent's pre-existing open obligation, not a step of this leaf; this
file adds no sorry to it, and nothing here depends on that theorem.

The file stays under the 500-line limit. The only file edited for this leaf is this one; the
companion program is unchanged, and nothing is committed.
