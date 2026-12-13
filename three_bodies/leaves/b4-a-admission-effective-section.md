# b4-a-admission-effective-section: the explicit P1 section, the corrected B, and the seven steps

Node A (admission), residual **a-admission-r31**: the explicit effective P1 section
of notes 15 and 16, and the seven analytic steps that
[p1-effective-section](p1-effective-section.md) left as `sorry`. Kind: computation
(tractability 3/5). Program:
[b4-a-admission-effective-section.chem.py](b4-a-admission-effective-section.chem.py)
(`uv run chemlean`: `not finished (30 theorems; resting 7 on sorry, 19 on assumptions)`;
`--sorries` lists exactly the seven named steps below).

**Status: proved-conditional. `strict_closed=false`.** The effective section is fully
assembled with an explicit, computable `S0` and a now-**valid** constant `B`; every
algebraic core is machine-checked (30 theorems). The seven analytic steps are **not**
steps of the program: they are named `sorry`s, and each is given a complete hand proof
in section 3, resting only on H16 (notes 15 and 16, hand proofs under review) and on
standard theorems (Gronwall, the mean value theorem, the comparison theorem for ODEs,
connectedness). chemlean cannot state them (section 6). Two things are new against the
predecessor:

1. **The predecessor's `B` is corrected, and this matters.** One entry was not a valid
   bound: its far-pair term `2 sup|Phi|/rho` bounds the **state** `Phi`, not the differential
   `DPhi` the transport needs. With that entry the predecessor's `B` was **not** a valid
   transport constant. Section 2 states the valid `B` (the second-variation factor
   `M2 = L2 P1 M1^3` is the correction stated by the sibling
   [a4](b4-p-parabolic-a4-effective-section-constants.md); the predecessor's own
   second-variation entry `L2 P1 M1^2` under-bounds). This is the audit
   result.
2. **Two strengthenings.** The exponential in `B` is an artefact of the crude Gronwall
   step: the Levi-Civita lift (section 5) makes the flow a harmonic oscillator, so a
   **polynomial** `B` exists (the sibling
   [a6](b4-p-parabolic-a6-section-size-lower-bound.md) carries the whole bound); and the
   section membership is **rationally decidable** (section 5), which is what node A's
   "decidable rational membership" asks for.

The predecessor is the first draft of this same stem; the sibling leaves
[a4](b4-p-parabolic-a4-effective-section-constants.md) and
[a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) derive the same
constants and prove steps R4-R7 from H16. This leaf states the corrected constants and
the corrected `B`, and does **not** edit them. It closes nothing.

## Joins made by reading, and sources

No program checks the following. The `.chem.py` checks exact rational and polynomial
arithmetic and finite lists; the seven analytic steps are its named `sorry`s.

- **J1 (H16).** Notes 15 and 16 are hand proofs, read in full in this worktree. Their
  vector steps, continuity arguments and joins to actual orbits are not re-derived
  beyond the scalar cores in the program (section 3). Note 16 itself says it "needs
  review". Every step below rests on H16.
- **J2.** Banach (1938): a symmetric trilinear form attains its norm on the diagonal.
  **Quoted from memory, not read.** Used only to pass `||D^3(1/r)|| <= 6/r^4`; the scalar
  `|15 c^3 - 9 c| <= 6` is proved in the program.
- **J3.** Units `K = G(m1+m2+m3) = 1` by rescaling time; then `G m_k <= 1`.
- **J4.** The standard real-analysis theorems named in section 3 (Gronwall, the mean
  value theorem, the comparison theorem for ODEs, connectedness of an interval,
  continuous dependence / Picard-Lindeloef). Textbook; not read here.
- **J6.** The compact family is fixed by `(masses, W, sigma, L, H)` with `eps0 < 0`; the
  predecessor's defect 1 stands: `S0` reads the inner energy `eps0` at the crossing (and
  hence the crossing state), not the masses alone. The admission predicate is applied to
  a crossing *state*, so this is a function of the state, and section 5 shows it is
  decidable.

