# h4-k6-herman-read-9-3-9-6-c1: the constant C1(l0,a) of Herman 144 VII.8.2-9.7, re-derived

Serves the k6-herman core, kind textbook. Program:
[h4-k6-herman-read-9-3-9-6-c1.chem.py](h4-k6-herman-read-9-3-9-6-c1.chem.py)
(23 theorems, none false; 2 named `sorry`, both foundational analysis facts; the rest resting on `given`).
Parent: node H4 (leaf [h43](../h43-herman-hypotheses-and-separation.md)) of
[LEAF_B.md](../../../LEAF_B.md), through the k6-herman core. This leaf writes only its own two files.

**Verdict: proved-conditional.** Everything Herman-specific is now *shown* (sections 1.1-1.10): every step of
Herman's proofs of 8.1, 8.2, 8.3, 8.4, 9.2, 9.3, 9.4, 9.6, 9.7 that the constant `C1(l0,a)` needs. The previous
version's one remaining Herman-specific read join, **J19**, is **dissolved** (section 1.8): the source's printed
line "De l'inégalité 9.3, (2) et du fait que `int_0^1 D psi d theta = 0`, on déduit (19)" *is* 9.3's estimate (2)
taken at `l = 1`, and 9.6 defines `C1(a) := C1(1,a)` — the same `l = 1` choice.

