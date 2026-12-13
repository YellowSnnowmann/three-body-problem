# r3-k6-herman-flux-zero-slice: flux zero on the band, and neither (A) nor (B) is the reason

Round 3 leaf. It serves hypothesis (b) of
[r2-g4-stokes-intersection](r2-g4-stokes-intersection.md) and J3 of
[h42-area-density-and-crossing](h42-area-density-and-crossing.md). Kind: new-math.
Program: [r3-k6-herman-flux-zero-slice.chem.py](r3-k6-herman-flux-zero-slice.chem.py).

**Verdict: proved-conditional, with a corrected statement.** Flux zero (w = 0) holds on the
band for p <= p0(d). Two independent proofs are given. Both rest on named joins that are read
or quoted, not derived. The question as posed ("does (A) or (B) suffice") is ill-posed in two
places.

1. **(B) is ill-posed.** The re-rotation angle psi is circle-valued and smooth on U. It is
   continuous across the band, always. The question is not continuity. It is whether psi o gamma
   has a continuous *real lift* on the closed loop gamma, that is, w = 0. So (B) as worded is
   true and does not give w = 0. The corrected (B) is "w = 0", which is the claim.
2. **(A) is about a different function, and does not imply w = 0.** (A) is a sign statement on
   d/dt of the lifted increment of lambda (the first component of the map). w is the degree of
   psi (the second angle, about L) along lambda at fixed t. No formula in the chain ties
   them. Section 5 gives the abstract twist map with flux, so "single-signed twist implies flux
   zero" is false as an implication between those two data. What (A) does give is the
   *quantitative* form: a lower bound |dr/dt| >= mu p^(-3). That bounds the area density
   from above (section 3), and that is where (A) enters the proof below.
3. **Proof 1 (new, quantisation).** The flux is an integer multiple of 2 pi |l|, with
   |l| = rho sqrt(K)/p, and it is also an area of order p^5. For small p the area is below
   one quantum, so the integer is 0. This needs (A) in the quantitative form and the C^0
   smallness of phi. It does not need hypothesis (C). It does use J6 of h42-area-density (= join CH below), which is quoted, not rechecked.
4. **Proof 2 (homotopy, from r2-g4-exactness-period-join Claim 5).** w = 0 whenever the
   orbit segments from one loop keep the slice vector nonzero in perpendicular part, that is,
   hypothesis (C). Quoted from the sibling leaf, re-read here.

What is **not** shown: every join in the next section. The proof is a reduction to them.

## Joins by reading, and sources

Status: **read** means opened and followed in this worktree. **quoted** means repeated from
another file; nothing here checks it.

- **Defect identity** Phi*theta - theta = dW - |l| d psi on U (h42-exact-reduced-return
  section 1 to 5; r2-g4-exactness-period-join Claim 4, whose proof of the circle-valued form I
  re-read): **read.** It inherits J1 (units, note 95), J2 (averaging map symplectic and
  commuting with rotation, note 183 section 1), J4 (|l| = |L| fixed nonzero), J5 (return time
  smooth and transverse, note 184 section 3): **quoted.**
- **Area density.** On M over the working band, omega|_M = 2 pi p^2 (1+e) dt ^ dlambda with
  |e| <= p^m (h42-area-density Lemma (A), joins J1, J2, J4 of that leaf): **read, joins
  quoted.** I use e > -1 only.
- **Chart bounds on the graph (join CH).** In the chart (lambda, r) of note 184 section 4,
  the map of M is (lambda + gamma0 + r, r + phi) on |r| <= 2, with |phi| <= 1/4 (C^0 only)
  and |dr/dt| >= mu p^(-3) with mu > 0 and dr/dt of one sign (this is (A), quantitative). This is
  J6 of h42-area-density: **read, quoted from note 184, not rechecked.** Note 184 section 3
  and the last display of its frequency estimate: **read**: p^3 omega -> Omega0(t) =
  K (rho/(2t))^(3/2) in C^8, so |Omega0'(t)| = (3/2) K (rho/2)^(3/2) t^(-5/2) >= (3/2) K
  (rho/2)^(3/2) (5d)^(-5/2) on 2d <= t <= 5d. That gives a valid mu for fixed d, as a
  limit statement. The step from the limit to the actual map at small p is the quoted C^8 estimate.
