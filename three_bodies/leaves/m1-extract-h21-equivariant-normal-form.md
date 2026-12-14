# m1-extract-h21-equivariant-normal-form: mechanical micro-ledger for child h21-equivariant-normal-form under parent H2

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`h21-equivariant-normal-form` of parent `H2` in [`LEAF_B.md`](../LEAF_B.md). It is read-only:
this file is new, no existing leaf, program or ledger is edited, and no proof program is
written. It extracts only elementary obligations that current chemlean could check as exact
algebra, order, substitution or quotient/remainder. Nothing here closes `H21`, `H2`, `H` or
`D`, and no row is a self-declared strict closure.

## Read basis

- [`h21-equivariant-normal-form.md`](h21-equivariant-normal-form.md): read in full. Section 1
  is the statement; section 2 the weights; section 3 the scheme and order counts; section 4
  the hand analytic estimates; section 5 names what the toy program checks; sections 6 and 7
  are corrections and residual joins.
- [`h21-equivariant-normal-form.chem.py`](h21-equivariant-normal-form.chem.py): read in full.
  The only proved theorems are the four toy-model facts of section 5
  (`every_weight_below_twelve_is_free_of_the_angle...`, the zero-mean bracket,
  `the_first_mean_correction_is_at_weight_twelve...`, and the assembled toy count). The fifth
  theorem `h21_order_counts` and `the_total_spin_is_kept_exactly` carry the analytic and
  geometric `sorry`s. The toy program does not check the real system.
- Directly linked dependency ledgers, read only as far as the blockers need:
  [`r2-g1-h21-lie-step-cauchy-weights.md`](r2-g1-h21-lie-step-cauchy-weights.md) (sections 1
  to 3: corrected weight conventions, `p0 = p`, the loss `3 delta` per step, and the sharp
  outer field); [`r2-g1-h21-fixed-parameter-reduction.md`](r2-g1-h21-fixed-parameter-reduction.md)
  (statement and joins, to identify the `p`-frozen blocker); and the headers of
  `r2-g1-h21-induction-and-p-analyticity.md` and `r2-g1-h21-data-exact-weights.md`, to
  identify the `p`-analyticity and data-weight blockers. Also read:
  [`m1-extract-h.md`](m1-extract-h.md), items D03 and D04, which already classify H2/H21 as
  wave-integral composition and external analysis.
- Cited notes (183 section 1, 52 sections 1 to 4, 185 equation (1)) are named in the child but
  **not read here**; nothing below rests on them. Arnold-Kozlov-Neishtadt is quoted by the
  child and **not read**. No numeric, float or CAS check is used.

## The exact remaining claim of child H21

`LEAF_B.md` row `H21` (read): **"Remove the inner phase to arbitrary fixed order"**, under
`H2` "Compute the motion over one revolution in the band". The child's section 1 states the
claim to split, in the notation of note 183:

> Fix `n`, `m`. There are `p0 > 0` and finitely many rotation-invariant analytic functions
> `G_6, ..., G_{n-1}` on nested complex tubes such that the composite `Phi` of their time-one
> maps is canonical, preserves `L` exactly, moves the inner variables by `O(p^6)` and the
> scaled outer variables by `O(p^7)`, and for `p <= p0`
>
>     E o Phi = -1/(2I^2) + rho B - <Psi> + p^12 D + R,
>
> with `D` independent of the inner mean longitude and `D`, `R / p^n` bounded in `C^m` on a
> smaller real tube. If `n <= 12` the `p^12 D` term is absorbed in `R`.

The child's status is `proved-conditional`. Its section 3 order counts are called algebra, its
section 4 estimates a hand proof of standard facts, and its section 5 toy a check of a toy. The
true blockers are the joins J1 to J6 (data weights, the Kepler circle action, Cauchy and Lie
series, the frozen-parameter reduction, and analyticity in `p`) and the real-system shape. The
leaf's own sentence "the statement is true as written" is its assertion; this ledger does not
certify it.

