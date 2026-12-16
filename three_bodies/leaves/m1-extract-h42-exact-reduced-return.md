# m1-extract-h42-exact-reduced-return: mechanical micro-ledger

Date: 2026-12-14. Extract step of the mechanical micro-ledger round for child
`h42-exact-reduced-return` under parent `H4` (row `H42` of `LEAF_B.md`). This file is new and
read-only: no existing leaf, program or ledger is edited, and no proof program is written. It
extracts only elementary obligations that current totum could check as exact algebra, order,
substitution or quotient/remainder steps. Nothing here closes `H42`, `H4`, `H`, `M1` or `D`, and
no row is a self-declared strict closure.

## The exact remaining claim of this child

`h42-exact-reduced-return.md`, Theorem: under the joins J1, J4, J5, J6, on the chart `U`,

    Phi*theta - theta = dF,    F = W - |l| psi^,

where `theta = alpha` restricted to `U`, `Phi = R_{-psi^} o Phi~` is the first return map of the
quotient flow, `W` is the action `integral_0^tau alpha(X_H)(phi^r x) dr` along the orbit segment,
and `psi^` is the lifted re-rotation angle `integral_0^tau d theta_g(X_H)(phi^r x) dr`. The
consequence `integral over every loop gamma of (Phi*theta - theta) = 0` is not part of the
elementary core and is dropped below (it needs the integral over a closed loop, `A06`/Stokes).

The claim splits into four proved sub-claims plus one averaged-chart section:

- **Claim A** (`section 2`): `Phi~*alpha - alpha = dW`.
- **Claim C** (`section 3`): the re-rotation angle has the real lift `psi^ = theta_g(Phi~ x) mod 2 pi`.
- **Claim B** (`section 4`): `G*alpha = Phi~*alpha + |l| ds` for `G = R_s o Phi~`.
- **Theorem**: take `s = -psi^`, subtract `alpha`, use Claim A.
- **Section 5**: the same exactness for the averaged primitive `alpha'`, under J2 (and J7).

The eligible rows are the scalar, component and substitution core. Every analytic, sourced or
read-only piece is named in DROPPED.

## Read basis

- [`h42-exact-reduced-return.md`](h42-exact-reduced-return.md) and
  [`h42-exact-reduced-return.totum.py`](h42-exact-reduced-return.totum.py): read in full. The program
  checks 12 theorems; the `--sorries` run lists `cartan_step`, `lifted_angle_lands_on_the_slice`,
  `averaged_primitive_gives_the_same_periods`.
- [`m1-extract-h4.md`](m1-extract-h4.md): the parent ledger; its Group D (rows H4-34 to H4-41) is
  the same component algebra, restated and refined here at child granularity.
- [`r2-g2-p0-ledger-h41-h43.md`](r2-g2-p0-ledger-h41-h43.md): the directly linked dependency
  ledger; section 6 gives the J4 dimension count. No note and no outside paper was read here.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2 / any definite integral), `A15` (symbolic
trigonometry), wave-integral composition, a cited mathematical source, an unproved read-only join,
external analysis or numerical evidence. A join's *conclusion* may appear only as an antecedent of
a one-step implication; the join itself is listed in DROPPED. No conclusion is weakened and no
bound is widened. Mark **CHECKED**: the exact statement is in the child program. **EXPRESSIBLE**:
the same constructs can state it but no program for that row was written in this pass.

