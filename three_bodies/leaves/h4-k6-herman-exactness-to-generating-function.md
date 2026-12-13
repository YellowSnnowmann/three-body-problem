# h4-k6-herman-exactness-to-generating-function: exactness and twist give a single-valued generating function with bounded mixed derivative

Leaf of **k6-herman** in [H-ROUND3.md](H-ROUND3.md). Kind: **reduction** (the interface between the
physical section return map and a finite-smoothness exact-twist engine). Program:
[h4-k6-herman-exactness-to-generating-function.chem.py](h4-k6-herman-exactness-to-generating-function.chem.py).

**Verdict: proved-conditional. Strictly closed: no.** Every step of the reduction is shown; the
inputs are named, not hidden. From (i) exactness of the section return map on the working band and
(ii) the twist (`d Lambda / d y` of one fixed sign, bounded away from `0` and from infinity), the
map is exact symplectic in the flat Darboux chart and admits a **single-valued** generating function
`S(x, X)` on the image annulus, with `tau_0' <= -S_{xX} <= M_0'` for explicit positive constants.
What is conditional is the *input*: (EX), (FL), (TW), (B) are named joins read from sibling leaves,
each itself conditional. The single-valuedness of `S` is **shown**, and it is shown to be
**equivalent** to the vanishing of the flux, so the interface is an exact equivalence.

## 0. What this pass adds against the previous attempt

Two passes preceded this one. The round-4 leaf found one genuine gap in the round-3 version and
sharpened the main claim. **This pass attacks the round-4 proof itself** and adds three things; it
found no false claim and no remaining gap in the reduction.

1. **A sharpness obstruction (section 3).** The reduction needs exactness as an input; this pass
   shows exactness **cannot be weakened to symplecticity**. The map
   `G_c(lambda, y) = (lambda + y, y + c)`, `c != 0`, is symplectic (`det dG = 1`) and a twist
   (`Lambda_y = 1 > 0`) but its defect `beta = c dlambda + d(y^2/2 + c y)` has flux `c != 0`, so by
   the equivalence it has **no** single-valued generating function. Hence the hypothesis `(EX)` is
   indispensable: any proof that used only `(FL)` (symplectic in the flat chart) and `(TW)` (twist)
   would be false. This is the precise obstruction that makes the interface sharp.
2. **The de Rham appeal replaced by an explicit primitive (section 2).** The round-4 Lemma 2.2
   concluded "zero flux `=>` single-valued primitive" from the abstract fact `H^1(annulus;R) = R`.
   This pass gives the **explicit** primitive `S_0(lambda,y) = int_{y_0}^y q(lambda,s) ds +
   int_0^lambda p(s,y_0) ds` and proves `dS_0 = beta`, single-valued exactly when the flux vanishes.
   The input is now the elementary chain `F'(y) = int_0^1 dy p = int_0^1 dlam q = q(1,y) - q(0,y) =
   0` (closedness plus `1`-periodicity), not an algebraic-topology theorem. The former two de Rham
   `sorry`s become one calculus `sorry` (the fundamental theorem and Leibniz).
3. **A reduced residual inventory (section 7).** The program's named `sorry`s fall from eight to
   **six**: the three analytic reads `(EX), (FL), (TW)` and three textbook facts (the inverse
   function theorem, the explicit-primitive calculus, the homotopy invariance of the flux). The
   former "composition of single-valued maps is single-valued" `sorry` is removed (it is a
   definition, not a step), and the two de Rham facts are merged into the explicit construction.
   Nothing else is used.

## Joins by reading, and sources

**Read** means opened and followed in this worktree; **quoted** means repeated from another file,
with nothing here checking it.

- [r2-g4-exactness-period-join](r2-g4-exactness-period-join.md), sections 1 to 5 with their proofs:
  **read in full.** It shows the defect form `Phi^*theta - theta` is closed, that its flux
  `c(F; C) = -2 pi |l| w(C)` is the winding of the re-rotation angle, and that `c(F) = 0` **iff** the
  winding vanishes (Claim 4). This leaf uses the negative direction: exactness (zero flux) is what
  makes `S_0` single-valued. Its joins are inherited: **J1** (units, note 95 section 1), **J2** (the
  averaging map is symplectic and rotation-equivariant, note 183 section 1), **J4** (`L = l` fixed
  nonzero), **J5** (return time smooth, section transverse, note 184 section 3), and the slice bound
  **(C)**. Its section 6 toy map (nonzero flux kills the intersection property) is the round-2
  analogue of the sharpness obstruction of section 3 below.
- [h4-k6-herman-geometric-exactness](h4-k6-herman-geometric-exactness.md), head and sections 1, 5, 6:
  **read.** Supplies join **(EX)**: on the working band, `Phi^*theta - theta = dW` with `W` real,
  smooth and single-valued, `theta = alpha|_M` the section primitive. Its own joins (J1, J2, J4, J5,
  J7, (B), (C)) are inherited and not re-checked here.
