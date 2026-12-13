# b4-m1-margin-c4-corrected-planar-reduction

Group `m1-margin`. Residual ids **m1-margin-r31** (the corrected planar excursion/return map on the
full 4D section, with the compact-phase jump), **m1-margin-r32** (the dressed-margin residual
`I - g` and its summation), **m1-margin-r33** (sublemma 1, the averaging/AV for the third moment,
and the octupole `S^-5/2` term). Serves node M1 of [LEAF_B.md](../../LEAF_B.md) outside H, planar
and equal-inner-mass cases. Program:
[b4-m1-margin-c4-corrected-planar-reduction.chem.py](b4-m1-margin-c4-corrected-planar-reduction.chem.py).

**Status: reduced. `strict_closed = false`.** The three source leaves named in the task are
refuted or reduced as posed (`r2-g2-m1-planar-slow-reduction` refuted on the dimension and the
box; `r2-g2-m1-energy-adiabatic-defect` refuted on the sign and the telescoping;
`r2-g2-m1-leg-is-secular-flow` refuted on the `S^-3` error and the flow composition). This leaf
attacks the **corrected** statements. New in this pass:

1. **`A6` makes `L~` a first integral of the planar three-body flow on the box** (Theorem F), a hand
   deduction modulo J-NOINT, not a bookkeeping fact. This is the sharpened form of the obstruction:
   the KAM route to M1 needs a *third conservation law*, and the leaf's own tools (Moser, Lemma NS)
   show the local data do not give one.
2. **Conditional on `A6`**, the per-trip action change has bounded Birkhoff sums `<= 2 c1 S^-3`
   (Theorem B) and **vanishing Cesaro mean** (Theorem Z). Pointwise `|kappa_n| = O(S^-3)` does
   *not* suffice; the bounded-sum (coboundary) form is strictly stronger.
3. **The `S^-9/2` residual has two sources of one order** (Theorem S9): a boundary source, hand-argued
   to telescope, and a second-order secular source whose telescoping is **not shown** (J-SEC9, open).
   So the "the residual is a boundary difference" strengthening is **not established**, and the
   fallback `N S^-9/2` stands (proved independently).
4. **The order-N normal form is asymptotic, not convergent** (Theorem Asym), so truncating it
   produces no exact integral.

**Still open:** `A6` (not supplied, not refuted), whether the secular part of the residual telescopes
(J-SEC9), the exact exponent `S-remexp`, sublemma 1 (the AV corrector for the third moment), and the
compact phase `C` (node S2).

## 0. Verdict in one place

| Piece | Result | Where |
| --- | --- | --- |
| Excursion map `P` on `Sigma_S`, error `S^-3(N+1)/2` | proved mod J-OC/J-Poi/J-SEC/J-REV | §2 |
| Compact-phase jump `kappa = Delta_C L` | exact identity; `O(1)` bound; `A6 => O(S^-3)` | §3 |
| `A6` | **open, not refuted**; a flow integral by **hand deduction mod J-NOINT**; the precise obstruction | §3 |
| `A6 =>` bounded Birkhoff sums / Cesaro `0` | **conditional on the open `A6`**; the arithmetic is checked (new) | §3 |
| First-order `S^-3` drift = coboundary `g_E - g_L` | **proved** (Lie series, hand) | §4 |
| Residual `r_n`: boundary + secular sources | exponent identity checked; boundary half hand-argued to telescope, secular half **not shown to**; strengthening **unestablished**; fallback `N S^-9/2` | §4 |
| Sublemma 1: AV third moment, octupole `S^-5/2` | exact parts proved; AV corrector **conditional** | §5 |
| Leg remainder `12 M0 alpha beta r^2/(theta R)^4` | impulse `O(S^-5/2)`; outer-leg relative `O(S^-2)` | §6 |

## 1. Setting, and joins made by reading

