# h4-k9-uc-exit-trapping-or-return: the exit state, the kick, the class, and the return

Leaf `h4-k9-uc-exit-trapping-or-return` (serves core k9-uc, kind reduction).
Program: [h4-k9-uc-exit-trapping-or-return.chem.py](h4-k9-uc-exit-trapping-or-return.chem.py)
(47 theorems; 9 named `sorry`, listed in sec 11).

**Status: proved-conditional** for the implication `H ⟹ refutation` of `(R-bound)` on `U_c-mid`,
and **reduced** for the complementary range. The condition `H` is the kick hypothesis of sec 3,
**open and possibly false as literally stated at fixed coupling**. `strict_closed = false`: 9 named
`sorry`, the read joins J3/J5/J6/J10, and the open KM. This is the fifth draft, after the second
repair pass (the half-period and tide-work constants of J7/J8 and the corrected kick threshold are
recorded below). It keeps the honest
core of the four earlier drafts and adds two results, one of which upgrades the reduction to a
**precise obstruction**.

**What is new in this pass (the reason it is not a repeat of the reduction).**

1. **Theorem N (mechanism uniqueness, proved).** `B = |V|^2/2 - K/R >= -K/R` pointwise, so a NOHIT
   launch with `sup_t R(t) = infinity` has `limsup_t B(t) >= 0`: any witness of the failure of
   `(R-bound)` must raise the outer binding from `B(0) <= -3K/(4S)` toward zero. By energy
   conservation over one outer period the apocentre tides cancel and `rho Delta B = -(Delta eps)`:
   the **net** binding rise is exactly the cumulative inner tightening. So there is no route to the
   refutation other than the inner energy exchange, i.e. the kick. This shows the reduction is not
   one sufficient path among many: the kick is intrinsic, and the obstruction below is exact.
2. **The two-threshold structure (proved, given the p0 leaf).** Escape in `U_c-mid` needs the first
   plunge hit-free (`P > P0`, a **power-law** threshold in the floor margin `mu`, join J10) **and**
   the kick above the binding (`A(P) >= K/S`, an **exponential** threshold `P_esc`). The two are
   set by different mechanisms. A critical floor margin `mu_c` exists below which `U_c-mid` is
   escape-free and `(R-bound)` holds there.
3. The middle range is sharpened: a single return reaches any fixed power `S^c` of the launch
   radius once a phase gives `Delta in (b - b S^{1-c}, b)` (Lemma M′).

**What was corrected in the fourth pass, and kept.** (C1) Lemma M: a larger apocentre needs a
**positive** kick `Delta in (0, b)`; a negative kick gives the return branch. (C2) Lemma F: the
constant is `32 pi cF (1+x)`, `x = O(rbar^2/P^2)`, not the exact Kepler value; whole-class
invariance only above the boundary layer `rbar^2 << P0^2`. (C3) `S1 <= 16S/9` is a one-step bound,
not a contraction. (C4) `C = 8 sqrt(2) pi cF K^(5/2)`. (C5) `T <= K/2` is part of `Lambda`.

The branch that refutes `(R-bound)` still rests on the kick lemma `H`; the leaf is **not** strictly
closed.

## 0. Joins made by reading, and by hand (no program checks them)

1. **J1 Units and symbols** of note 95 sec 1, read through
   [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md) sec 0, 1: `G(m1+m2) = 1`,
   `K = 1 + gamma` (`gamma = m3/(m1+m2)`), `nu = m1 m2`, `rho = gamma/(K nu)`, `B = |V|^2/2 - K/R`,
   `E = eps + rho B - Psi`, `h^2 = |Y x V|^2 = S T`, `P = S T/K = h^2/K`. The first-plunge
   threshold in `U_c-mid` is `P0(mu, S, sense)`, a function of the floor margin `mu` and the
   prograde/retrograde sense (H-ROUND3 corr. 5; [r3-k9-uc-uc-p0-threshold-computation](r3-k9-uc-uc-p0-threshold-computation.md)).
2. **J2 The energy law is a first integral.** `E = eps + rho B - Psi` is constant along the exact
   flow (Jacobi decomposition). The program uses `rho B = E - eps + Psi`, and (sec 5) its
   period form `rho Delta B = -Delta eps`.
3. **J3 Certified finite integration.** The state at a rational `T1` on a rational horizon `[0,H]`
   is enclosed to any width and CLEAR certifies all pair distances `> 1`:
   [r3-k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md) sec 3,
   supplied by [h4-k9-uc-validated-first-encounter](h4-k9-uc-validated-first-encounter.md) (the
   enclosure theorem there is itself a named `sorry`). Read join.
4. **J4 Taylor remainder bounds.** For `r <= R/2`, `|Psi| <= 8 gamma r^2/R^3` and
   `|Y'' + K F(Y)| <= Co r^2/R^4` with `Co = 8 K cF`, `cF = sup_{|z|=1}|D^2 F(z)| <= sqrt(90)`
   (`cF = sqrt(90)` exactly for the Frobenius norm; the bilinear-form norm is `6`). Hand calculus,
   sec 3. `Co = 8 K cF` is an over-estimate; the tight second-order constant is `2 K cF`.
