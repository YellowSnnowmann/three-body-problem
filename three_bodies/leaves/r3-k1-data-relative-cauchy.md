# Round 3, K1: Cauchy estimates for psi on the half tube, relative widths

Lemma `r3-k1-data-relative-cauchy`, kind textbook. Serves
`r2-g1-h21-data-exact-weights`, step C (the third `sorry`).
Program: [r3-k1-data-relative-cauchy.chem.py](r3-k1-data-relative-cauchy.chem.py).

**Status: proved-conditional.** Every step is shown by hand from one hypothesis (H, below).
The program checks the arithmetic in exact rationals and names the textbook theorem as
a `sorry`. The statement is true with three corrections of wording (section 5).
Nothing was weakened.

## Joins by reading, and sources

* J1. **H is what the Schwarz lemma gives.** H is the conclusion of
  `r3-k1-data-schwarz-relative-weight` (part 3 and 4; **read**, in this tree), on the tube
  of `r3-k1-data-relative-branch` (program **read**; its `.md` is in this tree, and its
  section 1 gives `sigma = 1/24`, `t* = r0/(20 Rq0)`, `|q_r| <= Rq0`, as used here; only
  its tube definition was checked against this file, not its proof). I take
  from them: the tube `U`, the bound `|psi| <= M |y|^-3`, and `sigma = 1/24`,
  `t* = r0/(20 Rq0)` (the program's values). Hand join: that those two lemmas state this.
  The Schwarz lemma itself is `proved-conditional` on the branch lemma, so this one is too.
* J2. **Cauchy estimate on a polydisc.** `|d^alpha f(z)| <= alpha! sup|f| / r^alpha`.
  Textbook, used by name, **not looked up**. It is the only analytic theorem used.
* J3. **Setting of `Psi`.** `Psi = p^6 psi(q, Y', p^2)` and that `Psi` has no `u` or
  `V'` dependence are the weights leaf `r2-g1-h21-data-exact-weights.md`
  (**read**, sections 3 and 4): `Psi` is a function of `(q, Y, p)` only, and
  `Y' = p^2 Y`.

Sources: the three files above (read). Nothing else. A float run: none.

## 1. Hypothesis H and the tube

* `sigma > 0`, `Rq0 > 0`, `r0 > 0`, `t* > 0` constants; `M > 0`.
* A **centre** is a pair `(q_r, y)` of real vectors with `y` in the real outer set, so
  `|y| >= r0`.
* `U` = all `(q, Y', t)` with `|q - q_r| <= sigma Rq0`, `|Y' - y| <= sigma |y|`,
  `|t| <= t*`, for some centre. Norms are Hermitian norms on `C^3`.
* H: `psi` is holomorphic on `U` (on an open neighbourhood, as in the Schwarz lemma), and
  `|psi(q, Y', t)| <= M |y|^-3` at every point of `U`, where `y` is any centre for it.
* `U'` = all `(q, Y', t)` with `|q - q_r| <= sigma Rq0 / 2`, `|Y' - y| <= sigma |y| / 2`,
  `|t| <= t*/2`, for some centre. (The statement left the `t` range open. `t*/2`
  is what the `p`-derivative needs; see part 3.)

`|y|` below always means the real centre of the point. It is within a factor
`49/48` of `|Y'|`: `|Y'| <= (1 + 1/48)|y|` for `sigma <= 1/24`, so `|y|^-n <= (49/48)^n |Y'|^-n`
and `|Y'|^-n <= (48/47)^n |y|^-n` the other way (on `U'`) (checked in the program for `n <= 6`).
So every bound in `|y|` is a bound in `|Y'|` with constant at most `1.14` for `n <= 6`.

## 2. The claim, as proved

Let `n = |a| + |b| + k`, `kappa = max( 2 sqrt3 / (sigma Rq0), 2 sqrt3 / sigma, 2 / t* )`.

**(i)** For multi-indices `a, b` (in the three coordinates of `q`, `Y'`) and `k >= 0`, at
every point of `U'`:

    | d_q^a d_Y'^b d_t^k psi | <= n! kappa^n  M |y|^(-3-|b|)   [sharper: a! b! k! times the product of radii^-1].

So `C(n) = n! kappa^n` depends on `sigma, Rq0, t*, n` only (no `r0` except through
`t*`; no `M`; no `d`).

**(ii)** `Psi_p := p^6 psi(q, Y', p^2)`. For `|p| <= p* = sqrt(t*)` (no `t` room needed):

    | d_qi Psi | <= (2 sqrt3 / (sigma Rq0)) M |p|^6 |y|^-3,   | d_Y'i Psi | <= (2 sqrt3 / sigma) M |p|^6 |y|^-4,

so the gradients (norm of the three partials) satisfy
`|grad_q Psi| <= 6 M / (sigma Rq0) |p|^6 |y|^-3` and `|grad_Y' Psi| <= 6 M / sigma |p|^6 |y|^-4`.
(`sqrt3 * 2 sqrt3 = 6`.) For `|p| <= p*/sqrt2`:

    | d_p Psi_p | <= 8 M |p|^5 |y|^-3  <=  10 M |p|^5 |y|^-3.

Here `p*` is for `q, Y'` derivatives only on `U'` with `|t| <= t*/2`, so `|p| <= p*/sqrt2` as well
for those; for `(q, Y')` derivatives alone the `t` range may be all of `|t| <= t*`
(`k = 0` uses no `t` room).

**(iii)** `Psi` does not depend on `u` or on `V'`. So `d_u Psi = 0` and `d_V' Psi = 0` on
`C^3` in `V'`, whatever tube is taken in `V'` (section 4).

**(iv)** In `|y|`-free form: `|y| >= r0` gives `|y|^(-3-|b|) <= r0^(-|b|) |y|^-3`. So all
constants are free of `d`. See section 4 on the role of `d`.

## 3. Proof

**Containment (hand).** Take a point `z = (q, Y', t)` in `U'` with centre `(q_r, y)`. Put
radii `rq = sigma Rq0 / (2 sqrt3)`, `rY = sigma |y| / (2 sqrt3)`, `rt = t*/2`, and the closed
polydisc `P(z)` of those radii in the three `q`-coordinates, the three `Y'`-coordinates
and `t`. A point of `P(z)` has `|q'_i - q_i| <= rq`, so `|q' - q| <= sqrt3 rq = sigma Rq0/2`, and
`|q' - q_r| <= sigma Rq0/2 + sigma Rq0/2 = sigma Rq0`. Same for `Y'` about `y`, with
`sigma |y|`. And `|t'| <= t*/2 + t*/2 = t*`. So `P(z)` lies in `U`. (The program checks
`3 (s/(2 sqrt3))^2 = (s/2)^2`.) The reason for `2 sqrt3`: radii `sigma Rq0/2` in each
coordinate would give a displacement `sqrt3 sigma Rq0/2` in norm, which leaves `U`. This is
the first correction of section 5; it costs a factor `sqrt3` per index.

**(i).** On `P(z)` the point has the same centre `(q_r, y)`, so H gives `|psi| <= M |y|^-3`
on all of `P(z)`. J2 gives

    |d^alpha psi(z)| <= alpha! M |y|^-3 / (rq^|a| rY^|b| rt^k)
        = a! b! k! (2 sqrt3 / (sigma Rq0))^|a| (2 sqrt3 / sigma)^|b| (2 / t*)^k  M |y|^(-3-|b|).

The `|y|^-|b|` comes from `rY^-|b| = (2 sqrt3 / sigma)^|b| |y|^-|b|`. Then
`a! b! k! <= n!` (program, exhaustive to 6; in general `n!/(a! b! k!)` is a multinomial
coefficient, an integer `>= 1`), and each factor is at most `kappa`. QED (i).

**(ii), first part.** `Psi_p = p^6 psi(q, Y', p^2)` and `p` enters `psi` only through `t = p^2`,
so `d_qi Psi = p^6 d_qi psi` etc. Take `a = e_i`, `b = 0`, `k = 0`, `|t| = |p|^2 <= t*`,
and the polydisc with `rt = 0`. The bounds follow from (i) with `n = 1`. The gradient in
`C^3` has norm at most `sqrt3` times the largest partial.

**(ii), p-derivative.** With `t = p^2`, `d_p [p^6 psi(q, Y', p^2)] = 6 p^5 psi + 2 p^7 psi_t`
(chain rule; the program checks it on monomials `t^j`). For `|p|^2 <= t*/2` the point is in `U'`.
By (i) with `k = 1`, `n = 1`: `|psi_t| <= (2 / t*) M |y|^-3`. So

    |d_p Psi_p| <= |p|^5 M |y|^-3 (6 + 2 |p|^2 (2/t*)) = |p|^5 M |y|^-3 (6 + 4 |p|^2/t*) <= 8 M |p|^5 |y|^-3,

since `|p|^2 / t* <= 1/2`. `8 <= 10`. The weights leaf wrote `10 M`: it used `t*/2`
as radius and `p*^2 / t*` where `|p|^2/t* <= 1/2` holds. QED.

**(iii).** J3: `Psi = lambda [alpha/|Y + beta q| + ...]` has no `u`, `V'`. QED.

**(iv).** `|y| >= r0` and `|b| >= 0`. QED.

## 4. What `d` does, and what the "physical scaled coordinates" claim needs

The task says that in `(Y', V')`, with `V'` in a relative tube `|V' - v| <= sigma |v|`, all
constants are free of `d`, and `d` enters only through `|y| <= 4 rho K / d`.

* **Free of `d`: shown.** The constants of (i), (ii) are `sigma, Rq0, t*, M, n`, and
  `|y|^-m` is bounded above by `r0^-m` on the real outer set. `r0, Rq0, t*, sigma` are the
  `d`-free numbers of the branch lemma. No upper bound of `|y|` is used in any upper estimate.
* **The upper bound `|y| <= 4 rho K / d` is not needed here.** It would enter only as a
  *lower* bound of `|y|^-m`, `|y|^-m >= (d/(4 rho K))^m`: it says the bound
  `|y|^-3` cannot be improved to a power of `d` in the other direction. It is used if a
  consumer wants a bound in the *physical* coordinate `Y = Y'/p^2`: there
  `|d_Y Psi| = p^2 |d_Y' Psi|`, and `|Y| = |y| / p^2`. I did not take that step.
  I could not read where the task text got `4 rho K / d`: it is from note 183 or
  `h314` (the apocentre bound `p^2 R <= rho K / d`), **not read**. Say `sorry`, hand join.
* **`V'`.** `Psi` is constant in `V'`, so every `V'`-derivative is `0` and the bound holds on all
  of `C^3` in `V'`, hence on any relative tube. A relative tube `|V' - v| <= sigma |v|` is
  degenerate at `v = 0`; it does not matter here because nothing is estimated in `V'`.
  A consumer who needs the tube in `V'` for another function (the flow, not `Psi`) is
  outside this lemma.

## 5. Corrections to the statement as given

1. **Polydisc radii.** "Polydiscs of radii `(sigma Rq0/2, sigma|y|/2, t*/2)`" needs `1/sqrt3`
   in the `q` and `Y'` radii, as the tube is defined with Hermitian norms. Constants only.
   (If the tube is defined with the max-norm of the coordinates, no `sqrt3` is needed.)
2. **`t` range of `U'`.** Must be `|t| <= t*/2` for `k >= 1`; stated here.
3. **`10 M`.** True, and `8 M` is true too. The `|y|^-4` in `Y'` is for the `Y'`-derivative
   only; the `q`-derivative has `|y|^-3`. `|y|` means the real centre; the bounds in `|Y'|`
   cost at most the factor `(49/48)^n`.

## 6. Hand joins and what is not machine-checked

* H and J1: that the Schwarz and branch lemmas give it (and they are conditional themselves).
* J2: the Cauchy estimate on a polydisc, by name.
* Holomorphy of `Psi_p` in `p` (composition with `p -> p^2`), and that `psi` is jointly
  holomorphic on a neighbourhood of `U` (the Schwarz lemma, part 1).
* The origin of `|y| <= 4 rho K / d` (section 4), not read.

Not hidden: `chemlean` has no complex analysis; the program checks the arithmetic only and
shows the three analytic facts as `sorry` (run with `--sorries`).

## 7. What this leaves

The hypothesis `D1` of the induction needs `d_p^m` for `m > 1` and the mixed
`d_p`-with-`q` derivatives: both follow from (i) with larger `n` and the chain rule, no new
idea, not written out here. Whether `U'` suffices for the shrinking-disc scheme (it needs
`N` steps of shrinking, each costing a factor, `kappa` growing like `N`) is the consumer's
count: (i) gives `n! kappa^n` for every `n`, which is the usual Cauchy growth.