Planar, `G = 1`. Masses `m_i, m_j, m_k`, `kap = m_i + m_j`, `mu = m_k`, `M0 = kap + mu`,
`m_red = m_i m_j/kap`, `mu_o = kap mu/M0`, `alpha = m_j/kap`, `beta = m_i/kap`. Pair
`q = x_j - x_i`, `r = |q|`, `u = q'`; far body `Y = x_k - c_{ij}`, `R = |Y|`, `N = Y/R`. `J` and
`E = H` are the exact first integrals. `I = |u|^2/2 - kap/r` is the pair Kepler energy,
`L = m_red sqrt(kap a)`, `a = kap/(2|I|)`, `n(L) = dH_K/dL` the pair mean motion. Margin
`u_turn = I - E`. Section `R = S`; `Sigma^+ / Sigma^-` its `R' > 0 / R' < 0` halves. Box `(K)`:
`I` in a compact subset of `(-inf, 0)`, `e` in `[e_-, e_+]` inside `(0, 1)`, `G > 0`,
`c = S R'^2` in `[c_-, c_+]` with `0 < c_- <= c_+ < M0`, and `S >= S_0`.

Joins made by reading (no program checks them). **J-OC** the Lie-series order count with Cauchy
estimates, constants independent of `S`; **J-Mey** Meyer-Marsden reduction by `SO(2)`; **J-Poi**
a Poincare map preserves the induced form; **J-SEC** the transport between the true and
normal-form sections; **J-REV** the normal form commutes with the reversing symmetry; **J-E** the
dressed-margin identity; **J-AV** Lemma AV for `q^(tensor k)`, `k = 2, 3`; **J-LEG** the assembly
of the leg residual; **J-NOINT** the flow-extension of a return-map integral is invariant (goes
with **J-Poi**, textbook); **J-SEC9** whether the secular source of the `S^-9/2` residual,
`integral (D_z<W_k> . F) dt`, reduces to a function of the endpoint state (the negative claim that
it does not is **not proved**; this is a hand join, §4); **S-remexp** the precise exponent of the
leg-remainder effect on the pair (§6, a hand join). Sources: [r2-g2-m1-planar-slow-reduction](r2-g2-m1-planar-slow-reduction.md),
[r2-g2-m1-energy-adiabatic-defect](r2-g2-m1-energy-adiabatic-defect.md),
[r2-g2-m1-leg-is-secular-flow](r2-g2-m1-leg-is-secular-flow.md),
[r2-g2-m1-assembly-with-s2-interface](r2-g2-m1-assembly-with-s2-interface.md),
[b4-m1-margin-positive-06-planar-a6](b4-m1-margin-positive-06-planar-a6.md),
[r2-g2-m1-moser-trapping-planar](r2-g2-m1-moser-trapping-planar.md),
[m1o-reentry-same-pair-gap-floor](m1o-reentry-same-pair-gap-floor.md) are **read**. GMPS, Herman,
Moser, Poeschel, Neishtadt, Arnold, Poincare, Bruns are **quoted from the leaves, not read here**;
nothing below rests on them beyond the named `sorry`s. No float is used in any claim.

## 2. Part (i): the corrected excursion map on the 4D section

**Dimension (J-Mey, read).** After fixing `J`, dividing by rotations, fixing `E` and cutting by
`R = S`, the section `Sigma_S` is **4-dimensional**, with coordinates `(L, l, G, g')`,
`g' = arg A - arg Y`, form `omega_2 = dL ^ dl + dG ^ dg'`. The statement "a 2-dimensional `(G, g)`
annulus" is false in dimension (F1 of the planar leaf). Checked: `T_section_is_four_dimensional`.

**Box (K) correction (F2).** At `R = S`, `S (m_red I - E)` is bounded as `S` grows, so the
hypothesis "`u >= u_min > 0`" has no members for large `S`; it is replaced by
`c_- <= S R'^2 <= c_+ < M0`.

**Theorem M (corrected excursion map; proved mod J-OC, J-Poi, J-SEC, J-REV).** Assume `(K)`, fix
`N >= 1`. There are `S_N, C_N` (masses and box only) so that for `S >= S_N`:

1. a symplectic `psi_N` of the reduced space with `|psi_N - id| <= C_N S^-3`, carrying `H` to
   `H_K(L) + K_N + Rem_N` with `K_N` independent of `l` and `|Rem_N|_{C^1} <= C_N S^{-3-3N/2}`;
2. the true excursion map `P: Sigma^+ -> Sigma^-` equals
   `psi_N^-1 o (Phi_{N,L}, (L,l) -> (L, l + Omega_N)) o psi_N` up to `O(S^{-3(N+1)/2})` in `C^1`,
   where `Phi_{N,L}` is the **exactly** area-preserving Poincare map of `K_N` at fixed `L`;
3. `P` is **exactly reversible**: `rho P rho = P^-1`, `rho(L,l,G,g') = (L,-l,G,-g')`.

*Exponent count (J-OC).* Generators are `eps, eps delta, ..., eps delta^{N-1}` with `eps = S^-3`,
`delta = S^{-3/2}`; so `|psi_N - id| <= C eps = C S^-3` and the oscillatory remainder is
`eps delta^N = S^{-3-3N/2}`. The trip lasts `T <= C S^{3/2} = C/delta`, so its effect on a slow
variable is `T eps delta^N = eps delta^{N-1} = S^{-3(N+1)/2}`. At `N = 0` this is the `S^{-3/2}`
drift of `(G,g')`; at `N = 1` it is `S^-3`, the generator drift of `I`. The program checks the
identity at `N = 0,1,2` and in general (`T_excursion_map_error_exponent`). The true return
`F = C P` is **not** reduced: `C` is the compact-phase map of §3. ∎

## 3. Part (ii): the compact-phase jump, and the precise obstruction `A6`

`C: Sigma^- -> Sigma^+` is the inbound-to-next-outbound crossing map through the compact phase
`R < S` (same pair nearest). Write `kappa(x) = L(C(P(x))) - L(P(x))`.

**Exact identity (m1o §2, read).** Over the compact phase, by the exact `I'` identity
`m_red I' = d_t W2 - (grad_Y W2).Y'` (no averaging),
`m_red kappa_I = [W2] - integral_compact (grad_Y W2).Y' dt`, the bracket over the two crossings.
With `L = m_red sqrt(kap a)`, `a = kap/(2|I|)`, `kappa = (dL/dI) kappa_I + O(kappa_I^2)`.

**Theorem Kappa (proved).** Assume `(K)` and that the orbit stays in `(K)` for all trips. Then
`|kappa_n| <= K_comp(masses, E, J)` for every `n`, independent of `S`. The compact passage is
**not** `O(S^-3)`-close to the identity: the tide at an `O(1)` pericentre is of order `1`, not
`S^-3`. *Proof.* On the compact phase `R <= S` and the gaps are `>= d`; by energy conservation `E`
and the pair bound `I < 0`, both `I` and the outer energy are bounded, so `L` runs in a compact
interval; compactness bounds the right side. ∎ This is an **upper bound only**; whether the jump
is genuinely `Theta(1)` (i.e. nonzero) is not decided here.

**`A6` (exact second integral; assembly §4).** There is a continuous `L~` on `Sigma_S` with
`sup |L~ - L| <= c_1 S^-3`, kept by **both** `P` and `C`; each regular level `Sigma_c = {L~ = c}`
is homeomorphic to `T^2 x [G_1, G_2]` with coordinates `(l, g', G)`.

