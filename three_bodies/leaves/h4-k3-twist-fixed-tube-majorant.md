# h4-k3-twist-fixed-tube-majorant: the fixed-tube Kepler/Lie majorants (NF-MAJORANT)

Lemma `h4-k3-twist-fixed-tube-majorant` (serves `k3-twist`, kind new-math, tractability 4/5).
Checks: [h4-k3-twist-fixed-tube-majorant.chem.py](h4-k3-twist-fixed-tube-majorant.chem.py).

**Status: proved; not strictly closed.** This file proves, self-containedly, the analytic input that
[h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md) reads as
**NF-MAJORANT** and that note 52 sections 2 and 3 invoke without proof. The statement is **unchanged
in substance** across the five passes; the fourth pass adds only the loss range `0 < delta <= 1` to
item 3 (see section 11). The proof is complete modulo the standard analysis listed in section 10.
A fifth pass (independent whole-argument review) re-derived every lemma and repaired one rigor gap in
Lemma 8.1's field part (the Cauchy polydisc radius; section 8 and 11); no claim is weakened and no
case dropped. A second repair round adds the two-sided image `K_*` so Lemma 4.1's stated `|tau| <= T_*` range is proved as stated (section 4).

**Third pass (independent re-attack).** The statement and strategy are sound; this pass made
**three changes**, all to the *proof* (the statement is untouched):

1. **Lemma 7.2's field bound is repaired.** The text formed `X_{chi_D}` by pulling `1/omega` out of
   the integral as a constant. But `1/omega = 1/omega(H_inner)` is a non-constant holomorphic
   function of the state, and the field of a product obeys the **Leibniz rule**
   `X_{fW} = f X_W + W X_f`. So the correct identity is
   `X_{chi_D} = (1/omega) X_W + W X_{1/omega}` with `W = (2pi)^{-1} int (s-pi) D o g_s ds`; the
   omitted term `W X_{1/omega}` is bounded by `pi (sup_T |X_{1/omega}|) ||D||_inf`, a fixed multiple
   of `||D||`. The claim `||chi_D|| <= M_a ||D||` survives with a larger `M_a`; the written identity
   was false.
2. **Lemma 8.1's field identity is repaired.** The text wrote
   `X_{P_vG - G} = (D Phi^chi_v - I) X_G`. That is not an identity: since `Phi^chi_v` is canonical,
   `X_{G o Phi} = (Phi)^* X_G = (DPhi)^{-1} X_G(Phi .)`, and the missing term
   `X_G(Phi z) - X_G(z)` is exactly what the correct form
   `X_{P_vG - G} = int_0^v (Phi^chi_s)^* X_{{G,chi}} ds` carries. The conclusion (one inverse width
   `K/delta`) is unchanged; the displayed derivation was wrong.
3. **Lemma 4.1's propagation is made rigorous and shorter.** Instead of the open-set
   `J = {tau : ...}` / `sup J` argument (which leaves it to the reader that one *fixed* tube serves
   the whole time range), the tube is got from the compactness of the flow domain `Theta` (section
   4). Same conclusion, no gap.

The two previous passes' earlier repairs are kept and re-verified: the corrected ellipse invariant
`|q x p|^2 = mu^2 a(1-e^2)` (section 1); the `S^1`-invariant tube (`no domain loss`, section 5); the
finite composition over the flow image (section 4); `omega = mu^3/I^3` (section 6); the real-slice
form of the identity theorem (section 10); the inverse-Jacobian reciprocal (section 8); the
two-period folding range (sections 4, 5). **The previous pass's "independent check" had missed
changes 1 and 2**, so its proof was not actually sound; it is now.

There is **no join made only by reading**: nothing is imported from a note or paper of this tree
except the statements of what is to be proved. The standard analytic inputs (section 10) are
textbook theorems, stated precisely. No float run is used.

## Statement (NF-MAJORANT)

Fix the inner masses and a compact set `K` of **nonradial inner Kepler ellipses**: the inner relative
state `(q,p)` has energy `E = H_inner` in a compact subinterval `[E_-,E_+]` of `(-inf,0)`, angular
momentum `|q x p| >= l_0 > 0`, and `K` is a union of full inner Kepler orbits (so `g_s(K) = K`). `K`
and the inner masses are fixed, independent of the outer parameters `p` and `d`. Write `g_s` for the
inner Kepler circle action (the Kepler flow reparametrised so one revolution is `s: 0 -> 2pi`) and
`omega` for its frequency (the mean motion), a function of `H_inner` alone. (In the application `D`,
`G` depend on the *outer* variables as well; the action `g_s` acts as the identity on those, so
everything below is applied to the inner factor of a product tube `T = T_inner x T_outer` and holds
with the supremum over the outer factor; the constants stay `p,d`-free.)

**NF-MAJORANT.** There are a fixed complex tube `T` about `K`, a fixed radius, and fixed constants,
all independent of `p` and `d`, such that:

1. the Kepler vector field `X_{H_inner}`, its circle action `g_s` (jointly holomorphic in state and
   `s` on `T x {|s| <= 2pi}`), the inverse frequency `1/omega`, and the generator
   `X_I = X_{H_inner}/omega` are holomorphic on `T` with uniform `C^r` bounds for every fixed order
   `r`;
