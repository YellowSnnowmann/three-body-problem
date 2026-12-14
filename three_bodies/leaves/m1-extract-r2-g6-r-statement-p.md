# m1-extract-r2-g6-r-statement-p: mechanical micro-ledger for child r2-g6-r-statement-p under parent R

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`r2-g6-r-statement-p` of parent `R`. Parent R is [`LEAF_B.md`](../../LEAF_B.md) row R, line 109:
"A launch reached by the same orbit, at any trip index -- Force a return or already have a global
radius bound." The child is the leaf
[`b4-r-return-statement-p-radial-circular`](b4-r-return-statement-p-radial-circular.md) and its
program [`b4-r-return-statement-p-radial-circular.chem.py`](b4-r-return-statement-p-radial-circular.chem.py),
row 151 of [`m1-micro-inventory.md`](m1-micro-inventory.md). This file is read-only: it writes no
proof program, edits no existing file, and closes no node. `strict_closed = false`; nothing here
is a self-declared strict closure.

## Sources, and read status

- Read in full: the child's leaf (406 lines) and its program (653 lines).
- Read as the directly linked dependency ledger, to place the child under R and to pin its
  blocker: [`m1-micro-inventory.md`](m1-micro-inventory.md) row 151 and the R section (the child
  is a non-strict child of the blocked parent R, evidence "circular first-leg separator open"),
  and [`b4-x-integration-r-node.md`](b4-x-integration-r-node.md) section 5, which names the child
  as the exact open core `statement_P_the_sub_threshold_circular_first_leg` and states the
  blocker: "what blocks it is that the deciding order is not bounded over the compact family (no
  no-flat-algebraic-arc descent on the radial small-`H` strip)". Nothing below rests on any other
  file.
- **Not read, not used as a source of any row:** the notes 122, 125, 126, 127, 128, 129, 130,
  131, 132, 178, 179, 181, 182; the leaves r2, r5, r6 and the spin-slack and note-179 descent
  leaves; any paper. Every use of them is in the dropped section.
- The program was not re-run for this ledger; the leaf records
  `not finished (25 theorems; resting 2 on sorry, 1 on assumptions)` and lists the two named
  sorries. No float run and no grid check is used here.

## The exact remaining claim of the child

From the leaf sections 0, 7, 8 and 10, and the R-node ledger section 5. With `G = 1`, masses
`m1, m2, m3 > 0`, `m = m1 + m2`, `mu = m1 m2/m`, `mu3 = m m3/(m+m3)`, `K = m + m3`, outer
variables `Y, V, R = |Y|, e = Y/R, h = Y x V, s = R^(-1/2), z = V/s, w = e.z`:

> **Statement P.** Unequal inner masses, a compact family with spin slack, the velocity box
> `sqrt(K) <= w <= sqrt(3K)`, the tilt bound `|e x z|^2 <= K/8`, polynomial input height, outer
> data radial at leading order `|e x z|^2 = O(1/R)` (equivalently `h` bounded), in space
> `|Proj e| >= eta` and `e3 != 0`, and **no** lower bound on the inner angular momentum `H`.
> Then one fixed clock order separates permanent fast escape from a turn and re-entry for all
> large `R` -- equivalently, no first parabolic departure.

**P-eq** is P at equal inner masses (`alpha = gamma`).

The leaf reduces P to the sign of the outer energy limit `B_inf = lim B` and its coefficient
cascade `D, b6, Psi, ...`. The two named unshown steps are `subleading_tie_set_after_order_nine`
(the residual R1) and `transfer_of_the_first_leg_to_records` (the transfer, R2). The eligible
rows below are the exact finite algebra, order, substitution and quotient/remainder content of
that reduction; every analytic, model, source and numerical piece is in DROPPED.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose one step is finite algebra, order,
substitution, or quotient/remainder, with no `A06`, no `A15`, no wave-integral composition, no
cited source, no unproved read-only join, no external analysis, and no numerical evidence. A
desired conclusion is never written as a hypothesis. A scalar or geometric antecedent that a
dropped analytic argument would supply is admitted only when it is the exact antecedent of the
elementary implication; supplying it is what the dropped piece would do, and it is not asserted
as proved. No trigonometric atom is used: every "frequency-two" statement below is a polynomial
identity in `(c, s)` with `c^2 + s^2 = 1`, so `A15` is not imported.

