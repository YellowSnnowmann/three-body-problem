# h4-k9-uc-circular-kick-extension: the kick at inner eccentricity e = 0

Leaf `h4-k9-uc-circular-kick-extension` (serves k9-uc, kind new-math, tractability 2/5).
Program: [h4-k9-uc-circular-kick-extension.chem.py](h4-k9-uc-circular-kick-extension.chem.py)
(13 theorems, 3 `sorry`; `uv run chemlean` says "not finished", `--sorries` lists the three, sec 7).

**Status: reduced.** The noncircular kick formula of
[r3-k9-uc-uc-kick-formula-and-sign](r3-k9-uc-uc-kick-formula-and-sign.md) has leading
coefficient `Y_1(e) ~ -(3/2) e`, which vanishes at `e = 0`. So that formula alone omits a
genuine U_c boundary case. This leaf supplies the missing mechanism and is honest about what
remains open:

* Shown. For a circular inner orbit the first-order (in `gamma`) kick is a pure `k = 2`
  harmonic (sec 2). The quadrupole tide is 2:1 symmetric and drives **no** first-order
  eccentricity (sec 3); the octupole tide breaks that symmetry and drives a nonzero DC
  eccentricity `c_0` (sec 3). The induced `k = 1` kick then has the **same exponent**
  `n P^(3/2)/(3 sqrt K)` as the noncircular leading term, a nonzero phase-dependent sign,
  and is second order in `gamma` (sec 4). The small-`e` formula and the induced term join
  continuously, with no uncovered interval (sec 5).
* **Open.** The lemma's central clause — that the remainder is smaller than the induced
  amplitude — is **not** proved. It is the lower-bound-with-exact-constant problem
  (exponentially small splitting), and it is a named `sorry` (sec 6). The literal lemma is
  therefore **not** established here.

## Joins made by reading (no program checks them)

1. Units and symbols of note 95 sec 1, as read in
   [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md): `G(m1+m2) = 1`,
   `K = 1 + gamma` (`gamma = m3/(m1+m2)`), `E = eps + rho B - Psi` conserved, `P = H^2/K`,
   outer pericentre `r_p = P/2` on a near-parabola, and the parabola parametrisation
   `R = r_p (1 + eta^2)`, `t = tau (eta + eta^3/3)`, `tau^2 = 2 r_p^3 / K`. Read there, not
   re-derived here.
2. The first-order energy-change integral for the quadrupole tide,
   `delta(eps) = -(3 gamma/4) Re int (r/a)^2 e^{2 i theta} d_t g dt`, `g = R^{-3} e^{-2 i Theta}`,
   with the Fourier coefficient of `(r/a)^2 e^{2 i theta}` at `e^{i k l}` called `Y_k`. Hand
   derivation in r3-k9-uc-uc-kick-formula-and-sign sec 3; used, not re-derived.
3. The nearest-singularity location of the outer kernel at `eta = +- i`, i.e. `Im t = 2 tau/3`,
   and the saddle asymptotics `J_+(x) = (4 sqrt(pi)/3) x^(3/2) e^{-2x/3} (1 + O(1/x))`. Read
   from r3-k9-uc-uc-kick-formula-and-sign sec 4; its `O(1/x)` remainder is re-stated as a
   `sorry` here (sec 7).
4. The linearised Kepler equation about the circular orbit and the polar multipole force
   components (sec 2, 3 below): derived by hand here from `Phi_l = -gamma r^l R^{-(l+1)} P_l(cos psi)`,
   `F = -grad Phi`. The triple-angle identity `cos 3 psi = 4 cos^3 psi - 3 cos psi` is
   re-checked at exact-amplitude points in the program.
5. `|D^3 (1/|x|)| <= 6/|x|^4` and the convergence of the multipole series for `r < R`.
   Textbook (Banach polarisation), not read.

Sources and read status:

* Read: [r3-k9-uc-uc-kick-formula-and-sign](r3-k9-uc-uc-kick-formula-and-sign.md) in full
  (sections 1 W5, 5, 8 as the brief asked);
  [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md) sec 0 to 3, 5, 6;
  [r3-k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md)
  the header and sec 4, 5; chemlean `docs/specs/language.md`.