5. **J5 The trapping Lemma A** of
   [r3-k9-uc-uc-escape-open-set-and-refutation](r3-k9-uc-uc-escape-open-set-and-refutation.md)
   sec 2 (read, re-proved in prose in sec 4): a state at `T1` with H1-H3 and S1-S3 gives existence
   for all time, all pair distances `> 1` (NOHIT forever), `R(t) >= R1 + (3v/4)(t-T1)`, and
   `lim |Y'| >= 3v/4 > 0`.
6. **J6 The openness Lemma B and rationality**, same leaf sec 3, 4 (read): the set of launches
   reaching `T1` with H2, H3 strictly is open in the launch slice, and a non-empty open subset of a
   rational slice contains a rational point.
7. **J7 The half-period comparison** (hand, sec 7): a bound outer orbit with binding magnitude at
   least `beta` reaches its next apocentre within `pi K/(2 beta)^(3/2)`, and on a leg with
   `|B| >= beta0/2` the time to the turn is at most `pi K/beta0^(3/2)`.
8. **J8 The tide work** `W <= C rbar^2/(beta0^(3/2) R1^(9/2))`, `C = 8 sqrt(2) pi cF K^(5/2)`.
   Hand integral sec 7; the program checks `W <= beta0/2 <=> 4 C^2 rbar^4 <= beta0^5 R1^9`.
9. **J9 The revolution-integral comparison (Lem F).** Over one revolution with `|r| <= R/2`,
   `int_rev R^-3 dt <= 2 pi (1+x)/(sqrt(K) P^(3/2))`, `x = O(rbar^2/P^2)` the relative excess of
   the perturbed revolution over its osculating Kepler value. **Named sorry**
   `kepler_revolution_integral_comparison`.
10. **J10 The floor threshold is a power law.** `P0(mu, S, sense)` is set by the **power-law**
    periapsis drift `delta(P) ~ P^(-2.4)`, not by the exponential kick, and grows without bound as
    `mu -> 0` (the p0 leaf, float evidence; its `pmin_threshold_is_unbounded_over_inner_orbits_with_floor`).
    **Named sorry** `floor_threshold_p0_is_set_by_the_power_law_periapsis_drift`. Read join.
11. **Lemma M hand joins.** Continuity of the true kick `Delta(phi)` in the launch phase, the IVT,
    and the strict monotonicity of the osculating apocentre `g(beta) = (K + sqrt(K^2 - 2 beta h^2))/(2 beta)`
    in the binding magnitude. **Named sorry** `intermediate_value_in_the_launch_phase`.
12. **Lemma M′ root comparison.** For `2 e R^2 - 2 K R + h^2 = 0` with `e > 0` and `h^2 >= 0`, a
    negative value at `R = S^c` places `S^c` between the roots (the polynomial is `>= 0` at `0` and
    opens upward), so the larger root is `>= S^c`. Hand sign argument; the inequality that feeds it
    is checked.

**Sources and read status.** Read this session: `LEAF_B.md` sections H/H6/H7; `H-README.md`;
`H-ROUND2.md`; `H-ROUND3.md`; `CORE-H-k9-uc.md`; `r3-k9-uc-uc-escape-open-set-and-refutation.md` in
full; `r3-k9-uc-uc-near-exact-test-and-statement.md` in full; `r3-k9-uc-uc-kick-formula-and-sign.md`
in full; `r3-k9-uc-uc-p0-threshold-computation.md` in full; `h4-k9-uc-kick-remainder-exponent.md` in
full; `h4-k9-uc-validated-first-encounter.md` in full; `h4-k9-uc-all-return-alternatives.md` in full;
`r2-g6b-low-spin-plunge-Uc.md` sec 0 to 9. Quoted only, **nothing rests on them**: notes 183 to 187,
52, 89; Heggie 1975 and Roy-Haddow 2003; Neishtadt (averaging); Lazutkin, Gelfreich, Treschev;
Petrosky-Broucke; Sitnikov and Alekseev (oscillatory motions); GMPS arXiv:2207.14351 (read through
the all-return leaf, not here). No outside paper was read for this leaf.

## 1. Setting and symbols

Jacobi coordinates: `r = x2 - x1` (inner pair), `c = (m1 x1 + m2 x2)/M12`, `Y = x3 - c`, `R = |Y|`.
With `G M12 = 1`,

    r'' = -M12 r/|r|^3 + m3 [F(x3-x2) - F(x3-x1)],      F(x) = x/|x|^3,
    Y'' = -(K/M12)[ m1 F(Y + (m2/M12) r) + m2 F(Y - (m1/M12) r) ].

Inner osculating elements: `eps = |r'|^2/2 - M12/|r|`, `s = |r x r'|`; for `eps < 0`, `a = M12/(2|eps|)`,
`e^2 = 1 + 2 eps s^2/M12^2`, periapsis `q = a(1-e)`, apocentre `Q = a(1+e)`. Outer: `B = |V|^2/2 - K/R`,
`h = |Y x Y'|`, and `P = h^2/K = S T/K` (J1). Margin set `I = {(eps,s) : eps <= -eps0, q >= q0}` for
fixed `eps0 > 0`, `q0 > 1`; on `I`, `|r| <= Q <= 2a <= rbar := M12/eps0` and `|r'| <= vbar`. Tidal
potential `Psi = (gamma/nu)(sum_i m_i/|Y - x_i| - 1/R)`. With `E` conserved,

    E = eps + rho B - Psi,   rho = gamma/(K nu) > 0,   so  rho B = E - eps + Psi.   (E)