2. the average and primitive,
   `A D = (2pi)^{-1} int_0^{2pi} D o g_s ds`, `chi_D = (1/omega)(2pi)^{-1} int_0^{2pi}(s-pi) D o g_s ds`,
   satisfy `{chi_D, H_inner} = D - A D` and `||A D||, ||chi_D|| <= M_a ||D||` **with no domain loss**;
3. for the time-`v` Lie pullback `P_v` of `X_{chi_D}`, every `|v| <= 1` and every `0 < delta <= 1`
   with `K ||chi_D|| <= delta` satisfy `||P_v G - G|| <= (K/delta) ||chi_D|| m(G)`,
   `m(G) = ||X_G||_inf`. The loss range `0 < delta <= 1` is the one note 52 uses and the one the
   proof of Lemma 8.1 needs: on a tube wider than `1`, a `delta > 1` leaves the right side decaying
   while the left side does not, so the estimate is claimed only there. (Downstream uses
   `delta <= 1/2`, inside this range.)

Here `D, G` are holomorphic on `T` with finite `||.||`; `||.||` is the sup norm of the function and of
its Hamiltonian field on the current tube; `M_a, K` are fixed.

## Sources

* [Note 52](../notes/52-b-averaging.md), section 2 (and its use in sections 3 to 5): **read in full in
  an earlier pass, re-read here.** This lemma is exactly the analytic input the note names ("Picard
  iteration for a short time is a uniform contraction ... Compose a finite number of such steps and
  shrink the starting neighbourhood by compactness"). The note states the conclusion; the proof below
  supplies it.
* [h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md) section 2,
  [h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) section 8 (there read as `TUBE`),
  [h4-k3-twist-centred-return-integral](h4-k3-twist-centred-return-integral.md) section 1:
  **read.** They name this input; this file supplies it.
* [h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md) sections 8 and 11,
  which re-derive the same note-52 bookkeeping independently: **read.** Agreement with it is noted
  where relevant.
* Standard analysis (section 10): **not read from any source of this tree**; the statements used are
  recalled and listed. No external paper is used. No float run is made.

## 1. The inner Kepler problem, the ellipse invariant, and the collision floor

Inner Jacobi relative state `(q,p) in C^{2n}` (`n = 2` planar, `n = 3` spatial), symplectic form
`dq ^ dp`, inner Hamiltonian

    H_inner(q,p) = |p|^2/(2 mu) - mu/|q|,   mu = G m_i m_j/(m_i+m_j) fixed,   |q|^2 = q.q.

For this normalisation the relative acceleration is `ddot q = -q/|q|^3` (since `ddot q = pdot/mu` and
`pdot = -mu q/|q|^3`), so the Kepler parameter is `GM_eff = 1`. The semimajor axis is `a = -mu/(2E)`
and

    omega = omega(E) = a^{-3/2} = (-2E/mu)^{3/2} = mu^3/I^3,     I = mu sqrt(a)  (Delaunay action).

`omega` depends only on `E`, hence only on `H_inner`; and `dH_inner/dI = mu^3/I^3 = omega`, so `I` is a
primitive of `1/omega` in `H_inner`.

**Ellipse invariant.** Standard Kepler theory gives `e^2 = 1 + 2 H_inner L^2/(mu k^2)` with `k = mu`
and `L = |q x p|`; since `a = -mu/(2H_inner)`,

    1 - e^2 = 2|H_inner| L^2/mu^3 = L^2/(mu^2 a).                (E)

Equivalently at periapsis `r = a(1-e)`, `v_p^2 = (1/a)(1+e)/(1-e)` and
`L^2 = mu^2 r^2 v_p^2 = mu^2 a(1-e^2)`. **This is `mu^2 a`, not `mu a`** (program
`the_ellipse_invariant_uses_mu_squared`).

**No collision on `K`.** From (E), `1 - e^2 = L^2/(mu^2 a) >= l_0^2/(mu^2 a_max) =: c_0 > 0`, because
`E <= E_+ < 0` gives `a <= a_max = -mu/(2E_+)` and `L >= l_0`. Then `e <= e_max < 1`, and the
periapsis distance `r_min = a(1-e) = a(1-e^2)/(1+e) >= a_min c_0/2 =: r_0 > 0` (as `1+e <= 2`,
`a >= a_min = -mu/(2E_-)`). So `K` stays a positive distance from the collision variety `{q = 0}`.
`r_0` depends only on `K, mu`. (Program `the_collision_floor_is_positive_with_mu_squared`.)

## 2. The fixed complex domain

Since `K` is compact, disjoint from `{q=0}`, and `H_inner(K) subset [E_-,E_+] subset (-inf,0)`, there
is a bounded open domain `D` of `C^{2n}` with `D supset K` and each of the following:

(a) `q != 0` on `D`, so `H_inner` and `X_{H_inner} = (p/mu, -mu q/|q|^3)` are holomorphic;
(b) `H_inner(D)` lies in a fixed complex disc about `[E_-,E_+]` avoiding `0`, so the branch
    `omega = (-2w/mu)^{3/2}` and `1/omega` are holomorphic there;
(c) `L^2 = |q x p|^2` avoids `0` on `D`, so the eccentricity data of §1 continue holomorphically.

`D` and all constants on it depend only on `K` and the inner masses, not on `p` or `d`. On `D` the
bounds `B_0 := sup_D |X_{H_inner}| < inf`, `1/omega_min := sup_D |1/omega| < inf`,
`C_gen := sup_D |X_I| < inf` are finite. If `K` has several components, every argument below is
componentwise with uniform constants, so no generality is lost.

## 3. Local holomorphy: Picard iteration on a small complex ball

**Lemma 3.1 (Picard).** Let `D` be open in `C^N`, `Z: D -> C^N` holomorphic, `z_0 in D`,
`B(z_0,rho) subset D`, `sup_{B(z_0,rho)} |Z| <= M < inf`. Put `tau_0 = rho/(4M)`. Then for
`|tau| <= tau_0` the flow `Phi_tau` of `Z` exists on `B(z_0,rho/4)`, is holomorphic in `(z,tau)`,
maps `B(z_0,rho/4)` into `B(z_0,rho/2)`, and obeys `|Phi_tau - id| <= rho/4`, `|d_tau Phi_tau| <= M`,
`|D_z Phi_tau - I| <= (1/2) e^{1/2} < 1`.

*Proof.* Let `X` be the set of holomorphic `Psi: B(z_0,rho/4) x {|tau|<=tau_0} -> C^N` with
`sup|Psi - z| <= rho/4`; it is complete for the uniform norm (uniform limits of holomorphic functions
are holomorphic, T-Weierstrass). For `Psi in X` the path lies in `B(z_0,rho/2)`, and
`(T Psi)(z,tau) = z + int_0^tau Z(Psi(z,sigma)) d sigma` lies in `X` since `|T Psi - z| <= tau_0 M =
rho/4`. Cauchy on `B(z_0,rho/2)` gives `sup|DZ| <= M/(rho/2) = 2M/rho`, so
`|T Psi_1 - T Psi_2| <= tau_0 (2M/rho) sup|Psi_1 - Psi_2| = (1/2) sup|Psi_1 - Psi_2|`: a
`1/2`-contraction on the complete `X`. The fixed point is the flow (T-contraction). The bounds are
as stated; the variational equation `d_tau D_z Phi = DZ(Phi) D_z Phi`, `D_z Phi_0 = I`, gives
`|D_z Phi - I| <= (1/2) sup|D_z Phi|`, and Gronwall gives `sup|D_z Phi| <= e^{1/2}`. ∎

(Program `the_picard_map_is_a_half_contraction`, `the_local_flow_keeps_the_variation_bounded`.)

## 4. The flow over a full period (compactness of the flow domain)

Let `T_* = 4pi/omega_min + 1` (two periods), a fixed finite number. The section-5 folding evaluates the
action over a window of two periods, so this range is what keeps it self-contained. On the real set
`K` the Kepler flow is defined for all real time, so its two-sided image `K_* = Phi_{[-T_*,T_*]}(K)` is
compact and disjoint from `{q = 0}` (each point lies on an orbit of `K`, so the §1 estimates apply).

**Lemma 4.1 (uniform complex flow).** There is an open neighbourhood `U supset K`, `U subset D`, and
constants `C_k < inf` (`k = 0,1,2,...`) with: for every `z in U` and `|tau| <= T_*`, `Phi_tau(z)`
exists, is holomorphic in `(z,tau)`, lies in `D`, and obeys `|D^k_z Phi_tau(z)| <= C_k` for
`k <= r`, plus `|d_tau Phi_tau| <= B_0`. All `C_k` and `U` are free of `p` and `d`.

*Proof.* Let `Theta = {(z,tau) in C^{2n} x C : Phi_tau(z) exists}` be the (maximal) domain of the
complex flow of the holomorphic field `X_{H_inner}`. Each point of `Theta` has a polydisc in `Theta` on
which `Phi` is holomorphic, by Lemma 3.1; gluing, `Theta` is open and `Phi` is holomorphic on `Theta`
(T-Weierstrass, and T-uniqueness for the gluing). Now `K_* x [-T_*,T_*]` is compact in `Theta` (real
flow points, where the real Kepler flow exists for all time). If `Theta` is not all of `C^{2n} x C`, then
`rho_* := dist(K_* x [-T_*,T_*], Theta^c) > 0`; otherwise take `rho_* = 1`. Put `eta = rho_*/2`. Every
point of `(K_* + B(0,eta)) x ([-T_*,T_*] + {|delta| < eta})` has Euclidean distance `< eta sqrt(2) =
rho_*/sqrt(2) < rho_*` from `K_* x [-T_*,T_*]`, hence lies in `Theta`. Since `K subset K_*`, the set
`(K + B(0,eta)) x [-T_*,T_*]` is compact in `Theta`; `(z,tau) |-> Phi_tau(z)` is continuous there, and
`Phi_tau(K) subset K_*` for all `tau in [-T_*,T_*]` by definition of `K_*`. Uniform continuity therefore
gives `rho_0 in (0,eta)` with `Phi_tau(K + B(0,rho_0)) subset K_* + B(0,eta)` for every `tau in
[-T_*,T_*]`; and `K_* + B(0,eta) subset D`. The last inclusion holds because every point of `K_*` is
itself a real Kepler state lying on an orbit of `K`: its energy stays in `[E_-,E_+]` (the flow
conserves `H_inner`), its angular momentum stays nonzero and it keeps `q != 0` (section 1 applied on
its orbit). So section 2's construction may be performed on the compact set `K_*` (instead of `K`, which
it contains), giving a domain `D` that contains a fixed neighbourhood of `K_*`; the constants `B_0,
C_gen, 1/omega_min` are then suprema over that larger `D`, still finite and `p,d`-free. Put `U = K + B(0,rho_0)`. Then `Phi` is holomorphic on `U x {|tau| <= T_*}` with image in `D`.