- [h4-k6-herman-standard-twist-estimates](h4-k6-herman-standard-twist-estimates.md), sections 0 to 2:
  **read.** Supplies the **magnitude** in join **(TW)**: in the flat chart the map is
  `(lambda, y) -> (lambda + gamma0 + Omega(y) + P, y + Q)` with `|Omega'(y)| = |d_x Omega^|/(nu a~)`
  in `[m_app/(beta nu), M_app/(alpha nu)]`, `nu = p^3 d^{3/2}`; its perturbation estimate (its section
  4.2) gives `|P_y| <= (1/2) m_app/(beta nu)` for `p <= p0`. Its prose (its section 2) writes the
  hypothesis as `Omega' >= tau_0`, i.e. with the **positive** sign, which is inconsistent with its own
  (2.1); that line is not used. The **sign** `Omega' < 0` used here is read from
  [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) section 2, where the scaled profile is
  `Omega^(x) = G x^{-3/2}`, `G = K (rho/2)^{3/2}`; hence `d_x Omega^ = Omega^' < 0`, and with `a~ > 0`
  this gives `Omega'(y) = (d_x Omega^)/(nu a~) < 0` pointwise on the band (one fixed sign, as the
  lemma's twist hypothesis needs). The sign is load-bearing for step 4 and section 5.
- [h4-k6-herman-fiber-darboux](h4-k6-herman-fiber-darboux.md), sections 1 to 6: **quoted** through
  the sibling standard-twist-estimates. Supplies join **(FL)**: the flat Darboux chart
  `(lambda, y) = (lambda, A(lambda, x))` with `omega|_M = dy ^ dlambda`, `y = A = int a~ dx`,
  `d_y X = 1/a~ in [1/beta, 1/alpha]`; `Psi` is a `C^5` diffeomorphism of the band onto a cylinder;
  (C3) there gives a fixed action interval independent of `lambda` and of `d`; and (C1) gives the
  **explicit primitive** `Psi^* theta_0 = A dlambda`, used in section 4 step 2.
- [h4-k6-herman-moser-complete-proof](h4-k6-herman-moser-complete-proof.md), sections 3 and 7:
  **read.** States the engine with the hypothesis `tau_0 <= dX/dy <= M0` "(equivalently a generating
  function with `tau_0 <= -S_{xX} <= M0`)". This leaf proves the equivalence and corrects the
  dictionary (section 5).
- Textbook, **from memory, not looked up:** the inverse function theorem for a `C^r` map with
  invertible derivative (`C^r` inverse); the mean value theorem (a `C^1` function with a derivative
  of one sign is strictly monotone, hence a bijection onto its interval image with `C^1` inverse);
  the chain rule and the derivative of an inverse; the fundamental theorem and differentiation under
  the integral (Leibniz) for the explicit primitive; the homotopy invariance of the integral of a
  closed form on homologous loops. Named `sorry` in the program.
- No float run is used. No paper is used that was only quoted.

## 1. Setting and the statement

Use the objects of note 183 and note 184 as in the sibling leaves. The section return map `P` acts on
the working band of the invariant surface `M`; in the chart `(lambda, r)` of h43 it is
`(lambda + gamma0 + r, r + phi(lambda, r))`, so its `lambda`-increment `u = (lambda o P) - lambda =
gamma0 + r` is a **single-valued** real function. Let `Psi` be the flat Darboux chart (FL) of the
band onto the cylinder `T x R`, and put

    G = Psi o P o Psi^{-1},     G(lambda, y) = (Lambda(lambda, y), R(lambda, y)).

The induced form is `omega_0 = dy ^ dlambda` (FL), and `theta_0 = y dlambda` is a primitive of it.

> **Lemma h4-k6-herman-exactness-to-generating-function.** Under the joins (EX), (FL), (TW) and (B),
> on the working band:
>
> 1. `G` is **exact symplectic**: `G^* omega_0 = omega_0`, and `G^* theta_0 - theta_0 = dS_0` with
>    `S_0` real, `C^4`, single-valued on the chart band;
> 2. the projection `pi(lambda, y) = (lambda, Lambda(lambda, y))` is a `C^4` diffeomorphism of a fixed
>    sub-annulus `A = T x [a, b]` of the chart band onto a compact annulus `A' = pi(A)`;
> 3. `S := -S_0 o (pi|_Gamma)^{-1}` is a real `C^4` **single-valued** function on `A'`, and on the
>    graph `dS = y dlambda - R dLambda`; equivalently `y = S_lambda`, `R = -S_Lambda`, so `S`
>    generates `G`;
> 4. `S_{lambda Lambda} = 1 / (dLambda/dy)` at fixed `lambda`, so with the physical negative twist
>    `(dLambda/dy in [-M_0, -tau_0])`,
>
>        tau_0' <= -S_{lambda Lambda} <= M_0',   tau_0' = 1/M_0,  M_0' = 1/tau_0.
>
> With the physical constants of (TW), `tau_0' = alpha nu / (2 M_app)` and
> `M_0' = 2 beta nu / m_app`, both `Theta(nu) = Theta(p^3 d^{3/2})`.

Sections 2 to 5 prove the general reduction and the equivalence; section 3 gives the sharpness
obstruction; section 6 records the `d`-dependence and the relation to the engine.

