# 105. How the binary changes over a distant return

All eight trips of [note 37](37-b-transit.md) have a definite net
change in the binary's specific spin and osculating pericentre.
On draw 1965 the squared spin is increasing at both crossings of
the section, yet it decreases over the trip. The close encounter
between the two trips of 554 also goes against the exterior trend.

I read notes [18](18-b-kepler-mean.md), 37, [49](49-b-trip-clock.md),
[50](50-b-inner-phase.md) and [51](51-b-reentry-box.md), the Jacobi
and clock code and the saved sample. No external paper is used.
[Chemlean](../b_trip_impulse.chem.py) checks five algebraic steps.
The mechanics, norm bounds, integrals and joins to the
[interval code](../b_trip_impulse.py) and earlier prefix checks
are by hand. Floats choose the original fractions only.

## 1. Integrating the torque

Use the notation and hypotheses checked by the clock of note 49,
with total mass and G one. Write N = Y/R, S for the section radius,
M for the maximum radius, r₊ for the pair size bound and
d = 1−r₊/S. The inner mass is m, outer mass c, inner shares α, β
in index order, ν = αβ and λ = α−β. Write q for second minus first,
u for its velocity, s = q × u, a for the semimajor axis and A for
the eccentricity vector. For a vector X define

    T₂(X,N) = (X·N) X × N,
    T₃(X,N) = (5(X·N)²−|X|²) X × N.

Use the same notation for their symmetric multilinear extensions
in X. With the tide of note 90 section 2,

    s′/(3c) = T₂(q,N)/R³ + λ T₃(q,N)/(2R⁴) + error,
    |error| ≤ (4/3)(1−3ν) r₊⁴/(dR)⁵.

Indeed expand the two fields at offsets −αq and βq through
second order. The third derivative of the field costs 24/(dR)⁵
by note 49. Use α³+β³ = 1−3ν and take the cross product with q.

At each instant take the Kepler time mean of both tensors of q,
holding N fixed. With b = aA, symmetric products and e = |A|,

    2M₂ = a²(1−e²) Id − (a/m) ss + 5bb,
    M₃ = 5b³ − (15/4)b M₂.

These are the means in note 49 written using the spin normal and
|s|² = ma(1−e²). Thus the second torque is (M₂ N) × N. For the third,
contract 5 M₃(N,N,·) minus the trace over two slots against the cross
product with N. In particular 3(b M₂)(N,N,·) is
(N·M₂ N)b + 2(b·N) M₂ N and three times the trace is
(tr M₂)b + 2 M₂ b. Here tr M₂ = a² + 3|b|²/2.

## 2. The error in using instantaneous means

Take a₊ bounding a, τ = √(a₊³/m), δ = cτ/S³, H bounding outer
specific spin and L bounding the integral of R⁻³ on both legs.
These are supplied by the energy, spin and radial bounds of note 51.
Use the primitives N₂,N₃ of note 49. Their norm bounds are
6.3 a₊² τ and 13 a₊³ τ. The errors in their time derivatives
are bounded by 810 a₊² τ δ and 2300 a₊³ τ δ respectively.

For unit X,N the two torque norms are at most 1/2 and 4.
The first uses |sin θ cos θ| ≤ 1/2. For changing N their derivative
bounds are |N′| and 14|N′|. For the first, bound the two terms by
|N′| sin² θ and |N′| cos² θ using N′ perpendicular to N.
For the second, differentiate the scalar factor at cost 10|N′|
and the cross product at cost 4|N′|. These bounds extend to mixed
unit arguments by projecting on a unit vector and using the
symmetric form argument in note 49.

Integrate the primitive derivatives by parts. Use |N′| ≤ H/R².
Each radial weight decreases from the section to the turn and
then increases back to its original value. Thus the sum of endpoint
norms and integrated kernel variation is at most

    W₂ = S⁻³ + (S⁻³−M⁻³) + H L/S²,
    W₃ = 8S⁻⁴ + 8(S⁻⁴−M⁻⁴) + 14 H L/S³.

