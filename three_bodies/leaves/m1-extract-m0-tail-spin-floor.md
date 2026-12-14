# m1-extract-m0-tail-spin-floor: mechanical micro-ledger

Date: 2026-12-14. Extract step of the mechanical micro-ledger round for child
`m0-tail-spin-floor` under parent `M0` in [`LEAF_B.md`](../../LEAF_B.md). Read-only: this file
is new, no existing leaf, program or ledger is edited, and no proof program is written. It
extracts only elementary obligations that current chemlean could check as exact algebra, order,
substitution or quotient/remainder steps. Nothing here closes the child, `M0` or `S2`, and no row
is a self-declared strict closure.

## Read basis

- [`m0-tail-spin-floor.md`](m0-tail-spin-floor.md) and
  [`m0-tail-spin-floor.chem.py`](m0-tail-spin-floor.chem.py), the whole child.
- [`m0-pair-floor-from-spin.md`](m0-pair-floor-from-spin.md), the directly linked dependency
  it names for the distance floor. Read in full; opens into the child's item 5.
- [`m1-extract-m0-pair-floor-from-spin.md`](m1-extract-m0-pair-floor-from-spin.md), the
  dependency's own extraction. Read for the algebra rows and the dropped joins; its `M0F` rows
  are the fine split of the floor chain repeated more coarsely here as `TSF-20` to `TSF-27`.
- [`LEAF_B.md`](../../LEAF_B.md) row `M0` only.

The child's other sources (`the_end_state.chem.py`, `m0-confinement-bound.md`,
`m0-dichotomy-last-trip.md`, `m0-recurrence-excludes-nothing.md`) were not opened; the two rows
that need them are marked in DROPPED. Papers named inside the child were not read; nothing below
rests on a paper. A float run is named in DROPPED as numerical evidence.

## The exact remaining claim of the child

The leaf is **reduced, not closed**. It corrects the task statement to (C1)/(C2) and proves
Theorems A, B, B', E and Lemmas S, S' up to named `sorry`s and hand joins. Its one open core is
item 5. The claim to split is the whole corrected statement:

> **(C1)** Let `J` be compact, forward invariant, gaps `>= d` on `J`, `x0 in J`. Then
> `J = J_inf union T` with `J_inf` compact, invariant both ways, all gaps `>= d` for all
> `t in R`, and `T` mu-null; if `J` is the closure of its inside then `T` is empty.
> **(C2)** The weaker target is an explicit continuous lower bound `f` for the tail minimum
> gap, which can be positive only away from `closure(Hit)`.
> **(Item 5, open)** For the close pair at every near-encounter on `[t0, infinity)`, with
> `kappa = G(m_i+m_j)`, `eps` the pair two-body energy and `s` the pair specific angular
> momentum: show `|s| >= sigma_0 > 0` and `eps <= 0` for explicit rational `sigma_0`; then
> `m0-pair-floor-from-spin` gives `gap >= sigma_0^2/(2 kappa)`.
> **(Items 6, 7, open)** the finite-description class `T3`, and hypothesis `(W)` that
> `closure(Hit)` meets `{g > 0}`.

The coverage table below reaches every case. The eligible rows are only the scalar algebra,
order, substitution and finite set logic inside these claims. Every analytic, measure-theoretic,
vector, cited or open piece is named in DROPPED with its exact trigger.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose one step is finite algebra, order,
substitution, quotient/remainder or finite set logic. It must not need `A06`, `A15`,
wave-integral composition, a cited mathematical source, an unproved read-only join, external
analysis or numerical evidence. A desired conclusion is never written as a hypothesis. The
scalar antecedents borrowed from the dependency (`s2 <= r^2 u2`, `eps <= 0`, `sn >= sigma`) are
exact antecedents of different conclusions, never restatements of them. Vector identities,
derivatives, integrals, limits, measure and compactness are never derivable here, so they enter
only as antecedents and their proofs are DROPPED.