## 2. The general reduction, and the sharp equivalence

Stated once for an abstract compact annulus, then applied in section 4.

> **Lemma 2.1 (generating function of an exact twist map).** Let `A = T x [a, b]` be a compact
> annulus, `omega_0 = dy ^ dlambda`, `theta_0 = y dlambda`. Let `G : A -> T x R` be a `C^r` embedding
> (`r >= 1`) with `G^* omega_0 = omega_0` and `G^* theta_0 - theta_0 = dS_0` for a `C^r` single-valued
> `S_0` on `A`. Write `G(lambda, y) = (Lambda(lambda, y), R(lambda, y))` and suppose `dLambda/dy` has
> one fixed sign with `0 < tau_0 <= |dLambda/dy| <= M_0` on `A`. Then:
>
> (i) `pi` is a `C^r` diffeomorphism of `A` onto a compact annulus `A'`;
> (ii) `S := -S_0 o (pi|_Gamma)^{-1}` is `C^r`, single-valued on `A'`, and `dS = y dlambda - R dLambda`
> on the graph `Gamma = {(x, G(x))}`, so `y = S_lambda`, `R = -S_Lambda`;
> (iii) `S_{lambda Lambda} = 1/(dLambda/dy)` at fixed `lambda`, so `|S_{lambda Lambda}|` lies in
> `[1/M_0, 1/tau_0]`.

*Proof.*

**(i) The projection is a diffeomorphism.** Fix `lambda`. The function `y -> Lambda(lambda, y)` is
`C^r` on the compact interval `[a, b]` with derivative of one sign and modulus in `[tau_0, M_0]`, so
it is strictly monotone and maps `[a, b]` bijectively onto `[Lambda(lambda, a), Lambda(lambda, b)]`
(or the reverse interval). Its inverse `Lambda -> y(lambda, Lambda)` is `C^r` with `dy/dLambda =
1/(dLambda/dy)` (inverse function theorem). The endpoints are `C^r` in `lambda` and, by strict
monotonicity, `Lambda(lambda, a) != Lambda(lambda, b)` for every `lambda`; their order is the same for
all `lambda` by continuity on the connected circle `T`. Hence `A' := pi(A)` is the compact annulus
between the two disjoint graphs `lambda -> (lambda, Lambda(lambda, a))` and `lambda -> (lambda,
Lambda(lambda, b))`, and `pi` is a `C^r` bijection `A -> A'` with `C^r` inverse `(lambda, Lambda) ->
(lambda, y(lambda, Lambda))`. QED(i).

**(ii) The generating function.** Let `Gamma` be the graph `x -> (x, G(x))`, a `C^r` annulus. On
`Gamma` put `beta := pr_1^* theta_0 - pr_2^* theta_0 = y dlambda - R dLambda`, where `pr_1, pr_2` are
the projections of `A x (T x R)` onto the two factors. By hypothesis `pr_2^* theta_0|_{Gamma} =
G^* theta_0` and `pr_1^* theta_0|_{Gamma} = theta_0`, so `beta|_{Gamma} = theta_0 - G^* theta_0 =
-dS_0` (pulled back along the graph map). Hence `beta|_{Gamma}` is exact.

This alone does not yet give `S` on `A'`: `beta|_Gamma` lives on `Gamma`, and it must be transported
along `pi|_Gamma`, which is **not** the identity; the transport is the implicit relation `Lambda(lambda,
y) = Lambda`, and its derivative must be written out. Do so. In the source coordinates `(lambda, y)`,
`dLambda = Lambda_lambda dlambda + Lambda_y dy` (subscripts are the partials at fixed `(lambda, y)`),
so

    beta|_Gamma = y dlambda - R dLambda = (y - R Lambda_lambda) dlambda - R Lambda_y dy
               = -S_{0,lambda} dlambda - S_{0,y} dy,

giving the pointwise identities on `A`

    S_{0,lambda} = -y + R Lambda_lambda,        S_{0,y} = R Lambda_y.                       (2.1)

Now `pi|_Gamma : Gamma -> A'` is a `C^r` diffeomorphism: it is `x -> (x, G(x))` followed by `pi`, and
`pi` is a diffeomorphism by (i), so it has a `C^r` inverse `(lambda, Lambda) -> (lambda, y(lambda,
Lambda))`, where `y(lambda, Lambda)` solves `Lambda(lambda, y) = Lambda`. By the implicit function
theorem (equivalently the one-variable inverse function theorem at fixed `lambda`) and the chain rule,
differentiating `Lambda(lambda, y(lambda, Lambda)) = Lambda` gives

    y_Lambda = 1 / Lambda_y  (fixed lambda),   y_lambda = - Lambda_lambda / Lambda_y  (fixed Lambda),  (2.2)