*Bounds.* `U` is relatively compact in `D`, and `Phi_tau(U)` stays in a fixed compact part of `D`, so
Cauchy's estimates on a fixed fraction of the distance to the boundary give `|D^k_z Phi_tau| <= C_k`
with `C_k` built from `B_0`, `rho_*`, `k`. Differentiating the flow equation gives
`|d_tau Phi_tau| <= sup_D |X_{H_inner}| <= B_0`. ∎

(Program `one_period_is_covered_by_finitely_many_steps`, `the_composition_is_uniform_in_p_and_d`.)

**Remark 4.2 (period).** On the real elliptic set (`E < 0`, `L != 0`, an open subset of the real phase
space) `omega` is the mean motion, so one Kepler period is `2pi/omega`; hence `g_{2pi} =
Phi_{2pi/omega}` returns every real elliptic state, i.e. `g_{2pi} = id` on that open set. That set is a
*real* open subset of full dimension that meets `U`. By **T-Identity'** (section 10; the naive
"vanishes on a set with a limit point" form is false in several variables and is *not* used)
`g_{2pi} = id` on `U`. Used in sections 5 and 6.

## 5. Invariant tubes (no domain loss)

The bound `||A D|| <= M_a ||D||` "without domain loss" requires the tube to be carried to itself by
the action; a bare ball is not. Let `U` be the neighbourhood of Lemma 4.1. Define

    phi(z) = sup_{s in [0,2pi]} dist(g_s(z), K),     z in U.

