# m1-extract-h5-graph-crossing-contradiction: mechanical micro-ledger for child h5-graph-crossing-contradiction under parent H5

**Scope.** Child **h5-graph-crossing-contradiction** of parent **H5**. The child is carried by
[`h5-graph-crossing-contradiction.md`](h5-graph-crossing-contradiction.md) and its program
[`h5-graph-crossing-contradiction.totum.py`](h5-graph-crossing-contradiction.totum.py). This is a
ledger, not a proof. It writes no totum program, edits no existing file, and closes no node.
The child stays **OPEN**. Nothing here is a self-declared strict closure.

**Sources, and read status.**

- Read in full: `h5-graph-crossing-contradiction.md` (380 lines) and
  `h5-graph-crossing-contradiction.totum.py` (173 lines).
- Read as the directly linked dependency needed for the blocker Z1 (the shadow bound the child
  inherits): the statement, join list J1 to J6, and Part A/B/C statements of
  [`h5-two-sided-zero-threshold-decay.md`](h5-two-sided-zero-threshold-decay.md), plus the theorem
  names of its program. Z1 is that leaf's conclusion and inherits its unproved joins J1 to J3.
- Not read, not used: notes 183, 184, 185 at first hand (their content reaches this ledger only
  through the join text quoted in the two leaves above); the `h5-mech-*`, `h5-k3-*`, `h5-k4-*`,
  `h5-k7-*` programs; every source outside the worktree. No paper is imported.

**Method.** Every eligible row is one self-contained elementary implication: exact hypotheses, one
exact conclusion, exactly one proof step of finite polynomial algebra, order comparison,
substitution, or quotient/remainder division. A scalar or geometric hypothesis is admitted only as
the exact antecedent of such an implication; no desired conclusion is hidden as a hypothesis. No row
uses `A06`, `A15`, wave-integral composition, a cited mathematical source, an unproved read-only
join, external analysis, or numerical evidence. The current constructs assumed are `show`,
`given`, `exact`, `repeats`, `lasts`, and `sorry`; none is redefined or relaxed.

**Legend.** CHECKED = the child program already proves the row, under the named theorem.
CHECKABLE = the row follows from the stated antecedents by `show` / linear arithmetic; it is not a
separate theorem there. Neither label is a closure claim.

## 0. The exact remaining claim of the child

`h5-graph-crossing-contradiction.md` section 1. Assume Z1 to Z6 and P1 to P5. There are constants
`C, c2, d0, p1` and `a > 0` such that for `0 < p < p1`, every safe prefix of length at least 80
satisfying P5 has:

1. **Exclusion.** With `h_* = exp(-a/p^3)` and `h_* <= d <= d0`, no segment of the prefix has
   `t(start) = 5d` and `t(end) = 2d`, nor the reverse.
2. **Conversion.** If the prefix has a radial maximum of radius `M` with `1/(p^2 M) >= C h_*`,
   then every point has `R <= C M`, so `diam <= C M + C_b`.

The scalar skeleton of part 1 is the crossing contradiction (sections 2 to 4); the scalar skeleton
of part 2 is the conversion (sections 5 to 7). Both are pieced out below; everything topological,
dynamical, asymptotic, or cited is in DROPPED.

## 1. Coverage of every case of the child's claim