The mechanical residue is the finite order and exponent bookkeeping of section 3, plus the
linear algebra of a mean projection and the substitutions of the induction. Those survive when
every analytic, geometric or flow premise is made an explicit antecedent and its proof is
dropped. The eligible rows below do not establish the analytic hypotheses; they show only what
the scheme does with them.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar hypotheses (or an induction hypothesis of the stated scheme) and whose one step
is finite algebra, order, substitution, or quotient/remainder. A piece is DROPPED when it needs
`A06`, `A15`, wave-integral composition, a cited mathematical source, an unproved read-only join,
external analysis, or numerical evidence. No row assumes the child's final conclusion. Where a
row is conditional on a dropped antecedent, the row says so and the antecedent is named in
DROPPED; the row then establishes only the propagation, not the antecedent.

## Notation

`p` is real with `0 < p <= 1`; `rho > 0`; `s`, `n`, `a`, `b`, `w` are integers unless a row says
otherwise. `n_T(F)` is the sup norm of `F` on a tube `T`; `n'_T(F)` is the sup of the modulus of
all first derivatives. `A` is the inner-angle mean: a linear, idempotent operator. A function has
**weight `w`** when `n_T(F) <= C p^w` and `n'_T(F) <= C p^w`. `{F,G}` is the Poisson bracket;
`{F,rho B}_out` is its outer part. `rest` is the Lie-series remainder of section 3. `D`, `R`,
`M_s`, `Z_s`, `Psibar` are as in the child.