legal because `Lambda_y != 0` on `A` (the twist). Define `S(lambda, Lambda) := -S_0(lambda, y(lambda,
Lambda))` on `A'` (the source coordinate `y` of the graph point; `S_0` is a function of `(lambda, y)`,
and `y(lambda, Lambda)` is single-valued, so `S` is a composition of single-valued `C^r` maps and is
single-valued). Differentiating with (2.1)–(2.2),

    S_Lambda = -S_{0,y} y_Lambda = -(R Lambda_y)(1/Lambda_y) = -R,

    S_lambda = -S_{0,lambda} - S_{0,y} y_lambda
             = (y - R Lambda_lambda) - (R Lambda_y)(-Lambda_lambda/Lambda_y) = y.

Hence `S_lambda = y`, `S_Lambda = -R`, i.e. `dS = y(lambda, Lambda) dlambda - R(lambda, Lambda)
dLambda` on the graph. QED(ii). The two identities are machine-checked
(`the_generating_function_recovers_the_map_by_implicit_differentiation`).

**(iii) The mixed derivative.** From (ii), `S_lambda(lambda, Lambda) = y(lambda, Lambda)`;
differentiating in `Lambda` at fixed `lambda`, `S_{lambda Lambda} = dy/dLambda = 1/(dLambda/dy)`, the
second equality by the inverse function theorem of (i). Since `|dLambda/dy| in [tau_0, M_0]`,
`|S_{lambda Lambda}|` lies in `[1/M_0, 1/tau_0]`. QED(iii).

> **Lemma 2.2 (exactness = zero flux, by an explicit primitive).** In the situation of Lemma 2.1,
> drop the exactness hypothesis and only suppose `G^* omega_0 = omega_0` and the twist. Put
> `beta := G^* theta_0 - theta_0`. Then
>
> (a) `beta` is closed; and
> (b) the following are equivalent:
>     (i) `beta = -dS_0` with `S_0 in C^r(A)` **single-valued**;
>     (ii) `oint_C beta = 0` for every (equivalently, one) essential `C^1` loop `C` of `A` — zero flux.

*Proof.* (a) `d beta = d(G^* theta_0) - d theta_0 = G^* omega_0 - omega_0 = 0`. (i) `=>` (ii): the
period of an exact form `-dS_0` on a closed loop is `S_0(C(1)) - S_0(C(0)) = 0`, because `C(1) =
C(0)` and `S_0` is single-valued (fundamental theorem of calculus).

(ii) `=>` (i), **explicitly**. Write `beta = p dlambda + q dy` in the chart, with `p, q` `C^r` and
`1`-periodic in `lambda`. Closedness is `d_y p = d_lambda q`. The flux at height `y` is `F(y) :=
int_0^1 p(lambda, y) dlambda`; differentiating under the integral (Leibniz) and using the fundamental
theorem and periodicity,

    F'(y) = int_0^1 d_y p(lambda, y) dlambda = int_0^1 d_lambda q(lambda, y) dlambda
          = q(1, y) - q(0, y) = 0,

so `F` is constant in `y`. Hence zero flux at one loop (one `y`) is zero flux at every `y`. Define

    S_0(lambda, y) := - [ int_{y_0}^y q(lambda, s) ds + int_0^lambda p(s, y_0) ds ].

Then `d_y S_0 = -q`, and `d_lambda S_0 = -[ int_{y_0}^y d_lambda q(lambda,s) ds + p(lambda, y_0) ] =
-[ int_{y_0}^y d_s p(lambda,s) ds + p(lambda, y_0) ] = -[ p(lambda,y) - p(lambda,y_0) + p(lambda,y_0)
] = -p(lambda, y)`, using `d_lambda q = d_s p`; so `dS_0 = -beta`, i.e. `beta = -dS_0`. Finally
`S_0(lambda+1, y) - S_0(lambda, y) = -int_0^1 p(s, y_0) ds = -F(y_0) = 0`, so `S_0` is single-valued.
QED.

The only inputs are closedness, `1`-periodicity, the fundamental theorem and Leibniz — the content of
`H^1(T x [a,b]; R) = R`, made explicit. The scalar halves are machine-checked
(`the_flux_of_a_closed_form_is_independent_of_the_loop`: the endpoint identity `q(1,y) - q(0,y) = 0`;
`the_primitive_period_equals_the_flux`: the primitive's period equals the flux; and the two former
`sorry`s `a_single_valued_primitive_has_zero_period`, `a_nonzero_flux_forbids_a_single_valued_primitive`).

**Why the equivalence is the right interface.** By [r2-g4-exactness-period-join](r2-g4-exactness-period-join.md)
Claim 4, for the orbit-space return map the flux is `c(F) = -2 pi |l| w(C)`, `w` the winding of the
re-rotation angle, `|l| > 0`, so (ii) holds **iff** `w = 0`. Thus "exact symplectic with the standard
primitive", "zero flux", "the winding vanishes" and "a single-valued generating function exists" are
all the same condition.

**The domain of the annulus.** Lemma 2.1 is stated for a fixed annulus `T x [a, b]` with vertical
bounds independent of `lambda`. The physical chart band is the image of fiber-darboux, whose endpoints
`A(lambda, x)` depend on `lambda`; by (FL)/(C3) it contains the fixed interval `[-alpha rho_0, alpha
rho_0]` in every fiber, so `A := T x [-alpha rho_0, alpha rho_0]` is a fixed sub-annulus of the chart
band, independent of `lambda` and of `d`. Restricting `G` to `A` preserves `G^* omega_0 = omega_0` and
the twist (same `tau_0, M_0`), so nothing is lost; the engine's `eps_0` may depend on `[a, b]`. This
replaces the parent's "restrict to some sub-annulus" by the sibling's explicit (C3).

