# S2 lemma: transversal exit sections

Serves node S2 of `LEAF_B.md`. Status: **gap** (adversarial check). Claim A and Part B are wrong as written for a
jump of R at a label switch: only the two end values were excluded, but every S
strictly between the values before and after a switch is crossed by the jump.
See "Adversarial correction" below. Parts C and D2/D3 stand under their stated
hypotheses.
No chemlean file was written. The proof is hand analysis with textbook ODE
facts, and no chemlean rule fits it. So there is no `--sorries` output for it.

## Joins made by reading, and sources

- Hand join: the vector field of the planar or spatial three-body problem is
  real analytic off collisions, so a solution on [0,T*) is real analytic in t,
  and the flow is real analytic in (t, x0) on its open domain. Textbook
  (analytic dependence on initial data, Cauchy-Kovalevskaya / Poincare).
  Not read here. Quoted from memory only. Nothing else rests on a paper.
- Hand join: analytic implicit function theorem. Textbook, not read here.
- Sard's theorem is NOT used. In one dimension the analytic case is
  elementary (Part A). The statement's mention of Sard is not needed.
- Notes 38, 39, 143: not read. Nothing here rests on them.
- `LEAF_B.md` S2 row: read.

## Problems with the statement as given

1. **R is not continuous under hysteresis.** If the far body is chosen by a
   hysteresis rule, the label switches when some R_i = lambda R_j. At that
   instant R jumps by the factor lambda. So "R is analytic" is false for the
   assigned R. It is true for each fixed label branch R_j. A crossing of R = S
   can also happen by a jump, with no derivative at all. The lemma must
   count these.
2. **"Analytic" needs R>0 and a collision-free window.** Use f = R^2 to avoid
   the root. R = 0 means triple collision, excluded on [0,T*).
3. **(a) is per orbit, not per family.** The bad set of S depends on the
   orbit. For a neighbourhood of initial states there is no S that is good
   for all of them (see Part D). "S per certificate" is fine for one exact
   orbit. It is not fine for an interval of orbits.
4. **(b): "+infinity" mixes two cases.** If T* < infinity (a binary collision
   ends the orbit), R may stay below S until T*. That is not a compact tail.
   The two cases are: T_out finite; T_out = infinity with T* = infinity
   (compact tail); T_out never reached because T* < infinity (collision).
5. **(c) is better than C^1.** The exit map is real analytic, not just C^1,
   on the transversal set. The derivative formula needs the full variation,
   not just dR (see Part C).
6. **(d) has an effectivity gap.** Existence of a good S is not a finite
   certificate. A checker must still verify R' != 0 at the actual crossings
   it uses. The lemma gives existence only.

## Setting and hypotheses

Fix a non-collision orbit x(t), t in [0,T*), E<0, L != 0 (these play no
role in the proof). For each label j in {1,2,3} let R_j(t) be the distance of
body j from the centre of mass of the other two. Each R_j^2 is analytic on
[0,T*).

The assigned label j(t) is piecewise constant. Switch times satisfy
g_ij(t) = R_i(t) - lambda R_j(t) = 0 for some pair, lambda>1 fixed.

- **(H-lab)** switch times of j(.) are exactly zeros of such g_ij, and no g_ij
  is identically zero. This is the property of a threshold hysteresis rule.
  Hand join: the repo's rule must be read to check it. Not checked here.
- R denotes R_{j(t)}. The section is {R = S}.

## Part A. Bad radii form a countable set

**Claim A (as first written, FALSE; see the correction below).** Let B be the set of S such that, for the orbit x, some time
t in [0,T*) has either (i) R_{j(t)}(t) = S, and the branch derivative
R_{j(t)}'(t) = 0, or (ii) t is a switch time and S equals R before or
after the switch. Then B is countable. Hence B has measure zero, and
[S1,2 S1] minus B is uncountable.

Proof. Exhaust [0,T*) by compact intervals I_n = [0, T_n], T_n up to T*.
Fix n and a label j. f = R_j^2 is analytic on I_n.

- If f is constant, R_j' is zero everywhere, and the branch only gives one
  bad value (its constant). One value.
