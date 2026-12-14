# m1-extract-s1-degenerate-torque-and-high-eccentricity: mechanical micro-ledger for child s1-degenerate-torque-and-high-eccentricity under parent S1

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`s1-degenerate-torque-and-high-eccentricity` of parent `S1` (`LEAF_B.md` row `S1`). It is
read-only: no existing leaf, program or ledger is edited, and no proof program is written. It
extracts only elementary obligations that current chemlean could check as exact algebra, order,
substitution, or quotient/remainder steps. Nothing here closes `S1`, and no row is a declared
strict closure.

## The exact remaining claim of the child

`LEAF_B.md`, row `S1` (read): **"An admitted exterior launch: Keep all gaps >= d up to re-entry,
or for the entire final leg. A spin value at one endpoint does not suffice."** The child
[`s1-degenerate-torque-and-high-eccentricity`](s1-degenerate-torque-and-high-eccentricity.md)
is the grazing-band sub-leaf. Its own status line says the statement as given is ill-posed and
proposes the corrected smaller statement (its part 5, "S1-band"):

> A rational launch in note 87's admitted set gets one of three verdicts `clear` / `hit` /
> `undecided`; `clear` and `hit` are decided by `|min B_k| > C_k S^(-(k+1)/2)`; the undecided set
> is a band of width `O(S^(-(k+1)/2))` in the floor `d`, never empty. The band goes to node M as
> a margin requirement. The smaller remaining statements are (a) a next-order expansion with
> remainder `S^-3`, (b) the odd-in-`lambda` part of the minimum, (c) a decision or obstruction for
> `min_t J = 0`, (d) extension of note 87's range to `e0 < 1/10` and `e0 > 9/10`.

The child itself proves only exact scalar facts: three exact polynomial integrals in the window
variable, their powers of `S`, the octupole radial factor's positivity, the parity of the offset
weights `kappa_l` under a mass swap, an exact polar vector example, and the formula for
`dJ0/dd`. Those are what the eligible ledger extracts. Everything that makes the corrected
statement a statement about the flow — continuity, the next-order coefficient, the angular
Kepler mean, exact equality, the extended ranges — is DROPPED with a reason.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose one step is finite algebra, order,
substitution, or quotient/remainder, with no cited source, no read-only join, no external
analysis, no numerical (float) evidence, and no use of `A06`, `A15` or wave-integral composition.
A desired conclusion is never written as a hypothesis. Where a physical or geometric reading is
needed to attach a scalar fact to the flow or torque, that reading is DROPPED and only the pure
scalar statement it would justify is kept.

## Notation

