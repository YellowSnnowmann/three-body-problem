# h4-k9-uc-real-kick-noncircular: the real apocentre-to-apocentre kick

Lemma `h4-k9-uc-real-kick-noncircular` (serves the core k9-uc, kind new-math).
Program: [h4-k9-uc-real-kick-noncircular.chem.py](h4-k9-uc-real-kick-noncircular.chem.py)
(16 theorems; `uv run chemlean` ends "not finished"; `--sorries` lists four, sec 7).

**Status: reduced.** Part P1 (the steepest-descent integral) and part P2 (the Hansen coefficient) are
discharged on the ranges stated below, P2 only up to `e = 9/10`. Part **P3, the normal-form remainder
with the same exponent, is open**, and it is the heart of the lemma: without it the real kick has only
an upper bound, not the lower bound the escape/refutation route needs. So the lemma is **not** proved,
and nothing here closes it. What is shown: the two analytic ingredients at the level stated, the exact
energy bookkeeping and sign, and the precise open statement P3. The program checks the scalar algebra
of P1, P2 and the bookkeeping.

## Joins made by reading (no program checks them)

1. **Units and symbols** of note 95 sec 1, as read in the neighbouring leaf r2-g6b-low-spin-plunge-Uc
   sec 1: `G(m1+m2) = 1`, `K = 1 + gamma` (`gamma = m3/(m1+m2)`), `nu = m1 m2`, `rho = gamma/(K nu)`,
   `E = eps + rho B - Psi` conserved, `B = |V|^2/2 - K/R`, `P = H^2/K`, outer pericentre `r_p = P/2` on
   a near-parabola. Read there, not re-derived.
2. **The parabola parametrisation and the first-order integral** (P1/P3 setup): `R = r_p (1 + eta^2)`,
   `t = tau (eta + eta^3/3)`, `tau^2 = 2 r_p^3/K`, and `delta(eps) = int d_t Phi dt` for the quadrupole
   tide. Derived by hand in r3-k9-uc-uc-kick-formula-and-sign sec 3, reproduced in sec 1 here.
3. **Hansen coefficients and the Bessel generating function.** `(r/a)^2 e^{i m f} = sum_k X_k^{2,m}(e)
   e^{i k l}` and `e^{(e/2)(z - 1/z)} = sum_n J_n(e) z^n` (`z = e^{iE}`). Textbook (Murray-Dermott,
   Watson), recalled, not read. The program recomputes the series exactly by two independent routes that
   agree (`bessel_route_agrees_with_direct_series`), so no value rests on the textbook.
4. **Steepest descent and Watson's lemma** with an explicit remainder, and the deformation of a contour
   across a pole of order four. Textbook, recalled, not read; the steps are written out in sec 2.
5. **The Kepler fall tracking.** The claim that the real orbit reaches pericentre near `P/2` with the
   outer elements within relative `O(P^-2)` is r3-k9-uc-uc-fall-tracks-kepler (proved-conditional there
   for `P >= 3*10^4` and `S >= P^3`). Used as the input curve for the kick; not re-derived here.
6. **The barrier/threshold identification.** That the kick range `A_1 >= rho|B|` coincides with the
   barrier interval `[-h_*, 5 h_*]` containing the launch is read from h77 Prop C through r2-g6b sec 3.
   Nothing in this leaf rests on it; it is context for sec 8.

## Sources and read status

* **Read**: LEAF_B.md sections H, H6, H7; H-README.md; H-ROUND2.md; H-ROUND3.md (k9 section in full);
  r3-k9-uc-uc-kick-formula-and-sign.md sec 1 to 8 (the leaf this one escalates, and sosries 1 and 2 of
  its program); r3-k9-uc-uc-fall-tracks-kepler.md sec 0 to 10; r2-g6b-low-spin-plunge-Uc.md in full;
  r3-k9-uc-uc-near-exact-test-and-statement.md in full; c2-m1-b3-eccentric-binary-first-mean-anomaly-
  harmonic.md sec 0 to 3 and its program (the Hansen/Taylor-model method, re-derived here); chemlean
  `docs/specs/language.md`.