Two inputs are still quoted, both foundations of the ambient analysis rather than statements of Herman:
**(S1)** Parseval/completeness of the trigonometric system in `L^2(T)`, and **(S4)** the Rellich and weak-Hilbert
compactness of bounded `W^{1,2}(T)` sets used in 9.6's density passage. In this pass two of the previous version's four
quoted facts were **derived**: the small-divisor estimate **(S3)** is now a complete two-case proof (section 2.1,
the source's own argument on book p.151), and the 1-D Sobolev/Poincaré constants **(S2)** follow from S1,
Cauchy-Schwarz and `zeta(2) = pi^2/6` (section 2.2). The open ledger shrank from four quoted facts plus one read
join to two quoted facts and no read join.

The load-bearing conclusion itself is confirmed and sharpened. **Formula (14) holds for every `lambda`**;
formula (15) holds only at `lambda = 1`. The mechanism is exact (section 1.8): (14) is built from (10), (11),
whose only use of `lambda` is the two-sided bound `A in [1/b0, b0]`, true for every `lambda` (section 1.3);
(15) is built from (12), (13), which are (10), (11) with `A` replaced by `1`, true only when `lambda = 1`.
Since `lambda = exp(int Log a d theta)` is a function of the datum `a` (section 1.2), (15) is available to the
pair `(a, n)` exactly when `int Log a d theta = 0`. This is the precise obstruction to the task text's
`5.8/0.081` (section 0), which the workflow asks to license and which is **not** licensed by 9.4.

## What this pass changed

Herman-specific read joins **1 (`J19`) -> 0** (section 1.8); quoted standard facts **4 (S1-S4) -> 2 (S1, S4)**,
S3 proved (section 2.1), S2 derived (section 2.2); scalar algebra unchanged. No claim weakened, no bound widened,
no case dropped; the refutation of `5.8/0.081`, `29/80` is unchanged and carried to the parent (section 5).

## Sources, and what was read

**Read as page images in this pass** (rendered from the numdam scan `AST_1986__144__1_0.pdf` with
`pdftoppm -r 200`; in this region the PDF page is the book page plus one, so book p.155 = PDF p.156). I read
the images directly, not the OCR layer, for the pages below.

- Herman, *Sur les courbes invariantes par les difféomorphismes de l'anneau*, vol. 2, **Asterisque 144**
  (1986):
  - **8.2** (book pp.151-152): the proposition `phi - lambda phi o R_alpha = eta`, its proof by differentiating
    to `k = 1`, the Fourier solution, the multiplier identity `|1 - lambda e^{2 pi i n alpha}| >= (1 + lambda_-)
    sin(pi ||n alpha||)`, the small-divisor estimate `sin(pi ||n alpha||) >= 2 r gamma/|n|` *with the source's
    two-case proof*, and `C <= 1/(4 pi (1 + lambda_-) r gamma)`. **8.3** (book p.152): the same at `lambda = 1`,
    with constant `1/(8 pi r gamma)`, optimal for the golden number. **Constants** (book pp.151, 158): `r =
    sin(pi ||alpha||)/(2 ||alpha||) >= 1`, `gamma = inf_n q_n ||q_n alpha||`, `s = 16 pi sqrt 3 r`, `z =
    (1/gamma)||D^2 Log a||`, `b0 <= e^{z/s}`.
  - **9.3** (book pp.155-157): the theorem on `d sigma = l(theta) d theta`, `l_0 = e^{||Log l||}`, the estimate
    **(2)** `||psi||_{L2} <= C_1(l_0,a) gamma^{-1}||Dn||_{L2}`, `Log lambda = int Log a d theta >= Log a_-`, the
    bounds **(7)**-**(13)**, the general solution `psi_mu = (1/b)(phi_0 + mu A)`, `v_mu = v_0 + (1-lambda) mu`.
  - **9.4** (book pp.158-159): formula **(14)**, its `b0 <= e^{z/s}` remark, and **(15)** headed "Dans le cas où
    `lambda = 1`". **9.5** (book p.159): the six remarks (including (2) the mean-zero `Log b`, (5) `C^infty`
    persistence).
  - **9.6** (book pp.159-161): `C_1(a) := C_1(1,a)`, `d(a)`, the theorem with **(16)**-**(18)**, the
    differentiated equation `D psi - a D psi o R_alpha = A + v_0`, the printed line "De l'inégalité 9.3, (2) et
    du fait que `int D psi d theta = 0`, on déduit **(19)**", then **(20)**, **(21)**, the bound `||Da||_{C^0} <=
    1/(2 sqrt 3)||D^2 a||_{L2}`, and the density passage. **9.7** (book p.162): `d~(a) = (1/2 + 1/(2 sqrt 3))
    C_1(a) gamma^{-1}||D^2 a||_{L2}`.
- **Not read:** chapters V, VI, VIII, X, XI, XII, XIII; the 1979 IHES paper.

**Quoted (standard; nothing rests on the proof):** Parseval and completeness of the trigonometric system in
`L^2(T)` (S1); `zeta(2) = pi^2/6`; Cauchy-Schwarz; Morrey/Rellich compactness `W^{1,2}(T) in C^0(T)` (S4), via
Arzelà-Ascoli. Wirtinger/Poincaré and the monotonicity of `t -> sin(pi t)/(2t)` are used only as proved in
section 2.

**Read via sibling leaves, not re-read here:** the numerical row A.2 of Herman's table 11.11 and the thresholds
`(5, 0.154)`, `(5.8, 0.081)`, `5/16`, `29/80`, from
[r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) and
[h4-k6-herman-lambda-free-existence](h4-k6-herman-lambda-free-existence.md); the Markoff constant
`gamma = (3 - sqrt 5)/2` of `alpha = (sqrt 5 - 1)/2`, from the former, sec 2(c).

## The lemma, stated exactly

Let `d sigma = l(theta) d theta` be a probability measure on `T^1`, `l in C^0`, `l > 0`, and set
`l0 = e^{||Log l||_{C^0}}` (Herman's `l_0`; here `l0` is the scalar, not the function `l(theta)`). Let `a in
W^{2,2}`, `a > 0`, and let `C1(a) = C1(1, a)`. Then:

1. **(14)** `C1(l0,a) = [1/(4 pi (1 + a_-) r)] b0^2 (1 + l0 b0^3 (l0 b0 - 1))
   ( ||D Log b||_{L2} ( b0(b0-1)/(2 pi) + 1/(2 sqrt 3) ) + 1 )`, valid for **every** `lambda`.
2. **(15)** `C1(l0,a) = [1/(8 pi r)] b0^2 (1 + b0 l0 (b0 l0 - 1))
   ( ||D Log b||_{L2} ( b0(b0-1)/(2 pi) + 1/(2 sqrt 3) ) + 1 )`, the sharper value **at `lambda = 1`**.
3. `d(a) = ((l0 - 1)/2 + 1/sqrt 3) C1(a) gamma^{-1} ||D^2 a||_{L2}`, and, for every `n in W^{2,2}` with `int n d
   theta = 0`, **(16)** `||D psi||_{L2} <= C1(a)/(1 - d(a)) gamma^{-1} ||D^2 n||_{L2}` when `d(a) < 1`.
4. **(17)** `||psi||_{C^0} <= (1/2) ||D psi||_{L2}`; **(18)** `|v| <= cste ||Dn||_{L2}`.
5. **(9.7)** `d~(a) = (1/2 + 1/(2 sqrt 3)) C1(a) gamma^{-1} ||D^2 a||_{L2}` also works.

Here `r = sin(pi ||alpha||)/(2 ||alpha||) >= 1`, `a_- = min a > 0`, `b0 = e^{||Log b||_{C^0}}`, and `b` is the
factor of 8.4.

## 0. Corrections to the task text, and the precise obstruction

1. **The pairs `5.8/0.081` and threshold `29/80` are not licensed by this lemma.** They are row **A.2** of
   Herman's table 11.11, computed with formula 9.4 **(15)**, which needs `lambda = 1` inside the Schauder map at
   every `psi_1` of `K_x` (11.9 step 4, 11.10 remark 1). The intersection property gives `lambda = 1` only at
   the fixed point, and `lambda < 1` off the rotation even for `phi = 0`
   ([r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md) sec 5). The
   lambda-free row is `(5, 0.154)`, threshold `5 Gamma^2`; `5/16 < 29/80`, so the lambda-free threshold is the
   **stronger** demand on `phi`, and it is the one the printed proof licenses.
2. **The precise obstruction is the hypothesis `int Log a d theta = 0`.** Sections 1.6 and 1.7 show that (14)
   and (15) differ in exactly one place: whether `A = 1`. Formula (15) uses (12), (13), which are (10), (11)
   with `A` set to `1`; that substitution is valid **iff `lambda = 1`** (section 1.3). In 9.3 the number
   `lambda = exp(int Log a d theta)` is a function of the datum `a` (section 1.2). So (15) applies to `(a, n)`
   iff `int Log a d theta = 0`; it is not a sharper estimate of the same theorem, it is the same theorem with an
   extra hypothesis on `a`. In the k6-herman chain `a` is not fixed, and `int Log a d theta = 0` holds only at
   the invariant graph. This is a precise obstruction, not a numerical uncertainty.
3. **`C1`'s dependence on `gamma` enters through `b0`**, not directly: `b0 <= e^{z/s}` with `z = (1/gamma)||D^2
   Log a||`, `s = 16 pi sqrt 3 r` (9.4, after (14); section 1.6); the factor in `l0` is separate and explicit.
   Remark 9.5 (4) says the `gamma`-dependence is through `z`, hence `b0`. `b0` is bounded
   independently of `gamma` only later (11.9 (3)).
4. **The constant `C1` is not optimal.** Remark 9.5 (6): Herman does not know its relation to the optimal
   constant. Nothing here claims optimality.

## 1. The derivations, in full

Notation: `T = T^1 = R/Z`; `R_alpha(theta) = theta + alpha`; `W^{k,2} = W^{k,2}(T)`;
`W^{k,2}_0 = {f in W^{k,2} : int f d theta = 0}`; `D` is `d/d theta`; `||.||` is `L^2(d theta)`;
`int f d sigma = int f l d theta`. The only facts used beyond the printed lines are S1, S4, Cauchy-Schwarz and
`zeta(2) = pi^2/6`; S2 and S3 are proved in section 2.

### 1.1 Herman 8.2, 8.3: the difference equation, and the small-divisor constant (shown)

Fix `alpha` irrational, `lambda_- > 0`. For `k >= 1`, `lambda >= lambda_-` and `eta in W^{k,2}_0`, the operator
`L_{alpha,lambda} : phi -> phi - lambda phi o R_alpha` maps `W^{k,2}_0` bijectively onto `W^{k,2}_0`, and

    (8.2)   sup_{lambda >= lambda_-} ||D^{k-1} phi||_{L2} <= C ||D^k eta||_{L2},
            C = sup_{lambda >= lambda_-, n != 0} |2 pi n (1 - lambda e^{2 pi i n alpha})|^{-1}
              <= 1/(4 pi (1 + lambda_-) r gamma).

*Proof.* Write `e_n(theta) = e^{2 pi i n theta}`, so (by S1) every `f in L^2` is `sum_n f_n e_n` with
`||f||^2 = sum |f_n|^2`, and `f o R_alpha` has coefficients `f_n e^{2 pi i n alpha}`. In each frequency,
`L_{alpha,lambda}(phi) = eta` is `phi_n (1 - lambda e^{2 pi i n alpha}) = eta_n`; the multiplier
`1 - lambda e^{2 pi i n alpha}` is never zero (`n = 0` needs `eta_0 = 0`, and for `n != 0` it is bounded below by
the estimate below), so `phi_n = eta_n/(1 - lambda e^{2 pi i n alpha})` is the unique solution by S1. Then
`(2 pi i n)^{k-1} phi_n = [(2 pi i n)^{k-1} eta_n]/(1 - lambda e^{2 pi i n alpha})`, so by S1

    ||D^{k-1} phi||^2 = sum_{n != 0} |2 pi n|^{2(k-1)} |eta_n|^2 / |1 - lambda e^{2 pi i n alpha}|^2
                     <= C^2 sum_{n != 0} |2 pi n|^{2k} |eta_n|^2 = C^2 ||D^k eta||^2.

For `n != 0` put `s = sin(pi n alpha)`, `c = cos(pi n alpha)`, `s^2 + c^2 = 1`. A direct expansion gives the
**multiplier identity**

    (8.2a)  |1 - lambda e^{2 pi i n alpha}|^2 = (1 + lambda)^2 s^2 + (1 - lambda)^2 c^2
                                                = 1 + lambda^2 - 2 lambda cos(2 pi n alpha),

machine-checked (`fourier_multiplier_identity`). Dropping the non-negative second term and using
`lambda >= lambda_- >= 0`,

    |1 - lambda e^{2 pi i n alpha}|^2 >= (1 + lambda_-)^2 s^2,     i.e.
    |1 - lambda e^{2 pi i n alpha}| >= (1 + lambda_-) sin(pi ||n alpha||),

machine-checked (`multiplier_lower_bound`). The **small-divisor estimate** (section 2.1), the source's own two
cases on book p.151, gives `sin(pi ||n alpha||) >= 2 r gamma/|n|` for `n != 0`. Therefore

    |2 pi n| |1 - lambda e^{2 pi i n alpha}| >= 2 pi |n| (1 + lambda_-) (2 r gamma / |n|)
                                              = 4 pi (1 + lambda_-) r gamma,

so `C <= 1/(4 pi (1 + lambda_-) r gamma)`. This proves 8.2. At `lambda = 1`, `1 + lambda = 2`, so the same
computation gives `C <= 1/(4 pi (2) r gamma) = 1/(8 pi r gamma)`, which is **8.3**. `square`

### 1.2 Herman 8.4: the factorization (shown)

Let `a in W^{2,2}`, `a > 0`. Set `lambda = exp(int Log a d theta)` and `a_0 = e^{||Log a||_{C^0}}`. Then
`1/a_0 <= lambda <= a_0`, and there is a unique `b in W^{1,2}`, `b > 0`, `int Log b d theta = 0`, with

    (8.4a)   a = lambda (b o R_alpha) / b.

*Proof.* Let `g = Log a - Log lambda`, so `g in W^{2,2}_0`. By 8.2 with `lambda = 1`, `k = 2`, there is a
unique `phi in W^{1,2}_0` with `phi - phi o R_alpha = g`. Set `b = e^{-phi} > 0`; then `Log b = -phi in
W^{1,2}_0`, and `Log b - Log b o R_alpha = -(phi - phi o R_alpha) = -g = Log lambda - Log a`, i.e. `Log a =
Log lambda + Log b o R_alpha - Log b`, which exponentiates to (8.4a). Uniqueness: a difference `Log b - Log b'`
is mean-zero and solves the homogeneous equation, hence is `0` by 8.2. The bound `1/a_0 <= lambda <= a_0` is
Jensen on `e^t`. `square`

