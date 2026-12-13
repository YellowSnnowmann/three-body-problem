# h6-shared-join-3-h-banach-contraction: the Banach contraction principle, proved once

Shared join **Banach contraction principle** (an analytic rule, not a chemlean rule). This file
proves it once. It closes the read join that
[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md) states in one line as
**T-contraction**, the first bullet of its section 10, and that its Lemma 3.1 uses with the
explicit ratio `tau_0 (2M/rho) = 1/2`.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no join made only by reading, no open reduction, and no missing
case. The join is no longer a read join: it is a theorem with a written proof. The one analysis
base is the completeness of a metric space (and, in the consumer's instance, the completeness of
its sup-norm function space, which the consumer already carries as T-Weierstrass). Chemlean cannot
check a limit or a complete metric space, so by [H-CLOSURE](H-CLOSURE.md) the node is barred from
strict closure. That is the same bar the consumer already records for its own standard inputs.

**Why one proof suffices.** The standard Banach theorem is fully known. The application ratio is
explicit (`tau_0 (2M/rho) = 1/2`). No source is missing and no new rule is needed for a hand
proof. The same statement also covers the `q = k <= 1/100` use in
[h4-k8-topology-banach-cylinder-homeomorphism](h4-k8-topology-banach-cylinder-homeomorphism.md)
section 2, which is not a task consumer; see the sources section.

## The shared statement

Let `(X,d)` be a **nonempty complete metric space**. Let `T : X -> X` and let `q` be a real number
with `0 <= q < 1` such that

    d(Tx,Ty) <= q d(x,y)      for all x, y in X.        (BCP-hyp)

Then:

1. `T` has exactly one fixed point `x*`.
2. For every `x_0 in X`, the iterates `x_{n+1} := T x_n` converge to `x*`.
3. For every `n >= 0`,

       d(x_{n+1},x_n) <= q^n d(x_1,x_0).                 (gap)

4. For every `n >= 0`,

       d(x_n,x*) <= q^n d(x_1,x_0)/(1-q).                (rate)

The **shared statement** is the case `q = 1/2`:

> A map `T` of a nonempty complete metric space with `d(Tx,Ty) <= (1/2) d(x,y)` for all `x, y`
> has a unique fixed point. Its iterates are Cauchy because
> `d(x_{n+1},x_n) <= 2^{-n} d(x_1,x_0)`, and `d(x_n,x*) <= 2^{1-n} d(x_1,x_0)`.

The general-`q` form is proved because it costs nothing and shows the constant `1/2` is not a
special case of the proof. The `q = 1/2` claim is a special case of it, so proving the general
form does not weaken the shared statement. Nonempty is not decoration: the empty metric space is
complete, but no map of it has a fixed point. The consumer's `X` is nonempty (it contains the
identity map), so the hypothesis is satisfied there.

## A. The proof

### A.1 The sequence and the gap bound

Fix `x_0 in X`, possible because `X` is nonempty, and put `x_{n+1} = T x_n` for `n >= 0`. Write
`d_1 = d(x_1,x_0)`.

**Claim (gap).** For every `n >= 0`, `d(x_{n+1},x_n) <= q^n d_1`.

*Proof.* Induction on `n`. For `n = 0` this is `d(x_1,x_0) = q^0 d_1`. If it holds for `n`, then
by (BCP-hyp) and the induction hypothesis,

    d(x_{n+2},x_{n+1}) = d(T x_{n+1}, T x_n) <= q d(x_{n+1},x_n) <= q q^n d_1 = q^{n+1} d_1.

This is (gap). ∎

### A.2 The iterates are Cauchy

The finite geometric identity, for `0 <= n <= m`,

    (1-q)(q^n + q^{n+1} + ... + q^{m-1}) = q^n - q^m,       (geo)

follows by expanding the left side. Since `q >= 0`, every term `q^k >= 0`.

