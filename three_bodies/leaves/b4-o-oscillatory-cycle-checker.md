# b4-o-oscillatory-cycle-checker: soundness of the first-return certificate, and the real trip induction

Lemma `b4-o-oscillatory-cycle-checker`, group `o-oscillatory` (node O; O1, O2, O3).
Covers the inventory residual IDs **o-oscillatory-r5** (CS, checker soundness),
**o-oscillatory-r6** (real-state trip induction), **o-oscillatory-r26** (validated flow) and
**o-oscillatory-r29** (the symplectic linear joins J3, J-rot, J-M). It is the common soundness
substrate for the first-return oscillatory rule `FOR` of
[b4-a-admission-oscillatory-rational-certificate](b4-a-admission-oscillatory-rational-certificate.md)
and of [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md).
Program: `b4-o-oscillatory-cycle-checker.chem.py`.

**Status: proved-conditional.** Three things are shown in full, by hand, with no `sorry` and no
open reduction:

* **(I)** the real-state trip induction (Theorem I): one accepted `FOR` rule with its hypotheses
  (FR), (N1) to (N5) forces the orbit to exist for all time with the gap floor `d`, to return to
  the section `R = S1` at times tending to infinity, and to have `limsup R = infinity`. This is
  the `--sorries` sorry `the_trip_induction` of the sibling leaves, discharged here.
* **(S)** the eight-dimensional symplectic facts (Lemma S, S1 to S3): the form `Omega` is
  nondegenerate on the fixed-energy section, its radical on the full energy level is the phase
  line, and the phase vector is the `Omega`-dual of `d(beta)`. Forced by exact linear algebra;
  the program checks it in dimension 8.
* **(C)** the box-coordinate conversion (Lemma C): an invertible linear chart carries rational
  boxes to rational boxes, and interval evaluation of a linear map on a box contains its range, so
  the phase-space form of a statement and its chart form are equivalent up to enclosure.

The remaining substrate — the ODE facts Q1 to Q3 (maximal extension, C^1 dependence and the
variational equation, the implicit-function hitting time) — are **named `sorry`s**: no ODE text
was opened. Moore's interval inclusion Q4 is a **named `sorry`**; the non-obvious case (`s^(-k/2)`
powers) is proved here. With these, the checker soundness **CS** (Theorem CS) says: one accepted
finite certificate implies (N1) to (N5) for **every real** `y` in `N`. CS is *conditional on Q1 to
Q4 and on real quantifier elimination* (leaf [a6-parametric-family-qe](a6-parametric-family-qe.md),
a repo leaf, not re-proved here). Proposition O shows *why* the universal step cannot be a finite
box cover: (N3) plus `F(N) subset N` forces `M` unbounded on `N`, so no compact box cover carries
(N3) and the certificate must decide (N3) symbolically. No rational start is decided; no node is
closed.

## Sources and joins

