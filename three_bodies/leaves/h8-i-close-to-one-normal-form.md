# h8-i-close-to-one-normal-form: repaired H-I-close-to-one micro-implication

Shared join **H-I-close-to-one**. This is a new repair of
[h7-shared-1-h-i-close-to-one-a1](h7-shared-1-h-i-close-to-one-a1.md), not an edit of that attempt.
Program: [h8-i-close-to-one-normal-form.chem.py](h8-i-close-to-one-normal-form.chem.py).

**Joins made by reading (no program checks these).** The physical and normal-form source identities
below, their separate band and geometry packages, the vector triangle/Cauchy steps in the two tide
bounds, and contraction of each inner-longitude mean. These are explicit antecedents or hand steps of
this micro-implication, not its conclusion. The normal-form route does not import a physical tide or
band estimate. Section H lists every such join.

**Status: sound-with-fixes; `strict_closed = false` after independent Sonnet review.** The scalar
packages are sound, but this is not a strict proof of the consumer obligation. The reviewer found
that note 183's finite-order changed action is not identified with note 185's consumer action; the
note 185 identity and its two remainder bounds must be used directly or the identification proved.
The vector tide steps, mean contraction, and prose package composition remain unproved hand joins.
The normal-form geometry must also hold uniformly over the inner-longitude averaging fibre. The 16
chemlean theorems pass with no sorry, and ruff/format pass, but they assume the scalar consequences
of those hand steps. This file does not discharge the consumer's quantitative `E-identity`, or its
`J-far`, `J-traverse`, or `J-conj` obligations.

## 1. What the independent verdict requires

The a1 verdict is `sound-with-fixes; strict_closed=false`. It identifies three defects. Its `(H4)`
uses physical `B,q,Y` estimates for changed normal-form terms; its `r <= R/2` hypothesis is not derived
by its threshold; and it calls the consumer's `E-identity` the exact normal-form rearrangement.
This repair makes the following changes, without weakening SJ7.

1. Physical data are `B_p,q_p,Y_p,I_phys,Psi_p`; normal-form data are `B_n,q_n,Y_n,I,Psi_n`. No
   equality or estimate between the two coordinate systems is assumed.
2. The normal-form identity has its own band, geometry, tide bound, and remainder bounds.
3. Each route has its own `p_geom = sqrt(c/(2*rmax))` in its threshold. This derives `r <= R/2`; that
   inequality is not an additional hidden regime assumption.
4. The consumer's `E-identity` is described as the quantitative estimate (E) in section 7. It is not
   identified with the exact normal-form identity here and is not discharged.
5. Both actions retain their reciprocal bounds, `4*constant*p^2` bounds, and `1/20` bounds. `I_inf`
   retains both forms. All thresholds remain independent of the shrinking band width `d`.

## 2. Common definitions

Use note 95 section 1 units. Fix `alpha,beta,lambda,rho > 0` with `alpha + beta = 1`. The total energy
`E` and small parameter `p > 0` are common to the two routes. Also fix

    eta > 0,
    0 < b0_p <= b1_p,   c_p,rmax_p > 0,
    0 < b0_n <= b1_n,   c_n,rmax_n > 0,
    dM,cn >= 0.

All are independent of `p` and of the shrinking band width `d`. The two lower band constants are kept
for the original fixed-band statements, although only the upper constants enter the reciprocal sums.
Define

    Lambda_p = 18 alpha beta lambda rmax_p / c_p^2,
    Lambda_n = 18 alpha beta lambda rmax_n / c_n^2,
    K_phys   = eta + rho b1_p + Lambda_p,
    K_nf     = eta + rho b1_n + Lambda_n + dM + cn.

The scalar and geometry thresholds are

    p_scalar(K) = 1/(1 + 80 K),
    p_geom_p    = sqrt(c_p/(2 rmax_p)),
    p_geom_n    = sqrt(c_n/(2 rmax_n)),
    p_phys      = min(p_scalar(K_phys), p_geom_p),
    p_nf        = min(p_scalar(K_nf), p_geom_n),
    p_inf       = p_scalar(eta),
    p0          = min(p_phys, p_nf, p_inf).