* **Quoted only, not read, and nothing rests on them**: Heggie 1975; Roy and Haddow 2003; Petrosky and
  Broucke (Kepler map); Neishtadt (averaging); Arnold-Kozlov-Neishtadt; Lazutkin, Gelfreich, Treschev
  (exponential splitting). The task names Heggie/Roy-Haddow/Neishtadt as leads for P3; none was read,
  so none is cited as evidence. Notes 183 to 187, 95, 89, 129, 130, 181, 100, 101 are quoted only.
* **A float run is a guess, not a proof.** The numbers in sec 9 are quoted from the r3 leaves' runs and
  are evidence only. This leaf ran no new float integration.

## 0. The lemma, and what "resolve completely" requires

The task: for `e in [e0, 1-e0]`, prove

* **(P1)** `J_+(x) = (4 sqrt(pi)/3) x^(3/2) e^(-2x/3) (1 + O(1/x))` for `x -> +inf`;
* **(P2)** `Y_{+1}(e) = X_1^{2,2}(e)` and `Y_{-1}(e) = X_1^{2,-2}(e)` are nonzero (convergent
  Hansen/Bessel series);
* **(P3)** the true apocentre-to-apocentre change is `Delta B = -(A_{+1}/rho)(sin(l0 + 2 varpi) +
  o(1))`, uniformly in phase, `a in [1/2,2]`, `S >= P^2`, both senses, with the algebraic multipole and
  tide-at-apocentre errors included, where

      A_1 = gamma a^2 |X_1^{2,2}(e)| sqrt(pi) n^(5/2) (2/K)^(5/4) (P/2)^(3/4)
            exp(-n P^(3/2)/(3 sqrt K)),     n = a^(-3/2).

Verdicts: **P1 holds, with one correction** to its remainder (sec 2: the true remainder is `O(x^-1/2)`,
not `O(1/x)`; still `o(1)`). **P2 holds on `(0, 9/10]`** for both coefficients; the range `(9/10,1-e0)`
is open (sec 3). **P3 is open** (sec 4). Hence the lemma is reduced, not proved.

## 1. The first-order integral, with constants

Inner relative orbit `r(t)`, Kepler, `eps = |u|^2/2 - 1/r`. Third body at `R(t)`, polar angle `Theta(t)`.
Quadrupole tide per unit reduced mass, planar:

    Phi = -gamma r^2 P2(cos psi)/R^3 = -(gamma/4) r^2 R^-3 [1 + 3 cos(2 theta - 2 Theta)],  psi = theta - Theta.

Then `d eps/dt = -u . grad_r Phi = d_t Phi - d Phi/dt`, where `d_t` is the derivative through `R(t)`,
`Theta(t)` at fixed `r`. Between two far points the total derivative is `O(gamma r^2/R^3)`, so

    delta(eps) = int d_t Phi dt = -(3 gamma/4) Re int r^2 e^(2 i theta) d_t g dt,   g = R^-3 e^(-2 i Theta),

(the `1` term gives `int d_t R^-3 = 0`). With `r^2 e^(2 i theta) = a^2 e^(2 i varpi) sum_k Y_k e^(i k l)`,
`l = l0 + n t`, `Y_k = <(r/a)^2 e^(2 i theta) e^(-i k l)>`, integration by parts gives

    delta(eps) = -(3 gamma/4) a^2 Re sum_k Y_k e^(i k (l0 + 2 varpi/k)) (-i k n) G(k n),  G(w) = int e^(i w t) g dt.