Every case is assigned eligible rows or is entered in section 3. No case is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | Exclusion, forward traverse `5d -> 2d` | H5G-01, H5G-02, H5G-03, H5G-04; sampling D16, step bound D05, Claim T D12, barrier D13, shadow D01, tube D02 |
| C02 | Exclusion, reverse traverse `2d -> 5d` | same rows with `U+`/`U-` exchanged; exchange symmetry D14 |
| C03 | Trim is non-empty after `L` nodes lose at each end | H5G-03 |
| C04 | Trimmed ends still start above 4 and end below 3 | H5G-02 |
| C05 | Graph orbit starts above and ends below the circle | H5G-01, H5G-04; shadow D01 |
| C06 | Invariant circle is a barrier on the extended cylinder | H5G-05 supports the strip width; topology D13 |
| C07 | Circle location `3.3 < c < 3.7` | D04 (location join); H5G-05 is the twist-to-width half |
| C08 | Shadow-size consistency: weighted shear below base scale | H5G-07 |
| C09 | Shadow-size consistency: normalized recursion closes | H5G-08 |
| C10 | Shadow-size consistency: geometric-sum error bound | H5G-09; direction of sum D18 |
| C11 | Conversion: exact central binding formula at a maximum | H5G-10 |
| C12 | Conversion: second-derivative sign bounds the spin ratio | H5G-11 |
| C13 | Conversion: quadrupole makes the ratio at most `4/3` | H5G-12, H5G-13, H5G-14 |
| C14 | Conversion: ratio `<= 4/3` leaves a third of `K/M` | H5G-15 |
| C15 | Conversion: action binding sign and size | H5G-16 |
| C16 | Conversion: tidal error small relative to `xi` | H5G-17 |
| C17 | Conversion: binding dominates the tidal error at the turn | H5G-18 |
| C18 | Conversion: turn action at least a fixed multiple of `xi` | H5G-19, H5G-25 |
| C19 | Conversion: choice of `d` below the turn and above a multiple of `xi` | H5G-20, H5G-21, H5G-22 |
| C20 | Conversion: chosen `d` at least the exponential floor | H5G-23 |
| C21 | Conversion: `t <= C1 xi_ph` from `D <= A xi` | H5G-24 |
| C22 | Conversion: time above `2d` bounds the radius by the turn radius | H5G-26 |
| C23 | Conversion: `t > 2d` everywhere on the prefix | D12 plus part 1; no extra scalar row |
| C24 | F1 correction: lower bound on `M` needed for the `4/3` step | H5G-13; P1 is D07 |
| C25 | F2 correction: weighted metric only | H5G-07; plain-metric blow-up D19 |
| C26 | F3 correction: strip versus whole cylinder | D04, D13; no scalar row |
| C27 | F4 correction: discarded ends do not eat the traverse | H5G-02, H5G-03 |
| C28 | F5 correction: prefix length 80 gives the one-direction test | H5G-06; dynamical meaning D17 |
| C29 | F6 correction: continuity of `t` on the prefix | D15 |
| C30 | Final `diam <= C M + C_b` assembly | D21 |

## 2. Eligible obligations (H5G-01 to H5G-26, dependency order)