Sources, with read status. "read" means read in this worktree, by me.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read |
| `B-NONH-AUDIT.md` section 2 (a-admission, r1-r37) | read |
| [p1-effective-section](p1-effective-section.md) and its `.chem.py` | read in full |
| [b4-a-admission-later-section-constants](b4-a-admission-later-section-constants.md) (the r31 predecessor) | read in full |
| [a4](b4-p-parabolic-a4-effective-section-constants.md), [a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md), [a6](b4-p-parabolic-a6-section-size-lower-bound.md) | read in full |
| [b4-a-admission-cross-interface-closure](b4-a-admission-cross-interface-closure.md) | read in full |
| note 15 (`15-b-excursion.md`), note 16 (`16-b-radial-graph.md`) | read in full |
| chemlean `docs/specs/language.md`, `growth.md`, `every-case.md` | read |
| GMPS, Chazy, McGehee, Herman, Banach | quoted, **not read**; Banach is J2, the rest carry nothing here |

No float run is used as proof. Every number in the program is exact.

## 1. The claim (corrected statement P1-ES)

Fix masses, `G`, a pair `(i,j)` with third body `k`, `K = 1`. Let `eps0 < 0` and
`sigma > 0`, and let the crossing be `R = S`, with inner state `y0` of inner energy `eps0`
and inner spin `s0 >= sigma`, and outer data with `|b| <= H`. Set `W = -n eps0/2`. Then
there is an explicit `S0` (section 4) such that for all `S >= S0` and all
`v in [0, 3/sqrt(S)]`: the total energy of the shot is `<= -W`; the pair stays in `D`
while the ascent is unresolved; and the conclusions (1) and the graph-uniqueness of note
16 sections 3 and 4 hold. Whether the actual orbit has inner spin `>= sigma(d)` is Part 2
(section 3, R7). Four defects of the task's wording are fixed as in the predecessor:
`S0` needs `eps0`; `W` bounds `-E` for the whole family; `B` holds on a neighbourhood of
the compact set; `r <= a` follows from energy (`a = 2A/W`), it is not a hypothesis.

## 2. Constants, and the corrected `B`

Pair `(i,j)`, third `k`. `kappa = G(m_i+m_j)`, `n = m_i m_j/(m_i+m_j)`, `A = G m_i m_j`,
`Bp = G m_k(m_i+m_j)`, `f = Bp`, `J = max(1, f/n)`. With `K = 1`, `f = Bp`.

- `W = -n eps0/2`; `a = 2A/W`; `H = (L + sqrt(n A^2/W))/f` (use a rational `H' >= H`).
- **Energy.** `E(v) <= n eps0 + f(9/S + |b|^2/S^2)/2 <= -W` if `S >= f(9 + H^2)/W`
  (cond E; program `the_energy_condition_holds_above_the_section`).
- **Spin floor on the ascent.** Note 15 loses at most `(28/3)Q`, `Q = n G m_k a^2/S^(3/2)`,
  so `s >= sigma/2` if `S^(3/2) >= 56 n G m_k a^2/(3 sigma)` (cond Q).
- **Domain** `D = {eps <= -w0, h >= h0}`, `w0 = W/(2n) = -eps0/4`, `h0 = sigma/(2n)`;
  a margin inside it is `D' = {eps <= -w1, h >= h1}`, `w1 = w0/2`, `h1 = h0/2`.

`B` must bound `|omega'|`, `|dPhi/dtheta|`, `||DPhi||` and the **global** Lipschitz
constant of `DPhi` on `D`, all on `D'`. On `D'`:

    r1 = h1^2/(2 kappa),  u1 = sqrt(2 kappa/r1),  P1 = 2 pi kappa (2 w1)^(-3/2),
    Fm = u1 + kappa/r1^2,  L1 = 1 + 2 kappa/r1^3,  L2 = 6 kappa/r1^4,
    Pp = 6 pi kappa (2 w1)^(-5/2),  Ppp = 30 pi kappa (2 w1)^(-7/2),
    M1 = exp(P1 + 4 pi kappa^2/h1^3),  g2 = Ppp Fm^2 + Pp L1,  r_max = kappa/w1,
    Gm = 4 kappa/r1^2 + r_max + 2 u1 + r1 + 1,  rho = min(r1/2, (w0/2)/Gm, (h0/2)/Gm).

