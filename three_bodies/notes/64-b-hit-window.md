# 64. A hit or a clear escape on one sequence of rational starts

Apply one fixed change of scale to the integer launches of
[note 63](63-b-integer-launch.md). For the same three distinct
positive rational masses, negative energy at every launch,
the same angular momentum and zero outer Kepler energy, there
are two outcomes of positive lower density in the integer N.

* After one distant turn a pair comes strictly below 1/1000.
* After one distant turn the third body escapes with positive
  limiting speed. All three distances stay strictly above
  1/1000 for all future time.

Both outcomes occur with positive lower density in every
arithmetic progression of positive step. We can prescribe
either outcome separately at N through N+8, with positive
lower density of simultaneous success. For any finite word
of such choices the same holds on consecutive powers
Nᵃ, (N+1)ᵃ, ... with a fixed positive integer a at least
the word length divided by nine. Density here counts base
integers N.

A hit means crossing the distance threshold. The proof
even allows permanent escape after the hit if the Newtonian
motion is continued. It gives no integer example of motion
bounded forever and no classification of all N.

This is a proposed hand proof. I read the force and escape
estimates in [note 23](23-b-long-flight.md), the passage
and integral bounds in [note 24](24-b-steering.md) and
the phase and distribution proof in note 63. No external
paper is used. The scaling of solutions, distance estimates,
choice of windows and joins to those proofs are by hand.
[scaled_rows](../b_integer_launch.py) generates the fractions.
[The tests](../../tests/test_b_integer_launch.py) check initial
data on samples. There is no effective cutoff on the masses
or N.

## 1. Scaling the floor

Use the data and notation of note 63 with G = 1. In particular
the masses are 1, ε, λε with ε = (1+2⁻²ᵐ)²−1. Keep the
masses fixed and replace each trajectory x by

    x_new(t) = x(17³ t)/289,       v_new(t) = 17 v(17³ t).

The acceleration acquires the factor 17⁴, exactly the factor
in the gravitational field. Centre energy and outer Kepler
energy acquire the factor 289 and spin the factor 1/17.
The initial rows remain rational. In the original coordinates
the new hit threshold is 289/1000. We work in those original
coordinates until the end.

## 2. The first close passage

As in note 63 choose a small β, a large fixed section X,
a small positive rational λ and then a large integer m.
We specify the extra restrictions below in that same order.
For all sufficiently large N the first exterior excursion
ends at R = X inbound, with phase u_N. Here R is the outer
Jacobi radius. By note 63 (4), the scaled binding b = −B/ε
and scaled eccentricity vector z there satisfy

    |b| < β/4,       |z| < 1.

Write ψ = u_N + T_X modulo 2π, with T_X the time from
periapsis to X on the limiting parabola. In the initial
outer apsis frame the limiting passage of note 24 section 2
has anomaly w, time s from periapsis and H = 8/5, with

    R = (32/25)(1+w²),         s = H³(w+w³/3)/2,
    Y = (H²−R, H²w),           q = (cos(s+ψ), sin(s+ψ)).

The three limiting distances are 1, R and |Y−q|. Indeed
the actual gaps are |q|, |Y+εq/κ| and |Y−q/κ| with κ = 1+ε.
All limiting distances are at least 7/25 by R ≥ 32/25.

At fixed large X require each actual distance to be within
1/400 of its limiting value throughout the passage.
This follows by the compact finite-time convergence of
note 24 section 2, taking λ sufficiently small and then m
sufficiently large. It is uniform over the indicated
section bounds and phases. In particular E_N/n = −1/2 + O(ε)
uniformly for large N as in note 63. The limiting crossings
of X are transverse. One can compare times by linear
interpolation between the two crossing times on each orbit,
since the duration tends to 2T_X. The actual time corresponding
to s = 0 is then strictly inside the passage.

For |ψ| < 1/400 the gap |Y−q| at s = 0 is at most
7/25 + 1/400. The unit vector q moves by at most the
angle from its value at ψ = 0. Thus the actual gap between
bodies 2 and 3 there is strictly below

    7/25 + 2/400 = 285/1000 < 289/1000.

