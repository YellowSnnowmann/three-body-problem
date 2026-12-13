# b4-s1-excursions-repair-dr-uniform

Group `s1-excursions`, node S1 (inner passages during an excursion). Kind: repair (new-math,
integration). Inventory residual covered: **s1-excursions-r2** of `B-NONH-AUDIT.md` s.3 — "DR
uniform in the turn radius `B`". Program: `b4-s1-excursions-repair-dr-uniform.chem.py`.

**Status: proved-conditional. `strict_closed = false`.** The lemma — the pointwise drift over one
excursion and over the true final leg, uniform in `B`, with the loss `Loss <= C_L S^(-3/2)` and the
one-trip threshold — is proved. Every scalar step is machine-checked (21 theorems, **no `sorry`**,
no open reduction). The proof rests on two external inputs of analysis (Input C, multivariable
calculus; Input O, the smooth Kepler flow) that cannot be stated in chemlean; that is the precise
obstruction to a strict closure, and it is written out in section 9.

This leaf **supersedes** `b4-s1-excursions-dr-uniform` (which carried the `sorry`
`two_sided_spin_sharpness_H3`) and does not edit it. Three defects of the earlier attempts are
fixed here:

1. **The earlier `axis_drift_bound` proved nothing.** It returned the identity `X == X` with the
   real inequalities only in its `using` list, so it "checked" `2 a_hi^2 deps == 2 a_hi^2 deps`.
   Here the bound `|a - a0| <= 2 a_hi^2 deps / kappa` is proved for real (both one-sided
   inequalities, then divide by `kappa > 0`). Section 2.
2. **The claim "the shrunk interval is not needed" was too strong.** For `a0` near `a_hi`,
   `eps(t) <= eps0 + deps` only gives `a(t) <= 2 a0`, not `a(t) <= a_hi`; the constant
   `2 a_hi^2 C_eps / kappa` is valid on the shrunk interval `a0 <= a_hi - da`. Off it, a factor-2
   version `|a - a0| <= 4 a_hi^2 deps / kappa` holds on the whole admitted set. Section 3.
3. **The threshold theorem used the wrong variable.** The earlier `loss_below_quarter_margin`
   assumed `Loss * S <= C_L` together with `j_* S >= 4 C_L`, i.e. `S >= 4 C_L/j_*` — a stronger
   condition on `S` than the stated `S >= (4 C_L/j_*)^(2/3)`. Here it is stated with `T = S^(3/2)`
   as it belongs: `Loss <= C_L/T` and `T >= 4 C_L/j_*`. Section 8.