**The class.** `Lambda` = rational Jacobi launches with all gaps `>= 1` at `t = 0`, `T <= K/2`, and
`phi'(0) < 0` (the third body at an apocentre, falling): the near-exact leaf sec 0. `U_c` is the
low-spin part `P = S T/K <= C0 (ln S)^(2/3)/K`, and `U_c-mid` pins
`P0(mu, S, sense) < P <= C0 (ln S)^(2/3)/K` with `E < -1/4`. The bound `T <= K/2` is **part of
`Lambda`** and is inherited. `S = |Y|` is the launch (apocentre) radius; `T = S |V|^2`.

## 2. The exit state, the true binding, and the signed kick

Fix a rational launch `x0` of `U_c-mid` (`Y.V = 0`, `E < -1/4`). By J3, for a rational horizon `H`
and a rational **outgoing** time `T1 in (0,H]` the state `z1 = Phi_{T1}(x0)` is enclosed to any
requested width and CLEAR certifies all pair distances `> 1` on `[0,H]`.

**T1 is on the outgoing leg.** The escape condition needs `R'(T1) >= v > 0` (H3), and `R' = 0` on
`Y.V = 0`; so `T1` is a time after the first pericentre, not an apse.

Read `E` (constant), `eps1`, `Psi1` from the enclosure; the **true** exit binding is
`B1 = (E - eps1 + Psi1)/rho` (program: `energy_identity_solves_for_the_outer_binding`,
`exit_binding_enclosure`). The **signed kick** is `Delta := B1 - B0` with `B0 = T/(2S) - K/S`; the
program proves `rho Delta = -(eps1 - eps0) + (Psi1 - Psi0)`
(`signed_kick_is_minus_the_inner_change_plus_the_tide`). Two contributions are carried apart: the
**algebraic** apocentre tide `O(gamma r^2/R^3) = O(S^-3)`, and the **kick** proper, exponential in
`P^(3/2)`. Where the kick is used the algebraic part is `o(A_1)` (kick-remainder leaf sec 4, proved).

## 3. The escape hypothesis H, and the Taylor bound

**Hypothesis H** on `z1` at `T1`. There are `eps0 > 0`, `q0 > 1`, `v > 0`, `d > 0`, `R1` with

* **(H1)** all pair distances exceed `1` on `[0,T1]`;
* **(H2)** at `T1`, `(eps1,s1)` lies in `I` and the closed `d`-ball about it lies in `I`;
* **(H3)** at `T1`, `R = R1 > 2 rbar`, `R' >= v`, and, with `K' := K + Co rbar^2/R1^2` (J4),
  **(S1)** `8 K' <= v^2 R1`,  **(S2)** `16 m3 vbar rbar <= d v R1^2`,  **(S3)** `16 m3 rbar^2 <= d v R1^2`.

H1-H3 are strict or open in the state at `T1` except `I` closed and H2 asking for an interior point.
The program's `escape_threshold_in_the_binding` and `S1_forces_the_true_binding_to_be_positive` show
`S1` already forces `B1 >= 3K/R1 > 0`: a positive true binding is a consequence of `S1`, not a
hypothesis. `escape_needs_the_tail_below_the_binding` shows an enclosed lower bound `Blo` above the
tidal tail `Tt` gives `B1 > 0`; the escape condition is `Blo > Tt`, the true binding above the tail,
**not** an osculating `B > 0` at one instant. For a nearly radial outgoing orbit
`R'^2 = 2B + 2K/R - h^2/R^2 >= 2B`, so `S1` is met by `R1 >= 4K'/B1` once `B1 > 0`.

**Proof of J4 (Taylor bound).** `F` is homogeneous of degree `-2`, so `D^2 F` is homogeneous of
degree `-4`; for `|r| <= R/2` the segment `Y + theta r` stays at `|z| >= R/2`. With
`||D^2F|| <= cF/|z|^4` and the first-order terms cancelling (`m1 theta1 + m2 theta2 = 0`),
`|Y''+KF(Y)| <= (K/2) cF r^2 (R/2)^-4 = 8 K cF r^2/R^4 = Co r^2/R^4`. The tidal potential is the
second-order term of the same expansion, `|Psi| <= 8 gamma r^2/R^3`. `cF <= sqrt(90)`. QED

## 4. Lemma C (trapping) and Lemma D (open rational escape)

