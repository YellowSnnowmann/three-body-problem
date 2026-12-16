# r2-g5-multipole-tail-bound: the tail of the multipole series

Status: **proved-conditional, with one correction to the claim.** The
bound holds, and the sum over all `n >= M` is shown. But the constant
has a factor `M^j` that the claim leaves out, so the claimed form
`C (2/R0)^(M-5)` is not what is proved. The corrected form is below.
Program: [r2-g5-multipole-tail-bound.totum.py](r2-g5-multipole-tail-bound.totum.py).
It runs: 9 theorems, 2 `sorry`: one for J1 and J2 together (Bernstein and the
form of U_n), one for J3 (the n = 5, 6 parity table). Listed with `--sorries`.
Adversarial check, round 2: arithmetic and Steps 1-6 confirmed; the torque
paragraph in section 1 is a hand sketch (see the mark there).

Serves G5-p4-terms. Serves the line "higher multipoles cost at least
`p^6`" of [note 183](../notes/183-b-polar-torque.md) section 4 and
[h24 slow-row correction terms](h24-slow-row-correction-terms.md)
section 4.

## Sources and joins by reading

Sources:

- [Note 183](../notes/183-b-polar-torque.md), section 4 (the passage on
  "higher multipoles"). **Read.**
- [h24-slow-row-correction-terms.md](h24-slow-row-correction-terms.md),
  sections 3 and 4 and its program header. **Read.**
