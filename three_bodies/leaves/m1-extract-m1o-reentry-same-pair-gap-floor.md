# m1-extract-m1o-reentry-same-pair-gap-floor: mechanical micro-ledger for child m1o-reentry-same-pair-gap-floor under parent M1

Date: 2026-12-14. Extract step of the mechanical micro-ledger round for child
`m1o-reentry-same-pair-gap-floor` under parent **M1** (`LEAF_B.md` row `M1`: "Same binary and a
returning visit. Propagate membership through re-entry and the next launch, preserving one common
margin. A sum of independent absolute error bounds can diverge."). Read-only: this file is new, no
existing leaf, program or ledger is edited, and no proof program is written. It splits the child's
exact remaining claim into one-step obligations and names every ineligible piece. Nothing here
closes `m1o-reentry-same-pair-gap-floor`, `M1`, `M`, `B`, `H` or `D`, and no row is a self-declared
strict closure.

## Sources read

- [`m1o-reentry-same-pair-gap-floor.md`](m1o-reentry-same-pair-gap-floor.md) and
  [`m1o-reentry-same-pair-gap-floor.chem.py`](m1o-reentry-same-pair-gap-floor.chem.py): the whole
  child (setting, Theorem A, Lemma L, Lemma AV, Theorem B, sections 7 to 9).
- [`m1o-no-summable-shortcut.md`](m1o-no-summable-shortcut.md), the directly linked dependency the
  child names in section 9 item 3 and parent `M1` names via note 108. Read sections 1, 2 and 5 only:
  the class `A(R,c,p,C)`, the counterexample, and the corollary that no argument using only the
  per-trip bound closes `M1`. Used only to locate the non-summability blocker; the ledger does not
  re-prove it.
- [`m1-extract-m1.md`](m1-extract-m1.md): the directly linked parent extraction, for notation and
  for the non-strict status of `M1`. Its `M1E-*` rows are not duplicated here.
- [`m1-extract-m0-pair-floor-from-spin.md`](m1-extract-m0-pair-floor-from-spin.md): the sibling
  extraction consulted for the shape of the floor arithmetic only.
- `LEAF_B.md` row `M1` and the `H` subtree. Notes 51, 49, 92, 125, 105 and 108 were **not opened**
  in the child and are not opened here; nothing below rests on them.

The child is **refuted as stated and replaced by a sharp corrected statement**. The chem file
reports `not finished (11 theorems; resting 3 on sorry, 2 on assumptions)`. The three sorries are
`c_k_bounds_of_the_launch_to_reentry_map`, `the_inbound_crossing_is_a_launch_of_the_next_trip`
(S2) and `per_trip_losses_combine_to_a_common_margin`.

## The exact remaining claim

The child proves no strict closure. The claim to split is the corrected Theorem A together with its
sharpness Theorem B, the re-entry box it returns, and the open carry:

> Let `G = 1`, masses `m_i,m_j,m_k > 0`, `kappa = m_i+m_j > 0`, pair gap `r = |q|`, spin
> `s = q x u`, `sigma = |s|^2`, `I` the pair energy, `e` the pair eccentricity, `A` the Kepler
> eccentricity vector, `a0 = kappa/(2|I0|)`, `p0 = a0(1-e0)`, `r+ = 4a0`, section `S > 0`,
> `theta = 1 - r+/S`, drifts `DI, De >= 0`, and `d' = kappa(1-e0-De)/(2(|I0|+DI))`.
> On a trip that starts at `R = S` and ends at the first return to `R = S`:
> (1) `|I-I0| <= DI` and `|e-e0| <= |A-A0| <= De`;
> (2) `r <= kappa(1+e)/(2|I|) < 4a0` and the pair stays nearest;
> (3) `r >= d'` and `p0 - d' <= a0 De + 2a0^2 DI/kappa = O(S^{-3/2})`, so a safe launch
> (`p0 >= d`) keeps every gap `>= d - C S^{-3/2}` with explicit `C`.
> **Theorem B:** a planar radial-launch family has `r(t) <= d - c_* S^{-3/2}` with
> `c_* = (9/40) mu a0^2 e0 |s0|/(kappa sqrt Gamma) > 0`, so `d - C S^{-2}` is false for large `S`.

The eligible rows cover the scalar floor arithmetic, the algebra of the Kepler elements, the
explicit constants, the coefficient arithmetic of Theorem B and its sharpness, and the pair-nearest
gap consequences. Every dynamical step (drift derivation, bootstrap, averaging, passage, the family
construction, the trip map, S2) is DROPPED with its reason.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2 / any integral term former), `A15` (symbolic
trigonometry / `pi`), wave-integral composition, a cited mathematical source, an unproved read-only
join, external analysis or numerical evidence. A desired conclusion is never written as a
hypothesis: a dropped join's consequence may appear only as an explicit antecedent of a one-step
implication, and the join itself is listed in DROPPED. No conclusion is weakened and no bound is
widened. Exact rational and polynomial identities are eligible: they are finite algebra and the
current chemlean already checks the matching instances.

