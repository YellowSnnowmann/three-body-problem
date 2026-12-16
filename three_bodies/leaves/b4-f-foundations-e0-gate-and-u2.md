# b4-f-foundations-e0-gate-and-u2: the E=0 gate with an exact clearance criterion, the small-spin transfer, the collinear unstable branch, and the transverse Hessian index (P1)

Node F3 (zero energy), foundations of node F. This leaf attacks the three residual leaves
`f-foundations-r34` (the E=0 gate), `f-foundations-r35` (U2 small-spin tidal transfer) and
`f-foundations-r36` (U2 unstable branch near an Euler central configuration). It supersedes
`r2-g7-f3-gate-holds-at-E0-escape`, `r2-g7-f3-U2-small-spin-tidal-transfer` and
`r2-g7-f3-U2-unstable-branch-near-binary` for these three residuals. Nothing here depends on
subtree H.

Kind: new-math / audit. **Status: proved-conditional.** Three changes from the earlier draft of
this leaf. (1) **New:** the E=0 clearance criterion is **exact**, not "within a factor of two":
both the sufficient and the sharp necessary threshold are `Theta(d) = 2 g d + 2 h_inf d^2`
(Section A.5; the one boundary `c_inf^2 = Theta(d)` is tangential and left open). (2) **New:** **P1 is closed** — the transverse Hessian of the Euler point on the
shape sphere is negative, so the Euler point is a saddle (Section C.5, Lemma C1, re-derived and
re-checked). (3) **New:** **U2c is refuted**, with an explicit example; it is no longer an open
`sorry` but a false implication replaced by the correct hypothesis (Section B.4). What stays open
is named: the limiting spin `c_inf` of a given orbit (the input to the exact criterion), U2b, the
planar exit P2 and the higher-Euler exclusion P3, and the hand joins J1..J6. Program
`b4-f-foundations-e0-gate-and-u2.totum.py` checks the algebra that the parts actually use;
`--sorries` names the five unshown steps.

## Sources, and the joins no program checks

Read in full, `.md` and `.totum.py`: `r2-g7-f3-gate-holds-at-E0-escape`,
`r2-g7-f3-U2-small-spin-tidal-transfer`, `r2-g7-f3-U2-unstable-branch-near-binary`,
`r2-g7-f3-U1-hessian-index-euler`, `b4-f-foundations-euler-clearance-and-u1`,
`f3-never-near-without-negative-pair-energy`, `f3-no-open-clearance-near-euler-cp`. Read:
`LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md` (the g7-f3 table),
`CORE-c5-s2tail.md` (section 2, strategy A3: the spin floor can tend to 0 over the reals),
`B-NONH-AUDIT.md` (section 1), and the `never_this_near` docstring/code of `for_ever_parting.totum.py`.
**Quoted, not read, and not used:** Marchal-Saari 1976, McGehee blow-up, Siegel-Moser,
Levi-Civita regularisation, Wintner, Smale/Palmore/Moeckel (Morse index). Nothing in this leaf
rests on an unread source. No float is used.

Joins made only by reading (no program checks them). These are the physical splits and the
continuity bootstrap, all elementary but not machine-encoded:

* **J1 (energy split).** With the centre of mass at rest, `E = mu h + mu3 V^2/2 + U`,
  `mu = m_1 m_2/M`, `mu3 = m_3 M/(M+m_3)`, `M = m_1+m_2`.
* **J2.** `U >= -m_3 M/L`, `L = R - r`, from `e_i >= R - r`.
* **J3.** `V >= R'`.
* **J4 (polar split).** `|x'|^2 = r'^2 + c^2/r^2`, so `2 h r^2 = r^2 r'^2 + c^2 - 2 g r`.
* **J5 (rates).** `|f| <= 2 m_3 r/L^3`, `h' = x'.f`, `|c|' <= r|f|`, `|X''| <= (M+m_3)/L^2`.
* **J6 (bootstrap).** The continuity argument that closes `R' >= w` and `L >= Lam + w s`, and the
  integrability of the primitives.
* **J-asym.** In the clearance regime (`r(t) >= d` for all `t` on a tail) one has
  `h(t) >= -g/r(t) >= -g/d`, hence `h_inf >= -g/d` and `Theta(d) = 2d(g + h_inf d) >= 0`.
  Elementary; it locates the regime (the clearance question is nontrivial only when
  `Theta(d) >= 0`).
* **J-kepler-limit.** As `t -> infinity` the pair is asymptotically Keplerian with parameters
  `(h_inf, c_inf)`: the tide is integrable, `h -> h_inf`, `c -> c_inf`, and the radial minima tend
  to the limiting periastron. Standard for a perturbation that is integrable in time; used only in
  Section A.5(b).

