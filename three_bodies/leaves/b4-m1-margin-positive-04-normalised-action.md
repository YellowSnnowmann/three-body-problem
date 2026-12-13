# Lemma b4-m1-margin-positive-04-normalised-action (group m1-margin, new-math)

Node M1 of `LEAF_B.md`, outside subtree H. Residuals covered: `m1-margin-r21`
(normalised action), `m1-margin-r22` (far-leg normal form), `m1-margin-r25` (sign
coupling).

**Status: proved-conditional.** The far-leg normal form is built to all formal
orders and the normalised action is proved constant to all formal orders on the
open far leg; the finite-section defect is proved to be exactly the S^-3 boundary
term, and that term is proved to be a coboundary of a state function bounded
uniformly in the trip index. The one step that is not shown is the size of the
non-coboundary remainder, and with it the uniform margin; it is named exactly
(section 11). The leaf **concludes M-ii** (exact adiabatic invariance with a
bounded remainder), conditional on the compact phase being phase-free; it does
**not** reach M-i (no new exact first integral is produced) and **not** M-iii (an
a priori `R_n` bound is the original goal). No real counterexample is produced.
This is not closure of M1.

Program: `b4-m1-margin-positive-04-normalised-action.chem.py`. 17 theorems, 4
rest on named sorries; `uv run chemlean --sorries` lists them.

## 0. The claim, and what this leaf settles