Conventions. `J = |I|`, `J0 = |I0| = kappa/(2a0)`. `e0` is the pair eccentricity, not an energy.
`C` is the Theorem A floor constant, `c_*` the Theorem B sharp constant, `Gamma = M0 + eps1/S`.
`mu` is the third mass, `M0 = kappa + mu`. All rows are one step; `sqrt` monotonicity is an order
step, not a trig step.

## Eligible ledger

### Group A: Kepler element algebra and the (P) sandwich

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-01 | `kappa>0`, `J>0`, `0<=e<1`, `sigma=kappa^2(1-e^2)/(2J)` | `sigma/(kappa(1+e)) = kappa(1-e)/(2J)` | factor `1-e^2=(1-e)(1+e)`; cancel `kappa(1+e)>0` (chem `pericentre_and_apocentre_in_terms_of_e_and_I`) |
| M1O-02 | `kappa>0`, `J>0`, `0<=e<1`, `sigma=kappa^2(1-e^2)/(2J)` | `sigma/(kappa(1-e)) = kappa(1+e)/(2J)` | factor; cancel `kappa(1-e)>0` (same chem theorem) |
| M1O-03 | `kappa r(1-e) <= sigma`, `sigma=kappa^2(1-e^2)/(2J)`, `kappa>0`, `J>0`, `e<1` | `r <= kappa(1+e)/(2J)` | divide by `kappa(1-e)>0`; use M1O-02 |
| M1O-04 | `sigma <= kappa r(1+e)`, `sigma=kappa^2(1-e^2)/(2J)`, `kappa>0`, `J>0`, `e>=-1` | `r >= kappa(1-e)/(2J)` | divide by `kappa(1+e)>0`; use M1O-01 |
| M1O-05 | `s=q x u`, `sigma=|s|^2`, `I=|u|^2/2-kappa/r`, `A=u x s/kappa - q/r`, `kappa>0`, `r>0` | `|A|^2 = 1 + 2 I sigma/kappa^2` | expand the dot product; exact rational/vector polynomial identity (chem `eccentricity_vector_identities`) |
| M1O-06 | same definitions as M1O-05 | `A.q = sigma/kappa - r` | expand `A.q`; exact polynomial identity (chem `eccentricity_vector_identities`) |
| M1O-07 | `q''=-kappa q/r^3+F`, `s=q x u`, `s'=q x F`, `A'=(q'' x s+u x s')/kappa - (u/r - q(q.u)/r^3)` | `A' = (F x s + u x (q x F))/kappa` | substitute and cancel the Kepler part `-q x s/r^3-u/r+q(q.u)/r^3=0` (chem `kepler_part_of_the_eccentricity_rate_vanishes`) |
| M1O-08 | `r>0`, `kappa>0`, `u2=|u|^2>=0`, `I=u2/2-kappa/r`, `I<0` | `u2*r < 2*kappa` | `u2/2 < kappa/r`; multiply by `2r>0` |
| M1O-09 | `r>0`, `u2*r < 2*kappa` | `r^2*u2 < 2*kappa*r` | multiply by `r>0` |

