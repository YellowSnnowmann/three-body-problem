# r2-g6c-d1-d3. Effective constants for the dynamical half of H6 and H7

Serves D1 to D3 of [h7-effective-threshold-or-impossibility](h7-effective-threshold-or-impossibility.md)
(sections 6 and 9). Kind: new math. Program:
[r2-g6c-d1-d3-effective-constants-dynamics.totum.py](r2-g6c-d1-d3-effective-constants-dynamics.totum.py).

**Status: reduced.** Not proved. Three things are shown in full (up to named joins):
an explicit modulus that replaces one compactness step (section 4), an explicit
chain from the drift of note 122 to the constants E_k (section 3), and an explicit
formula for the cutoff exponent and the threshold in S (section 5). No obstruction
is proved. The notes' constants are not extracted, and one number from a
quoted theorem (`eps_H`, section 5) is still missing. Section 7 states what is left.

## Joins made by reading (no program checks these)

1. **The drift bound.** Note 122 sections 3 and 4: `|{J_p,G1}| <= C0 (s/rho)^(p+1)`
   with `C0 = B_p L` and error (4). I read the section. I did not redo the
   maximum modulus step or the bracket norms. I take (3) and (4) as written.
2. **The box.** Note 122 needs `r <= a`, `z^2 <= 5K`, `s0 <= rho` along the part of
   the orbit it uses. Note 186 section 2 gives only "O(1)" for the replacement.
   I assume the 122 box holds on the stopped interval (join G2).
3. **Circuit laws.** Laws (a) to (e) of [h322](h322-limit-secular-equations.md)
   section 2, with one constant `C`, uniform on the band (notes 95 (6), 100 (3), (5), 183).
   Read through h322, not rederived (join G3). Also J2 and J3 of h322.
4. **Exponential remainder and loss exponents.** Note 185 (1), (6) and section 5:
   `F = O(exp(-b0/p^3) xi^3)`, a loss `eps^-B`, a graph order `J`, `M > 12`.
   The existence of `b0, B, J` is read. Their values are not given there (join G5).
5. **The invariant circle theorem.** Used as in note 184 section 4. Quoted. See G6.
6. **Notes 186 sections 5 and 8, 187 section 5.** Read. Their limit steps are taken as written
   except where section 6 below replaces them.

## Sources

| Source | Status |
| --- | --- |
| Note 122 (all) | read; bracket norms and the maximum modulus step not rechecked |
| Note 185 (all) | read |
| Note 186 (all) | read |
| Note 187 section 5 | read |
| Note 184 sections 1, 3, 4, 5 | read (section 1 in part); estimates not rechecked |
| Note 100 sections 1 to 5 | read in part (to the start of section 5) |
| Leaf h322 (md, program) | read in full; Lemma B here is replaced (section 4) |
| Leaf h5-graph-crossing-contradiction | read the joins Z1 to Z6, P1 to P5 only |
| Leaf h7-effective-threshold-or-impossibility | read in full |
| Herman's theorem (Lazzarini, Marco, Sauzin 3.6) | quoted via note 184, **not opened** |
| Any explicit-constant KAM or invariant circle paper | **not opened.** None is claimed to apply. |
| Cauchy estimates, Gronwall, `ln y <= y/e` | textbook, not looked up |

## 1. What was asked, and the answer in short

D1: explicit `E_k <= c^k (k!)^alpha` for the truncation error.
D2: explicit `a, J, M` and a circle threshold, and a direct bound instead of the
contradiction sequence of H64.
D3: rates in the limits of 186 section 5, 186 section 8 and 187 section 5.

