# r2-g1-h21-lie-step-cauchy-weights: Cauchy weights for one Lie step of H21

Round 2, serves G1-H21 (sections 3 and 4 of
[h21-equivariant-normal-form.md](h21-equivariant-normal-form.md)). Kind: textbook.
Program: [r2-g1-h21-lie-step-cauchy-weights.totum.py](r2-g1-h21-lie-step-cauchy-weights.totum.py).

**Status: proved-conditional.** Every analytic step is written out below by hand with explicit
constants. The program checks the exact parts only (section 8); the analytic parts are named
`sorry` there. The statement is true after five corrections (section 1). The corrections change
numbers in the leaf, not its conclusion.

## Joins by reading, and sources

* J1. **Setting.** Tubes, weights, the data `rho B = rho p^2 J'(Y', V')` and the scaled
  bracket come from the h21 leaf (sections 2 to 3), which took them from note 183 section 1 and
  note 185 (1). Not rederived. In particular: `B` depends on the outer variables only, and `J'`
  is `p`-independent with `|J'|, |dJ'| <= C_J` on `T_sigma`, `Y'` away from 0.
* J2. **Cauchy inequality** (section 2): one line, shown here by hand.
* J3. **Picard continuation** (section 5): the standard ODE fact, shown by hand.
* J4. **Taylor with integral remainder**, and `J^J / J! <= e^J` (series for `e^J` has the term
  `J^J / J!`): elementary, shown by hand. The program checks `J^j/j! <= J^J/J!` for `j <= J <= 60`.
