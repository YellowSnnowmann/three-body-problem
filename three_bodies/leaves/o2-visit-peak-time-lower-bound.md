# O2 leaf: time of a safe visit against its peak

Serves node O1 of LEAF_B.md. Status: **proved by hand**, from the
inequalities of note 41 section 1 as hypotheses. No chemlean file.

## Sources and joins

- [Note 41](../notes/41-b-matched-limits.md) sections 1 and 3. **Read.**
  Used: the bounds on v' and the conclusion (1). They are taken as
  hypotheses here. Their proof is note 41's, not rechecked.
- Note 37 (force estimates). **Not opened.** Nothing here rests on it
  except through the hypothesis on v'.
- Landau-Lifshitz section 15, Moser Ch. 1. **Not opened.** Nothing rests
  on them. The radial Kepler fall time is re-derived below.
- Hand joins (no program checks them):
  1. The integral of sqrt(x/(1-x)) over [0,1] is pi/2. This is the Beta
     value B(3/2,1/2) = Gamma(3/2) Gamma(1/2) / Gamma(2).
  2. Calculus steps: change of variable R as parameter on a monotone leg,
     improper integral at the peak.
  3. Hypothesis H below is the output of note 41 section 1. It is not
     proved here.
- A float check (scipy, radial ODE R'' = -k/R^2, k = 2 and 1/2, S = 10,
  M up to 1000) agrees with the bounds. It is evidence, not proof.
  It is not saved in the repo.

## Statement

Hypothesis H. Fix S >= 1. A visit is a time interval [a,b] with
R(a) = R(b) = S, R > S inside, R twice differentiable, and on it

    -2/R^2 <= R'' <= -1/(2 R^2).

