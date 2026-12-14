# m1-extract-s2-validated-segment-floor: mechanical micro-ledger for child s2-validated-segment-floor under parent S2

Read-only extraction. This file writes no proof program and edits no existing file. It splits the
exact remaining claim of child `s2-validated-segment-floor` under parent **S2** into elementary
obligations with one proof step each, and it names every piece that is not eligible and why. It
claims no strict closure.

## Sources read

- [`s2-validated-segment-floor.md`](s2-validated-segment-floor.md) and
  [`s2-validated-segment-floor.chem.py`](s2-validated-segment-floor.chem.py), the whole child.
  `uv run chemlean` on the program reports 10 theorems, 3 resting on `sorry`, 1 on assumptions.
- [`LEAF_B.md`](../../LEAF_B.md), row S2.
- [`m1-micro-inventory.md`](m1-micro-inventory.md), row `s2-validated-segment-floor`: S2 leaf,
  non-strict.
- [`s2-transversal-exit-section.md`](s2-transversal-exit-section.md), the directly linked S2
  dependency for Part D. Read for its status, hypotheses H-lab and H-simple, and its gap.
- [`s2-jacobi-change-map.md`](s2-jacobi-change-map.md), header only, for the transfer remark.
- chemlean's `docs/specs/language.md`, only to decide which steps the current prover can show.

No other leaf was opened. No source named by the child was read; the child says nothing rests on
them.

## The exact remaining claim

The child is `proved-conditional`. Its closing statement (Part E, "Statement as proved") is:

> Let (HYP) and the transversal exit hold. For every `eps > 0` there is a rational `h`, order `p`,
> rational start box, and a finite list of rational boxes `B_0,...,B_{N-1}` with a priori boxes
> `D_j`, and exit box `B_exit` of width `< eps`, such that all the interval checks in (C1)-(C5) and
> (D) pass in exact rational arithmetic, each `lowgap_ij(D_j) > d`, and the true orbit lies in
> these boxes.

The three blockers named as `sorry` are `validated_enclosure_width_tends_to_zero` (Part E),
`exit_time_enclosure_by_interval_newton` (Part D), and `spatial_ks_equations_with_third_body`
(Part G). The remaining claim also rests on inherited hypotheses from the sibling leaf
`H-lab`, `H-simple`, transversality `f'(T*) > 0`, and on textbook ODE and interval analysis. The
pieces below cover Parts A to G and the scope statements.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose one step is finite algebra, order, substitution,
or quotient/remainder, with no cited source, no read-only join, no external analysis, no numerical
or float evidence, and no use of `A06`, `A15` or wave-integral composition. A desired conclusion is
never written as a hypothesis. Derivative symbols are declared auxiliary variables, as in the
child's program; a row is a polynomial identity in them, not a claim that a derivative exists.
Where an analytic or interval-arithmetic reading is needed, that reading is DROPPED and only the
pure scalar statement it would justify is kept.

## Notation

All variables below are real. `sg` is an auxiliary inverse gap or inverse distance. `N` is a
squared modulus. For the complex pair `q = w^2`, write `w = w1 + i w2`, `omega = o1 + i o2`,
`P = P1 + i P2`, `N = w1^2 + w2^2`, `q1 = w1^2 - w2^2`, `q2 = 2 w1 w2`. Primes on `c0`, `c1`,
`N`, and `q` are declared derivative symbols satisfying the displayed defining equalities.

## Eligible obligations

Every row is one step. The seven rows marked "program" are theorems already checked by
`s2-validated-segment-floor.chem.py`. The other rows are single algebra, order, substitution or
quotient steps in the same fragment.