Take `0 <= n < m`. The triangle inequality and (gap) give

    d(x_m,x_n) <= sum_{k=n}^{m-1} d(x_{k+1},x_k)
               <= d_1 sum_{k=n}^{m-1} q^k
               = d_1 q^n (1 - q^{m-n})/(1-q)        by (geo), 1-q > 0
               <= d_1 q^n/(1-q).                    because q^{m-n} >= 0.     (tail)

Two cases.

*If `d_1 = 0`*, then (gap) gives `d(x_{n+1},x_n) = 0` for every `n`, so `x_{n+1} = x_n` for every
`n`; the sequence is constant, hence Cauchy. (It is already the fixed point `x_0`.)

*If `d_1 > 0`*, we need `q^n -> 0`. If `q = 0` this is immediate. If `0 < q < 1`, put
`a = 1/q - 1 > 0`, so `q = 1/(1+a)`. Bernoulli's inequality `(1+a)^n >= 1+na` gives

    0 <= q^n = 1/(1+a)^n <= 1/(1+na) -> 0.

Given `epsilon > 0`, choose the integer `N` with

    1 + N a > d_1 / ((1-q) epsilon).

Then `q^N <= 1/(1+Na) < (1-q) epsilon / d_1`, hence `d_1 q^N/(1-q) < epsilon`. The second
inequality uses `d_1 > 0` and `1-q > 0`. Then for all `m > n >= N`, (tail) gives
`d(x_m,x_n) < epsilon`. Since `d` is symmetric, this is the Cauchy condition for all
`m, n >= N`. ∎

### A.3 The limit is a fixed point

By completeness of `X`, the Cauchy sequence converges: there is `x* in X` with `x_n -> x*`.

For every `n`, the triangle inequality, (BCP-hyp), and `x_{n+1} = T x_n` give

    d(T x*, x*) <= d(T x*, T x_n) + d(T x_n, x*)
                <= q d(x*, x_n) + d(x_{n+1}, x*).

The first term tends to `0` because `x_n -> x*`; the second because `x_{n+1} -> x*`. Hence
`d(T x*, x*) <= 0`. A distance is nonnegative, so `d(T x*, x*) = 0`, and therefore `T x* = x*`.

This is a squeeze in the real numbers. It uses only the contraction inequality, the convergence
`x_n -> x*`, and `d >= 0`. It does not need a separate continuity lemma. (Equivalently, (BCP-hyp)
makes `T` `q`-Lipschitz, hence continuous, and `T x* = T(lim x_n) = lim T x_n = lim x_{n+1} =
x*`. The displayed inequality is the explicit form of the same step.) ∎

### A.4 Uniqueness

Let `x*` and `y*` be fixed points. Then, by (BCP-hyp),

    d(x*,y*) = d(T x*, T y*) <= q d(x*,y*).

So `(1-q) d(x*,y*) <= 0`. Since `1 - q > 0` and `d(x*,y*) >= 0`, the only possibility is
`d(x*,y*) = 0`, hence `x* = y*`. ∎

### A.5 The rate to the limit

Fix `n >= 0`. For every `m > n`, (tail) gives `d(x_n,x_m) <= d_1 q^n/(1-q)`. The right side does
not depend on `m`. The triangle inequality gives
`|d(x_n,x_m) - d(x_n,x*)| <= d(x_m,x*) -> 0`, so `d(x_n,x_m) -> d(x_n,x*)` as `m -> oo`. Passing
to the limit in the inequality gives (rate):

    d(x_n,x*) <= d_1 q^n/(1-q).

For `q = 1/2` this is `d(x_n,x*) <= 2^{1-n} d_1`, and (gap) is
`d(x_{n+1},x_n) <= 2^{-n} d_1`. Both tend to `0`. ∎

This completes the proof of statements 1 to 4.

## B. The hypotheses are not decoration

Each example is exact; no float is used.