- Bernstein's inequality for real trigonometric polynomials: `sup|T'| <= n
  sup|T|` for degree `n`, so `sup|T^(j)| <= n^j sup|T|`. **Quoted, not read
  this session.** Standard. The step that uses it is marked J2.
- The Laplace-type Fourier form of `P_n(cos phi)` (section 2). **Derived
  here** from `(1-t)^(-1/2)`. No source needed.
- Note 105 and the finite parity table (n = 5, 6). **Not re-read.** Only
  quoted through h24.

Joins that no program checks:

- **J1. Shape of U_n.** I take
  `U_n(b;N) = < |rho|^n P_n(rho.N / |rho|) >`, the average over the inner
  orbit, with `rho = q - lambda b` and `|lambda| <= 1` fixed, and
  `N(theta) = cos(theta) k + sin(theta) g` with the inner ellipse frozen
  (so `d_theta` moves only `N`; this is the rule in note 183 section 3).
  This is how I read the notes. I did not match it line by line to note
  95's Hamiltonian. If the true `U_n` has other `b`-dependence, the proof
  holds as long as `U_n` is an average of such terms with total weight
  `<= rho*^n`.
- **J2. Bernstein.** Quoted. For `s = 1` (pericentre in the outer
  plane) section 2 gives a self-contained alternative; I did not carry it
  to `s < 1`.
- **J3. The n = 5, 6 parity table.** The sharper `p^8` for `n = 5` and
  `n = 6` is only quoted from h24. This lemma does not prove it. It proves
  the generic bound `p^(2n-4)` for all `n`.
- **J4. Units.** "Size of the leading term" is `nu / R^3`, the
  quadrupole term. `D0 C` is measured in units where the quadrupole
  rate is 1. Then the torque from the relative-`p^4` terms is the
  `p^4 [T + ...]` of the claim.

## 0. The claim as stated, and what is wrong with it

Hypotheses of the claim: `|q| <= 1 + e <= 2`, `R >= R0/p^2`,
`|b| <= B p^2`, `|c_n| <= nu`, `V = sum_{n>=2} c_n a^n U_n(b;N) / R^(n+1)`.

Three points.

1. The radius is not `2` but `rho* := a (|q| + |b|)`, because `b` shifts the
   expansion centre and `a = 1 + O(p^2)`. So `rho* <= 2 + O(p^2)`. I fix
   `rho* <= 5/2` for `p <= p0`. The ratio `2/R0` becomes `rho*/R0`.
2. A `theta`-derivative of `P_n(s cos(theta - theta0))` is of size `n` (it is
   sharp: near `theta = theta0`, `P_n(cos phi) ~ J0(n phi)`, derivative
   `~ 0.58 n`). Each derivative costs a factor `n`. Summed over `n >= M`
   this gives `M^j`, `j = 0, 1, 2`. So `C_M <= C (2/R0)^(M-5)` does not
   follow. The program shows `M^j (2/R0)^3` is unbounded in `M`
   (`the_original_form_needs_a_polynomial_factor`). I do not claim the
   orbit average attains the factor `M^j`, only that this method cannot
   remove it.
3. "`O(p^6) <= O(p^5)` in the bracket" mixes units. In units of `D0 C`
   the `n >= 5` tail is `O(p^6)`. Divided by the `p^4` of
   `D0 C = p^4 [T + O(p)]` it is `O(p^2)` in the bracket. That is still
   `O(p)`, so the use is fine.

## 1. Corrected statement

**Lemma.** Let `p <= 1`, `R >= R0 / p^2`, `rho* := a (|q| + lambda |b|) <= 5/2`
(for orbit points and for the band), `R0 >= 5`, `|c_n| <= nu`. Put
`t := rho*/R <= rho* p^2 / R0 <= 1/2`. For `j = 0, 1, 2` and every `M >= 2`,
at every `theta`, at fixed `R`:

    | d_theta^j V_{>=M} |  <=  nu R^(-3) rho*^2 c_j M^j t^(M-2),
    c_0 = 2, c_1 = 4, c_2 = 12.                                   (1)

Hence, relative to the leading size `nu R^(-3)`,

    | d_theta^j V_{>=M} |  <=  K_j M^j (rho*/R0)^(M-2) p^(2M-4) nu R^(-3),
    K_j = c_j rho*^2.                                              (2)

For `M >= 5` and `rho* <= 5/2` this is at most

    C_j (4/R0)^(M-5) p^(2M-4) nu R^(-3),  C_j = K_j 5^j (5/2)^3 / R0^3.   (3)

The series and its first two `d_theta` series converge uniformly, so
`d_theta` may be taken term by term.

**Corollary (the use in G5).** In units of `D0 C` (quadrupole rate = 1):

- all `n >= 7` contribute at most `C p^10 <= C p^8`;
- all `n >= 5` contribute at most `C p^6`, i.e. `O(p^2)` in the bracket
  of `D0 C = p^4 [T + O(p)]`;
- the sharper `p^8` for `n = 5, 6` is the parity table (J3), which this
  lemma does not prove.

For the torque (**hand sketch, not proved and not checked by the
program; the weights `W^(n-1)` and the time measure are taken from note 183
by reading, and the sentence "Wmax is in R >= R0/p^2" means only `W = Q/R <=
Q p^2 / R0`; nothing in (1) or the corollary's relative counts rests on it
beyond the weight being common to all `n`**): its `n`-th term is the circle mean of
`-W^(n-1) d_theta Phi_n`, and the tail of `V` in (1) already carries the
factor `R^(-(n+1)) = W^(n+1) / Q^(n+1)`. The weight `W^(n-1)` is bounded
by `Wmax^(n-1)`, so the same geometric count holds with `rho*` replaced
by `rho* Wmax`, and `Wmax` is in `R >= R0/p^2`. If one also needs the
total derivative along `R = Q/W(theta)`, then
`|dR/dtheta| / R = |W'|/W <= (|X| + |Y1|)/Wmin`, and this is where
`Wmin > 0` is used. It is not used in (1).

## 2. Proof

**Step 1. `|P_n(x)| <= 1` on `[-1, 1]`.** Write `x = cos phi`. The series
`(1 - t)^(-1/2) = sum a_k t^k` has `a_k = C(2k,k) / 4^k > 0`. The
generating function of Legendre polynomials is
`(1 - 2 t cos phi + t^2)^(-1/2) = (1 - t e^(i phi))^(-1/2) (1 - t e^(-i phi))^(-1/2)`.
The coefficient of `t^n` gives

    P_n(cos phi) = sum_{k=0..n} a_k a_(n-k) cos((n - 2k) phi).

All
coefficients are positive, and at `phi = 0` they sum to `P_n(1) = 1`: the
coefficient of `t^n` in `(1 - t)^(-1)` is `1`. So `|P_n(cos phi)| <= 1`.
The program checks positivity and the sum for `n <= 60`
(`legendre_fourier_coefficients_are_positive_and_sum_to_one`).

