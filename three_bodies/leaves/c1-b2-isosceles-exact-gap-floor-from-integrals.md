# c1-b2: an exact gap floor in the isosceles family, from E and the spin alone

Status: **proved-conditional.** The corrected lemma is shown, with three named joins. The clause
"J_n >= j_*" is only reduced: the definition of j_* is in the task text, and `c1-b1-isosceles-subspace-invariant-and-rational.md`
(which is in the repo; an earlier draft wrongly said it was not) does not define it.
Review note: sections 2 and 5 (joins 1 and 2) are also proved by hand in c1-b1 sections 2 and 6.2, and the floor here
is the c1-b1 Proposition 6.1 floor in other units (rho = r/2). What is new here is the sharpness (iv), the iff test (v), and the exact decision.

## Joins made by reading, and sources

Joins no program checks (also listed at the top of the `.chem.py`):

1. **Invariance of the symmetric set** (section 2). Hand proof here. The chem file has it as a named sorry.
2. **Global existence** once gaps are floored (section 5). Hand proof here. Named sorry.
3. **What j_\* is.** `j_*` is not defined in c1-b1 (read: sections 1, 2, 3, 6, 7, 9 of it; it has a
   floor and a diameter bound, no `j_*`). I do not have its definition. Section 6 shows three
   facts that any j_* built from a spin floor, an r floor and a gap floor can use. Named sorry.
4. **radical_sign is sound** for sums of rational multiples of square roots. This rests on the hand proofs
   of leaves a1 (independence of distinct square classes) and a2. Not rechecked.
5. **The substitution** of the symmetric ansatz into T, V and L_z is shown in section 1 by hand. The chem
   file checks its algebra, not the physics of Newton's law.
6. **Floats.** Three numbers in section 8 are from a float run (scipy, rtol 1e-11). They are evidence,
   never proof. The chem file has no floats.

Sources. No paper was read. The Hill-region argument (energy and angular momentum bound a radius) is
textbook. I derived it here, not quoted. The lemma text is the task statement; c1-b1 (in the repo) was read in review; it gives the same floor, see the status note.

## 0. The claim, corrected

The task states: E >= varpi^2/(2 r^2) - (1 + 4/alpha)/r, hence r >= r_min, every gap >= c_iso r_min,
and decide c_iso r_min > d exactly.

The shape is right. Its constants depend on units I could not see, so I redo it in plain units
(G = 1, pair masses m each, third mass M, alpha = m/M, r the pair separation, L the angular momentum).
The statement I prove:

> **Theorem.** In the symmetric family with L != 0, let q(r) = E r^2 + a r - b with
> a = m^2 + 4 m M = m^2 (1 + 4/alpha) and b = L^2/m. Then for all time
> (i) the pair spin equals L exactly;
> (ii) r(t) >= r_min = 2b / (a + sqrt(a^2 + 4 E b)), the smallest positive root of q;
> (iii) every gap is >= r_min/2, so c_iso = 1/2 (in r), and 1/2 cannot be improved;
> (iv) the bound r_min is attained, so (E, L) cannot certify more than r_min/2;
> (v) NOHIT(d) holds for all time on the whole level set {E, L} if and only if
>   q(2d) < 0 and q'(2d) > 0, i.e. a + 4 E d > 0 and L^2 > 2 m d (a + 2 E d).
>   It is decided by two exact signs. No root is formed.
> No use of DR is made. The whole thing is exact integrals plus one inequality.

Corrections to the task text:

- c_iso = 1/2 for r the pair separation (1 for the half separation rho = r/2). The task's z scaling,
  (1 + 2 alpha) z^2, differs from mine (d3^2 = r^2/4 + z^2 with z the pair height above the third),
  so I do not claim its c_iso. The shape of the argument is the same.
- "J_n >= j_*(r_min, d) at every launch" is not shown, only reduced (section 6). c1-b1 does not define j_*.
- "j_* cannot depend only on (masses, d, E)" is true, and sharper: it must see L, and the threshold is
  exactly L^2 = 2 m d (a + 2 E d) (section 7).

## 1. The family and its integrals

Axis: the z axis. Body 1 at (rho cos t, rho sin t, h), body 2 at (-rho cos t, -rho sin t, h), each of mass
m. Body 3, mass M, at (0, 0, -2 m h/M) on the axis (centre of mass at the origin). Put
kappa = 1 + 2m/M and z = kappa h, the height of the pair above body 3. Put r = 2 rho.

Distances: pair gap r; each of the other two gaps d3 = sqrt(rho^2 + z^2) = sqrt(r^2/4 + z^2).