- Otherwise f' is analytic and not identically zero, so it has finitely many
  zeros on I_n (isolated zeros in a compact set). Since R_j > 0, R_j' = 0
  exactly where f' = 0. So the critical values of R_j on I_n are finite.

By (H-lab) each g_ij has finitely many zeros on I_n, so finitely many
switch times. At each, two values (R before, R after) are bad. Finite.

Take the union over j and n: a countable union of finite sets. QED.

This is the 1-D analytic Sard theorem, and it is stronger than "almost
every": all but countably many S are good, with no measure theory.

## Adversarial correction (Claim A and Part B)

At a switch time t_k, R jumps from a_k = R before to b_k = R after. Then R
crosses every S strictly between a_k and b_k, with no derivative. Case (ii)
of Claim A excluded only S = a_k and S = b_k. So for S in the open interval
J_k between a_k and b_k, the crossing is a jump crossing, and Part B's line
"by A (ii) not by a jump" is false for such S.

What is true. Let B' = (critical values of branches, countable) union (all
J_k, closed ends included). On a compact time window there are finitely many
J_k, but over [0,T*) there can be countably many, and their union may cover
all of [S1, 2 S1]. Then B' is not countable and not null. So "all but
countably many S are good" does not follow, and neither does D1. The
correct claim needs a new hypothesis, read by no program:

- **(H-jump)** [S1, 2 S1] is not covered by the union of the J_k. For the
  hysteresis rule this is open: each J_k has width of order (h-1) times the
  gap scale, so a long orbit with many switches near the section radius can
  cover it. Nothing here shows that it cannot. It may also be repaired by
  taking the section on a continuous function (for example the gap of the
  fixed binary, or min of the three gaps) instead of R_far.

With (H-jump), and S outside B', Parts B, C and D1 go through as written.
Without it there is no S for which every crossing is transversal. The
repo's rule (`s2-hysteresis-dwell-time.md` section 3) switches at
g_P = h gmin, so (H-lab) there should read: switch times are zeros of
g_P - h g_Q for pairs P, Q, and g_P - h g_Q is not identically zero.
That can fail for a collinear homothetic orbit with a gap ratio equal to h,
so (H-lab) is a real hypothesis. Not checked here beyond reading section 3.

## Part B. Exit time is finite-transversal or absent

Let S not in B. Suppose x has an inward crossing at time t0:
R(t0) = S, and R < S on (t0, t0+eps). By A (i) the crossing is on one
branch with R' != 0, and by A (ii) not by a jump. So R'(t0) < 0.

Define T_out = inf{t > t0 : R(t) = S} in (t0, T*], inf of empty set = T*.

Three exclusive cases.

1. T_out < T*. Then R(T_out) = S. R < S on (t0, T_out). So R'(T_out) >= 0
   if the crossing is on one branch. It is not a jump crossing (S not in B).
   S not in B gives R' != 0. So **R'(T_out) > 0**. (b) holds.
2. T_out = T* = infinity. Compact tail: R < S forever.
3. T_out = T* < infinity. The orbit ends in a collision before leaving.

So the dichotomy for S2 is three-way, not two-way. Case 3 must be
reported separately: it is a collision, not a tail. (Hypothesis on R below S
and compactness is not needed to get this list.)

## Part C. Analytic exit map

Let S not in B and let x0 be a state on the section with R'(x0 flow) < 0
(inward) and T_out(x0) < T*(x0) finite, with R' > 0 there.

Let Phi(t, y) be the flow and F(t, y) = R(Phi(t,y)) - S, analytic near
(T_out, x0). Then F = 0 and dF/dt = R'(T_out) > 0. By the analytic implicit
function theorem there is a neighbourhood U of x0 and a real analytic
function tau on U with F(tau(y), y) = 0, tau(x0) = T_out.

**First crossing persists.** On [t0+delta, T_out - delta] the value
R <= S - eta for some eta > 0 (compact, R < S there, and the label
switches there are finitely many, none at value S). Near the start and the
end, the sign of R' is fixed by transversality. By continuity of the flow
the same holds for y in a smaller U. So tau(y) is the first return time.
Labels: each switch in the window is a transversal zero of g_ij (needs
R_i' - lambda R_j' != 0 at it). If such a zero is not simple, the label
switch time may not be continuous, and nearby orbits may switch at a
different place. That is a further hypothesis: **(H-simple)** all label
switches on [t0, T_out] are simple zeros of g_ij. Without it the exit map
can be discontinuous even though every S-crossing is transversal. This is
a hand join, not checked.

