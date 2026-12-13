# h4-k5. The radial column scalar on the apsidal family: per-prime dichotomy, field descent, degenerate launches

Serves the k5 tie sign / the repair of [note 187](../notes/187-b-apsidal-reflection.md), obligation (8): the radial
term is a **possibly zero** multiple of `phi`. Kind: computation. Tractable 4/5. Fifth pass; it repairs the fourth
after an independent check.

Program: [h4-k5-tie-radial-column-dichotomy.chem.py](h4-k5-tie-radial-column-dichotomy.chem.py). I ran
`uv run chemlean`, `uv run chemlean --sorries`, `uv run ruff check` and `uv run ruff format --check` on **this file
only**; the output is reported at the end of this section. I did not run `general_theorem.chem.py` or the test suite.

**Status: proved-conditional.** The proof is complete given the read joins NF, OR, AR, W0, C3, C2-SHIFT,
POISSON and STRUCT, and the two textbook joins (LAGRANGE, DIRICHLET). **Strict closure is not met.** The new
content of this pass is that the b-row argument is **structured rather than a flat read**: its polynomial algebra
(facts (A) and (B)) is checked in a model. Its remaining inputs are named, not hidden: the b-row vanishing rests
on the initial chart fact **C3** *plus* the half-period-shift read **C2-SHIFT** (Qbar even in eps), the
theta-independence of the inner Poisson matrix **POISSON**, and the structural read **STRUCT** (the row is one
mean-quadrupole bracket on a quantity built from its initial component). The residual is therefore **C3 plus
these three reads, not C3 alone**. Shown: the radial column scalar is exactly
`kappa_p e_1(t^p)`, so its t-exponents are multiples of `p`; the row constant is `-c (M_p/p)` and the signed-time
scalar is `kappa_p = -i c (M_p/p)` (the `-i` is the `i sigma` of the signed-time difference, a unit); exactly one of
two cases holds at each selected prime, (a) present at difference exactly 5, (b) absent through difference `5 + p/l`
(above 6 for `p > l`); the even-row function factor is nonzero at the constant point (Lemma Q); the reduction to
`F_p` and the finite bad set `B(A)` are explicit; the odd rows vanish (section 7); the b-row vanishes (section 8).
No step needs the false "`c_+ - c_-` nonzero at all large `p`".

Check output. `uv run chemlean three_bodies/leaves/h4-k5-tie-radial-column-dichotomy.chem.py` prints
`not finished (51 theorems; resting 15 on sorry)`. `uv run chemlean --sorries ...` prints the same and lists exactly
ten named apologies, `NF`, `OR`, `C2-SHIFT`, `POISSON`, `C3`, `STRUCT`, `AR`, `W0`, `LAGRANGE`, `DIRICHLET`. The
theorems resting on them are those ten plus `mean_quadrupole_is_even_in_the_eccentricity`,
`the_mean_quadrupole_bracket_has_its_e_entries_in_the_ideal`, `id_the_b_positive_row_vanishes`,
`formula_3_of_note_129_from_the_recurrence` and `radial_column_scalar_is_kappa_p_e_1_of_t_to_the_p`. The program
passes `ruff check` and `ruff format --check`. I ran neither the test suite nor `--sorries` on
`general_theorem.chem.py`. The markdown file is under 500 lines. Only the two owned files were written; no commit.

**Notation.** In this file `e_1`, `e_2` are the components of the **outer** launch vector `e = Y` (as in
`e_1(t^p)` in the lemma). The **inner** eccentricity vector is written `eps = (eps_1, eps_2)`, and the ideal of
section 8 is `I = (eps_1, eps_2)`. The two objects never share a name.

## What the check of the fourth pass found, and the repairs

* **The "residual = C3 alone" claim was overstated.** The ideal-algebra theorems were partly vacuous: fact (A)
  checked an index-parity tautology, and `mean_quadrupole_is_even_in_the_eccentricity` returned only the `P_2`
  parity. Repaired: fact (A) is checked on explicit polynomials; C2-SHIFT (the half-period shift), POISSON (the
  `theta`-independence of the inner Poisson matrix) and STRUCT (the one-bracket structure) are named sorries, so
  the residual is stated as C3 plus these three reads, not C3 alone.
* **Notation collision.** The outer `e_1,e_2` and the inner eccentricity shared a name. Repaired: the inner vector
  is `eps = (eps_1, eps_2)`, and the ideal is `I = (eps_1, eps_2)`.
* **Load-bearing inputs.** C3, J6 and AR/W0 remain unproven; they are named, not hidden.

## What the second attempt got wrong, and the fixes kept

The independent check found a defect in the second attempt. Section 6 wrote "by the hypothesis `w = 0` the functions
`D^m(1/R)(e(t), z(t))` vanish as series for odd `m`" and used this in the assembly. The check gave a counterexample:
in the chart of note 187 section 2, `R = 1+u^2`, `aT = u+u^3/3`, one has `h = Y·V = 2au != 0` and
`D(1/R) = -h u^3 != 0`, so `D^m(1/R)` is a **nonzero odd series** for odd `m`; and for odd `m` the sigma sum is
`-i e_2(t^p) != 0`, so the odd row would be nonzero. The check concluded the lemma is false as stated.

