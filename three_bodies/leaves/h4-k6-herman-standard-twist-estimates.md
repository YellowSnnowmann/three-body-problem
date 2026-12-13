# h4-k6-herman-standard-twist-estimates: the exact twist chart and its C^{4+beta} budget

Leaf of the **k6-herman** core, in the strategy "explicit fiberwise Darboux flattening followed by
standard exact-twist KAM". It is node **(B)** of the five-leaf family of
[h4-k6-herman-darboux-smallness](h4-k6-herman-darboux-smallness.md): the flattening is
[h4-k6-herman-fiber-darboux](h4-k6-herman-fiber-darboux.md) (A), the KAM theorem is
[h4-k6-herman-moser-complete-proof](h4-k6-herman-moser-complete-proof.md) (C), exactness is
[h4-k6-herman-geometric-exactness](h4-k6-herman-geometric-exactness.md), and the transport to the
section is [h4-k6-herman-darboux-transport](h4-k6-herman-darboux-transport.md). Program:
[h4-k6-herman-standard-twist-estimates.chem.py](h4-k6-herman-standard-twist-estimates.chem.py).

**Status: reduced.** The differential geometry of this leaf — the flattened chart, the twist and its
exact `nu`-scaling, the zero-on-every-circle step — is shown and proved, with the scalar
arithmetic checked. The C^{4+beta} smallness is *reduced* to the three named open inputs `FZQ`,
`RD5`, `SUP_lam` common to the family, and to one exponential inequality. Two claims in the prompt
are **false as stated** and are corrected here (section 2 and section 5). The KAM step is the
sibling (C), quoted at statement level. **Strictly closed: no.**

## What this leaf adds, and two corrections

1. **The twist is computed exactly, and it is not `O(1)` (correction C1).** In the flattened chart
   `(lambda, y)` with `y = A(lambda, x) = int a~ dx` (the normalized density `a~ = 1+e` of
   fiber-darboux section 6), the frequency is `Omega(y) = <r>` and
   `Omega'(y) = (d_x Omega^)/(nu a~)`, `nu = p^3 d^{3/2}`, `a~ in [alpha, beta]`. So
   `|Omega'| = Theta(nu^{-1}) = Theta(p^{-3} d^{-3/2})`, **not** `O(1)` and not `d`-free (section
   2). The assembly's `(b1)` `|d_x Omega^| >= 3G/112 > 0` is the derivative of the *scaled profile*
   `Omega^`, a different, `d`-free object; it is the correct **ingredient**, and the twist is
   `(d_x Omega^)/(nu a~)`. The prompt's "makes the twist `O(1)`" is false.
2. **Why that still works, and where it feeds the budget (correction C2).** The sibling theorem M of
   [h4-k6-herman-moser-complete-proof](h4-k6-herman-moser-complete-proof.md) needs
   `tau_0 <= Omega' <= M` with `M` a constant and smallness threshold `eps_0 = eps_0(gamma, tau_0,
   M, ...)`. The twist bound is `M = Theta(nu^{-1})`, which on `d >= exp(-a/p^3)` is as large as
   `exp((3/2) a/p^3)`, so `eps_0` shrinks like `exp(-O(a/p^3))`. This is exactly why the smallness
   condition is the nontrivial exponential inequality `b0 > a(B + 3/2 + q_D)` (section 4), with
   `q_D` the Darboux loss. In the **normalized** chart `q_D = 0` (the flat chart `dy/dx = a~ in
   [alpha, beta]` is `d`-free), matching section 9 of the assembly; in the **raw** chart `q_D =
   (5/2)(4+beta)`. The route's `d`-uniformity hinges on doing the flattening in the normalized
   chart — this leaf's twist computation is where that shows up.

## Joins by reading, and sources

**Read** means opened and followed in this worktree; **quoted** means repeated; **not read** means
nothing rests on it beyond the named join.