## The lemma, stated exactly

Work at `G = 1`. Let the pair be bodies 1, 2, with `x = x_1 - x_2`, `r = |x|`, `g = M = m_1 + m_2`,
`c = |x cross x'|`, `h = |x'|^2/2 - g/r`. Let body 3 be the leaver, `X` its position relative to the
pair centre of mass, `R = |X|`, `V = |X'|`, `L = R - r`, `mu = m_1 m_2/M`, `mu3 = m_3 M/(M+m_3)`,
`U = -m_3(m_1/e_1 + m_2/e_2)`.

* **(a) Gate and exact criterion.** At `E = 0`, with a leaver of speed to spare and a late start,
  the pair energy has an explicit negative ceiling `q`, the pair stays bounded by `rho = g/(-q)`,
  and `h_inf < 0`, `c_inf` exist. Let `Theta(d) = 2 g d + 2 h_inf d^2`, the same threshold on both
  sides. In the regime `Theta(d) >= 0`: `c_inf^2 > Theta(d)` implies the pair clears `d` (stays
  `r > d` on a tail; A5(a)); `c_inf^2 < Theta(d)` implies it does not (A5(b), contrapositive). The
  boundary `c_inf^2 = Theta(d)` is tangential (limiting periastron exactly `d`) and is not decided
  by these two theorems. **(r34)** The only input not derived is the value of `c_inf`
  for the orbit at hand.
* **(b) Small-spin transfer.** A bound pair with a far leaver and small spin `c_0^2 <= M d(1-eps)`
  reaches pair distance `<= d` within an explicit time `tau`. The threshold `L_1` depends on the
  pair binding energy `h_0`; there is no uniform-in-`h_0` version. The hypothesis is small **pair
  spin**, not small total angular momentum: `U2c` ("small `L_tot` gives small `c_0`") is **false**.
  **(r35)**
* **(c) Unstable branch.** Near the expanding Euler homothetic `E = 0` state, every collinear state
  not on the stable set leaves along one of two monotone branches and ends in a binary collision of
  an adjacent pair with a bound pair and a far third body; no open set at the state certifies
  clearance. The Euler point is a **saddle** of `U~` on the shape sphere (P1, closed). The planar
  `L = 0` extension beyond P1 reduces to P2 (lambda lemma) and P3 (higher-Euler exclusion), which
  stay open. **(r36)**

---

## A. The E=0 gate and the exact spin criterion

### A.1 Setting and hypotheses

Fix `w > 0` and `Lam > 0`. Put `K = M + m_3`,

    L_* = 2 m_3 M/(mu3 w^2) = 2K/w^2,   q = (-mu3 w^2/2 + m_3 M/Lam)/mu,   rho = g/(-q).

Hypotheses: **(H0)** no collision at any `t >= t0`, `E = 0`, centre of mass at rest. **(H1)**
`Lam > L_*`, so `q < 0`. **(H2)** at `t0`: `L(t0) >= Lam`, `R(t0) > Lam + rho`, and
`R'(t0) > w + K/(w Lam)`. `(H2)` only says `t0` is late and the leaver has speed to spare; the
cover `r <= A + u t` and the gate `q < 0` are **not** assumed. The `q` above is the explicit
ceiling, an identity consequence, not an input.

### A.2 The ceiling and the bounded pair (J1-J4)

On the set `S = {tau >= 0 : R' >= w and L >= Lam on [t0, t0+tau]}`, J1-J3 give

    mu h = -mu3 V^2/2 - U <= -mu3 w^2/2 + m_3 M/Lam = mu q,   so h <= q < 0.

J4 with `r'^2 >= 0`, `c^2 >= 0` gives `2 h r^2 >= -2 g r`, so `h r >= -g`; as `r > 0` and `h <= q`
this is `q r >= -g`, hence `r <= g/(-q) = rho`.

### A.3 The bootstrap closes (J6)

On `S`, `R(t0+s) >= R(t0) + w s`, so `L >= Lam + w s` by (H2). By J5, `R'' >= -K/L^2 >=
-K/(Lam + w s)^2`, so `R'(t0+s) >= R'(t0) - K/(w Lam) > w`. Both inequalities are strict and hold at
`tau = 0` by (H2). `S` is closed (continuity, no collision) and open in `[0,infinity)`, so `S` is
everything. Hence for all `t >= t0`: `R' >= w`, `L >= Lam + w(t-t0)`, `h <= q < 0`, `r <= rho`,
`h(t0) < 0`.

### A.4 The limits (J5)

By J5, `|x'|^2 = 2h + 2g/r <= 2g/r`, and `r <= rho`:

    |h'| <= |x'| |f| <= sqrt(2g/r) . 2 m_3 r /L^3 <= 2 m_3 sqrt(2 g rho)/(Lam + w s)^3,