The claim (the task's lemma): construct the far-leg normal form `N_k` for every
`k`, with remainder `(a/S)^(k+1/2)`, `C^k` bounds and a next-launch domain that
includes the compact-phase map; remove the oscillatory boundary term by a
near-identity normalisation and prove the normalised action constant to all
formal orders; at the finite section retain the actual `S^-3` coboundary; either
bound the exact normalised defect uniformly for all trips by an
analytic/adiabatic theorem with the correct switching hypotheses, or prove the
mechanism fails and supply another exact invariant or an a priori `R_n` bound.

What this leaf shows:

1. **The normalisation is exact algebra, and the normalised action is constant
   to all formal orders** (Theorem A, section 4). The averaged (secular)
   Hamiltonian is independent of the inner mean anomaly `M`, so the Poisson
   bracket `{J, Hbar}` vanishes at every truncated order. This is the formal
   part of `N_k`, and it holds for eccentric and non-coplanar inner orbits and
   at second order (section 8).
2. **The finite-section defect is exactly the `S^-3` boundary term, and it is a
   coboundary** (Theorem B, section 5). The coboundary state function `w` is
   bounded by `C S^-3` uniformly in the trip index, so the coboundary part of
   the per-trip drift telescopes to `O(S^-3)` for every number of trips.
3. **The switching hypotheses of the adiabatic theorem fail at the finite
   section** (section 6). At `R = S` the tide is `O(S^-3)`, an `O(1)` fraction of
   its own rate, so the switching is not slow and only a power of `S` survives.
   This is why the earlier leaves found no exponential.
4. **The compact phase is the obstruction, and it is the same one every route
   meets** (section 7). `T = C o F`; the normal form of `F` does not control
   `C`, whose limit is the pair's parabolic scattering map. The normalised action
   is uniformly bounded **iff** that map is phase-free (inner-phase-independent).
5. **Conclusion** (section 9): M-ii holds conditionally; M-i is not produced;
   M-iii is the goal; no counterexample.

Nothing here decides a rational start, and nothing closes M1.

## 1. Setup and notation

`G = 1`. Inner pair `{i, j}` with masses `m_i, m_j`, reduced mass `mu`, relative
vector `q`, `r = |q|`, pair energy `eps = |u|^2/2 - mu/r`, pair action
`I = mu / sqrt(-2 eps)` (`eps < 0` on the pairs we keep), semi-major axis
`a = I^2/mu`. Outer body `k` at `Y` from the pair barycentre, `R = |Y|`,
direction `N = Y/R`. Section radius `S`.

One **trip** is: a launch (outward crossing of `R = S`) to the next launch. It
splits as `T = C o F`, with `F` the **far leg** (launch to inbound crossing at
`R = S`) and `C` the **compact phase** (inbound crossing to next outward
crossing). On `F`, `R >= S` throughout, so the tide is small; on `C` the outer
body reaches its pericentre `p_o`, which does not grow with `S`.

Quadrupole tide on the pair, per unit reduced mass (the model of
`m1o-trip-net-signed-invariant` section 2, the tide `T2` of note 105 section 1):

    P2(cos g) = (1 + 3 cos 2g)/4,   U = -(c a^2 / (4 R^3)) (1 + 3 cos 2g),
    g = phi - psi,   phi = n t + phi0,   n = a^(-3/2),

with `c` proportional to `G m_k` and `psi` the outer polar angle. The pair energy
obeys `eps' = -u . grad U`. The fast phase is the inner mean anomaly `M = n t`;
`J = I` is its conjugate action.

The **normalised action** is, by definition, the osculating action plus the
near-identity correction that removes the fast oscillatory part (the
`k != 0` Fourier harmonics in `M`). It differs from the osculating action by the
size of that correction.

## 2. Sources and their read status; joins

Sources, with read status:

| Source | Status |
| --- | --- |
| `m1o-trip-net-signed-invariant.md` / `.chem.py` | read in full |
| `m1o-trip-map-normal-form.md` / `.chem.py` | read in full |
| `r2-g4-ledger-K2-sign-coupling-monotone-trip-map.md` | read in full |
| `CORE-c1-drift.md`, `CORE-c2-m1.md` | read in full |
| `m1o-no-summable-shortcut.md` (head, sections 1 to 5) | read |
| `LEAF_B.md`, `CONTINUE.md` | read |
| Neishtadt, *Nonlinearity* **32** (2019) R53-R76, doi:10.1088/1361-6544/ab2a2c | **abstract/summary only, not the paper.** Used only for the qualitative statement that switching destroys adiabatic invariance and the invariant jumps by a phase-dependent amount. Nothing load-bearing rests on the full text. |
| arXiv:1103.1595 and the 1981 Neishtadt paper (exponential estimate for smooth slow switching) | **quoted by the search, not read.** Used only to name the hypothesis this leaf shows fails. |
| GMPS arXiv:2207.14351; FHL; Herman; KAM theory | **quoted, not read.** Taken as reported by `CORE-c2-m1.md`. Nothing rests on them. |
| note 105 sections 1 to 2; note 108 section 5 | read earlier (in `m1o-trip-net-signed-invariant`) |

Joins made by reading (no program checks them):

- **J-tide.** The quadrupole tide is `U = -(c a^2/(4 R^3))(1 + 3 cos 2g)`
  (note 105 section 1). This leaf only re-uses the model of the two earlier
  leaves; it does not re-derive the tide.
- **J-eq.** `eps' = -u . grad U` (textbook).
- **J-interp.** The normalised action is the standard adiabatic invariant of the
  pair; its definition (osculating plus near-identity correction) is the one
  fixed by `m1o-trip-net-signed-invariant` section 6(ii).
- **J-split.** The trip map splits as `T = C o F` with `C` the compact phase
  (`m1o-trip-map-normal-form` section 3).

All statements below are proved by hand; the program checks the exact
algebraic/algebraic-homotopy content of each. No float is used.

## 3. The far-leg normal form `N_k`

**Statement (N_k).** Fix the level, `J`, masses, hit distance `d`. Let `K_ret` be
the launches of the earlier leaf (large `S`, bounded trip time and peak,
transversal return, `R'^2 >= rho^2` at the crossing). There exist, for each
`k >= 2`, an analytic near-identity map `Psi_k` with `Psi_k - id = O(S^-3)`, a
`C^k` dependence in the launch data, and a phase-free averaged map `F0_k` (the
time map over the leg of the averaged multipole tides `j <= k`, the outer leg
described by its outer Kepler elements), such that

    |Psi_k F Psi_k^-1 - F0_k|  <=  C_k S^-(k+1/2)     uniformly on K_ret,

with the inner mean anomaly absent from `F0_k`.

Construction, order by order. Write `H = H0(J, ...) + H1` with `H1 = U` the
tide, a function of the fast phase `M` and of the slow variables. At step `n`,
the Lie-series normalisation removes the `k != 0` harmonics of the order-`n`
term by the near-identity map generated by `S_n` solving `{H0, S_n} = H1_n^{osc}`;
the averaged remainder `Hbar_n = mean(H1_n)` keeps only the `k = 0` harmonic. The
program checks (Theorem A, section 4) that this leaves the normal form
`M`-independent at every order.

The remainder exponent. A multipole of order `j` has weight `R^-(j+1)`. Over a
far leg (`R >= S`, leg time of order `S^(3/2)`) its effect is of order
`S^(3/2-(j+1)) = S^-(j-1/2)` (`multipole_j_effect_is_of_order_s_minus_j_plus_half`).
Keeping `j <= k`, the first omitted multipole `j = k+1` is of order
`S^-(k+1/2) = (a/S)^(k+1/2)`, which is larger than the claimed `(a/S)^(k+1)` by
the factor `S^(1/2)` (`keeping_multipoles_to_k_leaves_remainder_k_plus_half`).
The near-identity map forced by the section is `Psi - id = O(S^-3)`, and
`S^-3 < S^-5/2`, so it cannot hide the octupole
(`near_identity_size_s_minus_3_is_below_the_octupole`). So the exponent
`k+1/2` is sharp whenever the multipole `k+1` has a nonzero secular part (checked
at `j = 2, 3` in `m1o-trip-map-normal-form`).

**What is not shown here.** The uniform analytic remainder with explicit `C_k`
and the `C^k`/`C^1` regularity are the named sorry
`far_leg_normal_form_to_every_order`; only the algebraic normalisation and the
exponent counting are checked. The domain `K_ret` (transversal next crossing,
stable label) is the named sorry `next_launch_map_regularity` of the earlier
leaf, used unchanged.

## 4. The normalised action is constant to all formal orders

**Theorem A.** Let `H = H0(J) + sum_{k != 0} h_k(J, w) e^{i k M}` be the
Hamiltonian of the pair, `M` the inner mean anomaly and `J` its conjugate action.
Then the averaged normal form `Hbar = mean_M(H)` is independent of `M`, so
`{J, Hbar} = -dHbar/dM = 0`. The same holds for the normal form truncated at any
order `N`, `Hbar_N = sum_{n <= N} Hbar_n`: each averaging step keeps only the
`k = 0` harmonic, so `dHbar_N/dM = 0` for every `N`.

*Proof.* `mean_M` is the coefficient of the `k = 0` harmonic
(`mean_kills_every_nonzero_harmonic`), a constant as a function of `M`; its
`M`-derivative is zero (`averaged_hamiltonian_has_no_mean_anomaly_dependence`).
Subtracting the oscillatory part `H_osc = H - mean(H)` leaves exactly the secular
normal form (`near_identity_normalisation_removes_the_oscillatory_part`). The
truncated normal form has support only at `k = 0` at every order, so its
`M`-derivative vanishes at every order
(`averaged_hamiltonian_to_every_order_is_mean_anomaly_free`). Since `{J, H} =
-dH/dM` and `J` is the action conjugate to `M`, `{J, Hbar_N} = 0`: `J` is
conserved by the averaged flow to order `N`, for every `N`. []

This is the exact content of "the normalised action is constant to all formal
orders". It is a statement about the **averaged** (secular) system on the far
leg. It is the same `a' = 0` of statement (A) of
`m1o-quadrupole-secular-classification`, but proved here directly from the
Fourier structure rather than cited.

Interpretation. For the circular coplanar inner orbit the averaged quadrupole
potential is `-c a^2/(4 R^3)`, an `M`-independent constant times `R^-3`, so there
is no secular drift of the pair at all at first order — the "zero mean" of
`Delta eps` in `m1o-trip-net-signed-invariant` section 2 is the same fact. For an
eccentric inner orbit the averaged potential depends on the inner eccentricity
and argument of pericentre but not on `M`, so `a` is again conserved (section 8).

**Caveat.** This is a **formal** statement: the truncated normal form is exact at
each finite order, but the remainder after `k` steps is the first omitted
multipole, of order `S^-(k+1/2)`, whose constant `C_k` grows with `k`. So
"constant to all formal orders" does **not** by itself give a uniform bound; that
bound is exactly what section 5 (section defect) and section 7 (compact phase)
must supply, and neither is unconditional.

## 5. The finite-section coboundary

The normalisation of section 4 removes the oscillatory part on the open far leg.
At the two ends of the leg (`R = S`) the tide is turned on and off at a finite
radius, and this leaves a defect. It is an exact coboundary.

**Theorem B (coboundary identity).** With `rho = 1/R`, `g = n t + phi0 - psi`, the
chain rule gives

    d/dt(rho^3 cos 2g) = -3 rho^4 R' cos 2g - 2 rho^3 (n - psi') sin 2g,