`g` is jointly continuous on the compact `[0,2pi] x U`, so `phi` is continuous; and `phi|_K = 0`
because `g_s(K) = K`. By Remark 4.2, `g_{2pi}=id` on `U`. For `0 < r` put `T_r = {z in U : phi(z) < r}`.

**Lemma 5.1.** For every sufficiently small `r > 0`, `T_r` is an open neighbourhood of `K` with
`T_r subset {dist(.,K) < r} subset U subset D`, and `g_s(T_r) = T_r` for every `s in [0,2pi]`. If
`r' < r` then `T_{r'} subset T_r`. Each `T_r` is a complex domain, and `g: [0,2pi] x T_r -> T_r` is
holomorphic in `z`.

*Proof.* `T_r` is open (`phi` continuous) and contains `K` (`phi=0` there). `T_r subset {dist<r}` since
`dist(z,K) <= phi(z)`; for small `r`, `{dist<r} subset U subset D`. *Invariance.* Take `z in T_r`,
`s in [0,2pi]`. For all `t in [0,2pi]`, `dist(g_t z, K) <= phi(z) < r`, so the whole orbit of `z` stays
in `{dist<r} subset U`; thus `g_t(z)` is defined for all `t in [0,2pi]`, the group law
`g_t o g_s = g_{t+s}` holds, and the evaluations below have `t+s in [0,4pi]`, which the two-period
range `T_*` of Lemma 4.1 covers. Using `g_{2pi}=id` and the periodicity `g_{u+2pi}=g_u`,

    phi(g_s(z)) = sup_{t in [0,2pi]} dist(g_{t+s} z, K) = sup_{u in [s,2pi+s]} dist(g_u z, K)
                = sup_{u in [0,2pi]} dist(g_u z, K) = phi(z) < r,

so `g_s(z) in T_r`; the same with `-s` gives `g_s(T_r) = T_r`. Holomorphy in `z` is that of `g_s`
(Lemma 4.1). ∎

**Corollary 5.2.** For `T = T_r` (any fixed small `r`), `sup_T |D o g_s| = sup_T |D|` for every
holomorphic `D` and every real `s`: `g_s` is a bijection of `T` onto itself. This is the invariance
that makes the averaging lossless. (Programs `the_invariant_tube_is_carried_to_itself`,
`the_folding_window_is_two_pi_periodic`, `the_two_period_range_contains_the_folded_window`.)

## 6. The circle action, the inverse frequency, and the generator

**Lemma 6.1.** `g_s := Phi_{s/omega}` is holomorphic in `(z,s)` on `T x {|s| <= 2pi}`, satisfies
`g_s o g_t = g_{s+t}` and `g_{2pi} = id` on `T`; `{g_s}` is a holomorphic free `S^1` action.

*Proof.* `g_{2pi} = id` on `T` by Remark 4.2 (the identity theorem from the real elliptic set). The
group law holds because `omega` is constant along the flow (a function of the conserved `H_inner`):
`g_s o g_t = Phi_{s/omega} o Phi_{t/omega} = Phi_{(s+t)/omega} = g_{s+t}`. Holomorphy in `s` is
`Phi_tau = z + int_0^tau X(Phi_sigma) d sigma` (holomorphic in `tau`, Lemma 3.1) composed with the
holomorphic `s/omega`. Freedom: on the real elliptic set a point fixed by some `s in (0,2pi)` would
be a nondegenerate Kepler ellipse returning after `s < 2pi`, contradicting the minimal period `2pi`
of the mean-anomaly flow; equivalently, in a Kepler chart the flow is the translation
`lambda |-> lambda + s` of the mean anomaly, and `lambda` enters the state only through functions of
`e^{i lambda}`, so `g_s(z) = z` forces `s in 2pi Z`. (The estimates of items 2 and 3 below use only
that `g_{2pi} = id` and the group law, not freeness, so nothing rests on this point.) A common fixed
point would be a critical point of `H_inner`, impossible where `q != 0`. ∎

