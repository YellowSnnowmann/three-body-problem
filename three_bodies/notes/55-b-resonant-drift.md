# 55. A second exponential in the time of confinement

Take the nested planar triples of [note 53](53-b-nested-time.md)
with both initial eccentricities also bounded away from zero.
For arbitrary fixed positive masses the bounds of that note
hold up to time

    exp(exp(c S^(3/2)))

in both directions, for some c > 0 and S sufficiently large.
This includes **resonant** initial data. We get doubly
exponentially many safe excursions with fixed pair and the
energy margin of note 53. This includes its unequal-mass
rational families, with S = N².

The issue is drift along resonances. The leading energy
has curvatures of opposite sign, so quadratic curvature
alone does not suffice. A cubic term comes from allowing the
outer angular momentum to change by exactly the amount the
inner one loses. It rules out the flat direction. With three
actions, two distinct short resonances already determine
the frequency direction very accurately. These observations
allow a local proof without a general stability theorem.

This is a proposed hand proof. I read the one-form calculation
of [note 20](20-b-passage.md), the averaging and elliptic
estimates of [notes 52](52-b-averaging.md) and 53, and use
the local lemma of [note 56](56-b-resonance.md).
No external paper is used. [b_resonant_drift](../b_resonant_drift.chem.py)
checks scalar identities. The analytic coordinates, reductions,
estimates, geometry and joins to the local lemma and physical
trajectories are by hand. Constants are existential. No
conclusion at infinite time is implied.

## 1. Three actions and three angles

Put ε = S^(−1/2) and keep m,K,n,f,ν,a,b and the signed
specific angular momenta h,k of note 53. The following
variables are for the averaged coordinates of its (4).
On the enlarged ranges keep both eccentricities in a compact
subset of (0,1), allowing a little more room than the initial
bounds. Put

    L = n√(ma),       P = f√(Kb),      G = n h,
    C = ε G + f k.

The actual total angular momentum is C/ε. The two fast
action-angle pairs have actions L, P/ε and angles the two mean
anomalies, measured along the respective motions. For the two
pericentre longitudes measured in one common orientation
the actions are G, f k/ε. Indeed these are the one-form
identities of note 20, section 2, applied to each ellipse.
Reflection reverses the longitude and signed spin together
and leaves the mean anomaly convention unchanged. Thus the
formula applies to both signs of each spin.

At fixed C take the pericentre difference g, inner minus
outer, as angle conjugate to G. The remaining longitude
has coefficient C/ε and drops out by rotation invariance.
All transformations of note 52 preserve C, and the exact
Hamiltonian in those variables still has the symmetry.
The formulas for ellipse coordinates are analytic on fixed
complex neighbourhoods in L,P,G and on fixed angle strips.
This follows by the eccentric anomaly inversion in note 20,
with the outer positions and velocities first scaled as in
note 53. The total parameter C is bounded away from zero
since k is. Use separate ranges for its two signs.

With A(L) = −n³ m²/(2L²), B(P) = −f³ K²/(2P²) the reduced
Hamiltonian is

    A(L) + ε² B(P) + ε⁶ W(L,P,G,g) + D.                       (1)

Here and below dependence on ε,C is suppressed. The defect
D is O(exp(−λ/ε³)) on fixed complex domains by note 53,
decreasing λ > 0 as needed. Since the averaged term
commutes with each of the two Kepler actions it is
independent of both fast angles. From note 53, equation (6),

    W = (p + q G²) / |C−εG|³ + O(ε²),
    p = −5 f⁴ K^(5/2) ν a² / (8 b^(3/2)),
    q =  3 f⁴ K^(5/2) ν a / (8 b^(3/2) m n²).

Here p and q depend on L,P alone. On each sign component
use the corresponding analytic signed formula in place of
the absolute value. The error is uniform in the complex
domains after shrinking them. In particular q stays positive
and bounded away from zero on the real ranges.

## 2. Integrating the slow part exactly