## Eligible ledger (RP-E01 to RP-E53, dependency order)

Every row is one step. `show`/`exact` means an exact rational or polynomial identity, inequality
or substitution that chemlean's `show`, `exact`, `given` and rational order can carry. "COND"
marks an eligible implication whose scalar antecedent is supplied by a piece that is itself
dropped; the implication is elementary, the antecedent is not proved here.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| RP-E01 | `m1,m2,m3>0`; `m=m1+m2`; `mu=m1m2/m`; `mu3=m m3/(m+m3)` | `m>0`, `mu>0`, `mu3>0` | sums, products and quotients of positive rationals with nonzero denominators |
| RP-E02 | `G>0`, `m3>0`, `mu>0`, `a>0`, `mu3>0`; `C=G m3 mu a^2/(4 mu3)` | `C>0` | product and quotient of positive factors |
| RP-E03 | `m1=m2=m/2`; `m=m1+m2`; `mu=m1m2/m` | `mu=m/4` | substitute `m1=m2=m/2`, collect |
| RP-E04 | `C!=0`; `b6=-C(1-3e3^2)` | `b6=C(3e3^2-1)` | distribute the minus sign |
| RP-E05 | `C!=0`; `b6=-C(1-3e3^2)` | `b6=0` iff `3e3^2=1` | a product is zero iff a factor is zero; `C!=0` |
| RP-E06 | `C>0`; `b6=-C(1-3e3^2)` | `b6<0` iff `3e3^2<1`; `b6>0` iff `3e3^2>1` | multiply the sign of `3e3^2-1` by the negative factor `-C` |
| RP-E07 | rational `e3` | `1-3e3^2=-3(e3^2-1/3)` | expand the right side |
| RP-E08 | `mu3>0`; `C=G m3 mu a^2/(4 mu3)`; `bp=-G m3 mu a^2(1-3e3^2)/4`; `b6=-C(1-3e3^2)` | `bp=mu3 b6` | substitute `C`; `mu3(1/mu3)=1` |
| RP-E09 | `G>0`, `m>0`, `m3>0`, `a>0`, `mu3>0`; `m1=m2=m/2`; `mu=m/4`; `C=G m3 mu a^2/(4 mu3)` | equal-mass `C=G m3 m a^2/(16 mu3)>0` | substitute `mu=m/4` and multiply positives |
| RP-E10 | rational `e1,e2,e3`; `e1^2+e2^2+e3^2=1`; phase moments `<c^2>=<s^2>=1/2`, `<cs>=0`; average is linear | `< (e1 c+e2 s)^2 > = (1-e3^2)/2` | expand the square, substitute the three moments, replace `e1^2+e2^2=1-e3^2` |
| RP-E11 | `< (n.e)^2 > = (1-e3^2)/2` | `< 3(n.e)^2-1 > = (1-3e3^2)/2` | `3(1-e3^2)/2-1=(1-3e3^2)/2` by rational arithmetic |
| RP-E12 | integers `a,b>=0` with `a+b=3`; rationals `c,s`; `f(c,s)=c^a s^b` | `f(c,s)+f(-c,-s)=0` | `f(-c,-s)=(-1)^(a+b)f(c,s)=-f(c,s)` |
| RP-E13 | rational coefficients `k_ab`; `P(c,s)=sum_{a+b=3} k_ab c^a s^b` | `P(-c,-s)=-P(c,s)` | apply RP-E12 termwise and collect the coefficients |
| RP-E14 | `c2=s2=1/2`, `c4=s4=3/8`, `c2s2=1/8` | `c4+2 c2s2+s4=(c2+s2)^2=1` | substitute and reduce the rationals |
| RP-E15 | `c2=1/2`, `c4=3/8`, `c2s2=1/8` | `c4=(3/2)c2^2`, `c2s2=c2^2/2`, and both are nonzero | substitute and reduce `3/8`, `1/8` |
| RP-E16 | rational `e1,e2,c,s`; `c^2+s^2=1` | `3(e1c+e2s)^2-(3/2)(e1^2+e2^2)=(3/2)[(e1^2-e2^2)(2c^2-1)+4e1e2 cs]` | expand both sides and use `s^2=1-c^2`; the difference is `3e2^2(c^2+s^2-1)` |
| RP-E17 | rational `e1,e2` | `(e1^2-e2^2)^2+4e1^2e2^2=(e1^2+e2^2)^2` | expand: both sides equal `e1^4+2e1^2e2^2+e2^4` |
| RP-E18 | rational unit `e`; RP-E16 and RP-E17 | the frequency-two form has amplitude `(3/2)sqrt((e1^2-e2^2)^2+4e1^2e2^2)=(3/2)(e1^2+e2^2)=(3/2)(1-e3^2)` | RP-E17; `e1^2+e2^2>=0` so the square root of its square is itself; `e1^2+e2^2=1-e3^2` |
| RP-E19 | `e3^2<1` | `(3/2)(1-e3^2)>0` | positive fraction times a positive difference |
| RP-E20 | `c^2+s^2=1` | `(2c^2-1)+(2s^2-1)=0` | `2(c^2+s^2)-2=0` |
| RP-E21 | rational `c,s` | `2cs+(-2cs)=0` | additive inverse |
| RP-E22 | `c^2+s^2=1` | `(2c^2-1)^2+(2cs)^2=1` | expand; `4c^4-4c^2+1+4c^2s^2=4c^4-4c^2+1+4c^2(1-c^2)=1` |
| RP-E23 | `R>0`; `e=Y/R`; `z=V sqrt(R)`; `h=Y x V` | `e x z=h/sqrt(R)` and `abs(e x z)^2=abs(h)^2/R` | bilinearity and scalar scaling of the cross product; `(sqrt R)^2=R` |
| RP-E24 | `e` unit; vector `z`; `w=e.z`; `h2=abs(e x z)^2` | `z^2=w^2+h2` and `h2=z^2-w^2` | Lagrange identity `abs(e x z)^2=abs(e)^2 abs(z)^2-(e.z)^2` with `abs(e)^2=1` |
| RP-E25 | `R>0`; `C>0`; `g=abs(e x z)^2`; `h2=g R` | `g<=C/R` iff `h2<=C` | multiply the inequality by `R>0` |
| RP-E26 | `R!=0`; `V2=z2/R`; `Rd2=V2-h2/R^2`; `B=Rd2/2-K/R+h2/(2R^2)` | `B=(z2/2-K)/R` | substitute `V2` and `Rd2`; the two `h2/(2R^2)` terms cancel |
| RP-E27 | `B=R'^2/2-K/R+h2/(2R^2)` | `R'^2=2B+2K/R-h2/R^2` | multiply by `2` and rearrange |
| RP-E28 | `w>=0`, `K>0`; `sqrt(K)<=w<=sqrt(3K)` | `K<=w^2<=3K` | squaring is strictly increasing on `[0,inf)` |
| RP-E29 | `g=abs(e x z)^2`; `g<=K/8`; `h2=g R`; `R>0`; `K>0` | `h2<=K R/8` | multiply `g<=K/8` by `R>0` |
| RP-E30 | `Bs>0`, `K>0`, `h2>=0`, `R>0`, `R>=h2/(2K)`; `R'^2=2Bs+2K/R-h2/R^2` | `R'^2>=2Bs>0` | `2K/R-h2/R^2>=0` iff `2K R>=h2`; add `2Bs>0` |
| RP-E31 | `K>0`, `h2>=0`, `R>0`, `R>h2/(2K)`; `R'^2=2K/R-h2/R^2` | `R'^2>0` | the same inequality with a strict comparison |
| RP-E32 | `b>0`; `r-<=r+`; `q(r)=-2b(r-r-)(r-r+)`; `r>r+` | `q(r)<0` | both factors positive, product positive, multiplied by `-2b<0` |
| RP-E33 | `b>0`, `K`, `h2`, `K^2-2b h2>=0`; `R+=(K+sqrt(K^2-2b h2))/(2b)` | `2b R+^2-2K R++h2=0` | substitute; `(sqrt(D))^2=D` for `D>=0`; expand and cancel |
| RP-E34 | `R_s>0`; `D=z2/2-K`; `Phi=D R_s^2+b6`; `B_inf=(z2/2-K)/R_s+b6/R_s^3` | `B_inf=Phi/R_s^3` | put the two terms over the common denominator `R_s^3` |
| RP-E35 | `z2=2K`; `Phi=(z2-2K)R_s^2/2+b6` | `Phi=b6` | substitute `z2=2K`; the first term vanishes |
| RP-E36 | `b6=0`; `z2=2K`; RP-E35 | `Phi=0` | RP-E35 then substitute `b6=0` |
| RP-E37 | `b6!=0`, `R_s>0`; `Phi=(z2-2K)R_s^2/2+b6` | `Phi=0` iff `z2-2K=-2b6/R_s^2` | move `b6`, divide by `R_s^2/2>0` |
| RP-E38 | `b6=0`, `R_s>0`; `Phi=(z2-2K)R_s^2/2` | `Phi=0` iff `z2=2K` | a product is zero iff a factor is zero; `R_s^2/2>0` |
| RP-E39 | `Phi!=0`, `c>=0`, `R>0`; `abs(rem)<=c R^(-9/2)`; `abs(Phi) R^(3/2)>c` | `sign(Phi/R^3+rem)=sign(Phi)` | `abs(rem)<abs(Phi)/R^3`; a nonzero number plus a strictly smaller perturbation keeps its sign |
| RP-E40 | `Psi!=0`, `c>=0`, `R>0`; `abs(rem)<=c R^(-5)`; `abs(Psi) R^(1/2)>c` | `sign(Psi/R^(9/2)+rem)=sign(Psi)` | `abs(rem)<abs(Psi)/R^(9/2)`; same sign argument |
| RP-E41 | `Mag>0`; real `theta`; `Psi=Mag sin(theta)` | `Psi=0` iff `sin(theta)=0` | a product is zero iff a factor is zero; `Mag!=0` |
| RP-E42 | `C>0`, `K>0`, `n>0`, `e3^2<1`; `sqrt(2K)>0`; `Mag=9C(1-e3^2)sqrt(2K)/(2n)` | `Mag>0` | product and quotient of positive factors |
| RP-E43 | rational unit `e`; `eta>0`; `e1^2+e2^2>=eta^2` | `e3^2<=1-eta^2<1` | `e3^2=1-(e1^2+e2^2)<=1-eta^2<1` |
| RP-E44 | rationals | `-9/2<-3` | compare rationals (`-4.5<-3`) |
| RP-E45 | rationals | `-5<-9/2` | compare rationals (`-5<-4.5`) |
| RP-E46 | rationals | `-11/2<-5` | compare rationals (`-5.5<-5`) |
| RP-E47 | rationals | `-4+(-5/2)-1/2=-7` and `-7<-11/2` | rational arithmetic, then compare (`-7<-5.5`) |
| RP-E48 | rationals | `-4!=-3` and `-4!=-9/2` | compare rationals |
| RP-E49 | rationals | `(-9/2)(-2/9)=1` and `2/9>0` | multiply and compare |
| RP-E50 | `-11/2<-5` and `-5<-9/2` | `-11/2<-9/2` | transitivity of order |
| RP-E51 | `E<0`, `G>0`, `m1,m2>0`; `m=m1+m2`; `mu=m1m2/m`; `lcirc2=G^2 m1^3 m2^3/(2m(-E))`; `ecc2=1+2E L^2/(mu(Gm1m2)^2)` | `ecc2=1-L^2/lcirc2` | substitute `mu` and `lcirc2`; `2E L^2/(mu(Gm1m2)^2)=-L^2/lcirc2` |
| RP-E52 | `E<0`; `lcirc2=G^2 m1^3 m2^3/(2m(-E))>0`; `ecc2=1-L^2/lcirc2` | `ecc2=0` iff `L^2=lcirc2` | subtract `1`; multiply by `lcirc2>0` |
| RP-E53 | `p=6` | `p+3<p+4` | compare rationals |