`a`, `S`, `v0`, `x`, `kappa`, `d`, `p`, `alpha`, `beta`, `nu`, `lambda` are real scalars;
`S>0`, `v0>0`, `x>0`. The window polynomial is `pz(a)(z) = 1 - a z + (a/2) z^2` on `z in
[0,2]`; by the child's own definition `pz(a)(z) = S P(v0 z)` with `a = v0^2 S`, and the
octupole radial factor is `g(a) = 2 - (4/3)a + (4/15)a^2`. Vectors are in `R^3`; `x` is the
cross product, `.` the dot product. `J0 = kappa (p-d)(2 - (p+d)/a)` is the child's declared
scalar, with `p,a,kappa` fixed and only `d` varying. `kappa_l(alpha) = beta^(l-1) -
(-alpha)^(l-1)` with `beta = 1 - alpha` (child's `kappa`, from the m1o leaf).

## Eligible ledger (DT-01 to DT-23, dependency order)

Every row is one step. The integrals are exact polynomial integrals that the child's program
already checks; the parity and polar rows are exact algebra on rationals and components.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| DT-01 | `a` real; `pz(z)=1-a z+(a/2)z^2` | `int_0^2 pz(z) dz = 2-(2/3)a` | termwise integration `int_0^2 z^k dz = 2^(k+1)/(k+1)` for `k=0,1,2`; collect `a` |
| DT-02 | `a` real; `pz` as DT-01 | `int_0^2 pz(z)^2 dz = 2-(4/3)a+(4/15)a^2` | expand `pz^2 = 1-2az+(a^2+a)z^2-a^2 z^3+(a^2/4)z^4`, integrate termwise, collect `a,a^2` |
| DT-03 | `a` real; `pz` as DT-01 | `int_0^2 pz(z) z^2 dz = 8/3-(4/5)a` | expand `pz z^2 = z^2-a z^3+(a/2)z^4`, integrate termwise |
| DT-04 | `a` real; `g(a)=2-(4/3)a+(4/15)a^2` | `g(a)>0` for every real `a` | discriminant `(4/3)^2-4(4/15)2 = -16/45 < 0`; leading coeff `4/15>0` and `g(0)=2>0`; no real root, positive sign everywhere |
| DT-05 | `a` real | `2-(2/3)a = 0` iff `a=3` | solve the linear equation: `a = 2 * 3/2 = 3` |
| DT-06 | `a` real, `a<3` | `2-(2/3)a > 0` | `2-(2/3)a>0` iff `a<3`; given `a<3` |
| DT-07 | `a` real, `a<10/3` | `8/3-(4/5)a > 0` | `8/3-(4/5)a>0` iff `a<(8/3)(5/4)=10/3`; given |
| DT-08 | `a=v0^2 S`, `v0=x S^(-1/2)` | `a = x^2` | substitute `v0^2=x^2 S^(-1)`; multiply by `S` |
| DT-09 | DT-01, DT-08; `v0=x S^(-1/2)`, `S>0` | `(v0/S) int_0^2 pz dz = x S^(-3/2)(2-(2/3)a)` | substitute DT-01; `v0/S = x S^(-1/2)/S = x S^(-3/2)`; exponent addition |
| DT-10 | DT-03, DT-08; `v0=x S^(-1/2)`, `S>0` | `(v0^3/S) int_0^2 pz z^2 dz = x^3 S^(-5/2)(8/3-(4/5)a)` | substitute DT-03; `v0^3/S = x^3 S^(-3/2)/S = x^3 S^(-5/2)` |
| DT-11 | DT-02, DT-08; `v0=x S^(-1/2)`, `S>0` | `(v0/S^2) int_0^2 pz^2 dz = x S^(-5/2) g(a)` | substitute DT-02; `v0/S^2 = x S^(-1/2)/S^2 = x S^(-5/2)` |
| DT-12 | `J0 = kappa(p-d)(2-(p+d)/a)`, `a != 0` | `J0 = kappa(2p-2d-(p^2-d^2)/a)` | expand the product `(p-d)(p+d)=p^2-d^2`, then `(p-d)(...)`; collect in `d` |
| DT-13 | `J0 = kappa(2p-2d-(p^2-d^2)/a)`, `a != 0` | `dJ0/dd = -2 kappa (1-d/a)` | differentiate the quadratic in `d` termwise: `-2kappa + 2kappa d/a` |
| DT-14 | `kappa>0`, `0<d<a`; `dJ0/dd = -2kappa(1-d/a)` (DT-13) | `dJ0/dd < 0` | `d<a` gives `1-d/a>0`; `kappa>0`; positive product, negated is negative |
| DT-15 | `alpha+beta=1`, `lambda=alpha-beta`, `kappa_3=beta^2-(-alpha)^2` | `kappa_3 = -lambda` | `beta^2-alpha^2=(beta-alpha)(beta+alpha)=beta-alpha=-lambda` |
| DT-16 | `kappa_l(al)=beta^(l-1)-(-al)^(l-1)`, `beta=1-al`; `l` even | `kappa_l(1-alpha) = kappa_l(alpha)` | `l-1` odd so `(-beta)^(l-1)=-beta^(l-1)`; `kappa_l(1-al)=al^(l-1)+beta^(l-1)=kappa_l(al)` |
| DT-17 | `kappa_l(al)` as DT-16; `l` odd | `kappa_l(1-alpha) = -kappa_l(alpha)` | `l-1` even so `(-beta)^(l-1)=beta^(l-1)` and `(-al)^(l-1)=al^(l-1)`; `al^(l-1)-beta^(l-1)=-(beta^(l-1)-al^(l-1))` |
| DT-18 | `alpha=beta=1/2`, `kappa_l` as DT-16 | `l` odd: `kappa_l=0`; `l` even: `kappa_l=2^(2-l)` | `(1/2)^(l-1)-(-1/2)^(l-1)`: equal terms when `l-1` even, else `2(1/2)^(l-1)=2^(2-l)` |
| DT-19 | `alpha+beta=1`, `nu=alpha beta`, `kappa_l` as DT-16 | `kappa_2=1`, `kappa_4=1-3 nu` | `kappa_2=beta+alpha=1`; `kappa_4=beta^3+alpha^3=(alpha+beta)^3-3alpha beta(alpha+beta)=1-3nu` |
| DT-20 | `n0=(0,0,1)`, `i=(1,0,0)`, `s=n0`, `j=s x i` | `j=(0,1,0)` | component cross product: `(0*0-1*0, 1*1-0*0, 0*0-0*1)` |
| DT-21 | `h0=(1,1,0)`, `n0=(0,0,1)`, `d=h0 x n0` | `d=(1,-1,0)` | component cross product: `(1*1-0*0, 0*0-1*1, 1*0-1*0)` |
| DT-22 | DT-20, DT-21; `X=n0.i`, `Y1=n0.j`, `F=X Y1`, `F1=(d.i)Y1+X(d.j)` | `X=0`, `Y1=0`, `F=0`, `F1=0` | dot products `n0.i=n0.j=0`; substitute into `F,F1` |
| DT-23 | DT-21; `h0=(1,1,0)`, `n0=(0,0,1)`, `d=(1,-1,0)` | `(d.i)(d.j)=-1`, `h0.n0=0` | dot products `d.i=1`, `d.j=-1`, `h0.n0=0`; multiply |

Rows DT-09 to DT-11 use DT-01 to DT-03 and DT-08 as antecedents, never a hidden conclusion. Rows
DT-14 uses the derivative formula DT-13 as a proved antecedent. No row carries a torque, flow,
continuity, or averaging interpretation.

## Coverage of every case of the child's claim

| Case of the corrected claim | Covered by | Status of the case |
| --- | --- | --- |
| band `|J0| <= C S^(-5/2)`, the `J0` scalar and its monotone behaviour in `d` | DT-12, DT-13, DT-14 | exact algebra and order only; the band as a flow set is DD-01/DD-06 |
| finite order never closes the band (regress) | DT-14 (derivative sign) | the continuity of `min B_k` and the crossing argument are DD-05/DD-06 |
| octupole at order `S^(-5/2)`, radial factor `g(a)` | DT-02, DT-04, DT-08, DT-11 | exact integral and order; the torque reading `J2` is DD-03 |
| octupole radial factor never changes sign | DT-04 | exact algebra/order |
| `w^2` bending of `N` at order `S^(-5/2)` | DT-03, DT-08, DT-10 | exact integral and power arithmetic |
| first quadrupole `F` at order `S^(-3/2)` and its root at `a=3` | DT-01, DT-05, DT-06, DT-09 | exact integral and order; `a<3` is the return-range antecedent |
| second-order quadrupole positivity on `a<10/3` | DT-03, DT-07 | exact order |
| equal masses: every odd `kappa_l` vanishes, even weights stay | DT-18, DT-19 | exact algebra at `alpha=1/2` |
| `kappa_3=-lambda`, `kappa_2=1`, `kappa_4=1-3nu` | DT-15, DT-19 | exact algebra |
| swap parity: odd `l` flips, even `l` stays | DT-16, DT-17 | exact algebra |
| polar example: `X=Y1=F=F1=0`, `(d.i)(d.j)=-1`, `h0.n0=0` | DT-20, DT-21, DT-22, DT-23 | exact component arithmetic |
| octupole angular Kepler mean / odd part (b) | none | DD-08, DD-09 |
| hexadecapole at `S^(-7/2)` | none | DD-13 |
| circular and high-eccentricity ranges (d) | none | DD-11 |
| exact equality `min_t J=0` (c) | none | DD-10 |
| next-order coefficient `B5` (a) | none | DD-07 |
| three-valued verdict / node-M margin | none | DD-15, DD-20 |

No case of the corrected claim is omitted: each either has eligible rows above or its
non-mechanical part appears in DROPPED with a reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| DD-01 | note 87's quartic `B`, its verdict `(2)`, and the estimates `|1/R-P|<=216/S^2`, `|N-N0-wD|<=1000/S`, `|J-B|<=10^6 S^(-5/2)` | cited mathematical source (`notes/87-b-grazing.md`), read not derived. Only the exact scalar `J0` algebra is kept (DT-12..DT-14) |
| DD-02 | join `J1`: the tide on the relative vector comes from the outer field at the two offsets, weights `kappa_l` | unproved read-only join (leaf header). Only the algebraic `kappa_l` parity is kept (DT-15..DT-19) |
| DD-03 | join `J2`: octupole torque is a relative factor `lambda r/R` times the quadrupole one, integrating against `dt/R^4` | unproved read-only join (leaf header, from m1o). Kept as pure scalar: the integral of `pz^2` (DT-02) and its power (DT-11) |
| DD-04 | join `J3`: `dt/R^k = dw/(R^(k-2) Lambda)` with `Lambda=1+O(1/S)`, `1/R=P(w)` | unproved read-only join (leaf header). Kept only as the exact scalar substitution `w=v0 z`, `a=v0^2 S` (DT-08..DT-11) |
| DD-05 | join `J4`: continuity of the flow in the launch data, and `min_t J` continuous in `d` | unproved read-only join, external analysis; not shown |
| DD-06 | sorry 1: continuity of `min B_k` in `d` and strict monotonicity forcing a zero crossing for every `k` | needs continuity of a minimum over `w` and a global monotonicity/MVT argument, not a finite step. Only the derivative identity and pointwise sign are kept (DT-13, DT-14) |
| DD-07 | sorry 2 / item (a): `J(w)=B(w)+S^(-5/2)B5(w)+R5(w)` with `|R5|<=C S^-3`, `B5` explicit | note 87 redone one order further; a cited note and a long unshown derivation. Not elementary |
| DD-08 | item (b): `J(lambda)-J(-lambda)=2 lambda S^(-5/2)<octupole>+O(S^-3)` | rests on DD-07 and on a Kepler mean; the sign pattern of the angular mean is "not computed here" (leaf part 3, part 5b) |
| DD-09 | the Kepler mean of the degree-3 tide `<(5u^2-r^2) q x N>/2` and its vanishing for special orientations | not computed in the leaf; requires Kepler averaging (external). No scalar value to extract |
| DD-10 | sorry 3 / item (c): a decision procedure or obstruction for `min_t J=0` on exact rational data | a statement about the true flow's tangency; "not shown, and not shown false" (leaf part 4). External analysis |
| DD-11 | item (d): extension to `e0<1/10` (near circular) and `e0>9/10` (high eccentricity) | outside note 87's assumed range; the leaf explicitly did not extend it (`|s|>.2` fails as `e->1`). External |
| DD-12 | polar case beyond the exact example: other averaging remainders, spin tilt, subtree H | notes 183/184 not read; leaf makes no claim. External |
| DD-13 | hexadecapole at order `x S^(-7/2)` | not tabulated; rests on `J3` (DD-04) and is not derived. External |
| DD-14 | note 87 section 6: `B` has multiquadratic coefficients, so `min B=0` is exactly decidable | cited source arithmetic; not reproduced. Only the pure scalar `J0` formula stays (DT-12) |
| DD-15 | the node-M margin requirement: launches carry `|s0|^2 - g0(d) >= m` and `S` chosen so the band `S^(-(k+1)/2)` is below `m` | a structural assignment to node M (s1-compact leaf), not a scalar implication of this child |
| DD-16 | the "swap lemma decides only the odd part of the minimum" reading, and `B` being blind to the swap | external reading of the torque and of note 87's mass dependence. Only `kappa` parity is kept (DT-15..DT-19) |
| DD-17 | cited sources `notes/87-b-grazing.md`, `leaves/m1o-equal-mass-octupole-vanishing.md`, `leaves/s1-compact-launch-set-interval-validation.md`, `notes/103/89/105/183/184`, Murray-Dermott/Bernstein/Legendre | cited or not-read sources; nothing rests on them here |
| DD-18 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition | ineligible by the round rule. The child has no wave-integral or trigonometric atom; its integrals are polynomial (DT-01..DT-03) |
| DD-19 | any float run or sampled numeric value | numerical evidence decides nothing. All kept rows are exact rationals or exact polynomial identities |
| DD-20 | the three-valued verdict and "the S1 node closes in the generic case" as statements about the flow | external; rests on DD-01, DD-05, DD-06 and on the band-width reading. Not a scalar implication |

## Boundary

This ledger is a mechanical decomposition, not a proof of `S1` or of the child. It does not show
that any finite expansion decides a sign, that the octupole term decides a launch, or that a
margin reaches node M. Those attach the scalar rows to the flow through the read joins DD-01 to
DD-05 and the cited note 87. Every eligible row is a single exact implication checkable by
existing chemlean patterns; every piece needing a cited source, a read-only join, external
analysis, float evidence, or `A06`/`A15`/wave-integral composition is named in DROPPED.
`--sorries` on `general_theorem.chem.py` is untouched by this extract: the sole parent `sorry`
remains `what_is_left_is_open`.