For |ψ−π| < 1/10 consider the entire passage. If |w| ≥ 1/4
then |Y−q| ≥ R−1 ≥ 9/25. If |w| ≤ 1/4 then

    |s| ≤ (H³/2)(1/4+1/192) < 53/100,
    |arg Y| = |2 arctan w| ≤ 1/2.

The angle between q and Y differs from opposition by at most
53/100 + 1/10 + 1/2 < π/2. Hence Y·q ≤ 0 and |Y−q| ≥ 1.
In either case every actual gap exceeds 9/25 − 1/400 > 35/100.

## 3. Choosing the outgoing energy

Use M of note 24 (1). We can take nonempty open intervals
inside **both** phase windows above with M(ψ) > 5β throughout.
Indeed M vanishes at 0 and π and its derivative exceeds 1/2
there by note 24 section 3. First choose two small closed
intervals of positive length just to the right of these zeros
where M is positive, inside the prescribed windows. Take β
small enough that the two minima exceed 5β. Use the interiors
of the chosen intervals.

Make X large enough, λ small enough and m large enough
also for the energy estimate in note 24 (2) to give

    |b_out − b + M(ψ)| < β/4.

Thus b_out < −β with |b_out| bounded. The same passage estimate
gives |z_out| < 8 since z changes by O(ε). Note 23 section 6
now gives permanent positive-speed escape from X outbound.
For the hit window this argument describes continuation
under the point-mass equations. The positive limiting lower
bound on all gaps throughout the passage permits that continuation.

## 4. Clearance on the exterior legs

We need a larger margin than the original floor in note 63.
Consider separately the part from launch to the incoming
crossing of X, and the final part starting at the outgoing
crossing of X. We show that every gap exceeds 1/2 on both
parts, uniformly in their durations.

Use h for the current signed outer spin per unit reduced
mass, c for the inner eccentricity vector, I for the inner
Kepler energy per unit reduced mass and p = R'. At the
start of either part require

    |h| < 3,    |c| < 1/16,    |I+1/2| < 1/32,    |B| < 1/32.

At launch these follow from note 63 section 1. At the
outgoing crossing they follow from convergence to the
circle and parabola at fixed X. Take κ < 11/10, K < 2.
Start with the trial bounds

    |h| ≤ 4,    1/2 ≤ |q| ≤ 2,    |q'| ≤ 3,    |V| ≤ 2.

They hold strictly at the start by the same limits. On this
set the expansion of the forces in note 23 section 2 still
applies since |q|/R ≤ 2/X. The inner perturbation is
O(λε/R³) and the outer one O(ε/R⁴). Differentiating the
two energies, c and h, the central terms cancel, so

    |I'| + |B'| + |c'| + |h'| ≤ C ε/R³,
    p' = −K/R² + h²/R³ + O(ε/R⁴) ≤ −K/(2R²).

Here X is sufficiently large. For any initial portion
within the trial bounds, even across the turn,

    ∫ R⁻³ dt ≤ 2(p_start−p_end)/(K X) ≤ 8/(K X).

Thus for small enough ε we retain |h| < 4, |c| < 1/8,
|I+1/2| < 1/16 and |B| < 1/16. With l = −κ/(2I) the
instantaneous ellipse gives

    1/2 < l(1−|c|) ≤ |q| ≤ l(1+|c|) < 2.

Also |q'|² ≤ 2κ/|q| < 9 and |V|² ≤ 2(K/X+1/16) < 4.
These strict improvements exclude a first exit. The two
outer gaps are at least X−2. This proves the exterior
claim and hence, after scaling, both distance conclusions.

## 5. Counting the integer launches

The two intervals translate by −T_X into fixed open arcs
of incoming phase. Map them by C/(2π) from note 63 (6).
Each image is open and has positive length since C is a
circle homeomorphism. Note 63 section 5 applies directly
to any product of these images on nine consecutive shifts,
including along a progression, and to 9a shifts of the
base on a-th powers. Fewer choices leave the other
coordinates free. In fact the window visits themselves
have density the product of the normalized arc lengths.
Approximate each arc indicator above and below by continuous
functions with linear transitions on arbitrarily short
endpoint intervals and apply the continuous function
argument there. The outcomes may occur outside these arcs
too, giving the stated positive lower densities.

In particular the hit decision on this rational sequence
cannot be eventually periodic. Each residue class contains
infinitely many examples of each outcome.