Kinetic energy. The pair: 2 (m/2)(rho'^2 + rho^2 t'^2 + h'^2). Body 3: (M/2)(2 m h'/M)^2. Sum:

    T = m rho'^2 + m rho^2 t'^2 + (m/kappa) z'^2 = (m/4)(r'^2 + r^2 t'^2) + (m/kappa) z'^2.

Potential: V = -m^2/r - 2 m M / d3.

Angular momentum. By the symmetry the x and y components cancel (section 2). L_z = 2 m rho^2 t' = (m/2) r^2 t'.
This is conserved and it is the whole angular momentum, so L = varpi.

Hence the angular kinetic term is (m/4) r^2 t'^2 = L^2 / (m r^2) = b / r^2.
(The chem file checks the cleared identity `the_spin_term_is_L_squared_over_m_r_squared`.)

**(i) The pair spin.** Pair spin s = n |r12 x v12|, n = m/2. r12 and v12 are horizontal, and the z component
of the cross product is 4 rho^2 t' = r^2 t'. So s = (m/2) r^2 t' = L, exactly, at every time. The pair spin
needs no estimate and no tide bound: the tidal torque of the third body on the pair about the axis is zero by
the symmetry. (`the_pair_spin_is_the_axial_angular_momentum`.)

## 2. Invariance of the symmetric set (hand join 1)

Let R be the rotation by pi about the z axis and S the swap of bodies 1 and 2. Define
Phi(x1, x2, x3) = (R x2, R x1, R x3). Because m1 = m2 and Newton's force law is equivariant under rotations
and relabelling, Phi maps solutions to solutions. The symmetric set is Fix(Phi):
x2 = R x1 and x3 = R x3, so x3 is on the axis, the same for velocities. Heights agree since R keeps z.
If the start is in Fix(Phi), then Phi(solution) is a solution with the same start. By uniqueness
(the field is smooth away from collisions) Phi(solution) = solution, so the solution stays in Fix(Phi)
as long as it exists. Also the barycentre stays on the axis: P_x = P_y = 0 by symmetry, and P_z = 0
in the barycentric frame. This is the reading join the sorry marks. It uses no new idea; I did not
write it out against a particular ODE theorem.

## 3. Lower bound on the energy (the Hill step)

Since d3 >= r/2 we have 1/d3 <= 2/r (`every_gap_is_at_least_half_the_pair_separation`,
`the_potential_is_bounded_below_by_minus_a_over_r`). So V >= -(m^2 + 4 m M)/r = -a/r. Every other term of T
is >= 0. Therefore, at every time,

    E = T + V >= b/r^2 - a/r.                                       (H)