At fixed L,P the derivative W_G has absolute value bounded
below, since |G| is bounded below. For each nearby real value
w solve W(L,P,G,g) = w for G = F(L,P,w,g), taking the branch
near the initial sign of G. This works for the full angle
circle and fixed complex collars by the implicit function
theorem. More explicitly, at ε = 0 invert the quadratic on
that sign branch. On a fixed sufficiently small disk about
this inverse, Newton iteration with derivative frozen at the
unperturbed root is a contraction for small ε. These local
inverses agree where they overlap by uniqueness.

The mean of F over g has derivative in w bounded away from
zero, since W_G has constant sign and is bounded above in
absolute value. Use that mean as the new slow action U.
Solve for w = Z(L,P,U) by the same argument. Then

    F(L,P,Z,g) = U + O(ε²),
    Z = (p+q U²)/|C|³ + 3ε U(p+q U²)/(C |C|³) + O(ε²).      (2)

Use the coefficient identity in the chemlean file with
y = |C| and signed input sign(C) U. The term through order
ε has no g dependence, so
both inversions differ by O(ε²) from the inversions using
the rational leading term alone. The estimate holds with
any fixed number of derivatives on smaller domains by Cauchy.

To check canonicity integrate F(L,P,Z,g)−U from 0 to g to
obtain a periodic function T of size O(ε²). If x,y denote
the old fast angles, use generating function

    x L + y P/ε + g U + T(L,P,U,g).

The old actions are its derivatives in x,y,g and the new
angles are its derivatives in L,P/ε,U. Taking the exterior
derivative of this differential proves the symplectic
identity. The angle map is the identity plus O(ε²) with
bounded analytic inverse on a smaller strip, by contraction.
This change keeps L,P exactly. If the inner masses agree,
the g-dependent errors in (1) start at O(ε³) in W by
note 53, so G−U is O(ε³) in that case.

Thus on the reduced space we have the exact representation

    H = H₀(I) + R(I,θ),         I = (L,P/ε,U),
    H₀ = A(L) + ε² B(P) + ε⁶ Z(L,P,U),
    |R| ≤ C₁ exp(−λ/ε³).                                      (3)

Use a fixed complex margin in the **scaled** actions L,P,U.
In particular fixed smaller neighbourhoods also fit in the
canonical actions I. All estimates below are uniform on
slightly smaller real ranges. We work up to first exit
from them.

## 3. Two geometric bounds

Write Ω = ∇_I H₀. Its first component stays positive and
bounded away from zero. First the map

    (L,P,U) ↦ (H₀, Ω₂/(ε³ Ω₁), Ω₃/(ε⁶ Ω₁))                    (4)

has a uniformly Lipschitz local inverse on balls of fixed
radius. Its limiting rows are the derivatives of

    A(L),      B′(P)/A′(L),      2 q U/(|C|³ A′(L)).

This is triangular with nonzero diagonal bounded away from
zero. The derivatives converge uniformly to these expressions
with C as parameter. Bounded second derivatives on a collar
give the uniform size of the balls, by comparing each map
to its linearization.

Second, in every unit direction v in **canonical** actions,

    max over j = 1,2,3 of |∂ᵥʲ H₀| ≥ c₁ ε⁷.                    (5)

Here is the reason for going to third order. Suppose the
first two derivatives are each at most ε⁷ in absolute
value. The second is

    A″ v₁² + ε⁴ B″ v₂² + O(ε⁶).

Both displayed coefficients before scaling are negative,
bounded away from zero in absolute value. Thus v₂ = O(ε)
and v₁ = O(ε³). The first derivative now gives v₁ = O(ε⁴),
since Ω₂ is O(ε³) and Ω₃ is O(ε⁶). Therefore |v₃| tends
uniformly to one. The third derivative is

    A‴ v₁³ + ε⁵ B‴ v₂³ + ε⁶ (v₃³ Z_UUU + O(ε²)).

The last error uses |v₁|+ε|v₂| = O(ε²). By (2),

    Z_UUU = 18 ε q / (C |C|³) + O(ε²).

All other terms in the third derivative are O(ε⁸) or
smaller. The leading coefficient is bounded away from
zero, proving (5). All fourth derivatives are uniformly
bounded, since the Hamiltonian in (3) has a fixed collar.

## 4. An orbit hitting at most one short resonance somewhere

