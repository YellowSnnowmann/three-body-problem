# 49. Counting binary revolutions through a distant turn

The eight trips of [note 37](37-b-transit.md) all return
with the binary phase confined to less than one sixteenth of a
turn. We can count every minimum and maximum of the pair
distance during the trip. This includes the trip of draw 554
lasting over a million time units. The original time enclosure
alone allowed a range of over 135 revolutions there.

I read notes [18](18-b-kepler-mean.md), 37,
[39](39-b-reentry.md), [42](42-b-retrograde.md), and
[50](50-b-inner-phase.md), and the Jacobi and transit code.
No external paper is used. [b_trip_clock](../b_trip_clock.py)
uses rational intervals. [The chemlean file](../b_trip_clock.chem.py)
checks five scalar steps. The orbital mechanics, estimates,
integrals, polarisation of scalar identities and joins to the
interval code are by hand. The argument assumes the prefix
enclosures of note 37. Its replay checks those separately.
The float generator only selected the exact fractions.

## 1. Measuring the two legs from the turn

Use the variables of note 50 with G and total mass one.
Write α and γ for the pair mass shares in index order,
q pointing from the first to the second. Set ν = αγ,
λ = α−γ, n = mν, c = 1−m, f = mc. Take the pair radius
bound r₊ and the bound H on outer specific spin from note 37.
Subscripts 0 and * refer to launch and maximum radius.
S is the launch radius, M the maximum. Use

    h = Y × V,   j = |h*|²,   β = −B* = 1/M − j/(2M²),
    d = 1−r₊/S,   P = ν r₊²/d³,   C = 3P/d,
    |W| ≤ C/R⁴,   |Ψ| ≤ P/R³,   |U| ≤ 2cr/(d³ R³) ≤ 2.3cr/R³,
    R″ ≤ −g/R²,   g = 1−H²/S−C/S² > 1/2.

As in note 50, on either leg from X to the turn the integral of
R⁻³ over positive time is at most X^(−3/2). On ascent from S
it is also at most R′₀/(g S) by the acceleration bound. Also integrate
with speed √(2g(1/R−1/M)) to get the bound
2(w³/3+w/M)/√(2g) with w = √(1/S−1/M).

Multiply the least bound by Tₕ = 3P/2 to bound |h−h*| from
the torque. Indeed writing X for a point on the segment
Y+γq to Y−αq, one has |Y × q| = |X × q|. The difference
of the inverse cubed lengths has derivative along this
segment of absolute value 3|X·q|/|X|⁵. Multiplying by
ν |X × q| and using |sin θ cos θ| ≤ 1/2 gives |h′| ≤ Tₕ/R³.
Use g = 1/2 first and refine. All constants use safe endpoints, in particular a lower
bound for S in denominators of error bounds.

Compare to a Kepler orbit with the **same β and j at the turn**.
Put z = 1/R−1/M. Its squared radial speed is

    w² = 2z − j (1/R² − 1/M²).

Both w² and R′² are at least 2gz. In the integral of twice
the radial acceleration from M back to R, the difference of
the angular terms costs at most 2H Tₕ X^(−3/2)/X³ in acceleration
at X. The other error is at most C/X⁴. Thus

    |R′²−w²| ≤ 2z (C+2H Tₕ/√S)/R².

Divide by |R′|w(|R′|+w) with w positive. The integral of
1/(R²√z) is 2√(1/S−1/M) from S to M. Adding the two legs,
the time error is bounded by

    (C+2H Tₕ/√S) √(2(1/S−1/M)/g³).

The comparison duration is the integral in note 37 with
diameter 1/β and smaller turning radius j/(1+√(1−2jβ)).
The code checks j < S and 2S(1−βS) > j over the whole
box, using concavity in S for the second test. The duration
decreases in each of S, β, j. Hence it suffices to evaluate
two corners. To see this, put D = 1/β, l the smaller radius,
y = (S−l)/(D−2l) and w = √(y(1−y)). The duration is

    2√(D/2) [D (π/2−arcsin √y) + (D−2l)w].