**Step 2. Derivatives in theta (J1, J2).** Let `rho` be a fixed vector
(frozen inner position). `rho.N(theta) / |rho| = s cos(theta - theta0)`
with `0 <= s <= 1`, `s` the length of the projection of `rho / |rho|` on
the plane of `k, g`. So `T(theta) := P_n(s cos(theta - theta0))` is a
trigonometric polynomial of degree `n` (a polynomial of degree `n` in
`cos`), with `sup |T| <= 1` by Step 1. Bernstein (J2) gives
`sup |T^(j)| <= n^j`. Then, since the average over the inner orbit does not
depend on `theta` (frame frozen),

    | d_theta^j U_n | <= n^j sup_orbit |rho|^n <= n^j rho*^n / a^n.

Here I used that the average has total weight 1. (That is J1.)

**Step 3. Termwise bound.** With `|c_n| <= nu` and `R` fixed:

    | d_theta^j V_n | <= nu n^j rho*^n R^(-(n+1)) = nu R^(-1) n^j t^n.

**Step 4. The sum.** For `n = M + k`, `n^j <= M^j (1 + k)^j` since
`M + k <= M (1 + k)` (checked: `the_index_shift_inequality`). So

    sum_{n>=M} n^j t^n <= M^j t^M sum_{k>=0} (1+k)^j t^k = M^j t^M S_j(t),

with `S_0 = 1/(1-t)`, `S_1 = 1/(1-t)^2`, `S_2 = (1+t)/(1-t)^3`. At
`t <= 1/2` these are at most `2, 4, 12` (the closed forms are checked as
power series to order 50 in `the_tail_sums_have_closed_forms`; they are
the classical derivatives of the geometric series). So

    | d_theta^j V_{>=M} | <= nu R^(-1) c_j M^j t^M.

Now `R^(-1) t^M = R^(-3) rho*^2 t^(M-2)` because `t = rho*/R`. This is (1).

**Step 5. From (1) to (2) and (3).** `t <= rho* p^2 / R0`, so
`t^(M-2) <= (rho*/R0)^(M-2) p^(2M-4)`. That gives (2). For (3), with
`rho* <= 5/2`: `M^j (5/2)^(M-2) 4^(5-M)` is decreasing for `M >= 5`
(the ratio of the next to this is `((M+1)/M)^j (5/8) <= 9/10`), so it is
at most its value `5^j (5/2)^3` at `M = 5`. Then
`M^j (rho*/R0)^(M-2) <= 5^j (5/2)^3 (4/R0)^(M-5) R0^(-3)`. The program
checks the ratio and the inequality for `5 <= M <= 200`
(`the_corrected_geometric_constant_is_attained_at_M_equals_5`).

**Step 6. Convergence and termwise differentiation.** (1) with `M = 2`
is a bound by a convergent geometric series, uniform on the band. The
Weierstrass test then gives uniform convergence of the series and of the
`d_theta` and `d_theta^2` series. So `V` is `C^2` in `theta` and
differentiation may go under the sum.

**Step 7. Order count.** Term `n` over the quadrupole term is
`<= (rho*/R)^(n-2) <= (rho* p^2/R0)^(n-2) = O(p^(2n-4))`. So `n = 4` is
relative `p^4` (this matches the three `p^4` terms of note 183), `n = 5`
is `p^6`, `n = 6` is `p^8`, `n = 7` is `p^10`. The corollary is the
`M = 5` and `M = 7` cases of (3). The program has the count in
`the_relative_order_count_of_the_n_th_term`.

## 3. What is not shown

- The exact form of `U_n(b;N)` against note 95 (J1).
- Bernstein's inequality (J2). It is classical, and for `s = 1` it can be
  replaced by Cauchy's estimate on a disc of radius `1/n`, using that
  the Fourier coefficients in Step 1 are positive (then
  `|P_n(cos w)| <= cosh(n Im w)`). Not carried out here.
- The `p^8` for `n = 5, 6` (J3).
- Sizes of `c_n`: taken as given by the hypothesis `|c_n| <= nu`. For
  masses `alpha, beta` with `alpha + beta = 1` that is plausible
  (`c_n` is `alpha^(n-1) + (-1)^n beta^(n-1)` up to normalisation) but I
  did not recheck it.
- This is an upper bound. I did not show a matching lower bound, so
  nothing says the tail is as large as (1).

## 4. What G5 may use

Use (3) with `M = 5` (all of `n >= 5` is `O(p^6)` in `D0 C` units, with
`j = 0, 1, 2`) and with `M = 7` (`O(p^10)`). Do not use the form
`(2/R0)^(M-5)` without the `M^j` factor.

A float run was not used. Every number here is an exact rational check or
a hand step.
