# 63. One integer formula through arbitrarily many close passages

Consider **one fixed choice** of three unequal rational masses
and the rational launches below, indexed just by an integer N.
All have the same circular inner orbit at launch, the same
total angular momentum and precisely zero outer point-mass
energy. The total energy is negative. On this family we
obtain the following proposed result.

* Every sufficiently large N gives a first safe return after
  a very distant turn of radius comparable to N⁶. Its duration
  is comparable to N⁹.
* For each k ≥ 1 a set of integers N of **positive lower
  density** gives exactly k distant turns followed by permanent
  positive-speed escape. All distances stay above 1/1000 for
  all future time. The same assertion holds inside every
  arithmetic progression of positive step.
* In fact prescribe any nine such counts, possibly different.
  A positive lower density of N realizes the nine answers
  on the consecutive launches N through N+8.

By a distant turn we mean a maximum of the third body's
Jacobi radius above one fixed large section X, counted from
launch. Each such turn is followed by re-entry below X.
The inner pair stays nearest outside X. The finite histories
can be specified before choosing N. There is no upper bound
on their lengths as N varies. This does not construct an
integer launch with infinitely many returns.

I read the finite averages of [note 19](19-b-phase.md), the
flight, passage, steering and near-threshold estimates of
[notes 23](23-b-long-flight.md), [24](24-b-steering.md),
[25](25-b-unbounded-returns.md) and [26](26-b-uniform-twist.md),
and the comparison in [notes 49](49-b-trip-clock.md)
and [50](50-b-inner-phase.md). No external paper is used.
[b_integer_launch](../b_integer_launch.py) makes exact inputs.
[b_integer_phase](../b_integer_phase.chem.py) checks scalar
steps. The finite normal form, return maps, integration,
distribution and joins to the earlier hand proofs are by
reading. In particular we use the passage integrals and
estimates in note 24. No effective threshold on the masses
or on N is given.

## 1. Exact initial data

Use G = 1 and the units and symbols of note 23. Take λ
positive rational and small. For a large fixed integer m
put

    r = 2^m,     ε = (1+r⁻²)²−1,     masses 1, ε, λε,
    κ = 1+ε,     K = κ+λε,     n = ε/κ,     f = κλε/K,
    ν = ε/κ²,    H = 8/5,      h = H + (n/f)(1−√κ).

Thus √κ is rational. The number ε is not a rational square
for m ≥ 2. Indeed otherwise 2r²+1 would be an integer square.
Two powers of two differing by two would have product 2r².
The only such positive powers are 2 and 4, giving m = 1.
In particular ν is not a rational square.

In the plane launch at

    S = (N²+h²)/(2K),      Y = (S,0),     V = (N,h)/S,
    q = (1,0),             u = (0,√κ).

Subtract the common centre motion. All rows are fractions.
The outer spin per unit reduced mass is h, with h tending
to H for fixed λ as m grows. Total spin is n+fH exactly.
The outer Kepler energy B is zero. The centre energy E_N
is −nκ/2 + O(S⁻³) for fixed masses, by cancellation of the
dipole. In fact E_N is analytic in 1/N near zero by the
two distance formulas. Write E∞ = −nκ/2. All energies are
in the range E/n = −1/2 + O(ε) of note 23 when N is
large enough. In fact choose m so large that S at N = 1 is
above 1/κ, possible since S(1) tends to 89/50. Then E_N
is strictly below E∞ for every N. The two collinear gaps
S+ε/κ and S−1/κ have mass weighted mean S. Strict convexity
of the reciprocal makes the attraction potential strictly
more negative than the monopole value.

Use the choice of constants of note 24. Fix the small
binding band [β,2β], then the large section X (called S
in notes 23–26), then λ small and m sufficiently large.
All subsequent statements about N tending to infinity
keep these choices fixed.

## 2. A full phase expansion at integer launches

Use physical outer binding b_N = −B at the first maximum
M_N. On the initial unresolved ascent beyond S, notes 15
and 18 apply. The pair is circular at launch, the spin
slack is strict, the outer spin is bounded and the binary
lies in a compact elliptic set. The mean tensor at launch
is half the planar identity. Thus the corrected energy of
note 18 is −Kν/(4S³), larger in magnitude than its error.
This proves a turn and safe descent through S. By the
bounds at the turn and the integrated error,

    M_N comparable to S³,         b_N ∼ Kν/(4S³).