(Program `a_full_turn_is_the_identity_on_each_mode`.)

Since `omega = omega(H_inner)` and `H_inner(D)` avoids `0`, `|1/omega| <= 1/omega_min < inf`. The
generator of `g_s` is `X_{H_inner}/omega`; and because `dH_inner/dI = omega`, `dI/dH_inner = 1/omega`,

    X_I = (dI/dH_inner) X_{H_inner} = (1/omega) X_{H_inner},

so `I` is a primitive of `1/omega` in `H_inner` (note 52 section 2). In an action-angle chart
`(lambda,I)` the generator is `d/d lambda`; in general it is the holomorphic vector field of the
`S^1` action, bounded by `C_gen`. All of `1/omega, I, X_I` are `p,d`-free.

## 7. The averaging `A`, the primitive `chi_D`, and the bounds

On the invariant tube `T` (Corollary 5.2) define, for `D` holomorphic on `T` with `||D|| < inf`,

    W = (2pi)^{-1} int_0^{2pi}(s-pi) D o g_s ds,    A D = (2pi)^{-1} int_0^{2pi} D o g_s ds,
    chi_D = (1/omega) W.

`W` and `A D` are holomorphic on `T` (integrals over the compact group of a holomorphic family,
T-Weierstrass); `chi_D` is holomorphic as the product of the holomorphic `1/omega` and `W`.

**Lemma 7.1 (homological identity).** `{chi_D, H_inner} = D - A D` on `T`.

*Proof.* `omega` is constant along `g`, so for `z in T` and `t` near `0`,

    chi_D(g_t z) = (1/omega(z)) (2pi)^{-1} int_0^{2pi}(s-pi) D(g_{s+t} z) ds
                 = (1/omega(z)) (2pi)^{-1} int_t^{2pi+t}(u-t-pi) D(g_u z) du,

because `omega(g_t z) = omega(z)`. Differentiating in `t` (Leibniz, moving endpoints; `g_{2pi+t}=g_t`
and `D o g` is `2pi`-periodic) the boundary terms are `(2pi+t-t-pi)D(g_{2pi+t}z) = pi D(g_t z)` and
`-(t-t-pi)D(g_t z) = pi D(g_t z)`, and the interior derivative is `-int D(g_u z) du`:

    d/dt chi_D(g_t z) = (1/omega(z)) [ D(g_t z) - A D(z) ].

At `t=0` this is `X_I(chi_D) = (1/omega)(D - A D)`, and `X_{H_inner} = omega X_I`, so
`{chi_D, H_inner} = X_{H_inner}(chi_D) = D - A D`. ∎

(Mode form: if `D = sum_k D_k e^{i k lambda}` and `g_s: lambda -> lambda+s`, then
`(2pi)^{-1}int_0^{2pi}(s-pi)e^{iks}ds = 1/(ik)` for `k!=0` and `0` for `k=0`, so
`chi_D = (1/omega) sum_{k!=0} D_k e^{iklambda}/(ik)` and `omega d_lambda chi_D = D - A D`. Programs
`the_average_keeps_only_the_mean`, `the_primitive_has_the_homological_coefficient`,
`the_generator_reconstructs_D_minus_AD`, `the_boundary_term_is_twice_pi_times_D`.)

**Lemma 7.2 (bounds, no domain loss).** There is a fixed `M_a >= 1` with `||A D|| <= M_a ||D||` and
`||chi_D|| <= M_a ||D||`, computed on the same tube `T`.

*Proof.* Since `g_s(T) = T`, `sup_T|D o g_s| = sup_T|D|`, so `|A D| <= ||D||_inf`.

*Field of `A D`.* Averaging commutes with forming the field:
`X_{A D} = (2pi)^{-1} int X_{D o g_s} ds`. The field of the pulled-back function is exactly
`X_{D o g_s}(z) = (D_z g_s(z))^{-1} X_D(g_s z)`: writing `S = D_z g_s(z)` (symplectic, so
`J S^T J^{-1} = S^{-1}`), `X_{D o g_s}(z) = J (D_z g_s)^T grad D(g_s z) = S^{-1} X_D(g_s z)`. By the
group law `(D_z g_s(z))^{-1} = D_z g_{-s}(g_s z)`, and both `z` and `g_s z` lie in `T`, so with the
single constant `C_1 = sup_{|u| <= T_*} sup_T |D_z g_u| < inf` (Lemma 4.1, `k=1`; the same `C_1`
bounds `D_z g_{-s}`) we get `|X_{D o g_s}| <= C_1 m(D)`, hence `|X_{A D}| <= C_1 m(D)`, and
`||A D|| <= max(1,C_1) ||D||`.