## Coverage of every case of child r2-g6-r-statement-p

| case | exact case | eligible rows | disposition |
| --- | --- | --- | --- |
| C0 | Setting: `m, mu, mu3, K` and `C` defined from positive masses | RP-E01, RP-E02 | eligible |
| C1 | Equal inner masses (P-eq): `mu=m/4`, `C` sign unchanged | RP-E03, RP-E09, RP-E04-RP-E07 | eligible arithmetic; equal-mass dynamics is not |
| C2 | Velocity box `sqrt(K)<=w<=sqrt(3K)` | RP-E28 | eligible squaring |
| C3 | Tilt bound `abs(e x z)^2<=K/8` | RP-E29 | eligible substitution |
| C4 | In space: `abs(Proj e)>=eta`, `e3!=0` | RP-E43 | `e3^2<1` only; the geometric hypotheses themselves are not decided |
| C5 | Radial leading order `abs(e x z)^2=O(1/R)` iff `h` bounded | RP-E23, RP-E25 | eligible equivalence |
| C6 | No lower bound on `H` | none | assertion only; enters no eligible row (D24) |
| C7 | Averaged quadrupole and `b6`, magic angle `e3^2=1/3` | RP-E10, RP-E11, RP-E04-RP-E08 | eligible algebra; the averages themselves dropped (D9, D10) |
| C8 | Octupole parity, empty `R^-4` row | RP-E12, RP-E13, RP-E48 | pointwise parity eligible; "average is zero" dropped (D10) |
| C9 | Averaged hexadecapole nonzero at `R^-5` | RP-E14, RP-E15 | moment arithmetic only; nonzero average dropped (D16) |
| C10 | Oscillating quadrupole: one frequency-two form, amplitude, zero mean | RP-E16-RP-E22 | polynomial identities eligible; the zero mean dropped (D10-D11) |
| C11 | Corrected order table `-3, -9/2, -5, -11/2, -7`, no `-4` row | RP-E44-RP-E50 | eligible rational order |
| C12 | Launch outer energy `B`, Riccati `dB/dR=W`, speed identity | RP-E26, RP-E27 | `B` and speed algebra eligible; `dB/dR=W` dropped (D13) |
| C13 | Dichotomy: `B_inf>0` escapes, `B_inf=0` parabolic, `B_inf<0` turns | RP-E30, RP-E31, RP-E32, RP-E33 | algebraic inequalities only; `B_inf` existence and the dynamical reading dropped (D14, D15) |
| C14 | Boundary functional `Phi` and order-six separation off the tie set | RP-E34, RP-E37, RP-E39 | eligible conditional algebra; the remainder bound dropped (D8) |
| C15 | Tie set at order six, magic angle, exactly parabolic launches | RP-E35, RP-E36, RP-E38 | eligible substitution |
| C16 | Order nine on the tie set, coefficient `Psi` | RP-E40, RP-E41, RP-E42 | product/positivity algebra; derivation of `Psi` dropped (D12) |
| C17 | Cascade past order nine; bounded deciding order; "one fixed clock order" | none | DROPPED in full (D1) |
| C18 | Equal masses (P-eq) as a statement about formal arcs | RP-E03, RP-E09 only | the dynamics and the inner-degeneracy reading dropped (D17) |
| C19 | Transfer to records (Theorem T) | RP-E53 | exponent arithmetic only; the transfer dropped (D2) |
| C20 | Averaging lemma K1 remainder `O(R^(-9/2))` | RP-E49, RP-E50 | exponent/coefficient arithmetic only; integration by parts dropped (D8) |
| C21 | Kepler eccentricity `e^2=1-L^2/L_circ^2` | RP-E51, RP-E52 | eligible algebra |