**The three entries that need care.** (i) *Second variation.* `U' = DF U + D^2F[J,J]`,
`U(0)=0`, and
`U(t) = int_0^t Psi(t,s) D^2F[J_s,J_s] ds` with `||Psi(t,s)|| <= M1`, `||D^2F|| <= L2`,
`||J_s|| <= M1`. So `||U|| <= M1 L2 M1^2 P1 = L2 P1 M1^3`, **not** `L2 P1 M1^2` (the
underlying p1-effective-section dropped the propagator factor; the sibling
[a4](b4-p-parabolic-a4-effective-section-constants.md) states the corrected
`M2 = L2 P1 M1^3`). Program
`the_second_variation_bound_carries_three_factors_of_the_first_variation`.

(ii) *Section derivative.* `DPhi = D phi_{theta P} + theta F (grad P)^T` with
`|F| <= Fm`, `|grad P| = |P'(eps)| |grad eps| <= Pp Fm`, `theta <= 1`; the cross-term norm
is at most `Pp Fm^2`. (The predecessor's `g1 = P' Fm` gives the same `P' Fm^2`. The sibling
a4 uses the larger `P1 Pp Fm^2`, which is also valid; it is not needed.) Program
`the_section_derivative_cross_term_is_bounded_by_pp_times_fm_squared`.

(iii) *The far-pair entry — the real defect.* The transport term needs a **global
Lipschitz constant of `DPhi`** on `D`. Use `B_glob = max(B0, 2 B0/rho)` with `B0`
bounding both `sup|DPhi|` and `Lip(DPhi)`: for `|y - y'| >= rho`,
`|DPhi(y) - DPhi(y')| <= 2 sup|DPhi| <= (2 sup|DPhi|/rho)|y - y'|`, and for
`|y - y'| < rho` one uses `|DPhi(y) - DPhi(y')| <= Lip(DPhi)|y - y'|`. The predecessor's
entry `2 sup|Phi|/rho` bounds the **state** `Phi` (`<= r_max + u1`), not its differential,
so it is **not** a Lipschitz bound on `DPhi` and a `B` built from it need not bound the
transport. Program `the_far_pair_entry_of_b_must_be_the_differential_bound_over_rho`.
The fix again only enlarges `B`.

**The corrected `B0`.** `B0 := max(1, 3/(2 pi h1), P1 Fm, M1 + Pp Fm^2, Lip)` where
`Lip := (1 + M1 + M2 + L1 + Fm + Pp + g2)^5`. Every term of `Lip(DPhi)` is a product of at
most four of the primitives `{M1, M2, L1, Fm, Pp, g2}` (from `M2`, `L1 M1 Pp Fm`,
`L1 Pp^2 Fm^3`, `Fm g2`), so the fifth power of their sum dominates (the exponent is
crude, only finiteness matters). Then `B := max(B0, 2 B0/rho)`, and `B >= M1`.

## 3. The seven steps, with complete hand proofs

Each is a named `sorry` in the program and a proof here, resting on H16 (J1) and J4. The
exact scalar core of each is a program theorem (named).

### R2. Kepler-flow variation bounds (`kepler_flow_variation_bounds`)

*Core:* `the_polar_revolution_integral_is_four_pi_kappa_squared_over_h_cubed`,
`the_diagonal_of_the_third_derivative_of_one_over_r_is_at_most_six`,
`the_second_variation_bound_carries_three_factors_of_the_first_variation`.

*Proof.* On `D'`, `eps <= -w1`, `h >= h1`. (i) `eps >= -kappa^2/(2h1^2)`, `r >= r1`,
`|u| <= u1`, `P <= P1`, `|F| <= Fm` (note 16 section 3 geometry). (ii) `DF = [[0,I],[G,0]]`,
`G = -kappa(I - 3 qhat qhat^T)/r^3`, `||G|| <= 2 kappa/r^3`, so `||DF|| <= 1 + 2 kappa/r^3`.
Gronwall on `J' = DF J`, `J(0)=I`, with `dt = r^2 dphi/h`, `1/r = (1 + e cos phi)/p`:
`int_0^P 2 kappa/r^3 dt = (2 kappa/h)(2 pi/p) = 4 pi kappa^2/h^3 <= 4 pi kappa^2/h1^3`,
and `t <= P1`; so `||J|| <= M1`. (iii) `D^2F` acts on the `u`-slot by the symmetric tensor
`kappa D^3(1/r)`, diagonal value `kappa(15 c^3 - 9 c)/r^4`, `|15 c^3 - 9 c| <= 6` on
`[-1,1]` (program); by J2 `||D^2F|| <= L2`. Variation of constants gives
`||U|| <= L2 P1 M1^3` (section 2, correction i). QED (Gronwall, Kepler polar relation, J2).

