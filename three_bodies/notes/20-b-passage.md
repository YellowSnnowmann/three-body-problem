# 20. Through periapsis and back, near the escape threshold

[Note 19](19-b-phase.md) stopped at re-entry. Here is a way through the
next periapsis for a **planar, well separated** triple, including orbits
with arbitrarily small outer binding. The estimate controls both the
binding and the inner spin for exponentially many complete passages.
It is finite. It does not prove STAY.

This is a hand argument for review. The scalar checks are
[b_delaunay](../b_delaunay.totum.py), [b_polar_clock](../b_polar_clock.totum.py),
[b_apsidal_mean](../b_apsidal_mean.totum.py) and
[b_periapse](../b_periapse.totum.py). The canonical coordinates, analytic
estimates, interpolation, bootstrap, and joins to the physical motion
are by reading. I read the relevant parts of notes 13 on
[spin](13-j-nohit.md) and [averaging](13-j-secular.md),
[14 on nested orbits](14-b-nested.md), [15](15-b-excursion.md),
[18](18-b-kepler-mean.md) and 19. I used no external paper and make no
claim of priority.

## 1. Two rational families

Take gravity 1, masses 1,3,2. The first pair starts with displacement
(1,0) and relative velocity (0,5/2), centre at rest at the origin.
For a large integer N, put the third at 3N² times a unit vector d,
with velocity 2/N times the counterclockwise quarter turn of d.
Both choices below have negative total energy and exactly zero outer
two-body energy.

* For d = (1,0), there are at least **exp(c N³)** complete returns with
  no hit at 1/1000. Throughout them the diameter is O(N⁶).
* For d = (0,1), the third escapes with speed to spare without a hit.

Here c > 0 is independent of N. Both results are for **all sufficiently
large N**. I do not give an effective threshold for the exponential count
or decide the first case forever. [Note 21](21-b-circuit.md) gives a
separate explicit polynomial count and escape test. [The calculator](../b_periapse.py) evaluates the exact inputs
and leading coefficients only.

The main difficulty is that the time between turns blows up near escape.
Instead count turns using a clock that runs slowly at great distances.
After removing the fast inner phase to exponential accuracy, the remaining
return map has just two variables. Its first nonzero motion is a rotation
with rate bounded away from zero. A second approximate integral then keeps
the spin away from the hit value.

## 2. Variables and scope of the estimate

Write t > 0 for the small parameter, **not time**. Use physical time s.
Let κ be gravity times the pair mass, K gravity times total mass, n and f
the inner and outer reduced masses, and ν the product of the two inner
mass fractions. Use planar prograde orbits with positive angular momenta.
The inner actions are L = n√(κa), G = L√(1−eᵢ²), for semimajor axis a
and eccentricity eᵢ. Use mean anomaly ℓ and periapsis longitude γ.
Work on compact subsets of 0 < G < L. Thus the inner ellipse is neither
radial nor circular. Its minimum separation is to exceed the hit distance
by a fixed amount on the starting compact set.

For the outer Jacobi vector Y, let R = |Y|, V = dY/ds, θ its longitude.
Set

    w = 1/(t² R),    p = (dR/ds)/t,    j = t (Y × V),
    B = (p² + j² w²)/2 − K w.

Start at p = 0 on the **larger** w branch near w = 2K/j², with j
in a compact positive interval and |B| sufficiently small. This is a
periapsis. We keep the orbit near the parabolic conic, away from the
circular outer conic. The constants below may depend on the compact sets
and the masses. Allow fixed slightly larger compact sets for estimates.

There is a corrected scaled binding variable b, with negative sign for
a bound outer orbit. It is defined after (3) below. At the initial point
in the original variables it satisfies

    b = B − t⁴ w³ Kν [3 d·M d − tr M]/2 + O(t⁶),             (1)

where d = Y/R, and M is the inner Kepler time average of qq from note 18.
Here and below qq means the outer product of the displacement with itself.
There is c > 0 such that for small t the following hold.

* If b ≤ −exp(−c/t³), the next exp(c/t³) turns of each kind occur.
  Throughout, G changes by O(t), the inner separation stays above the
  cutoff, the pair remains nearest and R ≤ C/(t² |b_initial|).