1. **Nonempty is needed.** Let `X` be the empty metric space. It is complete, every map `X -> X`
   is empty, and no fixed point exists. The consumer's `X` is nonempty.
2. **Completeness is needed.** Let `X = (0,1]` with the usual metric, and `T(x) = x/2`. Then
   `d(Tx,Ty) = d(x,y)/2`, so `q = 1/2`, and `T` maps `X` into `X`. But `T` has no fixed point in
   `X`: the only fixed point in `R` is `0`, which is not in `X`. So the conclusion fails without
   completeness.
3. **`q < 1` is needed for uniqueness.** Let `X = R` and `T = id`. Then `d(Tx,Ty) = d(x,y)`, so
   `q = 1` satisfies the inequality with equality, and every point of `X` is fixed. So uniqueness
   fails at `q = 1`.
4. **`q < 1` is needed for existence.** Let `X = R` and `T(x) = x + 1`. Then
   `d(Tx,Ty) = d(x,y)`, and `T` has no fixed point. So existence fails at `q = 1` too.
5. **The constant `1/2` is not special.** The proof works for every `q` with `0 <= q < 1`. The
   consumer's ratio is exactly `1/2`; that is the instance proved above. No claim is bent to fit
   the proof: the `q = 1/2` statement is a special case of the theorem.

## C. The consumer's instance, checked

Read the consumer [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md) in full,
especially section 2 (the domain and `M`), Lemma 3.1 (section 3), section 10's first bullet
(T-contraction), and section 11 (its own strict-closure verdict). Its setting is:

* `D` is open in `C^N`, `Z : D -> C^N` is holomorphic, `z_0 in D`, `B(z_0,rho) subset D`, and
  `M := sup_{B(z_0,rho)} |Z| < infinity`. Its `tau_0` is `rho/(4M)`.
* `X` is the set of holomorphic maps `Psi : B(z_0,rho/4) x {|tau| <= tau_0} -> C^N` with
  `sup |Psi(z,tau) - z| <= rho/4`. The metric is `d(Psi_1,Psi_2) = sup |Psi_1 - Psi_2|`.
* `(T Psi)(z,tau) = z + int_0^tau Z(Psi(z,sigma)) d sigma`.

I check each hypothesis of the shared statement.

1. **`X` is nonempty.** The identity `Psi(z,tau) = z` is holomorphic and has
   `sup |Psi - z| = 0 <= rho/4`.