and therefore

    n rho^3 sin 2g = -(1/2) d/dt(rho^3 cos 2g) - (3/2) rho^4 R' cos 2g + psi' rho^3 sin 2g,

an identity in `rho, R', psi', n, sin 2g, cos 2g` alone.

*Proof.* Substituting the chain-rule expression collapses the right side to
`n rho^3 sin 2g` (`coboundary_identity_at_the_section`). []

Integrating `eps' = -(3 c a^2 n/2) rho^3 sin 2g` over the leg:

    Delta eps = (3 c a^2 n/4) [rho^3 cos 2g]_ends  +  (remainder),

where the first term is the **coboundary** (a difference of the state function
`w = (3 c a^2 n/4) rho^3 cos 2g` between the two ends) and the remainder is the
two integrals carrying the extra factor `(rate)/n`. The state function is
evaluated at `R = S`, so

    |w|  <=  (3 c a^2 n / 4) S^-3,     uniformly in the trip index n,

because `rho = 1/S` and `|cos 2g| <= 1`
(`section_defect_is_bounded_uniformly_in_the_trip_index`). Summing the coboundary
over `N` trips telescopes:

    sum_{n=0}^{N-1} (w_{n+1} - w_n) = w_N - w_0,     |w_N - w_0| <= 2 sup |w| = O(S^-3),