Conventions. `Q` rational. `ell2 = |L|^2`, `absE = -E > 0`, `i = I > 0`, `ip = I'`,
`ipp = I''`, `z = ip^2`. For the pair: `r = |q| > 0`, `u2 = |u|^2`, `s2 = |s|^2`,
`s = q x u`, `w = kappa/r`, `eps = u2/2 - w`. `iota0 = (4 ell2/(G0 + 8 absE a))^2` with
`G0 = (ip(0)^2 + 4 ell2)/sqrt(I(0))`. The symbols `ip`, `ipp`, `zp`, `Gp` are given scalars with
the displayed formulas; the rows are algebraic identities among scalars, not differentiations.

## Eligible ledger (TSF-01 to TSF-30, dependency order)

### Lemma S algebra

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TSF-01 | `i>0`; `ell2 + ip^2/4 <= 2*T*i` (Sundman inequality, antecedent) | `(ell2 + ip^2/4)/i <= 2*T` | divide by `i>0` |
| TSF-02 | `ipp = 4*T - 2*U`; `T = E + U`; `E<0`; `absE = -E` | `ipp = 2*T - 2*absE` | substitute `U = T - E`; `4T-2U = 2T+2(T-U) = 2T+2E` |
| TSF-03 | `2*T >= (ell2 + ip^2/4)/i`; `ipp = 2*T - 2*absE` | `ipp >= ell2/i + ip^2/(4*i) - 2*absE` | substitute the lower bound for `2*T` and expand |
| TSF-04 | `i>0`; `z = ip^2`; `ipp = ell2/i + z/(4*i) - 2*absE`; `zp = 2*ip*ipp`; `G = (z+4*ell2)*i^(-1/2)`; `Gp = zp*i^(-1/2) - (1/2)*(z+4*ell2)*ip*i^(-3/2)` | `Gp = -4*absE*ip*i^(-1/2)` | substitute `zp` and `ipp`; expand; the `ell2` and `z` terms cancel |
| TSF-05 | `ipp >= ell2/i + z/(4*i) - 2*absE`; `ip<0`; `z=ip^2`; `zp = 2*ip*ipp`; `Gp` as in TSF-04 | `Gp <= 4*absE*abs(ip)*i^(-1/2)` | `ip<0` gives `zp <= 2*ip*(...)`; substitute and apply TSF-04; `-ip = abs(ip)` |
| TSF-06 | `G = (z+4*ell2)*i^(-1/2)`; `z>=0`; `ell2>=0`; `i>0` | `G >= 4*ell2/sqrt(i)` | `z+4*ell2 >= 4*ell2`; divide by `sqrt(i)>0` |
| TSF-07 | `i>0`; `i < ell2/(4*absE)`; `absE>0`; `ell2>=0` | `ell2/i - 2*absE >= ell2/(2*i) > 0` | `4*absE*i < ell2` gives `2*absE < ell2/(2*i)`; subtract |
| TSF-08 | `0<b<a`; `ell2>=0`; `absE>0`; `4*ell2/b <= 4*ell2/a + 8*absE*(a-b)` | `ell2 <= 2*absE*a*b` | multiply by `a*b>0`, divide by `4*(a-b)>0` |
| TSF-09 | `ell2 <= 2*absE*a*b`; `a>0`; `b>0`; `a^2 <= Imax`; `absE>0` | `b^2 >= ell2^2/(4*absE^2*Imax)` | square the positive inequality; replace `a^2` by the larger `Imax` in the denominator |
| TSF-10 | `b>0`; `4*ell2/b <= G0 + 8*absE*a`; `ell2>=0`; `absE>0`; `a>0`; `G0>=0` | `b >= 4*ell2/(G0 + 8*absE*a)` | multiply by `b>0`; divide by the positive denominator |
| TSF-11 | `b >= B>0`; `Itm = b^2`; `iota0 = B^2` | `Itm >= iota0` | square the nonnegative inequality |
| TSF-12 | `iota = min{I0, ell2/(4*absE), ell2^2/(4*absE^2*Imax), iota0}`; `Itm = I0`; `I(t) >= Itm` | `I(t) >= iota` | `iota <= I0 = Itm <= I(t)` |
| TSF-13 | `iota` as TSF-12; `I(t)>=Itm`; `Itm >= ell2/(4*absE)` | `I(t) >= iota` | `iota <= ell2/(4*absE) <= Itm <= I(t)` |
| TSF-14 | `iota` as TSF-12; `I(t)>=Itm`; `Itm=b^2`; `b^2 >= ell2^2/(4*absE^2*Imax)` | `I(t) >= iota` | `iota <= ell2^2/(4*absE^2*Imax) <= b^2 = Itm <= I(t)` |
| TSF-15 | `iota` as TSF-12; `I(t)>=Itm`; `Itm=b^2`; `b^2 >= iota0` | `I(t) >= iota` | `iota <= iota0 <= b^2 = Itm <= I(t)` |