**The reading the row formula uses.** The row formula (3) of note 129 has `(B0^(j+1) R^-1)(e, z)`: it evaluates
`D^(j+1)(1/R)` **at the launch state** `Y = e`, `V = z`, `R = 1`, a number, not the orbit function
`D^(j+1)(1/R)(T)` at a general time `T`. Note 129 section 4 confirms the convention ("The differentiation here
precedes evaluation at `Y = e`, `V = z`, `R = 1`"). So `D^m(1/R)(e, z)` is the m-th Kepler-flow derivative of
`1/R` **at the point** `(e, z)`. On the apsidal family the launch has `e·z = w = Y·V = 0` (note 187 section 1;
note 186 section 1 writes `μ <= |w|` as a **launch** condition and its section 5 says "an apsidal launch can have
`w = 0`"). At any point with `h = 0`, `D^m(1/R) = 0` for odd `m`, by the h-parity of the flow (section 7). So the
row value is `0` for odd `m`.

The check's counterexample is the **orbit** function `D(1/R)(T)` at `u != 0`, a point of the orbit other than the
launch. The row formula never uses such a point: it uses the launch state. Its `h = 2au` is the **Kepler-flow**
derivative of `h` away from the apsis; the flow direction is not the direction in which the launch data `(e, z)`
vary. The product `(-i i^m e_2(t^p)) · (D^m(1/R)(e,z))` is zero because the second factor is zero at every launch
of the family. The check's program theorem `two_projections_add_to_the_first_component` records `e·g_+ - e·g_- =
-i e_2`, and the program here checks both halves side by side (`sigma_sum_parities_on_the_arc`,
`odd_row_is_annihilated_by_the_launch_h_parity`).

**What is kept from the third attempt.** The sign is `-c (M_p/p)` (the `-i` belongs to the signed-time difference);
the odd-row vanishing is stated at the launch state with its hypothesis named; `W0` is a named join; Lemma Q is
unchanged; the Frobenius step, the dichotomy, the Wieferich arithmetic and the degenerate-launch coverage are kept.

## The statement, made exact

Fix the apsidal launch family of note 187 section 1 (note 186's height bound, `E <= -1/4`, weak floor, tilt,
`|nl|` and `|n^2-l^2|` bounded below) **with the identity `w = Y·V = 0` imposed**, and its descent arc `e(t)`,
`z(t)`. Write `R = 1+u^2`, `h = Y·V`, `v = V·V`.

**Lemma (radial column).** At each selected prime `p` outside the bad set `B(A)` of Lemma B (section 6), in row
`m = j+1` of the order `N-1 = 2p+5+3j` residue of note 129 (3),

    p^j J  =  (common unit) · (-c) (M_p/p) · i^m · e_1(t^p) · D^m(1/R)(e(t),z(t))  mod p,   m even,
           =  0                                                                  mod p,   m odd,

where `D = B0` is the outer Kepler flow derivative, `e_1` is the first component of `e` in the binary axes
(`e_1(0) = N_1`), and the common unit is shared by both signs `sigma` and all rows of one `j`. In signed time

    c_+ - c_- = -i c (M_p/p) e_1(t^p),                                                        (★)

so the signed-time scalar is `kappa_p e_1(t^p)` with `kappa_p = -i c (M_p/p)`, a **possibly zero** multiple of
`phi = a (1/R)' / R`. Here the **scalar** is the series `kappa_p e_1(t^p)`, whose terms sit only at t-degrees
`0, p, 2p, ...`; the **row** is that scalar times the function factor `D^m(1/R)(e(t),z(t))`. By Lemma Q the
function factor has the nonzero constant term `c_{m/2} K^{m/2}` at the constant point, so the row's first order is
the scalar's first order. Exactly one case holds at each selected prime.

* **(a)** `kappa_p N_1 != 0` in `F_p`. The scalar has a nonzero term at t-degree 0, so the radial term is
  **present at difference exactly 5** with nonzero scalar; its next term, if the series continues, is at t-degree
  `p`, i.e. at difference `5 + p/l`. So its nonzero terms are at differences `5, 5 + p/l, 5 + 2p/l, ...` and there
  is no term strictly between `5` and `5 + p/l`.
* **(b)** `kappa_p N_1 = 0` in `F_p`. The term at t-degree 0 is gone and the first possible term is at t-degree
  `p`, i.e. at difference `5 + p/l`, which exceeds 6 as soon as `p > l`. The radial term is absent through every
  difference `<= 6`.

In (a) and (b) the function factor is the same and nonzero at the constant point, so it neither creates nor removes
a first order: the dichotomy is a dichotomy of the scalar. Case (b) contains `N_1 = 0` for **every** prime, and the
Wieferich primes of the mass ratio when `N_1 != 0`. It is a statement about one prime, never a nonvanishing claim
over primes.

## Joins made by reading (no program checks these; each is a named `sorry`)

* **NF. The normal form scheme.** The Hamiltonian normalizes exactly below the cutoff `7p/6` to `H_i + Z_0 + H_1`;
  every coefficient through order `N` is integral at `p` except for divisions by frequencies `+-p`; `Z_0 = f B +`
  tides; the high generators act linearly since twice the cutoff exceeds `N`; the low inverse steps are integral
  and raise order. Notes 129 section 2, 126 section 1, 74 section 2. **Read.** The integrality of the chart is not
  rederived; the recurrence that follows from NF **is** derived here (section 3).
* **OR. Order rules and the frequency bound.** A tide of degree `l` has order `2l+2`; an inner bracket adds none,
  an outer bracket adds 1, an `f B` bracket adds 3; Taylor degree `a` costs `5a`; jet degree `k <= b+a`; a term of
  angular degree `L` and jet degree `k` has frequency `|h| <= L+k`, with `h = L mod 2` when `k = 0`, by rotation
  equivariance. Note 74 sections 2, 3 (its (2)), note 129 section 2. **Read.** The weight `+3` of an `f B` bracket
  is checked here (section 3, `each_flow_derivative_raises_the_order_by_three`).
* **C3. The initial frequency component of the b-row is eccentricity-linear.** The b-row (`r = 2` tides of
  multipole sum `L = p-1`, one further mean quadrupole, jet degree `k = 1`, so `L+k = p` saturated) has its initial
  frequency-`(sigma p)` component linear in the inner eccentricity, i.e. in the ideal `I = (eps_1, eps_2)`. Note 74
  section 4, note 129 section 3 last paragraph. **Read.**
* **C2-SHIFT. `Q̄` is even in `eps`.** Negating the inner eccentricity vector `eps -> -eps` runs the same ellipse
  half a period out of phase, so the `theta`-mean of a `q`-parity-invariant integrand is unchanged. Note 74 section
  4, note 129 section 3. **Read**; only the `P_2` parity feeding it is checked.
* **POISSON. The inner Poisson matrix is `theta`-independent.** Chart fact, note 74 section 2. **Read.** This is what
  lets a `sigma`-odd, `theta`-independent quantity be read as odd in `eps`.
* **STRUCT. The b-row is one mean-quadrupole bracket on its initial component.** Note 129 section 3. **Read**; the
  row's structure is not rederived here.
* **AR. The arc.** The descent produces `e(t)`, `z(t)` as algebraic power series over a number field containing
  `i`, with finitely many denominator primes (note 124 section 4, its elementary step reproduced here in section 6;
  note 74 section 6). That the descent of notes 186 and 187 produces such an arc is read in note 187 section 2.
  **Note 186 is not read in full.**
* **W0. `w = 0` on the arc.** The apsidal family is defined by the launch equation `Y·V = 0`; the arc's points
  `(e(t), z(t))` are launch states, so `e(t)·z(t) = 0` for every `t`. Note 187 section 1 and section 2 ("impose
  the identity `w = 0`"), note 186 section 1 and section 5. **Read.** This is what makes the odd rows vanish
  (section 7); it is not optional.
* **LAGRANGE. Lagrange inversion.** The Taylor coefficients of the inverse of `t = alpha(tau + tau^3/3)` are given
  by Lagrange-Bürmann inversion. Textbook; used only in Lemma Q. The positivity sum and the resulting nonvanishing
  are shown here; only the inversion theorem is quoted.
* **DIRICHLET. Infinitely many split primes.** There are infinitely many primes `p = 1 mod 4` with a ring map
  `O[1/d] -> F_p`. Textbook; used only to pass from the finite bad set `B(A)` to one usable selected prime. The
  program's window check is evidence only.

### Sources

| Source | Status |
| --- | --- |
| Note 129 sections 1 to 6 | read in full; (3) rederived here given NF, OR, ID |
| Note 74 sections 1 to 5 | read; its order rules and frequency bound (2) are OR, its section 2 is the chart and POISSON, its section 4 is C3/C2-SHIFT |
| Note 126 section 1 (recurrence, `B_0`, division by `sigma i p`) | read |
| Note 124 section 4 (reduction to the prime field) | read; its elementary step reproduced |
| Note 130 sections 1 to 4 (arcs, `E_σ`, order table, constant point) | read |
| Note 186 sections 1, 5 (launch conditions, `w = 0`; apsidal launches) | read in part |
| Note 187 sections 1 to 5 | read |
| Notes 127, 128, 181, 185 | **not read**; nothing here rests on them (127's Legendre drop is proved in section 4) |
| Legendre generating function, Lucas, Fermat, `(x+y)^p = x^p+y^p` | textbook; proved in place |
| Lagrange-Bürmann inversion, Dirichlet/Chebotarev | textbook; named joins LAGRANGE, DIRICHLET |
| Wieferich primes 1093, 3511 (base 2) | known; found here by exact search (window evidence) |
| Silverman (1988), abc implies infinitely many non-Wieferich primes | **quoted only; nothing rests on it** |
| Wieferich finiteness/infinitude | open; **not used** |

## 1. The framework (NF, AR, W0)

NF and AR are the normal form and the arc; W0 says the arc is a family of apsidal launches. Granting them, the
radial column is computed from note 129 (3) as follows. NF produces `chi = delta^{-1}[(1-M)H_1 + {Z_0, chi}]`; AR
lets the coefficients be reduced at the prime; W0 makes the odd rows vanish (section 7). None of the three mentions
the **value** of `kappa_p`, so none can carry the false global claim.

## 2. S1: the frequency-(sigma p) tide, exactly

**The tide.** On `|q| = 1`, `U = -c sum_l M_l R^(-l-1) P_l(Y.q/R)`, `M_l = alpha(-gamma)^l + gamma alpha^l`, from
the Legendre generating function (`tide_mass_moment_and_dipole`). The dipole `M_1 = 0`.

**Its frequency-`(sigma p)` part.** Write `q = sum_sigma g_sigma e^(i sigma theta)`, `g_sigma = (1,-sigma i,0)/2`,
`G_sigma = Y.g_sigma`. Then `Y.q = G_+ e^(i theta) + G_- e^(-i theta)`. `P_p` has only monomials `x^n`, `n <= p`,
`n = p mod 2`, and `x^n` carries frequencies `2k-n`, `0 <= k <= n`, reaching `+-p` only at `n = p`. So the
frequency-`sigma p` part of `P_p(Y.q/R)` is exactly `lambda_p (G_sigma/R)^p`, `lambda_p = binom(2p,p)/2^p`
(`single_tide_sigma_p_part_is_exactly_lambda_G_sigma_to_the_p`, exact for `p < 60`; the argument is general).
Hence `H_1^sigma = -c M_p lambda_p G_sigma^p R^(-2p-1) e^(i sigma p theta)`.

**One factor p.** `binom(2p,p) = 2 mod p` and `2^p = 2 mod p`, so `lambda_p = 1 mod p`
(`top_coefficient_of_legendre_p_is_checked_mod_p`, `p < 3000`). `p` divides `M_p` by Fermat for all large `p`. So
`H_1^sigma/p = -c (M_p/p) G_sigma^p R^(-2p-1) e^(i sigma p theta) mod p`. This is the `loss = 1` of the main row.

## 3. S2: the recurrence, its divisions, and one convention

**Recurrence.** Take NF, `chi` the sum of the high generators. Through order `N`,
`exp({.,chi})(H_i+Z_0+H_1) = H_i+Z_0+H_1+{H_i,chi}+{Z_0,chi}`. With `delta chi = -{H_i,chi}` and
`{Z_0,.}` preserving frequency, `chi = delta^{-1}[(1-M)H_1 + {Z_0,chi}]`, and `f J` contains `Z_0 + M H_1 -
{Z_0,chi}`.

**Solving.** On `e^(i sigma p theta)F`, `delta` multiplies by `i sigma p` on the circle; `{fB,F} = -+ f B_0 F`
with `B_0 = D`, the outer Kepler flow derivative (no sign ambiguity). Taking only `f B` brackets (`b = 0`),
induction gives `chi_n = (-+ f B_0/(i sigma p))^n H_1^sigma/(i sigma p)`, and the last bracket gives

    -{fB,chi_j}/f = -(-+1)^(j+1) f^j (i sigma p)^(-(j+1)) B_0^(j+1) H_1^sigma.               (II)

The program checks (II) exactly over Gaussian rationals for both sign conventions of `delta`, both of the bracket,
both `sigma`, `j = 0..5`, `p = 5,7,13`, two `H` (`recurrence_gives_j_plus_one_divisions_and_flow_derivatives`).
Counts: exactly `j+1` divisions by `(sigma i p)` and `j+1` derivatives `B_0` (`n = k`); the sign `(-+1)^(j+1)` is
the same for `sigma = +-1`, and the `sigma`-dependence is `sigma^(j+1)` only, so the column ratio is `(-1)^(j+1)`
(`column_ratio_is_minus_one_to_the_j_plus_one`). In note 129's normalization the factor is
`(-1/(sigma i))^(j+1) = (sigma i)^(j+1)`.

**Order.** `D` has weight `+3` in `s` (`u = 1/R` weighs 2, `h` weighs `-1`, `v` weighs 2), so each `f B` bracket
adds 3 and the main row has order `2p+2+3J_0 = N-1` at `J_0 = j+1`
(`each_flow_derivative_raises_the_order_by_three`).

**The p-th power leaves the brackets.** `D(g^p F) = g^p D F + p g^(p-1)(Dg)F`, so mod `p` a p-th power is frozen:
`D^(j+1)(G_sigma^p R^(-2p) R^(-1)) = G_sigma^p R^(-2p) D^(j+1)R^(-1)`
(`pth_power_leaves_the_brackets_mod_p`). Evaluating at the launch (`Y = e`, `V = z`, `R = 1`), with (I), (II)
and one factor `p` from `M_p`,

    p^j J_(N-1) = (unit) (-c)(M_p/p) sum_sigma (-1/(sigma i))^(j+1) (e.g_sigma)^p (D^(j+1)R^(-1))(e,z) mod p,

the unit common to both `sigma`. This is (3) of note 129, given that the main row is the only row (section 4).

## 4. S3 reduced to OR: only the main row and one extra row

**Inequality (2).** A row has `r` tides of multipole sum `L` in its initial component, `b` further tides, Taylor
degree `a`, jet degree `k <= b+a`, `J_0` brackets with `f B`, and `d` outer brackets between two tide-carrying
parts. OR gives its order `2L+2r+6b+3J_0+d+5a` and survival `J_0+b >= j+loss`. Subtracting
`3(J_0+b-j-loss) >= 0` from "order `<= 2p+6+3j`" gives (2) of note 129,
`2r + b + 3a + 2(L-p+b+a) + 3 loss + d <= 6` (`inequality_two_from_the_two_counts`). For order `<= N-1` the
right side is 5.

**The losses (proved from OR).** *Legendre drop:* for `n < p`, `P_n mod p` has degree `<= p-1-n`, since
`P_n = sum_k binom(n,k) binom(n+k,k)((x-1)/2)^k` and `p | binom(n+k,k)` when `n+k >= p`, `k <= n < p`
(`legendre_below_p_drops_degree_mod_p`); this proves note 129's "reduces to `P_(p-1-L)`" without note 127.
`r = 1, L = p`: `p | M_p`, `loss = 1`. `r = 1, p-k <= L < p`: the reduced angular degree is `<= p-1-L`, so the
frequency is `< p`, `loss = 1`. `r = 2, L = p, k = 0`: `loss = 1` (`losses_for_the_count`).

**The search.** With these losses, (2) with right side 5 leaves finitely many `(r,b,a,k,L-p,d)` **independent of
`p` and `j`** (`hand_bound_on_the_row_data`). The program lists every such row with survival and order `<= N-1`
for `p = 101, 103, 107`, `j = 3..8` (`only_two_rows_at_order_N_minus_one`). Exactly two remain, both at order
exactly `N-1`:

    main row:  r = 1, b = 0, a = 0, k = 0, L = p,   J_0 = j+1, d = 0, loss = 1;
    b-row:     r = 2, b = 1, a = 0, k = 1, L = p-1, J_0 = j-1, d = 0, loss = 0.

The b-row **vanishes**, given in section 8 the initial chart fact C3 and the reads C2-SHIFT, POISSON and STRUCT,
together with the checked algebra of facts (A), (B) and the `sigma` involution. Both losses matter. So the inputs
specific to the radial column are OR, C3, C2-SHIFT, POISSON and STRUCT; no step refers to `kappa_p`'s value.

## 5. Lemma Q: the constant-point radial derivative is nonzero

At the constant point the outer energy is zero and the scaled velocity has square `2K` (note 129 section 5), with
`w = 0`: the periapsis of a zero-energy Kepler orbit, periapsis radius `1`, angular momentum `L^2 = 2K`.

**Explicit parabola.** With true anomaly `theta`, `R = 2/(1+cos theta) = 1 + tau^2`, `tau = tan(theta/2)`, so
`u = 1/R = 1/(1+tau^2)`. The angular momentum is `L = R^2 theta'`, so `t = (2/L)(tau + tau^3/3)`, i.e.
`t = sqrt(2/K)(tau + tau^3/3)`.

**Lagrange inversion (LAGRANGE).** Put `T = t^2`, `X = tau^2`; then `T = (2/K) X (1+X/3)^2`, so
`X = (T/(2/K)) (1+X/3)^(-2)`. For `f(X) = 1/(1+X)`, Lagrange-Bürmann gives

    [T^n] u = (K/2)^n * b_n,     b_n = (1/n) [X^(n-1)] (-1/(1+X)^2) (1+X/3)^(-2n).

**The coefficient is nonzero.** `-1/(1+X)^2 = sum_i (-1)^(i+1)(i+1) X^i` and
`(1+X/3)^(-2n) = sum_j (-1)^j binom(2n+j-1,j) X^j / 3^j`; the coefficient of `X^(n-1)` is `(-1)^n S_n` with
`S_n = sum_{i+j=n-1} (i+1) binom(2n+j-1,j) / 3^j`, a sum of **positive** rationals. So `b_n = (-1)^n S_n / n != 0`
and `c_n = (2n)! b_n / 2^n != 0`. Hence

    D^(2n)(1/R) at the constant point = c_n K^n,   c_n != 0;   D^(2n+1)(1/R) = 0 there.

The program checks `c_n = (-1)^n prod_{k=1}^{n-1} binom(3k+2,2)` for `n <= 12`
(`constant_point_radial_derivative_is_c_n_K_to_the_n`) and the positivity sum and sign for `n <= 14`
(`lagrange_coefficient_has_alternating_sign_and_matches_c_n`). Since `K = 1+c > 0` is a fixed rational,
`c_n K^n != 0` in `Q` and reduces nonzero mod `p` outside a finite set. So the even-row function factor is nonzero
at the constant point.

## 6. S4: the field descent, the bad set B(A), the (Q-fixed) quantifier

**Reduction.** By AR the arc's coefficients, `i`, and the required reciprocals lie in one number field, in a ring
`O[1/d]`. Note 124 section 4 gives infinitely many primes `p` with a ring map `O[1/d] -> F_p`: given `f` integral
with `f(a) != 0` and listed primes of product `M`, `f(a+Mf(a)k)/f(a) = 1 mod M`, so for large `k` it has a prime
factor outside the list at which `f` has a root (`schur_step_gives_a_new_prime_with_a_root`). Since `i` maps to a
root of `x^2+1`, every selected prime has `p = 1 mod 4`.

**The bad set.** Reduction is a ring map, so it preserves every polynomial identity. A **nonzero** algebraic
number reduces to zero only at primes dividing its norm, a nonzero integer
(`bad_set_from_a_nonzero_integer_is_finite_and_small`). So the finite set

    B(A) = { primes dividing N(a) : a in the finite list of nonzero pole coefficients, minors,
            K, the launch data denominators, and i^2+1 }  ∪  { p <= 6l }

is finite and explicit. Outside it every nonzero scalar stays nonzero and every full-rank minor stays full-rank.
For the radial part only `N_1`, `c_n`, `K` and (case by case) `M_p/p` enter; `M_p/p` is a unit except at the
Wieferich primes, which are case (b).

**(Q-fixed) at the constant point.** The wieferich audit's J4 asks whether the arc is fixed before `p`
(Q-fixed) or after (Q-circular). **At the constant point this question does not arise.** The constant point is the
`t = 0` term of the arc, i.e. the limiting launch data `(N, P, |z|^2 = 2K, K)`, determined by the rational input
independently of `p`. Note 187 section 4 says the first order below six is *evaluated at the constant point*
because no scalar has a lower nonzero term. So that comparison uses only fixed data, and its bad set is `B(A)`,
finite and independent of `p`. A selected prime outside `B(A)` exists by DIRICHLET
(`a_selected_prime_outside_a_finite_bad_set_exists` is window evidence).

**(Q-fixed) on the whole arc, and the residual J6.** The radial-column computation above is per-prime; it does
**not** by itself supply (Q-fixed) for the whole arc. If the arc and its finite derivative list are fixed before
`p_j` (as note 186 section 8, note 187 section 4 and note 181 section 2 intend), then a single usable prime
outside `B(A)` gives the contradiction, and the argument never quantifies over primes. If instead the arc is built
after `p_j` from a truncation order depending on `p_j` (Q-circular), then `B(A_j)` moves with the arc and "exists
`p_j` outside `B(A_j)`" is not immediate. What this leaf needs is only the fixed-arc form; the residual is the lift
hypothesis **J6** (that the equations `(E_p)` hold at `p_j` for the member `S_j`), which is the **output of the
descent** (notes 125, 126 section 4, 129 section 6), quoted and not re-proved here. **The radial column does not
create the J6 gap and cannot close it:** it is the same gap that the non-radial rows have, and it is a property of
the descent, not of the radial scalar.

## 7. The two parities, the Frobenius step, and the odd rows

**The sigma sum, both parities.** With `h_sigma = (e.g_sigma)^p`, for `m = j+1`,

    sum_sigma (-1/(sigma i))^m h_sigma = i^m (h_+ + h_-)  for m even,  = i^m (h_+ - h_-)  for m odd,

since `(-1/(sigma i))^m = (sigma i)^m = sigma^m i^m`. On the arc, by Frobenius (`h(t)^p = h(t^p)` in
`F_p[[t]]`, `pth_power_of_a_prime_field_series_is_its_value_at_t_to_the_p`), `h_+ + h_- = e_1(t^p)` and
`h_+ - h_- = -i e_2(t^p)` (`two_projections_add_to_the_first_component`; `g_+ + g_- = e_1`,
`g_+ - g_- = -i e_2`). So the sigma sum is `i^m e_1(t^p)` for even `m` and `-i i^m e_2(t^p)` for odd `m`
(`sigma_sum_parities_on_the_arc`).

**The h-parity of the flow; the odd rows vanish.** With `u = 1/R`, `h = Y.V`, `v = V.V`:
`D u = -h u^3`, `D h = v - K u`, `D v = -2K h u^3`. Each rule flips the `h`-parity, so every monomial of `D^m u`
has `h`-degree `= m mod 2` (this holds for **all** `m`: `the_flow_flips_the_h_parity_of_every_monomial` verifies
the per-monomial rule `h`-degree `b -> b+-1`, which is the induction step; the earlier count `m <= 14` is only a
window). Hence at every point with `h = 0` — in particular at every launch of the apsidal arc, by W0 —
`D^m(1/R) = 0` for odd `m`. For even `m` the `h`-free part is a **nonzero polynomial**, but its value need not be
nonzero at every `h = 0` point (e.g. at `u = 1`, `v = K` it is `u^3(K u - v) = 0`); it is nonzero at the
**constant point** (`v = 2K`, `u = 1`), where it equals `c_{m/2} K^{m/2} != 0` (Lemma Q, section 5). So the odd
row is the product `(-i i^m) e_2(t^p) · D^m(1/R)(e,z) = 0`
(`odd_flow_derivatives_of_one_over_R_vanish_where_h_is_zero`, `odd_row_is_annihilated_by_the_launch_h_parity`).

**The even row and the signed-time difference.** For `m` even the row is `-c (M_p/p) i^m e_1(t^p) D^m(1/R)(e,z)`.
In signed time `d^j/dT^j f'(sigma T) = sigma^j f^(j+1)(sigma T)`, so the scalar of `f'(sigma T)` in column `sigma`
is `c_sigma = -c (M_p/p) i sigma h_sigma`; at an apsis `f` is even, so `f'(sigma T) = sigma f'(T)` and
`c_+ f'(T) + c_- f'(-T) = (c_+ - c_-) f'(T)`, with `c_+ - c_- = -i c (M_p/p)(h_+ + h_-)`
(`sign_convention_signed_time_is_the_row_sum`, `sigma_squared_makes_the_signed_time_difference_a_sum`). At
`R = 1`, `v = 2K` this gives `D^2 u = 3w^2-K`, `D^3 u = 5w(2K-3w^2)`, the formulas of note 129 section 5
(`second_and_third_derivatives_match_note_129`); with `w = 0` the odd one is `0` and the even one is `-K`. The
**row constant is `-c (M_p/p)`**; the extra `-i` in (★) is the `i sigma` of the signed-time difference, a unit.

**Frobenius.** Reduction is a ring map, so `(e.g_sigma)^p` reduces to the `p`-th power of the reduced series, and
for `h` in `F_p[[t]]`, `h(t)^p = h(t^p)` (Fermat on coefficients, `(x+y)^p = x^p+y^p`). Since `g_+ + g_- =
(1,0,0)`, `h_+ + h_- = e_1(t^p)`. This is (★).

## 8. ID, structured: the b-row vanishes, and what it still rests on

Note 129 section 3 and note 74 section 4 kill the b-row (`r = 2`, `b = 1`, `L = p-1`, `k = 1`) by the
mean-quadrupole ideal. The earlier passes recorded that as a flat read. Here its algebra is checked and its
remaining inputs are named. The **inner** eccentricity is `eps = (eps_1, eps_2)`; `I = (eps_1, eps_2)` is the ideal
of functions vanishing at zero inner eccentricity. (The **outer** launch vector is `e = Y`, a different object.)

**Setup.** On the inner Kepler chart of note 74 section 2 the coordinates are `(a, n_1, n_2, eps_1, eps_2, theta)`;
by POISSON the Poisson matrix is independent of `theta`; the outer variables `(Y,V)` are a direct product (outer and
inner brackets vanish). By STRUCT the b-row carries exactly **one** mean-quadrupole bracket (`J_0 + b = j + loss`)
and is otherwise built from its initial frequency component by the outer bracket `{fB,.}`, the Kepler primitive
`delta^{-1}`, the mean `M` and products.

**Fact (A) (eps-odd lies in I).** A polynomial `P(a, n, eps)` with `P(a, n, -eps) = -P(a, n, eps)` has only
odd-degree monomials in `eps`, so it carries a factor of `eps_1` or `eps_2`: `P in I` and `P(a,n,0) = 0`. Checked
on explicit polynomials (`an_e_odd_function_lies_in_the_eccentricity_ideal`), not by an index-parity tautology.

**Fact (B) (closure).** If `{f, eps_i} in I` for `i = 1, 2`, then `{f, I} ⊂ I`: for `g = eps_i h`,
`{f, eps_i h} = {f,eps_i} h + eps_i {f,h} in I` because `I` is an ideal. The model check
`a_bracket_whose_e_entries_lie_in_the_ideal_preserves_it` verifies it.

**C2 (Q̄ even in eps).** `P_2` is even and `|q|` is invariant under `q -> -q`, so the degree-2 tidal integrand is
`q`-parity invariant (`tidal_legendre_factor_has_parity_l`). By C2-SHIFT, negating `eps` runs the same ellipse
half a period on, so the `theta`-mean is unchanged: `Q̄(a,n,-eps) = Q̄(a,n,eps)`
(`mean_quadrupole_is_even_in_the_eccentricity`).

**Fact `sigma`.** The inner inversion `sigma : (q,u) -> (-q,-u)` is a linear symplectic involution with `dq ^ du`
preserved; it fixes `a` and `n` (energy, `L = q x u`) and reverses `eps = (u x L)/nu - q/|q|`
(`inner_inversion_reverses_the_eccentricity_vector`, checked on sample states). So a `theta`-independent function
odd under `sigma` is odd in `eps`, hence in `I` by (A).

**`{Q̄, eps_i} in I`.** `Q̄` is `theta`-independent (a mean) and `sigma`-invariant (C2). Since `sigma` is symplectic,
`{Q̄, eps_i}(sigma x) = {Q̄ o sigma, eps_i o sigma}(x) = {Q̄, -eps_i}(x) = -{Q̄,eps_i}(x)`, so `{Q̄,eps_i}` is
`sigma`-odd. By POISSON it is also `theta`-independent, hence odd in `eps`, hence in `I`
(`the_mean_quadrupole_bracket_has_its_e_entries_in_the_ideal`). No individual Poisson entry is needed, only
POISSON's `theta`-independence; the earlier draft's chart fact `C1` is dropped.

**`{fB, eps_i} = 0`.** `fB` is outer and `eps_i` inner; the two decouple, so the bracket vanishes, hence lies in `I`.

**`delta^{-1} I ⊂ I`.** `eps` is a constant of the Kepler flow, so `delta eps_i = {eps_i, H_i} = 0` and
`delta^{-1}(eps_i g) = eps_i delta^{-1}(g) in I`. The mean and mean-removal preserve `I` (`M(eps_i g) = eps_i M(g)`).

**Conclusion.** By STRUCT the b-row is one `{Q̄,.}` bracket on a quantity built from the initial component by
`{fB,.}`, `delta^{-1}`, `M` and products. Each operation preserves `I` (facts (B), `{fB,eps_i}=0`,
`delta^{-1}I ⊂ I`, `MI ⊂ I`), and the initial component lies in `I` by C3. So the row lies in `I` and vanishes on
the circle `eps = 0`. This is `id_the_b_positive_row_vanishes`. The residual is C3 **plus** C2-SHIFT, POISSON and
STRUCT: the ideal algebra is checked, but these three reads (and the initial-component chart fact) are not.

## 9. The dichotomy, the two refutations, the degenerate launches

**The dichotomy.** Let `kappa_p = -i c (M_p/p)` in `F_p` (signed time), `N_1 = e_1(0)`. The scalar
`kappa_p e_1(t^p)` has terms only at t-degrees `0, p, 2p, ...`. Exactly one case holds
(`radial_scalar_present_at_zero_or_absent_below_p`, `dichotomy_is_the_only_radial_input_besides_the_killing_row`):
(a) `kappa_p N_1 != 0`: a nonzero term at t-degree 0, difference exactly 5; (b) `kappa_p N_1 = 0`: no term below
`t^p`, i.e. none below difference `5 + p/l`, which is above 6 for `p > l`.

**When `kappa_p = 0`.** With `alpha : gamma = a_1 : a_2` in lowest terms and `p` not dividing `a_1 a_2 s`,
`kappa_p = 0` iff `q(a_1) = q(a_2) mod p`, i.e. `(a_1/a_2)^(p-1) = 1 mod p^2`: `p` is a Wieferich prime to base
`a_1/a_2` (`mass_quotient_is_a1_a2_times_difference_of_fermat_quotients`,
`quotient_vanishes_exactly_at_wieferich_primes`). For `alpha = 1/3` (base 2) the search finds exactly `1093` and
`3511` below 4000; only `1093` is selected (`= 1 mod 4`); for `alpha = 1/8` (base 7), `p = 5` is one
(`named_wieferich_cases`). Whether there are infinitely many is open, and **nothing here uses either answer.**

**When `N_1 = 0 mod p`.** If `N_1 = 0` exactly this holds at every prime; the scalar then starts at `t^(p ord
e_1)` or is zero. If `N_1 != 0`, adjoin `1/N_1` in AR, and `N_1 != 0` at every selected prime. Both degenerate
cases fall under (b) (`dichotomy_covers_n1_zero_and_wieferich`).

**Degenerate launches are covered.** The derivation uses only: the tide of degree `p` (S1), the recurrence (S2),
the order count (S3, OR + section 8), the Frobenius step, the h-parity and W0. It **never** uses `nl != 0` or
`n^2 != l^2`. So the radial-column formula is uniform on the whole apsidal family, including the degenerate sets of
[h77-degenerate-apsidal-cases](h77-degenerate-apsidal-cases.md):

* `U_a` (`nl -> 0`): the radial column is still `kappa_p e_1(t^p)`. What fails is the disjointness of the zeros
  of `G` and `F` (the pole comparison), not the radial column; the open input is h77's `A'` and the descent arc.
* `U_b` (`n^2 = l^2`, `N_2 = 0`): same. The order-six coefficient dies; the next order is h77's order seven.
* `U_c` (low-spin plunge, `Y·V = 0`): the radial column is unchanged; the obstruction is the absence of a
  perturbative regime.
* `Sigma` (exact `nl = 0` with symmetric inner phase): the radial column is unchanged; the symmetry set blocks
  the pole comparison.

So this lemma **does not discard the degenerate launches**; it shows the radial column contributes no new
obstruction there. Their obstruction stays with h77 (AR and the order-seven row).

**Consequences of the two refutations (k5 must carry these, and does).**

1. The round-2 claim "`c_+ - c_-` nonzero at all large selected primes" is **false**: it fails at every prime
   when `N_1 = 0`, and at the Wieferich primes when `N_1 != 0`. The repair is the per-prime dichotomy, never a
   global claim. Note 187 section 2's sentence about keeping the sign difference must read: the radial column's
   scalar mod `p` is the sum of the two `p`-th powers `kappa_p e_1(t^p)`, present or absent per prime.
2. The round-2 claim that a single nonzero row scalar and the `A_a` scalars are nonzero at large primes is **not**
   available for the radial row. The honest content: the radial term is a **possibly zero** multiple of `phi`; it
   never has a term in difference `(5, 6]`; and it never has to be nonzero. In the order-six step of note 187,
   case (b) means the radial series **is zero** below `t^p`, and case (a) means the first order is at most 5, so
   the step is not reached. The determinant `8i nl(n^2-l^2)` is unchanged.

## 10. What is proved and what is not

* **Shown by hand and program:** S1 exactly; the recurrence and its closed form (II) for both conventions, with
  `n = k = j+1` divisions/derivatives and column ratio `(-1)^(j+1)`; the order count (2) and the hand bound
  `2r+b+3a <= 5`; the losses; the enumeration of the two rows; the h-parity for **all** `m` and the **odd-row
  vanishing at the launch**; **ID structured** (section 8): the b-row lies in the inner eccentricity ideal `I`,
  with facts (A) and (B) checked in a model and the `sigma` involution checked on samples, given C3, C2-SHIFT,
  POISSON and STRUCT; **Lemma Q**; **Lemma B** (the reduction, the explicit bad set, the (Q-fixed) quantifier at
  the constant point); the signed-time sum; the Frobenius identity; the dichotomy; the degenerate-launch coverage;
  the mass-quotient and Wieferich arithmetic and the exact `N_1 = 0` example.
* **Sorries (read or textbook, not derived):** NF, OR, C2-SHIFT, POISSON, C3, STRUCT, AR, W0, LAGRANGE, DIRICHLET.
  **ID itself is not a sorry**, but it rests on C3, C2-SHIFT, POISSON and STRUCT.
* **Not shown:** the integrality of the normal-form chart (NF); the descent arc is really algebraic and fixed
  (AR); the apsidal identity really holds at each arc point (W0); that the initial frequency component of the
  b-row is eccentricity-linear (C3); the half-period shift (C2-SHIFT), the `theta`-independence of the inner
  Poisson matrix (POISSON), and the one-bracket structure of the b-row (STRUCT); the lift hypothesis J6 and
  (Q-fixed) on the whole arc (section 6); the transfer to the nearly circular series of note 130.
* **No float run is used.** Window checks over primes are evidence, not proof.

**Strict closure: no.** Eight read joins (NF, OR, AR, W0, C3, C2-SHIFT, POISSON, STRUCT) are not re-derived;
LAGRANGE and DIRICHLET are textbook; J6 is the residual of the quantifier. **Conditional progress is not closure.**

## Residual obligations (ranked)

1. **C3 and the three b-row reads.** Prove that the initial frequency component of the b-row is eccentricity-linear
   (note 74 section 4), and prove C2-SHIFT (the half-period shift), POISSON (the `theta`-independence of the inner
   Poisson matrix) and STRUCT (the one-bracket structure). These are now the exact residual of the ID argument.
2. **W0 and AR / J6.** Show the apsidal identity holds at each arc point and that the descent arc is a single
   formal series fixed before `p`, and that the equations `(E_p)` lift at `p_j`; then the per-prime dichotomy
   gives the contradiction at one usable prime.
3. **NF.** Rederive the integrality of the normal-form chart below `7p/6` (note 74 section 2).
4. **Scope.** Check the radial structure against note 130's nearly circular series, or keep it as a named join.
5. A second-agent check of this leaf. I wrote only `h4-k5-tie-radial-column-dichotomy.md` and
   `h4-k5-tie-radial-column-dichotomy.chem.py`, and changed no other file.