The `k = 0` term vanishes, so `delta(eps)` has mean zero over `l0` at this order — the source of both
signs. Parabola, sense `sigma = +1` (prograde) or `-1`:

    R = r_p (1 + eta^2),  t = tau (eta + eta^3/3),  tau^2 = 2 r_p^3/K,  tan(Theta/2) = sigma eta,
    G(w) = tau r_p^-3 J_sigma(w tau),  J_+(x) = int e^(i x (eta + eta^3/3)) (1 + i eta)^-4 d eta,
    J_-(x) = same with (1 - i eta)^-4.

Keeping `k = 1` (`x = n tau = n P^(3/2)/(2 sqrt K)`), with `G(n)` real and positive and `Y_1(e) < 0`
(sec 3), the first-order kick is `delta(eps) = + A_1 sin(alpha)`, `alpha = l0 + 2 varpi`, and

    A_1 = gamma a^2 |Y_1| sqrt(pi) n^(5/2) (2/K)^(5/4) (P/2)^(3/4) exp(-n P^(3/2)/(3 sqrt K)),

using `tau^(5/2) r_p^-3 = (2/K)^(5/4) r_p^(3/4)` (r3 leaf, checked there and in the program). By the
energy law (`rho Delta B = -Delta eps` up to the apocentre tide), `Delta B = -(A_1/rho) sin(alpha)`.

## 2. P1: the steepest-descent integral, resolved (with a correction)

**Claim.** `J_+(x) = (4 sqrt(pi)/3) x^(3/2) e^(-2x/3)(1 - (sqrt(pi)/4) x^-1/2 + O(1/x))`. In
particular `J_+ = (4 sqrt(pi)/3) x^(3/2) e^(-2x/3)(1 + O(x^-1/2))`, real and positive for large `x`.

**Proof.** Put `s(eta) = eta + eta^3/3`. The saddles of `i x s` are `eta = +- i`; the pole of the
integrand `(1+i eta)^-4` sits at `eta = i`, i.e. exactly at the leading saddle. Write `eta = i + w`:
then `1 + i eta = i w`, so `(1+i eta)^-4 = w^-4`, and the exact identity

    i x s(i + w) = -2x/3 - x w^2 + i x w^3/3

(the `-2x/3` is `i x s(i) = i x (2i/3)`; the rest expands as shown). The real `eta`-axis maps to the
line `Im w = -1`, so

    J_+(x) = e^(-2x/3) int_{Im w = -1} e^(-x w^2 + i x w^3/3) w^-4 dw.       (2.1)

Rescale `w = x^-1/2 v`:

    J_+(x) = e^(-2x/3) x^(3/2) int_{Im v = -x^(1/2)} e^(-v^2) exp(i x^-1/2 v^3/3) v^-4 dv.   (2.2)

Expand the last exponential in powers of the small `x^-1/2 v^3`:

    exp(i x^-1/2 v^3/3) = 1 + (i/3) x^-1/2 v^3 + R_2(v),   |R_2(v)| <= (1/18) x^-1 v^6 e^(x^-1/2 |v|^3/3).

Deform the contour of (2.2) upward from `Im v = -x^(1/2)` to `Im v = 0`. The integrand has a
fourth-order pole at `v = 0`; for the leading factor `v^-4 e^-v^2` the residue is zero (`e^-v^2` has no
`v^3` term), so the leading integral is the Hadamard finite part

    FP int_{Im v = 0} v^-4 e^-v^2 dv = Gamma(-3/2) = 4 sqrt(pi)/3                (2.3)

(analytic continuation of `int_R |v|^(s-1) e^-v^2 dv = Gamma(s/2)` at `s = -3`, the integrand even, so
the two half-lines give `2 * (1/2) Gamma(-3/2)`; the program checks `G^2 = 16 pi/9` for `G = 4 sqrt(pi)/3`).
The next term `(i/3) x^-1/2 v^-1 e^-v^2` has a *simple* pole at `v = 0`; the deformation adds `+ i pi`
(half of the residue `1` of `v^-1 e^-v^2`) times the two half-lines, i.e.

    (i/3) x^-1/2 * (i pi / 2) * 2 = -(pi/3) x^-1/2,