## Eligible ledger (HN-01 to HN-48, dependency order)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| HN-01 | `p > 0`; real `a`, `b` | `p^a p^b = p^(a+b)` | exponent law for a positive base |
| HN-02 | `0 < p <= 1`; integers `0 <= a <= b` | `p^b <= p^a` | `p^b = p^a p^(b-a)`; the factor `p^(b-a)` lies in `(0,1]` |
| HN-03 | `p > 0`; `C,D >= 0`; `n_T(f) <= C p^a`; `n_T(g) <= D p^b` | `n_T(f g) <= C D p^(a+b)` | multiply the two bounds and use HN-01 |
| HN-04 | `rho > 0`; `p > 0` | `(rho p^2)(p/rho) = p^3` | cancel `rho`; `p^2 p = p^3` |
| HN-05 | `0 < p <= 1`; integer `s >= 6` | `p^(s+6) <= p^12` | HN-02 with `a = 12`, `b = s+6` |
| HN-06 | `0 < p <= 1`; integer `s >= 6` | `p^s <= p^6` | HN-02 with `a = 6`, `b = s` |
| HN-07 | `0 < p <= 1`; integer `s >= 6` | `p^(s+1) <= p^7` | HN-02 with `a = 7`, `b = s+1` |
| HN-08 | `0 < p <= 1`; integer `n <= 12` | `p^12 <= p^n` | HN-02 with `a = n`, `b = 12` |
| HN-09 | `p > 0`; integer `n` | `p^12 / p^12 = 1` and `p^n / p^n = 1` | divide each by its nonzero value |
| HN-10 | integer `s >= 6` | `2s >= s+6` | subtract `s` from `s >= 6` |
| HN-11 | integer `s` | `6+s = s+6` | commutativity of addition |
| HN-12 | integer `s >= 6` | `12+s >= s+6` | `12 >= 6` |
| HN-13 | integer `s >= 6` | `2s+3 >= s+6` | subtract `s`, then `s >= 3` |
| HN-14 | integer `s >= 6` | `s+3 >= s+1` | `3 >= 1` |
| HN-15 | integers `s >= 0`, `w >= s+6` | `w+s >= s+6` | add `s` to both sides of `w >= s+6` |
| HN-16 | integers `n >= 6`, `J = ceil(n/6)+1` | `6J >= n` | `ceil(n/6) >= n/6`, so `6J >= n+6 > n` |
| HN-17 | integer `n >= 6` | the indices `s = 6, ..., n-1` number `n-6`, an integer independent of `p` | count `(n-1)-6+1 = n-6` |
| HN-18 | integers | `6+6 = 12` | arithmetic; only the numerical equality is kept (its sharpness use is D16) |
| HN-19 | `rho > 0`; `p > 0`; `n'_T(F) <= C p^a`; `n'_T(G) <= D p^b` | the inner part of `{F,G}` has `n_T <= C D p^(a+b)`; the outer part has `n_T <= (C D/rho) p^(a+b+1)` | HN-03; the outer factor `p/rho` gives `(p/rho) C D p^(a+b) = (C D/rho) p^(a+b+1)` |
| HN-20 | `rho > 0`; `p > 0`; `n'_T(F) <= C p^a`; the scaled outer derivative of `rho B` has `n_T <= rho p^2` | the outer bracket `{F, rho B}_out` has `n_T <= C p^(a+3)` | `(p/rho)(C p^a)(rho p^2) = C p^(a+3)` by HN-04 |
| HN-21 | `A` linear; `n_T(A F) <= n_T(F)`; `n_T(F) <= C p^a` | `n_T(A F) <= C p^a` | apply the contraction to the bound on `F` |
| HN-22 | `A` linear and idempotent, `A(A F) = A F` | `A(F - A F) = 0` | `A F - A(A F) = A F - A F = 0` |
| HN-23 | a finite list `T_1, ..., T_m`; `n_T(T_i) <= C_i p^w` | `n_T(sum_i T_i) <= (sum_i C_i) p^w` | triangle inequality and factor out `p^w` |
| HN-24 | `E_s = H0 + rho B - Psibar + M_s + Z_s`; `{H0, G_s} = -Z_s` | `Z_s + {H0, G_s} = 0`, so the `Z_s` term cancels in the Lie series of `E_s` | substitute `-Z_s` for `{H0,G_s}` and add |
| HN-25 | `T` is an iterated bracket of `-Z_s` or `Z_s` with one `G_s`; those have weight `s` and `s`; `0 < p <= 1`; `s >= 6` | `n_T(T) <= C p^(s+6)` | weight `s+s = 2s`; HN-10 gives `2s >= s+6`; HN-02 |
| HN-26 | `T` has weight `6+s`; `0 < p <= 1` | `n_T(T) <= C p^(s+6)` | HN-11 rewrites the exponent |
| HN-27 | `T` has weight `12+s`; `0 < p <= 1`; `s >= 6` | `n_T(T) <= C p^(s+6)` | HN-12; HN-02 |
| HN-28 | `T` is a bracket of `{rho B, G_s}` with one more `G_s`, of weights `s+3` and `s`; `0 < p <= 1`; `s >= 6` | `n_T(T) <= C p^(s+6)` | `(s+3)+s = 2s+3`; HN-13; HN-02 |
| HN-29 | `T` has weight `w+s` with `w >= s+6`; `0 < p <= 1` | `n_T(T) <= C p^(s+6)` | HN-15; HN-02 |
| HN-30 | `rest` is a finite sum of terms, each in one of the categories HN-25 to HN-29, none the single bracket `{rho B, G_s}`; `0 < p <= 1`; `s >= 6` | `n_T(rest) <= (sum_i C_i) p^(s+6)` | apply HN-25 to HN-29 to the terms, then HN-23 |
| HN-31 | `n_T(rest) <= C p^(s+6)`; `0 < p <= 1`; `s >= 6` | `n_T(rest) <= C p^12` | HN-05 |
| HN-32 | `{rho B, G_s}` has weight `s+3`; `0 < p <= 1`; `s >= 6` | `n_T({rho B, G_s}) <= C p^(s+1)` | HN-14; HN-02 |
| HN-33 | `Z_(s+1) = {rho B, G_s} + (rest - A rest)`; `n_T({rho B,G_s}) <= C p^(s+3)`; `n_T(rest - A rest) <= D p^(s+6)`; `0 < p <= 1` | `n_T(Z_(s+1)) <= (C+D) p^(s+3)` | `p^(s+6) <= p^(s+3)` by HN-02; then HN-23 |
| HN-34 | `n_T(Z_(s+1)) <= C p^(s+3)`; `0 < p <= 1`; `s >= 6` | `n_T(Z_(s+1)) <= C p^(s+1)` | HN-14; HN-02 |
| HN-35 | `A` linear; `A({rho B, G_s}) = 0`; `A(rest - A rest) = 0`; `Z_(s+1) = {rho B, G_s} + (rest - A rest)` | `A Z_(s+1) = 0` | linearity gives `0 + 0 = 0` |
| HN-36 | `A` linear and idempotent | `A(rest - A rest) = 0` | HN-22 with `F = rest` |
| HN-37 | `M_(s+1) = M_s + A rest`; `n_T(M_s) <= C p^12`; `n_T(A rest) <= D p^(s+6)`; `0 < p <= 1`; `s >= 6` | `n_T(M_(s+1)) <= (C+D) p^12` | HN-05 gives `D p^(s+6) <= D p^12`; HN-23 |
| HN-38 | `A` linear; `A M_s = M_s`; `A(A rest) = A rest`; `M_(s+1) = M_s + A rest` | `A M_(s+1) = M_(s+1)` | `A M_(s+1) = A M_s + A(A rest) = M_s + A rest = M_(s+1)` |
| HN-39 | `M_6 = 0`; `A` linear | `A M_6 = M_6` | `A 0 = 0` |
| HN-40 | `Z_6 = -(Psi - Psibar)`; `Psibar = A Psi`; `A` linear and idempotent | `A Z_6 = 0` | `A(Psi - A Psi) = A Psi - A(A Psi) = Psibar - Psibar = 0` |
| HN-41 | `D = M_n / p^12`; `A` linear; `A M_n = M_n`; `p > 0` | `A D = D` | `A(M_n/p^12) = (A M_n)/p^12 = M_n/p^12` |
| HN-42 | `E_n = H0 + rho B - Psibar + M_n + Z_n`; `D = M_n/p^12`; `R = Z_n`; `p > 0` | `E_n = H0 + rho B - Psibar + p^12 D + R` | `p^12 (M_n/p^12) = M_n`; substitute `R = Z_n` |
| HN-43 | `n_T(M_n) <= C p^12`; `D = M_n/p^12`; `p > 0` | `n_T(D) <= C` | divide both sides by `p^12 > 0` |
| HN-44 | `n_T(Z_n) <= C p^n`; `R = Z_n`; `p > 0` | `n_T(R/p^n) <= C` | divide both sides by `p^n > 0` |
| HN-45 | `Z_n = R` has weight `n`; `p^12 D` has weight `12`; `n <= 12`; `0 < p <= 1` | `n_T(R + p^12 D) <= (C+C') p^n` | HN-08 gives `p^12 <= p^n`; HN-23 |
| HN-46 | the inner displacement is `<= K p^s`; `0 < p <= 1`; `s >= 6` | the inner displacement is `<= K p^6` | HN-06 |
| HN-47 | the outer displacement is `<= K p^(s+1)`; `0 < p <= 1`; `s >= 6` | the outer displacement is `<= K p^7` | HN-07 |
| HN-48 | `angle = n(dG_s/dp) n(dp/dL)`; `n(dG_s/dp) <= C p^(s-1)`; `n(dp/dL) <= C' p^2`; `0 < p <= 1`; `s >= 6` | `angle <= C C' p^(s+1) <= C C' p^7` | HN-01 gives `(s-1)+2 = s+1`; HN-07 |

