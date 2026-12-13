# b4-o-oscillatory-b1-validated-flow: the validated-flow substrate of the true three-body field

Leaf `b4-o-oscillatory-b1-validated-flow`, group `o-oscillatory` (node O; the O3→O4 route,
"strategy B"). It attacks the lemma as stated: for the **true** planar Newtonian three-body field,

* (Q1) the maximal solution extends as long as the orbit stays in a compact set away from collision;
* (Q2) the flow is `C^1` in the state and solves the variational equation;
* (Q3) the first hitting time of the section is `C^1` by the implicit function theorem;
* (Q4) the natural interval extension encloses the field and its Lie/Taylor derivatives;
* (Q5) the order-`m` Taylor-model range bound holds (orders above one);
* (r29) the kernel of `Omega` on the fixed-energy level is the phase line, `Omega` is nondegenerate
  on the fixed-energy section, and the phase vector is the `Omega`-dual of `d(beta)`;
* (J-rot, J-flow-ext) `beta` is rotation-invariant, has a smooth flow-extension off the section
  (`d(beta)(f) = 0`), and its natural interval extension contains its range on the boxes used.

**Residuals covered:** `o-oscillatory-r26` (validated flow, `q1`-`q5`) and `o-oscillatory-r29`
(the linear/ODE joins `J3`, `J-rot`, `J-M`). Program:
[b4-o-oscillatory-b1-validated-flow.chem.py](b4-o-oscillatory-b1-validated-flow.chem.py).

**Status: proved-conditional.** Q1 to Q5 and r29 are **proved here**, by hand, for the true
field, with no `sorry`, no open reduction, and only elementary hand joins (listed below and shown in
place). The program checks the finite and algebraic content in exact rational arithmetic, with no
`sorry`. The `beta` facts (Theorems 6 to 9) are proved only on turns satisfying the nondegeneracy
condition (N) of section 8; (N) is not a consequence of `beta > 0` and the degenerate set
`{r''(T) = 0}` is left open. **`strict_closed = false`**, for that open condition, for the read
tidal bound used in the optional section-9 refinement, and because no independent second-agent sound
check was run in this pass. One reading of the lemma is corrected (section 9): the range enclosure of
`beta` holds on boxes where the turn time is bounded, and there is a proved obstruction showing that
no finite-horizon enclosure reaches `beta = 0`.