* If b ≥ exp(−c/t³), the third escapes with positive speed and no hit.

Integer counts can be rounded down. The assertions concern the actual
motion. No lower bound independent of t on |b| is assumed. A bound that
loses inverse powers of |b| in its per-turn error would be inadequate here.

### Canonical coordinates

For eccentric anomaly E write c₀ = cos E, s₀ = sin E, β = G/L.
In the frame at γ the pair's position and canonical momentum are

    q = a(c₀−eᵢ, β s₀),    P = (L/a)(−s₀, β c₀)/(1−eᵢ c₀).

Substitution gives P·dq = L dℓ + G dγ + d(2L eᵢ s₀), with
ℓ = E−eᵢ sin E. The coefficients in dL, deᵢ, dE, dγ are
2eᵢ s₀, L s₀, L(1+eᵢ c₀), G. These formulas give analytic coordinates
on fixed small complex neighbourhoods of the real compact sets, since
1−eᵢ cos E has a positive minimum and the angles are periodic.

The outer canonical one-form is (f/t)(p d(1/w) + j dθ). In the bracket
with convention dF/ds = {F,H}, the outer part is t/f times the usual
bracket for (1/w,p), (θ,j). In particular the radial part uses
−w² ∂w in place of ∂_(1/w). It extends through w = 0.

The exact Hamiltonian takes the form

    H = h(L) + f t² B + t⁶ w³ U,
    h = −n³ κ²/(2L²),      U = U₀ + O(t²),
    U₀ = −f Kν [3(q·d)²−|q|²]/2.

This follows by expanding the two inverse distances after factoring out
t²w. The offsets enter as t²w times a bounded vector, and their first
moment cancels. The quotient U is analytic even at t = w = 0. Negative
w is used only for analytic continuation. Rotation symmetry means dependence
on γ, θ only through g = γ−θ. Thus J = j + tG/f is constant.

## 3. Removing the inner phase with an exponential error

On slightly smaller fixed domains we make a canonical change, preserving
J, such that the Hamiltonian is

    h + f t² B + t⁶ w³ (Z + D),                                  (2)
    Z independent of ℓ,    Z = ⟨U₀⟩ + O(t²),    |D| ≤ C exp(−a₀/t³).

Angle brackets mean the ℓ average. Here a₀ > 0. These estimates hold
also for a fixed number of derivatives in the phase variables on a
further smaller domain. We need an extra uniformity for section 6.
For each target t fix the number of averaging steps. Replacing t in the
construction by a complex parameter λ with |λ| ≤ 2t gives analytic
functions, including at zero. Bounds with an explicit power of t in
the construction use the corresponding power of |λ|. The exponential
bound uses the target t.

Here are details of the iteration. Use supremum norms on nested complex
neighbourhoods of the compact real variables, including strips for angles.
Include the whole unperturbed outer circuit and a fixed collar across
w = 0. All domains keep h' bounded away from zero. Write the current
perturbation as λ⁶ w³(Z + D), starting with Z = 0 and D = U. For
d₀ = ||D|| integrate

    h'(L) ∂ℓ χ = D−⟨D⟩

with periodic zero-mean primitive. Integration on a strip costs at most
a fixed constant times d₀, by one bounded horizontal and vertical path.
Use the time-one flow of λ⁶w³χ as the change from new to old coordinates.
Its first bracket with h in the pullback of H subtracts
λ⁶w³(D−⟨D⟩). Add ⟨D⟩ to Z.

For a domain loss δ ≤ 1 the new remainder, after factoring λ⁶ w³, obeys

    d_new ≤ C ( |λ|³/δ + |λ|⁶ (||Z|| + d₀)/δ² ) d₀.           (3)