### Group B: the Theorem A bootstrap and the floor

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-10 | `|I| >= |I0|/2`, `|I0|=kappa/(2a0)`, `kappa>0`, `a0>0` | `kappa/(2|I|) <= 2a0` | `|I|>=kappa/(4a0)`; invert, multiply by `kappa/2` |
| M1O-11 | `0<=e0<1`, `De>=0`, `De<(1-e0)/2` | `e0+De < 1` | `e0+De < e0+(1-e0)/2 = (1+e0)/2 < 1` |
| M1O-12 | `kappa/(2|I|)<=2a0`, `e<=e0+De`, `a0>0` | `kappa(1+e)/(2|I|) <= 2a0(1+e0+De)` | multiply the bound by `1+e <= 1+e0+De` |
| M1O-13 | `e0+De<1`, `a0>0` | `2a0(1+e0+De) <= 4a0` | `1+e0+De<=2`; multiply by `2a0` |
| M1O-14 | `r <= kappa(1+e)/(2|I|)`, `kappa(1+e)/(2|I|) <= 4a0` | `r <= 4a0` (=`r+`) | transitivity of `<=` |
| M1O-15 | `|I0|=kappa/(2a0)`, `DI<kappa/(4a0)` | `DI < |I0|/2` | substitute `kappa/(4a0)=|I0|/2` |
| M1O-16 | `|I-I0|<=DI`, `DI<|I0|/2`, `I,I0` real | `|I| > |I0|/2` | real reverse triangle `|I| >= |I0|-|I-I0| > |I0|-|I0|/2` |
| M1O-17 | `|I-I0|<=DI`, `DI>=0` | `|I| <= |I0|+DI` | real triangle inequality; one order step |
| M1O-18 | `e<=e0+De`, `De<(1-e0)/2`, `0<=e0<1` | `e < (1+e0)/2` | `e0+De < (1+e0)/2`; transitivity |
| M1O-19 | `e<=e0+De`, `De>=0` | `1-e >= 1-e0-De` | subtract both sides from `1` |
| M1O-20 | `1-e >= 1-e0-De`, `|I| <= |I0|+DI`, `1-e0-De>0`, `|I0|+DI>0`, `kappa>0` | `kappa(1-e)/(2|I|) >= kappa(1-e0-De)/(2(|I0|+DI))` | numerator lower, denominator upper, both positive |
| M1O-21 | `r >= kappa(1-e)/(2|I|)`, `kappa(1-e)/(2|I|) >= d'` | `r >= d'` | transitivity of `>=` |
| M1O-22 | `J0=kappa/(2a0)`, `p0=a0(1-e0)`, `d'=kappa(1-e0-De)/(2(J0+DI))`, `kappa>0`, `J0>0`, `J0+DI>0` | `p0-d' = (kappa/2)((1-e0)DI+J0 De)/(J0(J0+DI))` | common denominator `J0(J0+DI)`; `a0=kappa/(2J0)`; collect |
| M1O-23 | M1O-22 identity, `e0>=0`, `De>=0`, `DI>=0`, `J0>0`, `J0+DI>0`, `a0=kappa/(2J0)` | `p0-d' <= a0 De + 2 a0^2 DI/kappa` | difference `= (kappa/2)[De DI/(J0(J0+DI)) + DI(DI+J0 e0)/(J0^2(J0+DI))] >= 0` |
| M1O-24 | `r>=d'`, `p0-d'<=L`, `p0>=d` | `r >= d-L` | `r>=d'=p0-(p0-d')>=p0-L>=d-L` |
| M1O-25 | `S>=8a0`, `r+=4a0`, `theta=1-r+/S`, `a0>0` | `theta >= 1/2` | `r+/S = 4a0/S <= 1/2` |
| M1O-26 | `gamma=M0-(H_B^2+eps1)/S`, `eps1<=32M0 a0`, `S>=2(H_B^2+32M0a0)/M0`, `H_B>=0`, `M0>0`, `a0>=0` | `gamma >= M0/2` | `(H_B^2+eps1)/S <= (H_B^2+32M0a0)/S <= M0/2` |
| M1O-27 | `DI<=D0 S^{-3}`, `De<=E0 S^{-3/2}`, `S>=1`, `a0>0`, `kappa>0` | `a0 De+2a0^2 DI/kappa <= (a0 E0+2a0^2 D0/kappa) S^{-3/2}` | `S^{-3} <= S^{-3/2}` for `S>=1`; add the weighted bounds |