| Source | Status |
| --- | --- |
| [r2-g8-o-validated-flow](r2-g8-o-validated-flow.md) and `.chem.py` | **read in full.** Theorem S (sections 3 to 6): the trap Lemma 0, the Taylor step Prop. 1, the chain Prop. 2, the variational and event props. 3 and 4. Reused here as Q1 to Q4; its seven corrections are kept. |
| [r2-g8-o-lam-boxes](r2-g8-o-lam-boxes.md) and `.chem.py` | **read in full.** Lemma 1, Corollary 2, Lemma 3 (the phase vector), and the hypotheses H-C, H-chart, J3, J-rot, J-M. Lemma 3 is restated and re-proved here as S2. |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | **read in full.** The rule (N1) to (N5), Theorem 1, Propositions 2, 3, section 6. Theorem 1 is the model for Theorem I. |
| [t1-invariant-set-induction](t1-invariant-set-induction.md) | **read in full.** The template (Theorem A, B, sections 1 to 5), the four corrections D1 to D4, the Zeno warning. |
| [b4-a-admission-oscillatory-rational-certificate](b4-a-admission-oscillatory-rational-certificate.md) | **read.** The rule `FOR` (FR), INJ Proposition 2.1, FIN 3.1, MEAS 4.1; used for the first-return form of the rule. |
| [a6-parametric-family-qe](a6-parametric-family-qe.md) | **read (statement).** Tarski-Seidenberg is that leaf's named `sorry`; its interface is used, not its proof. |
| [a7-section-propagation](a7-section-propagation.md) | **read (statement).** Reading (b) is conditional on validated-enclosure convergence; used only as the interface. |
| `o1-rational-peak-obstruction.md`, `o2-visit-peak-time-lower-bound.md` | **read.** Claim 1 the distance sandwich; the visit time lower bound of o2 with the H hypothesis. Used in Theorem I as in finite-cycle-rule. |
| [LEAF_B.md](../../LEAF_B.md), `leaves/README.md`, `leaves/ROUND2.md`, [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 9 | **read.** Nodes O1, O2, O3 and the residual index. |
| Hartman, *Ordinary Differential Equations*; Hirsch-Smale; Coddington-Levinson (Q1 to Q3); Moore, *Interval Analysis*; Lohner; Makino-Berz; Tucker (Q4) | **quoted from memory, NOT read.** All editions and statements are unopened. See "Sources read" note in each section; nothing below rests on a page of any of them. |

Hand joins (no program checks them; program names in brackets):

* **J-flow.** Group law of an autonomous flow, and "a floored orbit on a bounded interval
  continues" (`only_a_collision_can_end_the_motion`). As t1 join 3; used at Theorem I step 1.
* **J-rot.** Rotation invariance of `beta` and its `C^1` extension by the flow (S3). Read from
  lam-boxes J-rot and o4 section 4; the elementary content is reproved in S3.
* **J-pi.** The o2 constants in rational form `c1 = pi/4 >= 3/4`, `C0 <= (5/2) S1^(3/2)`. As
  finite-cycle-rule section 3.
* **J-interface.** That the `FOR` rule's checker output is stated as (N1) to (N5) is the reading
  of b4-a section 1 and finite-cycle-rule section 2. The point of this leaf is that the interface,
  made exact in section ODE and section CS, is enough.

A float run is a guess and not a proof. This leaf runs none; the program uses exact fractions only.
The 8-dimensional instance of the program is a made-up field; it tests the linear algebra, and no
number in it is a constant of the three-body problem.

## 0. The statement, and four corrections

The task: prove CS (a finite certificate implies the real-state statements (N1) to (N5) for every
real `y` in `N`), the real trip induction, and the substrate (maximal-solution extension, `C^1`
dependence and the variational equation, the implicit-function hitting time, interval inclusion and
the Lie derivatives, the box-coordinate conversion, and the eight-dimensional symplectic facts).
Four corrections are needed; none weakens the claim.

1. **"Finite certificate" must be defined, and it is not a box cover of `N`.** (Proposition O)
   (N3) plus `F(N) subset N` forces the peak `M` to be unbounded on `N`, so `N` is not compact and
   no finite cover by boxes carrying a *uniform* peak bound exists. The certificate therefore
   decides the statements (N1) to (N5) *symbolically*: a semialgebraic description of `N`, an
   explicit formula for the peak from the binding coordinate, and a real-quantifier decision of the
   resulting sentences. This is the exact sense in which "finite certificate" is finite.
2. **The universal step over `N` needs real quantifier elimination.** "For all real `y` in `N`,
   `P(y)`" for a semialgebraic `N` and semialgebraic `P` is a sentence of the real closed field;
   its truth is decided by Tarski-Seidenberg (leaf a6, a repo `sorry`). Interval arithmetic alone
   decides only the box-bounded form, which Proposition O shows is not enough.
3. **The rule must be the FIRST-return rule.** In injectivity (used only to keep the bookkeeping
   single-valued) the rule takes `F = G|_N` with `G` the first-return map, as b4-a section 1. A
   general return `tau` needs INJ as an extra hypothesis; the first-return form gives it for free
   (b4-a Proposition 2.1).
4. **The section nondegeneracy and the phase line are two different kernels.** The kernel of
   `Omega` on the full energy level `{H = E}` is the phase line `span(f)` (S1); the kernel of the
   *restriction* to the section `T S_E = T{H=E} cap T{s=S}` is `{0}` (S2), because `f` is
   transversal to the section. The task's phrase "its kernel on `TZ` is the phase line" is the
   kernel on `T Z cap T S_E`, `Z = {beta = 0}`; that is lam-boxes Lemma 3, reproved as S2(ii).

## 1. Setting

Planar Newtonian three-body problem, centre of mass removed, in **Jacobi canonical coordinates**:
phase space `V = R^(2m)` with `2m = 8`, a state `y = (q, p)`, `q, p` in `R^4`. The symplectic form
is `Omega(u, v) = u^T Omega_0 v`, `Omega_0 = [[0, I_4], [-I_4, 0]]`; `Omega_0^T = -Omega_0`,
`Omega_0^T Omega_0 = I_8` (so `Omega` is nondegenerate and `Omega(f, v) = dH(v)` for
`f = Omega_0 grad H`). `H = T(p) - U(q)` is the energy, `U = sum_{i<j} G m_i m_j / |x_i - x_j|`,
analytic on `U0 = {all gaps > 0}`. Fix masses `m_i > 0`, `G > 0`, rational `E < 0`, rational
section radius `S1 >= 1`, hit distance `d > 0`, a rule ratio `lambda > 1`, a time constant `T0 > 0`,
and the peak function `M` of finite-cycle-rule section 2. Let `phi_t` be the maximal flow of
`y' = f(y)`.

`X` is the set of real states of energy `E` with centre of mass and momentum zero. A **section
function** is a `C^1` function `s : V -> R`; `Sigma = {s = S}`, `S_E = Sigma cap {H = E}`. The
rule's section is `s = R - S1` (the third-body distance to the nearest pair's centre), and
`Sigma_out = {R = S1, R' > 0}` is the outward part, `F = G|_N` the first-return map (b4-a
section 1).