### Corollary S' geometry

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TSF-16 | 3-vectors `r_i` in `Q^3`; masses `m_i>0`; `M=sum_i m_i`; `sum_i m_i*r_i = 0`; `r_ij = r_i - r_j`; `I = sum_i m_i*r_i.r_i` | `I = (1/M) * sum_{i<j} m_i*m_j*(r_ij.r_ij)` | expand `sum_{i<j} m_i*m_j*abs(r_i-r_j)^2`; it equals `M*sum_i m_i*abs(r_i)^2 - abs(sum_i m_i*r_i)^2 = M*I` |
| TSF-17 | `I = (1/M)*sum_{i<j} m_i*m_j*r_ij^2`; `mu_s = sum_{i<j} m_i*m_j`; `r_ij^2 <= rmax^2` for all pairs; `m_i*m_j>0` | `I <= (mu_s/M)*rmax^2` | each term is `<=` its coefficient times `rmax^2`; sum the positive coefficients |
| TSF-18 | `I>=iota>0`; `I <= (mu_s/M)*rmax^2`; `mu_s>0`; `M>0`; `rho = sqrt(M*iota/mu_s)` | `rmax >= rho` | `rmax^2 >= M*iota/mu_s`; take the increasing nonnegative square root |
| TSF-19 | pairwise distances `r12,r13,r23>=0`; `rmax = max(r12,r13,r23) >= rho`; `r12 < rho/2`; `rho>0` | `r13 > rho/2` and `r23 > rho/2` | the max is `r13` or `r23`; that one is `>= rho > rho/2`; the other is `>= rmax - r12 > rho/2` by `r12 + other >= rmax` |

### Pair-floor algebra (conditional on the spin floor)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TSF-20 | `r>0`; `kappa>0`; `w=kappa/r`; `eps=u2/2-w<=0` | `u2*r <= 2*kappa` | multiply `eps<=0` by `2*r>0`; add `2*kappa` |
| TSF-21 | `s2 <= r^2*u2`; `u2*r <= 2*kappa`; `r>0` | `s2 <= 2*kappa*r` | `s2 <= r*(r*u2) <= r*(2*kappa)` |
| TSF-22 | `s2 <= 2*kappa*r`; `kappa>0`; `r>0` | `r >= s2/(2*kappa)` | divide by `2*kappa>0` |
| TSF-23 | `eps<0`; `s2 <= r^2*u2`; `r>0`; `kappa>0` | `s2 < 2*kappa*r` | `eps<0` gives `u2*r < 2*kappa`; then `s2 <= r*(r*u2) < r*(2*kappa)` |
| TSF-24 | `eps=0`; `s2 = r^2*u2`; `r>0`; `kappa>0` | `s2 = 2*kappa*r` and `r = s2/(2*kappa)` | `eps=0` gives `u2 = 2*kappa/r`; substitute; divide |
| TSF-25 | `sigma>0`; `sn >= sigma`; `s2 = sn^2` | `s2 >= sigma^2` | `(sn-sigma)*(sn+sigma) >= 0`; both factors are `>=0` |
| TSF-26 | `sn >= sigma>0`; `s2 = sn^2`; `eps<=0`; `s2 <= 2*kappa*r`; `r>0`; `kappa>0` | `r >= sigma^2/(2*kappa)` | TSF-25 gives `s2>=sigma^2`; chain with TSF-22 |
| TSF-27 | `d>0`; `kappa>0`; `sigma>0`; `d < sigma^2/(2*kappa)`; `r<d`; `r >= sigma^2/(2*kappa)` | contradiction | `r < d < sigma^2/(2*kappa) <= r` |