### Group C: explicit constants of Theorem A (integer/rational arithmetic)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-28 | none | `8*sqrt2*sqrt2 = 16` (as `8*2=16`) | rational arithmetic; used with `gamma>=M0/2` |
| M1O-29 | none | `4*8*8 = 256` | integer arithmetic |
| M1O-30 | none | `256*16/3 = 4096/3` | rational arithmetic |
| M1O-31 | none | `2*16*8 = 256` | integer arithmetic |
| M1O-32 | none | `12*16*16 = 3072` | integer arithmetic |
| M1O-33 | none | `3072*2/3 = 2048` | rational arithmetic |
| M1O-34 | none | `256+2048 = 2304` | integer arithmetic |
| M1O-35 | none | `3072*16/3 = 16384` | rational arithmetic |
| M1O-36 | none | `4*(1/4)*4*8 = 32` | rational arithmetic; the `eps1` constant |
| M1O-37 | `a0>0` | `a0 * (4096 sqrt2/3) mu a0^{3/2}(kappa M0)^{-1/2} = (4096 sqrt2/3) mu a0^{5/2}(kappa M0)^{-1/2}` | exponent addition `a0*a0^{3/2}=a0^{5/2}` |

### Group D: the spin slack's monotone scalar shadow

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-38 | `0<=e<=1`, `0<=e0<=1`, `e<=e0+De`, `De>=0` | `1-e^2 >= 1-(e0+De)^2` | `e^2 <= (e0+De)^2`; subtract from `1` |
| M1O-39 | `1-e^2 >= 1-(e0+De)^2`, `J<=J0+DI`, `J>0`, `J0+DI>0`, `kappa>0` | `kappa^2(1-e^2)/(2J) >= kappa^2(1-(e0+De)^2)/(2(J0+DI))` | numerator lower, denominator upper, both positive |
| M1O-40 | `sigma=kappa^2(1-e^2)/(2J)`, lower bound from M1O-39 | `sigma >= kappa^2(1-(e0+De)^2)/(2(J0+DI))` | substitute `sigma`; transitivity |