**What this pass changes, and why.** The first pass made the leaf conditional on the `C^1` extension
of `beta` across `beta = 0` (note 39 estimate 1 and the constant `Lam`). That is a mis-attribution:
that extension is the sibling's named `sorry` (`beta_is_C1_across_zero` of
[r2-g8-o-n39-explicit-const.md](r2-g8-o-n39-explicit-const.md) J5 and of
[b4-o-oscillatory-b2-explicit-const-chart.md](b4-o-oscillatory-b2-explicit-const-chart.md) S4), and
the consumers phrase this leaf's object differently: the *flow-extension off the section*
(`beta` constant along `f`, `d(beta)(f) = 0`), which is in-leaf and definitional. The two differ.
Section 8 proves the in-leaf facts on the nondegenerate turns (condition (N)); section 9 proves why
the boundary extension cannot be a finite certificate and is therefore the sibling's limit theorem. No theorem is weakened, no bound widened,
no case dropped.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [r2-g8-o-validated-flow.md](r2-g8-o-validated-flow.md) and `.chem.py` | **read in full.** Lemma 0 (the trap), Proposition 1 (Taylor step), Proposition 2 (chain), Proposition 3 (variational), Proposition 4 (event). Its Q1-Q5 are the named `sorry`s this leaf discharges for the true field; its seven corrections are kept. |
| [o4-derivative-or-sign-test-checkable.md](o4-derivative-or-sign-test-checkable.md) and `.chem.py` | **read in full.** The certificate T1-T6, its three corrections, and the named `sorry` `the_flow_tube_and_variational_enclosure_are_sound`. |
| [b4-o-oscillatory-cycle-checker.md](b4-o-oscillatory-cycle-checker.md) | **read in full.** Lemma S (S1 to S3), its Q1-Q4 `sorry`s, and residual `o-oscillatory-r29`. This leaf is the missing substrate that the cycle-checker left as `sorry`. S3 states the rotation/flow-extension fact exactly as this leaf proves it. |
| [r2-g8-o-lam-boxes.md](r2-g8-o-lam-boxes.md) | **read (statement).** Lemma 3 (the phase vector), Corollary 2 (`Omega(a,.) = d beta` on the section), joins J-rot, J-M. Reproved here as S2(ii), S3. |
| [r2-g8-o-n39-explicit-const.md](r2-g8-o-n39-explicit-const.md), [b4-o-oscillatory-b2-explicit-const-chart.md](b4-o-oscillatory-b2-explicit-const-chart.md) | **read (statement).** The boundary statement `beta` is `C^1` across `beta = 0` (their named `sorry`), and the constant `Lam`. Used only to name the external interface (section 9); nothing here rests on them. |
| `three_bodies/notes/143-b-infinite-matches.md` section 2 | **read.** The symplectic argument: "the annihilator for the form is just the flow line", "the form on a transverse fixed-E section is nondegenerate". Reproved here as S1, S2. |
| `three_bodies/notes/39-b-reentry.md` sections 1-2 | **read.** The definition of `B`, `beta = -B(T)`, and the tidal bound `|W| <= 12 rho_q^2 S^{-2} r^{-4}` (section 2). The `beta` identity is recomputed here (J-Kepler); the tidal bound enters only the section-9 remark (J-W), not the obstruction theorem. |
| `three_bodies/notes/38-b-critical-time.md` section 2 | **read.** The radial equation `p' = -g/r^2` with `g = 1 + O(1/(Sr)) > 0`. Used only to note that the nondegeneracy (N) holds on the O3 passage; that large-`S` estimate is read, not reproved here. |
| [LEAF_B.md](../../../LEAF_B.md), `leaves/README.md`, `leaves/ROUND2.md`, [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 9 | **read.** Nodes O1-O3 and the residual index. |
| Hartman, *Ordinary Differential Equations*; Hirsch-Smale; Coddington-Levinson; Moore, *Interval Analysis*; Makino-Berz; Tucker | **quoted from memory, NOT read.** Nothing below rests on a page of any of them: Q1-Q5 are self-contained proofs and r29 is exact linear algebra. |

Hand joins (no program checks them; every one is shown in place):

* **J1.** The field `F` is real-analytic on `U = {gaps > 0}` (section 1). Elementary: `t^{-3/2}` is
  real-analytic on `(0, inf)` and the gaps are positive polynomials. Not a program check.
* **J-flow.** The group law `Phi_{t+s} = Phi_t o Phi_s`, from uniqueness (Q1). Shown at Lemma 1.
* **J-flow-ext.** `beta` is constant along `f`, so `d(beta)(f) = 0`, and its flow-extension off the
  section is `C^1` (section 8). Definitional from the flow and Q3, conditional on the nondegeneracy
  (N) at the section hit. Not a program check.
* **J-Kepler.** At a turn `r' = 0`, the outer Kepler energy is `B = h^2/(2M^2) - 1/M`, so
  `beta = -B = 1/M - h^2/(2M^2)` (section 8). Elementary Kepler algebra; the identity is also a
  chemlean theorem.
* **J-turn.** The turn time is `C^1` where `r''(T) != 0`, i.e. under condition (N) (section 8), by
  Q3 with transversality `r'' != 0`. It is **not** shown that (N) holds on all of `{beta > 0}`; the
  degenerate set `{r''(T) = 0}` is open.
* **J-W.** On the safe leg of the O3 passage the tidal acceleration obeys `M |W| <= 1/2` at the turn
  (a condition on the passage data: a small binary at large `S`; the same shape as the `S`-conditions
  of note 39). It enters only the sharper refinement in the section-9 remark; the obstruction
  theorem (Theorem 10) uses no tidal input.
* A float run is a guess and not a proof. This leaf runs none; the program uses exact fractions only.

## 1. The field

Planar Newtonian three-body problem, masses `m_1, m_2, m_3 > 0` and `G > 0` rational. State
`x = (r_1, r_2, r_3, v_1, v_2, v_3)` in `R^12`, `r_i, v_i in R^2`. The field is

    F(x) = ( v_1, v_2, v_3,  a_1, a_2, a_3 ),     a_i = sum_{j != i} G m_j (r_j - r_i) / |r_ij|^3.

Write `s_ij = |r_ij|^2 = |r_i - r_j|^2`, a positive polynomial. Then `a_i = sum_j G m_j (r_j - r_i)
s_ij^(-3/2)`, and since `t -> t^(-3/2)` is real-analytic on `(0, +inf)`, each `a_i` is real-analytic
on the open set `U = { x : s_ij > 0 for all i < j }`. So `F in C^omega(U) subset C^1(U)`, hence
locally Lipschitz: this is J1. The jump from `q1`'s generic "toy instance" to the real field is only
that the rational form above has exactly this expression. The same holds in any dimension.

## 2. Q1: existence, uniqueness, and the maximal extension

**Lemma 0 (one box traps the solution).** Let `K` be a compact convex subset of `U` and `W` a
subset of `R^12`, `h > 0`, with

    (H1)   W + [0,h] F(K)  is contained in  K.

Let `C` be the closed convex hull of `F(K)`. Then for every `y_0 in W` the solution of `y' = F(y)`,
`y(0) = y_0`, exists on `[0,h]`, and `y(t) in K` and `y(t) in y_0 + t C` for all `t in [0,h]`.

*Proof.* Time `0` in (H1) gives `W subset K`. (a) For `y_0 in W`, `t in [0,h]`, `c in C`, the point
`y_0 + t c` is in `K`: `c` is a limit of convex combinations `sum lambda_i v_i`, `v_i in F(K)`, and
`y_0 + t sum lambda_i v_i = sum lambda_i (y_0 + t v_i)` is in `K` by (H1) and convexity, and `K` is
closed. (b) For continuous `z : [0,t] -> K`, the mean `m = (1/t) int_0^t F(z)` lies in `C`:
otherwise a linear form `ell` separates `m` from `C`, contradicting `ell(m)` being the average of
values `<= beta`. (c) `F` is `C^1` on the compact convex `K`, so `|F(a)-F(b)| <= L|a-b|` with
`L = max_K |DF|` (mean-value inequality). (d) On `X = {continuous z: [0,h] -> K}` with the norm
`||z|| = max_t e^{-2L't}|z(t)|`, `L' = L+1`, the map `(Tz)(t) = y_0 + int_0^t F(z(s))ds` sends `X`
to `X` by (b),(a) and is a contraction with ratio `L/(2L') < 1`; Banach gives a fixed point `y in X`.
(e) `y = Ty` is a `C^1` solution on `[0,h]` with values in `K`. QED.

**Lemma 1 (uniqueness).** Two solutions `y, z` of `y' = F(y)` with `y(0) = z(0)` agree on `[0,h]`.
*Proof.* `w = y - z` satisfies `|w(t)| <= L int_0^t |w|` by the mean-value inequality; Gronwall
(`|w| <= 0`) gives `w = 0`. QED. (Gronwall: if `phi <= L int_0^t phi` then `phi <= 0`; proof:
`Phi = int_0^t phi`, `Phi' <= L Phi`, `(e^{-Lt}Phi)' <= 0`, `Phi(0) = 0`.) The group law J-flow is
Lemma 1 applied to `t -> Phi_{s+t} x` and `t -> Phi_t(Phi_s x)`, both solutions from `Phi_s x`.

**Lemma 2 (maximal extension).** The solution through `x_0 in U` has a maximal interval
`(T_-, T_+)` containing `0`, and the flow is jointly continuous there. If `0 <= t < T_+` and the
orbit up to `t` stays in a **fixed compact** `K subset U` (so `min_K s_ij >= c > 0`), then
`T_+ > t`: the solution extends strictly past `t`.
*Proof.* On a neighbourhood `K_1` of `K` compact in `U`, `F` is bounded, `|F| <= M`, and Lipschitz.
By Lemma 0 with `h_* = c'/(2M)`, every solution starting in `K` extends `h_*` further. Cover
`[0,t]` by finitely many such local pieces; the patched solution is defined on `[0, t + h_*']`, so
`T_+ > t`. QED.

This is `q1`: for the O3 passage the a-priori boxes `K_k` of r2-g8 are compact with every gap
`>= d > 0`, so `K_k subset U` and Lemma 2 applies. The program checks the other direction of (H1):
a step that is too long fails the inclusion, so the test is not vacuous
(`a_picard_step_that_is_too_long_is_refused`).

## 3. Q2: C^1 dependence and the variational equation

**Theorem 2.** Let `x_0 in U` and `K` compact a neighbourhood of the orbit `Phi_t(x_0)`, `t in [0,h]`.
Then for `x` near `x_0` the flow `Phi_t(x)` is defined for `t in [0,h]`, is `C^1` in `(t, x)`,
`d/dt Phi_t(x) = F(Phi_t(x))`, and `Y(t) = D_x Phi_t(x_0)` solves `Y' = DF(Phi_t(x_0)) Y`, `Y(0)=I`.

*Proof.* Fix `x_0, h, K`. By Lemma 0 applied to a small ball `W = B(x_0, rho)`, the flow through
every `x in W` is defined on `[0,h]` with values in `K`. Put `y(t) = Phi_t(x_0)`, `A(t) = DF(y(t))`,
`L = max_{[0,h]} |A|`. Let `Psi` be the fundamental matrix of `Y' = A(t)Y`, `Psi(0) = I` (a linear
ODE; existence by the same Banach argument). For `xi` small, set `Delta_xi(t) = Phi_t(x_0+xi) -
Phi_t(x_0)` and `z(t) = Delta_xi(t) - Psi(t) xi`. Then `z' = A(t) z + r(t)` with
`r(t) = F(y+Delta) - F(y) - A(t) Delta`, `z(0) = 0`. As `F` is `C^1`,
`|r(t)| <= omega(|Delta(t)|) |Delta(t)|` with `omega(rho) -> 0` (uniform remainder on the compact
`K`), and `|Delta(t)| <= C|xi|` on `[0,h]`. Variation of constants and Gronwall give
`|z(t)| <= e^{Lh} h omega(C|xi|) C|xi| = o(|xi|)`. So `D_x Phi_t(x_0) = Psi(t)`, solving the
variational equation. `Phi` is continuous in `(t,x)` (Lemma 2), and `Psi(t;x_0)` is continuous in
`x_0` because `A` is; hence `Phi` is `C^1` jointly. QED.

This is `q2`. The facts used are the mean-value inequality, variation of constants, and Gronwall.

## 4. Q3: the hitting time of the section is C^1

Let `s : U -> R` be `C^1`, `g(t,x) = s(Phi_t(x))`, `C^1` by Theorem 2. Suppose `g(tau_0, x_0) = 0`
and `(T)  ds(Phi_{tau_0}(x_0)) . F(Phi_{tau_0}(x_0)) != 0` (strict transversality).

**Theorem 3.** Under (T): on a neighbourhood of `x_0` there is a unique `C^1` `tau(x)` with
`tau(x_0) = tau_0` and `g(tau(x), x) = 0`, and

    D tau(x_0) = - ( ds . D_x Phi_{tau_0} ) / ( ds . F ),    P(x) = Phi_{tau(x)}(x) is C^1,
    D P(x_0) = ( I - F ds / ( ds . F ) ) . D_x Phi_{tau_0}(x_0),

with `F, ds` at `Phi_{tau_0}(x_0)`.

*Proof.* `g` is `C^1` and `partial_t g(tau_0, x_0) = ds . F != 0`. The one-variable implicit function
theorem applied to `t -> g(t, x)` for each `x` near `x_0`: as `partial_t g` is continuous and
nonzero, on a neighbourhood `|partial_t g| >= m > 0`, so `t -> g(t,x)` is strictly monotone with a
`C^1` inverse near `0`, giving `tau(x)`, `C^1` in `x`. Differentiating `g(tau(x), x) = 0`:
`ds . D_x Phi_tau + (ds . F) D tau = 0`, the first formula. Then `D P = F(P) D tau + D_x Phi_tau`
(chain rule and `d/dt Phi_t = F`), the second. QED.

*The one-variable IFT.* If `phi : R -> R` is `C^1`, `phi(t_0) = 0`, `phi'(t_0) != 0`, then there is a
`C^1` local inverse through `0`: `t -> t - phi(t)/phi'(t_0)` is a contraction on a small interval
(`|1 - phi'(t)/phi'(t_0)| < 1/2` near `t_0`), with a unique fixed point `t = psi(y)` for `y` near
`0`; `psi` is `C^1` by the differentiability of the fixed point of a contraction, `psi'(0) =
1/phi'(t_0)`. QED.

This is `q3`, Proposition 4 of r2-g8. For O3 the section is `s = R - S1` (outer radius), so
`ds . f = R'`; the hypotheses (E1) (a sign change of `s` across the
window) and (E2) (`ds . F` of one strict sign on every a-priori box) make (T) hold on the whole box.
A section whose flow is tangential cannot be certified: the program shows
`a_section_with_a_tangential_flow_is_refused`.

## 5. Q4: the interval extension, and the closure of the Lie derivatives

**Theorem 4 (Moore, natural interval extension).** Let `E` be built from the state by `+`, `-`,
`*`, `/` and powers `s_ij^(-k/2)`. For a box `B subset U` the natural interval extension `E_int(B)`
contains the range `E(B)`, whenever every interval divisor excludes `0` and every `s_ij` interval has
positive lower end (otherwise the evaluation is refused).

*Proof.* Induction on the expression tree. A variable on `B`: `E_int = B_l` contains the range. Sums,
differences, products: interval `+`, `-`, `*` are inclusion-monotone and round outward. Division:
`u/v` with `v`-interval excluding `0`; the four endpoint quotients bracket the range. Power case:
`t -> t^(-k/2)`, `k = 2m+1` odd, is decreasing on `(0, inf)`, so on `s in [a,b]`, `0 < a <= b`, its
range is `[b^(-k/2), a^(-k/2)]`; with rationals `rd(a) <= sqrt(a)`, `ru(b) >= sqrt(b)` (`rd, ru > 0`),
the interval `[1/(b^m ru(b)), 1/(a^m rd(a))]` contains it, since `b^m ru(b) >= b^((2m+1)/2)` and
`a^m rd(a) <= a^((2m+1)/2)`. QED.

**Theorem 4' (closure of the family; the correction).** Write `M = { poly(r,v) * prod_ij s_ij^(e_ij) :
e_ij in (1/2) Z, e_ij <= 0 }`. Then `M` is closed under the Lie derivative
`D . F`, so every Lie derivative `F_j = D F_{j-1} . F` of the field lies in `M`, and Theorem 4
encloses it.

*Proof.* `d/dt s_ij^(e) = 2 e s_ij^(e-1) (r_i - r_j).(v_i - v_j)`, a polynomial times `s_ij^(e-1)`:
the exponent drops by the integer `1`, so it stays in `(1/2) Z` and stays `<= 0`. Multiplying by
the polynomial factor and summing keeps the form. The field has exponents `-3/2` (`k = 3`, odd); the
Jacobian has `-3/2` and `-5/2` (odd `k`). **Correction.** The first pass claimed every exponent of
every `F_j` is *odd* (`k` odd). That is false: multiplying the odd powers of `D F_{j-1}` by the
`s_ij^(-3/2)` of the acceleration in `F` produces even `k`, e.g. the term `J_a . a` of `F_3` gives
`s_ij^(-3)`. The correct closure is exponents in `(1/2) Z`, and Theorem 4 still encloses every one,
because for `n` even `s_ij^(-n/2) = s_ij^(-1/2) * s_ij^(-(n-1)/2)` is a product of two odd-`k`
factors, each covered by the power case. QED.

This is `q4`. The program checks the power case for `k = 1,3,5,7`, the field and Jacobian at a
sample point, the exponent lattice (`the_lie_derivative_keeps_the_exponents_in_a_half_integer_lattice`),
and the even-power factorization (`an_even_power_factors_as_a_product_of_odd_powers`).

## 6. Q5: the order-m Taylor-model range bound

**Theorem 5 (Taylor-model range bound; Proposition 1 of r2-g8).** Let `F` be `C^{m-1}`, `m >= 1`, let
`E_j` contain `F_j(W)` for `1 <= j <= m-1` and `E_m` contain `F_m(K)`, with `K` a box trapping the
solution (`W + [0,h] F(K) subset K`). Then, componentwise,

    Phi_h(y_0)  in  y_0 + sum_{j=1}^{m-1} (h^j / j!) E_j + (h^m / m!) E_m    for every y_0 in W.

The sum of the first `m` terms is the range over `W` of the order-`m` Taylor polynomial
`T_m(y_0) = y_0 + sum_{j<m} (h^j/j!) F_j(y_0)` (a polynomial map, enclosed by Theorem 4), and the
last term is the Taylor-model remainder. So `Phi_h(W)` is contained in the interval extension of the
order-`m` Taylor model.

*Proof.* The solution `y` lies in `K` on `[0,h]` (Lemma 0) and is `C^m`. Taylor's formula with the
Lagrange remainder: `y_i(h) = sum_{j<m} (h^j/j!) y_i^(j)(0) + (h^m/m!) y_i^(m)(theta h)`, with
`y^(j)(0) = F_j(y_0) in E_j` for `j < m` and `y^(m)(theta h) = F_m(y(theta h)) in E_m` as
`y(theta h) in K`. QED.

For `m = 1` this is the Picard step `Phi_h(y_0) in y_0 + h E_1`. The program checks the arithmetic of
the sum (`the_taylor_step_arithmetic_is_outward_on_a_scalar_sample`). Q5 holds for all orders `m >= 1`
with no constant; the Makino-Berz centre form is only a sharper way to evaluate the polynomial range.

## 7. r29: the symplectic linear joins

Let `(V, Omega)` be symplectic, `H in C^1`, `f = Omega_0 grad H` (so `Omega(f, v) = dH(v)`),
`T Z = T_y{H = E} = ker dH_y` at a regular point.

**S1 (radical of the energy level is the phase line).** If `dH_y != 0` then the radical of
`Omega|_{TZ}` is `span(f(y))`.
*Proof.* `dH(v) = Omega(f, v)`, so `T Z = ker(Omega(f, .))`. `f in T Z` (`Omega(f,f) = 0`) and
`Omega(f, w) = dH(w) = 0` for `w in T Z`, so `f` is in the radical. Conversely, `v` in the radical
means `Omega(v, .)` vanishes on `ker(Omega(f,.))`, a codimension-one subspace; a functional vanishing
there is a multiple of `Omega(f, .)`: `Omega(v, .) = c Omega(f, .)`. Then `Omega(v - c f, .) = 0`, so
`v = c f` by nondegeneracy. QED.

**S2 (the fixed-energy section is symplectic).** Let `s in C^1` with `ds_y . f(y) != 0`,
`S_E = {s = S} cap {H = E}`. Then `Omega` restricted to `T_y S_E = T_y Z cap T_y Sigma` is
nondegenerate.
*Proof.* A vector `v` of `T S_E` is in the radical iff `Omega(v, .)` vanishes on `T S_E`, i.e. is a
combination of `dH` and `ds`. Since `Omega(v,.)` vanishes on `T Z = ker dH`, it is `c ds`; and it
vanishes on `T Sigma = ker ds`, so `c ds(f) = Omega(v,f) = 0`, hence `c = 0` (as `ds . f != 0`). So
`Omega(v, .) = 0` on `V`, and `v = 0`. QED.

**S2(ii) (the phase vector is the `Omega`-dual of `d beta`).** Let `Z = {beta = 0}`, `beta in C^1`,
`d beta_y|_{T S_E} != 0`. Then the radical of `Omega` on `T_y Z cap T_y S_E` is `span(a)`, where `a`
is the vector with `Omega(a, .) = d beta` on `T S_E` (normalised), and `ds(a) = 0`.
*Proof.* `T Z cap T S_E = ker(d beta|_{T S_E})` is a hyperplane of `T S_E`, which carries the
nondegenerate form `Omega` (S2). For a nondegenerate form on `W` and a nonzero functional
`lambda = d beta|_W`, the radical of the restriction to `ker lambda` is spanned by the `Omega`-dual
`a` of `lambda` (`Omega(a, w) = lambda(w)`); then `Omega(a, .)` vanishes on `ker lambda`. QED.

This is lam-boxes Lemma 3 and Corollary 2. The program checks S1 and S2 by exact rational linear
algebra in dimension 4 (`the_canonical_form_is_nondegenerate`,
`the_energy_radical_is_the_phase_line`, `the_transversal_section_form_is_nondegenerate`) and the
duality identity symbolically (`the_hamiltonian_field_is_the_omega_dual_of_dh`).

**Consequence.** On `T Z` the kernel of `Omega` is the phase line `span(f)` (S1); on the fixed-energy
section it is `{0}` (S2). The lemma's "kernel on `TZ` is the phase line" is S1; the section
nondegeneracy is S2. Both are the r29 joins `J3` and `J-M`.

## 8. The binding `beta`: C^1 on the finite-turn domain, flow-extension, rotation, range

The section `Sigma = {R = S1}` (outer radius), outward part `Sigma_out = {R = S1, R' > 0}`. For
`x in Sigma_out` let `T(x)` be the first turn time (`r' = 0`), `M = r(T(x))` the maximum radius, and
`B = |zeta|^2/2 - 1/r` the outer Kepler energy of note 39; put `beta(x) = -B(T(x))`. This is the
note-39 `beta`.

**J-Kepler.** At the turn `r' = 0`, so `|zeta| = |zeta_perp| = h/M` (`h` the outer angular
momentum, `h = xi ^ zeta`). Hence `B(T) = h^2/(2M^2) - 1/M` and

    beta = 1/M - h^2 / (2 M^2).                                                 (J-Kepler)

This is elementary; the program proves the equivalent identity `the_turn_energy_identity`. Note
`beta <= 1/M` (as `h^2 >= 0`); `beta > 0` iff the outer orbit is bound (a finite turn exists), and
`beta = 0` is the parabolic case.

**Theorem 6 (C^1 on the finite-turn domain).** On `D_+ = {x in Sigma_out : beta(x) > 0}` the map
`x -> T(x)` is `C^1`, and `M`, `h`, `beta` are `C^1`.
*Proof.* Q3 with `s = r'` needs the transversality `partial_t(r')(T(x)) = r''(T(x)) != 0` on the
level set `{r' = 0}`. Write this nondegeneracy condition as

    (N)   r''(T(x)) != 0.

`t -> r'(t)` is `C^1` in `(t, x)` (Theorem 2), so under (N) Q3 gives `T` `C^1` near `x`. Then
`Phi_{T(x)}(x)` is `C^1` (Q2), and `M = |Y(Phi_T(x))|`, `h = (Y ^ V)(Phi_T(x))`,
`beta = 1/M - h^2/(2M^2)` are `C^1` compositions on `{M > 0}`. QED.

**Condition (N) is not a consequence of `beta > 0`.** At a turn `r' = 0`, the binding
`beta = 1/M - h^2/(2M^2)` depends only on the turn radius `M` and the angular momentum `h`. The
radial acceleration `r''` at the same turn contains, besides the Kepler terms, the radial component
of the tidal acceleration `W`, which is independent data: the inner binary's quadrupole has radial
component of both signs as its orientation varies, so for the same `M, h` (hence the same `beta`)
the value `r''` takes both signs. Thus `r'' = 0` is compatible with `beta > 0`, and the sentence of
the previous version, "on `D_+` the turn is a strict maximum, so `r'' != 0`", is unproved. On the
O3 passage note 38 gives `p' = -g/r^2` with `g = 1 + O(1/(Sr)) > 0`, hence `r'' = p' < 0` and (N)
there; but that is a read large-`S` estimate of note 38, not a consequence of `beta > 0`, and it is
not reproved here. (N) is carried as an explicit open condition below; it is not assumed away, and no
claim is weakened.

**Theorem 7 (flow-extension, J-flow-ext).** Let `U_sigma` be a tubular neighbourhood of `Sigma_out`
on which the flow meets `Sigma_out` once, at the `C^1` time `tau_sigma(y)` (Q3, `ds . f = R' != 0`),
and let the section hit `Phi_{tau_sigma(y)}(y)` lie in the nondegenerate subset of `D_+` where (N)
holds. Define `betatilde(y) = beta(Phi_{tau_sigma(y)}(y))` for `y in U_sigma`. Then `betatilde = beta`
on `Sigma_out`, `betatilde` is `C^1`, it is constant along the flow, and `d betatilde(f) = 0`.
*Proof.* `tau_sigma` is `C^1` by Q3, and `beta` is `C^1` at the section hit by Theorem 6 under (N),
so `betatilde` is `C^1`. On a flow line, `Phi_t(y)` meets `Sigma_out` at the same point as `y`, so
`betatilde(Phi_t y) = betatilde(y)`; differentiating at `t = 0`, `d betatilde(f) = 0`. This is the
smooth flow-extension the consumers use; it does **not** extend `beta` across `beta = 0`. It is
conditional on (N) at the section hit, as recorded below. QED.

**Theorem 8 (rotation invariance, J-rot).** For `R in SO(2)` acting by `R.(r_i, v_i) = (R r_i, R v_i)`:
`F(R x) = R F(x)`, `Phi_t(R x) = R Phi_t(x)`, the section and `r'` are `R`-invariant, and
`beta(R x) = beta(x)`.
*Proof.* `|R r_i - R r_j| = |r_i - r_j|` and `R(r_j - r_i) = (R r_j - R r_i)`, so `a_i(R x) = R a_i(x)`
and `F(R x) = R F(x)`. By uniqueness (Q1), `Phi_t(R x) = R Phi_t(x)`. The functions `|Y|`, `Y.V/|Y|`
and `h^2 = |Y ^ V|^2` are invariant, so `T(R x) = T(x)`, `M(R x) = M(x)`, `h^2(R x) = h^2(x)`, and
`beta(R x) = beta(x)`. QED.

The program checks the algebraic core of J-rot: `a_rotation_keeps_every_gap`,
`a_rotation_keeps_the_area_form`, `a_rotation_is_a_symplectic_map_of_the_plane`.

**Theorem 9 (range enclosure on compact sub-level sets).** Fix `b_0 > 0` and a box `B` in
`Sigma_out` with `beta >= b_0` on `B`. Then the natural interval extension of `beta`, computed by
composing the validated flow tube with the expression `1/M - h^2/(2M^2)`, contains the range
`beta(B)`.
*Proof.* Assume (N) holds at the turns of `B` (the domain on which Theorem 6 gives the needed
regularity). `D_+` is open and contains the compact `B`; `T` is continuous on `B` (Theorem 6), so
`T(B)` is bounded: `T <= T_max < infinity`. The validated flow tube on the horizon `T_max`
(Q1-Q4, Theorem 5) gives a box `Tube` with `Phi_t(x) in Tube` for all `x in B`, `t in [0, T_max]`.
The turn state `Phi_{T(x)}(x)` is in `Tube`, and `beta(x) = 1/M(x) - h(x)^2/(2M(x)^2)` is a function
of the turn state (`M = |Y| >= S1 > 0`, so no divisor is zero), so its natural interval extension over
`Tube` contains `beta(B)` by Theorem 4. QED. The enclosure at the degenerate turns `r''(T) = 0`, where (N)
fails, is not established by this argument and is carried as the open condition below.

Soundness needs no constant: `T_max` exists by compactness of `B` and continuity of `T`. An
*explicit* `T_max` is the leg-duration bound of note 39 (a6) (`T <= (6/5) M^{3/2} <= (6/5) b_0^{-3/2}`),
which is a named `sorry` of n39 (its J3); it is an interface for effectivity, not for soundness.

## 9. The obstruction at `beta = 0`, and the external interface

**Theorem 10 (the obstruction; elementary, no tidal input).** Let the safe-leg speed be bounded,
`|zeta| <= V`. Fix a horizon `t_0 > 0` and put `beta_* = 1/(S1 + V t_0)`. Then every state of
`Sigma_out` with `0 < beta < beta_*` has turn time `T > t_0`, and its turn radius obeys
`M >= 1/beta > 1/beta_*`. Hence the validated `t_0`-tube cannot contain all of `{0 < beta < beta_*}`,
and no single finite-horizon enclosure contains a neighbourhood of `beta = 0`.
*Proof.* By J-Kepler `beta = 1/M - h^2/(2M^2) <= 1/M` (as `h^2 >= 0`), so `M >= 1/beta > 1/beta_* =
S1 + V t_0`. On the safe leg `r' > 0` and `r' <= |zeta| <= V`, so `T >= (M - S1)/V > (S1 + V t_0 -
S1)/V = t_0`. QED. The program proves the arithmetic core,
`the_horizon_covers_only_larger_bindings` (`beta (S1 + V t_0) < 1` and `beta, V > 0` give
`t_0 < (1/beta - S1)/V`).

*Remark (sharper, and the one place a read bound enters — not used above).* Bounding the same
quantity from the other side needs a control on the tidal term. Writing `W` for the tidal
acceleration on the outer body and `wt = (Y/M).W`, one has at the turn (`r' = 0`, `Y.V = 0`)
`r'' = h^2/M^3 - 1/M^2 + wt/M`, so `r'' <= 0` gives `h^2 <= M(1 + M Wb)` for any `Wb >= |W|` (the
program proves `the_turn_curvature_bounds_the_squared_angular_momentum`). The safe-leg condition
`M |W| <= 1/2` at the turn — read from note 39 section 2 (a small binary at large `S`; the same shape
as n39's `S`-conditions) and **not proved here** — then gives `h^2 <= (3/2) M`, hence
`beta >= 1/(4M)`, and for a turn within the horizon (`M <= S1 + V t_0`)

    beta = 1/M - h^2/(2M^2) >= 1/(4M) >= 1/(4 (S1 + V t_0)) > 0

(the program proves `the_binding_is_bounded_below_on_a_finite_horizon`). This is the matching upper
bound on the horizon: turns within `t_0` have `beta >= 1/(4(S1 + V t_0))`, a quantity tending to `0`
as `t_0 -> infinity`. It is a refinement of Theorem 10 and is stated with the read tidal bound as an
explicit hypothesis; Theorem 10 does not use it.

**The obstruction, read from both sides.** (i) `beta = 0` forces `t_turn = infinity` (parabolic outer
orbit; no turn). (ii) For each finite horizon `t_0` the validated tube misses a neighbourhood of
`beta = 0`: the states with `0 < beta < 1/(S1 + V t_0)` have turns beyond `t_0` (Theorem 10), while
the turns within `t_0` all have `beta >= 1/(4(S1 + V t_0))` (the remark). So the literal reading of
the lemma's "its natural interval extension contains the range" over a box that meets `beta = 0` is
false at finite horizon; the corrected statement (Theorem 9) is exactly "on boxes where the turn time
is bounded", which every compact box with `beta >= b_0 > 0` gives. The `C^1` extension of `beta`
*across* `beta = 0` (which the sibling uses at the edge states) is the limit `t_0 -> infinity`; it is
the named `sorry` `beta_is_C1_across_zero` of
[r2-g8-o-n39-explicit-const.md](r2-g8-o-n39-explicit-const.md) (J5) and of
[b4-o-oscillatory-b2-explicit-const-chart.md](b4-o-oscillatory-b2-explicit-const-chart.md) (S4). It
is **not** a step of this leaf: Theorem 9 needs only Q1-Q4, and the obstruction (Theorem 10) is
elementary and proved, not assumed. The correction repairs an over-broad reading; it does not weaken
a proved claim.

## 10. The program, and exact results

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-b1-validated-flow.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-b1-validated-flow.chem.py
```

Both print

    three_bodies/leaves/b4-o-oscillatory-b1-validated-flow.chem.py: ok (20 theorems; resting 4 on assumptions)

so `--sorries` lists nothing (a program with a `sorry` would print a `to show:` line per sorry; the
"4 on assumptions" are the four theorems stated under a `given`, i.e. conditional implications, not
`sorry`s). The 20 exact theorems: the power enclosure (`k = 1,3,5,7`), the even-power factorization
and the exponent lattice (Q4'), the field and Jacobian enclosure at the sample point with gaps
`3,4,5`, the two refusals (too long a step; a tangential section), the fixed `12 x 12` symplectic
checks and the symbolic identities (S1, S2, the `Omega`-duality, rotation invariance), the Taylor
arithmetic (Q5), and the `beta` theorems (J-Kepler, the obstruction of Theorem 10, the curvature and
lower-bound refinement, and the box range bound).
`ruff check` and `ruff format --check` pass.

The sample point `r = (0,0),(3,0),(0,4)` is chosen only so its gaps `3,4,5` are rational, making the
comparison of the irrational acceleration exact; it is not a passage of any leaf of `LEAF_B`. The
symplectic instance is a harmonic oscillator, made up to test the linear algebra. No float is used.

## 11. Verdict, and what is left

**proved-conditional.** Q1 to Q5 and r29 (S1, S2, S2(ii)) are proved here by hand for the true
field, with no `sorry` and no open reduction. The `beta` facts (Theorems 6 to 9) are proved on the
turns satisfying (N), and the obstruction (Theorem 10) is proved with no extra hypothesis. Every hand
join used by Q1-Q5 and r29 (J1, J-flow, J-Kepler) is elementary and shown in place; the only reads
are the named definitions from notes 39 and 143 and the statements of the sibling leaves. The
obstruction is a proof, not an assumption, and it forces the one correction of an over-broad reading
(Theorem 9). `strict_closed = false` for the open condition (N), the read tidal bound in the optional
refinement, and the absence of an independent second-agent sound check.

**Open, in order of relevance to the exact claim.**

1. **The nondegeneracy (N).** Theorem 6 (and so Theorems 7 and 9) uses `r''(T(x)) != 0`. This does
   not follow from `beta > 0`: at a turn `beta` depends only on `(M, h)`, while `r''` also contains
   the radial tide, independent data of both signs, so the degeneracy `{r''(T) = 0}` is a
   codimension-one set. On that set Q3's transversality fails and this leaf does not show that `T`
   is `C^1`. On the O3 passage note 38's read estimate `p' = -g/r^2 < 0` (`g > 0` for large `S`)
   gives (N), but that estimate is read, not proved here, and it is not a consequence of
   `beta > 0`. Resolving this needs either the large-`S` estimate `g > 0` proved in-leaf or a fold
   analysis of `T` at the degenerate turn.
2. **The read tidal bound J-W** (`|W| <= 12 rho_q^2 S^{-2} r^{-4}`, note 39 section 2): used only in
   the sharper section-9 remark (hypothesis `M|W| <= 1/2`); no theorem above rests on it.
3. **A second-agent sound check**, to lift `strict_closed` to true.

**Smaller statements left (none is a step of this leaf).**

4. **The boundary limit.** The `C^1` extension of `beta` across `beta = 0` and the explicit constant
   `Lam` of note 39 estimate 1: the sibling's named `sorry` (`r2-g8-o-n39-explicit-const`,
   `b4-o-oscillatory-b2-explicit-const-chart`). Not resolvable by any finite-horizon computation
   (section 9); it is the sibling limit theorem.
5. **An explicit horizon.** The leg-duration bound of note 39 (a6), which turns Theorem 9's
   existential `T_max` into an explicit rational; a named `sorry` of n39, used for effectivity only.
6. **The section `S1` per passage.** This leaf uses "`s` is `C^1` with `ds . f` of one sign on the
   box" (T); for the actual O3 section this is hypothesis (E2) of r2-g8, discharged per passage.

Nothing above weakens a theorem, widens a bound, or drops a case. The field, the section, and the
integrals are the true ones; no float is used as proof. The correction (section 9) repairs an
over-broad reading that the obstruction refutes; the corrected statement is what the consumers use.
Condition (N) is recorded rather than assumed away: the C^1 statement is not claimed at the
degenerate turns.