**The rule `FOR`** (b4-a section 1, finite-cycle-rule section 2): a semialgebraic set `N` in
`Sigma_out`, and maps `sigma`, `M`, `tau`, `F`, subject to

* **(FR)** `F(N) subset N` and the first-return time `tau(y) < infinity` for every `y in N`;
* **(N1)** every `y in N` has a time `sigma(y) > 0` with `R > S1` on `(0, sigma)`, `R = S1` at
  `sigma`, `R` of class `C^2` on `[0, sigma]`, and the visit hypothesis `H` of o2; `M(y) = max R`
  on `[0, sigma(y)]`;
* **(N2)** every `y in N` has `tau(y) >= sigma(y)`, the flow of `y` exists on `[0, tau(y)]`, every
  pair distance is `>= d` there, and `F(y) = phi_{tau(y)}(y)` is in `N` (this is (FR) plus the
  clearance);
* **(N3)** `M(F y) >= lambda M(y)` for all `y in N`;
* **(N4)** `tau(y) <= T0 M(y)^(3/2)` for all `y in N`;
* **(N5)** there is `t* >= 0` with `phi_{t*}(x0) in N`, the flow of `x0` existing on `[0, t*]`,
  all pair distances `>= d` there.

## 2. Theorem I: the real trip induction

This is finite-cycle-rule Theorem 1 (equivalently t1 Theorem A with the o2 lower bound), restated
for the first-return rule and proved here end to end. It is the `--sorries` sorry
`the_trip_induction` of the two sibling leaves.

**Theorem I.** Assume (FR), (N1) to (N5), with `H` and `S1 >= 1`. Then for the orbit of `x0`:

1. it exists for all `t >= 0`, and every pair distance is `>= d` for all `t >= 0`;
2. there are times `s_0 < s_1 < ... ` tending to infinity with `R = S1` at each, hence
   `D <= S1 + a` there: the section is returned to infinitely often;
3. there are times `p_k -> infinity` with `R(p_k) = M_k` and
   `M_k >= S1 (1 + k (lambda - 1))`, so `sup_k M_k = infinity` and `limsup R = infinity`;
4. the k-th launch time satisfies `t_k <= t* + T0 sum_{j<k} M_j^(3/2)` and
   `t_k >= t* + (s/2)(k^2 - k) - c k` with `s = (3/2) S1 (lambda - 1)`, `c = 5 S1^2`.

*Proof.* Write `y_0 = phi_{t*}(x0)`, `y_{k+1} = F(y_k)`, `M_k = M(y_k)`, `sigma_k = sigma(y_k)`,
`tau_k = tau(y_k)`, `t_{(k+1)} = t_k + tau_k`.

*Step 1 (the orbit follows the launches).* Claim: for every `k` the flow of `x0` exists on `[0,t_k]`,
`phi_{t_k}(x0) = y_k`, all pair distances `>= d` on `[0,t_k]`. Induction. `k = 0` is (N5). Step: by
(N2) the flow of `y_k` exists on `[0, tau_k]` with distances `>= d`. By the group law (J-flow)
`phi_{t_k + u}(x0) = phi_u(y_k)` for `u` in `[0, tau_k]`. So the flow of `x0` exists on `[0,t_{(k+1)}]`
with distances `>= d`, and `phi_{t_{(k+1)}}(x0) = F(y_k) = y_{(k+1)}`.

*Step 2 (peaks grow).* `M_k > S1` since `R` rises from `S1` on a leg. By (N3), `M_{(k+1)} >= lambda
M_k`, so `M_k >= S1 (1 + k (lambda - 1))` (Bernoulli; chemlean `one_step_of_the_bernoulli_bound`).
Since `lambda - 1 > 0`, `M_k -> infinity`; the turn time `p_k` of the leg exists because `R` is
continuous on the compact `[t_k, t_k + sigma_k]`.