Indeed Cauchy's estimate costs C/δ per derivative, using a fixed fraction
of the loss each time. The bracket with f λ² B uses only the outer part
and one derivative on χ. The bracket with the perturbation uses at most
two derivatives in total. For h take the second-order integral remainder
using its already computed first bracket, with the same two-derivative
bound. For the other terms use the first-order integral remainder along
the flow. No division by a small w is needed. Radial differentiation
of w³ comes with w², and the angular derivatives preserve the factor.
The displacement of the flow in a unit interval is ≤ C |λ|⁶ d₀/δ.
Its w component is O(|λ|⁷ |w|⁵ d₀/δ), so the transported w³ factor
costs at most a fixed multiplier. These bounds also give existence within
the reserved collar when C |λ|⁶ d₀/δ² is small. Symmetry is preserved
at every step since averaging and the primitive commute with rotation.

More explicitly, let X act by bracketing on the right with λ⁶ w³χ,
let Φᵤ be its flow, and write ||F||₃ = sup |F/w³| for a divisible
function, taking the analytic quotient. With a common constant C₀
depending only on the starting collar, h and the masses, the following
bounds hold after spending half the loss, by the product rule above.

    ||X(f λ² B)||₃ ≤ C₀ |λ|⁹ d₀/δ,
    ||X(λ⁶ w³ F)||₃ ≤ C₀ |λ|¹² ||F|| d₀/δ².

The second estimate uses two ordinary Cauchy bounds on the original
domain, including the L derivatives of both F and χ. For 0 ≤ u ≤ 1
the ratio |w(Φᵤ)/w| is at most exp(C₀ |λ|⁷ d₀/δ) by the w equation.
The flow stays within the half-loss collar if C₀ |λ|⁶ d₀/δ² ≤ 1/4,
increasing C₀ to dominate the vector norm. After removing the new
average, the entire unscaled remainder is

    ∫₀¹ [X(f λ² B) + X(λ⁶ w³(Z+D)) + (1−u) X²h] ∘ Φᵤ du.

In the second estimate one can use F = −D+⟨D⟩ for X²h. Composition
multiplies each weighted norm by at most the cube of the ratio bound,
which is at most 8 for small t. Division by |λ|⁶ gives (3), for
example with C = 32 C₀. At λ = 0 use the removable extension.

First take one step with fixed loss, leaving d₁ = O(|λ|³). Then take
floor(c₁/t³) steps sharing a fixed additional loss equally. For small
fixed c₁ the factor in (3) is below 1/2 uniformly on |λ| ≤ 2t. Indeed
||Z|| stays bounded by the geometric sum of the d's. This proves (2).
Summing the displacements of the first step and the rest gives O(|λ|⁶)
in the inner coordinates and O(|λ|⁷) in the scaled outer coordinates.
The w change is O(|λ|⁷ |w|⁵). The inverse change obeys the same bounds
by the reverse flows on a smaller collar.

Use the transformed variables from now on. With H the conserved energy,
put

    b = (H−h(L))/(f t²) = B + t⁴ w³(Z+D)/f.

The change in B from the original scaled coordinates is O(t⁷). The
coefficient Z+D differs from the original ⟨U₀⟩ by O(t²) on the target
real domain. The inner average is the Kepler time average because ℓ
increases at the constant rate h'(L) on the unperturbed ellipse.
Substitution yields (1). In particular b need not
be constant. Its definition uses the transformed L, and its small change
will be controlled even when an outer period is very long.

## 4. A regular clock and a return map

Fix J and write j = J−tG/f. Substitution in the one-form leaves the
angular term G dg after dropping the constant multiple of dθ. First omit
D, so L is fixed. Use the clock dτ/ds = t³ w². With a prime denoting
d/dτ the equations become

    w' = −p − (t⁴/f) w³ Z_p,
    p' = j²w − K + (t⁴/f) ∂w(w³Z),
    g' = −j + t³ w Z_G,             G' = −t³ w Z_g.               (4)

The G derivative here includes j = J−tG/f. These are analytic through
w = 0. Treat L, J and the scaled energy b as parameters. At p = 0 solve
B+t⁴ w³ Z/f = b for the larger w root by the implicit function theorem.
At t = 0 the solution of (4), starting there, is

    e = √(1+2bJ²/K²),       φ = Jτ,
    w = K(1+e cos φ)/J²,    p = K e sin φ/J,     g = g₀−φ.