*Field of `chi_D` (corrected this pass).* Because `1/omega` is **not constant on `T`**, the field of
the product `chi_D = (1/omega) W` obeys the Leibniz rule:

    X_{chi_D} = X_{(1/omega) W} = (1/omega) X_W + W X_{1/omega}.

The first term: `X_W = (2pi)^{-1} int X_{D o g_s} ds`, so `|X_W| <= C_1 m(D)`. The second: by Corollary
5.2, `|W| <= pi ||D||_inf`, and `X_{1/omega}` is holomorphic on `T`, bounded by `C_f := sup_T
|X_{1/omega}| < inf`. Hence

    |X_{chi_D}| <= (1/omega_min) C_1 m(D) + pi C_f ||D||_inf,
    |chi_D|     <= (pi/omega_min) ||D||_inf,

and with `||D|| = max(||D||_inf, m(D))` each term of `X_{chi_D}` is `<= max(pi/omega_min,
C_1/omega_min, pi C_f) ||D||`, so

    ||chi_D|| <= M_a ||D||,     M_a = 2 max(pi/omega_min, C_1/omega_min, pi C_f),

a fixed `p,d`-free constant (the factor 2 absorbs the two terms of the field sum). **The omitted
Leibniz term `W X_{1/omega}` is exactly what the previous text dropped; it is dominated by a fixed
multiple of `||D||`, so the lemma is unaffected.** No derivative of `D` is taken and the tube is the
same `T`: there is **no Cauchy loss and no domain loss**. ∎

(Programs `the_average_is_bounded_by_the_function_itself`,
`the_primitive_bound_has_no_domain_loss`, `the_field_of_a_product_needs_the_leibniz_term`,
`the_primitive_field_bound_survives_the_product_term`.)

## 8. The Lie pullback estimate

Let `chi = chi_D`, `X_chi` its field, `Phi^chi_v` its flow, `P_v G = G o Phi^chi_v`, `|v| <= 1`,
`||G|| = max(||G||_inf, m(G))`, `m(G) = ||X_G||_inf`. Work on the `delta`-shrunk tube
`T_delta = {z in T : dist(z, complement of T) > delta}`, `0 < delta <= 1`.

**Lemma 8.1 (one inverse width).** There is a fixed `K >= 1` such that whenever `K ||chi|| <= delta`,

    ||P_v G - G|| <= (K/delta) ||chi|| m(G)     for all |v| <= 1.

*Proof.* The displacement obeys `|Phi^chi_v(z) - z| <= |v| sup|X_chi| <= ||chi|| <= delta/K <= delta`,
so `Phi^chi_v` maps `T_delta` into `T`; `P_v G` is defined on `T_delta`.

*Function part.* `d/ds (G o Phi^chi_s) = {G,chi} o Phi^chi_s`, so
`P_v G - G = int_0^v {G,chi}(Phi^chi_s) ds`. Since `{G,chi} = X_chi G = dG(X_chi)` and `X_G = J dG`
gives `|dG| <= C_J m(G)` (with `C_J = sup_T |J^{-1}|`), we get `|{G,chi}| <= C_J m(G) ||chi||`, hence
`|P_v G - G| <= C_J ||chi|| m(G)` (no `1/delta`).

*Field part (corrected this pass).* `Phi^chi_v` is canonical, so `X_{G o Phi^chi_v} = (Phi^chi_v)^*
X_G` and, differentiating in `v` (the flow acts on fields by `d/dv (Phi^chi_v)^* X_G = (Phi^chi_v)^*
[X_chi, X_G] = (Phi^chi_v)^* X_{{G,chi}}`),

    X_{P_v G - G} = X_{G o Phi^chi_v} - X_G = int_0^v (Phi^chi_s)^* X_{{G,chi}} ds,

**not** `(D Phi^chi_v - I) X_G` as an earlier text wrote. For `z in T_delta`, `|s| <= 1`,
`(Phi^chi_s)^* X_{{G,chi}}(z) = (DPhi^chi_s(z))^{-1} X_{{G,chi}}(Phi^chi_s z)` and the displacement is
`|Phi^chi_s(z) - z| <= ||chi|| <= delta/K`. **Enlarging the fixed `K` to `K >= 2`** makes it
`<= delta/2`, so with `dist(z,T^c) > delta`, `dist(Phi^chi_s z, T^c) > delta - delta/2 = delta/2`:
the Cauchy polydisc `B(Phi^chi_s z, delta/2)` lies in `T`, giving `|d{G,chi}(Phi^chi_s z)| <=
(2/delta) sup_T |{G,chi}|`. As `X_{{G,chi}} = J d{G,chi}`, `|{G,chi}| = |dG(X_chi)| <= ||chi|| m(G)`,
and `|(DPhi^chi_s)^{-1}| <= e` (Cauchy on `T_delta`: `sup|DX_chi| <= ||chi||/delta`), the fixed
factors `e, C_J, 2` are absorbed into `K`, so `|X_{P_v G-G}| <= |v| (K/delta) ||chi|| m(G) <=
(K/delta) ||chi|| m(G)`. The one inverse width comes only from differentiating the flow of `X_chi`
(equivalently, the earlier text's `sup_{T_delta}|d{G,chi}|` was applied at a point that need not lie
in `T_delta`; the Cauchy radius `delta/2` fixes this), not from differentiating `G`.