**Theorem F (`A6` makes `L~` a flow integral; hand deduction mod J-NOINT; new).** `A6` implies that
the flow-extension of `L~` (its value at the section crossing of a flow point) is a continuous
first integral of the planar three-body flow on the box, and that `L` is pinned to within
`2 c_1 S^-3` along every orbit.
*Proof.* `A6` keeps `L~` under `F = C o P`, hence under every return `F^n`. Let `x_n = F^n x`,
`L_n = L(x_n)`, `s_n = L~(x_n) - L_n`. Then `L~ = L + s` is constant along the orbit, so
`L_n - L_0 = -(s_n - s_0)` and `|L_n - L_0| <= 2 sup|s| <= 2 c_1 S^-3` (Theorem B below). Extend
`L~` along the flow by `L~flow(y) := L~(pi y)`, where `pi y` is the nearest crossing of `Sigma_S`
to `y` along its orbit. Moving `y` along the flow either keeps `pi y` fixed or advances it to
`F(pi y)` at a crossing; in the second case `L~(F(pi y)) = L~(pi y)` by hypothesis, so `L~flow` is
unchanged across the crossing. Hence `L~flow` is invariant under the flow, and it is continuous
because `pi` and the first-return time are continuous on the box (J-Poi/J-NOINT, textbook). ∎ The
flow-extension is this hand join (`J-NOINT`); the program checks only the telescoping and the
pinning on an exact chain (`T_A6_is_a_flow_integral`), not the flow-extension.

**Theorem B (conditional: `A6 =>` bounded Birkhoff sums; new).** Under `A6`, with
`D_n = L(F x_n) - L(x_n)`, `sum_{n<N} D_n = L_N - L_0 = -(s_N - s_0)`, so
`|sum_{n<N} D_n| <= 2 c_1 S^-3` for every `N`. Pointwise `|D_n| = O(S^-3)` would give only
`O(N S^-3)`; the uniform bound is strictly stronger. Checked (`T_A6_bounded_birkhoff_sums`).

**Theorem Z (conditional: `A6 =>` vanishing Cesaro mean; new).** With `A6`,
`|(1/N) sum_{n<N} D_n| <= 2 c_1 S^-3 / N -> 0`. So `A6` demands a **hidden cancellation** of the
per-trip action change, i.e. of the strong-tide compact passage, on average along every orbit.
Checked (`T_A6_cesaro_mean_vanishes`).

**Theorem N (necessity; conditional on the open `A6`, with J-E; proved).** Under `A6`,
`|kappa_n| <= (2 c_1 + C_P) S^-3`, where
`C_P S^-3` bounds the excursion drift `|L(P(x)) - L(x)|`. *Proof.* `L~ = L + s`, `sup|s| <= c_1
S^-3`. `F = C P` keeps `L~`, so `L(Fx) - L(x) = -(s(Fx) - s(x))`, `|Delta_F L| <= 2 c_1 S^-3`.
Split `Delta_F L = kappa_n + rho_n` with `|rho_n| <= C_P S^-3`. ∎ (Program `T_A6_necessity`.)

**The precise obstruction.** By Theorem F the route of [b4-m1-margin-positive-06-planar-a6](b4-m1-margin-positive-06-planar-a6.md)
§5 (Theorem C) and [r2-g2-m1-assembly-with-s2-interface](r2-g2-m1-assembly-with-s2-interface.md) §4
closes M1 **only if a third conservation law of the planar three-body problem exists on the box**,
`O(S^-3)`-close to the pair action. That is a strictly stronger statement than the M1 margin, and
it cannot come from the data at hand:

* not from `E` and `J` (the two known integrals, already used to reduce);
* not from reversibility (assembly §2.2, moser leaf §9);
* not from exact symplecticity, smallness `O(S^-3)`, twist-nondegeneracy or reversibility — the
  Moser counterexample (moser leaf Theorem 1, read by way of the positive-06 leaf) is exactly the
  map class of Theorem M and has **no** conserved quantity close to the limit;
* not from KAM tori — Lemma NS (assembly §3, read) shows non-resonant invariant 2-tori do not
  separate the 4D section, so tori trap no open set of launches.