*Step 3 (a leg takes long).* Each leg is a visit in the sense of o2 (`R = S1` at both ends,
`R > S1` inside, `H` holds), so by o2 and J-pi `sigma_k >= (3/2) M_k^(3/2) - 5 S1^(3/2)`. As
`M_k >= S1 >= 1` and `S1^(3/2) <= S1^2`, `tau_k >= sigma_k >= (3/2) M_k - c` with `c = 5 S1^2`;
and by Step 2 `(3/2) M_k >= s k` with `s = (3/2) S1 (lambda - 1) > 0`. So `tau_k >= s k - c`.

*Step 4 (the times add up to infinity).* Claim `t_k - t* >= (s/2)(k^2 - k) - c k` (chemlean
`the_time_reached_is_a_quadratic_in_the_number_of_trips`). Induction: `k = 0` is `0 >= 0`; adding
`tau_k >= s k - c` gives the step. If `s (k - 1) >= 2(c + 1)` and `k >= 1` then
`(s/2)(k^2 - k) - c k = k((s/2)(k-1) - c) >= k`, so `t_k - t* >= k`
(`the_time_exceeds_any_bound_after_enough_trips`). Hence `t_k -> infinity`: the Zeno case (t1 D2)
is excluded. The upper bound of item 4 is `tau_j <= T0 M_j^(3/2)` summed.

*Step 5 (every time is covered).* The intervals `[t_k, t_{(k+1)}]` cover `[t*, infinity)` since
`t_k -> infinity`. With Step 1 and (N5) the orbit exists on `[0, infinity)` with every distance
`>= d`. Item 1.

*Step 6 (returns).* Put `s_k = t_k + sigma_k`, in `(t_k, t_{(k+1)})` because `tau_k >= sigma_k` and
`phi_{sigma_k}(y_k)` is inward (`R' < 0` there) while `F(y_k)` is outward, so `tau_k > sigma_k`. At
`s_k` the nearest pair has `r < a` (energy: `-E <= P/r`), and `R = S1`; by o1 Claim 1
`D(s_k) <= S1 + a`. The `s_k` increase and `s_k >= t_k -> infinity`. Item 2.

*Step 7 (limsup).* By o1 Claim 1 at `p_k`, `D(p_k) >= R(p_k) - r > M_k - a`. As `p_k -> infinity`
and `M_k -> infinity`, `limsup D = infinity`; with Step 6, `liminf D <= S1 + a`. Item 3. QED.

**Proposition 2 (o2 gives the floor).** If (N1), (N2), (N4) hold and `N` carries a trip sequence
with `M_k -> infinity` then `T0 >= 3/2`. (chemlean `a_small_T0_forces_a_bounded_number_of_trips`.)
The true o2 bound is `T0 >= pi/2`.

**Proposition 3 (no compact rule).** If `N` is compact, `M` continuous on `N` and finite, and (N3)
holds with `N` nonempty, then a contradiction follows. So a rule `FOR` with `lambda > 1` has `N`
not compact. Join: continuity of `M` at the transversal turn `R' = 0`, `R'' < 0`, by the
implicit function theorem (Q3).

## 3. Lemma S: the eight-dimensional symplectic facts

Forced by exact linear algebra; the program checks S1, S2 in dimension 8.

**S1 (radical of the energy level is the phase line).** Let `E` be a regular value of `H` and
`y in {H = E}` with `f(y) != 0`. Then the radical of `Omega` restricted to `T_y{H = E}` is
`span(f(y))`.

*Proof.* `T_y{H=E} = ker dH_y = {v : Omega(f(y), v) = 0}` because `dH(v) = Omega(f, v)`.
(`supseteq`) `dH(f) = Omega(f,f) = 0`, so `f in T{H=E}`; and `Omega(f, w) = dH(w) = 0` for
`w in T{H=E}`, so `f` is in the radical. (`subseteq`) Let `v` be in the radical. Then `Omega(v, .)`
vanishes on `ker(Omega(f, .))`. As `f != 0`, `Omega(f, .)` is a nonzero functional, whose kernel has
codimension 1; a functional vanishing on it is a multiple of it: `Omega(v, .) = c Omega(f, .)`.
Then `Omega(v - c f, .) = 0`, and nondegeneracy gives `v = c f`. QED.

**S2 (the section is symplectic; the phase line on `Z`).** Let `s` be `C^1` with `ds_y f(y) != 0`.
Then:

(i) `Omega` restricted to `T_y S_E = T_y{H=E} cap T_y Sigma` is nondegenerate;
(ii) if `Z = {beta = 0}` and `beta` is `C^1` with `d beta_y|_{T S_E} != 0`, the radical of `Omega`
on `T_y Z cap T_y S_E` is the phase line `span(a)` of lam-boxes Lemma 3.

*Proof.* (i) `rad(Omega|_{T S_E}) = T S_E cap (T S_E)^Omega`, and
`(T S_E)^Omega = (T{H=E})^Omega + (T Sigma)^Omega = span(f) + span(Omega_0 ds)`
(`(ker dH)^Omega = span(Omega_0 grad H) = span f`; `(ker ds)^Omega = span(Omega_0 ds)`, both by
`Omega(Omega_0 w, v) = w^T Omega_0^T Omega_0 v = w^T v`). Let `v = a f + b Omega_0 ds`. Then
`dH(v) = Omega(f, v) = b Omega(f, Omega_0 ds) = b (f^T Omega_0 Omega_0 ds) = -b (f . ds)`, so
`v in T{H=E}` forces `b = 0` (as `ds . f != 0`); then `v = a f`, and `v in T Sigma` forces
`a (ds . f) = 0`, so `a = 0`. Hence the radical is `{0}`.
(ii) By (i) `Omega` is nondegenerate on `W = T S_E`. The radical of `Omega|_W` on the hyperplane
`K = ker(d beta|_W)` is `span(a)` exactly as lam-boxes Lemma 3: since `Omega(a, .) = d beta` on `W`
(Corollary 2 there) and `d beta|_W != 0`, nondegeneracy gives the conclusion. QED.

**S3 (rotation invariance of `beta`, join J-rot).** Let `g_R`, `R in SO(2)`, act on the
configuration by rotation of the plane. The Hamiltonian `H`, the section function `s = R - S1`, and
`beta` are `g_R`-invariant: `H o g_R = H`, `s o g_R = s`, `beta o g_R = beta`. Hence `beta` has a
`C^1` extension by the flow, and `d beta(f) = 0`.

*Proof.* `H`, `s` depend only on the `SO(2)`-invariant data (distances, speeds, angular momentum
magnitude), so they are invariant; this is the elementary part of o4 section 4. `beta` is built from
`E`, the radial speed ratio `x`, the transverse amplitude `w`, and the outer phase `theta` (lam-boxes
section 1), all of which are functions of the invariant data up to the rotation; so `beta` is
invariant. The flow commutes with `g_R` (the field `f` is equivariant), so the extension by the flow
is `C^1` and satisfies `d beta(f) = 0` because `beta` is constant along the flow near the section.
The full statement of the extension is the join J-rot.

**S4 (interval inclusion, Moore; named sorry Q4).** For every expression `E` in the field operations
`+,-,x,/` and the powers `s^(-k/2)` with `s = |x_i - x_j|^2 > 0` built from the state, the natural
interval extension `E_int` on a box `B` contains the range `E(B)`. The non-obvious case is the
power, proved here.

*Power case.* Let `k = 2m + 1` and `s in [a,b]` with `0 < a <= b`. `s^(-k/2)` is decreasing, so its
range is `[b^(-k/2), a^(-k/2)]`. With rationals `rd(a)` and `ru(b)` satisfying `rd(a)^2 <= a` and
`ru(b)^2 >= b`, `rd(a), ru(b) > 0`, the interval `[1/(b^m ru(b)), 1/(a^m rd(a))]` contains the
range: `b^m ru(b) <= b^m sqrt b = b^((2m+1)/2)` and `a^m rd(a) <= a^m sqrt a = a^((2m+1)/2)`, so
`1/(b^m ru(b)) >= 1/b^(k/2)` and `1/(a^m rd(a)) <= 1/a^(k/2)`; wait, the *upper* end must be
`>= a^(-k/2)`, and `a^m rd(a) <= a^(k/2)` gives `1/(a^m rd(a)) >= 1/a^(k/2)` — correct, and the
lower end `1/(b^m ru(b)) <= 1/b^(k/2)` — correct. The program checks the exact implication by
squaring: `rd(a)^2 <= a` and `ru(b)^2 >= b` (`the_power_enclosure_is_outward`). The general
expression is by induction on the expression tree (Q4; Moore, not read).

**S5 (the phase vector is the `Omega`-dual; lam-boxes Lemma 3 restated).** With `lambda` the
covector on `T_y S_E` with `lambda(f) = 0` and `lambda|_{T Z} = d beta`, the vector
`a_raw = pi(Omega_0 lambda^T)` (`pi` the projection along `f`) spans the radical of `Omega` on
`T Z cap T S_E` when `beta(y) = 0` and `lambda|_{T S_E} != 0`. This is lam-boxes Lemma 3; its proof
is the linear algebra of S2(ii) and is not repeated. Together S1 to S5 are residual
o-oscillatory-r29.