- **|L| = rho sqrt(K)/p** (r2-g3-slice-not-parallel, section 1): **read.**
- **U contains the strip |r| <= 1/4 of M**, and F = Phi there (join (B) of
  r2-g3-exact-return-on-graph-loops): **read, quoted.**
- **Hypothesis (C)** (|c| <= 1/2 along every segment from the band), used only in Proof 2:
  **quoted** from r2-g3-slice-not-parallel-to-L-along-segments, head read, proof body not.
- **Textbook, from memory, not looked up:** Stokes for regions with C^1 Jordan boundary;
  Jordan curve theorem on the annulus (sphere minus two points); homotopy invariance of the
  winding number.
- **Arnold-Kozlov-Neishtadt, Neishtadt: not read.** Nothing here rests on them.
- **Herman: not touched.** This leaf proves one hypothesis of its application.
- No float run is used.

Notation: M is the invariant graph z = h(lambda, t) in the section S, and C a graph circle
{lambda in T, t fixed}. F = Phi|M. theta = alpha|S. c(F; C) = int_{F(C)} theta - int_C theta.

## 1. The statement, corrected

Task wording: for every closed loop gamma in a slice {lambda circle, fixed t, z = h}, the
integral of Phi*theta - theta over gamma is zero.

Corrections.

1. **Loops are essential loops of M in U**, not loops "in a slice" with other z. The
   slice {fixed t} is the graph circle C. Any essential loop of M in the strip gives the same
   number (flux, section 2), so the statement for one C suffices.
2. **"Winding of the angle" means the degree of psi o gamma : S^1 -> R/2 pi Z.** It
   is an integer for every loop, whatever the twist.
3. **Both (A) and (B) are replaced** by the two hypotheses of Proofs 1 and 2 (sections 3, 4).

**Theorem.** Assume the joins above and p <= p0(d). Then c(F; C) = 0 for every simple
closed essential C^1 curve C in the strip |r| <= 1/4 of M, and the winding number w of psi o C
is 0. Proof 1 gives this if p^6 (1+e) < 2 mu rho sqrt(K). Proof 2 gives it if (C) holds.

## 2. The flux is the winding, and is an integer multiple of 2 pi |l|

From the defect identity: Phi*theta - theta = dW - |l| d psi on U, with W single valued
and psi circle valued. For a loop C in U the period of dW is 0 and that of dpsi is
2 pi w(C). So

    c(F; C) = -2 pi |l| w(C),      w(C) an integer.                     (1)

(r2-g4-exactness-period-join Claim 4(ii), re-read; checked there and by the program of this
leaf only as algebra.) Because Phi preserves omega (Claim 4(i)) and U is an annulus in M, c does
not depend on the essential loop C (Claim 1 of that leaf, de Rham). I use (1) only for one C.

## 3. Proof 1: the flux is smaller than one quantum

Let C = {r = 0} in the chart (a graph circle of M). F(C) is a simple closed C^1 curve
(F is an embedding of the strip), homotopic to C in the annulus (CH = J6 of h42-area, first
coordinate lambda + gamma0 + r has a single valued lift). It lies in |r| <= |phi| <= 1/4.

**Step 1 (Jordan).** The annulus T x (-2, 2) minus a simple essential closed curve has two
components. Call "lower" the one that contains the bottom end. Let D_C, D_F be the lower
regions of C and of F(C). Both contain {r < -1/4} and lie in {r < 1/4}.
(`a_simple_essential_curve_cuts_the_annulus_into_two_pieces`, sorry: textbook.)

**Step 2 (Stokes).** With the orientation by growing lambda, the boundary of the lower region
is the curve minus the bottom circle B0 = {r = -2}. Thus

    int_C theta  = int_{D_C} omega|_M + int_{B0} theta,
    int_{F(C)} theta = int_{D_F} omega|_M + int_{B0} theta

(up to a global sign fixed by the convention; the same for both). Subtract: the B0 terms
cancel, and

    c(F; C) = +- ( int_{D_F} omega|_M - int_{D_C} omega|_M ),