Indeed at the maximum B = −K/M_N + O(M_N⁻²) and the
correction is O(M_N⁻³).

The leading equivalent alone cannot determine a phase
modulo one. Use the corrected energy J₂₁ of note 19,
section 5. Its change up to the maximum is O(S⁻⁹) and
its difference from B there is O(M_N⁻³). Hence

    b_N = −J₂₁(launch) + O(N⁻¹⁸).

All inner orbits here are in a compact nonradial elliptic
family. The variable s = S^(−1/2) at launch extends smoothly
to 1/N = 0 from the right. So do V/s, the direction and
the inner coordinates. The finite-order construction gives
smooth coefficients there even at circular binaries, since
it uses the full periodic Kepler flow. By ordinary Taylor
expansion,

    b_N = N⁻⁶ [c₀ + c₁/N + ... + c₉/N⁹ + O(N⁻¹⁰)],
    c₀ = 2 K⁴ ν > 0.                                             (1)

Only existence of this finite expansion is needed. Put

    ω_N = [−2(E_N+f b_N)/n]^(3/2)/κ,
    P_N = π K/(√2 b_N^(3/2)).

These are the reference binary angular speed and the
full outer comparison period. At a maximum with specific
spin squared j, let l be the lower turning radius of the
comparison ellipse. The time from l to a radius B is

    A(B,b,j) = ∫ₗᴮ R dR / √(2KR−2bR²−j),
    l = j/(K+√(K²−2bj)).

The comparison time from B up to the maximum is
P_N/2−A(B,b_N,j). For j bounded, B large and bB small,
the substitution R = l+z² gives

    A = ∫₀^√(B−l)  2(l+z²) dz / √(2[K−b(2l+z²)]).

Thus the derivatives in j,b are respectively O(√B)
and O(B^(5/2)), including the endpoint. This also proves
continuity at b = 0. There A is
2[l√(B−l)+(B−l)^(3/2)/3]/√(2K).

Use the angle φ of note 23, inner mean longitude measured
relative to the direction of the outer eccentricity vector.
Let α_N be its value at maximum reached from launch.
The following estimates are for angles modulo 2π, using
continuous lifts on each flight. For one half starting at
any sufficiently large radius B, the time comparison of
note 49 has error O(B^(−1/2)) and the inner frequency
comparison of note 50 has integrated error O(B^(−3/2)).
Here K can be restored by constant time rescaling. At zero
inner eccentricity use the smooth mean longitude of note 23.
Its additional rate from the tide is O(R⁻³) since the chart
is smooth and the perturbing acceleration is O(R⁻³).
The outer eccentricity vector varies by O(B⁻²) by the
derivative bound of note 49 and stays away from zero.
The spin squared j_N at maximum differs from h² by
O(S^(−3/2)) by the torque integral.

At launch the outer eccentricity vector tends to (−1,0)
and the binary mean longitude is zero. Use the derivative
bounds for A with B = S and (1). We obtain

    α_N = −π + ω_N P_N/2 − √κ A(S,0,h²) + o(1).                (2)

Indeed ω_N−√κ = O(S⁻³), and the omitted binding correction
to A is O(S^(−1/2)). Consequently

    (α_N + ω_N P_N/2)/(2π) = P(N) + o(1)  modulo one,           (3)

where P is a **polynomial of degree nine** with leading
coefficient

    √κ K/(2√2 c₀^(3/2)) = √κ/(8 K⁵ ν^(3/2)).

For this step expand the positive powers and reciprocal
powers of smooth functions using (1) and the expansion of
E_N through order nine after extracting N⁹. The subtracted
term A(S,0,h²) grows only as N³ and is itself a polynomial
in N since S−h²/(2K) = N²/(2K). The leading coefficient
is irrational by section 1.

## 3. Reaching a fixed section through the actual dynamics

It remains to account for the finite phase shift through
the inner end of the remote flight. An O(X^(−1/2)) error
at a **fixed** X would not suffice for arbitrarily short
phase windows. We show that the shift has a limit.