### R3. Neighbourhood segment in `D'` (`neighbourhood_segment_in_D_prime`)

*Core:* the gradient arithmetic (section 2, `Gm`, `rho`).

*Proof.* `eps`, `h` are `C^1` off collision. On the `r1/2`-ball around `D` the
ball enlarges `|u|` and `|q|` by `r1/2`, so `|grad eps| <= kappa/r^2 + |u| <=
4 kappa/r1^2 + u1 + r1/2` and `|grad h| <= |q| + |u| <= r_max + u1 + r1`; the
section-2 value `Gm = 4 kappa/r1^2 + r_max + 2 u1 + r1 + 1` bounds both (the
shorter `4 kappa/r1^2 + u1 + r_max + 1` omitted the `r1` term and need not
bound `grad h`). Take `rho = min(r1/2, (w0/2)/Gm, (h0/2)/Gm)`. For
`y, y' in D` with `|y - y'| < rho`: `|q - q'| < r1/2`, so `r >= r1/2` on the
segment (no collision); the mean value theorem gives `|eps(y') - eps(y)| <= Gm
rho <= w0/2` and `|h(y') - h(y)| <= Gm rho <= h0/2`; with `eps(y) <= -w0` and
`h(y) >= h0`, the segment has `eps <= -w0/2` and `h >= h0/2`, i.e. lies in `D'`.
QED (MVT).

### R1. Transport estimate with `B` (`transport_estimate_with_B`)

*Core:* `the_transport_inequality_closes_for_a_large_section`.

*Proof.* Note 16 section 3. On a common unresolved prefix with `w >= w0/2`,
`|p'| <= w/4`: `|Delta Y| <= 5z/4`, `|T| <= 8/m^2`, `|Delta T| <= 40(z+D)/m^2`,
`|Delta eps| <= 5J[(w0+w)/sqrt(S) + (z+D)/m^2]` (the derivative of `X/|X|^3` has norm
`2/|X|^3`, the segment length is `>= m/2`, `G m_k <= 1`, `m >= 1`). Along the moving angle,

    |d/dt Delta U| <= B^2 |Delta eps| + B d |T_1| + B |Delta T|
                  <= C [(w0+w)/sqrt(S) + (z+D)/m^2],   C = 64 J B^2,

with `B` the **corrected** section-2 constant (the `B d |T_1|` term is where correction
iii is used). Integrating from identical data, with `int_0^t ds/m^2 <= 8/sqrt(S)` and
`w0 t <= 2z`, gives `D <= C[3z + 8(z+D)]/sqrt(S)`; `c = C/sqrt(S) <= 1/20000` gives
`D <= z/1000` (program). QED (derivative bound, triangle inequality, J3).

### R4. Spin and energy persistence on ascent (`spin_and_energy_persist_on_ascent`)

*Core:* `the_torque_average_is_seven_thirds`,
`the_spin_radial_cancellation_is_nonnegative`,
`the_one_side_spin_loss_is_twenty_eight_thirds_q`,
`the_spin_loss_fits_in_half_the_spin_floor`,
`the_energy_condition_holds_above_the_section`.

*Proof.* (a) Energy. `R >= S` and `r <= a`, so every far distance exceeds
`R - a >= S - a`; the `S0` entry `a + 2Bp/W` gives `S - a >= 2Bp/W`, hence the far
potential magnitude is at most `Bp/(S - a) <= W/2` (the `4a` entry separately gives
`R - a >= 3S/4`); the outer kinetic energy is `>= 0`, so
`eps = E - T_outer + |U_far| <= -W + W/2 = -W/2`; specific, `eps <= -W/(2n) = -w0`.
(b) Spin. The pair spin changes at rate `|z'| <= 7/(3x^3)` and the radial speed at
`v' <= -1/(2x^2)`, so `(z - 14v/3)' >= 0`; the worst loss on one side of the turn is
`(28/3)Q`. With cond Q, `(28/3)Q <= sigma/2`, so a starting spin `s >= sigma` keeps
`s >= sigma/2`, i.e. `h >= h0`. QED (comparison theorem for ODEs, note 15). (This is
[a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) Lemma A + B.)