an integral over the symmetric difference D_F Delta D_C with sign +1 on D_F minus D_C and
-1 on D_C minus D_F. (`stokes_on_the_difference...`, sorry: textbook. The regions have
C^1 boundary.) The theta used is theta = alpha|S restricted to M, with d(theta|M) = omega|M.
That needs M in the domain N of the slice chart. It is in U.

**Step 3 (area).** The symmetric difference lies in |r| <= 1/4: a strip of width 1/2 and
length 1 in lambda, area 1/2 in (lambda, r).
(`the_symmetric_difference_of_the_two_lower_regions_lies_in_a_strip_of_area_half`, checked.)

**Step 4 (density in the chart).** omega|_M = 2 pi p^2 (1+e) dt ^ dlambda. At fixed lambda,
dt = (dt/dr) dr, so omega|_M = a dr ^ dlambda (up to orientation) with

    |a| = 2 pi p^2 (1+e)/|dr/dt| <= 2 pi p^5 (1+e)/mu.

This uses (A) in the quantitative form of join CH. It is the one place the twist enters.
Hence

    |c(F; C)| <= (1/2) sup|a| <= pi p^5 (1+e)/mu =: A/2.                  (2)

**Step 5 (quantum).** |l| = rho sqrt(K)/p. Put s = rho sqrt(K) > 0. By (1) and (2), with
aw = |w|:

    2 pi (s/p) aw <= pi p^5 (1+e)/mu.

If p^6 (1+e) < 2 mu s, then pi p^5 (1+e)/mu < 2 pi s/p, so aw < 1.
(`the_absolute_winding_is_below_one_when_the_flux_is_below_the_quantum`,
`the_size_condition_gives_area_bound_below_two_pi_l`, both checked.) w is an integer, so
w = 0, and by (1) c(F; C) = 0. QED, modulo the joins.

The condition p^6 (1+e) < 2 mu s is a fixed power of p against constants that depend on
d (mu grows as d decreases), so it holds for p <= p0(d). It is a **limit-type** statement:
the numbers mu, |phi| <= 1/4 come from the C^8 and C^4 estimates of note 184, which are
quoted. Units: the quantum 2 pi |l| and the density 2 pi p^2 both come from the same omega
(alpha(X_J) = J = |l|, and omega = dI ^ dl + omega_w). A constant factor in omega scales both
sides of (2) alike. This is the J1 unit join of h42, read there and not rechecked. Only
the powers p^6 versus p^0 matter, so a constant mismatch would not change the conclusion for
small p.

**Remark.** The proof uses no property of the orbit segments, no condition on the slice
vector g, and not hypothesis (C). It does rest on J6 (= CH). That is the reason it is worth having: the quantitative twist and
the small C^0 size of phi already force flux zero. A *large* |phi| would not (the toy of
section 5 has flux epsilon, and epsilon can be a quantum).

Review note (adversarial check): the argument also rests on the units join J1. The quantum 2 pi |l| ~ p^-1 and the density 2 pi p^2 dt ^ dlambda (lambda 1-periodic) must be in the same units of omega. Total area of M over the band is only O(p^2), so the conclusion is entirely a statement about that unit join, not about twist. A power mismatch would change it; a constant would not. Unchecked.

## 4. Proof 2: the homotopy (from the sibling leaf)

Let C be a loop of U. Suppose for every x on C the whole orbit segment {phi^s x : 0 <= s <= tau(x)}
lies in the domain D of theta_g (the perpendicular part of g to L is nonzero). Then
H(x, u) = theta_g(phi^{u tau(x)} x), u in [0, 1], is a continuous map C x [0,1] -> R/2 pi Z
from the constant 0 (at u = 0, x in N) to psi o C (at u = 1). A circle-to-circle map homotopic to a
constant has degree 0. So w = 0 and c = 0. This is Claim 5 of
[r2-g4-exactness-period-join](r2-g4-exactness-period-join.md), **re-read**. On the real map
the hypothesis is (C): |c| <= 1/2 < 1 along the segments, **quoted**. Its proof is in
r2-g3-slice-not-parallel...; I read its head, not its body.