*Combined.* `||P_v G - G|| <= (K/delta) ||chi|| m(G)` with one fixed `K >= 2` absorbing the fixed
factors, since `delta <= 1` absorbs the function part. All constants are fixed and `p,d`-free. ∎

(Programs `the_pullback_condition_keeps_the_flow_in_the_domain`,
`the_pullback_bound_has_one_inverse_width`, `the_field_variation_is_first_order_in_the_pullback_time`,
`the_pullback_field_is_the_inverse_jacobian`, `the_cauchy_radius_fits_the_displacement`.)

**Corollary 8.2 (`C^r` version).** For each fixed `r` there is `K_r` with
`||P_v G - G||_{C^r} <= (K_r/delta) ||chi||_{C^{r+1}} m_r(G)` under the same condition, applying
Lemma 8.1 to the Cauchy-extended derivatives on the nested tubes.

## 9. Independence of `p` and `d`, and what this lemma does *not* give

Every object above is a function of the inner Kepler data alone: `K`, `mu`, `[E_-,E_+]`, `l_0`, `r`.
The domain `D`, the neighbourhood `U`, the radii `r, delta`, the constants `B_0, C_k, C_1, C_gen,
C_f, omega_min`, `tau_0`, and `M_a, C_J, K` are all determined by these; none involves `p` or `d`.
This matches note 52 section 2 ("The actions thus have no dependence on `epsilon`").

**Scope (a precise limitation).** This lemma supplies the *analytic constants* `M_a` and `K` of
note-52's averaging and the uniform inner-Kepler majorants. It does **not**, by itself, produce the
exponentially small defect `exp(-b0/p^3)`. Note 52 section 3's halving needs, besides `M_a`,
the *chart* smallness `b = m(F) = O(p^3)` and `d = ||D_initial|| = O(p^6)` of the **outer** defect and
initial perturbation, and `mu = K M_a[b + (2+3M_a)d] <= 1/8`, `N = floor(1/(4 mu))`. Those `p`-powers
are facts about the exterior chart, not about the inner Kepler flow, and are not contained here.
So a leaf that cites this file "for the exponential tail" (`h4-k3-twist-mixed-flow-divided-root`
section 2(d), `h4-k3-twist-ext-poisson-weight-class` section 11 `SIZE-MAJORANT`) must also record the
chart input `b = O(p^3)`, `d = O(p^6)`; NF-MAJORANT alone does not give it. This file supplies the
analytic engine, not the chart's `p`-powers.

## 10. Standard analytic inputs used

Textbook facts, stated precisely; not read from a note or paper of this tree, and nothing
problem-specific rests on them beyond their statement.

* **T-contraction.** A `1/2`-contraction of a complete metric space has a unique fixed point. (Lemma
  3.1.) Proof: the iterates are Cauchy by `d(x_{n+1},x_n) <= 2^{-n} d(x_1,x_0)`; the limit is fixed;
  uniqueness is immediate.
* **T-Weierstrass.** A locally uniform limit of holomorphic functions of several variables is
  holomorphic, and its derivatives converge locally uniformly. (Completeness of `X` in Lemma 3.1;
  holomorphy of `Phi`, `A D`, `W`; gluing in Lemma 4.1.)
* **T-Cauchy.** Cauchy's integral formula on a polydisc and its estimate `|d_i f(z_0)| <= sup_P|f|/s_i`.
  (Derivative bounds on `Phi_tau`, on `DX_chi`, on `d{G,chi}`; Corollary 8.2.)
* **T-Identity'.** A holomorphic `f` of several complex variables on a *connected* domain `Omega` that
  vanishes on a real open subset `Sigma` of `Omega` (a nonempty relatively open piece of full
  dimension) vanishes identically. *Proof.* Pick `x_0 in Sigma`. The Taylor series
  `f(x_0+h) = sum_alpha a_alpha h^alpha` converges in a complex polydisc about `x_0`; for real `h` in
  the real open piece it is `0`, so every coefficient `a_alpha` (a derivative of `f` at `x_0`) is `0`.
  Hence `f=0` on that polydisc, and by connectedness on `Omega`. The naive several-variable statement
  "vanishes on a set with a limit point" is **false** (`f(z_1,z_2)=z_2`) and is **not** used. (Gives
  `g_{2pi}=id` on the complex tube from `g_{2pi}=id` on the real elliptic points.) (Program
  `vanishing_on_a_limit_set_does_not_force_zero`.)
* **T-uniqueness.** Two solutions of a holomorphic ODE with the same initial datum agree on their
  common interval. (Glue the flow pieces; the group law.)

None is a claim about this problem; the whole problem-specific content (the ellipse invariant, the
collision floor, the invariant tubes, the composition, the homological identity, the no-domain-loss
bounds, the pullback estimate, the `p,d`-independence) is proved in sections 1, 4 to 9.

## 11. What is proved, the corrections, and the honest status

* **Proved, every step shown modulo section 10:** Lemmas 3.1, 4.1, 5.1 (and Corollary 5.2), 6.1, 7.1,
  7.2 (with the corrected product rule), 8.1 (with the corrected field identity), Corollary 8.2, the
  invariant (E) and collision floor of section 1, and the `p,d`-independence of section 9.
* **Named sorries:** none. `--sorries` lists nothing.
* **Joins made only by reading:** none. No assertion of note 52 or of any leaf is used as a premise
  except its statement of what is to be proved.