### Theorem A and the pointwise part of Theorem E

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TSF-28 | `Phi` a flow with `Phi_t(Phi_s x) = Phi_{t+s}x` where defined; `J*(d) = {x: orbit defined for all t>=0 and gap(Phi_t x)>=d for all t>=0}`; `x in J*(d)`; `s>=0` | `Phi_s x in J*(d)` | unfold; for `t>=0`, `Phi_t(Phi_s x)=Phi_{t+s}x` is defined and `gap>=d` because `t+s>=0` |
| TSF-29 | `J` forward invariant with the flow defined on `J` for `t>=0`; `gap>=d` on `J`; `x in J`; `J*(d)` as TSF-28 | `x in J*(d)` | unfold: for every `t>=0`, `Phi_t x in J`, so `gap(Phi_t x)>=d` |
| TSF-30 | `f<=g` on `X`; `g(y)=0` for every `y in Hit`; `x in Hit cap X` | `f(x) <= 0` | substitute `g(x)=0` into `f(x)<=g(x)` |

## Coverage of every case of the child's claim

| Case | Covered by | Status |
| --- | --- | --- |
| Theorem A(i) forward invariance of `J*(d)` | TSF-28 | eligible set logic |
| Theorem A(ii) maximality of `J*(d)` | TSF-29 | eligible set logic |
| Theorem A(iii) `x0 in J*(d)` iff `NOHIT(d)` | none | DROPPED DT-07 (needs `J2`) |
| Theorem A(iv) closedness of `J*(d)` | none | DROPPED DT-07, DT-08 |
| Theorem B (the shape `J = J_inf union T`) | none | DROPPED DT-06, DT-11 |
| Corollary B' (no strict barrier) | none | DROPPED DT-06, DT-12 |
| Lemma S Step 1 (Sundman inequality) | TSF-01 consumes it | derivation DROPPED DT-02; scalar use eligible |
| Lemma S Step 2 (virial, `(S)`) | TSF-01, TSF-02, TSF-03 | eligible given the virial identity; identity DROPPED DT-03 |
| Lemma S Step 3 descent identity | TSF-04, TSF-05, TSF-06 | exact rational-function algebra; the sampled checks are DT-22 |
| Lemma S Step 3 integration | none | DROPPED DT-04 |
| Lemma S Step 4, `t_m = 0` case | TSF-12 | eligible |
| Lemma S Step 4, `I(t_m) >= ell2/(4*absE)` case | TSF-13 | eligible |
| Lemma S Step 4, small `I`, `sigma>0` | TSF-07, TSF-08, TSF-09, TSF-14 | eligible algebra; the calculus that produces `sigma` is DT-04 |
| Lemma S Step 4, small `I`, `sigma=0` | TSF-07, TSF-10, TSF-11, TSF-15 | eligible algebra; `iota0` as stated |
| Lemma S conclusion `I(t) >= iota` | TSF-12 to TSF-15 | four cases cover all of Step 4 |
| Corollary S' `I` formula and `rmax >= rho` | TSF-16, TSF-17, TSF-18 | eligible |
| Corollary S' binary near-encounter | TSF-19 | eligible given `rmax >= rho` |
| Corollary S' tidal force over an encounter | none | DROPPED DT-20 (open, not shown) |
| Item 5 pair floor, `eps<=0` branch | TSF-20, TSF-21, TSF-22 | eligible given `s2<=r^2*u2` and `eps<=0` |
| Item 5 pair floor, strict `eps<0` branch | TSF-23 | eligible |
| Item 5 equality boundary `eps=0`, `s=r*u` | TSF-24 | eligible on the scalar side; vector equality `q.u=0` DT-01 |
| Item 5 spin floor to distance floor | TSF-25, TSF-26 | eligible given `sn>=sigma>0` |
| Item 5 exact contradiction test | TSF-27 | eligible |
| Item 5 all-tail spin floor `abs(s)>=sigma_0`, `eps<=0` | none | DROPPED DT-14 (open core) |
| Item 5 tide and summability over the tail | none | DROPPED DT-15, DT-16, DT-17 |
| Theorem E pointwise `f<=0` on `Hit` | TSF-30 | eligible |
| Theorem E closure extension | none | DROPPED DT-13 |
| Item 6 finite-description class `T3` | none | DROPPED DT-18 |
| Item 7 hypothesis `(W)` | none | DROPPED DT-13, DT-19 |