* **(A) flattening.** [h4-k6-herman-fiber-darboux](h4-k6-herman-fiber-darboux.md) sections 1 to 6
  (**read in full**). Used: `omega|_M = c_d a~ dx ^ dlambda`, `c_d = 2 pi p^2 d`, `a~ = 1+e in
  [alpha, beta]` `d`-free, `y = A(lambda, x) = int_{x_0}^x a~ ds`, the wedge identity `omega~ =
  dA ^ dlambda`, and `d_y X = 1/a~ in [1/beta, 1/alpha]`. Its joins J1 (density) and J2 (exponentially
  small remainder) are **read**, not re-derived; its `d`-uniformity is **FZQ** below.
* **(C) the KAM theorem.** [h4-k6-herman-moser-complete-proof](h4-k6-herman-moser-complete-proof.md)
  sections 2 and 3 (**read**). Theorem M: an exact symplectic embedding `(lambda,I) -> (lambda +
  alpha + Omega(I) + P, I + Q)` with `tau_0 <= Omega' <= M` and `||P||_{C^k} + ||Q||_{C^k} <= eps_0 =
  eps_0(gamma, tau_0, M, a, b, k)` has an essential `C^2` invariant graph. Its **statement** is read
  from Liu-Wang, arXiv:2502.10969v3; its **proof is not read**. Named `sorry`.
* **EXACT.** [h4-k6-herman-geometric-exactness](h4-k6-herman-geometric-exactness.md) (head and
  section 1, **read**; full body in part). Zero flux of the return on the band, from the orbit-segment
  geometry (the slice vector keeps a nonzero part perpendicular to `L`), **not** from a flux-quantum
  comparison. This is the exactness the prompt requires to come from the geometric segment argument.
* **ZERO.** The zero-on-every-circle lemma of
  [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) section 6.2 (**read in full**).
* **FZQ, RD5, SUP_lam.** [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) section 11
  (**read**): the `d`-uniform density bound `0 < 1+e <= 2`; the scaled drift bounded in `C^5`,
  `sup|tau^| <= 1/2`, `sup|d_x^k tau^| <= K`, `k = 1..5`; and
  `||d_lam tau^||_{C^3} + ||b^||_{C^5} <= C_R (p d)^{-B} exp(-b0/p^3)` with `b0, B, C_R` **not
  extracted** (note 185 (6), **read in part**). Named `sorry`.
* Textbook, from memory, not looked up: the fiber integral's wedge identity, the mean value theorem
  and the one-variable inverse function theorem, Leibniz and Faa di Bruno, Poincare exactness. No
  float run is used.

## 0. The statement (item (B) of the assembly)

Fix unequal inner masses and the mass data of note 183. `0 < p <= p0`, `0 < d <= d0 <= 1`,
`nu = p^3 d^{3/2}`, band `x = t/d in [2,5]`. On the invariant graph `M` the induced form is
`omega|_M = c_d a~ dx ^ dlambda`, `c_d = 2 pi p^2 d`, `a~ = 1+e in [alpha, beta]`.

**Lemma (the target).** After the rescaling `x = t/d`, `W^ = d^{3/2} p^3 omega~`, `tau^ = tau/d`, and
the flattening `y = A(lambda, x)`, the exact map `G~` on the flattened band has, uniformly in `d` on
`exp(-a/p^3) <= d <= d0`:

* `(b1')` **twist**: `|Omega'(y)| = |d_x Omega^|/(nu a~)`, `d`-free positive lower bound
  `>= m_app/(beta nu) > 0`;
* `(b2')` **smallness**: `||G~ - T||_{C^{4+beta}} <= C_D (p d)^{-B} exp(-b0/p^3)`, `d`-free;
* `(b3')` **domain/image**: the flattened strip covers `2 < x < 5`;
* `(b4')` **exactness**: `G~^* (dy ^ dlambda) = dy ^ dlambda`.

The proof below gives `(b1')`, `(b3')`, `(b4')` and reduces `(b2')` to `FZQ, RD5, SUP_lam`.