## Eligible obligations

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H42R-01 | reals `q1,q2,u1,u2,Y1,Y2,V1,V2,rho` | `u1(-q2)+u2 q1+rho(V1(-Y2)+V2 Y1) = (q1u2-q2u1)+rho(Y1V2-Y2V1)` | expand both sides; collect | CHECKED `rotation_generator_pairs_to_angular_momentum` |
| H42R-02 | `L` in `R^3`, `l=abs(L)>0`, `n=L/l`, `J=n.L` | `J=l` and `J>=0` | substitute `n`; `n.L=(L.L)/l=l^2/l=l` | EXPRESSIBLE |
| H42R-03 | `m1,m2,m3>0`, `mu1=m1m2/(m1+m2)`, `mu2=m3(m1+m2)/(m1+m2+m3)`, `nu=m1m2/(m1+m2)^2`, `gamma=m3/(m1+m2)`, `K=1+gamma` | `mu2/mu1 = gamma/(K nu)` | substitute; cancel `m1+m2`, `m1m2` | CHECKED `outer_weight_is_the_mass_ratio_of_the_jacobi_momenta` |
| H42R-04 | `c^2+s^2=1`, `Ru=(c u1-s u2, s u1+c u2)`, `Rw=(c w1-s w2, s w1+c w2)` | `(Ru).(Rw)=u1w1+u2w2` | expand; `c^2+s^2=1` | CHECKED `a_fixed_rotation_keeps_the_primitive` |
| H42R-05 | `c^2+s^2=1`, `dq=(-s q1-c q2, c q1-s q2)`, `u'=(c u1-s u2, s u1+c u2)` | `u'.dq = u2 q1-u1 q2` | expand and collect | CHECKED `rotating_a_point_keeps_the_primitive` |
| H42R-06 | reals `Hq,Hu,HY,HV,wq,wu,wY,wV`, `rho>0`, `Xq=Hu`, `Xu=-Hq`, `XY=HV/rho`, `XV=-HY/rho`, `omega(X,w)=(Xu wq-Xq wu)+rho(XV wY-XY wV)` | `omega(X,w)=-(Hq wq+Hu wu+HY wY+HV wV)` | substitute the components; collect | CHECKED `hamiltonian_field_is_null_on_the_energy_level` |
| H42R-07 | `a_s=beta` (endpoint rate) | `(A+a_x+beta tau_v)-A = a_x+a_s tau_v` | substitute `beta=a_s`; cancel `A` | CHECKED `variable_time_chain_rule_leaves_an_exact_term` |
| H42R-08 | `J=l`, `s_v=-lift_v` | `P+J s_v = P-l lift_v` | substitute `J=l`, `s_v=-lift_v` | CHECKED `rotation_back_subtracts_spin_times_the_lifted_angle` |
| H42R-09 | `s,h` in `R^3`, `L=s+rho h` | `abs(s x L)^2 = rho^2(abs(s)^2 abs(h)^2-(s.h)^2)` | expand in components; the `s x s` terms vanish | CHECKED `spin_leaves_the_axis_only_with_the_outer_orbit` |
| H42R-10 | `s,h` in `R^3`, `abs(s)>0`, `abs(h)>0`, `s` not parallel to `h` | `abs(s)^2 abs(h)^2-(s.h)^2 > 0` | Lagrange identity as `sum_{i<j}(s_i h_j-s_j h_i)^2`; not-parallel makes one square nonzero | EXPRESSIBLE |
| H42R-11 | `B=P-l L`, `P-A=D` (componentwise, one tangent vector) | `B-A=D-l L` | substitute `P=A+D`; cancel `A` | EXPRESSIBLE |

Rows H42R-01, 06 supply the component form `alpha(X_J)=J` and `omega(X_H,w)=-dH(w)`. Rows
H42R-02, 08 supply the level substitution `J=|l|` and the sign `s=-psi^`. Row H42R-11 is the final
pointwise composition `Phi*alpha - alpha = dW - |l| d psi^`, which is `dF` with `F = W-|l| psi^`
once `F` is defined. Rows H42R-09, 10 are the algebra behind the crude J6 reading `|c|<1`; the
join that gets `|c|<1` on the band is D-H42R-08, not a row.

## Coverage of every case of the claim