Choose |b| small enough that 3/4 < e < 5/4 throughout the enlarged
parameter range. The two zeros of p per circuit are simple, with
p' = ±K e. In particular at b = 0 the passage through p = w = 0
is regular in τ. The continued orbit at b = 0 is **not** a physical
return from infinity.

Integration up to the next periapsis p = 0, p' > 0 defines a map
F on (g,G), lifting g by adding 2π to its final value. It is analytic
on smaller fixed complex domains in the variables and parameters,
including |λ| ≤ 2t as in section 3. To see uniformity, the limiting
circuit has bounded duration and lies inside the chosen domains.
The field and its derivatives are uniformly bounded on a collar.
Picard iteration on finitely many short intervals gives analytic
dependence there, and the final hitting time follows by the uniform
nonzero derivative of p. On the real circuit the two sign changes
are unique by the derivative signs near the zeros and separation from
zero elsewhere.

For real b < 0 the continued map is the physical return map of the
averaged system. Indeed w = 0 would give b = p²/2 ≥ 0. It is **exact
symplectic** on the section. At fixed L and J the reduced primitive is
G dg + (f/t) p d(1/w), restricting to G dg on the section. Varying
the integral of this primitive along a return gives the endpoint
difference of the primitive, because the interior term is the variation
of the Hamiltonian at fixed energy integrated in time, hence zero.
For detail, put α = G dg + (f/t) p d(1/w) on the reduced space,
where L,J are fixed and the cyclic ℓ and overall rotation have been
removed. Parametrize every path x on a common interval [0,1], so
ẋ is a scalar multiple of the reduced Hamiltonian field. Varying
∫ α(ẋ) gives [α(δx)] at the endpoints plus ∫ dα(δx,ẋ).
The latter is zero because dα(δx,X_H) = dH(δx) = 0 on this fixed
energy surface. The parametrization includes the variable return time.
The integral is single valued on the cylinder by periodicity. Therefore
F*(G dg)−G dg is closed and has zero period around the angle. These two
identities extend analytically to the whole small b interval and the
complex parameter disk, including λ = 0. Only the identities are
continued. No action integral at w = 0 is required.

## 5. The first motion on the section

Use the Hamiltonian notation X_A = (A_G,−A_g) in the order (g,G).
On the fixed domains the map has the expansion

    F_λ = id + λ³ X_A + O(λ⁴),
    A = −π f K² ν tr M /(2 J³),     tr M = a²(1+3eᵢ²/2).        (5)

Here is why the order-one rotation does not leave any lower powers of
λ. During a circuit G changes by O(λ³), so j varies by O(λ⁴).
Freeze j at its starting value. The w,p system differs from that fixed
conic by O(λ⁴), including its initial root and its final time. Thus the
integral of −j in g' is −2π + O(λ⁴). To obtain the cubic coefficient
in (4) it suffices to integrate the g,G Hamiltonian field of w⟨U₀⟩
on the λ = 0 circuit. Its dependence on G through j disappears at
λ = 0. The change from g to g₀−φ is a translation.

In the frame of the inner ellipse, write d for the outer direction.
Then ⟨U₀⟩ = −f Kν (3 d·M d − tr M)/2. Over 0 ≤ φ ≤ 2π,
the matrix integral of (1+e cos φ) dd is π Id, for every initial
orientation. Indeed its trace is 2π and both second harmonics integrate
to zero, by the primitives in b_apsidal_mean. Using w dτ =
K(1+e cos φ) dφ/J³ gives (5). The trace is from note 19 or directly
from the eccentric anomaly. Since eᵢ² = 1−G²/L²,

    A_G = 3π f K² ν a² G/(2 J³ L²) ≥ c₂ > 0

on our real compact set. This lower bound will keep the spin close
even though the phase can move around the entire circle.

## 6. An approximate integral for many passages

We need an error exponentially small in 1/t³ per return, uniformly up
to the parabolic threshold. Here is a finite construction. It is
important that the map is exact symplectic. A small constant translation
of G would preserve area and could accumulate on every return.