## 1. The flattened chart is exact and the map is a standard twist map

By fiber-darboux (A) section 1, `omega~ = a~ dx ^ dlambda = d(A dlambda) = dA ^ dlambda`, so
`(lambda, y) = (lambda, A(lambda, x))` is a global Darboux chart of the cylinder in which the form
is the standard `dy ^ dlambda`. `d_y X = 1/a~ in [1/beta, 1/alpha]` (A, section 3), and the fixed
action interval of (A) section 4 is `[-alpha rho_0, alpha rho_0]`, independent of `lambda` and `d`:
the strip does not collapse. The return map `Phi` preserves `omega~` and, by EXACT (zero flux), is
**exact**: `Phi^* theta - theta = dW` for a single-valued `W`. Hence `G~ = ` the map in `(lambda, y)`
is a standard exact area-preserving diffeomorphism of the annulus. This proves `(b3')` and `(b4')`;
they are `(A)` and `EXACT`, restated.

The map in the `(lambda, r)` chart of h43 is `(lambda + gamma0 + r, r + phi)` with **twist exactly
1**, `r = omega~ - n - gamma0`, `dr/dt = p^{-3}(d_t Omega^ + o(1))/...`. That "twist 1" is a
statement about the **`r`-coordinate**, which is **not** a Darboux coordinate (the form `dlambda ^ dr`
is not invariant; the invariant form is `rho dlambda ^ dr`). The twist of the **standard** chart is
the subject of section 2, and it is not 1.

## 2. The twist w.r.t. the action: exact computation (correction C1)

Write the map in the flattened chart as `(lambda, y) -> (lambda + gamma0 + Omega(y) + P, y + Q)`, with
`Omega(y) = <r>(lambda, y)` the `lambda`-mean of the frequency increment and `P = r - <r>`.

**Lemma 2.** With `d_x Omega^` the derivative of the scaled profile,
`dr/dx = (d_x Omega^ + o(1))/nu`, and `dy/dx = a~ in [alpha, beta]`, one has exactly

    Omega'(y) = Omega_x / (nu a~),        Omega_x := d_x Omega^.                       (2.1)

So, with `m_app := min_{[2,5]} |Omega_x| > 3G/112` (join) and `a~ <= beta`,

    m_app / (beta nu)  <=  |Omega'(y)|  <=  M_app / (alpha nu),   M_app := max|Omega_x|.   (2.2)

In particular `|Omega'| = Theta(nu^{-1}) = Theta(p^{-3} d^{-3/2})`: positive, but large, and **not**
`O(1)`.

*Proof.* `r = W^/nu - n - gamma0` and `lambda_+ = lambda + gamma0 + r`, so the frequency increment is
`r`; `d r/dx = (dW^/dx)/nu = (Omega_x + o(1))/nu` (join: fiber-darboux J2 splits `W^ = a^ + b^`, the
`lambda`-mean `a^` has `d_x a^ = Omega_x + o(1)`). By the chain rule `dr/dy = (dr/dx)(dx/dy) =
(Omega_x/nu)/a~ = Omega_x/(nu a~)`. The `lambda`-mean `<r>` has the same `y`-derivative at leading
order (the `lambda`-dependent part `b^/nu` contributes `O(eps/nu)`, absorbed in `o(1)` and handled in
section 4). QED.

**Correction C1.** The prompt's "the chosen action scale makes the twist `O(1)`" is **false**. The
assembly's `(b1)`, `|d_x Omega^| >= 3G/112`, is `d`-free and correct, but it is the derivative of the
**scaled profile** `Omega^`, not the twist: the twist is `(d_x Omega^)/(nu a~)`, `Theta(nu^{-1})`.
Confirming scale: h4-k2-graph-centered-twist proves the centred-chart twist is `omega0 ~ p^{-3}
d^{-3/2}`, the same `nu`-scale; the "twist exactly 1" of h43 is in the non-Darboux `r`-chart.