* Quoted only, **not read; nothing rests on them**: Heggie 1975 (slow-flyby energy exchange),
  Roy and Haddow 2003, Petrosky and Broucke (Kepler map). Their result is re-derived at first
  order from the multipole tide in r3-k9-uc-uc-kick-formula-and-sign sec 3, so no first-order
  statement depends on them; the remainder theorem of sec 6 is exactly what they would be
  asked for by the parent and is not read. Herman and the other H5 to H7 analyses are quoted
  through H-ROUND2.md only.
* No paper behind the induced-eccentricity computation of sec 3 was read. It is derived here
  from the tide potential; the standard "octupole drives eccentricity" lore is not invoked as
  a premise.

## 0. Setting

Inner relative orbit `z = r e^{i theta}` of the pair (`mu = G(m1+m2) = 1`), energy
`eps = |u|^2/2 - 1/r`. Third body at `R(t)`, polar angle `Theta(t)`, `gamma = m3/(m1+m2)`,
`K = 1 + gamma`. The tide potential (multipole expansion of `-gamma/|R-r|`, `r < R`) is

    Phi = -gamma sum_{l >= 2} r^l R^{-(l+1)} P_l(cos psi),   psi = theta - Theta.

Write `z = z0 + z1`, `z0 = a e^{i l}`, `l = l0 + n t`, `n = a^{-3/2}` (circular reference
orbit). The first-order kick of the inner energy over the flyby is
`delta(eps) = -(3 gamma/4) Re int (r/a)^2 e^{2 i theta} d_t g dt` (join 2). Its size is set
by the harmonic of `(r/a)^2 e^{2 i theta}` at `e^{i l}` — the `Y_1` term — carried by the
kernel `g = R^{-3} e^{-2 i Theta}`.

## 1. What the lemma needs, precisely

The noncircular corrected statement (K) of r3-k9-uc-uc-kick-formula-and-sign sec 1 reads

    delta(B) = -(1/rho) A_1(P) (sin(l0 + 2 varpi) + o(1)),
    A_1 = gamma a^2 |Y_1(e)| sqrt(pi) n^(5/2) (2/K)^(5/4) (P/2)^(3/4) exp(-n P^(3/2)/(3 sqrt K)).

Its prefactor is `|Y_1(e)|`. For the unperturbed circular orbit `Y_1 = 0` identically (sec 2),
and for small `e`, `Y_1(e) ~ -(3/2) e` (r3-k9-uc-uc-kick-formula-and-sign sec 5, float table).
So (K) gives the kick `= 0` on `U_c-circular`, which is false: the circular launch is a real
input and the tide changes the inner energy by a definite amount. The corrected extension asks
for a uniform statement on `0 <= e < 1 - e_in0`.