## 3. The sharpness obstruction: exactness cannot be weakened

The equivalence of Lemma 2.2 is only useful if the exactness input is really needed; if symplecticity
plus twist already gave the generating function, `(EX)` would be redundant. It is not.

> **Claim 3.1 (obstruction).** For every `c != 0` the map `G_c(lambda, y) = (lambda + y, y + c)` of
> the annulus `T x R` is symplectic and a twist, but has no single-valued generating function of the
> kind Lemma 2.1 produces.

*Proof.* `G_c` has `Lambda = lambda + y`, `R = y + c`, so `Lambda_lambda = 1`, `Lambda_y = 1`,
`R_lambda = 0`, `R_y = 1`; `det dG = Lambda_lambda R_y - Lambda_y R_lambda = 1`, so `G_c` is
symplectic, and `Lambda_y = 1 > 0` is the twist. The defect is
`beta = G_c^* theta_0 - theta_0 = (y + c) d(lambda + y) - y dlambda = c dlambda + d(y^2/2 + c y)`, a
closed form whose flux on the `lambda`-loop is `c != 0` (the `d(y^2/2 + c y)` part is exact). By
Lemma 2.2 the equivalent property (i) fails: no single-valued `S_0` has `beta = -dS_0`; and a
single-valued generating function of the lemma's type would supply exactly such an `S_0` (Lemma
2.1(ii), `beta = -dS_0` with `S_0` single-valued), so none exists. Concretely, the formal
`S(lambda, Lambda) = -(Lambda - lambda)^2/2 - c Lambda` satisfies `S_lambda = y`, `S_Lambda = -R` but
is not single-valued: `S(lambda, Lambda + 1) - S(lambda, Lambda) = -(Lambda - lambda) - 1/2 - c` is
not identically `0`. QED. Machine-checked
(`a_symplectic_twist_map_can_have_nonzero_flux`: `det = 1`, `Lambda_y > 0`, flux `c != 0`).

**Consequences.** (1) The hypothesis `(EX)` is indispensable: symplecticity in the flat chart (which
is what `(FL)` gives) plus the twist `(TW)` does **not** imply the lemma's conclusion, so a proof
resting only on `(FL), (TW), (B)` would be false. (2) The flux criterion of Lemma 2.2 is also
essential: the obstruction is detected precisely by the nonzero flux, i.e. by the very equivalence
this leaf establishes. (3) The exactness genuinely enters through the sibling
[h4-k6-herman-geometric-exactness](h4-k6-herman-geometric-exactness.md), not through the chart. This
is the round-4 claim's sharpness, now witnessed by a machine-checked example rather than asserted.

## 4. Application: transport of exactness through the flat chart

Take `A` the fixed sub-annulus of section 2, image `A'`, `G = Psi o P o Psi^{-1}`. Four checks.

> **Lemma 4.1 (primitive independence).** Let `omega := omega|_M` on the band `M`, and let `Theta,
> Theta'` be two `C^r` primitives of `omega`. Let `P : M -> M` be the return diffeomorphism, whose
> `lambda`-increment `u := (lambda o P) - lambda` is single-valued (section 1: `u = gamma0 + r`). Put
> `beta = P^* Theta - Theta`, `beta' = P^* Theta' - Theta'`. Then `flux(beta) = flux(beta')`; in
> particular `beta` is exact (zero flux) if and only if `beta'` is.

*Proof.* `eta := Theta' - Theta` is closed (`d eta = omega - omega = 0`). Then `beta' - beta =
P^* eta - eta`, whose flux on a loop `C` is `oint_{P(C)} eta - oint_C eta`. The return `P` is
homotopic to the identity on the annulus `M` (it is `R_{-psi^} o phi^{tau}`, a flow-return map), so
`P(C)` is homologous to `C` and the two integrals agree; hence `flux(beta' - beta) = 0` and
`flux(beta) = flux(beta')`. Exactness is then the vanishing of the flux, the same condition for both,
by Lemma 2.2. QED. Machine-checked (`the_return_preserves_the_flux_of_a_closed_form`).

1. **`G^* omega_0 = omega_0`.** First `P` preserves `omega|_M`: the physical return is `P = R_{-psi^}
   o Phi~` with `Phi~ = phi^{tau}` the variable-time flow map and `R_{-psi^}` a rotation; the flow
   preserves `omega` (it is the Hamiltonian flow of `H`, J1) and the rotation preserves `omega =
   d alpha`, so `P^* omega|_M = omega|_M`. With `Psi^* omega_0 = omega|_M` (FL), `G^* omega_0 =
   omega_0`. Equivalently `beta_0 := G^* theta_0 - theta_0` is closed: `d beta_0 = 0` (Lemma 2.2(a));
   in coordinates this is `d(y dlambda - R dLambda) = (det dG - 1) dlambda ^ dy = 0`, machine-checked
   (`the_primitive_one_form_is_closed_exactly_when_the_map_is_symplectic`).