No case of the child is omitted: every part of the reduction is either an eligible row or a
dropped piece named below.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | Statement P as "one fixed clock order separates escape from a turn for all launches; no first parabolic departure" and the cascade `D, b6, Psi, ...` past order nine | the open residual itself, named sorry `subleading_tie_set_after_order_nine`. Needs the notes' no-algebraic-arc descent carried to the radial small-`H` strip, and that the deciding order is bounded over the compact family; cited internal sources and open analysis. Ineligible |
| D2 | Transfer to records (Theorem T), named sorry `transfer_of_the_first_leg_to_records` | requires note 132 section 3, the spin-slack leaf and the note-179 rational-to-algebraic descent; cited sources and unproved read-only joins. Only the exponent arithmetic RP-E53 survives |
| D3 | Model join J1: `Y''=-K Y/R^3+W`, `R''=-K/R^2+h^2/R^3+W` | unproved read-only join; the standing model of the tree, not a claim of the child |
| D4 | Multipole expansion J2: degree-`l` tide has force `R^(-(l+2))` | unproved read-only join; the program re-derives phase averages, not the force |
| D5 | Tail limits J3: `a->a_inf`, `e3->e3_inf` at rate `R^(-3/2)` | unproved read-only join plus external asymptotics |
| D6 | Phase rate J4: `dphi/dR=n R^(1/2)/sqrt(2K)`, harmonic phase rate `2n R^(1/2)/sqrt(2K)` | unproved read-only join; the inner phase advance is not derived. The arithmetic consequence is kept in RP-E49 |
| D7 | Averaged-energy conservation J5: `Ebar=V^2/2-K/R+Ubar` constant and `B_inf=Ebar` | unproved read-only join plus external analysis |
| D8 | The averaging lemma K1: `abs(int_{R_s}^inf A cos(phi) dR)<=[a/c+(2/9)(a'/c+a C_phi/c^2)]R_s^(-9/2)`, its integration by parts, limits at infinity and `C^1` bounds | external real analysis (integration by parts, improper integral, limits); only the exponent and coefficient arithmetic RP-E49, RP-E50 is eligible |
| D9 | Quadrupole phase average over the uniform circle, and the moment values `<c^2>=<s^2>=1/2`, `<cs>=0`, `<c^4>=<s^4>=3/8`, `<c^2s^2>=1/8` | external integration over the inner phase; taken only as explicit hypotheses of RP-E10, RP-E14, RP-E15, never derived |
| D10 | "The octupole phase average is zero" from pointwise parity, and "the oscillating quadrupole mean is zero" from the two-point cancellation | needs the invariance of the uniform phase measure under `phi->phi+pi` and the averaging integral; an unproved model/integration join. Only the pointwise polynomial parity RP-E12-RP-E13 and the pairwise identities RP-E20-RP-E22 are eligible |
| D11 | The derivation of the oscillating quadrupole force `W_osc=-9C(1-e3^2)R^-4 cos(2phi-2psi)` | combines the multipole normalization J2 with the harmonic form; read-only join. Only the polynomial identity RP-E16 and the amplitude algebra RP-E17-RP-E19 are eligible |
| D12 | The derivation of `Psi=9C(1-e3^2)sqrt(2K)/(2n) sin(2phi_s-2psi)` as accumulated work, via the phase rate J4 and an integral of the harmonic | wave-integral composition and external analysis; only positivity RP-E42 and the product-zero RP-E41 are eligible |
| D13 | The Riccati identity `dB/dR=W` for a solution of the ODE, and the chain rule step | uses model join J1 and differentiation of a solution; external analysis plus read-only join. The algebraic speed identity RP-E27 is eligible |
| D14 | Existence of `B_inf=lim B`, the limits `R'^2->2B_inf`, and "parabolic escape when `B_inf=0`" | external real analysis (limits and asymptotics); only the algebraic inequalities RP-E30-RP-E33 are eligible |
| D15 | "A turn occurs at the larger Kepler root" as a statement about the orbit | dynamical reading of a root, requiring the ODE and the limit analysis; only the quadratic sign algebra RP-E32 and root substitution RP-E33 are eligible |
| D16 | "The averaged hexadecapole is nonzero at `R^-5`" as a fact | needs the degree-four multipole coefficient (J2) and the phase integral (D9); only the moment arithmetic RP-E14-RP-E15 is eligible |
| D17 | The equal-mass inner degeneracy `M_l=alpha(-gamma)^l+gamma alpha^l=0` for odd `l`, and its bearing on inner eccentricity | a different functional (`r2` section 4), cited source and external descent; not this leaf's outer functional |
| D18 | Uniformity over the compact family, the ineffective constants, polynomial input height, and the spin-slack hypothesis | external analysis, ineffective thresholds and unproved reads from other leaves; no finite step decides them |
| D19 | Every sample loop in the program (`SPHERE_SAMPLES`, `KE_SAMPLES`, the rational-point loops, the `@main` prints) | numerical/sample evidence only. The general symbolic restatements are the eligible rows; a finite sample is not a proof of a universal |
| D20 | Cited sources: notes 122, 125-132, 178, 179, 181, 182; the r2, r5, r6 leaves; the spin-slack and note-179 descent leaves; Kozai, Lidov, Naoz, Chaykin, McGehee, GMPS | cited mathematical or internal sources, not read here or not derived; nothing eligible rests on them |
| D21 | The predecessor draft's `K1`-`K4` names, its `R^-4` octupole row and its `b6` constant | the draft is not in the repository and cannot be re-checked; provenance only, no mathematical content of this ledger rests on it |
| D22 | `A06` (FTC part 2) and `A15` (symbolic trigonometry), and any trigonometric atom | explicitly ineligible by the round rule; the eligible rows use polynomial algebra in `(c,s)` only |
| D23 | Wave-integral composition, and any route through an integral atom | explicitly ineligible by the round rule; no eligible row uses an integral |
| D24 | "No lower bound on the inner angular momentum `H`" | a hypothesis describing the uncovered strip; it asserts nothing mechanical and derives no eligible row |
| D25 | A06/A15-free but analytic statements: "permanent fast escape", "re-entry", "first parabolic departure", "one clock order" as orbit properties | the dynamical conclusion itself; reading it requires the excluded analysis and joins, so it cannot be an elementary row |

## Boundary

This ledger is a mechanical decomposition, not a proof of P, P-eq or R. It shows exactly which
finite algebra, order, substitution and quotient/remainder steps the reduction contains, and it
names every piece that needs the model joins J1-J5, the averaging analysis, the no-algebraic-arc
descent, the transfer, a cited source, `A06`, `A15`, wave-integral composition or numerical
evidence. It proves no statement about an orbit, decides no launch, and closes no node. The two
named sorries of the child remain open; the parent R remains OPEN; `strict_closed` is false.