2. **`X` is complete.** The set of bounded continuous maps on the compact set
   `B(z_0,rho/4) x {|tau| <= tau_0}` with values in `C^N`, with the sup norm, is complete because
   `C^N` is complete. `X` is a closed subset: `sup |Psi - z| <= rho/4` is a closed ball, and a
   locally uniform limit of holomorphic maps is holomorphic (the uniform limit theorem, the
   consumer's T-Weierstrass). This is the consumer's own standard input; this file adds no new
   read join. If one wants the exact `M > 0` check for `tau_0`: on the Kepler tube
   `Z(q,p) = (p/mu, -mu q/|q|^3)` is nowhere zero (`q != 0` on `D`; if `p = 0` the second
   component is nonzero, otherwise the first is), so `M >= |Z(z_0)| > 0`.
3. **`T` maps `X` into `X`.** For `Psi in X`, `z in B(z_0,rho/4)`, and `|tau| <= tau_0`,
   `|Psi(z,tau) - z_0| <= |Psi - z| + |z - z_0| <= rho/4 + rho/4 = rho/2`. So the path of the
   integral lies in `B(z_0,rho/2) subset B(z_0,rho)`, where `Z` is defined. Hence
   `|T Psi - z| <= |tau| M <= tau_0 M = rho/4`, so `T Psi in X`. Holomorphy of `T Psi` in
   `(z,tau)` is the parameter-integral form of the consumer's T-Weierstrass; the derivative in
   `tau` is `Z(Psi(z,tau))`, which is holomorphic. This is the consumer's standard input, used to
   verify that `T` is a self-map of `X`.
4. **`T` is a `1/2`-contraction.** For `Psi_1, Psi_2 in X`, at every `(z,tau)`,

       |(T Psi_1 - T Psi_2)(z,tau)|
         <= int_0^{|tau|} |Z(Psi_1(z,sigma)) - Z(Psi_2(z,sigma))| d sigma
         <= |tau| (sup_{B(z_0,rho/2)} |DZ|) d(Psi_1,Psi_2)
         <= tau_0 (2M/rho) d(Psi_1,Psi_2).

   The Cauchy estimate `sup_{B(z_0,rho/2)} |DZ| <= M/(rho/2) = 2M/rho` is the consumer's
   T-Cauchy: at a point of `B(z_0,rho/2)`, the disc of radius `rho/2` lies inside `B(z_0,rho)`.
   Now the ratio is exact:

       tau_0 (2M/rho) = [rho/(4M)] [2M/rho] = 1/2.

   So `d(T Psi_1, T Psi_2) <= (1/2) d(Psi_1,Psi_2)` for all `Psi_1, Psi_2 in X`, and the shared
   statement applies with `q = 1/2`.

**Conclusion.** The Banach theorem gives exactly one fixed point `Phi in X`. The fixed-point
equation is

    Phi(z,tau) = z + int_0^tau Z(Phi(z,sigma)) d sigma,

i.e. `d/dtau Phi = Z(Phi)` and `Phi(z,0) = z`: the local flow, which is what the consumer's Lemma
3.1 calls "the fixed point is the flow". The consumer's subsequent bound
`|D_z Phi_tau - I| <= (1/2) e^{1/2}` comes from the variational equation and Gronwall; that is a
separate step of its Lemma 3.1, not part of this shared join. This file supplies the contraction
theorem and the exact ratio, no more and no less.

## D. Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): **read in full** (500
  lines), including section 2, Lemma 3.1, section 10's first bullet, and section 11. This is the
  only task consumer. Its program
  [h4-k3-twist-fixed-tube-majorant.chem.py](h4-k3-twist-fixed-tube-majorant.chem.py) was **read**;
  its theorem `the_picard_map_is_a_half_contraction` checks the same ratio `tau_0(2M/rho) = 1/2`
  and `tau_0 M = rho/4`.
* [h4-k8-topology-banach-cylinder-homeomorphism](h4-k8-topology-banach-cylinder-homeomorphism.md):
  **read in full**. Not a task consumer. It proves the same contraction principle in its section
  2 for `T_y(x) = y - b(x)` on `R^2` with `q = k <= 1/100`, and names two program `sorry` for
  completeness and the limit. The shared statement covers that instance with `q = k`; our A.3 is
  the limit step written without a sorry. Nothing here rests on that leaf; it is a cross-check
  that the statement is genuinely shared.
* [h6-shared-join-real-slice-identity](h6-shared-join-real-slice-identity.md): **read in full** as
  the sibling format and status precedent. It is not a premise.
* [H-CLOSURE](H-CLOSURE.md) and [H-README](H-README.md): **read** for the strict-closure rule and
  the status words. They are not mathematical premises.
* No external paper or textbook was opened. The Banach contraction principle is **recalled, not
  read**; the task's source calls it a recalled textbook. The completeness of `C^N` and the
  uniform limit theorem are the consumer's T-Weierstrass, and the Cauchy estimate is its
  T-Cauchy; both are stated in its section 10.

## E. Joins made by reading (none)

No assertion of another leaf or note is a premise. The proof of sections A.1 to A.5 uses only the
metric axioms, the completeness hypothesis, and elementary facts about real numbers: the triangle
inequality, the finite geometric identity (geo), Bernoulli's inequality, and passing an inequality
to a limit. These are stated and used explicitly.