### Group E: Theorem B coefficient arithmetic and sharpness

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-41 | `M2N=(a^2(1/2+2e^2)x, a^2(1-e^2)/2 y, 0)`, `N=(x,y,z)` | `(M2N x N).(0,0,1) = (5/2)a^2 e^2 x y` | cross-product component; expand (chem `secular_spin_rate_projection`) |
| M1O-42 | none | `(15/2)(3/5)(-4/5) = -18/5` | rational arithmetic |
| M1O-43 | none | `(18/5)/8 = 9/20` | rational arithmetic |
| M1O-44 | none | `9/20 = 2*(9/40)` | rational arithmetic |
| M1O-45 | `Delta s=(15/2)mu a0^2 e0^2 (P.N0)(Q.N0)L`, `P.N0=3/5`, `Q.N0=-4/5` | `Delta s = -(18/5)mu a0^2 e0^2 L` | substitute the two orientation constants; use M1O-42 |
| M1O-46 | `p-p0=(|s0|/(kappa e0))Delta s`, `Delta s=-(18/5)mu a0^2 e0^2 L`, `e0>0` | leading term `= -(18/5)mu a0^2 e0 |s0| L/kappa` | substitute `Delta s`; cancel one `e0` |
| M1O-47 | leading term `= -(18/5)mu a0^2 e0 |s0| L/kappa`, `L >= S^{-3/2}/(8 sqrt Gamma)`, `Gamma>0` | leading term `<= -(9/20)mu a0^2 e0|s0|/(kappa sqrt Gamma) S^{-3/2}` | multiply the negative coefficient by the `L` lower bound; `(18/5)/8=9/20` |
| M1O-48 | `c_* = (9/40)mu a0^2 e0|s0|/(kappa sqrt Gamma)` | `2 c_* = (9/20)mu a0^2 e0|s0|/(kappa sqrt Gamma)` | rational arithmetic `2*(9/40)=9/20` |
| M1O-49 | `c_*>0`, `C>0`, `S>(C/(2c_*))^2` | `2c_* S^{-3/2} > C S^{-2}` | multiply by `S^2>0`; `S^{1/2}>C/(2c_*)` |
| M1O-50 | `S>1` | `S^{-3/2} > S^{-2}` | multiply by `S^2`; `S^{1/2}>1` |
| M1O-51 | `e0=0` | `(9/40)mu a0^2 e0|s0|/(kappa sqrt Gamma) = 0` | substitute `e0=0`; the `e0=0` boundary of Theorem B's leading term |

### Group F: pair-nearest and third-body gaps

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-52 | `R>=S`, `r<=4a0`, `S>=8a0`, `a0>0` | `R-r >= S/2` | `R-r >= S-4a0 >= S-S/2 = S/2` |
| M1O-53 | `S>8a0`, `r<=4a0` | `r < S/2` | `r<=4a0<S/2` |
| M1O-54 | `R>=S`, `r<=4a0`, `S>8a0` | `R-r > r` | `R-r>=S/2>r` (M1O-52, M1O-53) |
| M1O-55 | `R-r>S/2`, `r<S/2` | `R > 2r` | add: `R = (R-r)+r > S/2+r > 2r` |

### Group G: worked exact-rational instances (checks, not floats)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-56 | `kappa=1`, `a0=1`, `e0=1/2`, `De=0`, `DI=0` | `d'=1/2=p0` and `p0-d'=0` | exact rational: `(1-1/2)/(2*(1/2))=1/2`, `a0(1-e0)=1/2` |
| M1O-57 | `kappa=1`, `a0=1`, `e0=1/2`, `De=1/10`, `DI=0` | `d'=2/5`, `p0-d'=1/10=a0 De` | exact rational; tight case of M1O-23 |
| M1O-58 | `kappa=1`, `a0=1`, `e0=1/2`, `De=0`, `DI=1/10` | `d'=5/12`, `p0-d'=1/12 <= 1/5=2a0^2 DI/kappa` | exact rational; slack case of M1O-23 |

Rows M1O-56 to M1O-58 are exact rational instances of the floor formula, not float runs; they
check the algebra of M1O-22 and M1O-23 at sample rational data.

## Coverage of every case of the child's claim