## Coverage of every case of the child's claim

| Case or component of H21 | Covered by | Status |
| --- | --- | --- |
| Notation and setting of note 183 (J1) | none | DROPPED D1 (read-only join) |
| `p` frozen; `{F,G} = {F,G}` at constant `p` (step 0, J5) | none | DROPPED D5; the order rows below treat `p` only as a parameter |
| Weights of the data `Psi`, `rho B`, scaled bracket (J2) | HN-04, HN-20 | only arithmetic; the multipole and field data are D2 |
| (W1) bracket weight | HN-19 | value exponents only; derivative closure is D4 |
| (W2) `{F, rho B}` weight | HN-20 | conditional on the scaled field bound of D2 |
| (W3) mean contraction | HN-21, HN-22 | the primitive and its no-width-loss bound are D11 |
| Initial data `M_6 = 0`, `Z_6 = -(Psi - Psibar)` | HN-39, HN-40 | mean identities only; the weight of `Psi - Psibar` is D2 |
| Homological equation and generator `G_s = chi(Z_s)` | HN-24 (cancellation only) | existence, sign and flow are D7 and D11 |
| Lie-series expansion, term list and remainder | HN-25 to HN-30 (weights of listed terms) | the Taylor expansion and remainder are D9 |
| Weight of `rest` and of `{rho B,G_s}` | HN-30, HN-31, HN-32 | eligible arithmetic |
| Zero mean of `(a) = {rho B,G_s}` | HN-35 (propagation only) | the geometric identity is D10 |
| Update `M_(s+1)` and `Z_(s+1)` | HN-36 to HN-38 | mean/osc linear algebra plus weights |
| End: `D = M_n/p^12`, `R = Z_n` | HN-41 to HN-44 | `C^m` bounds are D14 |
| `n <= 12` absorption | HN-45 | eligible order step |
| Inner and outer displacements | HN-46, HN-47 | only the exponent comparison; the flow formula is D13 |
| Rotation by `p(L)` (J6) | HN-48 (conditional on the derivative bounds) | the bounds are D6 |
| Number of steps `n-6` | HN-17 | eligible arithmetic |
| Existence of `p0` and of finitely many `G_s` | none | DROPPED D23 |
| `Phi` canonical; `L` preserved exactly; generators rotation invariant | none | DROPPED D7 and D12 |
| Sharpness of the first mean at 12; generic non-vanishing | HN-18 (only `6+6=12`) | the structural and toy arguments are D16 and D17 |
| Section 6 wording and the r2 corrections | none | DROPPED D18 |