**Sharp necessary form.** A continuous invariant of the reduced dynamics is constant on each orbit
closure. So `A6` **requires** that the orbit closure of the launch lie in a level set of a continuous
invariant `O(S^-3)`-close to `L` (equivalently, `L` varies by at most `2 c_1 S^-3` on the closure);
in particular `A6` **fails** at every launch whose reduced orbit
is topologically transitive on a connected set where `L` is non-constant. Whether any M1-box launch
has a transitive closure is open (it is the same question as whether the GMPS
horseshoe reaches the box, node O / c4). Thus `A6` is **open, not refuted**: no leaf supplies a
third integral, and non-integrability of the *reduced* map is not proved either (Poincare-Bruns, a
**quoted, unread** classical fact, rules out new *analytic* integrals of the *full flow* only, and
does not apply to a `C^0` integral of a discrete reduced map). What this leaf supplies is the
flow-integral implication (Theorem F, by hand mod J-NOINT), the two forced cancellations (B, Z,
conditional on `A6`), the sharp necessary form, and the `A6 => O(S^-3)` necessity (Theorem N).

## 4. Part (iii): the dressed margin, the coboundary, and the two sources of the residual

**Dressed margin (J-E, read).** With `g = W2 - <W2>` (the oscillatory part of the tide, `<.>` the
mean over the pair's mean anomaly) and `Ibar = I - g`: on one outer leg `|Ibar(E) - Ibar(L)| <=
C S^-9/2`. At re-entries, with `u = I - E`,

    u_N - u_0 = (g_N - g_0) + sum_{n<N} kappa_n + sum_{n<N} r_n,   |g_n| <= C S^-3,  |r_n| <= C S^-9/2.

The bound `|r_n| <= C S^-9/2` is J-LEG (energy leaf Theorem 1) for the outer leg treated as a
Kepler conic; §6 explains why it is not established here for the true non-Kepler motion.

**The first-order `S^-3` drift is the coboundary `g_E - g_L` (proved).** Write `delta H = -m_red W2`.
Since `L' = {H, L} = -d_l H`, and `H = H_K(L) + H_out + delta H` with `H_K, H_out` independent of
`l`,

    L' = m_red d_l W2 = m_red d_l g.

`n = dH_K/dL = m_red dI/dL` is bounded away from `0` on the box, and `l' = n(L) + O(S^-3)` along
the leg, so with `dt = dl/(n + O(S^-3))`,

    Delta L = (m_red/n) [g]_L^E + O(S^-9/2),    Delta I = (n/m_red) Delta L = g_E - g_L + O(S^-9/2).

This is the coboundary claim; the `O(S^-9/2)` is the residual `r_n` below. The program checks
`dI/dL = n/m_red` and the rearrangement (`T_coboundary_first_order_drift`, `T_dL_dI_consistency`).

**Two sources of `S^-9/2` (S9; exponent identity checked, telescoping split open).** The residual
order `S^-9/2` is produced by two distinct terms of one order (energy leaf §3, "why the two scales
agree"): the boundary / non-adiabatic source `eps delta = S^-3 S^-3/2 = S^-9/2` and the second-order
secular source `eps^2 T = S^-6 S^3/2 = S^-9/2` (because `eps T = delta`). The exponent identity is
checked (`T_two_sources_of_S_minus_9_over_2`); the rest is a hand argument, **not** machine-checked.
The **boundary source** has the shape `[w G]` at the two leg ends, exactly the coboundary
`g2_E - g2_L` of the proposed order-2 dressing, so it is *argued by hand* to telescope. The
**secular source** is `integral (D_z<W_k> . F) dt`, the slow drift of the averaged tide along the
leg. No argument here reduces it to a function of the endpoint state, and **whether it telescopes is
open** (hand join J-SEC9). Hence the strengthening
`higher_order_averaging_gives_leg_residual_as_a_boundary_difference` is **not established**: one of
its two halves is a hand coboundary, the other is not shown to be one. An earlier phrasing said the
strengthening holds "at best partial", which asserts that the secular half does **not** telescope;
that is a negative claim this leaf does not prove. So the honest resolution of the task's "show it
is a boundary difference **or** bound `N S^-9/2`" is that only the **second** branch is proved.
This does not affect the fallback below, which is proved independently.

**The fallback diverges (proved).** Each leg spends time of order `S^{3/2}` in `S <= R <= 2S`
whatever its peak, so `integral R^-6 dt >= c S^-9/2` with `c` independent of the peak, and `N`
legs give `N c S^-9/2`. The sum **diverges** (`T_residual_sum_is_linear_in_N`). So the residual
route does not close M1 without either the full order-2 boundary difference or the compact-phase
control.

**The normal form is asymptotic (Theorem Asym; new).** Theorem M gives, for each `N`, a remainder
`Rem_N` of size `eps delta^N = S^{-3-3N/2}`, which tends to `0` as `N` grows but never vanishes.
The non-autonomous leg has no convergent normal form: truncating at any finite `N` leaves a
nonzero remainder, and the order-2 form `(1)` with its `Y(t)` dependence is not written out. Hence
the order-2 "boundary difference" cannot be produced by truncating the series; a genuine integral
needs convergence, which is exactly what `A6` (Theorem F) demands. Checked
(`T_nonautonomous_normal_form_is_asymptotic`).

**What this gives M1.** The first-order drift is harmless (bounded by `2G = O(S^-3)` uniformly in
`N`). The whole remaining uncertainty is `kappa_n` (compact phase, §3) plus the residual's secular
half. This is the sharpened `m1o-no-summable-shortcut`: the abstract divergent member `d_n = -C/x_n`
is **not** realised by the outer legs at first order; it must come from the compact phase or from
the residual's secular half (whether that half can even telescope is open, J-SEC9).

## 5. Part (iv): sublemma 1, the AV third moment, and the octupole `S^-5/2`

**Legendre coefficient (proved).** `1/|Y - c q| = sum_k (c r)^k P_k(cos g)/R^{k+1}`. The degree-`k`
part of `W = mu[1/(beta|Y - beta q|) + 1/(alpha|Y + alpha q|)]` is
`W_k = mu r^k R^{-(k+1)} P_k(cos g)(beta^{k-1} + (-1)^k alpha^{k-1})`. With `alpha + beta = 1`:
`k = 1` gives `0`, `k = 2` gives `1`, `k = 3` gives `beta^2 - alpha^2 = beta - alpha` (zero iff
`m_i = m_j`), `k = 4` gives `beta^3 + alpha^3 = 1 - 3 alpha beta > 0`. Checked exactly
(`T_octupole_weight_is_mass_asymmetry`).

**Mean torque (grid checks only; the symbolic derivation is in the leg leaf).** The `z`-part of
`q x grad_q W_3` averaged over the Kepler orbit is
`<q x grad W_3>_z = mu (beta - alpha)(15/16) a^3 e (35 e^2 sin^2 th - 27 e^2 - 1) sin th`, not
identically zero. The program re-checks it (`T_octupole_mean_torque_formula`), and the quadrupole
value `(15/2) a^2 e^2 cos th sin th` (`T_quadrupole_mean_torque_formula`). These are checks on six
values of `e` and three directions, **evidence only**: they do not prove the polynomial identity in
`e`, which is derived symbolically in `r2-g2-m1-leg-is-secular-flow`.

**Radial integral (proved).** `integral R^-4 dt = 2 integral_S^inf R^-4 sqrt(R/(2 gamma)) dR =
(2 sqrt 2/(5 sqrt gamma)) S^-5/2`. Checked by its square (`T_radial_Rminus4_integral`). So the
octupole's contribution to the leg map is of exact order `S^-5/2` (weight `R^-4`), against the
quadrupole's `S^-3/2` (weight `R^-3`).

**Sublemma 1 (AV for the third moment) — conditional.** The step **not** proved here is the
averaging of the third moment `q^(tensor 3)` along the periodic Kepler flow with an explicit
corrector `G` and `D_u G` bounded on the box, which turns the octupole's absolute `S^-4` bound into
the averaged `S^-5/2` term. The leg leaf holds it as `explicit_state_derivative_of_the_corrector`
and `second_order_averaging_with_octupole`; the energy leaf holds it as `lemma_av_for_the_tide_series`
(J-AV). This leaf adds the exact mean of the third moment (`T_third_moment_odd_components_vanish`)
and the exponent bookkeeping (`T_octupole_is_five_halves`), but `D_u G` is a named `sorry`. So the
octupole term is `S^-5/2` **conditional on sublemma 1**.

## 6. Part (v): the outer-leg remainder `12 M0 alpha beta r^2/(theta R)^4`

**J1 (read, leg leaf).** The terms of order `r` in `Y'' = -M0[beta g(Y + alpha q) + alpha g(Y -
beta q)]` cancel; the remainder is `12 M0 alpha beta r^2/(theta R)^4`. This is the leading deviation
of the outer leg from a Kepler conic; the leg leaf does not integrate it.

**Integration (proved).** The remainder is a force of size `M0 alpha beta r^2/R^4`. Its impulse
over the leg is

    integral 12 M0 alpha beta r^2/(theta R)^4 dt <= 12 M0 alpha beta (4 a_0)^2/theta^4 *
    integral R^-4 dt = O(S^-5/2),

using `r <= 4 a_0` and `integral R^-4 dt = O(S^-5/2)` (§5). So the outer velocity deviates from the
Kepler value by `O(S^-5/2)`, the outer position by `O(S^-5/2 * S^{3/2}) = O(S^-1)`, a **relative**
`O(S^-2)` deviation of the outer leg, consistent with J1. For the pair's slow variables the direct
perturbation estimate is `delta W2 = (dW2/dY).delta Y = O(R^-4 * S^-1) = O(S^-5)` at rate
`O(S^-5)`, so at most `O(S^-5 * S^{3/2}) = O(S^-7/2)` over the leg, subleading to the `S^-3`
first-order drift. Theorem 1 (J-LEG) gives `C S^-9/2` for the pair drift when the outer leg is
treated as a **Kepler conic** (J1); it does not integrate the non-Kepler remainder, so it is not a
bound for the true motion. Note the tension, which is exactly the hand join `S-remexp` and is not
resolved here: the crude direct estimate `S^-7/2` is *larger* than J-LEG's `S^-9/2`, so either that
estimate is far from sharp (a cancellation the crude bound does not see) or the `S^-9/2` bound does
not survive the non-Kepler remainder. The precise exponent of the direct pair effect is the hand
join (`S-remexp`); the program checks the outer-leg integral and the order bookkeeping
(`T_remainder_impulse_and_leg_map_order`). What does follow: the remainder is subleading to the
**first-order `S^-3` drift** (`S^-7/2 < S^-3`). It is **not** subleading to the `S^-9/2` residual of
§4; hence §4's residual bound is established (by J-LEG) only for the exact Kepler outer leg, and for
the true motion it is open. §2 and §3 do not use the residual bound and stand with the remainder
included; §4's residual bound does not.

## 7. What is proved, and what is open

**Established here (mod the named joins; conditional items are marked):**

1. Theorem M: the exponent identity of the corrected excursion map on the 4D section, error
   `S^{-3(N+1)/2}` (§2).
2. Theorem Kappa: the exact compact-phase jump identity and the uniform `O(1)` upper bound (§3).
3. Theorem F: `A6 =>` a continuous flow integral on the box. A **hand deduction** conditional on
   J-NOINT; the program checks only the telescope and pinning arithmetic (§3).
4. Theorem B and Theorem Z (conditional on the **open** `A6`): `A6 =>` bounded Birkhoff sums
   `<= 2 c_1 S^-3` and vanishing Cesaro mean (§3).
5. Theorem N (conditional on the **open** `A6`, with J-E): `A6 => |kappa_n| = O(S^-3)`; the sharp
   equivalent form of the obstruction (§3).
6. The first-order `S^-3` drift as the coboundary `g_E - g_L`, by the Lie-series argument (§4).
7. S9: the exponent identity of the `S^-9/2` residual (two sources of one order), machine-checked;
   the boundary source is hand-argued to be a coboundary; whether the secular source telescopes is
   **open** (J-SEC9), so the boundary-difference strengthening is not established (§4); the fallback
   `N S^-9/2` and its divergence are proved independently (§4).
8. Theorem Asym: the order-N normal form is asymptotic, not convergent (§4).
9. The octupole Legendre coefficient, radial integral, and third-moment mean (§5). The two
   mean-torque formulas are **grid checks only** (six values of `e`, three directions; evidence, not
   proof); their polynomial identity is derived symbolically in the leg leaf.
10. The outer-leg remainder: impulse `O(S^-5/2)`, outer-leg relative correction `O(S^-2)`, pair
    effect `O(S^-7/2)`, subleading to the first-order `S^-3` drift but **not** to the `S^-9/2`
    residual, whose true-motion bound is open (§6).

**Open (named `sorry`s):** `A6` (exact second integral, not supplied, not refuted);
`higher_order_averaging_gives_leg_residual_as_a_boundary_difference` (the boundary half is a hand
coboundary; whether the secular half telescopes is open, J-SEC9); sublemma 1
(`lemma_av_for_the_third_moment`, the AV corrector for `q^(tensor 3)`); the compact phase `C` (node
S2); `J-OC`, `J-Mey`, `J-Poi`, `J-SEC`, `J-REV`, `J-E`, `J-LEG`, `J-NOINT`; the precise exponent of
the leg-remainder effect (`S-remexp`); and Poincare-Bruns (quoted, not read).
`status = reduced`, `strict_closed = false`.

## 8. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-c4-corrected-planar-reduction.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-c4-corrected-planar-reduction.chem.py
```

Results (exact):

```
uv run chemlean ...chem.py
  -> ... not finished (32 theorems; resting 13 on sorry, 5 on assumptions), exit 0
uv run chemlean --sorries ...chem.py
  -> 13 named sorries: J-OC, J-Mey, J-Poi, J-SEC, J-REV, J-E, A6,
     higher_order_averaging_residual_boundary_difference, sublemma 1 (AV third moment),
     the compact-phase map C, the leg residual bound (J-LEG), the leg-remainder pair exponent,
     Poincare-Bruns (no new analytic integral)
```

The theorems that pass on exact arithmetic include T-exp (exponent identity), T-dim (dimension
count), T-flowint (the `A6` telescope and pinning, not the flow-extension), T-birk (bounded Birkhoff
sums, conditional on `A6`), T-cesaro (vanishing mean, conditional on `A6`), T-A6n (A6 necessity,
conditional on `A6`), T-A6c (cohomology), T-cob (coboundary), T-dIdL (`dI/dL = n/m_red`), T-res
(linear residual growth), T-src9 (the exponent identity of the two sources; not either telescoping
claim), T-asym (asymptotic normal form), T-leg4 (Legendre weight), T-quad/T-oct (mean-torque grid
checks, evidence only), T-rad4 (radial integral), T-mom3 (third-moment mean), T-octexp (octupole
order) and T-rem (remainder order); 5 of them rest on the `given` hypotheses. The telescoping split
of `r_n`, the flow-extension of `L~`, the exponent `S-remexp` and J-SEC9 are hand joins, not
machine-checked. No float is used in any claim; every number is an exact `Fraction`.
`uv run ruff format --check` on the program is clean; `uv run ruff check` reports 10 `E501` on long
prose lines inside the docstring and the print message, and no other code — the same class as every
sibling `*.chem.py` leaf. `pytest` and `--sorries` on `general_theorem.chem.py` are deferred to the
final judge. Only the two owned files were written; no other file, worktree or chemlean file was
touched; nothing is committed.