| Item | Result |
| --- | --- |
| D1, computability | **Not needed in the closed form.** Each `E_k` is a computable rational given the polynomials `J_j` (Prop 1). This corrects h7 section 6, which said H7 needs D1. |
| D1, closed form `c^k (k!)^alpha` | Open. Needs a growth law for the coefficients of `J_j`. Reduced to join G1. A route (Cauchy estimates in the order) is sketched, not proved. |
| D2, direct bound | The chain of inequalities is written out. Every exponent is explicit given `b0, B, J` and constants `C_i`. One absolute number `eps_H` from the circle theorem remains. |
| D2, obstruction | **None shown.** The circle theorem enters through one absolute constant, so it cannot block computability in the masses or in B (section 5). |
| D3 (alignment) | **Explicit modulus** (Lemma B', section 4). The compactness proof of h322 Lemma B is replaced by an inequality with constants. |
| D3 (other limits) | Reduced. `|A| -> 1` has an explicit rate. The sequence in 186 section 8 becomes an explicit exponent tied to the arithmetic order `K_0`. The rest depends on EA. |

## 2. Where the constants enter, as a map

The threshold `S0` needs the following, in order. "Explicit" means a formula in
the primitives. "Primitive" means a number the notes assert but do not give.

| Constant | Where it comes from | Status |
| --- | --- | --- |
| `E_k`, `K_0` | arithmetic tree EA, then Prop 1 below | `K_0`: EA (not touched here). `E_k`: computable |
| `b0` | exponential smallness (1) of note 185 | primitive |
| `B, J, M` | derivative and loss bookkeeping, note 185 section 5 | primitive integers |
| `a` | `a = b0/(B+J+11)` | explicit (section 5) |
| `alpha`-modulus constants `C, C_4, L` | circuit laws, h322 | primitive (from J1) |
| `iota` (alignment) | Lemma B' | explicit |
| `p0, d0, eta` | inequalities I1 to I4 of section 5 | explicit given the rest |
| `eps_H` | invariant circle theorem | one absolute primitive |
| `m` in `|t_launch| >= S^-m` | section 6 | explicit from `K_0` |

The sorries G1 to G7 of the program are exactly the primitives and G1, G2, G4, G7.

## 3. D1. The truncation constants

### Setting

Use the notation of note 122. Order `j` of `J` is a polynomial with rational
coefficients `v` in the generators. For a term of order `j` and monomial degree
`k_m` put the weight `|v| M^(k_m) rho^j (j + 3 k_m + 1)`. Let `b_j` be the sum of
these weights over order `j`, and `B_p = b_2 + ... + b_p`. Put
`Lam = 2 + (5+18a)mc/n + a(3M+6K)` and `kappa = min(1,K)`, and let `d` be the
normalised floor. (Here `a` is the radius bound `4m` of note 122, not the cutoff `a` of
note 185. I write `a_r` for it below when both occur.)

### Proposition 1 (explicit E_k, hand, from joins 1 and 2)

Let `k >= 3`, `p = k+2`, `s0 <= rho`, and assume the box of note 122 along the stopped
interval, with the stop at a radius `R_stop` with `R_stop^(-1) <= s0^k`. Then
for the series `F_<k = sum_{j<k} s0^j J_j` at the launch

    |F_<k(x)| <= E_k s0^k,
    E_k = 4 B_{k+2} Lam / (d kappa rho^(k+3)) + B_{k+2}/rho^2 + sum_{j=k}^{k+2} b_j rho^(-j).

*Proof.* Write `J_p = F_<k + sum_{j=k}^{p} s0^j J_j`. Then
`|F_<k| <= |J_p(launch)| + sum_{j=k}^{p} |s0^j J_j|`.

* The second sum. A term of order `j` is at most `(s0/rho)^j b_j` in absolute value
  (the weight `M^(k_m)` bounds the monomial on the box, and `rho^j` is in `b_j`; the factor
  `(j+3k_m+1) >= 1` only helps). For `0 < s0 <= rho < 1` and `j >= k` we have
  `s0^j <= s0^k`, so the sum is at most `s0^k sum_{j=k}^{k+2} b_j rho^(-j)`.
  (Program: `tail_terms_are_dominated_by_s_to_the_k`.)
* The first term. By the drift (4), `|J_p(launch) - J_p(stop)| <= 4 B_p Lam s0^(p-2)/(d kappa rho^(p+1))`.
  With `p = k+2` this is `s0^k` times the first term of `E_k`.
  (Program: `truncation_index_bookkeeping`.) At the stop `s <= R_stop^(-1/2)`, so
  `|J_p(stop)| <= sum_j (s/rho)^j b_j <= B_p rho^(-2) s^2 <= B_p rho^-2 s0^k`
  since `s^2 = 1/R_stop <= s0^k`. This is the middle term. QED.

The proof uses nothing about a sequence. `E_k` is a finite expression in numbers that a
program computes exactly: the polynomials `J_j` have rational coefficients (note 122
section 2, code `b_clock_poly.py`, not rerun here), and `rho, M, a_r, K, mc/n, d` are rational
upper bounds of explicit quantities. A constant factor `lambda/(f m)` between `J` and
the series of note 186 only rescales `E_k`.

### Consequence for computability (a correction to h7)

The arithmetic tree EA (h7 section 4) fixes `K_0` first, from `B`, the degree of the
number field, and the heights, without `E_k`. Only then is `E_k` needed, for the finitely many
`k <= K_0`. So `E_k` is computed once, for `k <= K_0`. **No growth law is needed
for computability.** D1 as posed (a closed form `c^k (k!)^alpha`) is needed only to
say how large `S0` is as a function of `B`, because `S0` carries a factor `E_{K_0}^(2/...)`.
h7 section 6 should read: "D1 is needed for a bound on the size of S0, not for its
computability."

### The box is not free (join G2)

`M = 1 + 5K` needs `z^2 = R|V|^2 <= 5K`. Now `z^2 = 2K + 2 R B_phys`, and
note 186 section 2 gives `R B_phys = O(S^n p^2 |t| + R^-2)`. This is small only by the
bound on `|t|`, which is the output of the exponential barrier (D2). So `M` is explicit
once `a` and `p0` are. The dependence on `mu` in 186 (1) is through `|z| <= 1/mu` at
the launch only. The chain is therefore: D2 gives `M`, `M` gives `E_k`, and `E_k`
feeds back into `S0` only through the final stop radius. I did not check that this
is not circular. The stop radius `S^n` is chosen after `E_k`, and `n` does not enter `M`.
This is a hand reading.

### Growth of the coefficients (closed form, not proved)

For a closed `E_k` one needs `b_j <= c^j (j!)^alpha`. What I can show:

* **Degree.** The order `j` polynomial has degree at most `2j-1` (note 122 section 2).
* **Bracket in the order variable.** For `0 <= x < 1` and `j >= 1`, `j x^j <= x/(1-x)`.
  Proof: `sum_{i<j} x^i >= j x^(j-1)` and `(1-x) sum_{i<j} x^i = 1 - x^j <= 1`.
  Hence for weighted norms `N_sigma(F) = sum_j sigma^j N(F_j)`, with `N` the weighted
  `l1` norm of the coefficients, and since a derivative costs at most the degree `<= 2j`,
  an inner bracket obeys
  `N_{sigma'}({F,G}_in) <= (c_in/(n w)) (2 sigma'/(sigma - sigma'))^2 N_sigma(F) N_sigma(G)`.
  This is a Cauchy estimate with loss `1/(sigma - sigma')^2`. The outer bracket
  is the same with one more factor from `X_j`, and shifts the order by one.
* **What follows, if the Lie normal form is a chain of `r` nested brackets with each bracket
  raising the order by at least two.** Then `r <= j/2`, and splitting the loss as `sigma/(2r)`
  per bracket gives a product `(C r)^(2r) <= C^j (j!)^1`, that is `alpha = 1`.
  This is a **sketch**. The recursion of note 122 section 2 (the composition of `exp(L_chi_j)`
  and its inverse) is not written as a majorant recursion here. G1 is that recursion. I
  expect `alpha = 1` (Gevrey 1), not more, since a formal first integral of a non
  integrable system is generically divergent. I do not prove that the growth is
  at least factorial.

## 4. D3. An explicit alignment modulus (replaces Lemma B of h322)

### What was ineffective

Leaf h322, item 1, says: for every `ep` there is `iota(ep)` such that `|c| + |k x A| <= ep`
at every central circuit once `d <= iota(ep)`. Lemma B there is proved by contradiction
with compactness ("the modulus is not explicit"). The same shape is in note 100
section 3 and note 185 section 5 (the "counterexamples with p, d, eta tending to zero").
Lemma A of h322 is already explicit (it gives `sup|W| <= max(4 L Delta, sqrt(8 L eps_1))`).
So only Lemma B needs replacing.

### Lemma B' (explicit, hand plus program)

Notation of h322: `k, m` unit, `c = k.m`, `A` orthogonal to `m`, `|A| = a >= alpha_-`,
`F = (1-5c^2)/4`, `W = k x [F A + (5/2)(k.A)(k - c m)]`. Choose the frame `m = e3`,
`A = (a,0,0)`, `k = (k1,k2,c)`, `k1^2 + k2^2 = 1 - c^2`.

**(i) Components.** `W = ( -(5/2) a c k1 k2 , a c (F + (5/2) k1^2) , -F a k2 )`, and
`k x A = (0, a c, -a k2)`. (Program: `residual_components_with_A_on_the_first_axis`,
`k_cross_A_in_components`.)

**(ii) Small c, no rotation needed.** If `c^2 <= 1/9` then `F >= 1/9` and `F + (5/2)k1^2 >= 1/9`.
So `|W_y| >= a|c|/9` and `|W_z| >= a|k2|/9`. If `|W| <= mu` then `|c| <= 9mu/a`,
`|k2| <= 9mu/a`, and therefore

    |c| + |k x A|/a  <=  |c| + |c| + |k2|  <=  27 mu / a.

(Program: `small_c_pointwise_bound`, `small_c_bound_in_terms_of_the_residual`.)

**(iii) Large c needs a half turn.** If `c^2 > 1/9`, `W = 0` has genuine solutions at a
single instant: `c^2 = 11/15, k2 = 0` and `c^2 = 1/5, k1 = 0` (both give `W = 0`). This is why
note 100 says "throughout the interval". Suppose `k` rotates about `m` with `c` constant, at
angular speed `-c`, through at least an angle `pi` on the window. In the horizontal plane
write `(k1,k2) = rho0 (cos phi, sin phi)`, `rho0^2 = 1-c^2`, `u = c^2`.
Then `phi` meets a point with `|sin phi| = 1` and a point with `|cos phi| = 1`.

* At `|sin phi| = 1`: `|W_z| = |F| a rho0`, so `|W_z|^2/a^2 = (1-5u)^2 (1-u)/16`.
* At `|cos phi| = 1`: `|W_y| = a|c| |F + (5/2)(1-c^2)| = a |c| |11-15u|/4`,
  so `|W_y|^2/a^2 = u (11-15u)^2/16`.

On `u in [1/9, 1]`, one of the two is at least `1/25`. The cases:

| `u` range | which term | bound used |
| --- | --- | --- |
| `[1/9, 0.3]` | `u (11-15u)^2` | `>= 16/25` |
| `[0.3, 0.6]` | `u (11-15u)^2` | `>= 16/25` |
| `[0.6, 0.85]` | `(5u-1)^2 (1-u)` | `>= 16/25` |
| `[0.85, 1]` | `u (15u-11)^2` | `>= 16/25` |

Each is a one-variable polynomial inequality, checked by the program (four theorems). The
two special points lie inside the cases (`the_two_special_points_are_covered`).
So `sup |W| >= a/5` over any window on which the exact rotation turns by `pi`.

**(iv) From exact rotation to the real data.** The laws (a) to (c) of h322 give a real `k_j`
close to the rotation `ktilde` of `k_0` about `m_0`, with `A`, `m`, `c` nearly constant.
`W` is Lipschitz with constants `11 a` in `k`, `7/2` in `A` and `15/2 a` in `m`:

* `F` has `|F'| <= (5/2)|c| <= 5/2`, so `|F(c)-F(c')| <= (5/2)|c-c'|`. (Program: `lipschitz_of_F_in_c`.)
* Product rule on the three terms `F k x A`, `(k.A) c (k x m)`, each factor bounded by `a`, `1`, `1`.
  This gives `3.5 a` plus `7.5 a` in `k`, `3.5` in `A` (first term `|F|<=1`, second `(5/2)`), and
  `2.5 a + 5 a` in `m`. I did these sums by hand and did not put them in the program.

Take the window of length `T = 3.2 pi`. Then `|c| T >= pi` when `|c| >= 0.32`, so the
rotation turns through at least `pi`. Gronwall on `T` (join G4, hand) gives
`dk <= C p T (2 + 2T) e^T`, `dA, dm <= C p T`. If `11 dk + (7/2) dA + (15/2) dm <= a/10`,
which holds for `p <= p_*(C, T, alpha_-)` (an explicit solution of a one-line inequality),
then `sup |W| >= a/5 - a/10 = a/10`. (Program: `the_error_budget_of_the_half_turn_comparison`.)

**Statement (Lemma B').** Under laws (a) to (e), `p <= p_*`, and `sup_window |W| < a/10` on a window
of length `3.2 pi`, we have `|c_0| < 1/3`, and then `|c_0| + |k_0 x A_0|/a <= 27 sup|W|/a`.

*Proof.* If `|c_0| >= 1/3` then `|c_j| >= 1/3 - C p^2 T >= 0.32` for `p` small, so `|c_j| T >= pi`
with `T = 3.2 pi`. (The margin check is by hand, not in the program.) Then (iii), (iv) give `sup|W| >= a/10`, a
contradiction. So `|c_0| < 1/3` and (ii) applies. QED.

The step "the window is inside the wide band" is join J2 of h322. This window is of fixed length
`3.2 pi`, shorter than the long window `1/(M p)` that Lemma C there already needs.

### What this does to the chain

Lemma A (explicit) and Lemma B' (explicit) give, for every circuit of the central portion,

    |c| + |k x A|/a  <=  (27/a) max( 4 L Delta, sqrt(8 L eps_1) ),    eps_1 = (2 zeta + C(zeta + p) T)/|w|,

with `zeta <= C_3 d` (J3), `Delta <= C p^3`, `w = 5 delta/4`, `L` from the Lipschitz constants above
times the slope bounds of (a) to (c) (so `L <= 11 a (1 + C p) + ...`; I do not expand it).
So the modulus is `iota(ep) ~ ep^2` in `d + p`. It is a rate, and it is explicit in `C, C_3, alpha_-, delta`.
It requires `sup|W| < a/10`, hence `d + p` small by an explicit amount.
Lemma C (`c = O(p)`) is already explicit in `C, C_4, alpha_-` once item 1 is.

**Equal inner masses** (`delta = 0`) stay excluded, as in h322 section 7.

## 5. D2. A direct bound for H64, and the circle theorem

### The contradiction sequence

Note 185 section 5: "suppose the assertion fails for this a, take counterexamples
with p, d, eta tending to zero ... |A| -> 1 and |b|/p^2 -> 0 ... apply the finite window
argument of note 100 ... v -> 0 as in note 184." The facts used are:

1. `|A| -> 1`, `|b|/p^2 -> 0`.
2. Alignment and `c = O(p)` (section 4 above, now explicit).
3. `v -> 0` from bounded slopes (note 184 section 2 end; h331).
4. Entry to the tube, the zero threshold estimate (leaf h5-two-sided-zero-threshold-decay), the
   circle theorem (note 184 section 4).

Item 1 has explicit rates from note 185 (3), (2), and note 184 section 1:

    |e^2 - 1| <= 2 q0 |D(t)|/(rho K) + 2 q0 |U+F|/(rho K p^2) <= C (d + p^4),    |b| <= C d p^2.

Here `D(t) <= 6 d g` on the band, `U/p^2 = O(p^4)` since `<Psi> = O(p^6)` (note 100 section 2), and
`F` is exponentially small. This is read from the notes. I did not recheck the `p^4`.
Item 2 is section 4. Item 3 is not done here. It is the part of h331 and of note 184 that I did not
re-derive. I only note that h331 states it with a window length, so it should have the same form
as Lemma A. Item 4 is structural (below).

### The cutoff exponent a (explicit)

Note 185 (6): the difference of the maps with and without `F` is at most
`C eps^(-B) exp(-b0/p^3)` in `C^8`, `eps = p d`. The tube and circle steps need this
to be at most `eps^J` times a constant, with `J` an integer larger than a finite loss
(note 185 section 5, "choose an integer J larger than that bound"). Then

    a = b0 / (B + J + 11).

Check: `a (B+J+10) < b0` and `b0 - a(B+J) = 11 a > 10 a`. (Program: `the_cutoff_exponent_is_explicit_given_b0_B_J`.)
Then for `d >= exp(-a/p^3)`: `eps^(-(B+J)) <= p^(-(B+J)) exp(a(B+J)/p^3)`, so the error in (6) is
at most `C p^(-(B+J)) exp(-(b0 - a(B+J))/p^3) eps^J <= C p^(-(B+J)) exp(-11 a/p^3) eps^J`.

### Inequalities for p0, d0, eta (I1 to I4)

* **I1.** `a = b0/(B+J+11)`.
* **I2.** `C_6 p^(-(B+J)) exp(-10 a/p^3) <= theta`, where `theta` is the smallness needed in the
  circle theorem and the graph. The left side is decreasing in `1/p` past an explicit point,
  so `p0` is the root. It is a computable number, not a closed form.
* **I3.** `(27/a) sqrt(8 L eps_1) < 1/10`, with `eps_1` as above. This gives `d0` and `p0` in
  terms of `C, C_3, L, alpha_-, delta`.
* **I4.** `eta`: from `|e^2 - 1|` above, `|A| in [alpha_-, alpha_+]` holds for `d, p, eta` below an
  explicit bound, since `1 - e^2` is linear in `D(t)` and in `eta`.

### The circle constant is one absolute number

In note 184 section 4 the return map in the coordinates `(lambda, r)`, `r = lambda_+ - lambda - n - gamma_0`,
has the form

    (lambda, r) -> (lambda + gamma_0 + r mod 1, r + phi(lambda, r)),   gamma_0 = golden ratio mod 1,

on `|r| <= 1`, with `phi` in `C^4` small. The twist is exactly one, the rotation number is
the fixed number `gamma_0`, and the only input of the theorem is `||phi||_{C^4} <= eps_H` with the
intersection property. **So `eps_H` does not depend on the masses, on `d`, on `p`, or on B.** It is
one absolute positive real number, once and for all, if the theorem is as quoted.

Consequences, in words:

* The dependence of `S0` on the masses and on `B` is through `theta` in I2, and `theta = min(eps_H, ...)`.
  The function is monotone in `theta`. So **any positive lower bound for `eps_H` gives a computable `S0`.**
  Without one, `S0` is computable *relative to* `eps_H`, and the shape is explicit.
* Obstruction? None shown. The notes ask for `C^4` smallness; an effective version of the
  theorem for the golden rotation number would settle it. Effective KAM statements exist in
  the literature for analytic maps. I opened none. The map here is analytic only if the
  Hamiltonian is, and the notes use `C^4` after `C^M` truncations, so a switch to an
  analytic theorem would need analyticity strips of the normal form. That is extra work, not
  a gain I claim.
* The map is `C^4`-close only after the loss `eps^-B`. All of this is in I2.

### What is left in D2

`b0, B, J, M, C_6, C_i` (G5): the bookkeeping of notes 183 to 185. The notes say "fixed" and
"finite". A reader can extract them; I did not. `M` for the graph order (`M > 12`) is a
different `M` from the box `M` of note 122. `eps_H` (G6). The step `v -> 0` (item 3).

## 6. D3. The other limits

**186 section 5 (limit of `t` and the angle).** The statements "R tends to infinity", "B_physical
tends to a positive value", "the angle integral is less than 16" are made under an
assumption (drift estimate, `p -> 0`). They are consequences of (2) of note 185 and of the
exponential drift. Each has the form "`t <= -h_*/2` for the next `4 pi` of `chi`, so `B >= c h_*/p^2`..."
which are inequalities, not limits. I did not make them explicit. Rates of the form
`O(p^4)` for `dpsi/dchi - 1` are read from note 185 section 3.

**186 section 8 (power lower bound).** The text: "if no `m` works, choose a sequence with
`S -> infinity` and `|t_launch|` smaller than every fixed inverse power." In the direct form:

> Let `K_0` be the order given by EA and `k = K_0`, `p = K_0 + 2` as in Prop 1.
> Suppose `|t_launch| <= c S^(-m')`. The first `4 pi` of `chi` keep `|t| <= 6 c S^(-m')`
> (note 185 section 3), so by the argument of note 185 section 7 the radius reaches
> `R_stop >= c' S^(m'+1)`. If `R_stop^(-1) <= s0^k = S^(-k/2)`, that is `m'+1 >= k/2`,
> Prop 1 applies, and the descent contradicts (1) to (3) for `S >= S_0`.

So the exponent is `m = ceil(K_0/2)` (up to the join "`R_stop ~ S/|t|`"), not "every fixed power". This
is a hand reading of note 186 sections 2 and 8. The relation `R_stop >= c' S^(m'+1)` is the join of note 185 (2)
and (3) and I did not recheck its constants. It matters that `K_0` is finite and fixed by the arithmetic.

The last step of section 8 compares `d = t_launch/5 >= c S^(-m)` with the cutoff `h_* = exp(-a/p^3)`, `p ~ S^(-1/2)`.
That needs `m ln S <= a_1 S^(3/2)` for `a_1 = a c_p^3`. With `ln S <= sqrt(S)` (from `ln y <= y/e`)
this holds for `S >= m/a_1`. (Program: `exponential_cutoff_versus_a_power_threshold`.) So this part of `S0`
is **explicit**: `S >= m/a_1`, with `a_1` from section 5.

**186 section 4 and 187 section 5.** The sequences here ("for each fixed rational
`0 < epsilon < 1`", "positive order `nu` at most `2b`") are the arithmetic ones. They are replaced
by the tree EA of h7, with the fractional-order variant that h7 lists as weak spot 4 (not rewritten).
I add no rate there. The order `2 + epsilon` of the clock alternative must come from the tree, so
D3 for 187 is tied to EA.

## 7. What remains, precisely

* **G1.** `b_j <= c^j (j!)^alpha`, from a majorant recursion for the normal form of note 122 section 2.
  Not needed for computability (Prop 1). Needed for the size of `S0`.
* **G2.** The box of note 122 on the stopped interval of note 186, with explicit `M`. Needs D2.
* **G3.** Circuit laws (a) to (e) of h322 with a named constant `C` (and J2, J3).
* **G4.** The Gronwall step of section 4 (iv). Hand, routine. Not in the program.
* **G5.** The values (or computable bounds) of `b0, B, J, C_i`, as in the list of section 5.
* **G6.** A positive lower bound for `eps_H`. One number, absolute.
* **G7.** The arithmetic tree EA.
* The sub-step `v -> 0` of note 184 section 5, in explicit form (it follows Lemma A, I expect).
* The `R_stop ~ S/|t|` join in section 6.

**Corrected form of D1 to D3.**

* D1: computable `E_k` from Prop 1. The closed form is optional.
* D2: `a = b0/(B+J+11)`, `p0, d0, eta` from I2 to I4, and one absolute `eps_H`.
* D3: alignment modulus `~ sqrt(d + p)` from Lemma B'. Exponent `m = ceil(K_0/2)`. The arithmetic sequences wait on EA.

## 8. Weak spots, stated

1. Lemma B' (iii) takes the rotation law `k' = c k x m` from h322 (a) as exact on a window of
   `3.2 pi`. Gronwall's step is not written in the program. The constant `e^T` with `T ~ 10` is
   large, about `1.5 * 10^4`, so `p_*` is tiny. Explicit, but not practical.
2. In Prop 1 the factor `(j + 3 k_m + 1)` and the constants `Lam` are from note 122 as printed. I
   did not rederive the bracket norms. If they are wrong, only `E_k` changes.
3. The reading that `M = 1+5K` still bounds the box on the stopped interval is G2. The check that this
   is not circular (section 3) is by hand and short.
4. `eps_H`: the only point where I rest on a quoted theorem I did not open. If its hypotheses
   in note 184 are stated for a different norm or a different twist than the normalised one, the
   claim "absolute number" needs redoing. I read the normalised form in note 184 section 4 and I take it as written.
5. The lower bound `1/25` in section 4 (iii) is not sharp (the four cases have slack). No proof rests on a sharper value.
6. The Cauchy sketch (G1) predicts `alpha = 1`. I have not shown it, and it may fail
   if the Lie triangle needs more than `j/2` nested brackets.

## 9. Program

`uv run totum three_bodies/leaves/r2-g6c-d1-d3-effective-constants-dynamics.totum.py` checks 17
theorems. It reports "not finished" because of the seven named sorries G1 to G7. `--sorries` lists those
seven and nothing else. I did not run `--sorries` on `general_theorem.totum.py` since I changed nothing
it uses.