* J5. **W3 (the average and the primitive lose no width)** is used as given (note 52 section 2,
  read in the leaf's account). Not touched here.
* J6. **Analyticity in `p`** (rotation by `p(L)`, h21 section 3) is not touched here.
* J7. All gradients and derivatives are in the sup norm of the complex coordinates: tubes
  are `T_sigma = { z : dist_inf(z, D) < sigma }` for a real domain `D`. This is one of two
  readings of "nested complex tubes". The proof uses it. For another norm the constants change.

Sources. Giorgilli; Poeschel; Arnold-Kozlov-Neishtadt: **not read**, not quoted, nothing rests
on them. This is a proof by me from memory. Note 52 sections 2 to 3 proves the same for the same
pair `(H0, rho B)` (read in the leaf's account, not re-read here).

## 1. The statement, corrected

Notation. Variables: inner `(q, u)` in `C^3 x C^3`, scaled outer `(Y', V')` in `C^3 x C^3`.
Standard bracket of two functions in a block `(x, y)`: `<f, g>_(x,y) = sum_i f_{x_i} g_{y_i} - f_{y_i} g_{x_i}`.
The bracket is

    {f, g} = <f, g>_(q,u) + (p/rho) <f, g>_(Y',V'),    ad_G F := {F, G}.

For `F` holomorphic on `T_sigma` put `|F|` = sup of `|F|`, and `|F|'` = sup of the modulus of all 12
first partials, as in the h21 leaf. `F` has **weight `a` with constant `A` on `T`** if both are
`<= A p^a` there.

Standing assumptions: `0 < p <= rho` (so `p/rho <= 1`), `0 < delta <= 1`, `delta <= sigma/(6n)`.
(The last one is a correction, see below.) `J >= 2` is any integer.

**Corrections to the lemma as given to me.**

1. **`p0` is `p`.** The outer factor of the bracket must be the frozen value of the same `p` that
   appears in the weights (h21 step 0). With a fixed constant `p0` in place of `p` (W1) still
   holds, but (W2) is false: the outer field of `rho B` would be `p0 p^2`, not `p^3`.
2. **The outer field of `G` needs no `1/delta`.** The field is `(p/rho) dG`, so it is at most
   `C p^(b+1)/rho`, directly from `|G|' <= C p^b`. The inner field is at most `C p^b`. The `1/delta`
   in the statement is the bound one would get if only `|G|` were known. It is true but wasteful.
   I use the sharp form and call `eps = C max(1, 1/rho) p^b` (the outer one is smaller for `p <= rho`).
3. **The loss is `3 delta` per step, not `2 delta`.** The flow loses `delta` (it lands in
   `T_{sigma-delta}` from `T_{sigma-2delta}`), the `J` brackets lose `delta` in total, and the
   derivative of the remainder loses another `delta` by Cauchy. So the composite `F o Phi_G` has
   weight on `T_{sigma-3delta}`. With `delta <= sigma/(2n)` and `n-6` steps the total loss is
   `3(n-6)sigma/(2n)`, above `sigma/2` for every `n >= 10` (program: checked for `n` from 13 to 400),
   and above `sigma` for `n >= 19` (exactly `sigma` at `n = 18`; program checks 13..400). With `delta <= sigma/(6n)` the total is at
   most `sigma/2`, as h21 section 4 item 4 wants. **The leaf's `delta = 1/(2n)` must read `1/(6n)`.**
4. **`J = ceil(n/6) + 1` is not needed; `J = 2` suffices** for the induction of h21 section 3.
   The remainder has weight `J s >= 6J` where `s` is the step, so `J = 2` already gives weight
   `2s >= s + 6`. The count `ceil(n/6)` is needed only if one wants the remainder of weight
   `>= n` at every step, which the scheme does not use: the weight `n` of `R` comes from `Z_n`,
   by running `n - 6` steps. Any `J >= 2` is allowed below.
   The hypothesis `n >= 13` is not used by this lemma.
5. Constants. (W1) holds with constant `24 C^2 / delta` (dimension factor `12` times `1 + p/rho <= 2`).
   Writing it as `C^2/delta` hides the 24. It is written out below.

**Theorem.** Let `F`, `G` be holomorphic on `T_sigma`, `F` of weight `a` with constant `A`, and `G` of
weight `b` with constant `C`, both on `T_sigma`.

* **(W1)** `{F, G}` has weight `a+b` with constant `24 A C / delta` on `T_{sigma-delta}`. The outer part
  has weight `a+b+1`.
* **(W2)** `{G, rho B}` has weight `b+3` with constant `12 C C_J / delta` on `T_{sigma-delta}`. This uses
  only that `rho B = rho p^2 J'` with `|J'|, |dJ'| <= C_J`.
* **(L)** Suppose `eps <= delta/2` on `T_{sigma-delta}`. Then `Phi_G` (time one of `X_G`, convention
  `d/dt F o Phi^t = {F, G} o Phi^t`) exists as a holomorphic map `T_{sigma-2delta} -> T_{sigma-delta}`. For
  `F` holomorphic on `T_sigma` with weight `a` and constant `A` and `1 <= J`, and `z` in `T_{sigma-2delta}`:

      F o Phi_G = sum_{j<J} (1/j!) ad_G^j F + r_J,
      (1/j!) |ad_G^j F| <= A e^J (24 C / delta)^j p^(a+jb)     on T_{sigma-delta},   0 <= j <= J,
      |r_J| <= A (24 e C / delta)^J p^(a+Jb)                    on T_{sigma-2delta},
      |r_J|, |d r_J| <= A (24 e C / delta)^J (1 + 1/delta) p^(a+Jb)   on T_{sigma-3delta}.

  So `r_J` has weight `a+Jb` on `T_{sigma-3delta}`, constant `A (24 e C/delta)^J (1+1/delta)`.
  The same holds for each of the five pieces, with the changes of section 6.

## 2. Cauchy

**Lemma C.** If `f` is holomorphic on `T_sigma` and `|f| <= M` there, then on `T_{sigma-d}` every first
partial satisfies `|f_k| <= M/d`.

Proof. Let `z` be in `T_{sigma-d}`. For `|zeta| < d`, `z + zeta e_k` has `dist_inf` to `D` less
than `sigma - d + d = sigma`, so it lies in `T_sigma`. The function `zeta -> f(z + zeta e_k)` is holomorphic
on the disc of radius `d` with modulus at most `M`, so its derivative at 0 is at most `M/d`. (Take the
radius to `d` from below.) QED.

## 3. Proof of (W1)

Let `F` have constant `A`, `G` constant `C`, on `T_sigma`. Take `z` in `T_{sigma-delta}`.

*Size.* `{F, G} = sum_{i<=3} (F_{q_i} G_{u_i} - F_{u_i} G_{q_i}) + (p/rho) sum_{i<=3} (F_{Y'_i} G_{V'_i} - F_{V'_i} G_{Y'_i})`.
Each bracket is 6 products, each of modulus at most `A C p^(a+b)`. So `|{F,G}| <= 6 (1 + p/rho) A C p^(a+b) <= 12 A C p^(a+b)`.

*Derivative.* Take `x` any of the 12 variables. `d_x` of a product `F_y G_w` is `F_{yx} G_w + F_y G_{wx}`: 2 terms.
So 12 terms per block. By Lemma C applied to the first partials `F_y`, `G_w` (bounded by `A p^a`, `C p^b`
on `T_sigma`), second partials are at most `A p^a/delta`, `C p^b/delta` on `T_{sigma-delta}`. Each term is at
most `A C p^(a+b)/delta`. So `|d {F,G}| <= 12 (1 + p/rho) A C p^(a+b)/delta <= 24 A C p^(a+b)/delta`.

*Both norms.* The size bound `12 A C` is at most `24 A C/delta` as `delta <= 1`. So `{F, G}` has weight
`a+b` with constant `24 A C/delta` on `T_{sigma-delta}`. The outer block carries `p/rho` extra: for it
alone the weight is `a+b+1`. QED.

The 12 and the 12 are the term counts checked in the program (6 products, 12 derivative terms).

## 4. Proof of (W2)

`rho B = rho p^2 J'(Y', V')` depends on `(Y', V')` only, so the inner block of `{G, rho B}` is zero. The
outer block is `(p/rho) <G, rho p^2 J'> = p^3 <G, J'>`, since `(p/rho) rho p^2 = p^3`. (The program
checks this identity from `rho c = p`.) Now `<G, J'>` is 6 products `G_y J'_w`, each bounded by `C p^b C_J`.
So `|{G, rho B}| <= 6 C C_J p^(b+3)`. For a derivative, each product gives `G_{yx} J'_w + G_y J'_{wx}`, and
the second partials are at most `C p^b/delta` and `C_J/delta` on `T_{sigma-delta}`, so
`|d {G, rho B}| <= 12 C C_J p^(b+3)/delta`. Since `delta <= 1`, both norms are `<= 12 C C_J p^(b+3)/delta`.
QED. Note that only the field of `rho B` is used, as the leaf said. The size `p^2` of `rho B` is never used.

Remark. `{rho B, G} = - {G, rho B}`, so the same bound holds for `ad_G rho B`.

## 5. Proof of the existence part of (L)

`X_G` has inner components `(G_u, -G_q)`, outer components `(p/rho)(G_{V'}, -G_{Y'})`. By `|G|' <= C p^b`
and `p <= rho`, every component has modulus at most `eps = C max(1, 1/rho) p^b`. Assume `eps <= delta/2`
on `T_{sigma-delta}`. Take `z0` in `T_{sigma-2delta}` and the maximal solution of `z' = X_G(z)` inside
`T_{sigma-delta}` (the field is holomorphic, so locally Lipschitz). Let `t*` be the end of its interval, and suppose
`t* <= 1`. The velocity is bounded by `delta/2` in the sup norm, so `z(t)` is Cauchy as `t -> t*`, with
limit `z*` and `|z* - z0| <= delta/2`. Then `dist_inf(z*, D) < sigma - 2delta + delta/2 < sigma - delta`, so
`z*` is in `T_{sigma-delta}`, and the solution continues past `t*`. This is a contradiction. So the solution exists
on `[0, 1]`, and `|z(t) - z0| <= delta/2` there. Hence `Phi_G^t(z0)` stays in `T_{sigma-delta}`. The map is holomorphic
in `z0` by holomorphic dependence of ODE solutions on initial data. QED.

## 6. Proof of the Lie series and the weights of the five pieces

**Iterated brackets.** Let `F` have weight `a`, constant `A`, on `T_sigma`. Apply (W1) `J` times, each time
with loss `delta/J`: the constant becomes `24 C J/delta` per bracket, and
`ad_G^j F` has weight `a + jb` with constant `A (24 C J/delta)^j` on `T_{sigma - j delta/J}`, for `0 <= j <= J`.
(`G` has the same constant `C` on `T_sigma`, and its domain is larger than that of `ad^{j} F`, so the hypothesis
holds each time.) Since `j <= J`: `J^j/j! <= J^J/J! <= e^J`. Hence
`(1/j!) |ad^j F| <= A e^J (24 C/delta)^j p^(a+jb)` on `T_{sigma-delta}`. This is the second line of (L).

**Taylor.** For `z` in `T_{sigma-2delta}` the curve `Phi^t(z)` stays in `T_{sigma-delta}`, where `ad^j F` for
`j <= J` is holomorphic (`T_{sigma-delta}` lies inside `T_{sigma - j delta/J}`). By the chain rule
`d/dt F(Phi^t z) = (ad_G F)(Phi^t z)`, and so `d^j/dt^j = (ad^j F)(Phi^t z)`. Taylor's formula with integral
remainder at `t = 1` gives

    F(Phi z) = sum_{j<J} (ad^j F)(z)/j! + int_0^1 (1-t)^(J-1)/(J-1)! (ad^J F)(Phi^t z) dt.

The integral kernel has total mass `1/J!`. So `|r_J| <= sup_{T_{sigma-delta}} |ad^J F| / J! <= A e^J (24 C/delta)^J p^(a+Jb)`.
(Here `J^J/J! <= e^J` is used once more; the stated `24 e C` collects it.) This is the third line.

**Derivative of `r_J`.** `r_J` is holomorphic on `T_{sigma-2delta}` and bounded as above. By Lemma C its partials on
`T_{sigma-3delta}` are at most `(1/delta)` times that. So on `T_{sigma-3delta}`, both norms of `r_J` are at most
`A (24 e C/delta)^J (1 + 1/delta) p^(a+Jb)`. The finite sum is on the larger domain `T_{sigma-delta}` with both
norms already (W1 gives them). QED for (L).

**The five pieces.** Let `G = G_s` have weight `s >= 6` (constant `C`). Weights of `ad_G^j` of each piece, `j >= 1`:

| piece `F` | what is used | weight of `ad^j F` | `j = 1` | remainder `j = J` |
|---|---|---|---|---|
| `H0` | `ad_G H0 = -Z_s` (homological), then (W1) on `Z_s` | `j s` | `-Z_s`, weight `s` | `J s` |
| `rho B` | (W2) once on `G_s`, then (W1) | `j s + 3` | `s + 3` | `J s + 3` |
| `Psibar` (weight 6) | (W1) | `6 + j s` | `s + 6` | `6 + J s` |
| `M_s` (weight 12) | (W1) | `12 + j s` | `s + 12` | `12 + J s` |
| `Z_s` (weight `s`) | (W1) | `s + j s` | `2s` | `(J+1) s` |

For `H0` there is no bound on `H0` and none is needed. The identity `d/dt H0(Phi^t z) = -Z_s(Phi^t z)` is
all that is used, with the series started at `ad^1 H0 = -Z_s`. Then `ad^j H0 = - ad^{j-1} Z_s` is
bounded by (W1) iterated `j - 1` times on `Z_s` with constant `C_Z`:
`|ad^j H0| <= C_Z (24 C J/delta)^{j-1} p^(js)` on `T_{sigma-(j-1)delta/J}`. So the bound of (L) holds with
`A e^J (24C/delta)^j` replaced by `C_Z e^J (24 C/delta)^{j-1}`, and weight `js`. The remainder is
`|r_J| <= C_Z (24 e C/delta)^{J-1} p^(Js)` on `T_{sigma-2delta}`, using `J^{J-1}/J! <= e^J`.

For `rho B`: `ad ρB = {rho B, G} = -{G, rho B}` by (W2) (constant `12 C C_J/delta`, loss `delta/J`
now), then `j-1` more (W1): `|ad^j rho B| <= (C_J/2)(24 C J/delta)^j p^(js+3)`.
The remainder is `|r_J| <= (C_J/2)(24 e C/delta)^J p^(Js+3)`.

For `Psibar`, `M_s`, `Z_s` (W1) applies directly with `A` the constant of the piece.

**Weight count.** For `s >= 6` and `j >= 2`, every entry in the table is at least `s + 6`:
`js >= 2s >= s + 6`; `js + 3 >= s + 9`; `6 + js >= s + 12`; `12 + js >= s + 18`; `(j+1)s >= s + 12`.
(Program: checked for `s` in 6..80, `J` in 2..30, all `j` in 2..J.) For `j = 1` only `-Z_s` and
`{rho B, G_s}` are below `s + 6`; the others give `s + 6` and up. So:

    E_s o Phi_{G_s} = E_s + (-Z_s)  +  {rho B, G_s}  + rest,
    rest = sum over pieces of ( j = 1 terms of weight >= s+6 ) + (j = 2..J-1 terms) + (remainders),

and `rest` has weight `s + 6` with a constant depending on `n`, `m`, `J` only. The cancellation `+Z_s - Z_s`
is the homological equation. This is exactly the count used in h21 section 3. **Nothing is lost beyond
the `1/delta^j` Cauchy factors**, and the extra `(1 + 1/delta)` of the last derivative.

**Remainder weight.** `r_J` of the sum has weight `min` over the table of the last column, that is
`J s >= 6J`. With `J = 2`: `2s >= s + 6`. For a remainder of weight `>= n` at all steps take `6J >= n`,
`J = ceil(n/6)`. The leaf's `ceil(n/6) + 1` has one spare. It is not an error, only not sharp.

## 7. What carries over to h21 and what changes there

* Section 4 item 2 of h21 ("fields at most `C p^s/delta`, outer `p^(s+1)/(delta rho)`") is true and can be
  sharpened to `C p^s` and `C p^(s+1)/rho`, by item 2 of section 1 above.
* Section 4 item 3: the Taylor statement is right. The count `J = ceil(n/6) + 1` is more than needed,
  section 6. The remainder for `H0` is the `-ad^{J-1} Z_s` of the table, as the leaf says.
* **Section 4 item 4 of h21 is wrong as written.** The width spent is `3 delta` per step, so with
  `delta = sigma/(2n)` and `n - 6` steps it exceeds `sigma/2` for `n >= 10`, and `sigma` for `n >= 19`. Use `delta = sigma/(6n)`.
  Then the tube loses at most `sigma/2`, and every constant stays finite and depends on `n`, `m` only.
* The smallness condition on `p`: `eps <= delta/2` with `eps = C_s max(1,1/rho) p^s`. As `s >= 6` this
  holds for `p <= p0(n)` with `p0^6 <= delta/(2 C_s max(1,1/rho))` over all `s <= n - 1`, where `C_s` is the
  constant of `G_s` (finite for each of the `n - 6` steps, depending on `n` only). It is a finite number
  of conditions. This needs the constants `C_s` to be tracked over the steps: `C_{s+1}` is a fixed
  polynomial in `C_s`, `C_J`, `1/delta`, `e^J` by the formulas above and (W3). I did not write that
  recursion in closed form. It is finite and elementary, but **it is a hand join** (J8 below).

## 8. What the program checks, and the sorries

Run: `uv run totum three_bodies/leaves/r2-g1-h21-lie-step-cauchy-weights.totum.py`
gives "not finished (7 theorems; resting 1 on sorry, 2 on assumptions)". All 7 pass; the one
resting on `sorry` is the closing theorem, which names three steps:

1. Cauchy on sup-norm tubes and the iteration of (W1) over `J` brackets (sections 2, 3, 6, first part).
2. Flow existence (section 5).
3. Taylor with integral remainder and `J^J/J! <= e^J` (section 6, second part).

Checked exactly: the `p^3` identity (W2) from `rho c = p`; the weight table `>= s + 6` for `j >= 2`
and `j = 1` leaving exactly `H0` and `rho B` low; the loss budget `3(n-6)delta` for `delta = sigma/(6n)`
(passes) and `sigma/(2n)` (fails), `n` in 13..400; the term counts 6 and 12; `J^j/j! <= J^J/J!`.
These finite ranges are evidence at those values and, for the table, trivial linear inequalities:
the proof in section 6 is for all `s >= 6`, `j >= 2`, shown by hand.
A float run was not used anywhere.

## 9. Residual joins

* J7: tubes are sup-norm neighbourhoods of a real domain. If the tubes of the notes use another shape
  (e.g. a `g`-saturated tube defined by an action coordinate), Lemma C needs that a polydisc of
  radius `delta` around `T_{sigma-delta}` stays in `T_sigma`. That is the property "nested", and I assumed it.
* J8: the recursion for the constants `C_s` over the steps (finite, not written in closed form), and the
  bounds on `G_s = chi(Z_s)` by W3 (no loss of width).
* J1: `C_J` finite and `Y'` bounded away from 0 on the tubes, from note 183 and 185, not rederived.
* The hypothesis `p <= rho` for `p/rho <= 1`, and `delta <= 1`. Both are harmless: `p` is small, `delta <= sigma/(6n)`
  and `sigma <= 1` in the leaf.

**Verdict.** The lemma is true with the corrections of section 1. The proof is complete by hand, with the
exceptions J7, J8 stated as joins. It is marked proved-conditional, not proved, because no program checks
the analytic steps and J8 is not written out.