(Only this bound on R'' = v' is used. The bound on W is not needed.)

Let M be the maximum of R on the visit. Let T_up be the time from a
to the maximum and T_down the time from the maximum to b.

**Theorem.** Put c1 = pi/4, c2 = pi/2, C0 = (pi sqrt2 / 2) S^(3/2).
Then, for every visit under H:

1. c1 M^(3/2) - C0 <= T_up <= c2 M^(3/2), and the same for T_down.
2. The duration D = b - a satisfies 2 c1 M^(3/2) - 2 C0 <= D <= 2 c2 M^(3/2).
3. If M_k -> infinity then D_k -> infinity. If M <= M* then D <= pi M*^(3/2).

A sharper constant when M >= 2S: C0 may be replaced by (sqrt2 / 3) S^(3/2).
The constants depend only on S. They do not depend on the masses, on h, or on
the constant C of note 41. The factor 4 between the two bounds on R'' is the
only source of the factor 2 between c1 and c2.

## Proof

**Step 1: one maximum.** R'' < 0 on the visit, so R' is strictly
decreasing and R is strictly concave. R(a) = R(b) = S < R inside. So
R' > 0 at a, and R' has exactly one zero, at the maximum t*, with R(t*) = M.
On (a,t*) we have v = R' > 0. R increases strictly from S to M.

**Step 2: energy on the ascent.** On (a,t*] use R as the variable. Since
dR = v dt, d(v^2/2) = v v' dt = v' dR. Integrate from R to M, with v(M) = 0:

    v(R)^2 / 2 = integral from R to M of (-v') dR'.

Here -v' is evaluated at the time when R equals R'. By H, 1/(2R'^2) <= -v' <= 2/R'^2.
The integral of R'^(-2) from R to M is 1/R - 1/M. So

    (1/R - 1/M) <= v(R)^2 <= 4 (1/R - 1/M).                    (E)

This contains note 41's (1), v^2 <= 4/R, and the line "v^2 at S is at least
1/S - 1/M".

**Step 3: time as an integral.** On the ascent R is a strictly increasing
function of t with positive derivative on (a,t*). So

    T_up = integral from S to M of dR / v(R).

This is an improper integral at M. By (E), 1/(2 J(R)) <= 1/v <= 1/J(R) with
J(R) = sqrt(1/R - 1/M). The upper bound is integrable, so the improper
integral converges. Hence

    (1/2) I <= T_up <= I,     I = integral from S to M of dR / sqrt(1/R - 1/M).

**Step 4: the Kepler integral.** Write R = M x. Then

    1/sqrt(1/R - 1/M) = sqrt(R M / (M - R)) = M sqrt(x/(1-x)),   dR = M dx,

so I = M^(3/2) * F(S/M), where F(y) = integral from y to 1 of sqrt(x/(1-x)) dx.
Hand join 1 gives F(0) = pi/2. Since F is decreasing, F(y) <= pi/2, so

    I <= (pi/2) M^(3/2).

Hence T_up <= c2 M^(3/2). This is the upper bound of item 1.

For the lower bound, F(y) = pi/2 - G(y), G(y) = integral from 0 to y of sqrt(x/(1-x)) dx.

- Case M >= 2S. Then y = S/M <= 1/2. For x <= 1/2, 1/(1-x) <= 2, so
  sqrt(x/(1-x)) <= sqrt2 sqrt(x). So G(y) <= (2 sqrt2 / 3) y^(3/2).
  Then I >= (pi/2) M^(3/2) - (2 sqrt2 / 3) S^(3/2).
  So T_up >= I/2 >= (pi/4) M^(3/2) - (sqrt2 / 3) S^(3/2).
- Case S < M < 2S. Then c1 M^(3/2) < (pi/4)(2S)^(3/2) = (pi sqrt2 / 2) S^(3/2) = C0.
  So c1 M^(3/2) - C0 < 0 <= T_up.

In both cases T_up >= c1 M^(3/2) - C0. This proves the lower bound of item 1.

**Step 5: the descent.** The hypothesis H is unchanged under t -> -t (R'' does
not change sign of its bound). The visit reversed in time is a visit with the
same M. So T_down obeys the same bounds.

**Step 6: items 2 and 3.** D = T_up + T_down gives item 2. If M_k -> infinity,
the lower bound 2 c1 M_k^(3/2) - 2 C0 -> infinity. If M <= M*, the upper
bound gives D <= 2 c2 M^(3/2) <= pi M*^(3/2). QED.

## Use in O1, O3 and note 41

- **Note 41 section 3.** "Time from either crossing to the maximum tends to
  infinity by the speed bound" is now item 1: T_up >= (pi/4) M^(3/2) - C0 with
  C0 explicit. This also replaces the loose clause "a bounded interval of
  start times would force arbitrarily long overlapping visits": two visits
  with peaks M_k and start times in a bounded interval overlap for at least
  D_k minus that interval's length, and D_k is unbounded by item 3.
- **O1, infinitely many distinct returns.** Distinct visits with peaks M_k
  tending to infinity have durations tending to infinity. Visits do not
  accumulate in time, because each lasts at least 2 c1 M^(3/2) - 2 C0 and two
  visits are disjoint intervals. The time between the start of one chosen
  visit and the start of the next is at least the duration of the first.
  If O1 means the time between successive close approaches, that time is
  at least D of the visit between them. (This reading of "intervening" is
  my reading of LEAF_B.md. O1 text itself is not quoted here.)
- **O3 (lengths of passages).** The same item 2 and 3 give the passage length
  up to the constants above. A passage that does not reach peak M* cannot last
  longer than pi M*^(3/2).

## Remarks and what is not covered

- The bounds are sharp up to the constant factor 2. For R'' = -k/R^2 exactly,
  the fall time from rest at M to R = S is
  M^(3/2) F(S/M) / sqrt(2k) in exact form. (For k = 1/2, k = 2 this gives
  pi/2 M^(3/2) and pi/4 M^(3/2), the two ends.) The float run with k = 1/2
  and k = 2 gave T_up near 49652 and 24826 at M = 1000, S = 10, against the
  proved window [24822, 49673]. Float evidence only.
- The statement says "c1, c2, C0 depending only on S and the bounds". They
  depend on S and on the pair (1/2, 2) in H only. No other input is used.
- A visit here is **returning** (both ends at R = S). An unending leg has no
  peak and no duration. The statement holds for the finite visits of O1.
- H holds for the visits of note 41 by its section 1, where S is chosen
  large. That choice is a hypothesis of this leaf, not shown here.
- No sorry is needed. There is no chemlean file: the proof is a real-analysis
  integral comparison, and no exact check was feasible at low cost.