| Case of the child claim | Eligible rows | Dropped pieces |
|---|---|---|
| Setting: rotation generator pairs to `J`, mass ratio `rho`, `J=|l|` on `L=l` | H42R-01, H42R-02, H42R-03 | J1, J4, the free-action and quotient construction (D-H42R-04, D-H42R-06, D-H42R-14) |
| Claim A: `Phi~*alpha-alpha=dW` | H42R-06, H42R-07 | Cartan/flow differentiation, the `x`-chain rule and `a_s=beta` (D-H42R-01, D-H42R-03, D-H42R-21) |
| Claim C: the real lift `psi^` of the re-rotation angle | H42R-09, H42R-10 (the geometry only) | the covering-space lift (D-H42R-02); J6 on the band (D-H42R-08) |
| Claim B: `G*alpha=Phi~*alpha+|l| ds` | H42R-02, H42R-04, H42R-05, H42R-08 | the rotation chain rule and `J` conservation (D-H42R-17, D-H42R-16) |
| Theorem: `Phi*theta-theta=dF` pointwise | H42R-11 | restriction/pullback naturality (D-H42R-18); the loop consequence (D-H42R-13) |
| Section 5: averaged primitive `alpha'` | none | both ways dropped (D-H42R-10, D-H42R-11) |
| Section 6: why J6 cannot be dropped | none (H42R-06 already counted) | the crossing sketch (D-H42R-12) |

No case of the child's claim is omitted: each proved sub-claim has an eligible scalar core and a
DROPPED analytic part, the averaged-chart section is dropped in full, and the loop/period
consequence is dropped under `A06`.

## DROPPED (ineligible), with the exact reason

- **D-H42R-01. Cartan's formula.** `d/ds (phi^s)*alpha = (phi^s)*(i_X d alpha + d(alpha(X)))` for a
  smooth flow (`cartan_step` sorry). Ineligible: cited textbook fact (Lie derivative
  `L_X = d i_X + i_X d`), not finite algebra.
- **D-H42R-02. The continuous real lift.** A continuous path in `R/2piZ` from `0` has a unique
  continuous real lift from `0` (`lifted_angle_lands_on_the_slice` sorry). Ineligible: covering-space
  textbook fact and a read join.
- **D-H42R-03. Claim A chain rule and FTC.** The differentiation of `s=tau(x)` through
  `(x,s)->phi^s(x)`, and `a_s = alpha(X)(Phi~ x)` by the fundamental theorem. Ineligible: `A06`
  (the integral evaluation) and external analysis (chain rule, flow smoothness).
- **D-H42R-04. J1.** The physical flow is the Hamiltonian flow of `H` for `omega=d(u.dq+rho V.dY)`.
  Ineligible: read join from note 95. Only `rho=mu2/mu1` (H42R-03) is eligible.
- **D-H42R-05. J2.** The averaging change `Psi` is symplectic and commutes with simultaneous
  rotation. Ineligible: read join from note 183.
- **D-H42R-06. J4.** `L=l` is fixed and nonzero and rotation about `n=l/|l|` acts freely on
  `{L=l}`. Ineligible: the hand join of the task and a dimension/free-action argument; the
  r2 ledger's section 6 count is a derivation, not quoted here.
- **D-H42R-07. J5.** The return time `tau` is smooth on `U` and the section is transverse.
  Ineligible: read join from note 184 section 3.
- **D-H42R-08. J6, `|c|<1` on the band.** `c = sigma p + p^2 v + O(p^3)` with an `O(p^3)` change
  per circuit, quoted from note 183 section 2. Ineligible: read join. Only the algebraic identity
  H42R-09 and the geometric antecedent of H42R-10 (spin not parallel to `h`) are eligible; the
  derivation that this holds along every segment on the band is not shown.
- **D-H42R-09. J7.** Orbit segments of one circuit stay in the domain of the averaging map.
  Ineligible: read join from note 184 section 3.
- **D-H42R-10. Section 5, first way.** `Psi` symplectic and rotation-invariant, so the primed chart
  has the same rotation action, slice and section, and `L'=L o Psi^{-1}` up to a rotation-fixed
  constant. Ineligible: read join J2 and a momentum-map argument that is not finite algebra.