**Consequence.** The twist is bounded below by `m_app/(beta nu) > 0`, so the twist hypothesis
`Omega' >= tau_0` of theorem M holds with `tau_0 = m_app/(beta nu)`. But `|Omega'| <= M` with `M =
M_app/(alpha nu) = Theta(nu^{-1})`, and on `d >= exp(-a/p^3)` this is `exp(Theta(a/p^3))`, so the
theorem's `eps_0(gamma, tau_0, M, ...)` shrinks like `exp(-O(a/p^3))`. This is the reason the budget
of section 4 is a genuine exponential inequality and not automatic.

## 3. Zero flux puts a zero of the radial increment on every circle

**Lemma 3.** Under FZQ, `sup|tau^| <= 1/2` (RD5) and `4 p^3 < s`, the radial increment `Q(lambda, y)`
has, for every fixed `y`, a zero in `lambda`, and

    sup |Q|  <=  (1/2) sup |d_lambda Q|.                                                (3.1)

*Proof.* The zero-on-every-circle lemma (d-uniformity section 6.2, read): a `1`-periodic function
with a zero and slope at most `L` is at most `L/2`. The flattening preserves `lambda`, so
`d_lambda Q = d_lambda(c_d [A_+ - A])`; the chain rule (SPLIT, section 4) bounds it by the same
`d_lambda tau^, b^` inputs. QED. This is the `C^0` control that Herman's hypothesis (3.54) omits; it
is supplied here by flux zero, not assumed.

## 4. C^{4+beta} smallness: reduction to FZQ, RD5, SUP_lam

### 4.1 The perturbation

