# r3-k2-graph-twist-size-five-derivatives: the size of the twist in five derivatives

Leaf serving `r3-k2-graph-decision-relative-hypothesis`. Kind: computation.
Status: **proved-conditional**. The size claim is true as stated, and the
proof is a Leibniz sum. It rests on one input, J1 (the remainder is pole-free
in five derivatives), which is a read hand join of the round 2 leaves and is
not reproved here. The leaf also shows that the claim needs less than the
task says: the remainder must be **bounded** in C^5, not small.

## Joins made by reading, and sources

* **J1 (the named join).** `R` has `|R^(k)| <= r` for `k <= 5`, in `j` on
  `[2,5]`, uniformly in `p` and in `exp(-a/p^3) <= d <= d0`. Source:
  `r2-g6c-h63-long-period-twist.md`, Claim A, which gives `|d^k r| <= C p^4` for
  `k <= 8` in `(j, z)`, from its input I1. **Read. I1 is a hand join of that
  leaf, taken from note 185 section 3, which I did not re-read.** Nothing
  new is proved about I1 here. I re-read that leaf's steps 3a to 3c (W_f is at
  least `(1-e^2)/2`, derivatives of `W_f` are `O(W_f)`, so derivatives of
  `1/W_f` are `O(1/W_f)`); they look right to me, but they only make the main
  term pole-free. The corrections inside `eps` are I1.
* **J2.** The `omega0` of the normal-form chart of `r2-g3-shear-chart-c1-small`
  is the section-circuit twist `omega` of the h63 leaf on `z = z_*(d j)`, with
  the same relative remainder. Read: both quote formula (5) of note 185.
  **Note 185 formula (5): quoted, not re-read.** Not checked that the chart's
  `j` and the h63 `j = t/d` are the same variable (the h63 leaf says so).
* **J3.** `z_*(t)` has bounded `t`-derivatives to order 5 (I3 of the h63 leaf,
  note 184 section 3, read through that leaf only).
* **J4.** The main term has the form `K I^-3 (rho/(2 d j g(j)))^(3/2)` with
  `I = I_inf + p^2 d j` and `g = (I + I_inf)/(2 I^2 I_inf^2)`, as in section 4
  of the h63 leaf (chem theorem 9 there). Read.
* **Hand step, not a program:** Leibniz and chain rule (textbook).
  The program checks the arithmetic.
* No paper is used. No claim rests on a quoted source other than note 185.

## 1. Statement, made precise

Fix `j` in `[2,5]`, `0 < p <= p0`, `exp(-a/p^3) <= d <= d0` with `d0 <= 1`.
The chart twist is a function of `j` only (the averaged normal form does not
depend on `lambda`), so derivatives "at fixed lambda" are plain `j`-derivatives:

    omega0(j) = p^-3 d^(-3/2) P(j) (1 + R(j)),
    P(j)     = K (rho/2)^(3/2) I(j)^-3 g(j)^(-3/2) j^(-3/2).

(The task's `A p^-3` is absorbed: `A` is the constant, `I^-3 g^(-3/2)` the
correction that is `1 + O(p^2)`.)

**Claim.** Assume J1 with a bound `r` (not necessarily small). Then there is
`C = C(K, rho, r)`, independent of `p` and `d`, with

    max_{k<=5} sup_{[2,5]} |omega0^(k)| <= C p^-3 d^(-3/2).

Explicitly one may take `C = 32 B (1 + r)`, with `B` bounding `P^(m)`, `m <= 5`.

## 2. Proof

**Step 1. The main term `P` has five bounded derivatives, uniform in p, d.**
`P` is the product of `j^(-3/2)`, `I^-3` and `g^(-3/2)`.

* `d^k j^(-3/2) = c_k j^(-3/2-k)`, with `c_k = prod_{i<k} (3/2 + i)`. On
  `j >= 2`, `j^(-3/2) <= 1/2` and `j^-k <= 2^-k`. So it is at most
  `c_k / 2^(k+1)`, at most 6 for `k <= 5` (chem theorem 1; the top value is
  `c_5 = 10395/32`, giving about 5.1).
* `I = I_inf + p^2 d j` and `g` are smooth functions of `u = p^2 d j`, with
  `I_inf = 1 + O(p^2)`. For small `p` the values lie in `[1/2, 2]` and in a
  compact range of `u`, where `I^-3` and `g^(-3/2)` have bounded derivatives in
  `u`. A `j`-derivative of order `k` is `(p^2 d)^k` times a `u`-derivative
  (chem theorem 2), and `(p^2 d)^k <= 1`.
* Leibniz on the three factors gives a bound `B` independent of `p` and `d`.

This is where `d` is harmless: **`d` appears in `P` only as the constant
prefactor `d^(-3/2)`**, so no derivative of `P` costs a power of `1/d`.
`j` ranges over a fixed interval, so `j`-derivatives are not rescaled by `d`.

