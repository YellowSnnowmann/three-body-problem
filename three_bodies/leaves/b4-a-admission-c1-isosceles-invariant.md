# b4-a-admission-c1-isosceles-invariant

Node A (initial membership), residual **a-admission-r18**: the equal-mass isosceles subspace of
core `c1-drift`, strategy B. It supplies the admission step of node A in `LEAF_B.md`.

Status: **proved, with corrections.** Every step is shown: the algebraic core is machine
checked *as an identity for all data* (section 6), and the analytic steps (Picard-Lindelof,
continuation, the lift) are hand proofs in sections 3 and 5. An independent sound check has been
run (verdict `sound-with-fixes`); it found two further defects, and the files now carry both
corrections, recorded in section 0 (the centre-of-mass condition is part of the definition;
Proposition 4.1's proof now covers `h < 0`). `strict_closed = false` remains because three joins
are made by reading (J-launch, J-polar, J-equivalence), each used only in a limitation or interface
sentence, never as a premise of Theorems 1 to 5; the tree rule's own recheck is still outstanding.
The lemma has three clauses that are false as written and one that needs a hypothesis; the
corrected statements are Theorems 1 to 5. This file supersedes the earlier
`b4-a-admission-c1-isosceles-invariant.md` and corrects two of its numbers (section 0).

Program: `b4-a-admission-c1-isosceles-invariant.chem.py`. `uv run chemlean` reports
**`ok (21 theorems)`**, `--sorries` lists **no `sorry`**, and `ruff check` / `ruff format --check`
pass. The program checks the algebraic identities for all data (exact polynomial arithmetic, no
sampling) and the arithmetic instances. It checks no dynamics; the dynamical statements are hand
proofs here.

## 0. What changed from the earlier version

The earlier version had the right shape but two real defects and left the algebraic identities as
sample checks. This version fixes both and closes the identity gap.

1. **Unit/scaling error in the Hill floor (fixed).** The earlier file wrote the energy as
   `K = E/(2m)` (physical reduced units) and then used the constants `varpi^2 = 4 ell^2/(G m)` and
   `A_1 = 1 + 4/alpha`, which belong to the *dimensionless* Hamiltonian
   `H~ = K/c^2`, `c^2 = G m/4`. The two agree only when `G m = 4`; as written the inequality
   `V >= varpi^2/(2r^2) - A_1/r` is false in general (take `G m = 1`, large `ell`). Section 5
   states the floor in physical units with the correct `C = G m/4 + G m3`, and gives the
   dimensionless form to compare with c1-b1.
2. **The reduced identities are now identities, not samples (fixed).** Section 6 machine checks,
   for all `(x,y,z)` (and for the equivariance, all configurations), that the reduced
   accelerations, the gap squares, Lagrange's identity, the kinematic radial identity, and the
   `Sigma`-equivariance hold. The earlier file checked them at exact points only.
3. **Two further corrections from the independent sound check (fixed).** The definition of `I` in
   section 2 now includes the centre-of-mass and total-momentum conditions; without them the fixed
   set of `Sigma` is larger (any `q_3 = (0,0,w)`) and Theorem 1's parametrisation would not cover
   it. The proof of Proposition 4.1 now splits the `h >= 0` and `h < 0` branches: for `h < 0` the
   quadratic `h r^2 + C r - ell^2/2` opens down, so the earlier one-line argument (negative at
   `r = 0`, positive for large `r`) did not cover that branch. The program's
   `the_corrected_floor_and_momentum_bound` checks the `h < 0` instance `C = 5/4`, `ell = 1`,
   `h = -1/2`, roots `1/2` and `2`.

The corrections to the *lemma statement* (nearest pair, the phase-point image, the `ell != 0`
hypothesis) were found by the earlier file and are kept, sharpened, and re-proved here.

## 1. Sources, and joins made by reading

| Source | Status |
| --- | --- |
| `LEAF_B.md` (node A), `leaves/README.md`, `leaves/ROUND2.md`, `CONTINUE.md` | read |
| `leaves/CORE-c1-drift.md` (sections 1, 2B, 3 item 5, 4.3, 4.4, 5) | read |
| `leaves/B-NONH-AUDIT.md` section 2 (a-admission, r18) | read |
| [c1-b1-isosceles-subspace-invariant-and-rational](c1-b1-isosceles-subspace-invariant-and-rational.md) | **read in full** |
| [c1-b4-isosceles-section-map-and-twist-near-escape](c1-b4-isosceles-section-map-and-twist-near-escape.md) (header, status, joins) | read |
| `three_bodies/notes/107-b-handover-gate.md` (header and the far-body claim) | read |
| earlier `b4-a-admission-c1-isosceles-invariant.md` (the file this one supersedes) | **read in full** |
| Hu, Liu, Ou, Salomao, Yu, JEMS 2023, form (1.1) | **quoted only**, through c1-b1. Nothing rests on it. |
| Fermat's two-square theorem; Hasse-Minkowski for the conic `x^2+y^2=u z^2` | **standard, quoted, not read here.** Used only for the sufficiency in section 4; the admission itself never uses it. |
| `chemlean/docs/specs/language.md` | read |

Joins made by reading, which no program checks:

- **J-launch.** The repo's launch is an outward crossing of `R = S`, with the nearest pair and
  far body named at the crossing (`CORE-c1-drift` section 1, read). Note 107 fixes the identity of
  the far body up to the first hit (header read). The term is used only in section 7's phrasing;
  the exact inequality `3u < kappa^2 z^2` is proved instead and stands alone.
- **J-polar.** That this family is the polar configuration of subtree H (`CORE-c1-drift` 4.3,
  c1-b1 section 8, both read) is a reading. It is used only for the limitation in section 8; no H
  result is assumed.
- **J-equivalence.** That the reduced flow is meant to be c1's isosceles subflow is a reading of
  c1-b1 (read in full) and of the header and status of c1-b4 (read), not a theorem about the
  parent `what_is_left_is_open`.

Everything else is proved here. Picard-Lindelof is proved in section 3, not quoted. No float is
used. The only external theorem invoked at all is Fermat's two-square theorem, and only for the
sufficiency direction of the section 4 criterion, which the admission does not need.

## 2. Theorem 1: the family, and a decidable admission predicate

Units: `G > 0` rational; masses `m1 = m2 = m > 0`, `m3 > 0` rational. Put `alpha = m/m3` and
`kappa = 1 + 2 alpha`. Let `R = diag(-1,-1,1)`, rotation by `pi` about the z-axis. A start is
`(q_i, v_i)_{i=1,2,3}` in `Q^18`.

**Galilean normalisation.** Subtract the centre of mass and the total momentum divided by the
total mass. Both are rational linear maps, and they preserve the family below: the centre of mass
of a symmetric configuration lies on the axis, so `R c = c`. So assume `sum m_i q_i = 0` and
`sum m_i v_i = 0`.

**Definition (the isosceles family I).** Starts with `sum m_i q_i = 0` and `sum m_i v_i = 0`
(the Galilean normalisation above), `q_2 = R q_1`, `v_2 = R v_1`, and `q_3, v_3 in span(e_z)`.
The centre-of-mass condition is part of the definition: without it the fixed set of `Sigma` is
larger (any `q_3 = (0,0,w)`) and Theorem 1's parametrisation would not cover it.

**Theorem 1.** Membership in `I` is decided by a finite conjunction of rational linear equalities,
with no search. Every `x in I` has the form, for free rational data `(x,y,z,vx,vy,vz)` with
`u := x^2 + y^2 > 0`,

    q_1 = (x, y, z),    q_2 = (-x, -y, z),    q_3 = (0, 0, -2 alpha z),
    v_1 = (vx, vy, vz), v_2 = (-vx, -vy, vz), v_3 = (0, 0, -2 alpha vz).

All entries are rational, the centre of mass and total momentum vanish, and the map from the six
free rationals to `I` is injective. The condition `u > 0` is exactly the exclusion of the `{1,2}`
collision.

*Proof.* `R q_1 = (-x,-y,z)`. The centre of mass is `m(q_1+q_2) + m3 q_3 = (0,0,2mz) + m3 q_3`, so
`q_3 = (0,0,-2(m/m3)z)`. The velocity identity is the same. Conversely these formulas satisfy the
defining conditions. The six numbers determine the eighteen coordinates, so the map is injective.
Each condition is a polynomial equality with rational coefficients, so it is decided by rational
arithmetic. QED.

The program checks Theorem 1 at two exact starts, with zero centre of mass and momentum, and that
an off-axis body 3 fails the same test (`the_symmetric_start_is_rational_and_forced`,
`the_admission_predicate_is_a_finite_rational_equality_test`).

**The frontier, honestly.** Admission to this family is *algebraic*, hence decidable with a
witness and with no search and no separation step. This is the algebraic end of node A. For the
families whose membership is not algebraic (GMPS sets, floored sets, Zariski-dense starts) the
admission question is a separation question and stays open in the other leaves. Nothing here makes
those decidable; it pins one family where the answer is a finite rational test.

## 3. Theorem 2: invariance, with a proof of Picard-Lindelof

Let `Omega = {q in R^9 : |q_i - q_j| > 0 for i<j}` and let
`a_i(q) = G sum_{j != i} m_j (q_j - q_i)/|q_j - q_i|^3`.

**Claim 2.1 (equivariance).** If `m1 = m2`, then `a(Sigma q) = Sigma a(q)` on `Omega`, where
`Sigma(q_1,q_2,q_3) = (R q_2, R q_1, R q_3)`.

*Proof.* `R` is linear and orthogonal, so it preserves lengths. For the first body,
`a_1(Sigma q) = G m_2 R(q_1-q_2)/|q_1-q_2|^3 + G m_3 R(q_3-q_2)/|q_3-q_2|^3` after pulling `R`
out of each term (linearity and isometry; the distances are unchanged because
`|R q_1 - R q_2| = |q_1 - q_2|`). With `m_2 = m_1` the right side is `R a_2(q)`, the first slot of
`Sigma a(q)`. The second slot is the same with 1 and 2 swapped (again `m_1 = m_2`); the third is
`R a_3(q)` because the two equal bodies enter symmetrically. QED.

The program proves this **as an identity for all data** (section 6), not at samples: it clears the
distances `d_ij^3 = D_ij X_ij` (`X_ij^2 = D_ij`) and checks the difference is the zero polynomial
in the six free coordinates (body 3 placed at the origin by translation invariance, a hand gauge).
It also confirms the identity fails identically for `m1 != m2`, so the hypothesis is exactly what
is used.

*The gauge (hand).* For a constant `t in R^3` let `x + t` add `t` to every body. Then
`Sigma(x+t) = Sigma x + (Rt,Rt,Rt)` (linearity of `R`), and `a` is unchanged by adding the same
vector to all three bodies, so `a(Sigma(x+t)) = a(Sigma x)`; likewise `a(x+t) = a(x)`, so
`Sigma a(x+t) = Sigma a(x)`. Hence the identity at `x+t` is the identity at `x`. Every `x` is
`(x - q_3) + q_3`, and `x - q_3` has its third body at the origin, so checking the six-variable
family checks all configurations.

**Claim 2.2 (Picard-Lindelof, proved here).** For every `(q_0,v_0) in Omega x R^9` there is `T>0`
and a unique `C^2` curve `q:(-T,T) -> Omega` with `q(0)=q_0`, `q'(0)=v_0`, `q''=a(q)`; and two
solutions with equal data agree on the intersection of their intervals of existence.

*Proof.* (i) `a` is real-analytic on `Omega` (each component is rational with denominator a product
of the positive `|q_j-q_i|^3`). On a compact `K subset Omega` each gap is `>= d_K > 0` and `q` is
bounded, so the partial derivatives of `a` are bounded on `K`; by the mean value inequality `a` is
Lipschitz there with constant `L_K`.

(ii) First-order form `y' = Y(y)`, `y=(q,v)`, `Y=(v,a(q))`, locally Lipschitz. Fix `y_0=(q_0,v_0)`
and a closed ball `B_q` about `q_0` of radius `2 delta` inside `Omega`; let `M = sup|a|`, `L` the
Lipschitz constant on `B_q`. Choose `T>0` with `T|v_0| + T^2 M/2 <= delta` and `T^2 L/2 <= 1/2`. On
the complete ball `B = {q in C([-T,T],R^9) : |q(t)-q_0| <= delta}` define
`(Pq)(t) = q_0 + t v_0 + integral_0^t (t-s) a(q(s)) ds`. For `q in B`,
`|Pq(t)-q_0| <= T|v_0| + (T^2/2)M <= delta`, so `P: B -> B`; and
`|Pq-Pq'|(t) <= L integral_0^t (t-s)|q-q'| ds <= (T^2 L/2)|q-q'| <= (1/2)|q-q'|`, a contraction. By
Banach there is a unique fixed point, which is `C^2` and solves `q''=a(q)` with the data.

(iii) Global uniqueness on a common interval `[0,t_1]` with both solutions in a compact
`K subset Omega`, `L = L_K`: with `w = q_1-q_2`, `w(0)=w'(0)=0`, `w''=a(q_1)-a(q_2)`, and
`phi = |w|+|w'|`, one has `phi(t) <= (1+L) integral_0^t phi(s) ds`; Gronwall gives `phi = 0`. The
same on `[t_1,0]` by time reversal. QED.

**Theorem 2 (invariance).** Fix `m1 = m2`. If the data lie in `I` (are fixed by `Sigma`), the
maximal solution is fixed by `Sigma` at every time of its interval of existence. Hence `I` is
forward and backward invariant.

*Proof.* `Sigma` is a linear isometry preserving `Omega`. Let `q(t)` solve with `Sigma`-fixed data.
Then `y(t) = Sigma q(t)` satisfies `y'' = Sigma a(q) = a(Sigma q) = a(y)` by Claim 2.1, and
`(y,y')(0) = (q,q')(0)`. By Claim 2.2, `y = q` on the common interval; the intervals coincide
because `Sigma` is an isometry of the collision set. `Sigma q = q` means `q_2 = R q_1` and
`q_3 in span(e_z)`. QED.

**Continuation (proved).** If the maximal solution has finite right endpoint `T_*` and the extended
state stays in a compact subset of `Omega x R^9` on `[0,T_*)`, it extends past `T_*`. *Proof.* On a
compact set `|q'|` is bounded so `q` has a limit `q_*`; `v'=a(q)` is bounded so `v` has a limit
`v_*`; local existence at `(q_*,v_*)` continues the solution, contradicting maximality. QED.

## 4. Theorem 3: the reduced system and the rational phase point

Write body 1 as `(r cos th, r sin th, z)` with `r > 0`, body 2 as `(-r cos th, -r sin th, z)`,
body 3 as `(0,0,-2 alpha z)`. Then `d12 = 2r`, `d13 = d23 = s := sqrt(r^2 + kappa^2 z^2)`, and
`ell := r^2 th' = x vy - y vx` is conserved. The reduced equations are

    r'' = ell^2/r^3 - G m/(4 r^2) - G m3 r/s^3,
    z'' = -G m3 kappa z/s^3,     (th' = ell/r^2).

Conversely a `C^2` solution `(r,z)` with `r>0` and `th' = ell/r^2` lifts to a solution of the full
system (section 5).

These are identities in the data, and the program proves them as such (section 6): the acceleration
identity `a_1 = -(Gm/(4r^3))(x,y,0) - (Gm3/s^3)(x,y,kappa z)` for all `(x,y,z)` gives the radial
and vertical equations (the tangential component is zero), and the kinematic identity
`r'' = (x a_x + y a_y)/r + ell^2/r^3` for any planar curve (Lagrange's identity) gives the `ell`
term. No sample points are used.

**Energy.** With `p_r = r'`, `p_z = kappa z'`, the energy per `2m` is

    K = p_r^2/2 + p_z^2/(2 kappa) + ell^2/(2 r^2) - (G m/4)[ 1/r + 4 alpha^{-1}/s ].

It has **rational coefficients**. It is **not rational-valued**: `1/r` and `1/s` are generally
irrational, and the dimensionless rescale `q = sqrt(kappa) z` (which puts the vertical kinetic
term in the standard form) is irrational unless `kappa` is a rational square. We keep the rational
coordinate `z`, with vertical mass `kappa`.

**The rational phase point.** In canonical coordinates `u = r^2`, `pi = p_r/(2r)` (so
`dpi ^ du = dp_r ^ dr`), with `p_z = kappa vz` and `ell` a parameter, a start of `I` has

    u = x^2 + y^2,   pi = (x vx + y vy)/(2u),   ell = x vy - y vx,   p_z = kappa vz,

all rational.

**Theorem 3 (the dictionary, exact).** The map `Psi: (x,y,z,vx,vy,vz) -> (u,pi,z,p_z,ell)` is
rational. Its image is exactly the rational points `(u,pi,z,p_z,ell)` with `u > 0` a **sum of two
rational squares**. Given such a point and a rational witness `(x,y)` with `x^2+y^2 = u`, the
formulas `B = 2u pi`, `vx = (x B - y ell)/u`, `vy = (y B + x ell)/u`, `vz = p_z/kappa` give a
rational start of `I` with these invariants. The full start is recovered up to rotation of the
witness, a symmetry of the reduced dynamics.

*Proof.* Rationality is immediate. The inverse solves the linear system
`x vx + y vy = 2u pi`, `x vy - y vx = ell`, with determinant `x^2+y^2 = u != 0`; recomputing
`u,pi,ell` returns the input. A rotation `(x,y) -> (x cos phi - y sin phi, x sin phi + y cos phi)`
with rational `cos phi, sin phi` keeps `(u,pi,ell)` and rotates `(vx,vy)` by the same angle, a
symmetry of the dynamics. The image is not all of `Q^5`: `u = 3` is not a sum of two rational
squares (below). QED.

**The correction to "exactly the rational starts".** The literal reading — every rational
`(u,pi,z,p_z)` is a rational start — is false: `u = 3` is not a sum of two rational squares. The
image statement of Theorem 3 is exact and needs no number theory: a physical start carries its
witness `(x,y)`, so "image = rational points with `u` a sum of two rational squares" is definition
plus the construction above. Separately, to decide the *abstract* membership of a bare rational
`u` (no witness given), the exact criterion is:

> `u in Q_{>0}` is a sum of two rational squares **iff** for every prime `p = 3 (mod 4)`, the
> valuation `v_p(u)` is even.

*Necessity (elementary).* If `u = a^2 + b^2` with `a,b in Q`, write `a = A/C`, `b = B/C` with
integers `A,B,C`. For `p = 3 (mod 4)`: if `p | A^2 + B^2` then, unless `p | A` and `p | B`, the
ratio `A/B` would square to `-1 mod p`, impossible since `-1` is a non-residue mod `p`. So
`p | A, p | B`, and by induction `v_p(A^2+B^2)` is even; hence `v_p(u) = v_p(A^2+B^2) - 2v_p(C)` is
even. *Sufficiency.* Reduce `u` to its squarefree part `d`; the condition says every prime factor of
`d` is `2` or `1 (mod 4)`. Each such prime is a sum of two squares (Fermat), the product of two
sums of two squares is a sum of two squares (Lagrange's identity, machine checked below), and
`u = s^2 d`. This criterion is a *bonus*: it makes the abstract membership decidable, and its
sufficiency is the only place in this file where an external theorem (Fermat's two-square theorem)
is used. Neither the admission (Theorem 1) nor the image statement (Theorem 3) uses it, because a
physical start carries its witness.

*Why `u = 3` has none.* If `(a/c)^2+(b/c)^2 = 3` with coprime integers, then `a^2+b^2 = 3c^2`;
modulo 3, `a^2+b^2 = 0` forces `3 | a, 3 | b`, then `3 | c`, contradicting coprimality.

The program checks the round trip, the value `u=3`, the modular step, and that the criterion agrees
with bounded search over a range (`the_phase_map_round_trips_exactly`,
`three_is_not_a_sum_of_two_rational_squares`, `the_two_square_criterion_agrees_with_search`).

## 5. Theorem 4: the lift, and existence for all time

Write `C = G m/4 + G m3 = (G m/4)(1 + 4/alpha)` (physical units; this is the corrected constant).
The potential `V(r,z) = ell^2/(2r^2) - (Gm/4)/r - G m3/s` satisfies `V >= ell^2/(2r^2) - C/r`
because `s >= r`.

**Proposition 4.1 (floor).** Along a solution of energy `h = K`, if `ell != 0` then for all time

    r(t) >= r_- := ell^2 / (C + sqrt(C^2 + 2 h ell^2)),

and if `h <= 0` also `r_- >= ell^2/(2C)`.

*Proof.* Kinetic energy is non-negative, so `ell^2/(2r^2) - C/r <= h`, i.e.
`q(r) := h r^2 + C r - ell^2/2 >= 0`. For `ell != 0`, `q(0) = -ell^2/2 < 0`. If `h >= 0` the
parabola opens up, so `q(r) >= 0` for `r` at least its smallest positive root `r_-`, giving
`r >= r_-`. If `h < 0` the parabola opens down and has two positive roots when
`C^2 + 2 h ell^2 >= 0` (if it is negative no real solution of energy `h` exists); then `q(r) >= 0`
exactly on `[r_-, r_+]`, so again `r >= r_-`. In both cases the smaller root rationalises to
`ell^2/(C + sqrt(C^2 + 2 h ell^2))`, the displayed form. For `h <= 0`,
`sqrt(C^2 + 2 h ell^2) <= C` gives `r_- >= ell^2/(2C)`. QED.

In the dimensionless `H~ = K/c^2`, `c^2 = Gm/4`, this is c1-b1's `varpi^2/(A + sqrt(A^2 + 2h varpi^2))`
with `varpi^2 = 4 ell^2/(Gm)`, `A = 1 + 4/alpha`; the earlier file's constants were these, but it
applied them to `K`, which is the section 0 error. The program checks the exact instance
`C = 5/4`, `ell = 1`, `h = 3/4`, root `1/3`.

**Proposition 4.2 (diameter, sufficient).** If `h < -(Gm)^2/(32 ell^2)` then `s <= G m3/delta` with
`delta = -(h + (Gm)^2/(32 ell^2)) > 0`, so all gaps are bounded.

*Proof.* `min_r (ell^2/(2r^2) - (Gm/4)/r) = -(Gm)^2/(32 ell^2)` at `r = 4 ell^2/(Gm)`. From
`V <= h`, `-(Gm)^2/(32 ell^2) - G m3/s <= h`, so `G m3/s >= delta`. QED.

**Theorem 4 (lift, and global existence for `ell != 0`).** Let `(r,z)` be the maximal reduced
solution of a start of `I` with `ell != 0`. Then `r(t) > 0`, the reduced solution is defined for all
`t in R`, and the formulas of section 4 with `th' = ell/r^2` define the corresponding three-body
solution for all time. Conversely any reduced solution with `r>0` lifts to the unique three-body
solution with the same data.

*Proof.* By 4.1 `r >= r_- > 0`; by `K = h` and `V >= -C^2/(2 ell^2)`,
`p_r^2 + p_z^2/kappa <= 2h + C^2/ell^2`, so the momenta are bounded. Then `|r'|, |z'|` are bounded,
so `r,z` stay bounded on any finite `[0,T]` with `r >= r_- > 0`, and `|th'| = |ell|/r^2 <= |ell|/r_-^2`
is bounded. The extended state stays in a compact subset of `Omega x R^9`, and Continuation extends
past every finite `T`. The lift's derivatives are the reduced equations, so it solves Newton's
equations; by Claim 2.2 it is the unique solution with those data. QED.

For `ell = 0` the proof gives nothing: `r` may reach `0` and the pair may collide. That case is
excluded, as in c1-b1, and is the exact place the lemma's "for all time" needs the hypothesis
`ell != 0`. The program checks the floor, the momentum bound and the diameter threshold on exact
instances (`the_corrected_floor_and_momentum_bound`, `the_diameter_threshold_is_exact`).

## 6. What the machine checks, and how

`uv run chemlean three_bodies/leaves/b4-a-admission-c1-isosceles-invariant.chem.py` prints
`ok (21 theorems)`; `--sorries` lists none; `ruff check` and `ruff format --check` pass.

Unlike the earlier version, the program proves the **algebraic identities for all data**, by exact
multivariate polynomial arithmetic over `Q` in the ring `Q[x,y,z][rho,s]/(rho^2-u, s^2-v)` (and a
three-root version for the equivariance). Each identity theorem returns True only if the
difference of the two sides is the *zero polynomial*; those checks sample no point. The
arithmetic-instance theorems check exact data. It checks:

- **equivariance** `a(Sigma x) = Sigma a(x)` for all configurations when `m1 = m2`, and its
  identical failure when `m1 != m2` (body 3 at the origin by the translation gauge, a hand step);
- the **reduced accelerations** `a_1 = -(Gm/(4r^3))(x,y,0) - (Gm3/s^3)(x,y,kappa z)` for all
  `(x,y,z)`, hence the radial and vertical equations, for several `(G,m,m3)`;
- the **gap squares** `d12^2 = 4u`, `d13^2 = u + kappa^2 z^2`;
- **Lagrange's identity** `(ac+bd)^2+(ad-bc)^2 = (a^2+b^2)(c^2+d^2)`;
- the **kinematic radial identity** `r'' = (x a_x + y a_y)/r + ell^2/r^3` for any planar curve;
- the **phase round trip**, the number `u=3`, the **two-square criterion** against bounded search,
  the **nearest-pair criterion** at rational points on both sides of `3u = kappa^2 z^2`, the
  **equilateral tie** and the rational unreachability of the smallest tie case `u=3`, the **floor
  and diameter instances**, and the **vertical rescale**.

It does **not** check: Picard-Lindelof, continuation, the lift, or any dynamical statement. Those
are the hand proofs of sections 3 and 5, and they are listed as shown-by-hand, not as `sorry`,
because they are shown.

## 7. Theorem 5: the nearest pair, exactly, and the correction

**Lemma 5.1.** On `I`, `d13 = d23` for all time. A strict nearest pair exists exactly when
`3u != kappa^2 z^2`; it is `{1,2}` exactly when `3u < kappa^2 z^2`. At `3u = kappa^2 z^2` all three
gaps are equal; at `3u > kappa^2 z^2` the pairs `{1,3}` and `{2,3}` tie for nearest.

*Proof.* `d13 = d23 = s`. `d12 < s` is `4r^2 < r^2 + kappa^2 z^2`, i.e. `3u < kappa^2 z^2`; otherwise
the two equal gaps `s` are the minimum (tied at equality). QED.

**The correction.** The lemma's phrase "with a unique nearest pair `{1,2}`" is **false for the
family as stated**: at `z = 0` (the planar isosceles sub-family, including the Euler homographic
orbit) `s = r < 2r = d12`, so `{1,3}` and `{2,3}` tie. The property is also not invariant:
`3u - kappa^2 z^2` changes along the flow, so the nearest pair can change with time. Only
`d13 = d23` is invariant. The corrected statement is:

> At every time with `3u(t) < kappa^2 z(t)^2`, the unique nearest pair is `{1,2}`. In particular at
> a launch whose far body is 3 (which needs `3u < kappa^2 z^2`), the nearest pair is uniquely
> `{1,2}`.

The program proves the criterion at exact points on both sides of the threshold, the `z=0`
counterexample, and that a far third body forces the pair (`the_unique_nearest_pair_criterion_is_exact`,
`the_literal_unique_pair_claim_fails_in_the_plane`, `a_far_third_body_forces_the_pair_one_two`).

The equilateral tie is exact over the reals: `x = sqrt(3)`, `y = 0`, `z = 3/2` with masses
`m = 1`, `m3 = 2` (so `kappa = 2`) gives `u = 3`, `kappa z = 3`, and both squared gaps
`d12^2 = 4u` and `d13^2 = u + kappa^2 z^2` equal `12`. No rational start reaches it, however:
`3u = kappa^2 z^2` forces `u = (kappa z)^2/3`, whose 3-adic valuation is odd, so `u` is not a sum
of two rational squares (the necessity direction of section 4). The program checks the tie
instance and the smallest unreachable case `u = 3`
(`the_equilateral_tie_is_exact_and_rationally_unreachable`).

## 8. What is recognised, and the limitation

**Conclusion.** Rational isosceles starts are *exactly recognised*: Theorem 1 decides membership
by a finite rational test; Theorem 2 keeps the family invariant; Theorem 3 gives the exact rational
phase dictionary, whose image is exactly the rational points with `u` a sum of two rational squares,
and that membership is itself decidable by the valuation criterion; Theorem 4 lifts every reduced
solution with `ell != 0` to a three-body solution for all time. This resolves the admission
recognition of residual a-admission-r18.

**The precise obstruction (the decidable-separation frontier).** Within node A the isosceles
admission is decidable because it is algebraic; there is no separation question to answer. The
separation question lives one level down, on the *dynamical* obligations of node A, and it is where
the honest target stays open:

- The energy `h` and the floor `r_-` are algebraic but generally irrational (`1/sqrt(u)`); they are
  not rational equalities, so no finite rational equality test decides them.
- Whether a rational isosceles start *launches infinitely often* (is in M1), and whether the turn
  margin `u_n` is uniform in the trip index, are not decided by the algebraic structure above. No
  return map on a section, no invariant circle, and no uniform `u`-margin is proved here. These are
  the remaining obligations of c1 strategy B and live in c1 / subtree H; they are stated as an
  interface only, and no H result is assumed.

**Limitations, stated plainly.**

- **Measure zero.** After removing the centre of mass and momentum the phase space has 12
  dimensions; `I` is a 6-dimensional linear subspace (free data `x,y,z,vx,vy,vz`), codimension 6,
  empty interior, measure zero. Recognising its rational starts says nothing about almost every
  start.
- **Polar.** Body 3 is on the pair's spin axis and the pair's plane is horizontal, so the
  configuration is the polar one of subtree H (third body on the axis). The whole family lies in
  H's polar band for every width; everything proved here is inside H's domain and touches no
  non-polar start (J-polar).
- **`ell = 0`.** The lift-to-all-time fails at `ell = 0`, where the pair may collide; the case is
  excluded, not resolved.
- **No M1 instance.** Whether the family contains an M1 orbit at all, and whether a rational
  isosceles start launches infinitely often, are open.

## 9. Residual coverage

- **a-admission-r18** (c1-b1, isosceles subspace admission): Theorems 1 to 5. Admission is a
  decidable finite rational test; the subspace is invariant (equivariance machine checked as an
  identity); the reduced flow has a rational-coefficient Hamiltonian and an exact rational phase
  dictionary whose image is decided by the two-square valuation criterion; the lift is global for
  `ell != 0`; the nearest-pair clause is corrected. The three c1-b1 sorries (Picard-Lindelof, the
  lift, "instances not identities") are now proved or stated: PL and the lift are hand-proved here,
  and the identities are machine checked for all data. An independent sound check has been run
  (verdict `sound-with-fixes`), and the two defects it found are fixed (section 0). No node closes:
  the formal blockers are the three read joins (limitations and interface only) and the tree
  rule's own recheck; the measure-zero / polar limitation and the open M1 / uniform-`u`-margin
  questions remain, owned elsewhere.
- **Supersedes** the earlier `b4-a-admission-c1-isosceles-invariant.md`: it corrects its Hill-floor
  units (section 0) and replaces its sample checks of the reduction with identity checks
  (section 6). The corrections to the lemma it found (nearest pair, phase-point image, `ell != 0`)
  are kept and re-proved.