Each scalar threshold is at most one, so every route also has `0 < p <= 1`. Both geometry thresholds
are included in `p0` and in the threshold of the route that uses them. `p_inf` needs no geometry.

## 3. The two separate antecedent packages

**(P) Physical package.** Let `q_p,u_p,Y_p,V_p` be physical Jacobi data, with
`r_p = |q_p|`, `R_p = |Y_p|`, and

    B_p   = |V_p|^2/2 - K/R_p,
    Psi_p = lambda[alpha/|Y_p + beta q_p| + beta/|Y_p - alpha q_p| - 1/R_p].

On an elliptic inner orbit let `I_phys > 0` be its physical action, with exact Kepler energy
`eps_p = -1/(2 I_phys^2)`. Note 95 gives exactly

    E = -1/(2 I_phys^2) + rho B_p - Psi_p.                                      (P-energy)

Assume

    |E + 1/2| <= eta p^2,
    0 < b0_p <= -B_p/p^2 <= b1_p,
    r_p <= rmax_p,                 R_p p^2 >= c_p,
    0 < p <= p_phys.

**(N) Normal-form package.** In the coordinates of the normal-form identity, write
`q_n,Y_n`, `r_n = |q_n|`, `R_n = |Y_n|`, normal-form outer energy `B_n`, changed action `I > 0`, and
the tide expressed in those coordinates,

    Psi_n = lambda[alpha/|Y_n + beta q_n| + beta/|Y_n - alpha q_n| - 1/R_n].

Let `<Psi_n>` be its inner-longitude mean. Assume

    E = -1/(2 I^2) + rho B_n - <Psi_n> + p^12 D + R_nf,                         (N-energy)
    |D| <= dM,                    |R_nf| <= cn p^4,
    |E + 1/2| <= eta p^2,
    0 < b0_n <= -B_n/p^2 <= b1_n,
    r_n <= rmax_n,                 R_n p^2 >= c_n,
    0 < p <= p_nf.

This is the note 183 (1) form with `n = 4`, with every object named in its own coordinates. It is a
premise of the micro-implication. It is not the consumer's quantitative estimate (E).

**(I) Infinity package.** Independently of either band, let `I_inf > 0` satisfy

    -1/(2 I_inf^2) = E,            |E + 1/2| <= eta p^2,
    0 < p <= p_inf.

This is the positive action `I_inf = (-2E)^(-1/2)` of note 185 section 1. The energy bound and threshold
make `E < 0`, so this square root is on the stated real branch.

## 4. Geometry is derived, not added

The following argument is applied twice, once with subscript `p` and once with subscript `n`. From
`r <= rmax`, `R p^2 >= c > 0`, and

    p^2 <= p_geom^2 = c/(2 rmax),

we obtain

    r/R <= rmax p^2/c <= 1/2,                 hence r <= R/2.                    (G)

Program theorems `the_physical_geometric_threshold_derives_the_tide_geometry` and
`the_normal_form_geometric_threshold_derives_the_tide_geometry` check the two instances. The square
root itself is only the positive threshold whose square is `c/(2rmax)`; no numerical root is used.

## 5. The two tide bounds, independently

Again apply this argument separately to `(q_p,Y_p)` and `(q_n,Y_n)`, with their own `r,R,c,rmax`.
Put `d_+ = |Y + beta q|` and `d_- = |Y - alpha q|`. By (G), both are at least `R/2`. The exact
difference of squares and Cauchy's inequality give

    |R - d_+| <= (4 beta + beta^2) r,
    |R - d_-| <= (4 alpha + alpha^2) r.

The full intermediate inequalities are exactly those in a1 section B: use
`|Y.q| <= Rr`, `R + d_+- >= 3R/2`, and `r/R <= 1/2`. Therefore

    |1/d_+ - 1/R| <= (8 beta + 2 beta^2) r/R^2,
    |1/d_- - 1/R| <= (8 alpha + 2 alpha^2) r/R^2.