| id | exact hypotheses | exact conclusion | one proof step | supplies |
|---|---|---|---|---|
| VS-01 | `sgp = -sg^3*(d1*e1+d2*e2)`, `Np = 2*(d1*e1+d2*e2)`, `c1 = sg^2*(d1^2+d2^2)-1`, `c1p = 2*sg*sgp*(d1^2+d2^2)+sg^2*Np` | `c1p = -2*sg^2*(d1*e1+d2*e2)*c1` | expand `c1p`, substitute `sgp` and `Np`, collect `c1` (program: `the_inverse_distance_constraint_is_invariant`) | Part A `rho` constraint; Part F `sigma_1`, `sigma_2` constraints |
| VS-02 | `q1 = w1^2-w2^2`, `q2 = 2*w1*w2`, `N = w1^2+w2^2` | `q1^2+q2^2 = N^2` | expand both squares, cancel `2*w1^2*w2^2`, collect `(w1^2+w2^2)^2` | Part F `abs(q) = abs(w)^2` in squared form |
| VS-03 | `q1 = w1^2-w2^2`, `q2 = 2*w1*w2`, `q1b = (-w1)^2-(-w2)^2`, `q2b = 2*(-w1)*(-w2)` | `q1b = q1` and `q2b = q2` | each product changes sign twice | Part B other root `-w` gives the same `q` |
| VS-04 | `a >= 0`, `a^2 = c^2+d^2`, `x^2 = (a+c)/2`, `y^2 = (a-c)/2` | `x^2-y^2 = c` and `(2*x*y)^2 = d^2` | subtract the two halves; multiply them and use `a^2-c^2 = d^2` | Part B the rational `w` box squares to the required real and imaginary parts, up to sign |
| VS-05 | `a > 0`, `b > 0`, `c > 0`, `a^2 <= c^2 <= b^2` | `a <= c <= b` | squaring is strictly increasing on nonnegative reals; compare endpoints | Part B rational enclosure by bisection on squares |
| VS-06 | `M > 0`, `eta > 0`, `0 < h <= eta/(16*M)` | `4*M*h <= eta/4` | multiply `h <= eta/(16*M)` by the positive `4*M` | Part C (C5) condition (2), width term only |
| VS-07 | `eta > 0`, `H >= 0`, `H^2 <= 3`, `wD >= 0`, `wD <= eta/4`, `delta = 2*H*wD` | `delta < eta` | `delta <= H*eta/2`; `H^2 <= 3 < 4` and `H >= 0` give `H < 2`, so `H*eta/2 < eta` | Part C gap floor, plane `H^2 = 2` and space `H^2 = 3` |
| VS-08 | `d`, `eta`, `gt`, `gb`, `delta` real; `eta > 0`; `gt >= d+eta`; `gb >= gt-delta`; `0 <= delta < eta` | `gb > d` | chain `gb >= gt-delta >= d+eta-delta > d` | Part C (C4) strict gap floor; tangent-in-time case included |
| VS-09 | `a <= x <= b`, `c <= y <= d`, `b <= c` | `y-x >= c-b` and `(y-x)^2 >= (c-b)^2` | subtract the lower bound `x <= b` from `y >= c`; both sides are nonnegative | Part C (C4) rational lower bound in one box coordinate |
| VS-10 | `tau > 0`, `T0 > 0`, `h > 0`, `rD >= 0`, `p >= 0`, `2*h^p*rD*T0 <= tau` | `2*h^(p+1)*rD <= tau*h/T0` | multiply by `h > 0`, use `h^p*h = h^(p+1)`, divide by `T0 > 0` | Part C (C5) condition (3) |
| VS-11 | `m1 > 0`, `m2 > 0`, `kappa = m1+m2`, `Y = x3-(m1*x1+m2*x2)/kappa`, `q = x2-x1`, `a = m2/kappa` | `Y+a*q = x3-x1` | substitute; the `m2*x2` terms cancel and `(m1+m2)*x1/kappa = x1` | Part F `rho_1 = abs(x3-x1)` |
| VS-12 | `m1 > 0`, `m2 > 0`, `kappa = m1+m2`, `Y = x3-(m1*x1+m2*x2)/kappa`, `q = x2-x1`, `b = m1/kappa` | `Y-b*q = x3-x2` | substitute; the `m1*x1` terms cancel and `(m1+m2)*x2/kappa = x2` | Part F `rho_2 = abs(x3-x2)` |
| VS-13 | `a1 = m2*s12*(x2-x1)+m3*s13*(x3-x1)`, `a2 = m1*s12*(x1-x2)+m3*s23*(x3-x2)`, `kappa = m1+m2` | `a2-a1 = -kappa*s12*(x2-x1)+m3*(s23*(x3-x2)-s13*(x3-x1))` | expand `a2-a1`; `m1*s12*(x1-x2) = -m1*s12*(x2-x1)`; collect `(m1+m2)` (program: `pair_acceleration_has_the_third_body_tide`) | Part F pair acceleration, one component |
| VS-14 | `a1 = m2*s12*(x2-x1)+m3*s13*(x3-x1)`, `a2 = m1*s12*(x1-x2)+m3*s23*(x3-x2)`, `a3 = m1*s13*(x1-x3)+m2*s23*(x2-x3)`, `kappa = m1+m2`, `M = m1+m2+m3` | `kappa*a3-(m1*a1+m2*a2) = -M*(m1*s13*(x3-x1)+m2*s23*(x3-x2))` | expand the left side; the `s12` pair cancels; collect the `s13` and `s23` terms (program: `far_body_acceleration_in_jacobi_form`) | Part F far-body acceleration, one component |
| VS-15 | `m1 > 0`, `m2 > 0`, `kappa = m1+m2` | `m1*(m2/kappa) = m2*(m1/kappa)` | both sides are `m1*m2/kappa`; one multiplication commutes (program: `the_two_arm_coefficients_are_the_reduced_mass`) | Part F both tide arms carry the reduced mass |
| VS-16 | definitions of `Op[0]`, `Op[1]`, `epp` from `omega'` and `ep'`; `c0p = epp*N+ep*2*(w1*o1+w2*o2)-4*(o1*Op[0]+o2*Op[1])`, `c0 = ep*N-2*(o1^2+o2^2)+k` | `c0p = 0` | expand `c0p` and cancel term by term (program: `the_energy_constraint_is_conserved`) | Part F `c0` is conserved as a polynomial identity |
| VS-17 | `om2 = (o1^2-o2^2, 2*o1*o2)`, `w2c = (w1^2-w2^2, 2*w1*w2)`, `wo = (w1*o1-w2*o2, w1*o2+w2*o1)`, `re = w1*o1+w2*o2`, `c0 = ep*N-2*(o1^2+o2^2)+k`; `lhs0 = N*(2*om2[0]+ep*w2c[0])-4*re*wo[0]+k*w2c[0]`, `lhs1` likewise | `lhs0 = c0*w2c[0]` and `lhs1 = c0*w2c[1]` | expand each component and collect `c0` (program: `regularised_equation_gives_the_original_second_derivative`) | Part F regularised second derivative, componentwise |
| VS-18 | `wOp = w*Op`, `r0 = 2*om2[0]+2*wOp[0]`, `r1 = 2*om2[1]+2*wOp[1]`, `N = w1^2+w2^2` | `r0 = 2*om2[0]+ep*w2c[0]+N^2*P1` and `r1 = 2*om2[1]+ep*w2c[1]+N^2*P2` | substitute `omega'`; `2*w*((ep/2)w+(1/2)w*wb^2*P) = ep*w^2+N^2*P` (program: `q_second_derivative_with_the_perturbation`) | Part F `q''` from the regularised field, componentwise |
| VS-19 | `N > 0`, `c0 = 0`, `N*(2*om2[0]+ep*w2c[0])-4*re*wo[0]+k*w2c[0] = c0*w2c[0]` | `2*om2[0]+ep*w2c[0] = (4*re*wo[0]-k*w2c[0])/N` | set `c0 = 0`, add `4*re*wo-k*w2c` to both sides, divide by `N > 0` | Part F the `c0 = 0` reduced equation, component 0 |
| VS-20 | `q1 = w1^2-w2^2`, `q2 = 2*w1*w2`, `d1 = 2*(w1*o1-w2*o2)`, `d2 = 2*(w1*o2+w2*o1)`, `N = w1^2+w2^2`, `N > 0` | `(q1*d1+q2*d2)/N = 2*(w1*o1+w2*o2)` | expand `q1*d1+q2*d2 = 2*N*(w1*o1+w2*o2)`, then divide by `N > 0` | Part F `q.qdot = 2 Re(conj(w)*omega)` |
| VS-21 | `sigma > 0`, `rho > 0`, `S > 0`, `sigma*rho = 1`, `sigma <= S` | `rho >= 1/S` | substitute `rho = 1/sigma`; `1/sigma >= 1/S` because `0 < sigma <= S` | Part F gap `1/sigma_i` from an upper bound on `sigma_i` |
| VS-22 | `N >= m`, `m > 0` | `N > 0` | `N >= m > 0` | Part F `t' = N` has no zero on the segment |
| VS-23 | `r >= 0`, `N >= 0`, `r^2 = N^2` | `r = N` | nonnegative numbers with equal squares are equal | Part F `r_12 = abs(q) = abs(w)^2 = N` |

