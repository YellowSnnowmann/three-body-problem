# m1-extract-h61: mechanical micro-ledger for H61 under H6

Read-only extraction. This file writes no proof program and edits no existing file. It splits
the exact remaining claim of child **H61** (note 185 section 2, "One exponentially accurate
coordinate") under parent **H6** (note 185 section 1) into elementary obligations with one
proof step each, and names every excluded piece with the reason it is ineligible. It claims
no strict closure. H61 stays OPEN and H6 stays OPEN.

## Sources read

- [`notes/185-b-shrinking-band.md`](../notes/185-b-shrinking-band.md), whole file, for the H6
  statement (section 1) and the H61 statement and proof (section 2).
- [`r2-g6c-h61-centred-action-identity.md`](r2-g6c-h61-centred-action-identity.md) and its
  program [`r2-g6c-h61-centred-action-identity.chem.py`](r2-g6c-h61-centred-action-identity.chem.py),
  the whole child. Its claim (a) to (d), sublemmas A0 to A5, joins J1 to J7, and its 9 shown
  scalar theorems and 4 `sorry` functions are the basis of the row split.
- [`r2-g6c-h61-prefix-bounds.md`](r2-g6c-h61-prefix-bounds.md), the directly linked blocker
  ledger. Its J1 supplies the domain Omega and its own single `sorry` is note 89 (3).
- `docs/specs/language.md` and `src/chemlean/prover.py` were inspected only to decide which
  scalar steps the current prover can show. No other leaf was opened.

**Joined by reading, not checked here.** Every physical identification and every analytic
estimate of H61: the domain Omega (J1), the averaging theorem of note 52 (J2), the second-order
Lie estimate (J3), the Poisson weights (J4), the zero-mean bracket (J5), the units (J6), and
that `p` is held fixed (J7). None is program-checked. The eligible rows below use only their
scalar consequences as explicit antecedents.

## The exact remaining claim of H61

Fix positive masses (unequal inner), floor one, units of note 95. Write `p = rho sqrt(K)/|L|`,
`xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p`, and `I_inf = (-2E)^(-1/2)`, `t = (I-I_inf)/p^2`,
`D(t) = [-1/(2I^2) - E]/p^2`. The child asserts, for small `p`, on a safe prefix:

1. **(a) Domain.** Every prefix point with `|E+1/2| <= eta p^2` lies in the fixed compact set
   `Omega`: `xi in [0,1/c]`, `|zeta| <= C`, inner semimajor `1+O(p^2)`, `|b| <= C p^2`.
2. **(b) Normal form.** A symplectic `Phi_p` preserving `L` gives
   `E = -1/(2I^2) + rho B + U + F`, `U` free of inner longitude,
   `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`, with finitely many derivatives on a
   smaller tube.
3. **(c) Displacements.** Inner entries move by `O(p^6 xi^3)`, `N` and `zeta` by `O(p^7 xi^4)`,
   `xi` by `O(p^7 xi^5)`; the inverse obeys the same orders.
4. **(d) Centring.** `D(t) = t(I+I_inf)/(2 I^2 I_inf^2)` exactly, and
   `D(t) = -rho B_phys/p^2 + O(p^4 xi^3)`.

The scalar skeleton below is what can be stated as self-contained one-step implications. The
exact identity is proved by current chemlean. The rest of the claim consumes J1 to J5 and the
analytic estimates of note 52; those pieces are DROPPED in the last section.

## Conventions

"One step" is one substitution, one order comparison, one addition of inequalities, one
division by a positive quantity, one product of nonnegative factors, one exponent count, or
one expansion. The `route` column says `shown` when the exact theorem already exists in
`r2-g6c-h61-centred-action-identity.chem.py`, and `rule` when the row composes the same
order, division and exponent rules but was not separately run (this extraction writes no
program). All symbols are real; `p` and `xi` are positive where divided by. No row states as
a hypothesis the conclusion it is meant to show.

## Eligible obligations

### Group X: the exact centring identity, claim (d) exact half

| id | exact hypotheses | exact conclusion | one proof step | supplies | route |
|---|---|---|---|---|---|
| H61-01 | `p > 0`, `Iinf > 0`, `I = Iinf + p^2*t`, `I > 0`, `E = -1/(2*Iinf^2)` | `(-1/(2*I^2) - E)/p^2 = t*(I+Iinf)/(2*I^2*Iinf^2)` | `I^2 - Iinf^2 = (I-Iinf)(I+Iinf) = p^2*t*(I+Iinf)`; divide by `2*I^2*Iinf^2*p^2` | (d), exact identity | shown · `the_centred_coordinate_is_an_exact_energy_difference` |
| H61-02 | `p > 0`, `q = 1/(2*I^2)`, `E = -q + c` | `(-q - E)/p^2 = -c/p^2` | substitute `E`: `-q - (-q + c) = -c`; divide by `p^2 > 0` | (d), `D = -(rho B + U + F)/p^2` | shown · `the_defining_energy_relation_gives_D_as_minus_the_correction` |

H61-01 is pure algebra. H61-02 is the arithmetic that turns the normal-form equation
`E = -1/(2I^2) + c` into `D = -c/p^2`; the equation itself is D-NORMAL-FORM, not proved here.

### Group B: the error budget, claim (d) estimate

| id | exact hypotheses | exact conclusion | one proof step | supplies | route |
|---|---|---|---|---|---|
| H61-03 | `0 < p <= 1`, `0 <= x <= X`, `X >= 0` | `p^9*x^4 <= X*p^6*x^3` | write `p^9*x^4 = (p^6*x^3)*(p^3*x)`; `p^3 <= 1` and `x <= X` bound the factor | (d), absorb `B_new - B_phys` | shown · part of `the_budget_of_the_error_in_D` |
| H61-04 | `u >= 0`, `db >= 0`, `c1 >= 0`, `c2 >= 0`, `rho > 0`, `u <= c1*p^6*x^3`, `db <= c2*p^9*x^4`, `p^9*x^4 <= X*p^6*x^3` | `u + rho*db <= (c1 + rho*c2*X)*p^6*x^3` | add `u <= c1*p^6*x^3` to `rho*db <= rho*c2*p^9*x^4` and apply H61-03 under `rho > 0` | (d), combined size | shown · part of `the_budget_of_the_error_in_D` |
| H61-05 | `p > 0`, `C0 >= 0`, `x >= 0` | `(C0*p^6*x^3)/p^2 = C0*p^4*x^3` and `(C0*p^6*x^3)/p^2 <= C0*p^4*x^3` | exponent subtraction `6 - 2 = 4`; divide by `p^2 > 0` | (d), `O(p^4 xi^3)` | rule · positive division and exponent count |

### Group C: displacement exponents, claim (c)

| id | exact hypotheses | exact conclusion | one proof step | supplies | route |
|---|---|---|---|---|---|
| H61-06 | symbols `e, t` | `e*e^6 = e^7` and `t*t^3 = t^4` | exponent addition `1+6 = 7` and `1+3 = 4` | (c), `N` and `zeta` move by `O(p^7 xi^4)`: one `eps*t` weight on the `eps^6*t^3` generator | shown · `the_orders_of_the_displacements_by_the_poisson_weights` |
| H61-07 | symbols `e, t` | `e*e^6 = e^7` and `t^2*t^3 = t^5` | exponent addition `1+6 = 7` and `2+3 = 5` | (c), `xi` moves by `O(p^7 xi^5)`: one `eps*t^2` weight | shown · `the_orders_of_the_displacements_by_the_poisson_weights` |
| H61-08 | `0 < p <= 1`, `0 < xi <= 1` | `p^10 <= p^7`, `p^9 <= p^6`, `xi^5 <= xi^4` | `p^10 = p^7*p^3 <= p^7`, `p^9 = p^6*p^3 <= p^6`, `xi^5 = xi^4*xi <= xi^4` | (c), later-step terms `O(p^10 xi^5)`, `O(p^10 xi^4)` lie inside the stated `O(p^7 xi^5)`, `O(p^7 xi^4)` | rule · order multiplication by a factor `<= 1` |
| H61-09 | `S*(1 - 1/4) = 1 - qN`, `qN >= 0` | `S <= 4/3` | `S = (1-qN)/(3/4) <= 1/(3/4) = 4/3` | (c) and (b), finite geometric total of the halved norms | shown · `the_geometric_sum_of_squares_of_the_halved_norms` |

### Group M: mean and normal-form arithmetic, claim (b)

| id | exact hypotheses | exact conclusion | one proof step | supplies | route |
|---|---|---|---|---|---|
| H61-10 | symbols `e, t` | `e^2*e*e^6 = e^9` and `t*t^3 = t^4` | exponent addition `2+1+6 = 9` and `1+3 = 4` | (b), first-order bracket is order nine | shown · `the_first_order_bracket_of_the_outer_energy_has_order_nine` |
| H61-11 | `0 < p <= 1`, `b = p^3`, `r = p^9`, `d = p^3` | `b*r^2 = p^21`, `d^2 = p^6`, `p^21 = p^15*p^6`, `r^2 = p^18`, `p^18 = p^15*d`, `p^15 <= p^12` | exponent counts `3+18 = 21 = 15+6`, `18 = 15+3`; `p^15 = p^12*p^3 <= p^12` | (b), second-order mean is order twelve (and fifteen) | shown · `the_second_order_mean_is_of_order_twelve_or_more` |
| H61-12 | `K > 0`, `M > 0`, `c > 0`, `0 < p <= 1` | `K*M*(c*p^3 + (2+3*M)*c*p^6) <= K*M*c*(3+3*M)*p^3` | factor `K*M*c*p^3`; `p^3 <= 1` gives `(2+3M)*p^3 <= (2+3M)`; total `1+(2+3M) = 3+3M` | (b), `mu <= m*p^3`, so the halving count is `~ p^-3` and `F` is `exp(-b0/p^3)` | shown · `the_number_of_halvings_gives_the_exponent_one_over_p_cubed` |
| H61-13 | `N > 0` | `1/2 + N*(1/(2*N)) = 1` | `N/(2N) = 1/2`; add | (b), the note-52 domain ledger totals to one | shown · `the_domain_ledger_of_the_halving_adds_up_to_one` |

## Coverage of every case of H61's claim

| Clause of the claim | Where it enters | Status |
|---|---|---|
| (a) Domain Omega, `xi in [0,1/c]`, `|zeta| <= C`, semimajor `1+O(p^2)`, `|b| <= C p^2` | none | **dropped**, D-PREFIX (J1, note 89 (3) `sorry`) |
| (b) `E = -1/(2I^2) + rho B + U + F` as an equation | H61-02 uses its scalar form as an antecedent | equation **dropped**, D-NORMAL-FORM; only the arithmetic of H61-02 kept |
| (b) `U` free of inner longitude | none | **dropped**, D-AVERAGING (structural output of the averaging) |
| (b) `U = -<Psi> + O(p^12 xi^3)` | H61-10, H61-11, H61-09 give the exponent and geometric pieces | assembly **dropped**, D-SHARPENING and D-CENTRE-TRANSFER |
| (b) `F = O(exp(-b0/p^3) xi^3)` | H61-12 gives `mu <= m p^3` and the `p^-3` exponent | exponential absorption **dropped**, D-EXP-ABSORB |
| (b) finitely many derivatives, smaller tube | none | **dropped**, D-ANALYTIC |
| (c) inner entries `O(p^6 xi^3)` | H61-08 (later inner terms `p^9 <= p^6`) | generator size **dropped**, D-POISSON-WEIGHTS; arithmetic kept |
| (c) `N`, `zeta` `O(p^7 xi^4)` | H61-06, H61-08, H61-09 | exponent arithmetic eligible; size **dropped**, D-POISSON-WEIGHTS |
| (c) `xi` `O(p^7 xi^5)` | H61-07, H61-08, H61-09 | exponent arithmetic eligible; size **dropped**, D-POISSON-WEIGHTS |
| (c) inverse obeys the same orders | none | **dropped**, D-AVERAGING (inverse on a smaller tube) |
| (d) exact identity `D = t(I+Iinf)/(2 I^2 Iinf^2)` | H61-01 | **eligible and shown** |
| (d) `D = -(rho B + U + F)/p^2` | H61-02 | arithmetic **eligible**; normal-form antecedent dropped, D-NORMAL-FORM |
| (d) `D = -rho B_phys/p^2 + O(p^4 xi^3)` | H61-03, H61-04, H61-05 | budget arithmetic **eligible**; the three sizes (`U`, `B_new-B_phys`, `F`) dropped, D-AVERAGING and D-PREFIX |
| "This also proves `t` bounded on the prefix" | none | **dropped**, D-PREFIX (needs J1) |
| "At a general point the error can exceed `d`" | none | scope remark, not an obligation of H61 |
| A06, A15, wave-integral composition | none directly | any such content enters only through D-AVERAGING; ineligible there |
| Float run or numerical evidence | none | leaf uses none; D-NUM |

## DROPPED (ineligible, with reason)

**D-PREFIX (join J1).** Claim (a), the whole domain Omega: the safe prefix with
`|E+1/2| <= eta p^2` gives `r,|s| = O(1)`, `H = sqrt(K)/p + O(1)`, `R >= c p^-2` (i.e.
`xi in [0,1/c]`), `|V| = O(p)` (`|zeta| <= C`), inner semimajor `1+O(p^2)`, `|b| <= C p^2`.
Reason: it is the sibling leaf `r2-g6c-h61-prefix-bounds`, whose own proof rests on note 89 (3),
a named `sorry`. It is an unproved read-only join and a cited mathematical source. It also
supplies the tidal size `|Psi| = O(p^6 xi^3)` used in the (d) error. Not proved here.

**D-NORMAL-FORM (part of J2).** The equation `E = -1/(2I^2) + rho B + U + F` with `B` the
transformed outer energy and `I` the transformed action. Reason: it is the output of the
averaging theorem of note 52 (J2), a cited mathematical source not re-derived. H61-02 takes
its scalar form `E = -q + c` only as an antecedent; the equation itself is not proved.

**D-AVERAGING (join J2).** The averaging theorem of note 52 sections 2 to 4 in the first chart
with `S = c p^-2`, `eps = p/sqrt(c)`: the composite `Phi_p` of `N_p` time-one maps fixed by
uniform majorants, its preservation of rotations (hence `L`), its displacement bounds, the
`U` free of inner longitude, the inverse bounds on a smaller tube, and the sizes
`U = O(p^6 xi^3)`, `U = -<Psi> + O(p^12 xi^3)` before assembly. Reason: cited mathematical
source, not re-derived; it is an averaging (phase-integral) composition, the ineligible
wave-integral-type step of this child. The displacement magnitudes and their inverses are
dropped here; only the exponent arithmetic H61-06 to H61-09 is kept.

**D-SHARPENING (sublemma A3).** The induction (4.1) to (4.3) and its sum giving
`Z = A U + O(p^12 xi^3)`. Reason: it consumes J2 (D-AVERAGING), the second-order Lie estimate
J3, and the zero-mean bracket J5. The exponent rows H61-10, H61-11 and the geometric row
H61-09 supply its arithmetic only; the induction and its analytic remainder are dropped.

**D-LIE (join J3).** The second-order Lie series estimate
`||P G - G - {G,chi}|| <= (K/delta)^2 ||chi||^2 m(G)` with two Cauchy losses. Reason: stated,
not shown; an analytic estimate from a read source. Ineligible.

**D-ZERO-MEAN (join J5).** `A{B,chi} = {B, A chi} = 0` for `B` invariant under the circle flow
`g_s` and `chi` of zero mean. Reason: its one-line proof uses that `g_s` is symplectic and
that `B` is invariant, a structural/geometric join by hand, not small algebra. Ineligible.

**D-POISSON-WEIGHTS (join J4).** The note-52 weights `{xi, f zeta} ~ eps xi^2`,
`{N, f zeta} ~ eps xi`, the generator size `eps^6 xi^3`, the `xi^3` divisibility, and hence
the actual displacement magnitudes `O(p^6 xi^3)`, `O(p^7 xi^4)`, `O(p^7 xi^5)`. Reason:
read-only join from note 52, not checked. Only the exponent identities H61-06 to H61-08 are
kept; the magnitudes are dropped.

**D-CENTRE-TRANSFER.** The transfer `A U` (average at the old point) to `-<Psi>` at the new
point, `grad(A Psi) . displacement = O(p^12 xi^3)`. Reason: it multiplies the A4 displacement
sizes (D-AVERAGING) by gradient bounds read from the tidal estimate (D-PREFIX). Both inputs
are dropped joins. Ineligible.

**D-EXP-ABSORB.** The exponential remainder `F`, its size
`||D|| <= C p^6 exp(-c'/p^3) xi^3`, and the absorption `p^6 exp(-c'/p^3) <= exp(-b0/p^3)` for
`b0 < c'`. Reason: the size comes from J2 (D-AVERAGING); the absorption is an exponential
inequality outside chemlean's fragment and outside elementary algebra. H61-12 keeps only the
`p^-3` exponent that makes the exponential small; the absorption is dropped.

**D-ANALYTIC.** Finitely many derivatives and the "smaller tube" domain margins for `Phi_p`
and its inverse. Reason: analytic Cauchy-type estimates read from note 52; external analysis
and unproved join.

**D-UNITS (join J6).** The reduction identities of note 95 (`E = eps + rho B - Psi`, `L = s +
rho h`, `B = p^2(|zeta|^2/2 - K xi)`), and `p = rho sqrt(K)/|L|`. Reason: read-only join from
note 95; not rechecked. Used only to identify symbols, and proved nowhere here.

**D-P-FIXED (join J7).** That `p` is constant along an orbit and `Phi_p` is built for each
fixed `p`, with no smoothness in `p`. Reason: structural, not a scalar obligation; the integer
`N_p` jumps. Out of the prover's fragment.

**D-BOUNDED-T.** "This also proves `t` bounded on the prefix." Reason: it needs the exact
identity together with `|E+1/2| <= eta p^2` and `rho B_phys/p^2` bounded, both from J1
(D-PREFIX). Not a scalar consequence of H61's arithmetic alone. Dropped.

**D-NUM.** Any float run, numerical order test, or theorem count as evidence. Reason:
numerical evidence is ineligible; the program's shown-theorem report is not a proof of the
analytic estimates. The leaf uses no floats.

**D-A06, D-A15.** Empty for this child as separate axioms. H61 uses no definite integral or
FTC (A06) and no symbolic trigonometry or `pi` (A15) in its scalar rows. Where averaging or
phase composition would enter, it is already ineligible under D-AVERAGING. No row above uses
A06, A15, wave-integral composition, a cited source, an unproved read-only join, external
analysis, or numerical evidence.

## What this does and does not do

This file isolates 13 eligible elementary obligations. Ten are exact scalar theorems the
child's program already checks (H61-01, 02, 03, 04, 06, 07, 09, 10, 11, 12, 13 across the nine
shown theorems, with the budget and displacement theorems split into two rows each); three
compose the same division and order rules and were not separately run (H61-05, H61-08). It
does not prove claim (a), (b) or (c), and it does not prove the estimate in (d). The domain,
the normal form, the averaging, the Lie estimate, the zero-mean bracket, the Poisson weights,
the centring transfer, the exponential absorption, the analytic tube and the unit
identifications remain in DROPPED, unweakened and unproved.

No existing file was edited and no chemlean program was written for this extraction. The child
H61 stays OPEN and the parent H6 stays OPEN. This is not a strict closure.