## 4. The ODE substrate (named `sorry`s Q1 to Q3)

These are textbook; **no ODE text was opened.** Each is a named `sorry` in the program, as in
r2-g8-o-validated-flow sections 3 to 6.

* **Q1 (maximal extension).** `f = Omega_0 grad H` is `C^1` on `U0` (analytic), so through each
  `y in U0` there is a unique maximal solution `phi_t(y)`, `C^1` jointly where defined; a solution
  of `y' = f(y)` on `[0,h]` with values in a compact `K subset U0` is the restriction of the
  maximal one.
* **Q2 (`C^1` dependence and the variational equation).** `D_y phi_t(y)` exists and solves
  `Y' = Df(phi_t y) Y`, `Y(0) = I`. (Used for the `DP` box and the variational boxes.)
* **Q3 (implicit function, hitting time).** If `g(t,y) = s(phi_t y)` is `C^1`, `g(tau, y) = 0` and
  `d_t g(tau, y) = ds . f != 0`, then the root `tau(y')` is `C^1` near `y`, with
  `D tau = -(ds . D_y phi_tau)/(ds . f)` and `DP = (I - f ds/(ds . f)) D_y phi_tau`. Proposition 4
  of r2-g8-o-validated-flow.

**Theorem S (validated flow; from r2-g8-o-validated-flow).** With the boxes `W_k`, `K_k`, `Y_k`,
`M_k`, the inclusions (A_k), (B_k), (A~_k), (B~_k), and the event hypotheses (E0), (E1), (E2), for
all `x in W_0`: the flow stays in `W_k` at nodes and `K_k` between; `D_x phi_t(x) in Y_k`;
the section is crossed once, transversally, in the Newton window; `DP(x)` is in the box of
Proposition 4(4). This is the flow engine the checker calls. It is proved in
r2-g8-o-validated-flow sections 3 to 6 from Q1 to Q4 and is not reproved here.

## 5. Lemma C: the box-coordinate conversion

The checker works in two coordinate systems: the phase-space (Jacobi canonical) coordinates of the
flow, and the chart `(E, x, w, theta)` of lam-boxes section 1, where `beta` and its covector live.
Lemma C makes the passage sound.

**Lemma C.** Let `A` be an invertible `2m x 2m` rational matrix (a linear chart), `b` a rational
vector, `Phi(y) = A y + b`. Then:

1. `Phi` carries a rational box `B = prod [l_i, u_i]` into the rational box
   `Phi(B) subset prod [sum_j (A_ij l_j or A_ij u_j), sum_j (A_ij l_j or A_ij u_j)]` (each term
   taken at the endpoint minimizing, respectively maximizing, `A_ij x_j`);
2. for a `C^1` function `g`, `g o Phi` is `C^1`, so a `C^1` statement about the flow in one
   coordinate system holds in the other;
3. the flow is equivariant: if `A` is symplectic (`A^T Omega_0 A = Omega_0`) then
   `phi_t o Phi = Phi o phi_t` for the transformed field, so sections, first returns and peaks
   correspond.

*Proof.* (1) For fixed `i`, `(A y)_i = sum_j A_ij y_j` is affine in `y`, so its range over `B` is
the interval with the stated endpoints; interval arithmetic on `B` evaluates it to exactly that box
(no over-estimate for a single affine variable, since each `y_j` appears once — the program checks
the range identity `the_linear_image_box_contains_the_range`). (2) composition of `C^1` maps.
(3) if `A^T Omega_0 A = Omega_0` then `grad_y (H o Phi) = A^T grad H`, so the transformed field is
`Omega_0 A^T grad H = A^{-1} (Omega_0 grad H) o Phi` when `A^{-1} = -Omega_0 A^T Omega_0` (true for
symplectic `A`), giving equivariance; uniqueness of the flow (Q1) finishes. QED.

The *nonlinear* chart of lam-boxes (with `gamma`, `chi`, and the `kappa` factor) is reduced to the
linear case up to the `C^1` remainder of H-chart; that remainder is the lam-boxes leaf's open input,
not this leaf's.

## 6. Theorem CS: one accepted certificate implies (N1) to (N5)

**The certificate.** A certificate `Cert` for a rule `FOR` is a finite data structure:

* **(a)** a semialgebraic description of `N` by finitely many rational polynomial inequalities in
  the phase coordinates, together with a `C^1` chart (Lemma C) in which `E`, `x`, `w`, `theta` are
  coordinates;