`E` = exclusion scalar core; `S` = shadow-size consistency; `C` = conversion.

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H5G-01 | `delta>=0`; `C>0`; `p>=0`; `d>=0`; `delta<=C*p^4*d^9`; `C*p^4*d^9<1/10` | `delta<1/10` | chain `delta<=C*p^4*d^9<1/10` | CHECKABLE |
| H5G-02 | `s>=0`; `L>=0`; `(L+1)*s<=1/2` | `9/2-s-L*s>=4` and `5/2+s+L*s<=3` | `s+L*s=(L+1)*s<=1/2`; subtract from `9/2`, add to `5/2` | CHECKED `trimmed_ends_still_start_above_four_and_end_below_three` |
| H5G-03 | `s>=0`; `L>=0`; `m>=0`; `(L+1)*s<=1/2`; `m<=2*L` | `m*s<2-2*s` | `m*s<=2*L*s=2*(L+1)*s-2*s<=1-2*s<2-2*s` | CHECKED `a_short_segment_cannot_drop_by_two` |
| H5G-04 | `delta>=0`; `delta<1/10` | `4-delta>37/10` and `3+delta<33/10` | `4-delta>4-1/10=39/10>37/10`; `3+delta<3+1/10=31/10<33/10` | CHECKED `graph_orbit_starts_above_and_ends_below_the_circle` |
| H5G-05 | `w>=10`; `dj>=0`; `r>=w*dj`; `r<=1` | `dj<=1/10` | `10*dj<=w*dj<=r<=1`, divide by 10 | CHECKED `the_circle_strip_is_narrow_when_the_twist_is_large` |
| H5G-06 | `T>=80`; `0<=s`; `s<=T` | `max(s,T-s)>=T/2` and `T/2>=40` | `max>=average=T/2`; `T>=80` gives `T/2>=40` | CHECKABLE |
| H5G-07 | `p>0`; `u>0`; `u<=1`; `d=u^2`; `eps=p*u^2` | `p^9*u^21<=p^9*u^18` and `p^9*u^21=(p*u^2)^12/(p^3*u^3)` | `0<u<=1` gives `u^21<=u^18`; exponent arithmetic `12*2-3=21`, `12-3=9` | CHECKED `the_weighted_shear_is_below_the_base_error_scale` |
| H5G-08 | `r>=0`; `r<1`; `b>=0`; `e>=0`; `e1<=r*e+b`; `(1-r)*e<=b` | `(1-r)*e1<=b` | multiply by `1-r>=0`: `(1-r)*e1<=r*(1-r)*e+b*(1-r)<=r*b+b*(1-r)=b` | CHECKED `the_normalized_error_recursion_is_closed_by_the_scalar_invariant` |
| H5G-09 | `a>b`; `b>=0`; `e>=0`; `(1-(1+b)/(1+a))*e<=b` | `e*(a-b)<=b*(1+a)` | `1-(1+b)/(1+a)=(a-b)/(1+a)`; multiply by `1+a>0` | CHECKED `the_error_at_a_node_is_at_most_the_geometric_sum_bound` |
| H5G-10 | `H` real; `K>0`; `M>0` | `H^2/(2*M^2)-K/M=-(K/M)*(1-H^2/(2*K*M))` | expand the right side and collect `K/M` | CHECKED `binding_at_a_radial_maximum_is_the_exact_central_formula` |
| H5G-11 | `K>0`; `M>0`; `H^2/M^3-K/M^2+a<=0` | `H^2/(K*M)<=1-a*M^2/K` | move `a`: `H^2/M^3-K/M^2<=-a`; multiply by `M^2/K>0` | CHECKED `second_derivative_sign_bounds_the_spin_ratio` |
| H5G-12 | `c>=0`; `K>0`; `M>0`; `a>=-c/M^4`; `M^2*K>=3*c` | `-a*M^2/K<=1/3` | `-a*M^2/K<=c/(K*M^2)<=c/(3c)=1/3` (`c=0` trivial) | CHECKED `quadrupole_size_makes_the_spin_ratio_at_most_four_thirds` |
| H5G-13 | `c0>0`; `K>0`; `cQ>0`; `p>0`; `M>=c0/p^2`; `p^4<=c0^2*K/(3*cQ)` | `M^2*K>=3*cQ` | `M^2*K>=c0^2*K/p^4>=3*cQ` | CHECKABLE |
| H5G-14 | `b<=1-a*M^2/K`; `-a*M^2/K<=1/3` | `b<=4/3` | add: `b<=1+(-a*M^2/K)<=1+1/3=4/3` | CHECKABLE |
| H5G-15 | `K>0`; `M>0`; `ratio<=4/3` | `(K/M)*(1-ratio/2)>=K/(3*M)` | `1-ratio/2>=1-2/3=1/3`; multiply by `K/M>0` | CHECKED `a_spin_ratio_at_most_four_thirds_leaves_a_third_of_K_over_M` |
| H5G-16 | `t>0`; `I>0`; `J>0`; `g=(I+J)/(2*I^2*J^2)` | `g>0` and `t*g>0` | positive numerator and denominator; product of positives | CHECKED `action_binding_has_the_sign_and_size_of_t` |
| H5G-17 | `c>=0`; `p4>=0`; `xi>0`; `rho>0`; `K>0`; `c*p4*xi^2<=rho*K/12` | `c*p4*xi^3<=rho*K*xi/12` | multiply by `xi>0` | CHECKED `tidal_error_is_small_relative_to_xi_when_xi_is_bounded` |
| H5G-18 | `rho>0`; `K>0`; `xi>0`; `D>=rho*K*xi/3-E`; `E<=rho*K*xi/12` | `D>=rho*K*xi/4` | `rho*K*xi*(1/3-1/12)=rho*K*xi/4` | CHECKED `binding_term_dominates_the_tidal_error_at_the_turn` |
| H5G-19 | `g>0`; `gmax>=g`; `t>0`; `D=t*g`; `D>=rho*K*xi/4`; `rho>0`; `K>0`; `xi>0` | `t>=rho*K*xi/(4*gmax)` | `t=D/g>=(rho*K*xi/4)/g>=(rho*K*xi/4)/gmax` | CHECKED `turn_action_is_at_least_a_fixed_multiple_of_xi` |
| H5G-20 | `d0>0`; `xmax>0`; `xi>0`; `xi<=xmax`; `c1>0`; `t>=c1*xi` | `d0>=(d0/xmax)*xi` and `t/5>=(c1/5)*xi` | multiply `xi<=xmax` by `d0/xmax>0`; divide `t>=c1*xi` by 5 | CHECKED `the_chosen_d_is_below_the_turn_and_above_a_multiple_of_xi_in_both_cases` |
| H5G-21 | `c2>0`; `xi>0`; `d=min(A,B)`; `A>=c2*xi`; `B>=c2*xi` | `d>=c2*xi` | `min(A,B)>=c2*xi` since both `A,B>=c2*xi` | CHECKABLE |
| H5G-22 | `d0>0`; `b>0`; `d=min(d0,b)` | `d<=d0` and `d<=b`; hence `5*d<=5*b` | definition of the minimum of two positives | CHECKABLE |
| H5G-23 | `h>0`; `C>0`; `c2>0`; `xi>=C*h`; `c2*C>=1` | `c2*xi>=h` | `c2*xi>=c2*C*h>=h` | CHECKED `the_chosen_d_is_at_least_the_exponential_floor` |
| H5G-24 | `g0>0`; `t>0`; `D=t*g`; `g>=g0`; `D<=A*xi`; `xi>0`; `A>=0` | `t<=(A/g0)*xi` | `t=D/g<=A*xi/g<=A*xi/g0` | CHECKABLE |
| H5G-25 | `c1>0`; `p2>0`; `M>0`; `xi=1/(p2*M)`; `t>=c1*xi` | `t>=c1/(p2*M)` | substitute `xi` | CHECKABLE |
| H5G-26 | `p2>0`; `R>0`; `M>0`; `C1>0`; `c2>0`; `d>=0`; `t<=C1/(p2*R)`; `t>2*d`; `d>=c2/(p2*M)` | `R<C1*M/(2*c2)` | `C1/(p2*R)>=t>2*d>=2*c2/(p2*M)`, cancel `1/p2` | CHECKED `a_time_above_2d_everywhere_bounds_the_radius_by_the_turn_radius` |