**Derivative formula.** With D_y Phi the variational flow,

    d tau(y) . v = - ( grad R(x(T_out)) . D_y Phi(T_out, y) v ) / R'(T_out).

So the statement's "dT = -dR/R'" is right if dR means the change of R along
the perturbed orbit at the old time T_out, that is dR = grad R . D_yPhi . v.
The exit state is P(y) = Phi(tau(y), y), analytic with

    DP = D_y Phi + (d/dt Phi) (d tau)

at (tau(y), y). No loss of regularity. Under (H-simple) with a fixed S.

**Grazing.** If R'(T_out) = 0 then F_t = 0, the implicit function theorem
fails, and tau need not even be continuous. Nearby orbits may skip the
crossing and exit much later. So the exclusion of grazing is essential.

## Part D. Choosing S

**D1. One orbit, whole itinerary.** The set B depends on the orbit, but it is
countable. So for one exact orbit x, with (H-lab), one S in [S1, 2 S1]
works for **every** trip, every inward and outward crossing, up to T*.
This is the correct form of "choose S per certificate": choose it once per
orbit, not once per launch. Corollary of A with exhaustion by compacts.

**D2. Families.** Fix a one-parameter family x_s of orbits, or a ball of
initial states. For each y the bad set B(y) is countable, but
union over y of B(y) can be everything. Example sketch: if the map
(t,y) -> R(Phi(t,y)) has a fold, then each S in an interval is a critical
value for some y. Then no single S is good for the family. What does
hold, by Sard in (t, y) plus Fubini: for almost every S, the set of y for which S is bad has measure zero
(parametric transversality). That is a measure statement, not a certificate for
every y. So for S2, a certificate for a **set** of start states needs
transversality bounds (a lower bound for R' at the crossings), not just the
choice of S. This is the unshown part and it is the real content of S2.

**D3. Effectivity.** A decision procedure or a dovetailed search (node T2)
cannot use "S exists outside a countable set". It needs a specific S and a
finite check. For a rational start with exact orbit there is no finite
algorithm in sight to confirm S not in B for all future time. For the finite
segment up to the next launch, a verified lower bound on R' at T_out suffices
(interval arithmetic), which is a hand join.

## What is proved and what is not

Proved (hand proofs above, given the textbook joins):
- A: bad critical values are countable (needs H-lab). The jump intervals are NOT covered; see the correction. Claim A as a whole is not proved without (H-jump).
- B: three-way dichotomy, with R'(T_out) > 0 whenever T_out < T*.
- C: analytic exit time and exit state near a transversal exit, with the
  derivative formula. (Needs H-lab and H-simple.)
- D1: one S for all trips of one orbit, only under (H-jump).

Corrected statement. For one orbit with (H-lab), all but countably many S
are good. For good S: every S-crossing is an analytic transversal crossing
of a single label branch, T_out is finite with R'>0 or T_out = T* (tail or
collision); near a start with finite T_out and (H-simple), T_out and the exit
state are analytic.

Not proved and not true as stated:
- A single S good for a neighbourhood or family of orbits (D2).
- Effective, finite certificates that S is not bad (D3).
- The claim that hysteresis keeps R continuous.
- Exit regularity at grazing exits: there is none.

## Hand joins and sorries

Hand joins (no program checks them): (H-jump); analytic flow; analytic implicit
function theorem; (H-lab); (H-simple); that the repo's hysteresis rule is
a threshold rule of the stated kind.

Sorries: none written, because no chemlean file exists. The unshown
step that S2 needs is D2/D3, named:
`sorry(uniform_transversality_bound_for_family_of_launches)`.

## Reading for S2

The lemma separates the cases: transversal exit with an analytic map; a
compact tail; a collision. It does not by itself return a certificate for
the next launch from a set of states. That needs a quantitative lower bound
on |R'| at the exit, which is open.