Increasing S shortens the integral. At fixed D the derivative
of the bracket in l is (l−D y)/((D−2l)w), as checked in
[b_averaging](../b_averaging.chem.py). The numerator equals
D(j−S)/(D−2l) < 0. At fixed l the derivative in D is
π/2−arcsin √y + w + S y/((D−2l)w) > 0. Finally l increases
with j and is nondecreasing in β. The main remaining source
of uncertainty is β, since the period scales as β^(−3/2).

## 2. Work on the way out

Note 50 gives

    |B+β| ≤ L/R³,     L = C (1/3 + H/√S).
    I = (E−f(B−Ψ))/n,     a = −m/(2I) ≤ A,
    A = −mn/[2(E+f(β+(L+P)/S³))].

Here a is the instantaneous semimajor axis. Check positivity
of A from the preliminary upper bound on β. From L/S² ≤ 1/8
and C/S² ≤ 1/100 we get |V| ≤ 1.5/√R and |V′| ≤ 1.01/R².
For F(Y) = 1/|Y| the k-th derivative has multilinear norm
at most k!/R^(k+1). Indeed with D = Y/R and t uniform on the
unit circle perpendicular to D, near x = 0,

    F(Y+x) = average 1/(R+D·x+i t·x).

Expand in powers of i t·x over R+D·x. Odd powers average to
zero, and the average of cos^(2k) is binom(2k,k)/4^k by
expanding in complex exponentials. Summing gives the inverse
square root of (R+D·x)²+|x−D(D·x)|². The derivative bound
follows since |D·v+i t·v| ≤ |v| for real v. In
higher dimension this directly bounds repeated directions
by restricting to a plane. For a symmetric form, a tuple
of unit vectors maximizing the absolute value can be taken
parallel. Among maximizers take one maximizing the sum of
squared pairwise inner products. For a nonparallel pair
v,w the form on v,w is a convex combination of its values
on the repeated unit directions of v+w and v−w, with a
minus sign on the second and weights |v±w|²/4. Both must
maximize in absolute value. With these weights the sum of
squared products with the other vectors is unchanged on
average, while the pair's own squared product increases to
one. This contradicts maximality.

Differentiate the weighted field at Y+γq and Y−αq. The V
terms cost at most 3/(d³ R^(7/2)). The u terms use a
difference of Hessians and cost at most 6νr|u|/(dR)⁴.
Since r|u| ≤ √(ma) by the energy formula, the code checks
|Y‴| ≤ 4/R^(7/2). Also the outer eccentricity vector
V × h − D has derivative bounded by (H+R|V|)|W|. Hence
it moves by at most C(1.5+H/√S)/S². At the turn this vector
is −(1−j/M)D*. This encloses the direction D*.

Use symmetric tensor products and write a colon for evaluation.
Bounds for a product use the product of the vector lengths,
with sums bounded term by term. Put Q = D²F/2 and O = −D³F/6
where Dᵏ here denotes spatial differentiation. Taylor expansion
of the weighted field, contracted with V, gives

    B′ = ν (Q′:q² + λ O′:q³) + ρ,
    |ρ| ≤ 5ν(1−3ν) r₊⁴ |V|/(dR)⁶.

Primes on the tensors are time derivatives through Y only.
The fourth weighted offset moment is ν(1−3ν)r⁴. By the
derivative bounds and chain rule,

    |Q| ≤ R⁻³,    |Q′| ≤ 4.5/R^(9/2),   |Q′*| ≤ 3H/M⁵,
    |Q″| ≤ 31/R⁶, |Q‴| ≤ 310/R^(15/2),
    |O| ≤ R⁻⁴,    |O′| ≤ 6/R^(11/2),    |O″| ≤ 51/R⁷.

For instance the coefficient for the third time derivative
is at most 60·1.5³ + 36·1.5·1.01 + 3·4.

## 3. Two primitives of the fast motion