No case is omitted. Every eligible component appears as a row; every component that fails the
rule appears in DROPPED with its reason. The rows are a decomposition of the bookkeeping, not a
proof of H21.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | J1: setting and notation of note 183 section 1 and note 95 (`H0`, `rho B`, `-Psi`, `L = s+rho h`, `p = rho sqrt(K)/|L|`, domain bounds) | unproved read-only join; cited internal source, not derived |
| D2 | J2: `Psi` analytic and bounded with derivatives, `Psi = sum p^w psi_w`, `|q|/|Y| = O(p^2)`, scaled bracket `{Y',rho V'} = p`, field of `rho B` of size `p^3` | unproved read join; multipole expansion and external analysis. Only the arithmetic `(rho p^2)(p/rho)=p^3` survives (HN-04, HN-20) |
| D3 | J3: Kepler flow as a symplectic `2 pi`-periodic circle action on a complex tube, commuting with rotation, bounds independent of `p`, regular at `e = 0` | cited internal source (note 52) and external analysis |
| D4 | J4: Cauchy estimates, Lie series with constants, derivative loss `C/delta`, contraction of the generator norm | textbook source named but not read; external analysis. The remainder count `6J >= n` is the only arithmetic shadow (HN-16) |
| D5 | J5: `p = rho sqrt(K)/|L|` is a Casimir, `{p,G}=0`, and the chain-rule reduction to the frozen-`p` bracket | unproved hand join; no elementary chemlean step for derivatives through `p(L)` is given or claimed |
| D6 | J6: analyticity of the data in `p` on a disc of radius `p/2`, and `n(dG_s/dp) <= C p^(s-1)` | explicitly assumed in the child and not checked; unproved join. HN-48 keeps only the exponent consequence |
| D7 | Existence of the time-one maps, generation of `Phi` by a Hamiltonian flow, and canonicality of the composite | flow and symplectic geometry; external analysis |
| D8 | Picard existence for time one, the domain loss per step, and the inverse-map bounds (section 4.2, 4.4, 4.6) | ODE and analytic estimates; external analysis |
| D9 | Taylor with integral remainder; the truncation `J = ceil(n/6)+1` leaves a remainder of weight at least `n`; the enumeration of the terms of `rest` | analytic remainder and external analysis. The per-term weights and the count HN-16 are the eligible part |
| D10 | Zero mean of `(a)`: `g_s` preserves `rho B`, `{F o g_s, rho B} = {F,rho B} o g_s`, `A{F,rho B} = {A F,rho B}`, hence `A{rho B,G_s}=0` | geometric/symplectic join through the flow; external analysis. HN-35 propagates the identity but does not prove it |
| D11 | (W3) primitive `chi` loses no width; `G_s = chi(Z_s)` has weight `s`; `G_s` is rotation invariant | cited internal source (note 52) and analytic bounds; the primitive is a wave-integral construction |
| D12 | Rotation invariance of every generator, `{G_s,L}=0`, and `L o Phi = L` exactly | read join J3 and flow invariance; external analysis |
| D13 | The time-one map moves a coordinate by `{x,G_s}` plus higher terms; the field and flow bounds behind the displacements | flow and analytic estimates; only the exponent comparisons HN-46 and HN-47 survive |
| D14 | `D` and `R/p^n` bounded in `C^m` on the final real tube (section 4.5) | Cauchy estimates; external analysis |
| D15 | Smooth dependence of `D` on `p`; `D` includes the means of every term of weight 12 up to `n-1` | analyticity in `p` (J6) and a read of the multipole series; external analysis |
| D16 | Sharpness "12 is the first mean": the only mean at lower weight would come from `{rho B,G}`, which is oscillation free; generic non-vanishing of the weight-12 mean | structural argument plus toy evidence; the toy does not speak for the real `Psi`. HN-18 keeps only `6+6=12` |
| D17 | Section 5 toy model: the four exact Gaussian-rational theorems, the trig-mode check, and the assembled toy count | evidence about a toy, not the real system; the program itself says it does not check the real shape. It also uses trigonometric-mode algebra of the kind the round rule excludes under `A15`/wave composition |
| D18 | Section 6 wording, and the r2 corrections (`p0 = p`, loss `3 delta` per step, sharp outer field, `J >= 2`) | corrections to constants and wording of the dropped analytic estimates; no eligible row depends on them |
| D19 | `A06`, `A15`, wave-integral composition, and any integral or trigonometric atom anywhere in the averaging construction | explicitly ineligible by the round rule; `m1-extract-h.md` D03/D04 classify H2/H21 this way |
| D20 | Every float, `Decimal`, grid, seeded sample, sympy/CAS run, or numeric order test in the child or its siblings | numerical evidence; decides nothing |
| D21 | Cited sources: Arnold-Kozlov-Neishtadt, Giorgilli, Poeschel, note 52, note 183, note 185, and the note-95 lines | cited mathematical sources; not read here or not derived. Nothing eligible rests on them |
| D22 | All unproved read-only joins J1 to J6 of the child, and the joins of the r2 sibling leaves | unproved read-only joins; ineligible by the rule |
| D23 | The existential `p0 > 0` and "finitely many `G_6, ..., G_{n-1}`" | existence claim obtained from the analytic/flow construction; not an algebra step |
| D24 | Reading `I`, `B`, `<Psi>` at the new coordinates and comparing old and new data | requires the inverse map and analytic re-expansion (D8, D14); external analysis |

## Boundary

This ledger is a mechanical decomposition, not a proof of `h21-equivariant-normal-form`. It does
not prove the analytic estimates, the circle action, the frozen-parameter reduction, the
zero-mean identity, canonicality, the `L` conservation, or the existence of the generators. Every
eligible row is a single exact implication about exponents, order, linear projections or
substitution; every piece that needs `A06`, `A15`, wave-integral composition, a cited source, a
read-only join, external analysis, or numerical evidence is named in DROPPED. The rows are
conditional where they use a dropped antecedent, and no row is a self-declared strict closure.
`--sorries` on `general_theorem.chem.py` is unchanged by this file.