So Proof 2 needs (C) on one loop. Proof 1 needs the chart bounds on M. Neither uses the
other. If both joins are true, the two proofs agree, as they must.

**Which of (A), (B) is closer to this.** (B) in the form "angle continuous across the
band" is the *segment* continuity of Proof 2: continuity in u of theta_g along the flow. That is
the correct reading of (B), and it is not automatic: it fails exactly when a segment meets
{g perpendicular = 0}. So the true statement is: **(B') the angle theta_g is defined, hence
continuous, along every orbit segment from one loop C implies w = 0** (Proof 2). It is
sufficient, not necessary (Proof 1 does not use it). (A) is sufficient only together with a
small C^0 bound on phi (Proof 1).

## 5. Why (A) alone does not give w = 0 (the toy)

Let F(lambda, r) = (lambda + gamma + r, r + epsilon), alpha = r dlambda, omega = dr ^ dlambda
(as in section 6 of r2-g4-exactness-period-join, `a_shear_with_constant_shift...`
there). The lifted increment gamma + r has d/dr = 1 > 0, so (A) holds. The flux is epsilon and
there is no invariant circle. If epsilon = 2 pi |l|, this is exactly one quantum,
c = -2 pi |l| w with w = -1, so (A) is compatible with w != 0. This is an abstract map, not a
proof that the real return can have w != 0. In this toy |phi| = epsilon is not small in the chart
units, so Proof 1's step 5 does not apply. This is the whole point: the C^0 size of phi
carries the argument, not the sign of the twist.
(`a_twist_map_with_unit_flux_has_no_zero_flux...`, checked: the arithmetic only.)

## 6. What is shown, and what is not

Shown by hand or by program, from the joins:

1. c = -2 pi |l| w, w integer (section 2, from the sibling leaf, re-read).
2. Proof 1: |c| <= A/2 and A/2 < 2 pi |l| give w = 0 (section 3).
3. Proof 2: w = 0 from the homotopy under (C) (section 4).
4. (A) alone does not imply w = 0; (B) as worded is vacuous; the corrected forms are
   named (sections 1, 4, 5).

Not shown (hand joins, none checked by a program):

- J1, J2, J4, J5 of h42-exact-reduced-return (units, averaging map, return time).
- J1, J2, J4 of h42-area-density: the density 2 pi p^2 (1+e) dt ^ dlambda.
- CH: |phi| <= 1/4 and dr/dt >= mu p^(-3) on the working band for p <= p0(d). Note
  184 states these as limits; I did not recheck them.
- U contains the strip |r| <= 1/4 and F = Phi on it.
- Hypothesis (C), for Proof 2 only.
- Textbook: Stokes with C^1 Jordan boundary; Jordan on the annulus; winding number
  homotopy invariance.
- That an integer of absolute value below one is zero (no integer sort in chemlean).
- Orientation and sign conventions. Zero versus nonzero does not depend on them.

**Sorries in the program (named, two):**

1. `stokes_on_the_difference_of_two_lower_regions_gives_the_flux_as_an_area_integral`.
2. `a_simple_essential_curve_cuts_the_annulus_into_two_pieces`.

Not run: ruff, the full suite, `--sorries` on `general_theorem.chem.py` (this leaf is not
linked from it).

## 7. Checks run

    uv run chemlean three_bodies/leaves/r3-k6-herman-flux-zero-slice.chem.py
    uv run chemlean --sorries three_bodies/leaves/r3-k6-herman-flux-zero-slice.chem.py

Result: no false claim. "not finished (6 theorems; resting 2 on sorry, 4 on assumptions)".
The two sorries are the textbook facts of section 6. Everything else is scalar algebra:
the quantum comparison, the size condition, the strip area, and the toy with epsilon.

## 8. Consequence for the Herman chain

Hypothesis (b) of the Stokes step, flux zero, is reduced to the chart bounds CH and the
units join J1. It no longer needs the slice bound (C) as a *necessary* join, although (C)
gives a second route. The remaining risk of the Herman step is then in CH (|phi| small, twist
lower bound), which note 184 states as limits and which the sibling leaves quote.