Let Q = floor(exp(λ/(2000 ε³))) and r = Q⁻¹². For small ε
the defect is at most Q⁻¹⁰⁰⁰. Call a nonzero integer vector
k short if its sum of absolute coordinates is at most Q.
At any action p call a short vector resonant if

    |k·Ω(p)| ≤ Q⁻⁸.

Consider a connected time interval containing zero of
length at most exp(Q^(1/4)), up to first exit as above.
Suppose at **some** time in the interval all resonant
vectors at the action p span a space V of dimension at
most one. All short vectors outside V satisfy

    |k·Ω| ≥ Q⁻⁹

on the complex polydisc of radius r about p. Indeed the
change is at most a constant times Qr. Apply note 56 with
cutoff Q in each time direction from this time. As long
as the orbit stays inside the real half-polydisc, its
displacement projected on the orthogonal complement of V
is at most Q⁻¹⁰⁰.

We claim the orbit cannot even reach Euclidean distance
r/3 from p. For dim V = 0 this is immediate. Otherwise
let v be a unit vector along V, signed so the projection
at a putative first exit at distance r/3 is positive. By continuity the trajectory
has reached each projection i t along v for i = 1,2,3,
where t = r/12. Each action at those times is within
Q⁻¹⁰⁰ of p+i t v. Conservation of the full energy and the
gradient bound imply

    |H₀(p+i t v)−H₀(p)| ≤ C₂ Q⁻¹⁰⁰.

Expand to third order along v with remainder O(t⁴).
The three-by-three matrix with rows (i,i²/2,i³/6) is
invertible by the difference identities in the chemlean
file. Thus for j = 1,2,3,

    |∂ᵥʲ H₀(p)| ≤ C₃ (Q⁻¹⁰⁰+t⁴)/tʲ ≤ C₄ Q⁻¹².

This contradicts (5). Hence the entire time interval on
both sides of that point lies in the claimed ball. Only
this one local normalization is needed in this case.

## 5. An orbit always on at least two short resonances

Otherwise at every time two independent short vectors k,l
are resonant. The integer normal n = k × l has length
between 1 and Q². By the triple product identity

    |n × Ω| ≤ 2 Q⁻⁷.

Since |Ω| is bounded below, Ω/|Ω| lies within C₅ Q⁻⁷
of one of the signed unit normals. Distinct possible
directions are separated by at least Q⁻⁴. For nonparallel
normals use the nonzero integer cross product and divide
by their lengths. Opposite directions are separated by two.
For large Q the neighbourhoods are disjoint. By continuity
there is a **single** such direction throughout the interval.

Consequently both frequency ratios with denominator Ω₁
vary by O(Q⁻⁷). H₀ varies by at most 2 Q⁻¹⁰⁰⁰ by energy.
Use (4) to bound the change of L,P,U by O(ε⁻⁶ Q⁻⁷).
The local inverse suffices, since a first departure from
its fixed ball contradicts this same bound.

## 6. Return to physical time and coordinates

In both cases the change of L,P,U is smaller than any
fixed power of ε. This prevents exit from the enlarged
ranges. The angles are on compact circles and the original
states in the corresponding chart stay away from all
collisions. Continuation therefore gives both intervals
from zero of length exp(Q^(1/4)). Each length exceeds
exp(exp(c/ε³)) for any fixed c with 0 < c < λ/8000,
once ε is small enough.

Equation (2) and the slow action substitution keep the
change of G to O(ε²), or O(ε³) for equal inner masses.
The return to physical variables is exactly the one in
note 53, section 4. In particular I there, the **specific
inner energy**, changes by O(ε⁶). Angular momentum and
energy then give all the element estimates in that note.
Counting turns loses at most a factor of order ε³ and
two cycles, absorbed by a decrease of c. This proves
the claimed time and count, including on the rational
families since their scaled eccentricities are fixed
strictly between zero and one. In particular section 7 of
note 53 gives opposite signs at S1. When v = 1/10 the
value of Φ is positive at every outward crossing for
doubly exponentially many returns. At v = 2/5 it is
negative throughout the corresponding list of crossings.

At any fixed S the allowed cutoff Q is finite. Taking Q
to infinity at that same S would require control of the
defect in (3) at all smaller scales. Nothing here proves
that a trajectory stays confined through that limit.