At each state let q(s) be the inner Kepler motion with
the current data and mean anomaly increment s. Average over
0 ≤ s ≤ 2π with uniform probability. Put τ = √(a³/m),
T = √(A³/m), and for p = 2,3 set

    Mₚ = ⟨q(s)^p⟩,
    Nₚ = τ ⟨(s−π) q(s)^p⟩,
    L₂ = τ² ⟨(−s²/2 + πs − π²/3) q(s)²⟩.

Along unforced motion differentiation is a shift of the
argument at speed 1/τ. Integration by parts gives derivatives
0, q^p−Mₚ and N₂ respectively. The kernels have mean zero.
Use |q(s)| ≤ 2a, average |s−π| = π/2, and absolute bound
π²/3 for the second kernel. Thus

    |N₂| ≤ 6.3 A²T,  |N₃| ≤ 13 A³T,  |L₂| ≤ 14 A²T².

Write the ellipse as X cos η + Z sin η − b with η the
eccentric anomaly, X,Z the two semiaxis vectors and b = eX
with e the eccentricity. The weight in η is 1−e cos η.
Integration of the powers gives

    M₂ = (X²+Z²)/2 + 2b²,
    M₃ = −5b³/2 − 15b(X²+Z²)/8.

The program evaluates Q′₀:N₂₀ as well. It expands q²−M₂
through the second harmonic, multiplies by 1−e cos η,
integrates in η and multiplies by τ. The constant of the
primitive is fixed by zero weighted mean. Only cos η among
the nonconstant harmonics has nonzero weighted mean, −e/2.
The chemlean file checks the derivative for the square of
an arbitrary linear coordinate. Polarisation gives the
bilinear identity. The code contracts with R⁴Q′ and divides
out the R⁴.

## 4. Perturbing the primitives

A dot here denotes only the extra derivative at fixed q
from changing u at rate U. Put δ = cτ/R³. Since I′ = u·U,
r|u| ≤ √(ma) and |U| ≤ 2.3cr/R³,

    |ȧ| ≤ 4.6aδ,   |τ̇| ≤ 6.9τδ,   |ḃ| ≤ 13.8aδ.

Indeed the eccentricity vector b/a = u × (q × u)/m − q/r
has extra rate at most 2r|u||U|/m ≤ 9.2δ. Rotate the two
columns X,Z by the current anomaly to get

    X₀ = q+b,    Z₀ = r√(a/m)u.

Here the subscript zero on X,Z means zero anomaly increment
at the current state. Both have length ≤ a, and X₀²+Z₀² = X²+Z². Their extra rates
are bounded by 13.8aδ and (2.3+4·2.3)aδ respectively.
The displayed means therefore give

    |Ṁ₂| ≤ 85 A²δ,    |Ṁ₃| ≤ 265 A³δ.

To differentiate the other integrals use eccentric anomaly
increment w from 0 to 2π. Then

    q(s(w)) = X₀ cos w + Z₀ sin w − b,
    ds/dw = 1 − (1−r/a) cos w + (q·u)/√(ma) sin w.

Holding w fixed, the first line changes at rate ≤ 40aδ.
The two nonconstant coefficients in the weight change at
rates ≤ 9.2δ and 11.5δ. Hence the weight changes at rate
≤ 21δ and s at rate ≤ 42δ by integrating the harmonics.
Consequently

    |Ṅ₂| ≤ 810 A²Tδ,  |Ṅ₃| ≤ 2300 A³Tδ,
    |Ĺ₂| ≤ 4000 A²T²δ.

For Nₚ, after removing A^p Tδ, the four costs from τ,
kernel, weight and position are at most

    6.9·(6.3 or 13) + 42·2^p + 21π·2^p + (π/2)p·2^(p−1)·40.

For L₂ the corresponding sum is at most

    13.8·14 + 42π·4 + 21(π²/3)·4 + (π²/3)·4·40.

## 5. Assembling the error