`P = r - <r> = b^/nu` (the `lambda`-dependent part of the frequency), and `Q = y_+ - y` is controlled
by exactness (Lemma 3(b4')). With `||b^||_{C^0} <= C_R (p d)^{-B} exp(-b0/p^3)` (SUP_lam),

    ||P||_{C^0} = nu^{-1} ||b^||_{C^0} <= C_R p^{-(3+B)} d^{-(3/2+B)} exp(-b0/p^3).       (4.1)

With `d >= exp(-a/p^3)` this is at most `C_R p^{-(3+B)} exp(-(b0 - a(B+3/2))/p^3)`, below any
prescribed `eps_0` once `b0 > a(B+3/2)` and `p <= p0` (the program checks the exponent). This is the
family's exponential-range condition.

### 4.2 Q, and the derivative loss

`Q = c_d (A_+ - A)` in the `(lambda, y)` chart. By exactness `A_+ - A = ` the mean-free `y`-increment,
of size `O(eps)` (`eps` the normal-form remainder), so `||Q||_{C^0} = O(exp(-b0/p^3))`, `d`-free at
leading order.

For `C^{4+beta}` we differentiate. In the **normalized** chart `dy/dx = a~ in [alpha, beta]`, so
`d/dy = a~^{-1} d/dx` costs the `d`-free factor `1/alpha`. Hence

    ||P||_{C^{4+beta}} + ||Q||_{C^{4+beta}}  <=  C_D (p d)^{-B} exp(-b0/p^3) d^{-q_D},   q_D = 0.  (4.2)

In the **raw** chart `omega|_M = c_d a~ dx ^ dlambda` the action `y_raw = c_d A` has
`dy_raw/dx = c_d a~ = 2 pi p^2 d a~`, so `d/dy_raw = (c_d a~)^{-1} d/dx` costs `(p^2 d)^{-1}` per
derivative, and

    q_D = (5/2)(4+beta)   (raw chart),      q_D = 0   (normalized chart).                (4.3)

This matches the assembly's section 9 (`the_unscaled_chart_loses_five_halves_per_derivative` there).

### 4.3 Assembly (conditional)

**Proposition 4 (given FZQ, RD5, SUP_lam, EXACT, and theorem M).** With the **normalized** flattening
of (A) (so `q_D = 0`) and `b0 > a(B+3/2)`, and `p <= p0`, the map `G~` of section 1 is a standard
exact area-preserving twist map with `m_app/(beta nu) <= |Omega'| <= M_app/(alpha nu)` and
`||G~ - T||_{C^{4+beta}} < eps_0`. By theorem M it has an essential `C^2` invariant graph, which pulls
back through the flattening to an invariant circle of `Phi` in the band. QED-modulo-joins.

The simultaneous `p0` is the assembly's: `p0 = min(1, p_W, p_F, p_T, (c^{k+1}/(Q(k+1)!))^{1/3})`,
`c = b0 - a(B + 3/2 + q_D)`, `Q = C_D/eps_0` (d-uniformity section 8). This leaf supplies the two
lemmas (2.1) and (3.1) that fix the factors of `nu` and the zero-on-circle bound; it does not
re-derive the assembly.

## 5. Consequences of the two corrections

1. **C1.** The twist is `Theta(nu^{-1})`, not `O(1)`/`d`-free. The twist hypothesis of theorem M
   holds with `tau_0 = m_app/(beta nu)`, and the upper bound `M = M_app/(alpha nu)` is exponentially
   large on the range. This does not break the route (a positive lower bound is what the theorem
   needs, and the perturbation is exponentially smaller), but it is why `eps_0` carries an `exp(-O(a/
   p^3))` and why the budget `b0 > a(B+3/2)` is required.
2. **C2.** The Darboux loss is `q_D = 0` **iff** the flattening is done in the normalized chart
   (`dy/dx = a~ in [alpha,beta]`). Done in the raw `t`-chart (`dy/dx = c_d a~ ~ p^2 d`) it is `q_D =
   (5/2)(4+beta) >= 10`, and the budget becomes `b0 > a(B + 23/2 + ...)`, which the `exp(-a/p^3)`
   range cannot always meet. So the route's `d`-uniformity **is** the statement that (A)'s flattening
   is normalized; this leaf's factor count is where that is visible.
3. **The Herman constants are not used.** The route has no translated `mu` and no `(c1, C2)`; the
   disputed `29/80` (round 2) / `5/16` (round 3) do not appear. The smallness is theorem M's absolute
   `eps_0`.

## 6. Named sorries and what closure needs

**Named sorries** (`--sorries`): `input_fiber_darboux_flattening` (sibling (A), read),
`input_moser_ruessmann_theorem` (sibling (C), statement read, proof not), `input_fzq_density_bound`,
`input_rd5_bounded_drift`, `input_sup_lam_ldependent` (the three open inputs),
`input_exact_geometric_segment` (sibling geometric-exactness, read).

**Proved here outright:** Lemma 1 (exact chart, from (A)); Lemma 2 (2.1)-(2.2), the twist value and
its `nu`-scaling, checked by exact arithmetic; Lemma 3 (3.1); the exponent identities of 4.1 to 4.3;
the two corrections C1, C2.

**Strict closure needs:** the three open inputs `FZQ`, `RD5`, `SUP_lam` (with `b0, B, C_R`
extracted); theorem M's proof read; the sibling (A) joins J1, J2 discharged. **No strict closure.**
The verdict is that node (B)'s geometric content is exact, node (B)'s smallness reduces to the same
three inputs as the rest of the family, and the prompt's "twist `O(1)`" and "`d`-free `C^5` bounds
for `Omega`" are false and corrected.

## 7. Checks run

```
uv run chemlean three_bodies/leaves/h4-k6-herman-standard-twist-estimates.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-standard-twist-estimates.chem.py
```

The program checks the density identity, the twist value (2.1) and its bounds (2.2), the `nu`-scaling
exponents, the zero-on-circle bound (3.1), the C^0 and raw/normalized Darboux-loss exponents (4.1) to
(4.3), then names the six sorries. Exact result in the transcript. No float run; the samples are
rationals. `ruff` and the full suite are not run here (final judge). Only this leaf and its program
were written.