The earlier version's two correct findings are kept: the **spin-force coefficient** carries **two**
powers of `r` (`CF = C1 r_+^2 = 8 m3 a_hi^2/s^3`, not the sibling's one-power `6.6 C1 a_hi`), and
the sharpness theorem H3 is **off the path** of the upper bound, the loss and the threshold.

## Sources and their read status

| Source | Read? | Supplies |
| --- | --- | --- |
| `s1-tidal-force-and-potential-bounds-general.md` s.1-5 | **read in full** | the tidal force/potential bounds `|T| <= C1 r/R^3`, `|Psi*| <= C4 r^2/R^3`, `|grad_Y Psi*| <= C5 r^2/R^4` as hand proofs over Taylor's theorem |
| `b4-s1-excursions-repair-source-inputs.md` s.1-6 | **read in full** | the same bounds re-derived with explicit mass constants and the note-87 recovery; its Inputs C and O are the obstruction named in section 9 |
| `s1-spin-and-energy-drift-whole-excursion.md` s.1-4 | **read in full** | Lemma I (radial clock, every `v0`, every energy) and Theorem A (energy), hand proofs |
| `r2-g1-drift-pointwise-from-integrals.md` s.1-5 | **read in full** | the scalar chain `|s'| -> I3 -> ds`, the exact identity `kappa(a-a0) = 2 a a0 (eps-eps0)`, the loss `Loss = 2 s_max ds + kappa d^2 da/a_lo^2` |
| `r2-g1-drift-uniform-S-star.md` | **read in full** | the one-trip statement, the threshold `S >= (4 C_L/j_*)^(2/3)`, the shrunk interval `a(t0) in [a_lo+da, a_hi-da]`; its `sorry DR_uniform_in_B` is what this leaf discharges |
| `s1-escape-and-return-endpoint-hypotheses.md` s.1-2 | **read in part** | the DR statement as the S1 hand-over's named hypothesis; NOHIT under which DR is read |
| `b4-s1-excursions-dr-uniform.md` | **read in full** | the sibling this leaf repairs; its constants `C_a`, `C_s = 6.6 C1 a_hi` (corrected here), its H3 `sorry` |
| `LEAF_B.md` nodes S, S1, M1; `CONTINUE.md`; `leaves/README.md`; `B-NONH-AUDIT.md` s.3 | **read** | the node, the residual r2, the status words, the same-section convention |
| `notes/87-b-grazing.md`, `notes/18-b-kepler-mean.md` | **quoted only, not read here** | their force constants only through the two source leaves above; nothing here rests on their wording |
| `m1o-reentry-same-pair-gap-floor.md`, `r2-g1-drift-scaling-general-range.md`, `r2-g1-drift-averaging-remainder-h3.md`, `r2-g1-drift-true-exponent-sharp.md`, `s1-far-gaps-and-pair-identity.md` | **not read here** | the earlier version cited these for the same `S^-3/2`, the scaling dictionary, the sharpness and the far-gap identity; nothing here rests on them |

No float run is used. Nothing here is a numerical claim.

## 1. Setting and statement

Fix once for all trips: masses `m1,m2,m3 > 0` (with `G` absorbed into the masses), the inner pair
`{i,j}` and `kappa = m_i + m_j`, the floor `d > 0`, the interval `d <= a_lo < a_hi`, the launch
margin `j_* > 0`, `theta in (0,1)`, `s := 1 - theta`, and `S0 := 2 a_hi / theta`. Write
`C1 = 2 m3/s^3`, `C4 = m3/s^3`, `C5 = 3 m3/s^4`, `C_eps = 270`, `c = 33/10`, `r_+ = 2 a_hi`. Write
`y = S^(-1/2)`, so `S^(-3/2) = y^3` and `S^(-3) = y^6`.

**Excursion.** Start at `R = S`, `v0 = R'(0) >= 0`. Run until the first time `T` at which `R`
returns to `S` from above, or for all `t >= 0` if it does not. The outer orbit may be a bound
ellipse of any apogee, a parabola, or a hyperbola. `R >= S` throughout.

**Final leg.** A departure with `R(t) -> infinity`, the pair `{i,j}` staying nearest and `R >= S`
for all `t >= t0`.

**Hypotheses.** NOHIT(`d`) on the interval (all gaps `>= d`), the pair `{i,j}` is the nearest pair,
and `r <= theta R`. On the admitted set the last two hold: `r <= a(1+e) < 2 a_hi` and `S >= S0`
give `r < 2 a_hi <= theta R`; NOHIT keeps the inner pair from colliding, so the osculating elements
`a, e, s` exist (and `a` stays in `[a_lo, a_hi]` on the shrunk interval; section 3 gives the general
form).

**Lemma DR (uniform in `B`).** There are `C_a, C_s > 0`, depending only on
`(masses, a_lo, a_hi, theta)`, such that for every `S >= S0`, every admitted excursion or final
leg, and every `t` on it:

    (a)  |a(t) - a(t0)|       <= C_a S^(-3),      C_a = 2 a_hi^2 C_eps / kappa,
    (b)  | |s|(t) - |s|(t0) | <= C_s S^(-3/2),    C_s = (33/10) CF,  CF = 4 C1 a_hi^2 = 8 m3 a_hi^2/s^3.

Neither constant contains `B`, `v0`, the outer energy, the duration `t - t0`, or the trip index.
Since `S^(-3) <= S^(-3/2)` for `S >= 1`, (a) also gives the `C_a S^(-3/2)` form of the task text;
the sharper exponent `3` is the true one of Theorem A.

**Loss and threshold.** With `s_max = sqrt(kappa a_hi)`,

    Loss = 2 s_max ds + kappa d^2 da / a_lo^2 <= C_L S^(-3/2),
    C_L  = 2 s_max C_s + kappa (d^2/a_lo^2) C_a = (33/5) s_max CF + 540 a_hi^2 d^2/a_lo^2.

So `S >= (4 C_L/j_*)^(2/3)` forces `Loss <= j_*/4`, hence `J(t) >= 3 j_*/4 >= j_*/2` at re-entry
and at every time of the final leg. The constants `C_a, C_s, C_L` are free of `B`, `v0`, the outer
energy, the duration and the trip index.

## 2. The axis drift (a), and the repaired bound

**The exact identity.** With `eps = -kappa/(2a)` and `eps0 = -kappa/(2 a0)`, multiply `2 a eps =
-kappa` by `a0`, `2 a0 eps0 = -kappa` by `a`, and subtract:

    kappa (a - a0) = 2 a a0 (eps - eps0),      exactly.                          (2.1)

Program `axis_difference_identity` (the equality, no case). With `a, a0 <= a_hi` we have
`a a0 <= a_hi^2`, so both `kappa(a-a0) <= 2 a_hi^2 deps` and `kappa(a0-a) <= 2 a_hi^2 deps` hold,
and dividing by `kappa > 0`:

    |a(t) - a(t0)|  <=  2 a_hi^2 |eps(t) - eps0| / kappa  <=  (2 a_hi^2 C_eps / kappa) S^(-3).

This is (a). It is checked for real by `axis_drift_bound` (section 9 records the non-vacuity test:
removing `|eps - eps0| <= deps` makes chemlean report the claim as unprovable).

## 3. The two interval forms of (a)

**Shrunk interval (the parent's hypothesis).** The parent `r2-g1-drift-uniform-S-star` s.1 launches
with `a(t0) in [a_lo + da, a_hi - da]`. Then `a(t) <= a0 + da <= a_hi`, so the hypothesis
`a <= a_hi` of section 2 holds and `C_a = 2 a_hi^2 C_eps/kappa`. The interval is entered as a
hypothesis of the lemma.

**Whole admitted set (no shrunk interval).** If `4 a0 deps <= kappa` then `eps(t) <= eps0 + deps <=
-kappa/(4 a0) < 0`, so the pair stays bound and `a(t) <= 2 a0` (program `axis_stays_bounded`). Then
`a a0 <= 2 a0^2 <= 2 a_hi^2`, and (2.1) gives

    |a(t) - a(t0)|  <=  4 a_hi^2 |eps(t) - eps0| / kappa  <=  (4 a_hi^2 C_eps / kappa) S^(-3).

Program `axis_drift_bound_no_circle`. So DR holds on the whole admitted set `a0 in [a_lo, a_hi]`
with `C_a` doubled. This corrects defect 2: the shrunk interval is not needed, but the constant is
`4 a_hi^2 C_eps/kappa` there, not `2 a_hi^2 C_eps/kappa`.

The condition `4 a0 C_eps S^(-3) <= kappa` is `S^3 >= 1080 a0/kappa`, true for `S >= S0` large; it
is absorbed into `S0`. No circular use of `a(t) <= a_hi` remains.

## 4. Energy: Theorem A (hand proof)

`eps = |u|^2/2 - kappa/r`, and along the true motion `eps' = u.T` (the Kepler part `-kappa q/r^3`
is orthogonal to `u`). With `T = grad_q Psi*` (Input C, section 5) we have the pointwise identity

    d/dt Psi*(q,Y) = u . T + grad_Y Psi* . V,      V = Y',   so
    eps(t) - eps(t0) = Psi*(t) - Psi*(t0) - int grad_Y Psi* . V dt.

Take absolute values. By section 5, `|Psi*| <= C4 r^2/R^3` and `|grad_Y Psi*| <= C5 r^2/R^4`, with
`r <= r_+ = 2 a_hi`. Also `|V| <= |v| + |h|/R` exactly, since `V = v N + (h x N)/R`. Lemma I
(section 6) gives `int |v| dt/R^4 <= (2/3) S^(-3)` and `int |h| dt/R^5 <= h_max S^(-3) I2 <=
3.3 h_max S^(-7/2)`. Hence

    |eps(t) - eps(t0)|  <=  2 C4 r_+^2 S^(-3) + C5 r_+^2 ( (2/3) S^(-3) + 3.3 h_max S^(-7/2) ).

For `S >= S0` large the `S^(-7/2)` term is absorbed, giving `|eps(t) - eps(t0)| <= C_eps S^(-3)`
with `C_eps = (2 C4 + C5) r_+^2 + 1`. In the normalised box (`m3 <= 1`, `a_hi <= 2`, `s >= 9/10`)
this is at most `270`: `8 a_hi^2 m3/s^3 + 8 a_hi^2 (3 m3/s^4)`-type terms sum below `270`
(program `energy_drift_constant`, exact rational check). The exponent `3` is what makes (a) sharper
than the crude `S^(-3/2)`: the radial part of `int |V| dt/R^4` is integrated exactly as `dR`, not
bounded by `|V| <= const`.

**The crude route, for reference.** Integrating `|eps'| <= 240/R^3` (the note-87 box constant) with
`I3 <= 3.3 S^(-3/2)` gives `|eps - eps0| <= 240 * 3.3 S^(-3/2) = 792 S^(-3/2)` (program
`crude_energy_bound`), hence `C_a = 2 a_hi^2 * 792/kappa` with exponent `3/2`, which already
suffices for `Loss = O(S^(-3/2))` and meets the task's stated exponent. Theorem A is kept because
it is the sharper (and the matched) route.

## 5. The spin-force bound, two powers of `r` (hand proof, Input C)

From Input C (the Taylor remainder along `Y + t q`, section 9) one gets the tidal force bound

    T(q,Y) = m3 [ F(Y - l2 q) - F(Y + l1 q) ],   |T| <= 2 m3 r / ((1-theta)^3 R^3) = C1 r / R^3,

`C1 = 2 m3/s^3`, on `r <= theta R` (hand proof in `s1-tidal-...` s.4 and re-derived in
`b4-s1-excursions-repair-source-inputs` s.5 with explicit mass constants). Here `s = 1-theta`.
Then `s = q x u` gives `s' = q x T` (the term `q' x u = u x u` vanishes) and

    |s'| = |q x T| <= |q| |T| = r |T| <= C1 r^2/R^3 <= C1 r_+^2/R^3 =: CF/R^3,   CF = 4 C1 a_hi^2.

**Two** powers of `r` enter. The sibling leaves wrote `|s'| <= C1 r/R^3` (one power) and hence
`C_s = 6.6 C1 a_hi`; against `|T| <= C1 r/R^3` that is valid only for `r <= 1` (`a_hi <= 1/2`). The
true value is `CF = C1 r_+^2 = 4 C1 a_hi^2 = 8 m3 a_hi^2/s^3`, larger by the factor `2 a_hi`.
Program `spin_force_coefficient` checks `CF = 4 C1 a_hi^2 = 8 m3 a_hi^2/s^3`. The box value
`CF = 48` (note-87 units) gives `C_s = (33/10) * 48 = 158.4 <= 160` (program `spin_constant_box`),
which matches the pointwise leaf's `ds <= 160 S^(-3/2)`.

## 6. The spin drift (b), and the outer clock Lemma I

**Lemma I (hand proof).** Ultimately the outer motion obeys `R'' = -Lambda/R^2` with `Lambda =
m_tot - |h|^2/R - R^2 N.U`, where `U = Y'' + m_tot N/R^2` is the outer remainder of Input C, and
`|Lambda - m_tot| <= H^2/S + 48 m_tot a_hi^2/S^2` on `r <= theta R` (hand proof in the source-inputs
leaf s.6). In the normalised box `G m_tot = 1`, `Lambda >= 1 - 26/S > 0` for `S >= S0`. So
`v = R'` is strictly decreasing, `R` turns at most once, and each leg is monotone.

Write `w(t) = v0 - v(t)`. Then `dw/dt = -v' = Lambda/R^2 > 0`, so `dt/R^2 = dw/Lambda` and

    I2 = int dt/R^2 = int_0^{w(t)} dw/Lambda <= W / (1 - 26/S),      W = v0 - v(t).

For the speed drop, `v v' = Lambda d(1/R)/dt`, so `d(v^2/2) = Lambda d(1/R)`; integrating and using
`|Lambda - 1| <= 26/S` and `TV(1/R) <= 2/S` gives `|v^2 - v0^2 - 2(1/R - 1/S)| <= 104 S^(-2)`. The
three exhaustive cases for `v0 >= 0`:

* **no turn** (throughout `v >= 0`, including `R -> infinity`): `v_inf^2 >= v0^2 - 2/S - 52/S^2`,
  so `W (v0 + v_inf) <= 2/S + 52/S^2` and `W^2 <= W v0`, giving `W <= (3/2) S^(-1/2)`;
* **turn, then return to `S`**: the turn needs `v0^2 <= 2/S + 52/S^2`, so `v0 <= (3/2) S^(-1/2)`;
  at return `v_r^2 <= v0^2 + 104 S^(-2)`, so `W = v0 + v_r <= 3.2 S^(-1/2)`;
* **turn, read before the return**: `W(t) <= 3.2 S^(-1/2)`.

Hence `I2 <= 3.2 y/(1 - 26/S) <= (33/10) y` for `S >= 1000` (program `final_leg_speed_drop_bounded`;
`3.2/(487/500) = 3.2854 <= 33/10`). `R >= S` gives `I_k <= S^{-(k-2)} I2`, in particular
`I3 <= (33/10) S^(-3/2)` (program `clock_moment_from_I2`), and on a monotone leg `|v| dt = |dR|`
gives `int |v| dt/R^4 = (1/3) int |d R^{-3}| <= (2/3) S^(-3)` (program
`radial_integral_finite_on_final_leg`). Nothing here uses the apogee or the duration.

**The spin drift.** By section 5 and the reverse triangle inequality plus the fundamental theorem of
calculus for the `C^1` vector `s` (no derivative of `|s|` at `s = 0` is taken),

    | |s|(t) - |s|(t0) |  <=  |s(t) - s(t0)|  <=  int_{t0}^t |s'| dt'  <=  CF I3.

The integrand `R^(-3)` is positive, so enlarging `[t0,t]` to the whole excursion only adds; this
makes the bound pointwise in `t`. With `I3 <= (33/10) S^(-3/2)`:

    | |s|(t) - |s|(t0) |  <=  (33/10) CF S^(-3/2) = C_s S^(-3/2),   C_s = (33/10) CF.

This is (b). Program `spin_drift_upper` (the arithmetic `ds <= CF I3 <= (33/10) CF y^3`).

## 7. Uniformity in the turn radius `B`, and the final leg

Nothing in (a) or (b) contains `B`, `v0`, the outer energy or the duration. The outer orbit enters
only through `I2, I3, int |v| dt/R^4`, and each is bounded by `W` and `S` alone: `I2 <= 3.3 y` with
`W <= 3.2 y`, `I3 <= S^(-1) I2`, and `int |v| dt/R^4 = (1/3) int |d R^(-3)| <= (2/3) S^(-3)`
because the total variation of `R^(-3)` over an outward-and-back excursion is at most `2 S^(-3)`,
**independent of the apogee `B`** (an outward-and-back leg changes `R^(-3)` from `S^(-3)` to
`B^(-3)` and back, a total of `2 S^(-3) - 2 B^(-3) <= 2 S^(-3)`; a final leg changes it by
`S^(-3)`). The energy enters only through `eps = -kappa/(2a)`, and the launch speed only through the
three-case split of section 6, which covers every `v0 >= 0`.

**The final leg.** Replace `[t0,t]` by `[t0, infinity)`. Every estimate above bounds an integral of
a positive integrand, so enlarging the interval only adds: `int_{t0}^infinity R^(-3) dt = S^(-1) I2
<= 3.3 S^(-3/2)`, `int_{t0}^infinity |v| dt/R^4 = (1/3) S^(-3)`, and `I2 <= W/(1-26/S)` with the
same `W` (the "no turn" case). So the final leg is the same DR with the same constants, supplying
the sublemma **TAIL** left open in `s1-escape-...` s.5 with no rate needed on `R(t)`.

## 8. Loss, threshold, re-entry margin; the matched constants

Call a launch *admitted with margin `j_*`* if `J(t0) >= j_*` and `a(t0) in [a_lo, a_hi]`, where
`J = |s|^2 - 2 kappa d + kappa d^2/a = (kappa/a)(q-d)(Q-d)`, `q = a(1-e)`, `Q = a(1+e)`. With
`s0 = |s|(t0) <= s_max = sqrt(kappa a_hi)` and `s2 = |s|(t)`, (b) gives `s2 >= s0 - ds`, so
`s2^2 >= s0^2 - 2 s_max ds` (program `spin_square_loss`; no `ds <= s0` is needed). With `a(t) <=
a0 + da` and `a0 >= a_lo > 0`, `kappa d^2/a(t) >= kappa d^2/a(t0) - kappa d^2 da/a_lo^2` (program
`inverse_axis_loss`). Adding, and using `da <= C_a S^(-3) <= C_a S^(-3/2)` (`S >= 1`),

    Loss = 2 s_max ds + kappa d^2 da/a_lo^2 <= C_L S^(-3/2),
    C_L  = 2 s_max C_s + kappa (d^2/a_lo^2) C_a = (33/5) s_max CF + 540 a_hi^2 d^2/a_lo^2.

Programs `loss_coefficient` (gives `Loss <= C_L y^3` with this `CL`) and `constants_matched`
(the exact identity above) and `count_matching` (the coefficients `33/5 = 2*(33/10)` from Lemma I
and `540 = 2*270` from Theorem A).

**The matched constants.** `C_s = (33/10) CF` uses Lemma I's `33/10` (section 6); `C_a =
2 a_hi^2 * 270/kappa` uses Theorem A's `270` (section 4). So `C_L` in the display is matched to
those two constants and to no other quantity.

Put `T = S^(3/2)`. Then `S >= (4 C_L/j_*)^(2/3)` is `T >= 4 C_L/j_*` (the map `x -> x^(2/3)` is
increasing), and `Loss <= C_L/T <= C_L/(4 C_L/j_*) = j_*/4` (program
`loss_below_quarter_margin`, stated with `T`). With `J(t0) >= j_*`,

    J(t) >= J(t0) - Loss >= 3 j_*/4 >= j_*/2    at re-entry and at every time of the final leg
                (program `margin_from_drift`).

This is the one-trip statement of `r2-g1-drift-uniform-S-star`, re-derived from DR rather than
assumed. The constants `C_a, C_s, C_L` are free of `B`, `v0`, the outer energy, the duration and
the trip index.

## 9. The two inputs, and the precise obstruction to a strict closure

Everything above is either machine-checked scalar algebra (the program) or a hand proof written in
sections 4 to 8. The two unproved inputs are exactly these, both taken from
`b4-s1-excursions-repair-source-inputs` s.1, and neither can be a program in chemlean:

* **Input C (multivariable calculus).** For a C³ map on an open set of `R^n`: the chain and product
  rules, the fundamental theorem of calculus on a segment, and Taylor's theorem with integral
  remainder `f(a+h) = f(a) + Df(a)h + int_0^1 (1-t) D^2f(a+th)[h,h] dt`, with the next order
  carrying `(1/2) D^2f(a)[h,h]` and `int_0^1 (1-t)^2 D^3f(a+th)[h,h,h] dt`. Instantiated at
  `F(z) = z/|z|^3` on `{z != 0}` and integrated along `Y + s q`, this yields: the field-derivative
  norms, the tidal bound `|T| <= C1 r/R^3`, the potential bounds `|Psi*| <= C4 r^2/R^3`,
  `|grad_Y Psi*| <= C5 r^2/R^4` with `grad_q Psi* = T` (section 5), and the outer remainder
  `|U|` and the identity `R'' = -Lambda/R^2` (section 6). All of that is the single Input C.
* **Input O (ODE flow regularity).** The inner Kepler field and the outer field are `C^infinity` on
  their open sets of definition; by smooth dependence of ODE solutions on initial data the flows
  are `C^infinity` in `(x, tau)` and, where the energy is negative and `s != 0`, complete and
  periodic. This gives the existence and regularity of the osculating elements `a, e, s`, and the
  algebraic identities `eps = -kappa/(2a)`, `|s|^2 = kappa a (1-e^2)` used in sections 2 and 8.

**Why not a program.** chemlean's language is polynomial identities in named unknowns and rational
inequalities, with a `change` rule for polynomial directional derivatives; per its own spec it has
no terms for the square root of an unknown, and "`exp` and `log` of an unknown are not in the
language." It has no vectors, no matrices, no integrals, no limits, and no term for the flow of an
ODE. So Input C cannot be stated (`F(z) = z (z.z)^(-3/2)` and its derivatives are not polynomial,
and the Taylor remainders are integrals of those), and Input O cannot be stated (`Phi` is not a
polynomial in `(x, tau)`, and the period `2 pi sqrt(a^3/M)` contains `sqrt` of an unknown). The
scalar consequences of C are checked (the norm polynomials, the constant bookkeeping); the step
from the state to the constant is a derivative and an integral. A new rule of proof belongs in
chemlean, with its part in `certificates.py`, its tests and an ADR, as a **separate pull request**,
which this leaf may not make. This is the precise obstruction: not a gap in the argument and not a
missing case, but the absence of a real-analysis layer. Hence `strict_closed = false`.

**Non-vacuity of the repaired bound.** `axis_drift_bound` and `axis_drift_bound_no_circle` were
tested by removing the hypothesis `|eps - eps0| <= deps`: chemlean then reports the claim as
unprovable ("cannot show `(- kappa a + kappa a0 + 2 ahi^2 deps)/kappa >= 0` for every case"), so
the theorems depend on their hypotheses and are not tautologies — unlike the previous version's
`axis_drift_bound`, which returned `X == X`.

## 10. What is not claimed; interfaces

The **exact size of `ds`** (that the exponent `3/2` is attained and `5/2` is false) is a separate
statement resting on the averaging remainder H3 (`r2-g1-drift-averaging-remainder-h3`) and a radial
family (`r2-g1-drift-true-exponent-sharp`); it is **not** on the path of (a), (b), the loss or the
threshold, and is left to those leaves. The
**sign or mean of the averaged torque** (the hit question) is not claimed. The **sum of losses over
trips and a fresh `j_*` at every launch** is node M1 / `CORE-c1-drift.md`, not this leaf: `Loss` is
a fixed `C_L S^(-3/2)` for a fixed `S` and does not shrink with the trip index. The **`J = 0`
equality case** (P2/P3) is separate: DR eats a positive margin and cannot turn `Loss = 0` into a
positive bound. The **interface to H**: none — DR is a single-excursion estimate and makes no
appeal to the polar band; no H leaf depends on it.

## 11. Program and exact results

`three_bodies/leaves/b4-s1-excursions-repair-dr-uniform.chem.py` checks, as exact arithmetic: the
axis identity (2.1) and the two real axis bounds `2 a_hi^2 deps/kappa` and `4 a_hi^2 deps/kappa`;
`a <= 2 a0`; `I3 <= (33/10) y^3`; the finite final-leg radial integral; the speed drop `<= 3.2 y`;
the spin upper bound `ds <= (33/10) CF y^3`; `CF = 4 C1 a_hi^2 = 8 m3 a_hi^2/s^3`; the box value
`3.3*48 = 158.4 <= 160`; the energy constant `<= 270`; the crude `792 S^(-3/2)`; the loss
`Loss <= C_L y^3`; the threshold `Loss <= j_*/4`; the margin `J >= 3 j_*/4`; and the matched
constant identity. It has **no `sorry`**.

Run (from the worktree `worktrees/leaf-b-leaves`):

    $ uv run chemlean three_bodies/leaves/b4-s1-excursions-repair-dr-uniform.chem.py
    DR uniform in B (repaired): scalar algebra checked, no sorry
    three_bodies/leaves/b4-s1-excursions-repair-dr-uniform.chem.py: ok (21 theorems; resting 20 on assumptions)

    $ uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-repair-dr-uniform.chem.py
    DR uniform in B (repaired): scalar algebra checked, no sorry
    three_bodies/leaves/b4-s1-excursions-repair-dr-uniform.chem.py: ok (21 theorems; resting 20 on assumptions)

`--sorries` lists **no** `sorry`: every theorem rests only on its `given` assumptions (the inputs of
Inputs C and O, entered as hypotheses). `uv run ruff check` and `ruff format --check` pass. No float
run supports any claim; every example is exact.

## 12. Files

* `three_bodies/leaves/b4-s1-excursions-repair-dr-uniform.chem.py` (this leaf's program).
* Supersedes `b4-s1-excursions-dr-uniform.md` (not edited). Related reads:
  `s1-tidal-force-and-potential-bounds-general`, `b4-s1-excursions-repair-source-inputs`,
  `s1-spin-and-energy-drift-whole-excursion`, `r2-g1-drift-pointwise-from-integrals`,
  `r2-g1-drift-uniform-S-star`, `s1-escape-and-return-endpoint-hypotheses`.