- **D-H42R-11. Section 5, second way.** `c = Psi*alpha' - alpha` is closed; if the homotopy stays
  in `V` (J7), `Phi*c - c` is exact by homotopy invariance / Stokes on the swept cylinder
  (`averaged_primitive_gives_the_same_periods` sorry). Ineligible: the de Rham period homotopy,
  Stokes, and J7.
- **D-H42R-12. Section 6 sketch.** Why J6 cannot be dropped: `omega` vanishing on the swept
  cylinder, disc surgery near `Sigma={g_perp=0}`, and the `±2 pi |l|` per crossing with an unfixed
  overall sign. Ineligible: an explicitly unused sketch, external analysis and topology.
- **D-H42R-13. The loop / period consequence.** `integral over gamma of (Phi*theta - theta) = 0`
  for every closed loop, because `dF` integrates to zero. Ineligible: `A06` (integrating an exact
  form over a closed loop / Stokes). Only the pointwise identity H42R-11 is eligible.
- **D-H42R-14. The quotient, slice and section construction.** "Each rotation orbit meets `N`
  exactly once", `N` is a chart of the quotient, and the flow descends because it commutes with
  rotation. Ineligible: read joins and topology; not finite algebra.
- **D-H42R-15. Cited sources.** Cartan's formula, the Poincare-Cartan integral invariant (Arnold,
  not re-read), Poincare-Cartan on the level `H=E`, momentum maps and Marsden-Weinstein (not
  read), the circle-lift textbook fact. Ineligible: cited mathematical sources.
- **D-H42R-16. `J` conservation.** Claim B uses `J(Gx)=J(Phi~ x)=J(x)` (conserved by the flow and
  by rotation). The point value `J=|l|` is H42R-02; the conservation is a dynamical fact.
  Ineligible: external analysis / read join.
- **D-H42R-17. The rotation chain rule in Claim B.** `dG = R_s dPhi~ + X_J ds` for
  `G=R_s o Phi~`, with `alpha` of the second term `J ds`. Ineligible: chain rule and a group-action
  derivative (external analysis). H42R-08 is the scalar substitution after this decomposition.
- **D-H42R-18. Restriction/pullback naturality.** `Phi*theta = (Phi*alpha)|_U` since `theta =
  alpha|_U` and `Phi(U)` lies in the section. Ineligible: not finite algebra, order, substitution
  or quotient/remainder (a sheaf/category identification). Used only as a definition in the
  theorem statement.
- **D-H42R-19. `abs(s x L)^2` strict positivity from `|c|<1`.** The step from the crude band bound
  `|c|<1` to `s` not parallel to `h` along a segment. Ineligible: read join (J6). H42R-10 states the
  geometric implication once "not parallel" is assumed; getting that antecedent is D-H42R-08.
- **D-H42R-20. Statement repair, not an obligation.** The earlier join J3 ("the angle does not wind
  on the longitude loop", `|psi|=O(p^4)`) is withdrawn: the canonical real lift `psi^` replaces it
  and no smallness is used. A fix to the wording; no row states it.
- **D-H42R-21. Any definite integral.** `W = integral_0^tau alpha(X_H) dr` and `psi^ = integral_0^tau
  d theta_g(X_H) dr` as integrals, and their evaluation. Excluded by the round rule (`A06`). The
  rows use only their component differentials `dW`, `d psi^`.
- **D-H42R-22. Numerical evidence.** None is used in this leaf; no table, grid or float run
  appears in it and no row depends on one.

## Boundary

This ledger is a mechanical decomposition, not a proof of `h42-exact-reduced-return`. It proves no
differential-form identity, no lift, no exactness and no zero-period statement. It closes no node
and decides no orbit. Every eligible row is a single exact implication, conditional on the dropped
joins, the three textbook facts and the sources named above. `--sorries` on
`general_theorem.totum.py` is unchanged and was not run here. No strict closure is claimed.