**Step 2. Leibniz for the product with `1 + R`.** Write `s_0 = 1 + R`,
`s_i = R^(i)` for `i >= 1`. Then `|s_i| <= 1 + r`, and

    omega0^(k) = p^-3 d^(-3/2) sum_m binom(k,m) P^(m) s_(k-m),

so `|omega0^(k)| p^3 d^(3/2) <= 2^k B (1 + r) <= 32 B (1 + r)` (chem theorem 3,
`k = 5`; lower `k` have fewer terms and the same bound). The constants `p`
and `d` are factors of the whole function and come out of the derivative. QED.

**What this shows about the task's concern.** The proof needs
`|R^(k)| <= r` with `r` any constant. It does not use `R = O(p^4)`; that
smallness is only needed for `1 + R` to stay away from zero, that is, for the
**lower** bound of the twist (the h63 leaf, Claim B) and for `|omega0'| >= 11`
in the shear chart. The sup bound `M <= C p^-3 d^(-3/2)` is the upper side.

## 3. What a pole in R would do

Suppose instead `|R^(m)| <= r d^(-sigma)` for some `sigma > 0` (a pole of
the correction at `W_f ~ d`, of order `sigma` in `1/d` after integration).
Then the same proof gives (chem theorem 4)

    M <= C p^-3 d^(-3/2 - sigma).

This is the "worse power of 1/d" the task fears: `M` grows by `d^-sigma`, and
the relative drift condition `sup |e2| <= 1/(12 M)` of the shear chart
(section 8 there) tightens by the same factor, so `a` would have to shrink or
the range `d >= exp(-a/p^3)` change. Also, if `R` were `p^4 d^(-sigma)`, then
at `d = exp(-a/p^3)` it is `p^4 exp(sigma a/p^3)`: not small, and not
bounded (chem theorem 5 states the threshold form only). So **J1 with
`sigma = 0` is exactly what is needed, and `sigma > 0` is the failure mode.**

Why `sigma = 0` is plausible, as far as I could check: a pole could come from
`1/W` with `W = 1 + e cos psi` vanishing to order `1/d` near `psi = pi`. In the
h63 leaf the main part is shown pole-free in step 3a to 3c (`W_f >= (1-e^2)/2 >= c d`
and every derivative of `W_f` is `O(d)`, so derivatives of `1/W_f` are
`O(1/W_f)`, which integrates to the same size as the main term). The remaining
corrections are `eps` of I1: the note's claim is that each correction carries
smooth factors `W_0/W_f` and `e - e0 = O(p^4 W^3)`. **I have not checked that,
and neither did the h63 leaf.**

## 4. From the h63 leaf to the chart variable

The h63 leaf controls `r` as a function of `(j, z)` at fixed `psi`. The chart
uses `j -> omega(j, z_*(d j))`. By the chain rule (Faa di Bruno), the
`k`-th `j`-derivative of `r(j, z_*(dj))` is a sum of products of
`(j,z)`-derivatives of `r` of order at most `k` and of `d^m z_*^(m)`,
`m <= k` (J3). Since `d <= 1`, every factor is bounded, so
`|d^k [r o (j, z_*(dj))]| <= C p^4` for `k <= 5`. That is J1 with `r = C p^4`
(the h63 leaf states this for `k <= 8`; 5 is enough here). The h63 leaf Claim B
makes the same step.

## 5. Corrected form

The statement is not false and not ill-posed. It was stated with more than it
needs: the O(p^4) smallness is unused for the upper bound. The precise form:

> **Lemma (twist size, five derivatives).** Under J1 to J4 with `r`
> bounded (and `sigma = 0`), `max_{k<=5} sup_{[2,5]} |omega0^(k)| <=
> 32 B (1 + r) p^-3 d^(-3/2)`, uniformly for `p <= p0` and
> `exp(-a/p^3) <= d <= d0`. If J1 holds only with a pole `d^(-sigma)`, the
> same holds with `d^(-3/2-sigma)`.

## 6. Reduced to

The lemma is reduced to J1 and J2, strictly smaller:

1. **J1 (sigma = 0):** no pole in the C^5 norm of the relative remainder
   uniformly down to `d = exp(-a/p^3)`. This is I1 of the h63 leaf, the next
   leaf that should be done: prove each correction (frame rate, `d chi / dtime`,
   `e - e0`, the `U` terms) has its `W` power listed.
2. **J2:** the chart's `omega0` is the h63 `omega` on `z_*(dj)`. A one-line
   check that the two leaves use the same `j`, `d` and sign, by reading.
3. J3 and J4, small reading joins above.

## 7. Program

`uv run chemlean three_bodies/leaves/r3-k2-graph-twist-size-five-derivatives.chem.py`:
7 theorems; none fails; 2 rest on sorry (J1, J2). `--sorries` lists exactly those
two. The program checks the exponent bound of `j^(-3/2)`, the `p^2 d` scaling,
the Leibniz sum at order five, the effect of a pole on the exponent. No float runs.