2. **`G^* theta_0 - theta_0 = dS_0`, `S_0` single-valued.** Let `theta_M := Psi^* theta_0`, a
   primitive of `omega|_M`. By (EX), `P^* (alpha|_M) - (alpha|_M) = dW` is exact, so its flux is
   zero. By **Lemma 4.1** (with `Theta = alpha|_M`, `Theta' = theta_M`) the flux of `P^* theta_M -
   theta_M` is also zero, and by **Lemma 2.2** (ii)`=>`(i) — the explicit primitive — it is exact,
   `P^* theta_M - theta_M = dW_1` with `W_1` a single-valued `C^r` function. Pulling back by
   `Psi^{-1}`, `G^* theta_0 - theta_0 = (Psi^{-1})^*(P^* theta_M - theta_M) = d(W_1 o Psi^{-1})`.
   Set `S_0 := W_1 o Psi^{-1}`, real and single-valued on the chart band. **This is the step the
   round-3 version skipped**; Lemma 4.1 supplies the primitive change, and it needs only that the
   return preserves the loop class.
3. **Twist.** By (TW), `dLambda/dy = Omega'(y) + P_y` with `Omega' < 0`, `|Omega'| in
   [m_app/(beta nu), M_app/(alpha nu)]`, `|P_y| <= (1/2) m_app/(beta nu)` for `p <= p0`. Hence
   `dLambda/dy in [-M_0, -tau_0]` with `tau_0 = (1/2) m_app/(beta nu)`, `M_0 = 2 M_app/(alpha nu)`
   (the second uses `m_app alpha <= M_app beta`, valid since `m_app <= M_app` and `alpha <= beta`).
   Both are positive and finite on the compact band.
4. **Regularity.** `Psi` is `C^5` (FL), the return `P` is smooth on the band, and `W` is smooth
   (geometric-exactness Claim A and C); so `S_0` is `C^4` (indeed `C^5`) and `Lambda` is `C^4`,
   giving `S` of class `C^4` by the inverse function theorem.

With these, Lemma 2.1 applies verbatim and yields the statement of section 1, with `tau_0' = 1/M_0 =
alpha nu/(2 M_app)` and `M_0' = 1/tau_0 = 2 beta nu/m_app`.

**The explicit primitive of fiber-darboux.** (FL) gives `Psi^* theta_0 = A dlambda` with `A(lambda,
x) = int_{x_0}^x a~ ds` (fiber-darboux (C1)). So `theta_M` is *explicit*, and the `S_0` of step 2 is
the explicit primitive of Lemma 2.2 applied to `P^* theta_M - theta_M`. **Actionable sharpening:**
if the sibling recorded the exactness already for the chart primitive, i.e. `Psi^* theta_0 - alpha|_M
= d phi` with `phi` single-valued and explicit, then Lemma 4.1 would be unnecessary and the loop-class
input would drop out. It is not recorded there, so the input stays.

## 5. The mixed derivative, the reciprocal dictionary, and the converse

`tau_0 <= -S_{xX} <= M_0` means exactly that the twist is bounded away from `0` and from infinity,
transported to the generating function.

1. `S_{lambda Lambda} != 0` everywhere on `A'`: the map is a twist iff `S_{lambda Lambda}` has one
   sign, which is what lets the map be recovered from `S` (Lemma 5.1 below).
2. The bound is two-sided: `S_{lambda Lambda}` is bounded away from `0` (by `1/M_0`) and from
   infinity (by `1/tau_0`). The engine's smallness constant `eps_0(gamma, tau, tau_0, M0, a, b, r)`
   depends on both ends.
3. **Reciprocal dictionary.** `dX/dy in [tau_0, M0]` (positive twist) corresponds to `S_{xX} in
   [1/M0, 1/tau_0]`. The engine's two printed forms agree only when `tau_0 M0 = 1`; in general
   `(tau_0, M0) -> (1/M0, 1/tau_0)`. Machine-checked
   (`the_twist_bounds_transfer_to_the_mixed_derivative`). For the physical map the transport gives
   `tau_0' = 1/M_0`, `M_0' = 1/tau_0`.

**The sign, and the engine's dictionary.** In the physical chart `Omega' < 0`, so `dLambda/dy < 0`
and `S_{lambda Lambda} < 0`; hence `-S_{lambda Lambda} > 0` and the bound `tau_0' <= -S_{lambda
Lambda} <= M_0'` holds **as written**. The engine's section 3 states `tau_0 <= dX/dy <= M0` and, in
the same line, "equivalently a generating function with `tau_0 <= -S_{xX} <= M0`". Those two halves
use opposite sign conventions: with `y = S_x`, `R = -S_X` one has `S_{xX} = 1/(dX/dy)`, so a
**positive** twist gives `S_{xX} > 0` and `-S_{xX} < 0`. The physical twist is negative, so the
printed form is correct for this map; for a general map the hypothesis must be read with the sign of
the twist, i.e. `|S_{xX}| in [1/M0, 1/tau_0]`. Machine-checked
(`a_positive_twist_flips_the_sign_of_the_mixed_derivative`).