which relative to (2.3) is `-(pi/3)/(4 sqrt(pi)/3) x^-1/2 = -(sqrt(pi)/4) x^-1/2`. The remainder
`R_2` contributes `O(x^-1)` by a standard Gaussian bound `int v^2 e^-v^2 < inf` (this needs the usual
growth control `e^(x^-1/2|v|^3/3) <= e^(v^2/2)` for `|v| <= c x^(1/2)`, and a crude bound on
`|v| > c x^(1/2)`). Collecting the three pieces gives the claim. QED

**Correction to the escalated leaf.** r3-k9-uc-uc-kick-formula-and-sign states the remainder as
`O(1/x)`. That is **too strong**: the simple-pole term above is exactly `-(sqrt(pi)/4) x^-1/2`, of
relative order `x^-1/2`. The float deficit quoted there (`J e^(2x/3) x^(-3/2) = 2.13, 2.17, 2.20` at
`x = 20, 30, 40` against `2.363`) is `0.44 x^-1/2`, matching `sqrt(pi)/4 = 0.443`. So the correct
statement is `(1 + O(x^-1/2))`. This still gives the relative `o(1)` the lemma needs; only the stated
rate was wrong. (The four named sorries of the r3 leaf were unchanged; the program here still records
P1 as a `sorry`, sec 7, because the contour/pole bookkeeping and the Gaussian remainder bound are
written by hand, not checked.)

**Still open inside P1.** Two things are hand and not machine-checked: (i) the deformation of (2.2)
across the pole (join 4); (ii) the `O(1/x)` bound on `R_2`. Both are standard, but they are joins, so
P1 is "shown by hand", not "checked".

## 3. P2: the Hansen coefficient `X_1^{2,2}(e)`, resolved up to `e = 9/10`

The leading first-order coefficient is `X_1^{2,2}(e) = <(r/a)^2 e^{2 i theta} e^(-i l)>` (prograde; the
retrograde sense uses `X_1^{2,-2}`). With `z = e^{iE}`, `c = sqrt(1-e^2)`, `A = (1+c)/2`, `B = (1-c)/2`,

    (r/a) e^(i f) = A z + B/z - e,    (r/a) = 1 - e (z + 1/z)/2,    e^(i e sin E) = exp((e/2)(z - 1/z)),

and `X_1^{2,2}` is the constant term in `z` of `(r/a)^2 e^{2 i f} (r/a) z^-1 exp((e/2)(z - 1/z))`
(join 3). Two exact routes agree coefficient by coefficient to degree `N = 24`
(`bessel_route_agrees_with_direct_series`). The leading terms (`direct_series_leading_coefficients`):

    X_1^{2,2}(e)  = -3 e + (13/8) e^3 + (5/192) e^5 + ...,
    X_1^{2,-2}(e) = -(7/24) e^3 + ...  .