The number `lambda` is therefore a function of `a` alone: `lambda = exp(int Log a d theta)`. In particular
`lambda = 1` **iff** `int Log a d theta = 0`.

### 1.3 Herman 9.2: the maximum principle, and the two-sided bound on A (shown)

For `lambda >= 0`, `lambda != 1`, and `eta in W^{1,2}`, the equation `phi - lambda phi o R_alpha = eta` has a
unique solution `phi_lambda in W^{1,2}`, and

    (9.2)   min eta <= (1 - lambda) phi_lambda <= max eta.

*Proof.* A difference of two solutions is homogeneous, so the min/max argument below with `eta = 0`
forces it to vanish. Existence is the geometric series: for `lambda < 1`,
`phi_lambda = sum_{k >= 0} lambda^k (eta o R_{k alpha})` converges uniformly and telescopes to a solution; for
`lambda > 1`, `phi_lambda = -sum_{k >= 1} lambda^{-k} (eta o R_{-k alpha})`. For (9.2) with `lambda < 1`,
evaluate at a maximum `theta_0`: `M = phi_lambda(theta_0) = eta(theta_0) + lambda phi_lambda(theta_0 + alpha) <=
max eta + lambda M`, so `(1 - lambda) M <= max eta`; at a minimum, `(1 - lambda) m >= min eta`. For
`lambda > 1`, `(1 - lambda) phi_lambda = sum_{k >= 1} (lambda - 1) lambda^{-k} (eta o R_{-k alpha})` is a convex
combination of values of `eta` (weights `(lambda - 1) lambda^{-k} > 0`, summing to `1`). This is (9.2). `square`