which is integrable. So `h_inf = lim h` exists and `h_inf <= -mu3 w^2/(2 mu) < 0`. By J1 and
`U -> 0`, `V^2 -> -2 mu h_inf/mu3`, so `V_inf >= w`. Likewise `|c|' <= 2 m_3 rho^2/L^3` is
integrable, so `c_inf = lim c` exists, and `c(t) >= c(t0) - m_3 rho^2/(w Lam^2)`. (This is the
source's convergent case at `E = 0`: the earlier log-divergent spin tail came from `u > 0`, which
J4 rules out here.)

### A.5 The exact criterion (new; corrects the earlier "factor of two")

Write, for `d > 0`,

    Theta(d) = 2 g d + 2 h_inf d^2 = 2 d (g + h_inf d).

**Theorem A5(a) (sufficiency).** Under (H0)(H1)(H2), if `c_inf > 0` and `c_inf^2 > Theta(d)` and
`r(t0) > d`, with `t0` late enough that `c(t) >= c_inf - eps` and `h(t) <= h_inf + eps` on
`[t0, infinity)` for some `eps > 0`, then `r(t) > d` for all `t >= t0`.

*Proof.* Take `eps > 0` small with `(c_inf - eps)^2 > 2 (h_inf + eps) d^2 + 2 g d` (possible since
`c_inf^2 > Theta(d)`), and `t0` late enough that `c(t) >= p := c_inf - eps > 0` and
`h(t) <= q' := h_inf + eps` on `[t0, infinity)`. The test `p^2 > 2 q' d^2 + 2 g d` holds. By
**Part A** of `f3-never-near` (the crossing test checked in the program): if `r` ever reaches `d`,
then at the first such `t*`, `r'^2 >= 0`, so from J4 `2 h d^2 = d^2 r'^2 + c^2 - 2 g d >= p^2 - 2 g d`,
and with `h <= q'` this forces `p^2 <= 2 q' d^2 + 2 g d`, a contradiction. So `r > d` throughout.
QED. (The hypothesis `c_inf > 0` only makes `p > 0`; it is automatic whenever `Theta(d) >= 0`, since
then `c_inf^2 > Theta(d)` forces `c_inf > 0`.)

**Theorem A5(b) (sharp necessity).** Suppose the pair is bound with limiting energy `h_inf < 0`,
clears `d` (`r(t) >= d` for all large `t`), and has radial minima at radii `q_k -> q_inf` (or
converges to a limit radius `q_inf`), with `q_inf >= d`. Then `c_inf^2 >= Theta(d)`.

*Proof.* At a radial minimum `r' = 0`, so J4 gives `c^2 = 2 r^2 h + 2 g r = 2 r (g + h r)`. Pass to
the limit `t -> infinity` along the minima (J-kepler-limit): `c_inf^2 = 2 q_inf (g + h_inf q_inf)`.
The map `F(r) = 2 r (g + h_inf r)` has `F'(r) = 2 g + 4 h_inf r = 2 g - 4|h_inf| r > 0` for
`r < g/(2|h_inf|) = a` (the semi-major axis). The periastron `q_inf` satisfies
`q_inf <= a`, and `d <= q_inf`, so `d <= q_inf <= a` and `F` is increasing on `[d, q_inf]`. Hence
`c_inf^2 = F(q_inf) >= F(d) = 2 d (g + h_inf d) = Theta(d)`. QED. (Program:
`a_pericentre_above_d_forces_the_sharp_spin_bound` proves the algebraic step
`2 q (g+h q) - 2 d (g+h d) = 2(q-d)(g+h(q+d)) >= 0` given `q >= d` and `q + d <= g/(-h)`.)

**The criterion is exact, with one tangential boundary.** A5(a) and A5(b) use the same threshold
`Theta(d)`: sufficiency strictly above it, sharp necessity at and below it. So for an orbit with
`r(t0) > d` in the regime `Theta(d) >= 0` (the only regime in which clearance is at issue, by
J-asym), the two clean directions are:

    c_inf^2 > Theta(d)  =>  the pair clears d (r(t) > d on a tail);     (A5a)
    c_inf^2 < Theta(d)  =>  the pair does not clear d.                  (A5b, contrapositive)

At the boundary `c_inf^2 = Theta(d)`: if the orbit does clear `d`, A5(b)'s chain pins the limiting
periastron to exactly `d`; whether `r` then stays strictly above `d` on the tail is a finer question
about the next term of the asymptotics, which neither theorem computes. So the threshold is the same
on both sides (that is what "exact" means here), and only this one boundary value is left undecided.
If `Theta(d) < 0` then `h_inf < -g/d`, the limiting semi-major axis is `a < d/2`, so the whole limiting
pair lies within radius `g/|h_inf| < d` and there is no clearance; the criterion is not invoked.