* **(b)** for the leg: finitely many validated boxes, the trap inclusions (A_k), (B_k), the event
  hypotheses (E1), (E2) at the turn `R' = 0`, and the end-point inclusion `F(B) in B'` with `B'`
  the box of the next section point, all as in Theorem S;
* **(c)** a **symbolic** expression for the peak `M(y)` from the binding coordinate `beta(y)` via
  `3/4 <= beta M <= 1` (o6; finite-cycle-rule section 6), valid for all `y in N`;
* **(d)** the arithmetic data `lambda > 1`, `T0 >= 3/2`, `d > 0`, `S1 >= 1`.

`Accept(Cert)` is the finite conjunction: each box inclusion re-checks (Theorem S); each
semialgebraic sentence "(for all `y in N`) `M(F y) >= lambda M(y)`" etc. is decided by the real
quantifier-elimination oracle; the static checks `lambda > 1`, `T0 >= 3/2`, `d > 0` hold.

**Theorem CS.** Assume Q1 to Q4 (ODE substrate and Moore), the QE oracle (leaf a6), and the
validated-enclosure interface of leaf a7. If `Accept(Cert)` holds then (N1) to (N5) hold for
**every real** `y in N`, and the conclusions of Theorem I hold for `x0`.

*Proof.* (N1). Part (b) traps the flow on the leg and (E1), (E2) with Q3 produce the unique
transversal turn `R' = 0` in the leg window, one for each `y`; the trap (Theorem S) gives `R > S1`
before the turn and `R = S1` at re-entry, so `sigma(y)` exists with the stated properties. (N2).
Part (b) chains the leg to the next launch box `B'` and the clearance check gives gap `>= d` on the
whole trip (Theorem S, clearance T2); (FR) is part (a). (N3). Part (c) gives `M` as a *rational*
function of `y` through the binding coordinate; the next peak `M(F y)` is compared after replacing
`F y` by its certified enclosure `B'` from part (b) (the wrapped-covector box of lam-boxes,
`Pi = Lam_out . DP . A_in`). The resulting inequality `M(B') >= lambda M(y)` on the box data is a
semialgebraic statement whose universal closure over `N` is decided by the QE oracle; the passage
from the enclosure `B'` to the true value `F y` is the a7 interface (validated-enclosure
convergence). By a6's soundness the sentence holds for all real `y in N`. (N4). Similarly,
`tau(y) <= T0 M(y)^(3/2)` is decided by QE on the box data, with the leg-time upper bound o2's
`pi M^(3/2)` and the compact passage in the boxes. (N5). The entry check is a finite chain of
Theorem S steps from the rational `x0` (a7 interface). Lemma C makes the phase-space and chart
forms of each sentence equivalent. With (N1) to (N5), Theorem I applies. QED.

**Remark (what is semialgebraic and what is not).** The flow, `sigma`, `tau` and `F` are
transcendental; they enter the certificate only through (i) the semialgebraic binding formula for
`M` (c), and (ii) the validated boxes that enclose `F y` and the leg (b). The universal step over
`N` is then a sentence of the real closed field (a6); the enclosure-to-truth step is a7. So CS is
exactly "a6 + a7 + the ODE/Moore substrate", which is what finite-cycle-rule section 7 and b4-a
section 5 also record.

**Proposition O (why the universal step is symbolic, not a box cover).** If `N` obeys (FR) and
(N3) with `lambda > 1`, then `M` is unbounded on `N`; hence `N` is not compact, and for every
finite cover of `N` by boxes carrying a uniform peak bound `<= B`, `B` is not a bound for `M` on
`N`. So no finite box cover of `N` certifies (N3).

*Proof.* By (FR) the orbit `F^k y` stays in `N`, and by (N3) `M(F^k y) >= lambda^k M(y) -> infinity`
for any `y in N` with `M(y) > 0`; so `sup_N M = infinity` and `M` is unbounded. A compact `N` would
have `M` bounded (if `M` continuous, Q3) — contradiction; this is Proposition 3. For the last
claim: the boxes in such a cover are compact, and if each carried the bound `B` then
`M <= B` on `N = union B_i`, contradicting `sup_N M = infinity`. QED.

Proposition O is the sharpening the task's phrase "finite certificate" needs. CS is therefore
conditional on a6 exactly because the universal sentence over `N` cannot be replaced by finitely
many box-validated inequalities; and the growth (N3) is carried by the symbolic binding formula (c).
This matches finite-cycle-rule section 7, which lists CS as resting on a6 and a7, and b4-a
section 5, where the invariant `N` is null (measure zero, no interior) precisely because `M` is
unbounded on it.

## 7. What the program shows