> **Lemma 5.1 (converse).** Let `S : A' -> R` be `C^r` (`r >= 2`) on a compact annulus `A' = T x
> [c, d]`, with `S_{lambda Lambda}` of one sign and `|S_{lambda Lambda}| in [tau_0', M_0']`,
> `tau_0' > 0`. Then there is a `C^{r-1}` embedding `G : A -> T x R` (with `A` the annulus `{(lambda,
> y) : y in image of S_lambda}`) with `G^* omega_0 = omega_0`, `G^* theta_0 - theta_0 = -dS`
> single-valued, and `tau_0 <= |dLambda/dy| <= M_0`, where `tau_0 = 1/M_0'`, `M_0 = 1/tau_0'`.

*Proof.* For fixed `lambda`, `Lambda -> S_lambda(lambda, Lambda)` has derivative `S_{lambda Lambda}`
of one sign, so it is strictly monotone; solve `y = S_lambda(lambda, Lambda)` for `Lambda =
Lambda(lambda, y)` on the range of `S_lambda`, a `C^{r-1}` map with `dLambda/dy = 1/S_{lambda
Lambda}`. Put `R(lambda, y) := -S_Lambda(lambda, Lambda(lambda, y))` and `G = (Lambda, R)`. Then `dS =
S_lambda dlambda + S_Lambda dLambda = y dlambda - R dLambda` on the graph, so `theta_0 - G^* theta_0
= dS` is exact with `S_0 := -S` single-valued, and `G^* omega_0 = omega_0` follows by applying `d`.
The twist bound is `|dLambda/dy| = 1/|S_{lambda Lambda}| in [1/M_0', 1/tau_0']`. QED.

So "exact twist map with `tau_0 <= |dLambda/dy| <= M_0`" and "single-valued generating function with
the reciprocal bound on `S_{xX}`" (sign matched to the twist) are the same hypothesis. Combined with
Lemma 2.2 this is a genuine equivalence: the map is an instance of the engine exactly when it has this
generating function.

## 6. Dependence on `d`, and the relation to the engine

The constants are `tau_0 = (1/2) m_app/(beta nu)`, `M_0 = 2 M_app/(alpha nu)`, `nu = p^3 d^{3/2}`; the
generating-function bounds are the reciprocals, `tau_0' = alpha nu/(2 M_app)`, `M_0' = 2 beta nu/m_app`,
both `Theta(nu) = Theta(p^3 d^{3/2})`. They are **positive and finite for each fixed `d`**, which is
all the reduction needs. They are **not `d`-free**: as `d -> 0` along `exp(-a/p^3) <= d <= d0`, `nu ->
0` and `[tau_0', M_0']` shrinks to `0`. The engine's `eps_0` is monotone in its `(tau_0, M0)`
arguments, so a `d`-uniform conclusion would need `d`-free bounds; that is the separate open
obligation of [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) (its SUP and SUP_lam) and of
[h4-k6-herman-uniform-exact-transport](h4-k6-herman-uniform-exact-transport.md) parts (A), (B). This
leaf does not settle it; it records that the interface itself is `d`-free in form (the identities `y =
S_lambda`, `R = -S_Lambda`, `S_{lambda Lambda} = 1/(dLambda/dy)` carry no `d`), and that the only
`d`-dependence enters through the twist bound.

The engine [h4-k6-herman-moser-complete-proof](h4-k6-herman-moser-complete-proof.md) section 3 is
stated for "an exact symplectic diffeomorphism onto its image, of twist form with `tau_0 <= dX/dy <=
M0` (equivalently a generating function with `tau_0 <= -S_{xX} <= M0`)". Sections 2 to 5 prove that
equivalence in full (with the reciprocal constants of section 5), so the physical return map is an
instance of the engine as soon as (EX), (FL), (TW), (B) hold. The engine's own `sorry` (the analytic
core) and the `d`-uniformity obligations are untouched here.

## 7. What is shown, and what is not

**Shown by hand, in full (from the joins below):**

1. Section 2, Lemma 2.1: the projection `pi` is a `C^r` diffeomorphism; `S = -S_0 o (pi|_Gamma)^{-1}`
   is `C^r`, single-valued, `dS = y dlambda - R dLambda` (by the explicit implicit-function
   computation (2.1)–(2.2)); `S_{lambda Lambda} = 1/(dLambda/dy)` with the two-sided bound.
2. Section 2, Lemma 2.2: the sharp equivalence exactness / zero flux / single-valued generating
   function, both directions, the forward one by the fundamental theorem and the backward one by the
   **explicit primitive** (no abstract de Rham appeal).
3. Section 3, Claim 3.1: the sharpness obstruction — a symplectic twist map with nonzero flux and no
   single-valued generating function — so `(EX)` is indispensable.
4. Section 4, Lemma 4.1: primitive independence, from the homotopy invariance of the flux; then the
   transport of symplecticity and exactness through the flat chart, the twist bound with `P_y`, and
   the regularity.
5. Section 5: the twist condition in generating-function form, the exact reciprocal dictionary, and
   the converse, so the interface is an equivalence.

**Not shown (named joins, none checked by a program):**

- **(EX)** exactness of the return on the band, with `S_0` single-valued (read from
  h4-k6-herman-geometric-exactness; its own joins J1, J2, J4, J5, J7, (B), (C) are inherited and are
  themselves conditional).
- **(FL)** the flat Darboux chart and `omega|_M = dy ^ dlambda`, with the explicit primitive `A
  dlambda` (quoted from h4-k6-herman-fiber-darboux through the sibling; its joins J1, J2 are the open
  FZQ and SUP_lam).
- **(TW)** the twist magnitude (read from h4-k6-herman-standard-twist-estimates; conditional on FZQ,
  RD5, SUP_lam) and its **sign** `Omega' < 0` (read from r3-k6-herman-d-uniformity section 2,
  `Omega^(x) = G x^{-3/2}` decreasing).