No case of the child is omitted. Every case is either an eligible row or is named in DROPPED
with the exact reason it fails the rule.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| DT-01 | pair Lagrange identity `abs(q x u)^2 + (q.u)^2 = r^2*u2`, its corollary `s2 <= r^2*u2`, and the equality case `q.u=0` iff `s2=r^2*u2` | unproved read-only join (the child's J1 in the dependency; chemlean has no vectors or cross product here). It enters only as an antecedent of TSF-21, TSF-23, TSF-24 |
| DT-02 | many-body Sundman inequality: per-body Lagrange identity plus Minkowski and Cauchy-Schwarz giving `ell2 + ip^2/4 <= 2*T*i` | vector hand step, unproved read-only join; only its scalar consequences TSF-01, TSF-03 are kept |
| DT-03 | virial identity `I'' = 4*T - 2*U`, i.e. `sum_i m_i*r_i.a_i = -U` from homogeneity of degree `-1` | mechanics and differentiation; external analysis. It enters only as an antecedent of TSF-02 |
| DT-04 | Lemma S Step 3 to Step 4 calculus: differentiating `G`, the sign reversal from `ip<0`, integrating `Gp <= 4*absE*abs(ip)*i^(-1/2)`, the least time `t_m`, monotonicity of `ip` from `i''>0`, `ip(t_m)<=0`, and `sigma = sup{s<t_m : ip(s)>=0}` | derivatives, integration, existence of a minimum and a supremum; external analysis. Only the algebraic identities TSF-04 to TSF-15 are kept |
| DT-05 | Sundman 1912, Liouville, Painleve, regularization of binary collision, Bruns' theorem | cited sources, quoted from memory or textbook, not read. Nothing below rests on them |
| DT-06 | J1: Liouville invariance of the microcanonical measure on the reduced level and its positivity on open sets | unproved read-only join; it is the engine of Theorems B, C and Corollary B' |
| DT-07 | J2: Painleve continuation (only collisions stop the flow), and the derived `J*(d)` closedness and `x0 in J*(d)` iff `NOHIT(d)` | cited textbook source and read-only join; Theorem A(iii), (iv) |
| DT-08 | J3: continuity of the minimum gap through binary collision (regularization) | cited textbook source, not read; used only in Theorem E |
| DT-09 | J4: Lemma S as a hand proof | unproved hand proof and read-only join; only its exact algebra survives as TSF-04 to TSF-15 |
| DT-10 | J5: the `m0-confinement-bound` size bound `R<=S1` giving `diam<S1+a`, used to bound `I_max` | unproved read-only join. `Imax` in TSF-09 is taken as an explicit antecedent, never derived |
| DT-11 | Theorem B: decreasing images, compactness, `J_inf`, `mu(J - J_inf)=0`, two-sided invariance, omega-limit, and `J = J_inf` when `J` is the closure of its inside | measure theory, topology and flow regularity beyond the rule; rests on DT-06 |
| DT-12 | Corollary B': the integral of `F(B) - F(B o Phi_t)` over `J`, support of `mu`, and the Lyapunov collapse | integration and measure, resting on DT-06; external analysis |
| DT-13 | Theorem E closure extension `f <= 0` on `closure(Hit)`, and the phrase "positive only on `X minus closure(Hit)`" | continuity and limits; external analysis (and DT-08). Only the pointwise part TSF-30 is kept |
| DT-14 | Item 5 all-tail spin floor: `abs(s) >= sigma_0 > 0` and `eps <= 0` at every near-encounter on `[t0, infinity)`, for explicit rational `sigma_0` | the open core; the leaf states no argument. Open and external analysis; named `sorry` `the_open_core` |
| DT-15 | tide step `abs(s') <= r*abs(U)` and `abs(U) <= 16*a^2/R^3` (note 41) | cited hand source (note 41) and external analysis; a cross-product derivative inequality |
| DT-16 | passage from `abs(s')<=M` to `abs(s(t)) >= abs(s0) - M*T` (integration over the excursion, reverse triangle over an interval) | external analysis, and an integral atom (`A06`); only the algebraic floor TSF-25 to TSF-27 is kept |
| DT-17 | summability of the tide error over an infinite tail, and `m1o-no-summable-shortcut` | external analysis and an open reduction; the child says error classes alone cannot give it |
| DT-18 | Item 6: the finite class of descriptions for which every `NOHIT` start has a certificate (`T3`) | open recursion-theoretic question; external analysis |
| DT-19 | Item 7 hypothesis `(W)`: `closure(Hit)` meets `{g>0}`, and the unstable-manifold expectation | open; not proved. Nothing eligible rests on it |
| DT-20 | "the third body keeps the tidal force bounded over a whole near-encounter", and the pair time scale | the leaf marks this as not shown and as the next step; open, external analysis |
| DT-21 | "the numbers in `rho` are rational up to square roots, so a rational lower bound is computable" | computability claim about radicals; external analysis. The symbolic bound TSF-18 is kept |
| DT-22 | the float run (37 random planar starts, stop at gap `0.01`), the grid/sample checks in the program, and the numeric instance `d=1/10, kappa=1, sigma=1/5` | numerical evidence. The instance also fails its own test: `sigma^2/(2*kappa) = 1/50 < 1/10 = d`, so it does not satisfy `d < sigma^2/(2*kappa)` and is not an instance of TSF-27 |
| DT-23 | `A06` (FTC2 / definite integrals), `A15` (symbolic trigonometry), wave-integral composition or phase averaging | ineligible by the round rule. The child has no integral or trigonometric atom; any route importing them is excluded |
| DT-24 | sources named and not read: notes 7 and `no_wall_is_crossed_one_way_only`, Goldstein/Whittaker, note 89 | cited or unread material; nothing below rests on them |
| DT-25 | joins J1 to J5 of `m0-tail-spin-floor` and J1 to J3 of `m0-pair-floor-from-spin` as proven facts | unproved read-only joins. Their conclusions appear only as antecedents of eligible rows |

## Boundary

This is a mechanical decomposition, not a proof of `m0-tail-spin-floor` and not a proof of `M0`.
It isolates 30 eligible algebra, order, substitution and finite-set-logic obligations. The open
core remains open and is recorded unweakened in DT-14: no row derives the all-tail spin floor
`abs(s) >= sigma_0` or the persistence of `eps <= 0`. The spin floor, when supplied, yields the
distance floor only through TSF-20 to TSF-27, and those rows do not create it. The analytic
content of Lemma S and all of Theorem B/B' is in DROPPED, not restated as eligible. No existing
file was edited and no chemlean program was written. No row is a self-declared strict closure.