**Lemma C.** If the state at `T1` satisfies H2 and H3, then for all `t >= T1` the solution exists,
all pair distances are `> 1`, the inner elements stay in `I`, `R(t) >= R1 + (3v/4)(t-T1) -> infinity`,
and `lim |Y'| >= 3v/4 > 0`. **Proof.** Lemma A of the parent escape leaf sec 2 (read join J5),
re-run here so the step does not rest on a bare read. While `(eps,s) in I` and `R >= 2 rbar`:
`|r| <= rbar`, `|r'| <= vbar`, `|eps'| = |r'.(tide)| <= 16 m3 vbar rbar/R^3`,
`|s'| <= 16 m3 rbar^2/R^3` (J4); the integral of `R^-3` over the linear growth `R >= R1 + (v/2) t` is
`1/(v R1^2)`, so the element drift is `<= d` by S2, S3 (program: `inner_drift_is_below_the_margin`).
The radial speed obeys `R'' = L_o^2/R^3 - K/R^2 + Y.(Y''+KF(Y))/R >= -K/R^2 - Co rbar^2/R^4`, so the
speed loss is `<= 2K'/(v R1) <= v/4` by S1 (program:
`radial_speed_loss_is_at_most_a_quarter_of_v`). The bootstrap closes at `t* = infinity`. No pair
distance is below `min(q0, R1/2) > 1`. QED (J4, J5). So **NOHIT holds forever** and `R -> infinity`
linearly.

**Lemma D.** If some `x0 in U_c-mid` satisfies H at `T1`, then `W` = {launches of `U_c-mid`
satisfying H at `T1`} is open in the rational launch slice, contains a rational point `x_Q`, and for
`x_Q` all pair distances are `> 1` for all time with `sup_t R(t) = infinity`. Hence `(R-bound)` is
false on `U_c-mid`. **Proof.** Each defining condition of `W` is open in the launch (H1 by
continuity of a minimum over a compact interval; H2, H3 as strict inequalities) and `W` is non-empty
(Lemma B, read join J6); permanent NOHIT comes from the forward-invariant Lemma C, not from the
openness of `W`; the slice is rational so `W` contains a rational point. QED (J3, J5, J6).

## 5. Theorem N (mechanism uniqueness), and why the kick is intrinsic

**Theorem N.** Let `x` be a NOHIT launch, and suppose `sup_{t>=0} R(t) = infinity`. Then
`limsup_{t->infinity} B(t) >= 0`. Consequently, since `B(0) <= -3K/(4S)` (part of `Lambda`), the
binding must rise by at least `3K/(4S) - o(1)`.

**Proof.** At every time `B = |V|^2/2 - K/R >= -K/R` (program
`outer_binding_is_bounded_below_by_minus_K_over_R`). `R` is continuous and the orbit exists, so
`sup_{t>=0} R = infinity` is approached along a sequence `t_n -> infinity` with `R(t_n) -> infinity`
(if the sup were attained only on a compact set it would be finite). Then
`B(t_n) >= -K/R(t_n) -> 0`. So `limsup B >= 0`. For the quantitative form: if `R(t*) >= 2S` then
`B(t*) >= -K/(2S)`, and `B(t*) - B(0) >= K/(4S) > 0` (program
`unbounded_radius_forces_the_binding_to_rise`). QED

**The net binding rise is the inner tightening.** Over one full outer period (apocentre to
apocentre) the tidal potentials at the two apocentres agree up to `O(gamma rbar^2/S^3) = o(K/S) = o(b)`,
and (E) gives `rho Delta B = -(eps1 - eps0) + o(b)`; the program states the exact form under
`Psi1 = Psi0` (program `net_binding_rise_is_the_inner_tightening`). So the **net** binding change
over a period is the inner energy drop, `rho Delta B = -(Delta eps)` to leading order. Since
`B' = V.(Y'' + K F(Y))` and `d(|V|^2/2)/dt = -K R'/R^2 + V.(Y''+KF(Y))`, the direct tidal work
`int V.(tide) dt` over a period equals the same net `Delta B`: the large local work near the
pericentre cancels, and cannot supply the rise. Hence (program
`no_net_binding_change_without_an_inner_tightening`): if the inner energy did not fall
(`eps1 >= eps0`) the binding cannot rise.

**Consequence (the precise sense in which the kick is intrinsic).** Every witness of the failure of
`(R-bound)` on `U_c-mid` is a NOHIT launch in one of three of the five fates of the all-return leaf's
Theorem A — positive-speed escape, parabolic escape, or oscillatory — and in each the outer radius
is unbounded, so by Theorem N the binding must rise to a nonnegative value, i.e. the inner energy
must fall cumulatively by at least `rho 3K/(4S)`. There is no non-kick route. This is why the
obstruction of sec 9 is exact and not merely a sufficient route.

**Remark (the first-order kick is not secular; escape is a single-pass event).** In the adiabatic
window the first-order kick at return `n` is `Delta_n = A_1(P) f(phi_0 + n omega)`, `f = -sin`, with
`omega` the apsidal advance. Because `sum_{n=0}^{N-1} sin(phi_0 + n omega) = sin(phi_0 + (N-1)omega/2) sin(N omega/2)/sin(omega/2)`
is bounded by `1/|sin(omega/2)|` for every `N` (and is exactly `0` over a resonant cycle
`omega = 2 pi p/m`), the cumulative first-order kick over **all** returns is bounded, not secular.
So the first-order part cannot pump the binding to zero over many returns: within the frozen-`P`
model, escape requires a **single** return whose kick beats the binding, exactly hypothesis H. The
genuine multi-pass escape, if any, must come from the `P`-drift (`O(rbar^2/P^2)` per step) breaking
the almost-periodicity, which is the open KM. This remark is a hand statement about the frozen-`P`
first-order term, not a theorem about the real flow.