| Case of the child's claim | Eligible rows | Status of the case |
|---|---|---|
| Original claim `d-C S^{-2}` | M1O-49, M1O-50 | arithmetic core of the refutation: `S^{-3/2}` beats every `C S^{-2}`; the family itself is D-FAM |
| Drift bounds `|I-I0|<=DI`, `|e-e0|<=De` | M1O-16, M1O-17 (consume the bounds) | the derivation of `DI`, `De` is D-DRIFT; the rows use them as explicit antecedents |
| `|e-e0| <= |A-A0|` | none | D-A-E (reverse triangle for the eccentricity vector) |
| `r <= kappa(1+e)/(2|I|) < 4a0` | M1O-03, M1O-10, M1O-12, M1O-13, M1O-14 | complete scalar chain given the (P) sandwich and the drift antecedents |
| `r >= d'` from perturbations | M1O-19, M1O-20, M1O-21 | complete given `|I-I0|<=DI` |
| `p0-d' <= a0 De+2a0^2 DI/kappa` | M1O-22, M1O-23 | complete algebra; verified exactly by M1O-56..M1O-58 |
| `p0-d' = O(S^{-3/2})` with explicit `C` | M1O-27, M1O-37, M1O-28..M1O-36 | complete arithmetic |
| safe launch `p0>=d` gives `d-L` gap | M1O-24 | complete given the floor `r>=d'` |
| pair stays nearest, `R-r>=S/2>r` | M1O-52..M1O-55 | complete given `R>=S`, `r<=r+`, `S>8a0` |
| `theta>=1/2`, `gamma>=M0/2` | M1O-25, M1O-26 | complete given `eps1<=32M0a0` as antecedent (D-TAYLOR) |
| explicit constants `256, 2048, 2304, 4096/3, 16384, 32` | M1O-28..M1O-36 | complete integer/rational arithmetic |
| Theorem B spin coefficient `-18/5` | M1O-42, M1O-45 | complete coefficient substitution |
| Theorem B sharp constant `c_*`, `2c_*` | M1O-43, M1O-44, M1O-47, M1O-48 | complete arithmetic given `L >= S^{-3/2}/(8 sqrt Gamma)` (D-LEMMA-L) |
| pericentre drop `-(18/5)mu a0^2 e0|s0|L/kappa` | M1O-46 | complete algebra given `dp/dsigma=1/(2 kappa e0)` (D-DERIV) |
| `e0=0` leading term vanishes | M1O-51 | complete; the vanishing is stated as the child's remark |
| spin slack `sigma_in >= sigma0-O(S^{-3/2})` | M1O-38..M1O-40 (monotone shadow only) | the `O` estimate is D-SIGMA; only monotonicity rows survive |
| re-entry box: same pair, same Jacobi variables | none | D-BOX-STRUCT |
| transversality and trip-time bound | none | D-DYN |
| Theorem A drift derivation, bootstrap, Lemma AV, Lemma PC, Jacobi equations, Taylor bounds | none | D-DRIFT, D-BOOT, D-AV, D-PC, D-ODE, D-TAYLOR |
| Theorem B family, spin change, `N` barely turns, Lemma L, Lemma PC | none (coefficients only) | D-FAM, D-SPIN, D-NTURN, D-LEMMA-L, D-PC |
| `C^k` map bound | none | D-CK (named sorry) |
| next launch / S2 | none | D-S2 (named sorry, ill-posed) |
| per-trip losses combine to one margin | none | D-SUM (named sorry; `m1o-no-summable-shortcut`) |
| explicit `C_Z` of Lemma AV | none | D-CZ |
| float run `Delta p*S^1.5 = -0.849`, spin ratios, `|Delta I|*S^3<1.3` | none | D-FLOAT (numerical evidence) |
| notes 51, 49, 92, 125, 105, 108 | none | D-SRC (not opened) |

No case of the child's claim is omitted: each has either eligible rows or a DROPPED entry, and the
dynamical cases have both a scalar shadow and a DROPPED entry.

## DROPPED (ineligible), with the exact reason

- **D-ORIG. The claim as stated, `d - C S^{-2}`.** False (Theorem B). Not a theorem to prove; only
  the sharpness arithmetic M1O-49/M1O-50 is kept, and the family that attains the loss is D-FAM.