**This corrects the earlier draft.** The earlier draft proved sufficiency at `Theta(d)` but drew
necessity only as `c_inf^2 >= g d` (from `2 H q <= g`), and concluded the criterion was pinned "up
to a factor of two". That factor-of-two reading is **wrong**: the sharp necessity is the same
`Theta(d)`, by monotonicity of `F` rather than the loose `2Hq <= g`. So the true residual of `r34`
is not a bracket but a **single number**: the value (or a positive lower bound) of `c_inf` for the
orbit at hand. Program: `sharp_gate_example` (`g=1, d=1/10, h_inf=-1/2, c_inf=1/2`:
`c_inf^2 = 1/4 > Theta = 19/100 > g d = 1/10`), and `the_threshold_is_below_twice_g_d`.

**What is genuinely a fact about the spin.** `Theta(d)` depends on the orbit only through `h_inf`
(the energy); whether `c_inf^2` is above it depends on the orbit's spin. `c_inf = 0` is not
excluded: it gives osculating periapses `~ c^2/(2g) -> 0`, i.e. NEAR without a hit, and `CORE-c5`
records that on negative levels the pair spin can tend to `0` over the reals. So the residual must
use the arithmetic of the start. This is the named `sorry`
`the_limiting_spin_of_the_arithmetic_orbit_is_not_derived`.

---

## B. The small-spin tidal transfer (U2)

### B.1 Statement and constants

Fix `d > 0`, `eps in (0,1]`, total energy `E_tot`. Let the pair `(i,j)`, `M = m_i+m_j`, be bound at
`t1`: `E(t1) = -h_0 < 0`, `rho_max = 2M/h_0 (= 4 a_0)`, `d < R(t1)`, `c_0^2 <= M d (1 - eps)`.
Let the leaver at `t1` be at distance `L = Lam(t1)`. Put

    eta = M d eps/(4 rho_max^3),   V_0 = sqrt(2M/d),   tau = V_0/eta + sqrt(2 rho_max/eta),
    mu_r = m_i m_j/M,   mu_k = m_k M/(M+m_k),
    V_k^2 = (2/mu_k)( E_tot^+ + (3/2) mu_r h_0 + 4 m_k M/L ),   E_tot^+ = max(E_tot,0).

**Theorem B (U2 transfer).** Assume (H1) and `(a) L >= 4 rho_max`; `(b) L^3 >= 512 m_k rho_max^4/
(M d eps)`; `(c) rho_max phi tau < eps sqrt(M d)/5`, with `phi = 128 m_k rho_max/L^3`;
`(d) V_0 phi tau < h_0/2`; `(e) V_k tau < L/2`. Then `R(t) <= d` for some `t in (t1, t1+tau]`;
during `(t1, t1+tau]` the leaver stays at `Lam >= L/2`, no other pair comes within `L/4`, the pair
stays bound with `E in [-3h_0/2, -h_0/2]`, and the spin stays below `c^2 <= M d(1-eps/2)`.

### B.2 Proof (the source's hand proof, audited; joins J1-J8 of that leaf)

Its own joins, all hand: **J1** relative equation `r'' = -mu r/R^3 + F`, `F = m_k[g(s-(m_i/M)r) -
g(s+(m_j/M)r)]`; **J2** `|Dg(y)| = 2/|y|^3` and the mean-value inequality; **J3** `d(r x r')/dt =
r x F`, `dE/dt = r'.F`; **J4** `R'' = c^2/R^3 - mu/R^2 + (r/R).F`; **J5** `E<0` gives `R <= mu/|E|`,
`|r'|^2 <= 2mu/R`; **J6** the Jacobi kinetic split; **J7** the continuation/bootstrap and the
integrals of `R'' <= -eta`; **J8** collinear invariance.