## 6. The two-threshold structure: the floor (power law) and the escape (exponential)

The two ends of `U_c-mid` are set by two **different** mechanisms, and escape needs them ordered.

* **The floor threshold `P0(mu, S, sense)` is a power law.** By J10 (the p0 leaf), a launch is
  hit-free at its first plunge iff `P > P0`, and `P0` is set by the **power-law** tidal drift of the
  inner periapsis, `delta(P) ~ P^(-2.4)`, with `P0(mu) -> infinity` as the floor margin `mu -> 0`.
  This is `U_c-mid`'s lower edge by definition. The exponential energy kick is irrelevant here.
* **The escape threshold `P_esc(S)` is exponential.** Escape needs the kick amplitude `A(P)` above
  the binding `b = |B0| ~ K/S`. Since `A` is exponential in `P` (`A ~ exp(-cP^{3/2})` times a
  power), `A(P) >= K/S` is `P <= P_esc(S)` with `P_esc ~ (ln S/c)^{2/3}` growing without bound in
  `S` (join J1 of the kick-formula leaf).

**The escape window is `(P0(mu), P_esc(S)]`.** It is non-empty iff `P0(mu) < P_esc(S)`. The program
proves the two implications that make the ordering necessary: if `A` is antitone and escape at `P`
needs `A(P) >= K/S`, then `A(P0) >= K/S`
(`escape_needs_the_floor_threshold_below_the_kick_threshold`); and if `P_esc < P0` the window is
empty and no escape launch exists (`escape_window_closes_when_the_kick_threshold_falls_below_the_floor_threshold`).

**The critical floor margin.** Because `P0` is nondecreasing as `mu` decreases, the set
`{mu : P0(mu) < P_esc}` is an up-set (program `a_critical_floor_margin_exists`): there is a critical
margin `mu_c(S)`; for `mu < mu_c(S)` no launch of `U_c-mid` escapes and `U_c-mid ⊆` (bounded or
oscillatory), so `(R-bound)` holds on `U_c-mid` there. Since `P_esc(S) -> infinity` while `P0(mu)`
is fixed for fixed `mu > 0`, the window is non-empty for every fixed inner orbit once `S` is large
enough (`ln S > c P0(mu)^{3/2}`). So the refutation, when it holds, holds for large `S` and a floor
margin above `mu_c(S)`.

This is a real change to the statement of the lemma: escape in `U_c-mid` is not a matter of the
single kick threshold alone; it requires the power-law floor threshold to lie **below** the
exponential escape threshold, which is an independent condition on `mu` and `S`.

## 7. The return branch, Lemma M, and the middle range

When the kick is too small to escape, the exit state is on a bound outer orbit.

**The negative binding at the exit.** At an apocentre launch `B0 = T/(2S) - K/S` with `0 <= T <= K/2`
(part of `Lambda`), so `B0 <= -3K/(4S) < 0`
(`launch_binding_is_below_minus_three_quarters_K_over_S`); write `b := |B0| in [3K/(4S), K/S]`. At an
apocentre the launch radius solves `2 B0 S^2 + 2 K S - h0^2 = 0`, whose larger root is `S = g(b)`
with `g(beta) := (K + sqrt(K^2 - 2 beta h0^2))/(2 beta)`.

**Case 2 (tightening return).** Write `Delta = B1 - B0`. If `Delta <= B0/2` then `B1 <= 3B0/2 <= -9K/(8S)`;
set `beta0 := 9K/(8S)` (`half_kick_gives_the_sharper_negative_binding`).

**J7 (half period, hand, sec 0).** A bound outer orbit with binding magnitude at least `beta` has
semi-major axis `a = K/(2 beta)`, so by Kepler's third law its half period is `pi K/(2 beta)^(3/2)`.
On a leg where `|B| >= beta0/2` the outward time to the next turn is at most `pi K/beta0^(3/2)`. The
**smallest** binding magnitude on the leg is `beta0/2`; using `beta0` would understate the leg time
by `2 sqrt(2)`.

**J8 (tide work, hand, sec 0).** Over `[T1, T_turn]`, `|B'| = |Y'.(Y''+KF(Y))| <= |Y'| Co rbar^2/R^4`
with `|Y'| <= sqrt(2K/R1)` and `R >= R1`, giving
`W <= C rbar^2/(beta0^(3/2) R1^(9/2))`, `C = 8 sqrt(2) pi cF K^(5/2)`; the program checks
`drift_work_rearranged`.

**The drift-corrected apocentre bound.**
`drift_corrected_binding_forces_a_turn_and_bounds_the_apocentre`: if `B1 <= -beta0`, `W <= beta0/2`,
and at the next apocentre `2 B R^2 + 2 K R - h^2 = 0` with `B <= B1 + W`, then `B <= -beta0/2 < 0`
and `R <= 2K/beta0`. With `beta0 = 9K/(8S)`, `R <= 16S/9`
(`uniform_apocentre_bound_from_the_drift_corrected_binding`). This is a **one-step** bound and
`16S/9 > S` is not a contraction: the true apocentre decreases (`g` is decreasing in the binding
magnitude) but the drift slack costs a factor. So case two certifies one return step with
`S1 <= 16S/9` and the class preserved above the boundary layer of sec 8 — nothing about the whole
apocentre sequence.