## 3. DROPPED (ineligible, with exact reason)

| id | dropped piece | why ineligible |
|---|---|---|
| H5G-D01 | Z1 shadow bound: actual base orbit within `delta` of a graph orbit of `G`, `delta<=C eps^9/p^5` | unproved read-only join; conclusion of `h5-two-sided-zero-threshold-decay`, which inherits its own unproved joins J1 to J3; no program checks it |
| H5G-D02 | Z2 tube entry: trim `L<=C p^-5 log(1/eps)` nodes at each end into the `p^M` tube | unproved read-only join; rests on note 185 s5 and note 100 angular windows; external analysis |
| H5G-D03 | Z3 weighted metric and `(1+b)`-Lipschitz of `G`, `G^-1` | unproved read-only join; reading of note 185 s5 |
| H5G-D04 | Z4 invariant circle, its location `3.3<c<3.7`, and the end-preserving homeomorphism `G~` of the whole cylinder | unproved read-only join plus a cited invariant-curve (Herman type) theorem, quoted not read; F3 says the strip-to-cylinder extension was not constructed |
| H5G-D05 | Z5 step size of `t` over one circuit, `<=C p^-5 exp(-b0/p^3)` | unproved read-only join; ODE/analytic estimate from note 185 s3 |
| H5G-D06 | Z6 choice of small `a` with `(L+1)s<=1/2` and `a(B+J+10)<b0` | rests on D02 and D05; log/exponent selection over `p` is external analysis |
| H5G-D07 | P1 confinement: `R>=c0 p^-2`, `xi_ph<=xi_max`, `O(1)` inner separation and offset | unproved read-only join (note 185 s2); the F1 lower bound on `M` |
| H5G-D08 | P2 relation (2): `D(t)=-rho B_ph/p^2+O(p^4 xi_ph^3)` at every prefix point | unproved read-only join (note 185 (2)) |
| H5G-D09 | P3 monopole: `B_ph=|V|^2/2-K/R>=-K/R` | unproved dynamical read join (energy sign) |
| H5G-D10 | P4 outer equation `R''=H^2/R^3-K/R^2+a_r`, `abs(a_r)<=c_Q R^-4` | analytic estimate: Taylor expansion of `f` and a `D^2 f` bound; external analysis, no exact scalar certificate |
| H5G-D11 | P5 family hypothesis (`0<p<p0`, `|E+1/2|<=eta p^2`, pair 12 closest, unequal inner masses) and existence of a safe prefix | structural input, not an implication; existence/nonemptiness is dynamical |
| H5G-D12 | Claim T: a traverse with `2d<t<5d` exists between times with `t>=5d` and `t<=2d`; and the `t>2d` everywhere conclusion | external analysis (intermediate value theorem on a continuous curve); program `sorry` |
| H5G-D13 | circle barrier: Jordan separation of the cylinder, invariance of domain, each side mapped to itself | external topology; program `sorry`; uses D04 |
| H5G-D14 | reverse-direction symmetry `U+`/`U-` exchange | by reading; program proves only scalar steps |
| H5G-D15 | continuity of `t` on the prefix and smoothness of the chart (F6) | analytic read join (chart of note 185 s2) |
| H5G-D16 | node sampling: a node occurs each circuit and the first/last node's `j` lies within one step `s` of `5`/`2` | discrete read join (one node per circuit) to Z5; only the order arithmetic is kept (H5G-02, H5G-04) |
| H5G-D17 | length 80 gives the one-direction binary test (F5 dynamical meaning) | read join to note 185 s1; only the arithmetic half `max(s,T-s)>=T/2` is kept (H5G-06) |
| H5G-D18 | direction of the shadow error sum (`(1+b)^(distance to nearer end)` convergence) | analytic read join; the `repeats` chain rows H5G-08, H5G-09 keep only the scalar step |
| H5G-D19 | F2 plain-metric shear blow-up `1+p^-3 d^(-3/2)` and the `bL<a` provenance question | read join and analytic comparison; external |
| H5G-D20 | F1 prose correction: lower bound on `M` sourced from P1 | kept only as the explicit antecedent of H5G-13; P1 itself is D07 |
| H5G-D21 | final `diam<=C M+C_b` and constant absorption into `C` | metric/constant absorption; not an exact scalar implication without fixing the metric |
| H5G-D22 | all `O(.)` remainder bounds and the `p<p1` constant selections beyond H5G-13 | asymptotic analysis with ineffective constants; external |
| H5G-D23 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and every integral, trig or phase-averaging atom | explicitly ineligible by the round rule; the child's claim has no such atom |
| H5G-D24 | cited sources: the invariant-curve/Herman-type theorem, notes 183-185, textbook topology and calculus, `b_shrinking_band.totum.py` | cited mathematical sources; not read or not derived here |
| H5G-D25 | every float, `Decimal`, grid or CSV computation | numerical evidence; decides nothing; none is used in the child |
| H5G-D26 | existence of all forward and backward iterates of `G~` from the middle node ("no prior confinement") | dynamical argument resting on the whole-cylinder extension D04 |
| H5G-D27 | radial-maximum existence and the identities `R'(s_M)=0`, `R''(s_M)<=0`, `|V|=H/M`, `H=|R x R'|` at the max | read joins on the flow and the maximum definition; H5G-10, H5G-11 start only from the scalar equation and the sign |
| H5G-D28 | the `sorry` theorems `a_traverse_with_t_between_2d_and_5d_exists_if_t_turns_below_2d` and `the_circle_separates_the_two_ends_of_the_extended_cylinder` as wholes | intermediate value theorem and plane topology; same as D12, D13; not scalar implications |

## 4. What this ledger does and does not do

- It gives 26 eligible elementary implications: 18 CHECKED by the child program and 8 CHECKABLE by
  `show` (H5G-01, H5G-06, H5G-13, H5G-14, H5G-21, H5G-22, H5G-24, H5G-25).
- It covers every case of the child's claim in section 1, with every topological, dynamical,
  asymptotic, cited, or numerical piece named in section 3.
- It does not prove Z1 to Z6 or P1 to P5, does not supply Claim T or the circle barrier, does not
  take the `p -> 0` limit, and does not assemble `diam <= C M + C_b`.
- It declares no strict closure. The child remains OPEN, blocked by the joins D01 to D08 and the
  `sorry` steps D12, D13. `--sorries` on `general_theorem.totum.py` is unchanged.