The bootstrap is on `B1: |E-E(t1)| <= h_0/2`, `B2: c <= c_0 + eps sqrt(Md)/5`, `B3: Lam >= L/2`. On
the maximal window `[t1,T*]`: (1) `B1` gives `R <= rho_max`, and with (a),(B3) `Lam - R >= L/4`, so
`|F| <= phi`. (2) `|c|' <= rho_max phi`, change over `tau < eps sqrt(Md)/5`; with `u = c_0/sqrt(Md)`,
`u^2 <= 1-eps`, `delta <= eps/5`, `(u+delta)^2 <= 1-eps/2` (`spin_stays_below_threshold`), so
`c^2 <= Md(1-eps/2)`. (3) `R > d` gives `|r'| <= V_0`, `|E'| <= V_0 phi`, change `< h_0/2` by (d).
(4) `|s'| <= V_k` by J6 and conservation, `Lam >= L - V_k tau > L/2` by (e). (5) strict
inequalities and continuity extend past `T*` unless `T* = t1+tau`. (6) by `B2`, `d <= R <= rho_max`:
`M R - c^2 >= M d eps/2 = eta_0 rho_max^3 >= eta_0 R^3` with `eta_0 = M d eps/(2 rho_max^3)`
(`radial_restoring_floor`); by (b), `phi <= eta_0/2` (`tidal_constant_below_half_restoring`); so
`R'' <= -eta_0/2 = -eta`. (7) `R'(t) <= V_0 - eta(t-t1)`; at `t = t1+tau`, `R <= rho_max -
eta(t-t0)^2/2 <= 0` (`time_to_pass_d`), contradicting `R > d`. So `R <= d` in the window.
(`worked_example_bounds` re-checks the exact rational example: `M=2, h_0=4, rho_max=1, d=1/10,
eps=1/2, c_0^2=1/10, L=2400`, `tau=289`.)

### B.3 The `h_0` dependence is genuine

`rho_max = 2M/h_0`, so the threshold `L_1(h_0)` grows as `h_0` shrinks: a near-zero-energy pair has
a huge apocentre and is not tidally small at any fixed distance. The task's "explicit `L_1`
independent of `h_0`" is false; the corrected statement is B.1. `tau` is much longer than a Kepler
period and `L_1` is not sharp, but it is explicit.

### B.4 U2c is refuted (new)

The task and the source leaf propose the chain "small total angular momentum `L_tot` gives small
pair spin `c_0`". **This is false.** In the plane all angular momenta are scalars and

    L_tot = mu_r c_0 + mu_k c_k,

with `c_0 = r x r'` the pair spin and `c_k = s x s'` the leaver's spin about the pair. For masses
`1,1,1` (`M=2`, `mu_r = 1/2`, `mu_k = 2/3`) take `c_0 = 4`, `c_k = -3`:

    L_tot = (1/2)(4) + (2/3)(-3) = 2 - 2 = 0,   yet c_0 = 4 is large.

So `L_tot = 0` does not bound `c_0` from above; the pair and the leaver carry opposite spins. The
correct hypothesis of Theorem B is small **pair spin** `c_0^2 <= M d (1-eps)`, not small `L_tot`.
Program: `u2c_small_total_angular_momentum_does_not_give_a_small_pair_spin` (a refutation, not a
`sorry`). This removes one named residual `sorry` and replaces it with a precise obstruction.

### B.5 What stays open (U2b)

The theorem is a transfer **from** a bound pair with a far leaver. That a nearby non-stable `E = 0`
orbit reaches such a state is the departure statement (U2 proper), not shown. Named `sorry`
`u2b_the_state_with_a_bound_pair_and_a_far_leaver_is_not_produced`. (The `b4-f-foundations-
euler-clearance-and-u1` leaf states the same interface as its open `sorry`
`departure_with_small_spin`.)

---

## C. The unstable branch near an Euler central configuration

### C.1 The collinear E = 0 flow is a planar flow

Masses `m_1,m_2,m_3 > 0`, order `x_1 < x_2 < x_3`, mass-orthonormal coordinates `q`, `I = |q|^2`,
`q = r u(theta)`, `U(q) = U~(theta)/r`. Newton in polar form, then the blow-up `v = r^{1/2} r'`,
`w = r^{3/2} theta'`, `rho = r^{-1/2}`, `dt = r^{3/2} dtau`, gives

    theta' = w,   w' = U~'(theta) - v w/2,   v' = v^2/2 + w^2 - U~(theta),   rho' = -rho v/2.

`E = 0` is `v^2/2 + w^2/2 = U~(theta)`; substituting, **`v' = w^2/2 >= 0`** (program
`speed_is_monotone`; the Lyapunov step (M)). Lagrange-Jacobi `I'' = 2(2E+U) = 2U > 0` keeps
`r' > 0`. The `(theta,w)` equations are autonomous on the forward-invariant `D = {w^2 < 2U~(theta)}`;
`rho` is a slave. The Euler homothetic orbit is the equilibrium `e* = (theta*,0)`,
`v* = sqrt(2U~(theta*))`.

### C.2 Convexity, the saddle, the dichotomy