In the notation of notes 23 and 26 the target at the
maximum is a_N = b_N/ε, the rotated eccentricity coordinate
Z_N and the angle α_N. Here z denotes the binary eccentricity
vector divided by λ in the outer apsis frame. We have
a_N → 0 and Z_N → 0 by the tide integral from S, since the
initial binary is circular. At fixed section X take any
incoming phase u and integrate **backwards** to a maximum.
By note 26 section 4 we can prescribe a_N,Z_N and u.
Write b(u,N), z(u,N) for the corresponding incoming section
data, with b now the coordinate −B/ε of note 23. Write
α⁻(u,N) for the phase at the maximum of this reversed
flight. These functions are computed on the level E_N,L.
The inverse bounds are uniform, in particular

    |b(u,N)−a_N| ≤ C/X³,      |z(u,N)−Z_N| ≤ C ε/X^(3/2),
    |∂ᵤ b(u,N)| ≤ C/X²+o_ε(1),      |∂ᵤ z(u,N)| ≤ C ε,
    c ≤ |∂ᵤ α⁻(u,N)| ≤ C.                                      (4)

The last map has degree one. Indeed start with u over a
full turn. The change from u to the terminal angle is the
integral of its rate over a finite flight depending
continuously and periodically on the section data. Thus
the derivative is positive and there is one phase u_N
matching α⁻(u_N,N) = α_N modulo 2π. Equality at maximum
joins the states up to rotation, by the endpoint coordinates
of note 23. In particular the physical orbit actually reaches
X inwards and the flight respects the floor. In these
estimates note 26 allows E/n = −1/2 + O(ε). Its compact
collars and derivative bounds use only the uniform bound
there, so they apply to E_N for all sufficiently large N.

The section functions b(u,N), z(u,N) have uniform limits
b∞(u), z∞(u). To see this, first prescribe a small fixed
a > 0 and Z = 0. The inverses for these targets converge
as E_N → E∞ by continuous dependence and the implicit
function theorem at a transverse turn. Convergence is
uniform on the phase circle by compactness. Changing the
target costs at most C(|a−a_N|+|Z_N|), by the inverse
derivative bounds of note 26. Let a decrease to zero.
This proves the assertion without differentiating a limit
in energy at infinity.

We claim there is a circle homeomorphism C with lifts
satisfying

    α⁻(u,N) + ω_N P_N/2 → C(u)                                   (5)

uniformly. Use lifts starting at u for the backward
evolution. First fix B > X large. From X to B in reverse
time the elapsed time and lifted phase changes have limits,
uniformly in u. Indeed up to B the radial speed is bounded
below for all large N by the comparison from the maximum
with free angle u. Here the maximum radius of the reverse
flight is the large root of 2 b_N R²−2 K R+j(u,N) = 0,
hence K/b_N+O(1) uniformly. It need only equal M_N after
phase matching. The inner state stays in a compact regular
set and the time to B is uniformly bounded. The limiting
section states therefore have transverse crossings there
by continuous dependence. The spin squared j(u,N) at the
maximum also has a uniform limit, by the uniform torque
tail O(B^(−3/2)) and passage to the limit at fixed B.

On the rest of the flight use the same estimates as in
(2), now with negative elapsed time. The change of phase
there plus ω_N P_N/2 is

    ω_N A(B,b_N,j(u,N)) + O(B^(−1/2)).

For each fixed B the main term has a uniform limit. Thus
the limsup of the uniform differences in (5) is at most
a constant times B^(−1/2), for every large B. This proves
uniform convergence. The upper and lower slope bounds
(4) pass to differences of the limit lift. It follows
that C and its inverse are Lipschitz. Combining (3) and
(5) gives

    C(u_N)/(2π) = P(N)+o(1)  modulo one.                          (6)

## 4. Open windows with a prescribed number of returns

For each fixed k ≥ 1 there is a nonempty open phase
interval Iₖ on the incoming section such that, for all
sufficiently large N, the section data (b(u,N),z(u,N),u)
with u in Iₖ make k−1 further distant turns, then escape
with positive speed and no hit. The threshold on N can
depend on k. We give details because a window that moves
with N could invalidate a density argument.

Use the first passage window of note 24 around ψ = 0,
where ψ = u+T_X uses the limiting parabolic travel time.
Equations (4) give |b| < β/4 for large X and N, and
|z| < 1 for large N. The derivative bounds have exactly
the sizes used in section 6 of note 24. In particular
the passage gives

    b_out = b − M(ψ) + error,

with error below β/4 in C¹ after the parameter choices,
and M increasing at rate ≥ 1/4 from below −10β to above
10β. Thus b_out crosses the whole band [β,2β] with
derivative ≤ −1/8. The new z stays well inside the
allowed region and the outgoing slopes in the band are
at most 100, by the same estimates as in note 24. There
is also an open subinterval with b_out < −β giving
immediate permanent escape. This uses the exterior
escape test of note 23 section 6. The passage itself
stays above the floor and has just one radial minimum.