Write T for pullback by F_λ and Δ = T−1. Formally in λ, Δ raises order
by at least three. Thus in each degree there are only finitely many terms
in

    D₀ = log T = Σ_{k≥1} (−1)^(k+1) Δ^k/k.

This acts as a vector field on functions. Indeed for formal u define
T^u = Σ binomial(u,k) Δ^k. In each degree this is polynomial in u.
For nonnegative integers u it is ordinary pullback by the iterated map.
Consequently substitution of the two transformed coordinates gives T^u
on every analytic function, by the polynomial identity in each degree.
Use the lift for the angle. Differentiate at u = 0 to get the assertion.
Apply the same argument to the transformed primitive minus G dg.
At each degree its coefficients, their exterior derivatives and the
integral along the fixed angle circle are polynomials in u. For all
nonnegative integers u the latter two vanish by exactness of the
iterates, hence they vanish identically. Thus each coefficient of D₀
is Hamiltonian.
Explicitly, for velocity (v_g,v_G) the derivative of the pulled-back
one-form is v_G dg − v_g dG + d(G v_g). Hence v_g dG − v_G dg is exact.
Integrate it from a fixed base point to get a periodic formal Hamiltonian H₀
with leading term λ³ A up to a parameter-dependent constant. All iterates
here are formal germs at λ = 0, so no invariant complex domain for
infinitely many iterates is being assumed.

Since D₀ H₀ = 0 and exp(D₀) = T formally, the Taylor polynomial I of
H₀/λ³ through degree 3m−3 satisfies

    I∘F_λ − I = 0 through degree 3m−3.

Take m = floor(c₃/t³) with fixed c₃ sufficiently small. We give the
bounds needed to turn this formal identity into a real estimate.

* To compute the vector coefficients through degree 3m it suffices to use
  the first m differences in log T on the two coordinates. Their first
  difference is λ³ X_A + O(λ⁴) on the disk |λ| ≤ 2t. With a fixed loss
  of domain the second difference is O(|λ|⁶), by integrating the first
  derivative on the segment of length O(|λ|³).
* Divide a further fixed collar into m equal parts. Each subsequent
  difference costs a factor at most C m |λ|³ by the same segment
  argument and Cauchy's estimate. The segment fits inside half of
  each loss and the factor is ≤ 1/2 for small c₃. Thus the finite
  logarithm on coordinates is λ³ X_A + O(λ⁴) uniformly on |λ| ≤ 2t.
* On |λ| ≤ 3t/2 its Taylor polynomial through degree 3m obeys the same
  bound, by summing the geometric majorant of the coefficients of the
  remainder divided by λ⁴. Integrating the resulting exact one-form
  along bounded paths in one period gives I = A + O(|λ|), with the
  constant of integration chosen accordingly. In detail, if the
  remainder divided by λ⁴ has supremum M on the larger disk, its
  truncated series on the smaller disk is bounded by 4M. Dividing
  the vector polynomial by λ³ and integrating the difference from
  X_A over paths of length ≤ D therefore costs at most 4DM |λ|. On smaller fixed collars
  its phase and parameter derivatives, including b and L, are uniformly
  bounded.
* The defect I∘F_λ − I is therefore uniformly bounded on |λ| ≤ 3t/2
  on a smaller fixed domain. Its vanishing Taylor coefficients imply
  that at λ = t it is at most C (2/3)^(3m−2), by the maximum principle.

In particular there is a₁ > 0 independent of b and t such that

    I = A + O(t),        |I∘F_t − I| ≤ C exp(−a₁/t³).           (6)

No convergence of an infinite series of corrections has been used.

## 7. Restoring the fast phase and counting physical returns

Restore D in (2). In (4) replace Z by Z+D, taking partial derivatives
at fixed ℓ. The fast angle has an unbounded rate as w tends to zero.
It never has to be compared between trajectories. For real w > 0 the
errors in the displayed slow equations are uniformly exponentially
small for every value of ℓ. Moreover

    L' = −t³ w D_ℓ,      b' = −h'(L) L'/(f t²).