The total error after dividing by 3c is at most

    a₊² τ (6.3 W₂ + 405 δ L)
    + |λ| a₊³ τ (13 W₃ + 9200 δ L/S)/2
    + (4/3)(1−3ν) r₊⁴ L/(d⁵ S²).

All these bounds use the lower endpoint for S and upper for M.
There is no factor proportional to the elapsed time at large R.

## 3. Pairing the two legs

Write h = Y × V, j = |h|², D = V × h − N and B = h × D.
The drift bounds for h,D,s,A and the inner binding in note 51
hold at every intermediate point by the same absolute integrals.
Put z = √(1/R−1/M), Z = 1/M + z². The radial equation gives

    |R′| = z v,     v² ∈ 2 − [j](Z + 1/M) + [−2C/S²,2C/S²],
    C = 3ν r₊²/d⁴.

Here [j] encloses j on both legs. Integrate twice the radial
acceleration −1/R² + j/R³ + O(C/R⁴) against radius from M.
The last term costs at most 2C z²/S². The code checks v² and
|D|² bounded away from zero. On each leg integrate from z = 0
to the section with positive weight 2Z dz/v for dt/R³. By note 51,

    N = (tD ± z v B)/|D|²,       t = jZ−1.

Let T(X) = (M₂ X) × X and U = (M₂ D) × B + (M₂ B) × D.
Before multiplying by 2Z dz the second moment contributes

    (t² T(D)/v + z² v T(B))/|D|⁴ ± z (jZ−1) U/|D|⁴.

The even parts add. For the mixed parts take the differences
between the two legs of jU/|D|⁴ and U/|D|⁴ separately. The same
Z and z apply to both, even for a wide slice. This cancels the
common mixed term without assuming equal elements. Evaluate the
third moment directly on both branches. Use 16 equal slices in z,
integrating the positive weight 2Z exactly on each.

## 4. What the signs measure

With inner specific energy I, the osculating pericentre p satisfies
|s|² = 2mp + 2I p² and m + 2I p = me. Hence for final minus initial,

    m(e₀+e₁) Δp = Δ|s|² − 2p₀p₁ ΔI.

Bound ΔI by total energy conservation with the binding and excess
potential bounds in note 51. The integral error is a norm bound,
so projecting on the initial s costs only |s| times this error.
Add |Δs|² to twice that projection to obtain Δ|s|².

The intervals below are rounded out after multiplication by 10⁹.
Signs in the third column refer to the three Cartesian components.
The sign of Δp here always agrees with the sign of Δ|s|².

| Draw | Step | Δs | Change in squared spin in billionths | Δp in billionths |
| --- | --- | --- | --- | --- |
| 380 | 20480 | --- | 5046 to 5135 | 3671 to 3738 |
| 554 | 20032 | +-+ | 65220 to 87428 | 52398 to 71055 |
| 554 | 28672 | +-+ | 13471 to 14007 | 10582 to 11017 |
| 1181 | 20480 | ++- | 2791 to 2970 | 1966 to 2095 |
| 1625 | 20480 | +++ | −1166 to −1037 | −779 to −691 |
| 1867 | 20480 | +-+ | 21208 to 21464 | 13469 to 13641 |
| 1922 | 20480 | -++ | −14165 to −13904 | −8643 to −8480 |
| 1965 | 20480 | +-- | −604 to −205 | −881 to −285 |

On 554 the first return and the second launch have the same pair.
Subtracting the first Δp from the difference of the two launch
pericentres puts the intervening change strictly between −0.029
and −0.028. This comparison uses both prefix boxes. It includes
everything between the two outer trips, including the close passage.

These are changes in elements. In particular the pericentre is
that of the instantaneous Kepler ellipse. Actual local minima
of the perturbed binary require separate clearance estimates.
The inputs are the saved outward boxes, conditional on their
prefix checks in note 37.

~~~sh
uv run python three_bodies/b_trip_impulse.py
uv run pytest tests/test_b_trip_impulse.py tests/test_b_reentry_box.py
uv run chemlean --sorries three_bodies/b_trip_impulse.chem.py
~~~