Since `alpha + beta = 1`, the weighted sum has size at most `18 alpha beta r/R^2`. With
`r <= rmax` and `Rp^2 >= c`, and then `0 < p <= 1`,

    |Psi| <= 18 alpha beta lambda rmax p^4/c^2 = Lambda p^4 <= Lambda p^2.        (T)

The physical instance is `|Psi_p| <= Lambda_p p^2`. The normal-form instance is
`|Psi_n| <= Lambda_n p^2`, and averaging over the inner longitude gives
`|<Psi_n>| <= Lambda_n p^2`. No physical estimate is used in the normal-form instance.

The program checks the scalar inverse-distance step and the full weighted-sum/radius/power assembly
for each route. The vector inequalities and mean contraction are the explicitly listed hand joins.

## 6. SJ7 with both forms preserved

**(Changed action.)** Exact rearrangement of (N-energy) gives

    1/(2 I^2) - 1/2 = -(E+1/2) + rho B_n - <Psi_n> + p^12 D + R_nf.

For `0 < p <= 1`, `|p^12D| <= dM p^2` and `|R_nf| <= cn p^2`. The five-term sum therefore gives

    |1/(2 I^2) - 1/2| <= K_nf p^2,
    |I - 1| <= 4 K_nf p^2,        |I - 1| <= 1/39 < 1/20,

for every `0 < p <= p_nf`. This uses only package (N).

**(Physical action.)** Exact rearrangement of (P-energy) and the physical tide bound give

    |1/(2 I_phys^2) - 1/2| <= K_phys p^2,
    |I_phys - 1| <= 4 K_phys p^2, |I_phys - 1| <= 1/39 < 1/20,

for every `0 < p <= p_phys`. This uses only package (P), and no normal-form remainder or coordinate
change.

**(Action at infinity.)** From package (I),

    1/(2 I_inf^2) - 1/2 = -(E+1/2),
    |1/(2 I_inf^2) - 1/2| <= eta p^2,
    |I_inf - 1| <= 4 eta p^2,      |I_inf - 1| <= 1/39 < 1/20,

for every `0 < p <= p_inf`.

The scalar reason is uniform. If `y > 0` and `|1/(2y^2)-1/2| <= eps`, then
`|y^2-1| <= 2eps/(1-2eps)` and `|y-1| <= |y^2-1|`. For `eps <= 1/80` the last bound is at most
`1/39 < 1/20`; for `eps <= 1/4` it is at most `4eps`. Each `p_scalar(K)` gives
`Kp^2 <= Kp <= 1/80`, hence both conclusions. There is no endpoint exception.

**(Same threshold, and no band-width dependence.)** For every `0 < p <= p0`, all three pairs of
conclusions hold simultaneously. The constants and thresholds depend only on the masses and the fixed
constants in section 2. None depends on `d`; no hypothesis or conclusion relates `p` to `d`. The
original SJ7 `O(p^2)`, `1/20`, common-threshold, and band-width-independence claims are preserved.

## 7. Consumer boundary

The consumer [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) uses
`t = (I-I_inf)/p^2`, `D = gt`, and `g = (I+I_inf)/(2I^2 I_inf^2)`. The changed-action and infinity
conclusions supply exactly the two `1/20` hypotheses of its factor bound and its quoted
`I = 1 + O(p^2)` statement, on the explicit packages above.

Its named input `E-identity` is instead the **quantitative estimate**

    D(t) = -rho B_phys/p^2 + e,       |e| <= A xi^3,
    A = C p^4,                       C free of d.                               (E)

This requires the coordinate-change and remainder estimates assembled in its section 2. It is not the
exact algebraic rearrangement (N-energy), and this leaf neither proves nor claims to discharge it.
`J-far`, `J-traverse`, and `J-conj` likewise remain with the consumer.

## 8. Hand joins and exact residuals