Apply 9.2 to `eta = b > 0` of 8.4, with `phi_lambda = L^{-1}_{alpha,lambda}(b)`. Define

    A = (1 - lambda) L^{-1}_{alpha,lambda}(b)   if lambda != 1,     A = 1   if lambda = 1.

Then `A - lambda A o R_alpha = (1 - lambda) b`, and by (9.2) `1/b0 <= min b <= A <= max b <= b0`; at
`lambda = 1`, `A = 1 in [1/b0, b0]` since `b0 >= 1`. Hence

    (A-range)   0 < 1/b0 <= A <= b0     for every lambda,

machine-checked (`A_range_from_max_principle`, `lambda_one_is_admissible_for_A`). **This is the only place
`lambda` enters the constants of 9.3, and it does so through an interval that does not move with `lambda`.**

### 1.4 Herman 9.3: existence, uniqueness, and (6)-(13) (shown)

*Existence and uniqueness.* For `a in W^{2,2}`, `a > 0`, and `n in W^{2,2}` with `int n d theta = 0`, there is a
unique `(v, psi) in R x L^2` with `int psi d sigma = 0` and

    (1)   psi - a (psi o R_alpha) = n + v.

*Proof.* Use 8.4: `a = lambda b o R_alpha / b`. Multiplying (1) by `b` gives

    (6)   b psi - lambda (b psi) o R_alpha = b n + b v.

Choose `v_0` so that `int (b n + v_0 b) d theta = 0` (exists as `int b > 0`). Let `phi_0 in L^2_0` be the
unique mean-zero solution of `L_{alpha,lambda}(phi_0) = b n + v_0 b` (8.2). The general solution of (6) with
parameter `v` is

    psi_mu = (1/b)(phi_0 + mu A),    v_mu = v_0 + (1 - lambda) mu,    mu = (v - v_0)/(1 - lambda)

(`lambda != 1`; at `lambda = 1`, `A = 1` and `v = v_0`). The constraint `int psi_mu d sigma = 0` is
`0 = int phi_0 (l/b) d theta + mu int A (l/b) d theta`, whose coefficient `int A (l/b) d theta > 0`, so `mu_0`
unique. Uniqueness of the pair: a difference `(delta v, delta psi)` gives `w = b delta psi` with
`w - lambda w o R_alpha = b delta v`. If `lambda = 1`, integration gives `delta v = 0`; then `w` is constant
and `0 = int delta psi d sigma = w int l/b d theta` gives `w = 0`. If `lambda != 1`, then `w = delta v
A/(1 - lambda)`, so `int delta psi d sigma = 0` forces `delta v = 0`, and 8.2 gives `w = 0`. `square`

*The bounds (7)-(13)* (the printed chain; the scalar steps are machine-checked):

- `(7)` `|v_0| <= b0 (b0 - 1) ||n||_{L2} <= b0 (b0 - 1)/(2 pi) ||Dn||_{L2}`, since `v_0 int b d theta = int
  (1 - b) n d theta` (as `int n d theta = 0`), `int b d theta >= 1/b0`, `|1 - b| <= b0 - 1`, and
  `||n||_{L2} <= (1/(2 pi))||Dn||` (section 2.2).
- `(8)` `||phi_0||_{L2} <= 1/(4 pi (1 + a_-) r gamma) ||D(b n + v_0 b)||_{L2}`, which is 8.2 with `k = 1`,
  `lambda_- = a_-` (using `lambda >= a_-`, section 1.2). **The constant is uniform in `lambda`.**
- `(9)` the bracket: `D(b n + v_0 b) = b (D Log b)(n + v_0) + b Dn`, so with `||n||_{C^0} <= (1/(2 sqrt 3))
  ||Dn||` (section 2.2) and (7),

      (9)   ||D(b n + v_0 b)||_{L2} <= Q b0 ||Dn||_{L2},   Q = ||D Log b|| (b0(b0-1)/(2 pi) + 1/(2 sqrt 3)) + 1.

  Machine-checked (`bracket_9`).