**The return condition is a condition on the exit radius.** `4 C^2 rbar^4 <= beta0^5 R1^9` with
`beta0 = 9K/(8S)` is `R1 >= Theta(S^(5/9))`. If the exit is read too close in, case two does not
fire (case 3c).

**Lemma M (corrected; conditional on the two-sided kick).** Let `b = |B0|`. The true kick has the
two-sided form `Delta(phi) = c f(phi) + rem(phi)` with `phi = l0 + 2 varpi`, `c = A_1/rho > 0`,
`f = -sin` (attaining `+1` at `phi = 3 pi/2`, `-1` at `pi/2`), and `|rem| <= delta c`. If
`b <= c (1 - delta)`, then some launch phase gives `Delta(phi) in (0, b)`, so `B1 = B0 + Delta in
(-b, 0)`, the exit binding is negative with `|B1| < b`, and the osculating apocentre `g(|B1|)`
exceeds `S = g(b)`. **Proof.** At `phi = 3 pi/2`, `Delta >= c(1-delta) >= b`; at `phi = pi/2`,
`Delta <= -c(1-delta) <= -b`. `Delta` is continuous, so by the IVT (join 11) it attains every value
in `[-b, b]`, in particular `(0, b)`. Then `g` is strictly decreasing (`g'(beta) = -(beta h^2/s + K + s)/(2 beta^2) < 0`,
`s = sqrt(K^2 - 2 beta h^2)`), so `g(|B1|) > g(b) = S`. The interval algebra is
`middle_range_interval_is_straddled_by_the_kick_range` and `a_middle_range_kick_gives_a_larger_apocentre`;
the apocentre comparison is the hand join. QED

**Lemma M′ (the middle range reaches any fixed power).** If the kick attains `Delta = b - e` with
`0 < e <= b` then `|B1| = e`. The kicked outer apocentre is the larger root `R` of
`2 e R^2 - 2 K R + h^2 = 0` (the same quadratic as `g`, with `h^2 = S T` and `b = (K - T/2)/S`), not
`K/e`; `K/e` is only the radial (or `e -> 0` asymptotic) value and overstates `R`. With
`e <= b S^{1-c}`, `c >= 2`, one has `2 e S^{2c} <= 2 b S^{1+c} = 2 K S^c - T S^c <= 2 K S^c - h^2`,
so the polynomial is `<= 0` at `R = S^c`, `S^c` lies between its roots, and `R >= S^c`. The
`c = 2` inequality `2 e S^4 - 2 K S^2 + h^2 <= 0` is checked
(`a_middle_range_kick_reaches_the_square_of_the_launch_radius`); the root comparison is the hand
join. So one return reaches `S^c` in a single step once a phase gives `Delta` within `b S^{1-c}` of
the full binding. This is a **finite-horizon** statement: that launch may hit later, so it does not
refute `(R-bound)` (which quantifies over NOHIT-forever launches) by itself. Only case 1, via Lemma
C, certifies the infinite future.

**A sign correction (kept from the fourth pass).** The third draft concluded the middle range from a
kick `Delta in (-b, 0)`: with `B0 = -b` that gives `B1 in (-2b, -b)`, `|B1| in (b, 2b)` and an
apocentre **below** `S` — the return direction. The middle range needs `Delta in (0, b)`, exactly
`B1 in (-b, 0)`. Both directions occur, so the conclusion (the middle range is inhabited under
`b <= c(1-delta)`) survives; the argued sign is fixed.

## 8. Lemma F (corrected): the class drift, and its boundary layer

The outer angular momentum `h = |Y x Y'|` and `P = h^2/K` is the class parameter. The exact torque
law is `dh/dt = |Y x (Y'' + K F(Y))| <= R * Co rbar^2/R^4 = Co rbar^2/R^3` (the Kepler part
`Y x K F(Y)` vanishes because `F(Y) || Y`). Hence `|Delta h| <= Co rbar^2 int_rev R^-3 dt`.

**Lemma F.** Over one revolution between consecutive apocentres, with `|r| <= R/2`, `Ahi = int_rev R^-3 dt`,
the relative angular drift `w = |Delta h|/h` and the class drift satisfy

    Ahi * h * P = 2 pi (1 + x),      w * h <= Co rbar^2 Ahi,
    w <= 2 pi Co rbar^2 (1 + x)/(K P^2),      |Delta P|/P <= 2 w + w^2 <= Kappa (1 + x) rbar^2/P^2,

with `Kappa = 32 pi cF` when `Co = 8 K cF`, and `x = O(rbar^2/P^2)` the excess of the perturbed
revolution over its osculating Kepler value (join J9, named sorry).

**What is corrected.** The exact equality `Ahi = 2 pi/(sqrt(K) P^(3/2))` holds for the **osculating
ellipse**, not the real orbit; the real deviation is of order the tide, `O(rbar^2/P^2)`, the **same
order** as the drift it is used to bound. So `32 pi cF` holds only at `x = 0`; the **order** is
robust. The class interval `(P0, C0 (ln S)^(2/3)/K]` is invariant per step only where the drift
`Kappa(1+x) rbar^2/P^2` is below the relative edge movement `O(1/ln S)`. Since
`e0(P) = Kappa rbar^2/P^2` is decreasing in `P`, the worst case is at the lower edge
(`class_drift_is_worst_at_the_lower_edge`), so the whole class is invariant when `rbar^2 << P0^2`;
**near `P0` with `rbar^2` not `<< P0^2` the whole-class invariance is not shown.** That is the
boundary layer. `P` is an adiabatic invariant of the return map of order `P^-2` per step; postulating
`P` frozen at `P0` makes KM a Kepler-map-type problem, which is what the parent asks.