Multiply by r^2 > 0: q(r) = E r^2 + a r - b >= 0.                   (H')

## 4. What (H') says about r (the sign test)

q is a quadratic with q(0) = -b < 0 (b > 0 because L != 0). The set {r > 0 : q(r) >= 0} is
nonempty (it contains r(0)).

- E > 0: q' = 2 E r + a > 0 on r > 0, q increasing, one positive root; {q >= 0} = [r_*, infinity).
- E = 0: q = a r - b, root b/a, {q >= 0} = [b/a, infinity).
- E < 0: q is concave with q(0) < 0. Non-empty set forces two real roots 0 < r_- <= r_+; {q >= 0} = [r_-, r_+].

In all cases r(t) >= r_min := smallest positive root of q. The formula 2b/(a + s), s = sqrt(a^2 + 4 E b)
(a^2 + 4 E b >= 0 because some r has q(r) >= 0), is that root for all three signs of E: it solves q = 0
(`the_root_formula_solves_the_hill_quadratic`), and for E < 0 it is the smaller root because the denominator
2E of (-a +- s)/(2E) is negative. **This proves (ii).**

**The decision test (v).** Let D > 0. Claim: r_min > D iff q(D) < 0 and q'(D) > 0.

- If E >= 0: q' > 0 for all r > 0; q increasing; so q(D) < 0 iff D < r_min (the one positive root).
  The condition q'(D) > 0 holds automatically.
- If E < 0: q increases on (0, v] and decreases after, v = a/(2|E|) the vertex, and r_min <= v.
  If q(D) < 0 and q'(D) > 0 then D < v and q(D) < 0 on (0, v], so D < r_min.
  Conversely if D < r_min then D < v and q(D) < 0 as q < 0 below its smaller root.

Take D = 2d. q(2d) = 4 E d^2 + 2 a d - b < 0 is b > 2 d (a + 2 E d), and q'(2d) = a + 4 E d.
With b = L^2/m this is the threshold in (v). Both are single signs of an element of the field of E. For
rational data E lies in Q(sqrt p, sqrt s) (sections 5 and 8); the sign is decided exactly by the
radical sign test of a1/a2, as in the leaf a4 method. (The chem file uses `radical_sign`, which handles
sums of rational multiples of square roots; that is enough here, as E has the form c0 + c1 sqrt p + c2 sqrt s.)

Control, in the chem file: for a grid of 1000+ exact rational (E, a, b, D), the two-sign test agrees with the
direct comparison 2b - D a > D s (`the_two_sign_test_agrees_with_the_root_on_a_rational_grid`). The grid is a
finite check of the hand proof above. It is not a proof.

**The threshold is exact.** At b = 2 d (a + 2 E d) with a + 4 E d > 0 one gets s = a + 4 E d and
r_min = 2b/(a + s) = 2d exactly (`at_the_threshold_spin_the_floor_is_exactly_two_d`, plus a grid check).
Thus the boundary case r_min = 2d is a zero sign, not a near miss. A HIT is a gap <= d, so on the boundary
there is a HIT; NOHIT(d) needs the strict inequality.

## 5. Gap floor, and all-time existence (hand join 2)

**(iii).** Gaps are r, d3, d3, with d3 >= r/2 and r >= r_min. So min gap >= r_min/2 for all t. Hence if
r_min > 2d then every gap exceeds d at every time: NOHIT(d) for all time. No use of DR.

**Existence.** On the maximal interval of the solution, gaps are >= r_min/2 > 0, so the flow stays in
the domain where the field is smooth. V is bounded below by -a/r_min... precisely, V >= -a/r_min on that
interval, so T = E - V <= E + a/r_min, so velocities are bounded; theta' = L/((m/2) r^2) is bounded by
the r floor. A solution of x'' = F(x) with bounded x' and F bounded on the region is continuable. So
the maximal interval is the whole line. (If E > 0, r may grow without bound, but only at linear speed.)
I wrote this as an argument, not against a stated continuation theorem. It is a named sorry in the chem file.

## 6. What this gives for J (reduced, not shown to equal c1-b1's j_*)

Three facts hold at **every time**, hence at every launch, with no trip index in them:

- the pair spin is exactly L;
- r >= r_min;
- every gap >= r_min/2.

They are constants of (m, M, E, L). Any J-margin that is a monotone function of a spin floor, a
distance floor and a gap floor has a uniform lower bound this way. I have no definition of
j_* (c1-b1 does not give one), so I do not say that J_n >= j_*(r_min, d) follows. The eccentricity bound of a J is **not** given
by the integrals: e_pair needs the pair energy E_pair = T_pair - m^2/r, and E_pair <= E + 4 m M/r_min
only; no negative upper bound is given. So no e <= 1 - delta is claimed.

## 7. Sharpness: (E, L) cannot give more, and j_* must see L

**(iv).** Suppose the level set {E, L} is non-empty in the family, with L != 0. Consider the state with
z = 0, z' = 0, r = r_min, r' = 0, t' = L/((m/2) r_min^2). Then body 3 sits at the midpoint of the pair.
Energy: T = L^2/(m r_min^2) = b/r_min^2 and V = -m^2/r_min - 4 m M/r_min = -a/r_min, so
T + V = b/r_min^2 - a/r_min = E, because q(r_min) = 0. The plane z = 0 is invariant (V depends on z^2 only,
so z'' = 0 on z = 0 when z' = 0). In it the motion is a Kepler-type central problem in r
with r' = 0 at r_min, so r(t) >= r_min and r(0) = r_min. Gaps there: r and r/2, so min gap = r_min/2 at
t = 0. So inf over the level set of the min gap is exactly r_min/2. Both (E, L) bounds are tight.

**Consequence for the claim in the task.**

- NOHIT(d) holds on every start with integrals (E, L) iff r_min > 2d. (This is (v), now with its converse:
  if r_min <= 2d, the z = 0 start above is a start of the family with the same E and L that has a gap <= d.)
- For fixed masses and E, the quantity r_min = 2b/(a + sqrt(a^2 + 4 E b)) is ~ 2b/(2a) = b/a as b -> 0
  when a^2 + 4 E b > 0 stays positive, so r_min -> 0 with L^2 (about L^2/(m a)). So the best uniform gap floor
  from (m, M, d, E) alone is 0, and a margin cannot be a function of (masses, d, E).
- Letting L^2 decrease to the threshold 2 m d (a + 2 E d) gives starts with margin (min gap - d) as small
  as you like, and positive. These are B-type starts in the sense of the task. The start with exactly the
  threshold L has r_min = 2d and so a gap exactly d on the z = 0 orbit: a HIT.
  The chem file checks that the same E with the spin scaled by 1/1000 fails the test
  (`a_smaller_spin_loses_the_floor_for_the_same_d`).

Rational data are dense: starts of rational data near the z = 0 turning state give margins arbitrarily
small too, by continuity of the flow on compact time intervals. (Not shown in full here: the margin along
the orbit of a nearby start is a smaller statement than "for all time"; I only claim it on any finite
time interval, which is enough to see the margin is not bounded below.)

## 8. An exact example

Masses m = 1, M = 2 (alpha = 1/2). Pair at +-(1, 1, 1/2), third at (0, 0, -1/2). Velocities of the pair
horizontal +-(-1/4, 1/4), common vertical 1/8, third body -1/8 vertically. Then z = kappa h = 2 * 1/2 = 1,
r0 = 2 sqrt 2, d3 = sqrt 3. All data rational.

- T = vx^2 + vy^2 + vh^2 + vh^2 (since 2 m^2/M = 1) = 1/16 + 1/16 + 1/64 + 1/64 = 5/32.
- L = 1. a = 1 + 8 = 9. b = 1.
- E = 5/32 - 1/(2 sqrt 2) - 4/sqrt 3 = 5/32 - sqrt 8/8 - (4/3) sqrt 3. An element of Q(sqrt 2, sqrt 3).

Exact verdicts (the chem file prints these; every sign is exact):

| d | sign q(2d) | sign q'(2d) | NOHIT(d) for all time on the whole level set |
| --- | --- | --- | --- |
| 1/100 | -1 | +1 | yes |
| 1/40 | -1 | +1 | yes |
| 1/20 | -1 | +1 | yes |
| 1/10 | +1 | +1 | no (a z = 0 start with these E, L has a gap <= d) |
| 1/5 | +1 | +1 | no |

Float evidence only (scipy, rtol 1e-11, T = 60; energy drift ~1e-8): E = -2.506704..., so r_min = 0.114781,
r_min/2 = 0.05739. The run has min r = 0.1702 and min gap = 0.1203, both above the floor. Not a proof. In
a second float run, a start in the plane z = 0 (m = 1, M = 2, pair at +-(0.8, 0.3, 0), velocity +-(-0.2, 0.5, 0)) has r' nearly 0, and its min r is 0.0995215 against r_min = 0.0995215, equal to six figures. A start at height h = 0.7 has min gap 0.160 against r_min/2 = 0.040, and the generic start has 0.181 against 0.049. These are floats.

## 9. What this does and does not do for c1-drift

Done: a margin for all gaps and for the spin that is uniform in the trip index in the family, and it has
no loss summation: it comes from two conserved quantities and one inequality. The decision is exact.

Not done, and I do not claim it:

- The family is measure zero, with a symmetric start. This is a verifier for the symmetric class, not for D.
- The u-margin (the invariant circle of the section map) is a different statement and is not touched.
- The J margin in the family is not the same as the margin in a general start. With L = 0 or L below the
  threshold the lemma gives nothing, and (iv) shows nothing better exists from (E, L) alone.
- The floor is by (E, L) and is not an average over trips. For the general problem the same argument is
  blocked, since there is no exact third integral of this kind and the gap is not bounded by one coordinate.
- Whether j_* needs more than spin, r and gap floors, I have not seen: c1-b1 does not define it.

## 10. Sublemmas (what remains)

1. Hand join 1: invariance of Fix(Phi). Smaller than the claim; standard.
2. Hand join 2: continuation. Standard; not written against a stated theorem.
3. Find the definition of j_* (not in c1-b1) and state it exactly. Check that it is a monotone function of (spin, r floor, gap floor).
4. Eccentricity floor of the pair (not given by E and L here).
5. Rational-start version of (iv): a start of rational data with margin below any epsilon (finite-time).

## 11. How to check

    uv run chemlean three_bodies/leaves/c1-b2-isosceles-exact-gap-floor-from-integrals.chem.py
    uv run chemlean --sorries three_bodies/leaves/c1-b2-isosceles-exact-gap-floor-from-integrals.chem.py

The first runs 13 theorems and prints the table above. The second lists three sorries: the invariance of
the symmetric set, the continuation, and the definition of j_*.