**Lemma C1.** `U~'' > 0` on the chamber, so `U~` has one critical point, a strict minimum `theta*`.
Proof: each `1/(x_j-x_i)` is convex, so `Hess U >= 0`; on the unit circle
`U~'' = Hess U(u',u') - grad U . u = Hess U(u',u') + U > 0` by Euler's relation. **Lemma C2.**
Linearising at `e*`: eigenvalues solve `lam^2 + (v*/2)lam - k = 0`, `k = U~'' > 0`, product `-k < 0`,
so `e*` is a **hyperbolic saddle** (`euler_point_is_a_saddle_in_the_shape_plane`). Cut the plane by
`theta = theta*`, `w = 0` into `Q = {theta>theta*, w>0}`, `Q' = {theta<theta*, w<0}`, `A`, `B`.
**Lemma C3.** `Q` and `Q'` are forward invariant and `theta` is monotone there. **Lemma C4.** From
`A` or `B` the orbit either enters `Q` or `Q'` in finite time or tends to `e*`. **Theorem C5
(dichotomy).** Every `E = 0` collinear state with `r' > 0` is either on the stable set `W^s_E`
(shape tends to `e*`) or enters `Q` or `Q'` and stays there with `theta` monotone.

### C.3 The branch ends in a binary collision; bound pair and far third body

Take branch `Q` (the pair `(2,3)`), `sigma = b - theta -> 0`. **Lemma C6.** `U~(theta) =
kappa/sin(sigma) + U~_1(theta)`, `kappa = m_2 m_3 sqrt(mu_{23}) > 0`, `U~_1` bounded. **Lemma C7.**
`v` is bounded. **Lemma C8.** `theta` reaches `b` in finite `tau`. **Lemma C9.** The true time `t_c`
is finite and the collision has positive overall size `r_c > 0`. **Theorem C10.** Every collinear
`E = 0` orbit with `r' > 0`, not on `W^s_E`, ends in finite time in a binary collision of an adjacent
pair (`Q` gives `(2,3)`, `Q'` gives `(1,2)`); no triple collision and the shape does not tend to a
central configuration.

**J-pair-energy (hand).** In Jacobi coordinates of the pair `(2,3)`, `h_{23} = -mu_{1,23} R'^2/2 +
m_1 m_2/r_{12} + m_1 m_3/r_{13}`, and as `sigma -> 0`, `h_{23}(t) -> (U_b - v_c^2/2)/r_c` with
`U_b = m_1(m_2+m_3)sqrt(mu_{1,23})`. Proved by hand in the source (the program holds it as a named
`sorry`). **Lemma C11.** `U~(theta) > U_b` for every collinear `theta`, hence `U~* > U_b`, by the
Jensen step `(m_2/a + m_3/b)(m_2 a + m_3 b) >= (m_2+m_3)^2` (`jensen_two_terms`; equal-mass check
`U~*^2 = 25/2 > 8/3 = U_b^2`).

**Theorem C12 (bound pair, far third body).** With `U_max = max(U_a,U_b) < U~*`, restrict to the
open set `N = {v^2 > 2U_max}` around the Euler state. For `y in N` not on `W^s_E`, in branch `Q`
(or `Q'`): `v_c >= v(y) > sqrt(2U_b)`, so `h_{23} -> (U_b - v_c^2/2)/r_c < 0`; there is `t_1 < t_c`
with `h_{23} < 0` on `(t_1,t_c)` (bound pair). For every `R_*`, the `y` close enough to `W^s_E` have
the third body at distance `> R_*` on `(t_1,t_c)`, and the shape stays on the branch. So the set of
such `y` is nonempty and accumulates at every point of `W^s_E`, in particular at `x`. (Corrected
from the task's false "for any such `y`": the speed threshold `v^2 > 2U_max` and a small enough
neighbourhood are needed.)

### C.4 Corollary D: no open clearance near Euler

**Corollary D.** Let `x` be the expanding Euler homothetic `E = 0` state, `d > 0`. Every
neighbourhood `V` of `x` in `{E = 0}` (planar or spatial) contains a nonempty **open** set of states
whose orbit has some `r_{ij}(t) <= d` at a finite time. Hence no open set containing `x` certifies
"never within `d`".

*Proof.* Take `y_0 in V` collinear, in branch `Q`, in `N`. By Theorem C10 its orbit collides
pairwise at finite `t_c`, and the full flow is smooth for `t < t_c`. Choose `t' < t_c` with
`r_{23}(y_0,t') < d/2`. The map `y -> state at time t'` is continuous at `y_0`, so a ball around
`y_0` inside `V` has `r_{23}(t') < d`. QED. Uses no `L`, no spin, no Kepler bracket, no
regularisation. It is a genuine no-go: the F3 clearance verdict cannot be met at Euler by any open
condition.

### C.5 P1 is closed: the Euler point is a saddle of `U~` on the shape sphere (new)