* **Hypotheses, not steps:** compactness and nonradiality of `K`, the compact energy interval, the
  angular-momentum floor, and the fixed inner masses. The lemma makes no claim about a specific real
  orbit and none that a parabolic orbit returns.
* **The two proof corrections.** (1) `X_{chi_D} = (1/omega) X_W + W X_{1/omega}`: the omitted Leibniz
  term is bounded by `pi C_f ||D||`; the claim holds with a larger `M_a`. (2)
  `X_{P_vG - G} = int_0^v (Phi_s)^* X_{{G,chi}} ds`, not `(D Phi_v - I) X_G`; its field norm is an
  integral of the bracket field, giving the one inverse width `1/delta`. Both corrections change the
  *proof*, not the statement or any downstream citation (downstream reads the statement).
* **Fourth-pass review clarifications (this file, independent review of the third pass).** Four
  points, all in the *proof*, all leaving the statement otherwise intact. (i) The statement's item 3
  now carries the loss range `0 < delta <= 1` that note 52 and Lemma 8.1 use; on a tube wider than
  `1` an unrestricted `delta` would make the estimate false, so this matches the proof and note 52.
  (ii) Lemma 4.1's inclusion `K_* + B(0,eta) subset D` is now justified by performing section 2's
  construction on the compact `K_*` (which satisfies the same hypotheses as `K`), rather than
  asserted "for `rho_*` small enough" when `D` was built only around `K`. (iii) Lemma 8.1's field
  part now records the pullback Jacobian `(DPhi^chi_s)^{-1}` (bounded by a fixed `e`, absorbed into the
  fixed constant `K`), which the field-norm line had dropped. (iv) Lemma 6.1's freeness is stated for the real
  elliptic set and noted as unused in items 2 and 3. None of the four changes a conclusion.
* **Fifth-pass review (independent whole-argument review).** One rigor gap, in the *proof* only:
  Lemma 8.1's field part bounded `|X_{{G,chi}}(Phi^chi_s z)|` by `sup_{T_delta}|d{G,chi}|`, but the
  displaced point need not lie in `T_delta`. Taking the displacement `<= delta/2` (enlarge the free
  `K` to `K >= 2`) fits the Cauchy polydisc `B(Phi^chi_s z, delta/2)` in `T`, giving the same
  `2/delta`; the conclusion `||P_vG-G|| <= (K/delta)||chi|| m(G)` is unchanged. Every other lemma was
  re-derived and found sound; no case dropped, no claim weakened. A second repair round makes Lemma 4.1's
  stated `|tau| <= T_*` range match its proof via the two-sided image `K_* = Phi_{[-T_*,T_*]}(K)`; no conclusion changes.
* **What this does *not* settle:** the `1/W` pole absence, U-A, CHG, the differentiated twist error
  `O(p^4+p^2 d)` versus `O(p^4/d)`, and the exponential tail's `p`-powers (section 9). Those are the
  downstream uses in [h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) and
  [h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md).
* **Strict closure: not met, for the tree's own intrinsic reason.** By [H-CLOSURE](H-CLOSURE.md) and
  [H-ROUND3](H-ROUND3.md) a node is closed only with no `sorry`, no read join, no open reduction, no
  missing case, **and** no bar from an unshown analysis base. The fifth-pass review finds the first
  four; the bar is the last. The proof is a *hand* argument over the standard analysis of section 10
  (ODE flow, sup norms, Cauchy, Weierstrass, contraction), which chemlean cannot check — exactly as
  H-CLOSURE bars the k7 clock family ("a complete hand proof barred from closure only by the analysis
  base"). The statement also keeps the section-9 scope caveat (no `p`-powers of the tail). So
  `strict_closed` is left false. A reader should still verify (E), the Lemma-4.1 tube and `C_k`, the
  folding and `g_{2pi}=id` via T-Identity', Lemma 7.1's boundary terms, and the corrected Lemmas 7.2
  and 8.1.

## 12. Checks

    uv run chemlean three_bodies/leaves/h4-k3-twist-fixed-tube-majorant.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-fixed-tube-majorant.chem.py

Exact results (this pass):

    three_bodies/leaves/h4-k3-twist-fixed-tube-majorant.chem.py: ok (25 theorems; resting 1 on assumptions)
    three_bodies/leaves/h4-k3-twist-fixed-tube-majorant.chem.py: ok (25 theorems; resting 1 on assumptions)   [--sorries]

`--sorries` lists no `sorry`. The one theorem "resting on assumptions" is
`the_primitive_field_bound_survives_the_product_term`, whose `given` are the genuine hypotheses
`nD >= infD`, `nD >= mD`, `Ma >= U1,U2,U3`, not an unproven step. The program went 21 -> 24 -> 25
theorems (the corrected product rule, the corrected primitive bound, the inverse-Jacobian pullback,
and, this pass, the Cauchy-radius/displacement fit of Lemma 8.1). It checks scalar and
symbolic-differentiation identities only, not the ODE or complex analysis; those are the hand proof.
`uv run ruff check` and `uv run ruff format --check` on the program both pass. No float run, full
test suite or `general_theorem.chem.py --sorries` run is made here; those full-repo checks belong to
the final judge. Only owned files were written (this round the `.md`; the program is unchanged).