- **(B)** the band lies in the chart domain `U` (read from h42 / r2-g3).
- Textbook: the inverse function theorem with `C^r` inverse and the mean-value/monotone form; the
  fundamental theorem and Leibniz for the explicit primitive; the homotopy invariance of the integral
  of a closed form on homologous loops. Named `sorry` in the program.

**Named `sorry` in the program — six, down from eight.** The three analytic inputs
(`input_exact_section_return_with_a_single_valued_primitive`, `input_flat_darboux_chart`,
`input_twist_value_and_sign`) and three textbook facts
(`the_inverse_function_theorem_with_cr_inverse`,
`the_primitive_is_recovered_by_the_explicit_integral`,
`the_return_preserves_the_generating_loop_class`). Removed this pass: the two de Rham `sorry`s
(`H^1(annulus) = R`, `two primitives differ by c dlambda + dphi`), folded into the explicit primitive
of Lemma 2.2 and Lemma 4.1; and the "composition of single-valued maps is single-valued" `sorry`,
which is a definition and is now stated inline. Everything else is exact algebra or exact arithmetic.

**Status.** *Proved-conditional* on (EX), (FL), (TW), (B) and the three textbook facts. *Not*
"proved": the three dynamical joins are read from sibling leaves and are themselves conditional, and
the textbook facts are not machine-checked. *Not* "reduced": every step of this leaf's own statement
is shown; the inputs are external joins, not open sub-lemmas. **Strictly closed: no** — there are
read-only joins and no second reader.

## 8. Obstruction to strict closure (precise)

The gap between `proved-conditional` and `proved` here is **not** inside the reduction; it is the four
input joins. Three remarks make that precise.

1. The interface cannot be made unconditional from within this leaf: (EX), (FL), (TW), (B) are
   statements about the physical three-body return map that live in other leaves. Re-deriving them
   here would repeat those leaves. What *this* leaf can do — and now does — is make the logical
   passage airtight (Lemmas 2.1, 2.2, 4.1, 5.1) and show it is **sharp** (Claim 3.1).
2. The generating-function interface does **not** reduce the k6 route's dependency count: the engine
   is stated for the map directly, so the passage "exact twist map `hArr` a generating function" is
   needed only for the generating-function form of the theorem. Choosing the map form would make
   Lemma 2.1 unnecessary but would not remove (EX), (FL), (TW). Either way the four joins remain.
3. By the workflow's strict rule (a *second agent* checks the whole argument), strict closure is out
   of a single agent's reach on any leaf that carries a read join. Every core in H-ROUND3 is unclosed
   for the same reason.

## 9. Checks run

    uv run chemlean three_bodies/leaves/h4-k6-herman-exactness-to-generating-function.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-exactness-to-generating-function.chem.py

Exact results: exit 0, `not finished (22 theorems; resting 6 on sorry, 15 on assumptions)`, and
`--sorries` lists exactly the six named sorries above. The program checks the scalar steps: the
reciprocal identity `S_{lambda Lambda} = 1/(dLambda/dy)` on the linear model `Lambda = lambda + gamma0
- k y`; the generating-function identities `y = S_lambda`, `R = -S_Lambda`; the transfer of the twist
bounds to `[1/M_0, 1/tau_0]` (the reciprocal dictionary); the sign `-S_{lambda Lambda} = 1/k > 0` for
a negative twist; the closure of the primitive one-form from symplecticity; the implicit-function
recovery of the map (witness `(Lambda_lambda, Lambda_y, y, R) = (3, 5, 1, 2)` gives `S_Lambda = -2 =
-R`, `S_lambda = 1 = y`); the loop-independence of the flux and the period-equals-flux identity of the
explicit primitive; and, added this pass, the sharpness obstruction
(`a_symplectic_twist_map_can_have_nonzero_flux`: `det = 1`, `Lambda_y = 1 > 0`, flux `c > 0`). No
float run; the samples are rationals. `ruff check` and `ruff format --check` on this program pass. Not
run here (final judge): the full test suite and `--sorries` on `general_theorem.chem.py` (this leaf is
not linked from it). Only this leaf and its program were written; no other file was edited and no
commit was made.