- `(10)` `|mu_0| <= l0 b0^2 (l0 b0 - 1) ||phi_0||_{L2}`: `mu_0 = -int phi_0 (l/b) d theta / int A(l/b) d
  theta`, `int phi_0 (l/b) d theta = int phi_0 (l/b - 1) d theta` (as `int phi_0 = 0`), `int A (l/b) d theta >=
  1/(l0 b0^2)` (as `A >= 1/b0`, `l >= 1/l0`, `b <= b0`), and `|l/b - 1| <= l0 b0 - 1`. Machine-checked
  (`mu0_bound_from_the_normalisation`).
- `(11)` `||psi||_{L2} <= b0 (||phi_0||_{L2} + |mu_0| b0)`: from `psi = (1/b)(phi_0 + mu_0 A)` and `A <= b0`.
- `(12)` `|mu_0| <= l0 b0 (l0 b0 - 1)||phi_0||_{L2}` and `(13)` `||psi||_{L2} <= b0(||phi_0||_{L2} + |mu_0|)`:
  these are (10), (11) with `A = 1`, valid at `lambda = 1`; the `b0` from `A <= b0` and the `b0` from `A >=
  1/b0` each drop to `1`.

### 1.5 Herman 9.4: formula (14), lambda-free (shown)

Combine (10) and (11), with `p0 = ||phi_0||_{L2}`, `m = |mu_0|`:

    ||psi|| <= b0 (p0 + m b0) <= b0 (p0 + l0 b0^2 (l0 b0 - 1) p0 b0) = b0 p0 (1 + l0 b0^3 (l0 b0 - 1)),

machine-checked (`mu0_bound_general_lambda_gives_the_14_factor`). Then (8) and (9) give `p0 <= Q b0 ||Dn||
/(4 pi (1 + a_-) r gamma)`, so

    ||psi|| <= [ b0^2 (1 + l0 b0^3 (l0 b0 - 1)) Q / (4 pi (1 + a_-) r) ] gamma^{-1} ||Dn||,

which is **(14)**. Machine-checked (`c1_14_assembly`). Every ingredient, (8), (9), (10), (11), holds for
**every** `lambda`.

### 1.6 Herman 9.4: formula (15), lambda = 1 (shown)

At `lambda = 1`, combine (12) and (13) with `A = 1`:

    ||psi|| <= b0 (p0 + m) <= b0 (p0 + l0 b0 (l0 b0 - 1) p0) = b0 p0 (1 + l0 b0 (l0 b0 - 1)),

machine-checked (`mu0_bound_lambda_one_gives_the_15_factor`). With 8.3, `p0 <= Q b0 ||Dn||/(8 pi r gamma)`, so

    ||psi|| <= [ b0^2 (1 + b0 l0 (b0 l0 - 1)) Q / (8 pi r) ] gamma^{-1} ||Dn||,

which is **(15)**. Machine-checked (`c1_15_assembly`). The front constants agree at `a_- = 1`:
`1/(4 pi (1 + 1) r) = 1/(8 pi r)`, the value of 8.2's constant at `lambda = 1` (8.3); machine-checked
(`front_constant_of_15_is_that_of_14_at_a_minus_one`).

Also `b0 <= e^{z/s}` with `z = (1/gamma)||D^2 Log a||`, `s = 16 pi sqrt 3 r`: from `Log b = -phi` of 8.4,
`||D Log b|| <= (1/(8 pi r gamma))||D^2 Log a|| = z/(8 pi r)` (8.3, `k = 2`), and `||Log b||_{C^0} <=
(1/(2 sqrt 3))||D Log b||` (section 2.2), whose product of constants is `(1/(2 sqrt 3))(1/(8 pi r)) = 1/s`;
machine-checked (`b0_exponential_identity`). This is remark 9.5 (4).

### 1.7 Why (14) needs no `lambda = 1` (shown)

Two facts, both proved above:

- **`A in [1/b0, b0]` for every `lambda`** (section 1.3, from 9.2's maximum principle and 8.4). The bounds
  (10), (11) use both ends: `A >= 1/b0` in the denominator of `mu_0`, `A <= b0` in `psi_mu`. At `lambda = 1`,
  `A = 1` satisfies `1/b0 <= 1 <= b0`, so the `lambda = 1` case is a case of (10), (11).
- **The constant of (8) is uniform in `lambda`** (section 1.1: 8.2's `1/(4 pi (1 + lambda_-) r gamma)` holds
  for all `lambda >= lambda_- = a_-`).

So (14) is available at every datum `(a, n)`. The sharper (15) needs `A = 1`, i.e. `lambda = 1`, i.e. `int Log
a d theta = 0`. This is the obstruction of section 0.

### 1.8 Herman 9.6: `d(a)` and (16)-(21) (shown)

9.6 sets `l0 = e^{||Log l||_{C^0}}`, `a_- = min a > 0`, `C1(a) = C1(1, a)`, and

    d(a) = ( (l0 - 1)/2 + 1/sqrt 3 ) C1(a) gamma^{-1} ||D^2 a||_{L2}.

*The theorem:* if `d(a) < 1`, then for every `n in W^{2,2}` with `int n d theta = 0` there is a unique
`(v, psi) in R x W^{1,2}` with `int psi d sigma = 0` and `psi - a psi o R_alpha = n + v`, and

    (16)   ||D psi||_{L2} <= C1(a)/(1 - d(a)) gamma^{-1} ||D^2 n||_{L2},
    (17)   ||psi||_{C^0} <= (1/2) ||D psi||_{L2},
    (18)   |v| <= cste ||Dn||_{L2}.

*Proof, for `a, n in C^infty`.* By remark 9.5 (5) the solution of (1) is `C^infty` when `(a, n)` is, so it may
be differentiated. Differentiating (1):

    D psi - a (D psi o R_alpha) = A_1 + v_0',   v_0' = int Da . (psi o R_alpha) d theta,
    A_1 = D n + Da . (psi o R_alpha) - v_0'.

The left side is the same operator `L_{alpha,lambda}`, so this has the form (1) with datum `A_1`; and

    int A_1 d theta = int Dn + int Da . (psi o R_alpha) d theta - v_0' = 0 + v_0' - v_0' = 0,

so `A_1 in W^{1,2}_0` is admissible as a datum of 9.3. Applying 9.3's estimate **(2)** to `A_1` gives

    (19)   ||D psi||_{L2} <= C1(a) gamma^{-1} ||D A_1||_{L2},
           D A_1 = D^2 n + D^2 a . (psi o R_alpha) + Da . (D psi o R_alpha),

since `v_0'` is a constant; and hence `||D A_1||_{L2} <= ||D^2 n||_{L2} + ||D^2 a||_{L2} ||psi||_{C^0} +
||Da||_{C^0} ||D psi||_{L2}` (Cauchy-Schwarz), which is the bracket of (19).

**This is where the printed line (19) is applied, and it is not a join.** The source's sentence is "De
l'inégalité 9.3, (2) et du fait que `int_0^1 D psi(theta) d theta = 0`, on déduit (19)". Estimate (2) of 9.3 is
stated for an arbitrary probability measure `d sigma = l(theta) d theta`, with the constant `C_1(l_0, a)`. Take
`l = 1`: the Lebesgue measure is a probability measure with `l_0 = e^{||Log 1||_{C^0}} = 1`, so (2) at `l = 1`
gives the constant `C_1(1, a)`, which *is* 9.6's `C1(a)` by its opening definition `C1(a) = C1(1, a)`. The
differentiated equation has the form (1) with datum `A_1 in W^{1,2}_0`, and its unknown `D psi` is
Lebesgue-normalised: `int D psi d theta = 0` automatically. So (19) *is* (2) at `l = 1`. The previous version of
this leaf recorded this same step as the read join `J19`; it is dissolved here, because the source's definition
`C1(a) = C1(1, a)` is exactly the choice `l = 1`, and the normalisation `int D psi d theta = 0` is the
hypothesis of (2) at that choice. Nothing is assumed.

Since `int psi d sigma = 0` with `l > 0`, `psi` takes both signs and vanishes somewhere, so by section 2.2

    (20)   ||psi||_{C^0} <= (1/2) ||D psi||_{L2}.

Improving this when `l0 - 1` is small: `int psi d theta = int (1 - l) psi d theta` (as `int psi d sigma = int
psi l d theta = 0`), so `|int psi d theta| <= (l0 - 1) ||psi||_{C^0}`, and by (20)
`|int psi d theta| <= ((l0 - 1)/2)||D psi||_{L2}`. Moreover `psi - int psi d theta` has mean zero, so the
mean-zero Poincaré bound (section 2.2) gives `||psi - int psi d theta||_{C^0} <= (1/(2 sqrt 3))||D psi||_{L2}`.
Adding the two:

    (21)   ||psi||_{C^0} <= ( (l0 - 1)/2 + 1/(2 sqrt 3) ) ||D psi||_{L2}.

Machine-checked (`poincare_20_to_21`). The two Poincaré inputs differ and both are used: the `1/(2 sqrt 3)`
bound is for the mean-zero `psi - int psi d theta`, the `(l0 - 1)/2` term is the bound (20) for the
unnormalised `psi`. Also `||Da||_{C^0} <= (1/(2 sqrt 3))||D^2 a||_{L2}` (section 2.2). Inserting (21) and this
into (19):

    ||D psi|| <= C1(a) gamma^{-1} ||D^2 n|| + d(a) ||D psi||,
    d(a) = ( (l0 - 1)/2 + 1/(2 sqrt 3) + 1/(2 sqrt 3) ) C1(a) gamma^{-1} ||D^2 a||
         = ( (l0 - 1)/2 + 1/sqrt 3 ) C1(a) gamma^{-1} ||D^2 a||,

i.e. `||D psi|| (1 - d(a)) <= C1(a) gamma^{-1} ||D^2 n||`, which is (16) after dividing by `1 - d(a)`. The
companion (18) is `|v| <= cste ||Dn||_{L2}`, from `v = v_0 + (1 - lambda) mu_0` (section 1.4) with (7) and (10).
Machine-checked (`d_of_a_assembly_of_9_6`, `divide_out_gives_16`). `square` (smooth case)

### 1.9 Herman 9.6: the density passage to W^{2,2} (shown)

Let `a, n in W^{2,2}` with `int n d theta = 0` and `d(a) < 1`. Choose positive smooth `a~_j -> a` and
smooth `n~_j -> n` in `W^{2,2}`; put `n_j = n~_j - int n~_j`, so `int n_j = 0`. If `int Log a = 0`, put
`a_j = exp(-c_j) a~_j`, where `c_j = int Log a~_j -> 0`; otherwise put `a_j = a~_j`. Thus `a_j -> a` in
`W^{2,2}`, `a_j > 0`, and `int Log a_j = 0` whenever `int Log a = 0`, preserving the formula used in (15).
The 8.3 factorization estimate on the convergent `Log a_j` gives uniform factor constants and uniform factor convergence; hence `C1(a_j) -> C1(a)`. For large `j`, `d(a_j) < 1`. Apply (16) with
`K = sup_j C1(a_j)/(1 - d(a_j)) gamma^{-1} ||D^2 n_j||_{L2} < infinity`, so `||D psi_j||_{L2} <= K`, and by (17) `||psi_j||_{L2} <= (1/2)K`. So `psi_j` is bounded in `W^{1,2}`. By **S4**, extract a
subsequence converging uniformly and weakly in `W^{1,2}`; its uniform limit is `psi`, with weak derivative
`D psi`. The `v_j` are bounded by (18), so a further subsequence `v_j -> nu`. Passing to the limit gives
`psi - a (psi o R_alpha) = n + nu`, with `int psi d sigma = 0` by continuity. Weak lower semicontinuity and
convergence of the constants give `||D psi|| <= liminf ||D psi_j|| <= C1(a)/(1 - d(a)) gamma^{-1} ||D^2 n||`,
which is (16) for `(a,n)`; (17), (18) follow the same way. `square`

### 1.10 Remark 9.7 (shown)

Using (20), `||psi||_{C^0} <= (1/2)||D psi||`, in place of (21) in (19) gives

    d~(a) = ( 1/2 + 1/(2 sqrt 3) ) C1(a) gamma^{-1} ||D^2 a||_{L2},

machine-checked (`remark_9_7_d_tilde_assembly`).

## 2. The two quoted facts, and the two derived facts

### 2.1 The small-divisor estimate S3 (proved here; matches the source)

**Claim.** Let `alpha` be irrational with `||k alpha|| >= gamma/k` for every `k >= 1`, where `||.||` is the
distance to the nearest integer, and let `r = sin(pi ||alpha||)/(2 ||alpha||)`. Then for every integer
`n != 0`, `sin(pi ||n alpha||) >= 2 r gamma/|n|`.

*Proof.* First `||alpha|| >= gamma` (the constant-type hypothesis at `k = 1`), and `r >= 1` because
`t -> sin(pi t)/(2t)` is decreasing on `[0, 1/2]` and equals `1` at `t = 1/2`. Also `||n alpha|| >= gamma/|n|`.

- If `||n alpha|| <= ||alpha||`: since `t -> sin(pi t)/(2t)` is decreasing on `[0, 1/2]`,
  `sin(pi ||n alpha||) = 2 ||n alpha|| . [sin(pi ||n alpha||)/(2 ||n alpha||)] >= 2 ||n alpha|| r >=
  2 r gamma/|n|`.
- If `||n alpha|| >= ||alpha||`: since `t -> sin(pi t)` is increasing on `[0, 1/2]`,
  `sin(pi ||n alpha||) >= sin(pi ||alpha||) = 2 ||alpha|| r >= 2 gamma r >= 2 r gamma/|n|` (as `|n| >= 1`).

Both cases give the claim. `square`

This is exactly the source's proof on book p.151 (PDF p.152): "Si `||n alpha|| <= ||alpha||`, alors `sin(pi ||n
alpha||) >= 2 r ||n alpha|| >= 2 r gamma/|n|`, et si `||n alpha|| >= ||alpha||`, alors `sin(pi ||n alpha||)
>= sin(pi ||alpha||) >= 2 r gamma >= 2 r gamma/|n|`". The two skeletons are machine-checked
(`small_divisor_case_short`, `small_divisor_case_long`).

### 2.2 The 1-D Sobolev/Poincaré constants S2 (derived from S1 + Cauchy-Schwarz + zeta(2))

**Claim.** For `f in W^{1,2}(T)`: (a) if `int f = 0` then `||f||_{C^0} <= (1/(2 sqrt 3))||Df||_{L2}`; (b) if `f`
vanishes somewhere then `||f||_{C^0} <= (1/2)||Df||_{L2}`; (c) if `int f = 0` then `||f||_{L2} <= (1/(2 pi))
||Df||_{L2}`. Hence `||Da||_{C^0} <= (1/(2 sqrt 3))||D^2 a||_{L2}` for `a in W^{2,2}`.

*Proof.* Write `f = sum_{n != 0} f_n e_n` (by S1).
(a) `||f||_{C^0} <= sum_{n != 0} |f_n| <= (sum |f_n|^2 (2 pi n)^2)^{1/2} (sum_{n != 0} (2 pi n)^{-2})^{1/2}` by
Cauchy-Schwarz `= ||Df||_{L2} (2 zeta(2)/(4 pi^2))^{1/2} = ||Df||_{L2} (zeta(2)/(2 pi^2))^{1/2} = ||Df||_{L2}
/(2 sqrt 3)`, since `zeta(2)/(2 pi^2) = (pi^2/6)/(2 pi^2) = 1/12`.
(b) Suppose `f(theta_0) = 0`. On the period `[theta_0, theta_0 + 1]`, `f` vanishes at both ends. Let
`theta_m` be a point where `|f|` attains its maximum `h`. Then `h = |int_{theta_0}^{theta_m} Df| <=
sqrt(theta_m - theta_0) ||Df||_{L2([theta_0, theta_m])}` and `h = |int_{theta_m}^{theta_0 + 1} Df| <=
sqrt(theta_0 + 1 - theta_m) ||Df||_{L2([theta_m, theta_0+1])}` by Cauchy-Schwarz. Squaring and adding,
`h^2/(s(1 - s)) <= ||Df||_{L2}^2` with `s = theta_m - theta_0 in [0, 1]`; since `s(1 - s) <= 1/4`, this gives
`4 h^2 <= ||Df||_{L2}^2`, i.e. `h <= (1/2)||Df||_{L2}`. (The constant is sharp, attained by the tent of height
`1/2` on one period; machine-checked skeleton `curves_vanishing_somewhere_poincare_constant`.)
(c) `||f||_{L2}^2 = sum_{n != 0} |f_n|^2 <= (1/(2 pi)^2) sum_{n != 0} |f_n|^2 (2 pi n)^2 = (1/(2 pi)^2)
||Df||_{L2}^2`, by S1. Finally `Da` has `int Da d theta = 0`, so (a) with `f = Da` gives `||Da||_{C^0} <=
(1/(2 sqrt 3))||D^2 a||_{L2}`. `square`

The only facts used are S1 (Parseval, for (a) and (c)), Cauchy-Schwarz (for (a), (b), (c)), and `zeta(2) =
pi^2/6`. (a), (c) are also the source's constants on book pp.133-135 (read as statements in the previous
version; re-derived here). (a) is what supplies the constants `1/(2 sqrt 3)` of (9), (21) and the `||Da||_{C^0}`
bound of 9.6; (b) is exactly (20); (c) is the `1/(2 pi)` of (9).

### 2.3 The two facts still quoted

- **S1.** The trigonometric system `{e^{2 i pi n theta}}` is an orthonormal basis of `L^2(T)`: Parseval
  `||f||^2 = sum |f_n|^2`, and the coefficientwise action of `f -> f o R_alpha`. Used in 1.1, 1.4, 2.2.
  **Quoted** (standard; it is the ambient Hilbert-space theorem on which every Fourier estimate here rests).
- **S4.** Bounded sets in `W^{1,2}(T)` are precompact in `C^0(T)` (Morrey/Rellich, via Arzelà-Ascoli and the
  Hölder-`1/2` bound `|f(theta) - f(phi)| <= |theta - phi|^{1/2} ||Df||_{L2}`) and weakly sequentially
  precompact in `W^{1,2}(T)`; strong `W^{2,2}` convergence implies uniform convergence. Used in 1.9. **Quoted**.

## 3. Joins made by reading

- **S1 and S4.** Fourier Parseval/completeness, Rellich compactness in `C^0(T)`, and weak sequential compactness
  in `W^{1,2}(T)` (section 2.3), quoted and standard.
- **Elementary analysis.** Cauchy-Schwarz and `zeta(2) = pi^2/6`, quoted and standard; used in section 2.2.
- **P.** The printed statements of 8.2/8.3, 8.4, 9.2, 9.3 (1)/(2), 9.4 (14)/(15), 9.6 (16)-(21), 9.7, read as
  page images and **re-derived** in section 1. The source's one use of (2) at `l = 1` in the printed line (19)
  (the previous `J19`) is re-derived in 1.8, so no Herman-specific step remains a read join.
- **F.** The Markoff constant `gamma = (3 - sqrt 5)/2` and the numerical rows and thresholds of 11.11, read from
  the two sibling leaves cited above, not re-derived here.

## 4. Named `sorry` (the program lists exactly these two)

1. `fourier_parseval_and_completeness` — S1.
2. `rellich_compactness` — S4.

Each names the step it stands for. S3 is now proved (section 2.1) and S2 is now derived from S1 (section 2.2),
so neither is any longer an independent quoted fact; the previous version's four quoted facts have become two.

## 5. What is NOT claimed

- **No optimality** of `C1` (remark 9.5 (6)).
- **No use of (15) off `lambda = 1`.** This leaf shows (14) is lambda-free and (15) is not, and that the
  difference is exactly the hypothesis `int Log a d theta = 0`.
- **No re-derivation of the numeric row A.2** of table 11.11, nor of `5/16`, `29/80`. Those are read from the
  sibling leaves; this leaf supplies the mechanism that decides which row is licensed. **Parent consequence
  carried:** `5.8/0.081` and `29/80` are not licensed (they use (15)); the licensed lambda-free pair is `(5,
  0.154)` at threshold `5 Gamma^2 = 5/16`, which is the stronger demand (`5/16 < 29/80`). H4/H43 must cite
  `5/16` unless the hypothesis `int Log a d theta = 0` (statement L) is proved along the whole Schauder set.
- **No claim about the real three-body return map.** This is the abstract Herman constant.
- **No strict closure.** Under the repo rule a quoted textbook fact is itself a read join. S1 and S4 are quoted,
  so the argument is an implication from them; and no second agent has checked the whole argument. `status =
  proved-conditional`, `strict_closed = false`.

## 6. Checks

    uv run chemlean three_bodies/leaves/h4-k6-herman-read-9-3-9-6-c1.chem.py
    -> not finished (23 theorems; resting 2 on sorry, 21 on assumptions)

    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-read-9-3-9-6-c1.chem.py
    -> lists exactly the two foundational-fact sorries of section 4.

Source verification: rendered `AST_1986__144__1_0.pdf` pages (book) 150-162 at 200 dpi with `pdftoppm` and read
the images directly: 8.2 and its proof (book pp.151-152), 8.3 (book p.152), 9.3 (book pp.155-157), 9.4 (14) and
(15) (book pp.158-159), 9.5 (book p.159), 9.6 including (19)-(21) (book pp.159-161), 9.7 (book p.162). All
transcriptions in this leaf match the printed pages (PDF page = book page + 1).

The recovery re-read PDF pages 151-163, completed the `lambda = 1` uniqueness case, and made the weak density
limit explicit. No `sorry` was replaced by cases; no float run is used as proof. Ruff and formatting pass on the
owned program; pytest passes (852 tests). The general theorem's `--sorries` lists only `what_is_left_is_open`
(line 328). Repository-wide Ruff and formatting still fail on unrelated pre-existing files, which were not edited.
Only this leaf's two files were written by this repair; nothing was committed.