Integrate B′ on ascent. For the mean part freeze Mₚ at
launch. The cost for Q is bounded by the integral of
|Q*−Q(t)| |Ṁ₂(t)| by swapping the order of integration.
Use 1/M³+1/R³ for the difference and 1/M⁴+1/R⁴ for O.
For the remaining quadrupole part use

    ∫ Q′:(q²−M₂) = [Q′:N₂ − Q″:L₂]
                    + ∫ (Q‴:L₂ − Q′:Ṅ₂ + Q″:Ĺ₂).

Here brackets mean terminal minus initial. For the cubic
term use only the first integration by parts. Retain just
one primitive term explicitly. Since β = −B*, the central
expression for β is

    −B₀ + ν [(Q₀−Q*):M₂₀ + λ (O₀−O*):M₃₀ + Q′₀:N₂₀].

In units ν A²/S³, put x = A/S, z = T/S^(3/2), y = cz and
l = (S/M)³. Define W₆ as the lesser of 1 and

    2 √((1−v)/(2g)) Σ binom(4,k) (1−v)^k v^(4−k)/(2k+1),

where v = S/M and k runs from 0 to 4. Then the integral of
R⁻⁶ on ascent is at most W₆ S^(−9/2). The bound with 1
uses the integral of R⁻³. For the second bound substitute
u = √(S/R−v) in the integral with speed √(2g(1/R−1/M))
and expand (u²+v)⁴. The absolute error is at most the sum of

    (W₆+l)(85 + 265 |λ| x)y,
    3·6.3 z l H/√S + 31·14 z²(1+l),
    W₆ [310·14 z² + (4.5·810 z + 31·4000 z²)y],
    |λ| x z [6·13(1+l) + W₆(51·13 + 6·2300 y)],
    5(1−3ν)(r₊/A)⁴ x² (1/5+H/√S)/d⁶.

These are the mean drift, quadrupole endpoints and integrals,
cubic errors and Taylor remainder. In the second
and third moment integrals keep R⁻⁶ and bound any remaining
inverse powers at S. For the M⁻³ part of the mean drift
use the original R⁻³ integral. For the last
line split |V| ≤ R′+H/R and integrate the radial term
directly. In the code S in these error estimates is a fixed
lower bound. In W₆ round v and 1−v up separately using both
ends of the M interval. In l round M down.

## 6. Exact counts

Feed the new time and β intervals to note 50. The code
checks that the Kepler rate gᵢ³/m with gᵢ = √(−2I) ≥ √(m/A)
exceeds the perturbation bound 2|U|(1+1/e_min)/gᵢ. Thus
the lifted mean anomaly increases strictly. At integer turns
the radial speed changes from negative to positive, at
half-integers from positive to negative, by the sign of
sin η. The endpoint boxes avoid all these values.

The following are outward bounds. Time starts at the outgoing
box. Phase in turns includes the signed initial phase of note
50. The sign in the last column is that of the **inner** r′
at the inward crossing of S.

| Draw | Steps | Time × 1000 | Phase × 1000 | Minima | Maxima | Sign |
| --- | --- | --- | --- | --- | --- | --- |
| 380 | 20480 | 13980560–13980589 | 5615621–5615633 | 5615 | 5616 | − |
| 554 | 20032 | 383437–383598 | 41515–41535 | 42 | 42 | − |
| 554 | 28672 | 1045256069–1045256340 | 115733128–115733159 | 115734 | 115733 | + |
| 1181 | 20480 | 69508512–69508768 | 15391698–15391756 | 15392 | 15392 | − |
| 1625 | 20480 | 3901402–3901406 | 4314020–4314026 | 4314 | 4314 | + |
| 1867 | 20480 | 2084669–2084700 | 1745072–1745098 | 1745 | 1745 | + |
| 1922 | 20480 | 52974679–52974934 | 7466620–7466657 | 7466 | 7467 | − |
| 1965 | 20480 | 2338719–2338745 | 1246317–1246333 | 1246 | 1246 | + |

~~~sh
uv run python three_bodies/b_trip_clock.py
uv run pytest tests/test_b_trip_clock.py
~~~

This controls phase through one exterior trip. It gives no
uniform margin at future turns after close passages.