### R5. Cone improvement (`cone_improvement`)

*Core:* `the_cone_estimate_keeps_the_cone`,
`the_cone_second_derivative_core_uses_p_perpendicular_to_e`,
`the_cone_improvement_keeps_the_size_conditions_strict`.

*Proof.* Note 16 section 4. `Delta Y = z e + p`, `p . e = 0`. Linearizing the outer
acceleration on the segments, `|Delta Y''/beta - (2 z e - p)| <= (6/256)(5z/4) + 2D <=
z/16` when `D <= z/1000` (`D <= z/1000` is R1). The `e`-component gives
`z'' >= beta(2 - 1/16) z = 31 beta z/16`; the perpendicular component gives
`|p''| <= beta(z/4 + z/16) = 5 beta z/16`. Since `z'' >= 31 beta z/16 > 0`, `w = z' >= w0`;
and `|p''| <= (5/31) z''` integrates with `p'(0) = 0` to `|p'| <= (w - w0)/5 < w/4`,
strictly improving condition (2). QED (Taylor remainder / derivative estimate). (This is
[a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) Lemma C + D, which
gives the same conclusion with `3D` instead of `2D`.)

### R6. Critical shot exists (`critical_shot_exists`)

*Core:* the endpoint signs of note 16 section 2.

*Proof.* Let `I = [0, 3/sqrt(S)]`. Let `T` be the speeds whose shot has a strict turn
(`R' < 0` at a finite time) and `F` the speeds with `R'^2 - 4/R > 0` while `R' >= 0`
(fast escape). `0 in T` since `R''(0) <= -1/(2S^2) < 0`; `3/sqrt(S) in F` since
`R'(0)^2 - 4/R = 5/S > 0`. Both are open by continuous dependence, and disjoint (a shot
in `F` keeps `R'^2 - 4/R >= 0` and `R' > 0`, so never turns). If `T union F = I`, then
`I` connected with `T, F` open disjoint nonempty separates it, impossible. So a speed
`v` is in neither: it never turns (`R' >= 0`) and never fast-escapes (`R'^2 <= 4/R`). If
`R` were bounded by `L`, `R'' <= -1/(2L^2) < 0` forces `R' < 0`, contradiction; so
`R -> infinity`, and `0 <= R'^2 <= 4/R -> 0`. QED (connectedness, continuous dependence).
Not needed for the definition of `S0`, only for the use. (This is
[a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) Lemma E, verbatim in
content.)

### R7. Spin floor from the hit floor (`spin_floor_from_hit_floor`)

*Core:* `the_spin_floor_threshold_is_half_kappa_d_over_four`,
`the_tidal_spin_inequality_chain_of_the_spin_floor`.

*Proof.* Note 16 section 6. With `E < 0`, NOHIT at floor `d`, suppose the inner spin
`s0 < sigma`, `sigma = n sqrt(kappa d)/4`. By NOHIT, `|r'| <= V` (`V` below). Over the
next `T` units, `R >= S - VT >= S/2` (`S >= 2VT`), so the pair stays nearest and `r <= a`,
and the spin is at most `2 sigma`. Then `r'' = s^2/(n^2 r^3) - kappa/r^2 + (radial tide)
<= kappa/(4r^2) - kappa/r^2 + kappa/(4a^2) <= -kappa/(2a^2) < 0` (using `d <= r <= a`).
With `T kappa/(2a^2) > 2V`, integrating drives `r'` below `-V`, contradicting `|r'| <= V`.
Hence `s0 >= sigma`. QED (comparison / integration, note 16 section 6). (This is
[a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) Lemma F.)

## 4. The assembled `S0` and `B`

`B0` and `B := max(B0, 2 B0/rho)` are the corrected constants of section 2, with
`M2 = L2 P1 M1^3` and `B0 >= ||DPhi||, |omega'|, |dPhi/dtheta|, Lip(DPhi)`. Then
`B >= M1 >= exp(4 pi kappa^2/h1^3)`.