The instance check of section C uses the consumer's own standard inputs: T-Weierstrass (the
sup-norm function space is complete, and uniform limits of holomorphic maps are holomorphic) and
T-Cauchy (`sup |DZ| <= M/(rho/2)`). Both are already listed in the consumer's section 10. They are
not new read joins; they are the consumer's standard analysis, matched to its instance. The k8
cross-check in section D is context only.

## F. What is proved, and the exact blocker to strict closure

* **Proved, every step shown:** statements 1 to 4 of the shared statement, for every `q` in
  `[0,1)`, every `x_0 in X`, and every `m > n >= 0`. The induction (A.1), the geometric tail
  (A.2), the Archimedean step (A.2), the limit is a fixed point (A.3), uniqueness (A.4), and the
  rate (A.5) are all displayed. No case is dropped.
* **No `sorry`:** `--sorries` lists none.
* **No join made by reading:** section E.
* **No open reduction:** the proof is not reduced to another open obligation.
* **The exact blocker to `strict_closed`:** the proof uses completeness and a limit of real
  numbers; the instance check uses the completeness of a sup-norm function space. Chemlean's
  prover works with exact real arithmetic and cannot state a complete metric space, a Cauchy
  sequence, or a limit. This is the same "bar from an unshown analysis base" that
  [H-CLOSURE](H-CLOSURE.md) applies to the k7 clock family and that the sibling real-slice
  identity records for its power-series base. No new chemlean rule is essential for the hand
  proof. If strict mechanization were demanded, it would need a new proof rule: a limit term
  former for Cauchy sequences in a complete metric space, with its part in `certificates.py`, its
  tests, and an ADR, plus a fixed-point rule. That is a substantial new rule and is not proposed
  here. The right status is `proved` with `strict_closed = false`, and the residual is the
  completeness/limit base (call it C-L).
* **The consumer's status is unchanged.** This file removes the T-contraction read join only. The
  consumer's T-Weierstrass, T-Cauchy, T-Identity', T-uniqueness, its fifth-pass review, and its
  open downstream items are untouched. Its `strict_closed` stays false for its own reasons.

## G. Checks

The companion program
[h6-shared-join-3-h-banach-contraction.chem.py](h6-shared-join-3-h-banach-contraction.chem.py)
checks only finite scalar algebra and one induction schema:

* the exact ratio `tau_0 (2M/rho) = 1/2`, `tau_0 M = rho/4`, and `tau_0 > 0`;
* the metric step `gap <= tau_0 (2M/rho) d => gap <= (1/2) d`;
* the induction `d' = q d`, `g' = q g`, `d_0 = g_0`, `d <= g` (at `q = 1/2` and for general
  `q >= 0`), which gives `d_n <= q^n d_0`;
* the telescoping geometric sum and a finite tail below the infinite tail;
* the uniqueness algebra `d = q d`, `q < 1`, `d >= 0 => d = 0`;
* the `q = 1` counterexample to uniqueness;
* the half-rate constants `q^n/(1-q) = 2^{1-n}`.

It does not check the completeness step, the limit, or the existence of the fixed point; those are
the hand proof. No float run is made.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-3-h-banach-contraction.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-3-h-banach-contraction.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-3-h-banach-contraction.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-3-h-banach-contraction.chem.py

Exact results (this pass):

    three_bodies/leaves/h6-shared-join-3-h-banach-contraction.chem.py: ok (9 theorems;
    resting 5 on assumptions)
    --sorries: the same line, no `sorry` listed.
    ruff check: All checks passed!
    ruff format --check: 1 file already formatted.

The five "resting on assumptions" theorems take only their genuine hypotheses as `given`
(`rho > 0`, `M > 0`, `d >= 0`, `q >= 0`, `q > 0`, `q < 1`, and the contraction gap). Those are
the antecedent of a universally quantified implication, not unproven steps. The limit and the
completeness step are the hand proof in sections A.2 to A.5.