Rows VS-11 and VS-12 are the algebraic half of the Jacobi reading in Part F. They are scalar or
coordinate identities; the identification of the whole vector with a physical distance is the
read join DV-16. Rows VS-16, VS-17 and VS-18 are the program's exact polynomial identities; they
do not assert that the regularised flow solves the original equation. That hand chain is DV-19.

## Coverage of every case of the child's claim

| Case of the claim | Covered by | Status of the case |
|---|---|---|
| Part A polynomial field, no division | none | the field is a displayed definition; no implication. VS-01 covers its constraint |
| Part A `rho^2*r^2 = 1` invariant | VS-01 | exact polynomial identity; `c(0)=0 => c=0` is DV-13 |
| Part A sign `rho = +1/r` fixed by continuity | none | DV-13 |
| Part A Taylor recurrence `x^[k+1] = F^[k]/(k+1)` | none | definitional construction; existence of coefficients is DV-03/DV-08 |
| Part B Form 1 start box, `rho` interval | VS-05 | order step only; the bisection construction is DV-16 |
| Part B Form 1 positions and velocities rational points | none | rational start is an input; no algebra |
| Part B Form 2 `w` box from `a = abs(q0)` | VS-04 | squared real and imaginary parts; signed reconstruction is DV-17 |
| Part B other root `-w` gives the same `q` | VS-03 | exact algebra |
| Part B any width `delta > 0` | none | DV-16 |
| Part B `omega` and `ep` by interval arithmetic, width `O(delta)` | none | DV-16 |
| Part C (C1) Picard a priori enclosure | none | DV-02 |
| Part C (C2) Taylor step with Lagrange remainder | none | DV-03 |
| Part C (C3) mean value form and width recursion | none | DV-04 |
| Part C (C4) gap floor over the whole step | VS-08, VS-09 | scalar order and one-coordinate box bound only; whole-box minimum is DV-05 |
| Part C (C4) compare squares with `d^2` | VS-09 | order step |
| Part C (C5) condition (1), Picard inclusion | none | DV-02, DV-07 |
| Part C (C5) condition (2), width `<= eta/4` | VS-06, VS-07 | arithmetic only; the width of `B` is DV-08/DV-28 |
| Part C (C5) condition (3), remainder budget | VS-10 | quotient and order step |
| Part C (C5) halving terminates, doubling allowed | none | DV-07 |
| Part C tangent-in-time case, gap minimum inside a step | VS-08 | the row uses only `gt >= d+eta`, so `gap' = 0` at the minimum needs no case |
| Part C sharper rational gap interval by Sturm | none | DV-06 |
| Part D transversal crossing, unique root | none | DV-09, DV-10 |
| Part D exit box width tends to 0 | none | DV-09, DV-11 |
| Part D rational interval around non-rational `T*` | none | DV-11 |
| Part D choice of the last step and overshoot | none | DV-11 |
| Part D grazing crossing excluded | none | DV-12 |
| Part E compact tube, constants `M`, `L`, `C` | none | DV-08 |
| Part E Gronwall unrolling, width tends to zero | none | DV-08, the named sorry |
| Part E choice of `h` and `delta`, induction | none | DV-08 |
| Part E exit box after Part D | none | DV-09, DV-11 |
| Part E uniform steps satisfy (C5); adaptive loop at least as fine | none | DV-29 |
| Part F Jacobi split, `rho_1`, `rho_2` | VS-11, VS-12 | scalar identities; vector reading DV-16 |
| Part F pair and far-body accelerations | VS-13, VS-14 | exact polynomial identities, one component each |
| Part F both tide arms carry the reduced mass | VS-15 | exact quotient identity |
| Part F complex regularised system is polynomial | none | display/definition; no implication |
| Part F singular term removed, Hamiltonian form | none | DV-18 |
| Part F `q''` and `c0 = 0` reduction | VS-17, VS-18, VS-19, VS-20 | component identities; assembly to `qddot` is DV-19 |
| Part F `c0` conserved | VS-16 | exact identity; `c0(0)=0 => c0=0` is DV-13 |
| Part F `sigma_1`, `sigma_2` constraints conserved | VS-01 | same identity with `sg = sigma_i` |
| Part F no fixed points, `t' = abs(w)^2 >= m` | VS-22 | order step; local-diffeomorphism argument is DV-15 |
| Part F monotone time rescaling, finite `tau*` | none | DV-14 |
| Part F Form 2 validated enclosure | none | DV-20 |
| Part G Form 1 works in `R^3` | none | DV-22; the coordinate-free rows VS-01, VS-02, VS-09 apply in any dimension |
| Part G KS spatial system | none | DV-21, the named sorry |
| Scope, no bound on `N` or cost, semi-decision | none | DV-24 |
| Scope, HYP and actual transversality are inputs | none | DV-25 |
| Benefit of regularising remark | none | DV-24 |