- **D-DRIFT. The drift derivation `|I-I0|<=DI`, `|e-e0|<=De`.** The exact `Delta I` identity, the
  `W2` potential, `I'=dW2/dt-grad_Y W2 . Y'`, the `A'` bound `2 sqrt(2 kappa r)|F|/kappa`, and the
  `L` integrals are hand real analysis and ODE estimates over an integral. Ineligible: `A06`,
  external analysis. Only the scalar consequences (M1O-16, M1O-17, M1O-19) are eligible, with the
  drift bounds as explicit antecedents.
- **D-A-E. `|e-e0| = ||A|-|A0|| <= |A-A0|`.** The reverse triangle inequality for the eccentricity
  vector norm; a vector join, not a scalar one-step row. Taken as the explicit antecedent
  `|A-A0|<=De` where the floor needs it.
- **D-BOOT. The bootstrap on (B1) `r<=r+`, (B2) `|I|>=|I0|/2`, (B3) `e<=(1+e0)/2`.** The
  last-time argument, the strict closing by continuity, and "T is the end of the trip" are ODE
  continuity and external analysis. Only the per-condition arithmetic (M1O-10..M1O-18) is eligible.
- **D-ODE. The Jacobi equations of motion and the total angular momentum `J`.** Hand join 1 plus a
  derivation over the three bodies. Ineligible: external analysis / unproved join.
- **D-TAYLOR. The Taylor bounds (F), (W), (O), (E) on the tide.** `D^2(1/|w|)` norm `2/|w|^3`, the
  third-derivative norm `24/|w|^4`, and `eps1<=32M0a0` are a hand spectral/Taylor analysis with a
  cited norm computation. Ineligible: cited source / external analysis. `eps1<=32M0a0` enters
  M1O-26 only as an explicit antecedent.
- **D-CS. The range `kappa r(1-e) <= sigma <= kappa r(1+e)`.** From `sigma=kappa(r+A.q)` and
  `A.q >= -e r` via Cauchy-Schwarz on the eccentricity vector. Unproved read-only vector join; it
  enters M1O-03/M1O-04 only as explicit antecedents.
- **D-LEMMA-L. Lemma L: existence of a radial launch with `M>=2S` and `L>=S^{-3/2}/(8 sqrt Gamma)`.**
  Monotone radial-energy argument and a definite integral. Ineligible: external analysis, `A06`. The
  lower bound enters M1O-47 as an explicit antecedent.
- **D-AV. Lemma AV (averaging), hand join 3.** The periodic Kepler flow, `G`, `f_bar`, the identity
  `X_K G=f-f_bar`, differentiating `G(phi_s z)` and integrating by parts, and the compactness
  constant `C_Z`. Ineligible: `A06`, `A15`, external analysis, unproved join.
- **D-PC. Lemma PC (passage), hand join 3.** The polar angles `phi_q, phi_A`, `phi_q'=s/r^2`, the
  crossing of a multiple of `2 pi`, and the window argument. Ineligible: `A15`, external analysis.
- **D-FAM. The Theorem B radial-launch family.** Planar construction, `P.N0=3/5`, `Q.N0=-4/5`,
  `Gamma`, the compact level set `E -> m_red I0`, `a0(S)` convergence. Ineligible: external
  analysis. Only the coefficient arithmetic M1O-41..M1O-51 is eligible.
- **D-SPIN. The spin-change split in Theorem B step 1.** The quadrupole/remainder decomposition and
  the `O(S^{-5/2})` remainder via (O). Ineligible: `A06`, external analysis.
- **D-NTURN. "N barely turns", `|N-N0|=O(S^{-2})`, `Q_out=L N0N0^T+O(S^{-7/2})`.** Hand integral of
  the turning rate and a tensor expansion. Ineligible: external analysis.
- **D-DERIV. `p` as a smooth function of `(sigma,I)` and `dp/dsigma=1/(2 kappa e0)`.** An implicit
  derivative of the Kepler pericentre at `0<e0<1`. Ineligible: external analysis. Its consequence
  enters M1O-46 as an explicit antecedent.