## 9. The obstruction: the exact partition and Theorem P

**Rigorous partition of a NOHIT `U_c-mid` launch.** At the exit `z1`, with `B0 = -b < 0` and
`Delta = B1 - B0`, exactly one of:

1. **Case 1 (escape, hypothesis H).** `H1-H3` with `S1-S3` at `T1`: Lemma C gives NOHIT forever and
   `R -> infinity`. `S1` implies `B1 >= 3K/R1 > 0`, i.e. `Delta > b`.
2. **Case 2 (certified return).** `Delta <= B0/2` (so `B1 <= -3b/2 <= -beta0`) and
   `4 C^2 rbar^4 <= beta0^5 R1^9`: sec 7 gives one Return step, `S1 <= 16S/9`, class preserved above
   the boundary layer.
3. **Case 3 (undecided).** Everything else; exhaustive by construction. Sub-cases: (3a)
   `B0/2 < Delta` and `B1 <= 0`, i.e. `B1 in (-3b/2, 0]`: it contains both the mild tightening
   `Delta in (B0/2, 0)` (`B1 in (-3b/2, -b)`, apocentre below `S`) and the **middle range**
   `Delta in (0, b)` (`B1 in (-b, 0)`, apocentre above `S`, unbounded as `B1 -> 0^-`, Lemma M);
   (3b) `B1 > 0` with the band `H` failing; (3c) `Delta <= B0/2` but `4 C^2 rbar^4 > beta0^5 R1^9`.

**Theorem P (the precise obstruction).** On `U_c-mid`:

* **(P1)** At its **first** return, a **case-2** launch has apocentre `<= 16S/9`. Since `16S/9 <= S^c`
  for `c >= 1 + ln(16/9)/ln S` (in particular `c >= 2`, `S >= 16/9`: program
  `case_two_never_reaches_a_higher_power_of_the_launch_radius`), a case-2 launch does **not** exceed
  `S^c` before its first return. One step; the iteration is KM.
* **(P2)** A **case-1** launch (hypothesis H) has `sup R = infinity > S^c`: Lemma D refutes
  `(R-bound)` on `U_c-mid`.
* **(P3)** A **case-3** launch is undecided (Lemma M shows the middle range is inhabited).

Therefore

    (R-bound) fails on U_c-mid  <==  a case-1 launch with H exists (via (R1) or (R2)),

and the converse is **not proved**. By Theorem N, any witness whatsoever (case 1, or a case-3 launch
that is unbounded and NOHIT) must raise the binding from `B(0) <= -3K/(4S)` to `~0`, i.e. the inner
energy must fall cumulatively by `rho 3K/(4S)`; the only agent that does this is the kick. So every
refutation **requires** a launch whose cumulative inner tightening beats the binding, which in the
adiabatic window is the exponentially small kick `(Rem)`. The obstruction is exact on that necessary
side: no witness avoids the kick. The converse (a sufficient cumulative tightening forcing the
refutation) is **not** proved, which is why Theorem P above is written as a one-way implication.

**The two routes to a case-1 launch.** `(R1)` the analytic route: `(Rem)` (the exact-exponent
two-sided lower bound uniform in phase, of
[h4-k9-uc-kick-remainder-exponent](h4-k9-uc-kick-remainder-exponent.md) sec 6) plus the effective
threshold `P0` below `P_esc` (sec 6). `(R2)` the computational route: a single certified enclosure
of one exit state satisfying H (J3). Both give case 1; neither is produced here. `(Rem)` is open.
The kick-remainder leaf gives a structural reason to expect it **false at fixed coupling** `gamma`:
a same-exponent second order gives the order count `Theta(gamma A_1)`, not `o(A_1)`. Its corrected
threshold for the clause the parent needs is `kappa < 1/(2 rho)` (`3/16` at the repository masses);
the joint form `4 K_R gamma <= 1` is a conditional restatement under the unproven ratio bound
`|R_2| <= K_R gamma A_1`. So route `(R1)` refutes `(R-bound)` on `U_c-mid` for light
third bodies below that coupling threshold, or for phases where the second order is favourable; for
general `gamma` only route `(R2)` remains. No float run is a proof.

**The first draft's false equivalence is not restored.** The claim "(R-bound) is false iff a launch
with an H-state exists" is false on two counts: it drops case 3 (inhabited by Lemma M), and it
assumes unbounded `R` must come from H, which would exclude oscillatory motions (the all-return
leaf's Theorem A: the exhaustive partition is hit / bounded / positive-speed escape / parabolic /
oscillatory, so `sup R = infinity` is escape **or** oscillatory, and the oscillatory class is
KM(iv), unexcluded).

## 10. What a finite test can conclude

The exact test (J3) is a finite certified computation on a rational horizon `H`. Its outputs:

* **HIT.** A pair distance `< 1` certified on `[0,H]`: decisive; the launch leaves the NOHIT set.
* **CLEAR with an enclosed H-state.** By Lemma C this proves NOHIT forever and `R -> infinity` — an
  infinite-time conclusion from finite data (conditional on the named H). So "a finite horizon
  decides nothing later" is too strong in general.
* **CLEAR with a return certificate (case 2).** One return step (`S1 <= 16S/9`, class preserved
  above the boundary layer). It decides nothing yet.
* **CLEAR alone.** No hit on `[0,H]` decides nothing about `t > H` (Lemma M exhibits launches that
  return past the launch radius; a launch can hit after `H`).
* **COMPACT.** A finite run cannot certify boundedness (no invariant region is supplied for `U_c`).

The three-way alternative HIT / ESCAPE / COMPACT is **not exhaustive** (parabolic escape and
oscillatory motions are neither compact nor positive-speed escapes). The interface claim "no hit in
the window implies S1 or S2" is therefore equivalent to **three** open exclusions: `(LateHit)`,
`(PB)`, `(KM-iv)` (all-return leaf Theorem C). No decision procedure built on the three-way
alternative is complete on `U_c-mid`.

**Degenerate cases (all open, carried).** Grazing launches (least distance exactly one) admit no
finite certificate (`X` of the near-exact leaf). Tangential contacts of the section `X_tang` are the
same obstruction (validated-first-encounter leaf, refutation R3). The circular inner pair `e = 0`
has `Y_1(0) = 0`, so the first-order `k = 1` kick vanishes and the real kick is the induced-eccentricity
second-order effect, same exponent, open (kick-remainder leaf sec 9). Exact spin tracking (`n^2 = 1/2`
endpoint, `U_a` with `nl -> 0`) is not treated. `P0(mu) -> infinity` as `mu -> 0` makes `U_c-mid`
escape-free below `mu_c` (sec 6). None is proved or refuted here.

## 11. Named sorries (`uv run chemlean --sorries`)

`uv run chemlean` ends `not finished (47 theorems; resting 9 on sorry, 38 on assumptions)`. Nine:

1. `tidal_potential_taylor_bound` (J4). **Proved by hand in sec 3.**
2. `half_period_bounds_the_time_to_the_apocentre` (J7). **Proved by hand in secs 0, 7.**
3. `kepler_revolution_integral_comparison` (J9). The corrected Lemma F comparison.
4. `certified_exit_state_from_the_exact_test` (J3). Read join; the exact-test leaf.
5. `an_exit_state_meeting_the_escape_condition_exists`. **The single open hypothesis `H`**: the
   effective `P0` below `P_esc` (J10) plus `(Rem)` with the exact exponent. Open, possibly false at
   fixed coupling.
6. `tide_work_over_the_outward_leg_is_small` (J8). **Proved by hand in secs 0, 7.**
7. `intermediate_value_in_the_launch_phase` (Lemma M). The continuity of `Delta(phi)`, the IVT, and
   the apocentre monotonicity of `g`.
8. `middle_range_has_no_uniform_apocentre_bound`. The residual KM; a record of what is not shown.
9. `floor_threshold_p0_is_set_by_the_power_law_periapsis_drift` (J10). The p0 leaf's power-law
   threshold; float evidence there, a read join here.

The leaf's genuine open content: `(Rem)` (sorry 5's analytic half), the certified `P0 < P_esc`
ordering, a certified enclosure (route `(R2)`), the read joins J3/J5/J6/J10, J9, and KM. Sorries 1,
2, 6 are hand proofs kept as program steps because the program checks only algebra.

## 12. Files and checks

`uv run chemlean three_bodies/leaves/h4-k9-uc-exit-trapping-or-return.chem.py` ->
`not finished (47 theorems; resting 9 on sorry, 38 on assumptions)`, exit 0. `uv run chemlean
--sorries` on the same file lists exactly the nine of sec 11 (no theorem stops on a false claim).
`uv run ruff check --select F` on the program: clean. The full `ruff check .` still reports the
pre-existing repo-wide SIM300 style state in the `given(...)` blocks; full-repo lint belongs to the
final judge. The new exact steps verified this pass: `outer_binding_is_bounded_below_by_minus_K_over_R`
(the pointwise floor), `unbounded_radius_forces_the_binding_to_rise` (the `K/(4S)` rise),
`net_binding_rise_is_the_inner_tightening` and `no_net_binding_change_without_an_inner_tightening`
(period energy conservation), the two threshold implications, the critical-margin up-set, and the
Lemma M′ power. No float run is used as proof anywhere in the leaf. Only this file and its `.md` were
written; no commit; no other leaf, note, worktree or chemlean source was touched.

## 13. What is not claimed

It does **not** prove `(Rem)`, so it does not prove `(R-bound)` false unconditionally; it proves the
refutation conditional on `(R1)` or `(R2)`, and it proves (Theorem N) that no route avoids the kick.
It does not solve KM, does not exhibit an unconditional counterexample, and uses no float run as
proof. Lemma F holds up to the comparison J9 (a factor loss). The `P0 < P_esc` ordering and the
critical margin rest on the p0 leaf's power-law threshold (J10), which is float evidence there.