Thus L and b drift by at most C exp(−a₀/t³) per bounded τ interval.
We can reduce the positive exponent to absorb any fixed polynomial
factors. The physical starting section is displaced by O(t⁷) in p
under the coordinate change. Since p' is uniformly positive there,
move to the nearby transformed section, allowing a short backwards
extension if needed. The drift bounds apply there too. The true initial
point is a physical minimum of R by the positive sign of its original
p' from (4) with U in place of Z.

For a negative starting b with margin as in section 2, first work up
to the loss of half this margin or an exit from the enlarged compact
set. Then w cannot approach zero on this interval. In fact

    b ≥ −K w − C t⁴ w³ ≥ −C' w,

so w ≥ |b_initial|/(2 C'). Each bounded τ interval has finite physical
duration. At the transformed section the actual w differs from the
averaged root for its current L,J,b by O(exp(−a₀/t³)), by transversality.
Over one circuit compare the slow coordinates with (4) frozen at those
parameters. Integrating the difference inequality with bounded Lipschitz
constant for the averaged field gives an exponentially small error,
including the time of the next section by the derivative sign there.
This uses only a bounded τ interval, independent of the lower bound on w.
In particular the map for g,G differs from F_t by an exponentially
small amount. The compact domain for w,p can be chosen with a fixed
collar around all these conics, so these variables cannot exit first.

Applying (6) at successive sections, including the change in its
parameters, costs at most C exp(−a₂/t³) per passage for some a₂ > 0.
Take c in section 2 smaller than one fourth of min(a₀,a₁,a₂).
Summing up to twice exp(c/t³) passages still gives changes of L,b,I
smaller than exp(−2c/t³) for small t. These bounds hold for L,b also
between sections. From (5)–(6), the bounded derivatives in the parameters
and the lower bound on A_G we obtain

    |G−G_initial| ≤ C t

at sections. Between them G changes by O(t³) by (4). Thus neither
the half-margin nor the spin and action collar can be lost, by induction
on passages and continuity within each one. The osculating inner
periapsis a(1−eᵢ) remains above the cutoff, even in the original
variables. The far distances grow at least as a constant times t^−2.
These facts supply continuation until the stated number of returns.

The original p differs by O(t⁷) and its derivative has the same strict
sign near both zeros, by the original equations with U. The two clocks
differ by a positive factor near one. Hence there is a physical maximum
and minimum in each corresponding pair of crossing windows. The spare
factor two in the count covers the endpoint windows.

For positive initial b use the same bounded-τ comparison on the first
outgoing half, while w > 0. It must reach w = 0 in finite **clock**
time. Otherwise it reaches the neighbourhood of the second zero of
p, where p' is negative and forces a zero. This is impossible since
there b = −K w + O(w²) ≤ 0 at p = 0 for small w. Here the b interval
was chosen small enough that the entire second crossing window lies
in that region. More explicitly, the conic has opposite signs of p
at the two ends of this window with uniform slack, and the comparison
persists up to either end or w = 0. At w = 0 the limiting p is positive
since b retained at least half its initial margin and p² tends to 2b.
The physical time integral ∫ dτ/(t³w²) diverges since w has bounded
derivative. The outer speed tends to a positive value, the inner
separation stays safe by the same one-passage bounds and there is no hit.

## 8. Applying the result

For section 1 set t = 1/N. Then K = 6, ν = 3/16, j = 6, w = 1/3
and B = 0. The inner a is 16/7, its eccentricity 9/16 and its
periapsis 1. The total energy tends to −21/32. In the initial axes

    M_xx = a²/2 + 2(9/7)²,     M_yy = (a²−(9/7)²)/2.

By (1) the two values of b are respectively

    −(985/4704) t⁴ + O(t⁶),       (115/2352) t⁴ + O(t⁶).

Both dominate the exponentially small excluded interval. This proves
the claims for large N. The [tests](../../tests/test_b_periapse.py)
check the exact inputs and the coefficients. They do not evaluate the
remainders at any particular N.

The new control through periapsis uses large angular momentum and a
persistent hierarchy. It does not cover a passage in which the three
distances become comparable. Even here a fixed positive error per
passage can accumulate over infinitely many revolutions. Neither bound
settles the general decision question.