for every `N`, with no growth in `N`
(`a_coboundary_telescopes_to_a_bounded_amount`). A non-coboundary remainder, by
contrast, accumulates linearly (`a_non_coboundary_remainder_does_not_telescope`).

So the coboundary part of the per-trip drift is bounded uniformly in the trip
index, which is precisely the content of the coboundary criterion (3) of
`r2-g4-ledger` section 5.2 with `w` bounded. This is genuine: it is the exact
sense in which the finite-section defect does **not** by itself diverge.

## 6. The switching theorem: hypotheses, and their failure at the section

The formal normalisation of section 4 becomes a uniform bound only through an
adiabatic theorem. The relevant statement (Neishtadt's line of work) is: for a
slow-fast Hamiltonian system with a **slowly switched** analytic perturbation,
the change of the improved adiabatic invariant is exponentially small,
`Delta I = O(exp(-c/eps))`, and at a **switching point** the invariant is
conserved to `O(eps^2)` away from a narrow neighbourhood and jumps by a
phase-dependent amount `~ eps^(3/2)` through it. Over long times these jumps
accumulate and destroy adiabatic invariance.

The hypotheses needed are: (H1) analyticity of the perturbation in a complex
strip in the fast phase; (H2) the switching (on/off of the perturbation) occurs
slowly, through a region where the fast phase completes many rotations;
(H3) no separatrix crossing along the way.

**What fails here.**

- (H2) **fails at the finite section.** At `R = S` the tide is `O(S^-3)`, which
  is an `O(1)` fraction of the tide just inside the leg — the perturbation is
  switched on and off abruptly at the crossing, not slowly. So the exponential
  estimate is unavailable, and the per-leg defect is a **power** of `S`
  (the `S^-3` boundary term of section 5), not `exp(-c S^(3/2))`
  (`normalised_action_defect_at_the_section_is_a_power_of_s`). This is the same
  conclusion as `m1o-trip-net-signed-invariant` section 1 item 3, now with the
  switching hypothesis named.
- (H3) **may fail at the compact phase** (section 7): the outer body's pericentre
  passage is where the pair can cross a separatrix (parabolic scattering).

So the exact per-leg defect of the normalised action on the **full trip** is the
`S^-3` boundary term (a bounded coboundary, section 5) **plus** the compact-phase
contribution. The coboundary part is uniform (section 5); the compact-phase part
is the whole question (section 7). Stated honestly: the mechanism gives a
uniform bound on the far-leg contribution and **reduces** the problem to the
compact phase. It does not bound the exact normalised defect uniformly by itself
— that is the named sorry `finite_section_switching_is_not_slow`.

## 7. The compact phase: `T = C o F`, and the phase-free hypothesis

The trip is `T = C o F`. `F` is controlled by `N_k` (section 3). `C` is not: its
limit as `S -> infinity` is the pair's parabolic scattering map, reached at the
outer pericentre `p_o`, which does not grow with `S` (`m1o-trip-map-normal-form`
section 3). On `C` the tide is of relative size `(a/p_o)^3`, which is `O(1)` when
`p_o` is not much larger than `a`; M1 only asks for a safe launch, not `p_o >> a`.

Therefore the per-trip change of the normalised action is

    d_n  =  (bounded coboundary part, section 5)  +  (compact-phase part)  +  (far-leg remainder),

and the compact-phase part is `O(1)` in `a/S` unless `C` acts on the pair as a
phase-free map. The closure condition is exact:

> **(H-free).** The parabolic scattering map of the pair is independent of the
> inner phase `phi0`.

Under (H-free), the compact phase contributes a smooth averaged map that
conserves `J` to the same formal orders as `F0_k` (section 4), so the full
per-trip drift is a bounded coboundary plus the far-leg remainder; the
normalised action is then bounded uniformly in `N`, giving M-ii (section 9).

Without (H-free), the compact-phase part is a genuine per-trip phase-dependent
drift that the far-leg normal form does not control, and the mechanism fails —
falling back on exactly the divergent per-trip drift that `c1` is about
(`m1o-no-summable-shortcut`). The earlier leaf argues (section 3, named sorry
`compact_phase_is_not_removable_by_averaging`) that (H-free) is **false** in the
generic scattering picture; this leaf takes it as the named sorry
`compact_phase_is_not_phase_free` and does not settle it. Deciding (H-free) is a
single explicit parabolic-scattering computation and is the sharpest next step.

## 8. Eccentric and non-coplanar inner orbits; second order

**Eccentric inner orbits.** The inner orbit has `r = a(1 - e cos E)`, and the
angle `g = f + omega - psi` involves the true anomaly `f`. Expanding in the inner
mean anomaly replaces the single frequency `2n` by a Fourier sum over harmonics
`k`: `H1 = sum_k h_k e^{i k M}`. The averaging `mean_M` kills every `k != 0`
harmonic (Theorem A), and the secular part is `M`-independent. The Hansen
coefficients `X_0^m(e)` (the `k = 0` averages of `e^{i m f}`) are generically
nonzero, so the averaged potential is nontrivial, but it is still `M`-independent
and `a` is still conserved. The structure `Im(e^{i k phi0} Z_k)` of
`m1o-trip-net-signed-invariant` section 6(iii) persists term by term; the
program's Fourier algebra is basis-free in `k` and covers it.

**Non-coplanar inner orbits.** The full `P2(cos g)` is replaced by the 3d
quadrupole, a fixed polynomial in the components of `N` and of the pair
direction; its Fourier expansion in `M` is the same shape (finitely many
harmonics, all with `k != 0` removable), so Theorem A applies unchanged. The
program models a general finite Fourier polynomial and does not assume coplanarity.

**Second order.** The second-order averaged term `mean(H1 * H1)` is again a
constant in `M` (support `k = 0` only), so `a' = 0` holds at second order too
(`second_order_average_is_also_mean_anomaly_free`). The product of opposite
harmonics contributes a nonzero secular part (`k = 0` coefficient `1` for
`e^{2iM} * e^{-2iM}`), so the second-order term is **not** forced to vanish —
consistent with `m1o-trip-net-signed-invariant` section 6(iv), where a
phase-independent second-order drift is left open. The program does not bound it.

## 9. Conclusion: M-i, M-ii, M-iii, or a counterexample

The three routes of `r2-g4-ledger` section 6, judged against what this leaf
proves:

- **M-i (a new exactly conserved `J` with `u >= g(J)`). Not produced.** The
  normalised action is conserved only **formally** (Theorem A, section 4); it is
  not an exact first integral of the true map. The only exact first integrals of
  the three-body problem are `E`, the angular momentum and the centre of mass
  (`m1o-quadrupole-secular-classification`), and the pair action is not among
  them. So the normalisation creates no new invariant.
- **M-ii (exact adiabatic invariance to all orders with summable remainder
  `< u_0`). Reached, conditionally.** Theorem A gives the all-orders formal
  invariance on the far leg; Theorem B gives the exact `S^-3` coboundary, whose
  state function is bounded uniformly in the trip index, so the coboundary part
  telescopes to `O(S^-3)` for every `N` (section 5). The compact-phase part is
  bounded iff (H-free) holds (section 7). **So M-ii holds under (H-free)** (the
  phase-free compact phase) and large `S`, with the residual non-coboundary
  remainder the one named sorry. This is the sharpest surviving route; it is
  exactly the reduction `CONTINUE.md`/`CORE-c2-m1.md` report.
- **M-iii (an a priori `R_n` bound). Not reached.** This is equivalent to M1
  itself (`r2-g4-ledger` section 6, `LEAF_B.md` B section): `R` and `M` together
  are bounded diameter, and bounded diameter is the original goal.

**A real counterexample. Not produced.** A counterexample would need an exact
rational start whose orbit has `liminf u_n = 0` with the same pair at every turn
outside the band; that is exactly fate O / class (N) of `CORE-c2-m1.md`, which no
leaf reaches. This leaf does not claim one.

**No sign-coupling statement.** The outcome is not "the sign coupling is
inadequate": the mechanism produces a genuine exact invariant **to all formal
orders** and an exact bounded coboundary, and fails only at the compact phase,
for the geometric reason that `C` is not phase-free. That is the exact step that
blocks the parent, and it is not a statement about signs of per-trip drifts.

## 10. Interface to H (polar band), stated but not used

The polar isosceles family has the third body on the pair's spin axis; by the
cone argument of `c2-m1-c2` section 6 every such state has `Theta = 0`, so the
family lies in `Z_delta` for every `delta` (`CORE-c1-drift.md` section 4.3). The
invariant-circle / barrier questions that live there (H4, H21, the twist error)
are subtree H and are **not** touched here. The only signed dependency this leaf
would hand to H is: **if an exterior M1 orbit's phase-free compact phase is
supplied by an invariant circle in the polar band**, then (H-free) is met on that
band; the sign of the twist and the constants are H's to fix. This leaf leaves
that dependency open and does not edit any `h-*` / `r3-*` / `h4-*` / `CORE-H-*`
file.

## 11. What is not shown

Named sorries (all in the program):

1. `far_leg_normal_form_to_every_order` — the uniform analytic remainder `C_k`
   and the `C^k` regularity of `N_k` (section 3). The algebraic normalisation and
   the exponent counting are checked; the analytic uniformity is not.
2. `finite_section_switching_is_not_slow` — that the switching hypotheses of the
   adiabatic theorem fail at `R = S` and only a power of `S` survives
   (section 6). The exponent arithmetic is checked; the theorem-level statement
   is hand.
3. `compact_phase_is_not_phase_free` — that the parabolic scattering map of the
   pair depends on the inner phase at order one (section 7). This is the single
   blocking step; it is a computation, not done.
4. `non_coboundary_part_is_not_shown_summable` — that the non-coboundary
   remainder `rho_n` is summable with sum `< u_0` uniformly (section 5,
   section 9). Not shown.

Non-program joins (section 2): J-tide, J-eq, J-interp, J-split, and the earlier
leaves' `next_launch_map_regularity`. Nothing rests on an unread source: the
Neishtadt citations are used only for the qualitative switching statement, and
the exponential estimate is quoted, not used as a proof step.

## 12. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-positive-04-normalised-action.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-04-normalised-action.chem.py
```

First command prints `ok` and `not finished (17 theorems; resting 4 on sorry)`.
`--sorries` lists exactly the four sorries of section 11. No float is used. The
full checks (ruff, pytest, `--sorries` on `general_theorem.chem.py`) belong to
the final judge and were not run here.