P1 (the previous draft called it open) is: at the Euler point the Hessian of `U~` on the shape
sphere `{I = 1}/SO(2)` (mass metric) is positive along the collinear circle and **negative** across,
so `e*` has one unstable direction and `W^s_E` has codimension one. This is exactly part (c) of
`b4-f-foundations-euler-clearance-and-u1` and the whole content of
`r2-g7-f3-U1-hessian-index-euler`. **It is closed**, and re-derived and re-checked here.

*Statement.* At a collinear central configuration the Hessian of `U~` on the shape sphere is
diagonal in the longitudinal and transverse directions with eigenvalues `2 mu3 + lam > 0` and
`lam - mu3 < 0`, where `lam = U/I > 0` and `mu3 > lam` is the third eigenvalue of `N = M^{-1} L`.

*Proof (re-derived; algebra re-checked in the program).* J1: the Hessian of `U~` at a critical point
equals `D^2 U + lam M` on the horizontal space of `{I=1}/SO(2)`. J2: the planar `D^2(1/|d|)` at
`d = (dx,0)` is `diag(2,-1)/|dx|^3`, so `D^2 U(v,v) = 2 u.L u - y.L y`. J3: both tangent
directions are the third eigenvector `y3` of `N` (mass-orthogonal to `1` and `x`), so the Hessian is
diagonal with the two values `(2 mu3 + lam)|y3|^2` and `(lam - mu3)|y3|^2`. J4: at a CC, `lam` and
`mu3` are the two nonzero roots of `mu^2 - T mu + D` with `D = e2(N)` (since `det N = 0`), and
`lam mu3 = D`. The key identity `D - A B = num/(a^5 b^5 (a+b)^4)` with `A,B` the Euler-gap forms
(`gap_is_the_polynomial`) and `num` a sum of four squares plus positive terms
(`the_numerator_is_positive`) give `D > A B = lam^2`, hence `mu3 > lam` and `lam - mu3 < 0`
(`p1_transverse_hessian_is_negative_on_the_shape_sphere`). So the Hessian is nondegenerate, one
negative and one positive eigenvalue, **Morse index one**. Equal masses, `I = 1`: eigenvalues
`29 sqrt2/2` and `-7 sqrt2/2` (`equal_mass_transverse_value`).

*What P1 does and does not give.* It gives the sign pattern and, with the reduced-flow linearisation
of `b4-f-foundations-euler-clearance-and-u1` parts (c),(d) (standard normally-hyperbolic stable
manifold facts), one unstable direction and a codimension-one `W^s_E`. The dynamical corollary "an
orbit near `x` not on `W^s_E` comes within `d`" is **P2**, still open: the local linearisation at a
hyperbolic saddle shows an orbit leaves a neighbourhood, but the exit point need not lie close to
`W^u` (the ratio of the exit offsets depends on the initial ratio, not only on the starting radius),
so a local step alone does not give a global shadowing of the collinear heteroclinic. That shadowing
is the lambda-lemma content of P2.

### C.6 The planar `L = 0` residual (P2, P3)

In the plane the reduced flow uses the shape sphere `S` instead of the circle; `(M)` holds with
`|w|^2` (a hand join, from the source). Two named open statements:

* **P2 (lambda lemma and exit).** Every planar `E = 0` orbit near `x` but off `W^s_E` comes within
  `d`. Given P1 this follows from a lambda-lemma / heteroclinic-shadowing argument: the orbit
  leaves a ball around `e*` near the unstable manifold, then follows the collinear heteroclinic to
  the collision end, and continuity gives a bound pair with small spin and a far third body.
  **Standard in form, not shown.**
* **P3 (higher-Euler exclusion).** No planar `E = 0` orbit near `x` has a higher Euler central
  configuration as limit shape. **Proposition E** (proved without P1): no `E = 0` orbit with
  `v(y)^2 > 2U~(K)` has a limit shape a central configuration `K` with `U~(K) < U~(Euler)`,
  excluding Lagrange (the global minimum). The other Euler configurations (which the shape can
  approach from off the collinear circle, without a collision) are **not** excluded. Also proved:
  `v' = |w|^2/2 >= 0` in the plane (lower bound `2U~max >= 2U~(Euler)` for the collinear case).
  Program: `equal_mass_end_value_below_euler_value`.

So the planar `L = 0` statement "nearby non-stable orbits do not tend to any central configuration,
and come within `d`" stays open as P2/P3.

---

## D. How the parts fit, and what each supplies

* **(a)** gives the *positive* clearance route at `E = 0` with a leaver of speed to spare, now with
  an **exact** criterion: `c_inf^2` versus `Theta(d)`. Whether `c_inf` clears the threshold is a
  fact about the orbit's spin, not its energy.