**Corrected statement (K').** Fix `e_in0` in `(0,1)`. There are `P_1`, and for
`e_in` in `[0, 1 - e_in0]`, `a` in `[1/2, 2]`, an outer near-parabola of semi-latus rectum
`P` in `[P_1, C0 (ln S)^(2/3)/K]`, `P <= sqrt S`, the change of outer energy between
consecutive apocentres is

    delta(B) = -(1/rho) A(P, e_in) (sin(alpha) + o(1)),
    A(P, e_in) = gamma a^2 |Y_1^{tot}(e_in)| sqrt(pi) n^(5/2) (2/K)^(5/4) (P/2)^(3/4) exp(-n P^(3/2)/(3 sqrt K)),
    |Y_1^{tot}(e_in)| = (3/2) e_in + |Y_1^{ind}|,   Y_1^{ind} != 0, a fixed O(gamma (a/R_p)^4) constant,

`alpha = l0 + (phase of Y_1^{tot})`, and the `o(1)` is as `P -> infinity`, uniform in
`(a, e_in, l0, varpi)`. The near-circular end `e_in -> 1 - e_in0` is untouched: it is the
noncircular formula, tied to the inner-floor margin as in r2-g6b sec 2 (the pair stays bound,
`a_inner` in `[1/2, 2]`, so the `e -> 1` boundary is handled there and is not re-opened here).

What this leaf supplies is `|Y_1^{tot}|` nonvanishing and continuous through `e_in = 0`, and
the exponent. What it does **not** supply is the `o(1)`.

## 2. The circular orbit's first-order kick is a pure k = 2 harmonic

For the unperturbed circular orbit `r = a`, `theta = l`, so

    (r/a)^2 e^{2 i theta} = e^{2 i l}.

Its Fourier series in `l` has one term, at `k = 2`. Hence every `Y_k` with `k != 2` vanishes,
in particular `Y_1 = 0`. Program `circular_orbit_is_a_pure_second_harmonic`: the mean of
`e^{i l}` over the sixth roots of unity is zero, i.e. `< e^{2 i l} e^{-i l} > = 0`.

With the kernel exponent (join 4) the `k = 2` term decays as `exp(-2 n P^(3/2)/(3 sqrt K))`
— **twice** the noncircular exponent. Program `harmonic_k_decay_exponent` proves the general
identity: the `k`-th harmonic has saddle value `(2/3) k n tau` with
`((2/3) k n tau)^2 9 K = k^2 n^2 P^3`, so it decays as `exp(-k n P^(3/2)/(3 sqrt K))`;
`k_one_exponent_is_the_base_rate` records the `k = 1` case `X = n P^(3/2)/(3 sqrt K)`.
So the first-order circular kick is *faster* than any `k = 1` term and cannot be the observed
`U_c` circular kick (r3-k9-uc-uc-kick-formula-and-sign sec 8, quoted in sec 8 below).

## 3. The tide-induced eccentricity: quadrupole is symmetric, octupole is not

Linearise Kepler about the circular orbit. With `|z0| = a`, `n^2 = 1/a^3`, a two-line
expansion of `-z/|z|^3` gives

    z1'' + (n^2/2) z1 + (3 n^2/2) e^{2 i l} z1bar = f,      f = (F_r + i F_theta) e^{i l},
                                                             (evaluated on the circular orbit)

where `F_r`, `F_theta` are the polar components of the tide force. Write
`z1 = sum_m c_m e^{i m l}` and `f = sum_m f_m e^{i m l}`. (Join 4.) The DC (m = 0) coefficient
`c_0` is the eccentricity: for a weakly eccentric Kepler orbit `z1^{DC} = -(3/2) a e e^{i varpi}`,
so `Y_1 = (2/a) c_0`. Thus the induced `Y_1` is exactly the DC eccentricity the tide drives.

### 3a. Quadrupole (l = 2): 2:1 symmetric, no first-order eccentricity

`Phi_2 = -(gamma/4) r^2 R^{-3} (1 + 3 cos 2 psi)`, so
`F_r = (gamma/2) r R^{-3} (1 + 3 cos 2 psi)`, `F_theta = -(3 gamma/2) R^{-3} sin 2 psi`.
On the circular orbit (`r = a`, `psi = l - Theta`),

    (F_r + i F_theta) e^{i l} = (gamma/2) R^{-3} [ a e^{i l} + (3(a-1)/2) e^{3 i l} + (3(a+1)/2) e^{-i l} ].

The exponents are exactly `{1, 3, -1}`: **no `m = 0` and no `m = 2` source**
(program `quadrupole_force_has_three_harmonics`). The `m = 0` and `m = 2` equations are then

    (n^2/2) c_0 + (3 n^2/2) c_2bar = 0,     -2 n^2 c_2 + (3 n^2/2) c_0bar = 0,

which give `c_0 = -3 c_2bar` and `c_2bar = (3/4) c_0`, hence `c_0 = 0`
(program `quadrupole_forces_no_dc_eccentricity`). So **the quadrupole drives no DC
eccentricity at first order**, in exact agreement with `Y_1^{quad} = 0` for the circular orbit.
This is the reason the entire first-order circular kick is the `k = 2` harmonic of sec 2, and
it is the load-bearing correction: the "induced eccentricity" is not a quadrupole effect.

### 3b. Octupole (l = 3): symmetry broken, nonzero DC eccentricity

`Phi_3 = -gamma r^3 R^{-4} P_3(cos psi)` with `P_3(t) = (5 t^3 - 3 t)/2 = (3 cos psi + 5 cos 3 psi)/8`
(program `legendre_third_expansion`, `triple_angle_identity_exact`). Its polar force on the
circular orbit is

    F_r^{(3)} = (3 gamma a^2 / (8 R^4)) (3 cos psi + 5 cos 3 psi),
    F_theta^{(3)} = -(gamma a^2 / R^4) [ (3/8) sin psi + (15/8) sin 3 psi ].

Now collect the `m = 0` part of `(F_r^{(3)} + i F_theta^{(3)}) e^{i l}`. Using
`e^{i l} cos psi = (e^{i(2 l - Theta)} + e^{i Theta})/2` and
`e^{i l} sin psi = (e^{i(2 l - Theta)} - e^{i Theta})/(2 i)` (program
`octupole_carries_a_dc_harmonic`), and `e^{i l} cos 3 psi`, `e^{i l} sin 3 psi` carry only
`m = 4, -2`:

    f_0^{(3)} = (gamma a^2 / R^4) [ (3/8)(3)(1/2) e^{i Theta} - i ( (3/8)(i e^{i Theta}/2) ) ]
              = (gamma a^2 / R^4) [ (9/16) e^{i Theta} + (3/16) e^{i Theta} ]
              = (3/4) (gamma a^2 / R^4) e^{i Theta}.                                  (3b.1)

The octupole has a nonzero `m = 0` source, with phase `Theta` (the outer pericentre direction).
The `m = 0` equation then gives, to leading order (`c_2bar` subdominant),

    c_0 = (2/n^2) f_0^{(3)} + O(n^{-2} c_2bar) = (3/2) gamma a^2 n^{-2} R^{-4} e^{i Theta}
        = (3/2) gamma a^5 R^{-4} e^{i Theta}      (n^{-2} = a^3).                  (3b.2)

So the octupole drives a DC eccentricity `e_ind = O(gamma a^4 R_p^{-4})` (from `|Y_1^{ind}| =
(3/2) e_ind` and `Y_1^{ind} = (2/a) c_0`), nonzero, with phase `e^{i Theta}`; on `a ~ 1` this
is `O(gamma (a/R_p)^4)`.

**Order comparison (hand).** The quadrupole's DC eccentricity is driven only at second order,
through the flyby's slow time-dependence: the `m = 2` equation gains `4 i n c_2'`, giving
`c_0^{(quad)} = (24 i / (13 n)) c_2bar'`, of size `~ gamma a^2 R^{-3}/(n^3 tau)`. The octupole
value (3b.2) is larger by a factor `~ n^3 tau a^3 / R ~ (n a)^3 tau / R = tau/R ~ R_p^{1/2}`.
So the octupole is the leading source of the induced eccentricity on `U_c-mid`. (This
comparison is by hand; the leading constant of (3b.2) is a named `sorry`, sec 7.)

## 4. The induced k = 1 kick: exponent, amplitude, sign, order

Put `Y_1^{ind} = (2/a) c_0`. By (3b.2), `|Y_1^{ind}| = O(gamma a^4 R_p^{-4})`, nonzero, phase
`e^{i Theta}`. The `k = 1` part of the kick (join 2) is

    delta(eps)_ind = -(3 gamma/4) Re [ Y_1^{ind} e^{i l0} (-i n) G(n) ],
    G(n) = tau r_p^{-3} J_+(n tau),    J_+(x) = (4 sqrt(pi)/3) x^{3/2} e^{-2x/3} (1 + O(1/x)),

and `n tau = n P^(3/2)/(2 sqrt K)`. With `G(n) > 0` real,

    delta(eps)_ind = (3 gamma/4) |Y_1^{ind}| n G(n) sin(l0 + Theta + O(1/x))
                   = C_ind(P, gamma, a) sin(l0 + Theta) (1 + O(1/(n tau))),

    C_ind = (3 gamma/4) |Y_1^{ind}| tau r_p^{-3} (4 sqrt(pi)/3) (n tau)^{3/2} e^{-n P^(3/2)/(3 sqrt K)}.

**Exponent.** By program `k_one_exponent_is_the_base_rate`, the factor `e^{-2 n tau/3}` equals
`exp(-n P^(3/2)/(3 sqrt K))`: the induced `k = 1` term has the **same exponent** as the
noncircular leading term, and half the exponent of the first-order circular `k = 2` term.

**Amplitude.** `|Y_1^{ind}| != 0` and `C_ind > 0`. The induced kick is second order in the
tide: one power of `gamma` sits in `Y_1^{ind}` (3b.2), one in the prefactor `3 gamma/4`. So
`C_ind = O(gamma^2)`. Carrying the powers (`r_p = P/2`, `tau = P^(3/2)/(2 sqrt K)`,
`n = a^{-3/2}`) through `C_ind = (3 gamma/4) |Y_1^{ind}| n tau^{5/2} r_p^{-3} (4 sqrt(pi)/3)` gives

    C_ind = (384 sqrt(pi) / 4^(5/4)) gamma^2 a^(5/2) P^(-13/4) K^(-5/4) (1 + O(1/(n tau))),

i.e. a power `P^(-13/4)`, below the first-order `P^(-3/4)` (which is why the induced term
dominates only through its slower exponential, sec 2).

**Sign.** `alpha = l0 + Theta`; the two factors `l0` (inner launch phase) and `Theta` (outer
pericentre direction) are independent, so `sin(alpha)` sweeps both signs as `l0` varies
(program `sinusoid_with_nonzero_amplitude_takes_both_signs`). This is the lemma's "nonzero
phase-dependent sign".

**Prograde / retrograde.** Prograde takes `sigma = +1`, `k = +1` dominant; retrograde is the
mirror `(sigma, k) -> (-sigma, -k)` and takes `k = -1` with the same exponent
(r3-k9-uc-uc-kick-formula-and-sign sec 4). Both indices `k = +-1` therefore occur; both have
exponent `n P^(3/2)/(3 sqrt K)`.

## 5. Matching to the small-e noncircular formula, with no uncovered interval

For `e > 0` the first-order circular term is not the whole story: `(r/a)^2 e^{2 i theta}` has
its `k = 1` coefficient `Y_1^{noncirc} = -(3/2) e` (join 2, sec 5 there). The total `k = 1`
coefficient is the sum of the noncircular and induced parts,

    Y_1^{tot}(e) = -(3/2) e + Y_1^{ind},     |Y_1^{tot}(e)| = (3/2) e + |Y_1^{ind}| + O(e gamma),

which is continuous in `e` on `[0, 1 - e_in0]`, equals `|Y_1^{ind}| > 0` at `e = 0`, and grows
with `e`. Program `leading_coefficient_is_positive_for_every_e` shows `(3/2) e + |Y_1^{ind}|`
is positive for every `e >= 0` and equals `|Y_1^{ind}|` at `e = 0`. So the noncircular formula
on `e in [e_in0, 1 - e_in0]` and the induced term on `e = 0` join with **no gap**; the
cross-over is at `e ~ gamma (a/R_p)^4`, where the two contributions are comparable.

**Floor margin.** The `e -> 1 - e_in0` end is not re-opened: the inner-floor margin analysis
of r2-g6b sec 2 keeps the pair bound (`a_inner in [1/2, 2]`), which is exactly the range the
noncircular formula is stated on. The extension only adds the `e = 0` end.

## 6. What is open: the remainder

The statement (K') still contains an `o(1)`. It is **not** proved here. Precisely:

**(Rem-circ).** With `delta(eps)` the true change of the osculating inner energy of the real
planar three-body flow between two far apocentres, inner elements `(a, e, l0, varpi)`,
`e` in `[0, 1 - e_in0]`, outer semi-latus rectum `P` in `[P_1, c-dependent bound]`,

    | delta(eps) - C_ind sin(l0 + Theta) | <= o(1) C_ind,     o(1) -> 0 as P -> infinity,

uniformly in `(a, e, l0, varpi)` and in `S >= P^2`.

Why it is not here. Every competitor must be smaller than `C_ind`:

1. The first-order circular `k = 2` term is `exp(-n P^(3/2)/(3 sqrt K))` *smaller* than the
   induced `k = 1` term (sec 2, sec 4): ratio `o(1)`. Shown.
2. The steepest-descent remainder `O(1/(n tau))` of `J_+` is smaller than 1 for large `n tau`:
   named `sorry` `outer_kernel_asymptotics_with_remainder` (small, steepest descent).
3. The higher-order induced terms (extra powers of `gamma`, `a/R_p`) are algebraically smaller:
   plausible from (3b.2), not carried out to all orders.
4. The genuine obstruction is the *real-orbit* remainder: the true flow is not the linearised
   response of sec 3. The inner binary collision singularities sit at complex time of order
   `1` (my estimate from the Kepler orbit, not checked here), **not** small against `P^(3/2)`,
   so a plain contour shift to the nearest singularity of the true flow has rate `O(1)`. The
   exponent `n P^(3/2)/(3 sqrt K)` is recovered only after an averaging (normal-form) step
   that removes the inner angle to an exponentially small remainder. That step, with a remainder
   smaller than the first term and an exact constant, is a Neishtadt / Gelfreich-Treschev-type
   theorem. I know of no proof for the planar Kepler-pair problem, and the quoted Heggie /
   Roy-Haddow results (join 5) are physics-level, not remainder theorems. **Nothing in this repo
   proves (Rem-circ)**; it is the same open heart flagged by r3-k9-uc-uc-kick-formula-and-sign
   sec 6.

Consequence: item 4 is exactly the clause "remainder smaller than that amplitude." Since it is
open, the lemma (K') is a reduction, not a theorem. The scalar and leading-order content above
is what this leaf adds.

## 7. The three sorries (`--sorries`)

`uv run chemlean --sorries` lists three (13 theorems; the run ends "not finished"):

1. `real_orbit_follows_the_induced_kick_to_o_one`: (Rem-circ), sec 6. **Open.**
2. `forced_eccentricity_leading_constant`: the leading constant of the octupole-driven DC
   eccentricity (3b.1), (3b.2) — collected only to the power of `gamma` and `R` here, not to a
   closed geometric constant. Small.
3. `outer_kernel_asymptotics_with_remainder`: the `O(1/x)` remainder of `J_+` (join 3). Small,
   steepest descent; inherited from r3-k9-uc-uc-kick-formula-and-sign.

None is hidden under another step. No chemlean or Lean change was made; `general_theorem.chem.py`
was not run, since no file but this pair was changed.

## 8. Float evidence (a guess, not a proof)

Quoted from r3-k9-uc-uc-kick-formula-and-sign sec 8 (my own run there; the script is not kept in
the repo). Restricted planar problem, `gamma = 0.01`, `K = 1.01`, inner `a = 1` (`n = 1`),
`r_p = 3, 4, 5`:

    r_p:                3          4          5
    real |delta eps|   6.9e-5     3.0e-6     1.3e-7
    first-order k=2    2.8e-5     1.8e-7     5.6e-10

The real kick's rate per unit `r_p^(3/2)` is close to `1.0` (the `k = 1` value `0.943`), not
`1.886` (the `k = 2` value): the real circular kick is dominated by a `k = 1`-rate term, which
the first-order `k = 2` formula is not. The ratio real/formula grows with `r_p` (2.5, 17, 230),
the signature of a slower-decaying `k = 1` component. This is **evidence, not proof**: eight
phases at two turns of `alpha` see only some harmonics (the octupole and higher multipoles are
not small at `r/R = 0.2` to `0.4`), the range is a tiny stretch of `P` (8 to 12), and the
`gamma = 0.01` value is a single mass, so the `gamma`-scaling (`gamma^2` for the induced term)
is not tested. The float does **not** distinguish the octupole-first-order mechanism of sec 3
from a quadrupole-second-order one, and neither does it bound the remainder of sec 6.

I ran no new float here. The one numerical check I ran (a direct estimate of the oscillatory
integral `int (1+eta^2)^{-2} e^{i n tau (eta + eta^3/3)} d eta`) is consistent with the saddle
rate `e^{-2 n tau/3}` at `n tau = 5, 10, 20`; it is a check of join 3, not of (Rem-circ), and is
not kept.

## 9. What this gives k9-uc

The circular-orbit boundary case of `U_c` is **not** `delta(eps) = 0`. It is a genuine `k = 1`
kick with exponent `n P^(3/2)/(3 sqrt K)`, amplitude `O(gamma^2 a^(5/2) P^(-13/4))`, and a
phase-dependent sign. The mechanism is the symmetry-breaking (octupole) tide, not the
quadrupole, which is 2:1 symmetric and drives no eccentricity. **If** (Rem-circ) holds, then
by the intermediate-value theorem in the inner launch phase some circular launches give
`B' in (-S^{-c'}, 0)` and the third body reaches `R >= S^{c'}` for any chosen `c'`, so
`R <= S^c` is false on the circular boundary of `U_c-mid` — the same conclusion as the
noncircular case, now with the `e = 0` case covered. Without (Rem-circ), only the exponent and
the sign are theorems, and even the amplitude's leading constant is a `sorry`; the all-time
bound is not proved false by this leaf.