1. **Source premises.** (P-energy) is note 95's exact physical energy identity with the elliptic
   Kepler definition of `I_phys`. (N-energy), its coefficient bound, and its `O(p^4)` remainder are
   the note 183 (1) normal-form premise, with the tide read in the normal-form coordinates named
   above. These are antecedents, not conclusions discharged here.
2. **Regime premises.** The two bands and two compact geometry packages are separately stated. No
   assertion that one follows from the other is made. Deriving either from a counterexample or a
   coordinate-change estimate remains outside this micro-implication.
3. **Vector tide steps.** The lower bounds `d_+- >= R/2`, Cauchy's inequality `|Y.q| <= Rr`, and the
   difference-of-squares estimates in section 5 are hand geometry. Chemlean checks their scalar
   consequences, not these vector assertions.
4. **Mean contraction.** `|<Psi_n>| <= sup|Psi_n|` is a hand join. No claim is made that a physical
   mean or physical tide estimate can replace it.
5. **Scalar composition.** Instantiating the generic scalar and sum theorems with `K_phys`, `K_nf`,
   and `eta` is recorded in the text. Chemlean checks each generic implication; it does not check the
   prose package composition automatically.
6. **Consumer composition.** Matching the consumer's changed `I,I_inf` to package (N)/(I) is a hand
   name join. The quantitative (E) is deliberately not joined to (N-energy).

No further residual is hidden in an `O` symbol: all such forms above have the displayed constants and
thresholds. No float run is used.

## 9. Sources actually read

* [a1 markdown and program](h7-shared-1-h-i-close-to-one-a1.md), including its embedded independent
  verdict: **read in full**. The verdict is also recorded in
  [SHARED-JOIN-AUDIT.md](SHARED-JOIN-AUDIT.md), whose H-I entry was **read**.
* [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) and its program:
  **read in full**. Used for the exact consumer action names and the quantitative meaning of (E).
* [Note 95](../notes/95-b-forced-pair.md) section 1: **read**. Used for physical energy and tide
  definitions.
* [Note 183](../notes/183-b-polar-torque.md) sections 1 and 2: **read**. Used for the fixed band,
  `I = 1 + O(p^2)`, and normal form (1). Its averaging proof is not re-derived.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 and 2: **read**. Used for changed-coordinate
  terminology, `I_inf`, and compact geometry. Its quantitative (2) is not claimed here.
* [a2](h7-shared-1-h-i-close-to-one-a2.md) and its program: **read in full** as later context only.
  This repair returns to a1's exact-algebra tide and corrects the threshold/package issues directly.
* Chemlean `docs/specs/language.md` and `docs/specs/every-case.md`: **read** before writing the program.
* Note 52: **not read**. Nothing beyond the cited normal-form premise rests on it.

No outside paper. No numerical evidence is offered as proof.

## 10. Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h8-i-close-to-one-normal-form.chem.py
    uv run chemlean --sorries three_bodies/leaves/h8-i-close-to-one-normal-form.chem.py
    uv run ruff check three_bodies/leaves/h8-i-close-to-one-normal-form.chem.py
    uv run ruff format --check three_bodies/leaves/h8-i-close-to-one-normal-form.chem.py
    uv run chemlean --sorries three_bodies/general_theorem.chem.py

The two h8 chemlean commands each exit `0` and print

    separate physical and normal-form routes give both O(p^2) and 1/20 bounds
    three_bodies/leaves/h8-i-close-to-one-normal-form.chem.py: ok (16 theorems; resting 16 on assumptions)

`--sorries` lists no sorry. The assumptions are exactly the displayed `given(...)` antecedents; there
is no open reduction. Ruff prints `All checks passed!`, and format check prints
`1 file already formatted`. The general-theorem command exits `0` and reports
`not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`. Its only listed sorry is
`what_is_left_is_open` at line 328, the original open decision problem; this leaf adds no entry.
Only the two h8 files are created by this pass. No old attempt, chemlean source, consumer, or registry
file is altered.