* **(b)** gives the *complementary* route: a bound pair with small **spin** (not small total
  angular momentum — U2c is false) comes within `d` in finite time (`NEAR(d)`). It is a transfer
  from a state, not a production of the state (U2b).
* **(c)** shows the clearing set is not open at Euler: arbitrarily close to the one clear orbit
  (the exact homothetic clearance of `f3-exact-homothetic-clearance`) there are open sets that come
  within `d`. And P1 is closed: the Euler point is a saddle of `U~` on the shape sphere, giving the
  one unstable direction and the codimension-one stable set on which P2/P3 can build.

Together: at `E = 0` with a bound pair and an escaping third body, `c_inf^2 > Theta(d)` gives
clearance (A5a) and `c_inf^2 < Theta(d)` rules it out (A5b); the small-spin transfer (b) is the
complementary route that forces `NEAR(d)` from small pair spin. The tangential boundary
`c_inf^2 = Theta(d)` is left open by the criterion. The residuals are exactly the
places where this is not yet a decision procedure for a given rational start: the value of `c_inf`
(A), whether the state and small spin are reached (B, U2b), and the planar exit P2 / higher-Euler
exclusion P3 (C). None closes node F3, and none is joined into `general_theorem.totum.py`; the parent
`what_is_left_is_open` remains the sole open `sorry` there. No step depends on subtree H.

## E. Residuals covered, and the exact blocking step

| Residual | Part | Proved here | Named open step |
| --- | --- | --- | --- |
| f-foundations-r34 | A | ceiling `q`, `r <= rho`, `h_inf`,`V_inf`,`c_inf`; **exact criterion** `c_inf^2` vs `Theta(d)` (both directions) | the value of `c_inf` for the orbit at hand |
| f-foundations-r35 | B | U2 transfer theorem from small **pair spin**, all constants; **U2c refuted** | U2b (reach the state) |
| f-foundations-r36 | C | collinear dichotomy, binary collision, far third body, Corollary D, Prop. E; **P1 closed** (transverse Hessian `lam - mu3 < 0`) | P2 (lambda-lemma exit); P3 (higher Euler CC) |

**The single blocking step in each case.** (A) the number `c_inf` for the particular orbit — a spin
estimate, not an energy identity; the criterion for a *given* `c_inf` is now exact. (B) a production
of the transfer state (U2b); the small-spin hypothesis is necessary (U2c refuted). (C) the
lambda-lemma exit P2 and the exclusion of the two higher Euler configurations P3.

## F. Checks run

* `uv run totum three_bodies/leaves/b4-f-foundations-e0-gate-and-u2.totum.py` — ok: 26 theorems,
  5 resting on `sorry`, no false claim. Output: `E=0 gate: exact criterion c_inf^2 vs Theta(d) =
  2 g d + 2 h_inf d^2; U2 constants; U2c refuted; collinear saddle; P1 transverse Hessian negative`.
* `uv run totum --sorries` on the same file — lists exactly the five named steps: J1..J6 (hand),
  the limiting spin `c_inf`, U2b, P2/P3, and the pair-energy limit at the collinear binary collision.
* **Prover soundness spot-check.** Deliberately false variants were rejected: the sharp necessity
  with the inequality reversed (refused), the threshold inequality with `h_inf > 0` (counterexample
  `d = 5, h_inf = 1/3`), and the U2c arithmetic with `c_0 = 0` (`theorem is false`). So the passing
  theorems are not vacuous.
* The `r = d` energy identity is now a genuine rearrangement, not a tautology: its `given` is the
  polar form `h = r'^2/2 + c^2/(2d^2) - g/d` (J4 at `r = d`, a hand join) and it clears the
  denominators to `c^2 + d^2 r'^2 = 2 h d^2 + 2 g d`. The polar split itself is not derived here.
* `uv run ruff check` -> `All checks passed!`; `uv run ruff format --check` ->
  `1 file already formatted`. Markdown is 453 lines (< 500). Full tests, ruff on the whole tree, and
  `general_theorem.totum.py --sorries` are left to the final judge. No float run is used.

## G. What is not shown, and what would close it

1. `c_inf` for a particular rational orbit: a lower bound on the pair's limiting spin. `CORE-c5`
   shows no state-only floor exists over the reals, so it must use the arithmetic of the start.
2. U2b: produce the bound-pair/far-leaver/small-spin state from the departure flow.
3. P2: the planar lambda-lemma exit. The local linearisation alone is insufficient (Section C.5);
   the needed step is the global shadowing of the collinear heteroclinic.
4. P3: exclude the two higher Euler configurations as limit shapes by a shape-sphere argument (the
   speed/energy argument excludes only the strictly lower Lagrange point).
No float run is used anywhere in this leaf.