For the band option apply note 24 sections 5 and 6
repeatedly. Each complete excursion and passage offers
another band option and an open escape option. Thus all
finite counts occur for each sufficiently large N when
u is free. For a window **independent of N**, use the
following compactness argument. The initial maps from u
converge uniformly by section 3. All subsequent operations
through any fixed finite list of band options take place
for fixed masses on compact collars. The chosen turning
bindings are in [5β/4,7β/4] in the units of note 24,
with re-entry and a transverse subsequent passage. The
flight durations are bounded for fixed masses, since the
maxima are bounded and radial acceleration on exterior
legs is strictly negative with a uniform bound there.
At each passage keep the selected phases in the closed
windows of note 24. For the last escape choose a compact
subwindow where M > 5β. Then b_out is below −β with
uniform slack. All the distance estimates have uniform
slack at 1/1000.

Choose one such trajectory per N for the desired k, starting
at the first incoming section with the angle still free.
For k = 1 use just the immediate escape option. Pass to
a subsequence on which the chosen angles converge. By the
compact bounds, continuous dependence and transversality,
the limiting incoming state makes the same finite number
of crossings and passes the strict escape test. No extra
exterior turn can intervene. Each passage has a single
simple radial minimum and the exterior legs have strictly
negative radial acceleration up to their maxima and back.
The strict tests persist on an open neighbourhood of this
limiting incoming state, including for slightly changed E.
Uniform convergence of the incoming maps now gives an
open interval Iₖ for **all** sufficiently large N. This
argument never takes derivatives of a limiting graph.

## 5. Sampling the windows by integers

We include the elementary distribution argument. A real
polynomial R of positive degree with irrational leading
coefficient satisfies

    (1/B) Σ_{n=1}^B exp(2π i R(n)) → 0.

For degree one sum a geometric progression. Otherwise
replace each summand by the average of its first H shifts,
at cost O(H/B) in the mean for fixed H. Bound the squared
absolute mean by the mean squared absolute value of these
averages. The diagonal terms contribute 1/H. Each other
term tends to zero by induction on the degree since
R(n+i)−R(n+j) has irrational leading coefficient when
i ≠ j. Now take H arbitrarily large.

For any nonzero vector of nine integers d₀,…,d₈ the
polynomial Σ dⱼ P(N+j) has positive degree and irrational
leading coefficient. In fact let i be the least index
with Σ dⱼ jⁱ nonzero, using j⁰ = 1 even for j = 0.
Such an i ≤ 8 exists, by invertibility of the Vandermonde
matrix at the nine distinct integers. In the binomial
expansion the degree is 9−i and the leading coefficient
is that of P times binom(9,i) Σ dⱼ jⁱ. Replacing N by
a positive-step integer arithmetic progression preserves
the conclusion.

It follows that the nine phases in (6) visit each product
of open intervals in the unit torus with positive lower
density. Indeed use in each interval a nonnegative continuous
tent function of positive integral supported strictly inside.
A product of these functions can be approximated uniformly
by trigonometric polynomials. To see this directly, convolve
each factor on the circle with

    (1/L) |Σ_{j=0}^{L−1} exp(2π i j x)|².

This polynomial kernel has integral one and is uniformly
O(1/L) outside each neighbourhood of the origin by the
geometric sum. Uniform continuity gives the approximation.
The averages of all nonconstant modes of the product tend
to zero by the previous paragraph. Errors tending to zero
in the phases do not affect the limit by uniform continuity.
The limiting mean is therefore the positive integral of
the product, giving the lower density by boundedness.

Apply this to the open images C(Iₖ)/(2π), separately in
each of the nine coordinates. This proves all three
assertions. It also rules out eventual periodicity of the
decision whether there is a **second** distant turn on
this integer family. Every residue class has infinitely
many launches with one turn and infinitely many with two.
For any fixed positive integer a the same argument applies
to the polynomial P(Nᵃ) of degree 9a. We can thus prescribe
any finite list of counts, of length at most 9a, on
Nᵃ,(N+1)ᵃ,… with positive lower density of the base N.

Both options used here ultimately escape. In particular
this is no impossibility theorem for the general rational
decision problem, and it gives no example of an integer
launch staying bounded forever.

~~~sh
uv run pytest tests/test_b_integer_launch.py
uv run chemlean --evidence three_bodies/b_integer_phase.chem.py
~~~