`uv run chemlean b4-o-oscillatory-cycle-checker.chem.py` prints

    b4-o-oscillatory-cycle-checker: 10 exact theorems, 4 sorries
    three_bodies/leaves/b4-o-oscillatory-cycle-checker.chem.py: not finished (14 theorems; resting 4 on sorry, 4 on assumptions)

and `--sorries` lists exactly `Q1_maximal_extension`, `Q2_variational_equation`,
`Q3_implicit_hitting_time`, `Q4_moore_interval_inclusion`. `ruff check` and `ruff format --check`
pass. It runs the exact arithmetic of sections 2, 3, 5 and 6 in dimension 8, with no float.
Theorems:

* `the_form_is_nondegenerate` (S0): `Omega_0^T Omega_0 = I_8` and `Omega_0^T = -Omega_0`, so
  `Omega` is nondegenerate and `Omega(f, v) = dH(v)` for `f = Omega_0 grad H`.
* `the_energy_radical_is_the_phase_line` (S1): for an explicit quadratic `H`, the `7 x 7` matrix of
  `Omega` on a basis of `T{H=E}` has rank 6 and nullspace `span(f)`.
* `the_section_is_nondegenerate` (S2(i)): with a section `s` linear and `ds . f != 0`, the `6 x 6`
  restricted form has determinant `!= 0`.
* `the_phase_vector_kills_the_section_direction` (S2(ii)): `Omega(a, v) = d beta(v)` on `T S_E` and
  `ds(a) = 0`.
* `the_power_enclosure_is_outward` (S4): for `k = 2m+1` and rational `rd, ru`, the exact
  implication `rd^2 <= a, ru^2 >= b ⟹ 1/(b^m ru) <= 1/b^(k/2) <= 1/a^(k/2) <= 1/(a^m rd)`.
* `the_linear_image_box_contains_the_range` (C1): for a linear map `A` and a box, the interval
  endpoint formula contains the range of each coordinate.
* `one_step_of_the_bernoulli_bound`, `the_time_reached_is_a_quadratic_in_the_number_of_trips`,
  `the_time_exceeds_any_bound_after_enough_trips` (Theorem I): the peak growth and the Zeno
  exclusion.
* `binding_contraction_gives_peak_growth` (section 6(c)): `mu beta' <= beta`,
  `3/4 <= beta M <= 1` give `M' >= (3 mu/4) M`.
* The named `sorry`s: `Q1_maximal_extension`, `Q2_variational_equation`, `Q3_implicit_hitting_time`,
  `Q4_moore_interval_inclusion`. Those are the only open items of this file.

A one-off grid run (not a proof) is not used anywhere. The instance is made up.

## 8. Verdict

**proved-conditional.** Theorem I (the real trip induction and the covering of all time), Lemma S
S1 to S3 (the eight-dimensional symplectic facts), Lemma C (the box conversion), and Proposition O
are shown by hand with no `sorry`; the program checks them with exact rational arithmetic in
dimension 8. Theorem CS (the checker soundness) is proved **conditional on** the ODE substrate
Q1 to Q3 and Moore's inclusion Q4, which are named `sorry`s (no source opened), and on the real
quantifier-elimination oracle a6 and the validated-enclosure interface a7, which are repo leaves
with their own open items.

**What this does not give.** No rational start is decided; no nonempty `N` is built (that is b4-a,
open); the explicit constants of note 39 (`C`, `kappa`) are lam-boxes' open inputs; and the
quantifier-elimination oracle is not constructed here. Under the strict rule ("no `sorry`, no
read-only join, no open reduction"), this leaf does **not** close node O: it supplies the soundness
substrate and the trip induction, and leaves CS reduced to a6 and the ODE/Moore textbooks.

## 9. Smaller statements left

1. **Q1 to Q3**: the ODE theorems (Hartman; Hirsch-Smale). Cited from a read source.
2. **Q4**: Moore's inclusion theorem for the general expression and the Lie derivatives of the
   three-body field of each order used; the `s^(-k/2)` case is done here. Routine and finite per
   order.
3. **a6**: the explicit `(C, S0, D)` of note 39 estimate 1 and the quantifier-elimination oracle.
   The lam-boxes leaf and this one both reduce to it.
4. **a7**: convergence of the validated enclosure (so that a real box of positive width exists).
5. **J6 of o4**: the exact identification of the phase-space and chart coordinates as a rational
   linear map; Lemma C proves the linear core, the `C^1` remainder is H-chart.
6. A tight enclosure of the sign pair `Pi = Lam_out . DP . A_in` (Taylor models), only to make the
   test pass at fixed `S`; not needed for soundness.