`S0` is the largest of the computable numbers: `4a`, `a + 2Bp/W`, `8H^2/3`; `100`;
`1024a`, `(4096H)^2`; `(20000 C)^2`, `C = 64 J B^2`; `f(9 + H^2)/W`;
`(56 n G m_k a^2/(3 sigma))^(2/3)`. For every `S >= S0` all conditions hold at once
(program `the_condition_list_is_met_by_every_section_above_the_maximum`,
`the_direction_condition_follows_from_two_size_conditions`). `S0` is a computable
function of `(masses, G, eps0, sigma, L, H)`.

For the full claim, which includes the spin floor from `d` (R7), `S0` also takes the
Part 2 thresholds `2 V T`, `(128 n G m_k a^2 T/sigma)^(1/3)`, `(512 G m_k a^3/kappa)^(1/3)`
(as in [a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) section 9 and
[p1-effective-section](p1-effective-section.md) section 6); these add a dependence on `d`
through `V` and `T`. With them, `S0` certifies the spin floor of the original orbit, not only
the launch conditions of sections 3 and 4. The program's `S0` list above is the launch-condition
part; the spin-floor part is the R7 hand step of section 3.

**Size (lower bound).** In `K = 1` units the note-15 pair has `kappa' = 2/3`,
`h1' = 1/(2 sqrt 6)`, exponent `4 pi kappa'^2/h1'^3 = (768/9) pi sqrt 6 > 656`, so
`S0 >= (20000 C)^2 >= B^4 >= exp(2624) > 2^2624 > 10^780` (program). This is a lower
bound for the formula, not the true threshold. Section 5 removes the exponential.

## 5. Two strengthenings

**(a) `B` is polynomial in the data — the exponential is an artefact.** The single
exponential in `B` is the Gronwall factor `M1 = exp(P1 + 4 pi kappa^2/h1^3)`. It comes from
integrating `||DF|| <= 1 + 2 kappa/r^3` over a revolution, which is correct but blind to
the dynamics. The Kepler flow is integrable: in the Levi-Civita time `dt = r ds` with
`q = w^2`, the exact identity `2|w'|^2 = kappa + eps r` (program
`the_levi_civita_lift_turns_the_kepler_flow_into_a_harmonic_oscillator`), whose right
side is linear in `r`, turns the problem into the harmonic oscillator `w'' = (eps/2) w`,
of frequency `nu = sqrt(|eps|/2)`. Its explicit solution has derivatives that grow only as
powers of `(kappa, 1/w1, 1/h1)`, so `B` and `S0` are **polynomial** in the data with no
`exp(1/h1^3)`. The sibling [a6](b4-p-parabolic-a6-section-size-lower-bound.md) reaches the
same conclusion by a **different** route (the closed-form orbit chart, not the Levi-Civita
lift, which a6 does not repeat) and writes the
whole polynomial bound: `B <= 10^22 M^120`, `S0 <= (1280000 J)^2 10^85 M^480`,
`M = max(kappa, 1/w1, 1/h1)`, and computes it on the note-15 sample
(`S0 < 10^780`). So the predecessor's open item "(Open) a non-exponential B" is
**resolved: `B` need not be exponential**; the a4 statement `log B = Theta(kappa^2/h1^3)`
is a property of the Gronwall construction, not of every valid `B`. The regularised route
has its own textbook `sorry`s (Picard-Lindeloef / smooth dependence), which a6 names.