- **D-DYN. The re-entry box's transversality `R'(t*)^2>=2 gamma(1/S-1/M)` and the trip-time bound
  `t*<=pi M^{3/2}/sqrt(2 gamma)`.** Monotone radial-energy argument and a closed-form integral
  (with `pi`). Ineligible: `A06`, `A15`, external analysis.
- **D-SIGMA. The spin slack `sigma_in >= sigma0 - O(S^{-3/2})` and "this order is sharp".** A
  smooth-function variation estimate plus Theorem B. Ineligible: external analysis. Only the
  monotone rows M1O-38..M1O-40 survive.
- **D-BOX-STRUCT. "Same pair, same Jacobi variables" for the re-entry box.** A structural statement
  about the map, not an implication. Ineligible: unproved join / external analysis.
- **D-CK. `c_k_bounds_of_the_launch_to_reentry_map`.** The `C^k` variational recursion, the
  Gronwall/implicit-function bounds `exp(Lam t*)`, and the Kepler-shear bound. Named sorry; hand
  proof only for `C^1`. Ineligible: external analysis, open sorry.
- **D-S2. `the_inbound_crossing_is_a_launch_of_the_next_trip`.** The inbound crossing has `R'<0`;
  the next launch is an outward crossing after the compact phase. Ill-posed as stated, open S2.
  Ineligible: named sorry, external analysis.
- **D-SUM. `per_trip_losses_combine_to_a_common_margin`.** The per-trip spin drifts of order
  `S^{-3/2}` with either sign; a common margin needs cancellation over trips. Named sorry; the
  non-summability blocker is `m1o-no-summable-shortcut` (per-trip absolute bounds diverge). Not an
  elementary obligation.
- **D-CZ. Explicit values of the compactness constant `C_Z` of Lemma AV.** Needed only to make
  `S_1` explicit; existence is by compactness. Ineligible: external analysis.
- **D-FLOAT. The DOP853 float run.** `Delta p*S^{1.5}=-0.859,-0.847,-0.848,-0.849`, spin ratios
  `1.021,1.000,1.001,1.001`, `|Delta I|*S^3<1.3`. Numerical evidence only; decides nothing.
- **D-SRC. Cited and unread sources.** Notes 51, 49, 92, 125, 105, 108, and the earlier version's
  quoted 105/108 (only `r>=sigma/(kappa(1+e))` re-derived here). Not opened; nothing rests on them.
- **D-A06, D-A15, D-WAVE. Atoms excluded by the round rule.** FTC2 / any integral term former,
  symbolic trigonometry / `pi`, and any wave-integral atom. No eligible row uses one; the integral
  and trigonometric pieces sit in D-DRIFT, D-LEMMA-L, D-AV, D-PC, D-DYN.

## What this does and does not do

This is a mechanical decomposition of `m1o-reentry-same-pair-gap-floor`, not a proof of it and not a
proof of `M1`. It isolates 58 eligible algebra, order, substitution and exact-rational obligations.
The corrected floor `d'` and its `S^{-3/2}` loss are covered by the scalar chain given the drift
bounds `DI`, `De`; the drift derivation, the bootstrap, the averaging and passage lemmas, the
Theorem B family and its dynamical steps, the re-entry box's structural and transversality content,
and the three sorries (`C^k`, S2, per-trip combination) are DROPPED. The hypothesis `eps1<=32M0a0`,
the drift bounds, the (P) sandwich, the `c_*` lower bound `L>=\dots`, and `dp/dsigma` remain open,
unweakened, and appear only as explicit antecedents. No existing file was edited and no chemlean
program was written. `--sorries` on `general_theorem.chem.py` is unchanged; the child's own file
reports `not finished (11 theorems; resting 3 on sorry, 2 on assumptions)`.