Both are odd in `e` (the `|k - m|` parity rule). So `Y_1 = X_1^{2,2} = -3e + O(e^3)` is nonzero for
small `e`, and the retrograde `Y_{-1} = X_1^{2,-2} = -(7/24) e^3 + O(e^5)` is nonzero too but of order
`e^3` (parametrically smaller — a fact worth keeping for the amplitude's `e`-dependence).

**Rigorous interval.** A Taylor model on `e in [0, 9/10]`: a polynomial in `e` plus `theta R e^(N+1)`,
`|theta| <= 1`, with remainder rules for the Bessel tails (`J_n` alternating, terms falling for
`e <= 1`) and the `sqrt(1-e^2)` tail (all coefficients after the first negative, falling with ratio
`<= 9/10)^2 < 1`). The program (`Y_1_is_negative_up_to_nine_tenths`, `Y_minus_1_is_negative_up_to_
nine_tenths`) proves

    X_1^{2,2}(e)/e  < -3/2  (bound about -1.56),   X_1^{2,-2}(e)/e^3 < 0  (bound about -0.068),

on all of `(0, 9/10]`. Hence both are nonzero there. This reproduces and slightly extends
c2-m1-b3's interval `(0, 4/5]`; the extension stops at `9/10` because the retrograde Taylor bound
turns positive past there.

**Open.** The range `(9/10, 1-e0)` is not proved: the Taylor-model tail rules no longer separate the
sign near the parabolic singularity `e = 1`. A float quadrature (r3 leaf, 20000 points) shows no zero
up to `e = 0.99`. So P2 is proved on `(0, 9/10]` and open on `(9/10, 1-e0)`; the named sorry
`hansen_first_coefficient_nonzero_near_parabolic` stands for the complement.

**Correction to the r3 leaf.** That leaf writes `Y_1 ~ -3e/2`; the correct leading coefficient is
`-3e` (`X_1^{2,2} = -3e + O(e^3)`, float `-0.150` at `e = 0.05`). A factor of 2 in the small-`e`
slope; it does not change nonvanishing.

## 4. The heart: P3, the normal-form remainder (open)

This is the reason the lemma is not proved. Let `Delta eps_true` be the true change of the osculating
inner energy of the real planar three-body flow from the apocentre at `R = S` (inbound) to the next
apocentre, with inner elements `(a, e, l0, varpi)`, and `Delta eps_1 = A_1 sin(alpha)` the first-order
value of sec 1.

**Remainder (REM).** `|Delta eps_true - Delta eps_1| <= o(1) A_1`, `o(1) -> 0` as `P -> infinity`,
uniformly in `(a, e, l0, varpi)`, `a in [1/2,2]`, `S >= P^2`, both senses.

Why this is not proved here, and why it is hard:

1. **The naive complex-time shift does not give the exponent.** The first-order term is
   `A_1 ~ P^(3/4) e^(-c P^(3/2))`, `c = n/(3 sqrt K)` (sec 1). The real flow has two kinds of
   complex-time singularities: the outer one at `eta = +- i`, at distance of order `P^(3/2)` in the
   inner clock (P1); and the inner binary-collision singularities, at distance of order `1`. Shifting
   the true contour to the nearest singularity gives rate `O(1)`, not `e^(-c P^(3/2))`. The exponent
   `c` appears only *after* the inner angle is removed (averaged), so that the outer `eta = i` remains.
2. **Averaging gives an upper bound, not a lower bound with the same constant.** The removal of the
   inner angle to exponentially small remainder is a Neishtadt-type statement. As usually stated it
   gives `|remainder| <= C e^(-c' P^(3/2))` with some `c' > 0`, **not** `c' = c`. If `c' < c` the
   remainder dominates the first-order term and (REM) is false. To get the constant `c` one needs the
   remainder to carry the *same* exponent as the leading term with a smaller prefactor — the
   exponentially small splitting problem with the exact exponent (model results: Lazutkin, Gelfreich,
   Treschev; none read here). For the planar Kepler-pair problem, in the regime of this lemma, no such
   theorem is known to the author.
3. **The algebraic expansion does not bound it either.** The perturbation series in `1/P` is
   asymptotic; its terms are algebraically larger than `A_1` and must cancel order by order
   (adiabatic invariance), so a fixed-order estimate is useless for a relative `o(1)`. This is the
   content of the r3 leaf's sec 6 items 1 and 2, reproduced here; it is a judgement of difficulty, not
   a theorem.

So the `o(1)` in the conclusion of the lemma is exactly (REM), and **(REM) is not proved**. The named
sorry `normal_form_remainder_has_the_same_exponent` stands for it. Sources that might supply it
(Heggie 1975; Roy-Haddow 2003; Neishtadt) were **not read** and are not cited as evidence.

**Consequence (carried through).** With only the *upper* bound on the kick (Neishtadt, if read), the
`U_c`-mid radius bound `R <= S^c` is neither proved nor refuted; the escape/refutation route of
r2-g6b sec 5 and r3-k9-uc-uc-escape-open-set-and-refutation stays **conditional on (REM)**. A verified
NOHIT escape or oscillatory orbit would be a refutation of the original radius bound; none is
exhibited here. So k9-uc's negative side is not advanced by this leaf beyond first order.

## 5. Assembly: the apocentre-to-apocentre formula, conditional on P3

Assume P1 (sec 2), P2 (sec 3) and (REM) (sec 4). Then:

* **Energy.** `E = eps + rho B - Psi` conserved (join 1) gives `rho (B1 - B0) = -(eps1 - eps0) +
  (Psi1 - Psi0)` (program `outer_kick_is_minus_inner_kick_over_rho`). At two apocentres `Psi = O(r^2/
  R^3) = O(S^-3)` (sec 6), below `rho |B| ~ K/S`, so `rho Delta B = -Delta eps (1 + O(P^-2/S ...))`.
* **First order.** `Delta eps_1 = A_1 sin(alpha)` with `A_1` of sec 1 and `|Y_1| = |X_1^{2,2}(e)|`.
* **(REM)** upgrades `Delta eps` to `Delta eps_1 (1 + o(1))`. Hence `Delta B = -(A_1/rho)(sin(alpha) +
  o(1))`.
* **Uniformity in phase.** `alpha = l0 + 2 varpi` (program `inner_phase_is_l0_plus_two_varpi`): a rigid
  rotation `psi` of the inner orbit shifts `alpha` by `2 psi`, so the phase ranges over a full period
  and the `o(1)` in (REM) is uniform in it.
* **Uniformity in `a`.** `a in [1/2, 2]` is compact; the constants (join 1, sec 1) depend continuously
  on `a`, and P1/P2 are uniform there.
* **Both senses.** Prograde uses `k = +1` (`X_1^{2,2}`), retrograde uses `k = -1` (`X_1^{2,-2}`); both
  nonzero by P2, with the retrograde amplitude smaller by `~ e^2/9` in the case `m = -2`.
* **Sign.** `f = -sin(alpha)` takes both signs (program
  `a_sinusoid_with_a_nonzero_coefficient_takes_both_signs`); `A_1 > 0`.
* **Kick vs binding.** `A_1 >= rho |B| ~ rho K/S` iff `exp(-c P^(3/2)) P^(3/4) gamma a^2 |Y_1| sqrt(pi)
  n^(5/2)(2/K)^(5/4)/2^(3/4) >= rho K/S` (program checks the algebra
  `kick_beats_binding_iff_amplitude_over_binding_exceeds_one`). In the range where this holds, the
  intermediate value theorem over `alpha` gives a launch with `B' in (-S^{-c'}, 0)`.

**Two hypothesis mismatches to carry.** (i) The lemma asks for `S >= P^2`, but the fall tracking
(join 5) is proved for `S >= P^3` (`P >= 3*10^4`). Under `S >= P^2` only, the input curve of sec 1 is
not established; the assembly therefore needs `S >= P^3` unless the fall tracking is strengthened.
(ii) `P` must exceed a threshold `P1` for the `o(1)`; below `P1` the tide is not small (`W1` of the r3
leaf). Both are recorded, not hidden.

## 6. Algebraic multipole and tide-at-apocentre errors

* **Multipoles above the quadrupole.** The octupole (`a^3/R^4`) and higher contribute to the integrand
  a relative factor `O(r_p/R) = O(P^-1)` to `O(P^-2)`. These are algebraic, hence smaller than `1`
  (a relative `o(1)` as `P -> infinity`), but **not** exponentially small; they correct the coefficient
  of the first-order term, not its exponential order.
* **Finite apocentre `S` instead of a parabola.** The outer orbit is an ellipse of apocentre `S`, so
  the parabola parametrisation is in error by a relative `O(P/S)` (r3 leaf sec 3), small under
  `S >= P^2` (`P/S <= P^-1`). It shifts `tau`, `r_p` at relative `O(P^-2)` by the fall tracking.
* **Tide measured at apocentre.** At `R >= S/2` the osculating inner energy differs from the adiabatic
  one by `O(gamma r^2/R^3) = O(S^-3)`, below the binding `rho |B| ~ K/S` and below `A_1` wherever
  `A_1` matters. These terms are one-signed in energy, not mean zero; they are merely small (the `W3`
  correction of the r3 leaf). The program records this as the sorry
  `algebraic_multipole_and_tide_at_apocentre_errors`.

None of these competes with the knee: all are algebraic in `P`, while the first-order kick is
exponentially small. Their inclusion changes constants, not the mechanism.

## 7. The four named sorries (`uv run chemlean --sorries`)

The program prints "not finished (16 theorems; resting 4 on sorry, 7 on assumptions)"; `--sorries`
lists exactly:

1. `steepest_descent_remainder_for_J_plus` — P1's remainder `O(x^-1/2)` with the constant; hand proof
   in sec 2, joins 4. (Resolves r3 sorry 1, up to the hand joins.)
2. `hansen_first_coefficient_nonzero_near_parabolic` — P2 on `(9/10, 1-e0)`. Open. (Resolves r3 sorry 2
   on `(0,9/10]`.)
3. `normal_form_remainder_has_the_same_exponent` — (REM), P3. **Open.** (This is r3 sorry 3.)
4. `algebraic_multipole_and_tide_at_apocentre_errors` — sec 6, algebraic corrections. (Near r3 sorry 4.)

Nothing is hidden under another step. `general_theorem.chem.py` was not touched; `--sorries` was not run
on it (no file but this pair was written).

## 8. What is open, and the consequence for k9-uc

* **Open, blocking**: (REM) = sorry 3. Everything about the escape/refutation route rests on it.
* **Open, minor**: P2 on `(9/10, 1-e0)`; the hand joins of P1; the `S >= P^2` vs `S >= P^3` mismatch;
  the `P < P1` near range (which is `U_c`-near, r2-g6b U2, not this lemma).
* **Consequence.** The all-time radius bound `R <= S^c` under NOHIT on `U_c`-mid is **not** decided
  here. What is shown: the first-order kick has the stated size, both signs, and the correct exponent
  `c = n/(3 sqrt K)` at first order, with the energy bookkeeping exact. To turn this into the
  refutation of the radius bound, (REM) must be proved — a genuine exponential-splitting theorem for
  the planar Kepler-pair in the adiabatic regime, which this leaf does not supply.

## 9. Float evidence (a guess, not a proof)

Quoted, from r3-k9-uc-uc-kick-formula-and-sign sec 8 (its own script, not kept): restricted planar
problem, inner `a = 1` around mass 1 (`n = 1`), `gamma = 0.01` (`K = 1.01`), outer exact parabola,
prograde. For `e = 0.5`, `A_1` (with the exact `J`) against the largest `|Delta eps|` over 8 phases:
`r_p = 4, 5, 6` (`P = 8, 10, 12`): `A_1 = 7.3e-5, 4.5e-6, 1.9e-7`; real `= 1.5e-4, 7.1e-6,
5.4e-7` (ratio 2.0, 1.6, 2.8). Both signs occur in every run; the decay between `r_p = 4` and `6`
is `5.6` against the formula's `5.9`. For a circular inner pair the real kick decays like
`exp(-0.95 r_p^(3/2))` (the `k = 1` rate through induced eccentricity), not the first-order `k = 2`
rate `1.886`. This is evidence for the mechanism and the exponent; it is **not** a proof of (REM), and
the range is a tiny stretch of `P` (8 to 12) at one `gamma` and one `a`.