**(b) The section membership is rationally decidable.** `S0` is a computable real: `pi`,
`sqrt` and `exp` enter only as positive constants with certified rational bounds. Let
`S0r` be a rational upper bound for `S0`; then `S >= S0r` implies `S >= S0`, and the test
`S >= S0r` compares two rationals, so it is decided whenever `S` is given as an exact
rational or a rational bracket disjoint from `S0r` (program
`a_rational_over_approximation_of_the_threshold_decides_the_section`). This is exactly
node A's "decidable rational membership": the admission predicate reads `(masses, G,
eps0, sigma, L, H, S)` off the crossing state and tests `S >= S0r` in rational arithmetic.
The predicate is one-sided: it certifies admission, and its only blind spot is `S` at or
just below `S0` (in particular `S = S0` exactly, when `S0` is irrational, cannot be
certified by an upper-bound test). That costs nothing, because a refusal is retried at a
larger crossing, where `S > S0` and some rational `S0r <= S` certifies it.

## 6. The precise obstruction to strict closure

`strict_closed=true` would need the seven steps shown with no `sorry`, no read-only join
and no open reduction. They cannot be discharged **inside chemlean**, and this is a
property of the language, not a missing lemma:

- Step R2 is a **matrix** Gronwall inequality with a **time-dependent** coefficient
  `1 + 2 kappa/r^3`. chemlean's `gronwall` "refuses a `K` that changes with time"
  (`docs/specs/growth.md`: "That is the next step") and its rates are scalar, so a
  matrix-valued linear ODE over a flow cannot be stated at all. The regularised route (5a)
  removes the exponential but not the calculus.
- Steps R3, R5 are the mean value theorem and a Taylor remainder estimate on a whole
  segment or ball; step R6 is connectedness of a speed interval. chemlean has **no rule**
  for any of these (`docs/specs/language.md` lists its rules: `change`, `lasts`, `event`,
  `gronwall`, `joined`, `repeats`, `for_each_n`, and no MVT, Taylor-remainder or
  IVT/connectedness rule).
- Steps R4, R7 are comparison arguments for a scalar pair `(eps, h)` whose rates are
  coupled to the third body. chemlean's comparison rule `lasts` takes a **closed** scalar
  system with explicit rates, which `(eps, h)` is not (the forcing is the third body,
  i.e. H16); so `lasts` does not apply as written.

So the honest residual is: **H16 (notes 15 and 16), which is a hand proof under review,
plus six standard real-analysis theorems that chemlean cannot express.** Adding a rule for
any of them is a separate chemlean pull request, which this task forbids. Hence
`proved-conditional`, `strict_closed=false`. The seven hand proofs in section 3 are
complete *as mathematics under H16*; they are not machine-checked.

## 7. What is discharged, and what remains

- **The effective section.** Fully assembled with explicit `S0` and a valid `B` (corrections
  i-iii); every algebraic core is machine-checked. The statement is true: a larger `B` or
  `S0` always works.
- **The seven sorries.** Each has a complete hand proof (section 3) resting on H16 + J4.
  None is discharged into the program; they are the obstruction of section 6.
- **Resolved.** A non-exponential `B` (polynomial in the data) exists via the regularised
  flow (5a); the membership is rationally decidable (5b).
- **Open, untouched.** The exact equality `Rdot = v*` (P2) is not here. Whether H16 is
  correct is not decided here. Node A does not close: this is one admission interface.

This leaf supersedes the first draft of the same stem and the r31 half of
[b4-a-admission-later-section-constants](b4-a-admission-later-section-constants.md): it
states the corrected `B` (the first-draft `B` was not a valid transport constant) and the
two strengthenings. It does not close node A and does not decide any rational start.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-effective-section.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-effective-section.chem.py
uv run ruff check three_bodies/leaves/b4-a-admission-effective-section.chem.py
uv run ruff format --check three_bodies/leaves/b4-a-admission-effective-section.chem.py
```

Recorded exactly:

- `uv run chemlean`: `not finished (30 theorems; resting 7 on sorry, 19 on assumptions)`.
- `--sorries`: lists exactly the seven named steps: `kepler_flow_variation_bounds`,
  `neighbourhood_segment_in_D_prime`, `transport_estimate_with_B`,
  `spin_and_energy_persist_on_ascent`, `cone_improvement`, `critical_shot_exists`,
  `spin_floor_from_hit_floor`. No other step rests on one. The 19 "assumptions" are the
  `given` hypotheses of the exact cores.
- `ruff check` and `ruff format --check` on the program: pass. (The first repair round
  deferred these; they were applied here. The 13 `SIM300` Yoda-condition rewrites and the
  format are logic-preserving: the chemlean header is unchanged, `30 theorems; 7 sorry;
  19 assumptions`.)

`pytest` was not run: no test touches this leaf. The general-theorem `--sorries` check was
started but not completed within the check window (it is a long computation); no file there
was changed. No node closes.