No case of the child's claim is omitted. Each row either has an eligible obligation above or its
non-mechanical part appears in DROPPED with a reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
|---|---|---|
| DV-01 | Real analyticity of the three-body flow off collisions, and analytic dependence on initial data | cited textbook join ("textbook, not read here"). A cited mathematical source and external analysis |
| DV-02 | (C1) Picard-Lindelof a priori enclosure: `B+[0,h]*F(D) subset D` gives existence on `[0,h]` and containment in `D` | Banach fixed point, a read-only hand join. No program checks it |
| DV-03 | (C2) Lagrange remainder `x(t+h) in sum h^k x^[k](B)+h^(p+1)x^[p+1](D)` | Lagrange's remainder theorem, a read-only hand join and external analysis |
| DV-04 | (C3) mean value form, Jacobian enclosure, and the width recursion `w' <= abs(J)(B) w+2 h^(p+1) r(D)` | mean value theorem plus interval arithmetic, a read-only join. No interval type in the program |
| DV-05 | Whole-box gap minimum `lowgap_ij = min_{y in D} abs(y_i-y_j)` over all coordinates | a minimum over an uncountable box, not expressible; VS-09 keeps one coordinate's rational lower bound |
| DV-06 | Sharper gap interval by a Taylor model of `gap^2`, Sturm isolation, squarefree part | external algebra and a root-isolation algorithm; the child marks it optional |
| DV-07 | (C5) termination of halving and the limits "holds for all small `h`" | external analysis of limits and termination |
| DV-08 | Part E compact tube, constants `M`, `L`, `C`, Gronwall unrolling, choice of `h` and `delta`, induction that boxes stay in the tube | the named sorry `validated_enclosure_width_tends_to_zero`; ODE analysis and cited Gronwall. Also carries the width of the start box `delta` that the loose (C5)(2) sentence omits |
| DV-09 | Part D interval Newton (Moore-Krawczyk) root isolation and exit-box width | the named sorry `exit_time_enclosure_by_interval_newton`; textbook interval analysis |
| DV-10 | Crossing function `f`, analyticity, `f'(T*) > 0`, and hypotheses H-lab, H-simple, H-jump | inherited read-only joins from `s2-transversal-exit-section`, a non-strict sibling that itself has a gap and no program |
| DV-11 | Non-rational `T*`, rational interval around the unique crossing, choice of the last step, overshoot past `T*` by continuity | density and continuity arguments, external analysis; HYP covers only `[0,T*]` |
| DV-12 | Grazing exit and failure of interval Newton | external analysis; the sibling leaf excludes this case |
| DV-13 | `c0' = 0` and `c1(0) = c2(0) = 0` imply `c0 = c1 = c2 = 0`; likewise the `rho` constraint stays 0 | needs the fundamental theorem of calculus or ODE uniqueness, i.e. `A06`, or a read-only analytic join. VS-01/VS-16 keep only the polynomial identities |
| DV-14 | `t(tau)` is a `C^1` increasing bijection, `tau*` finite, crossing transversality in `tau` | inverse function theorem and chain rule, external analysis |
| DV-15 | `w -> w^2` is a local diffeomorphism where `w != 0`, is 2:1, and creates no new segment point; no fixed points beyond the `t` component | analytic local-diffeomorphism argument. VS-03 keeps `(-w)^2 = w^2`; VS-22 keeps `N > 0` |
| DV-16 | Start-box construction by bisection to any width `delta`, and interval-arithmetic evaluation of `omega`, `ep` | algorithmic existence plus interval arithmetic, a read-only join. VS-04 and VS-05 keep squared and order pieces |
| DV-17 | Signed reconstruction of `w` from the box and of `rho = 1/r` from a rational interval | needs sign selection and the square-root product law, a cross-leaf join. VS-04 keeps only the squared parts |
| DV-18 | Hamiltonian form `K = abs(q)(H-E)`, removal of `1/abs(w)^2`, and identification of the second-order system with `K` | the child states the program does not check it; an external derivation |
| DV-19 | Hand chain from the regularised component identities to `qddot = -kappa q/abs(q)^3+P` (time change, division by `abs(q)^2`, the `q''=(q.qdot)qdot+abs(q)^2 qddot` decomposition) | multi-step derivation with time-change conventions, not one checked elementary step. VS-17 to VS-20 keep only the component identities |
| DV-20 | Form 2 validated enclosure ("run Part C on this field") and the sigma or direct lower bounds for the far gaps | rests on DV-01 to DV-08 |
| DV-21 | Spatial KS equations with the third body, and the KS bilinear sign pattern | named sorry `spatial_ks_equations_with_third_body`; not written, not checked |
| DV-22 | "Form 1 works in `R^3` verbatim" | structural transfer not checked. The coordinate-free rows apply in any dimension, but the analytic parts are DV-01 to DV-08 |
| DV-23 | Transfer across a change of close pair via `s2-jacobi-change-map`, including re-taking a square root in Form 2 | sibling S2 leaf, non-strict and a read join; not proved here |
| DV-24 | Efficiency remark `h ~ r^(3/2)`, no bound on `N` or cost, semi-decision reading | not part of the implication; a scope and cost statement with no uniform constant |
| DV-25 | That (HYP) holds, and that the actual crossing is transversal | the inputs of the claim, not outputs. A search is a semi-decision, not a proof of them |
| DV-26 | Notes 37-b-transit, 89-b-binary-clock, `settled_by.chem.py`, `three_body_ellipsoid.chem.py`, and textbook Levi-Civita and KS | not read, or read only in headers, and the child says nothing rests on them. Cited sources |
| DV-27 | `A06`, `A15`, wave-integral composition, numerical or float evidence | ineligible by the round rule. `A15` and wave-integral composition do not occur; `A06` would be needed only for DV-13; no float result is used |
| DV-28 | "The width of `D` in each position variable is at most `eta/4` for `h <= eta/(16*M)`" as stated | also needs the width of `B` and the `4*M*h` term. VS-06 keeps only `4*M*h <= eta/4`; the `delta` term is in DV-08 |
| DV-29 | "The uniform steps satisfy (C5) once `h` is small; the adaptive loop is at least as fine" | comparison of algorithms and limits, external analysis |
| DV-30 | Testing `c0`, `c1`, `c2` in each box as a sanity check | per-box numerical or interval checks, not a proof step |

## What this does and does not do

This file isolates 23 eligible elementary obligations. It does not prove `s2-validated-segment-floor`
and does not close S2. The three named sorries remain open: the Gronwall width estimate (DV-08),
the interval-Newton exit enclosure (DV-09), and the spatial KS system (DV-21). Parts C, D, E and G
are carried in DROPPED, unweakened. The eligible rows are the finite algebra, order, substitution
and quotient facts that a proof program could check; they are not the analytic proof the child
states by hand. No existing file was edited and no chemlean program was written for this
extraction.
