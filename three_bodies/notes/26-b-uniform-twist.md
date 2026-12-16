# 26. The phase derivative on arbitrarily long trips

[Note 23](23-b-long-flight.md) gives first derivatives when the scaled
binding at the section stays above a fixed positive number. Here we
let the maximum radius go to infinity **with the masses held fixed**.
This lets us specify how large each successive excursion will be.

This is a proposed hand proof for review. I read note 23 and section 1
of [note 25](25-b-unbounded-returns.md). I use their equations,
coordinates, volume argument and bounds on positions. No paper is
used. [b_uniform_twist](../b_uniform_twist.totum.py) checks products
and primitives in section 2. The differential inequalities, clock
change, uniform limits, inverse and joins to the mechanics are by hand.

## 1. Scale at the maximum

Use the notation and order of choices of note 23. At R = S allow
|b| ≤ 3β, |z| ≤ 7.5 and any φ. Take either the outgoing section
forward (σ = 1) or the incoming section backward (σ = −1). Consider
every flight that turns in the exterior. Write M for its maximum R
and (a,Z,α) for its coordinates there. Use a bounded lift at the
section and follow the phase continuously. Write D for derivatives
in (b,z,φ).

For **each reference flight**, set

    d = 1/M,    ν = d/ε,    m = εa/d = K − d h(M)²/2.

Freeze d and ν when varying the initial condition. In particular
Dm = Da/ν. The last equality for the value of m uses the reference
turning point only. Never differentiate K − d h(M)²/2 with d frozen.

Section 1 of note 25 works on these collars for both directions.
Indeed the integrated bounds use absolute values over each monotone
leg, and the larger collar |b| ≤ 4β, |z| ≤ 8 still has room. In particular

    |a−b| ≤ C/S³,              |Z−z| ≤ C ε/S^(3/2).

The maximum relation gives 0 < d ≤ Cε since h is bounded, M ≥ S and
a ≤ 4β. In particular m tends uniformly to one. The estimates to prove are

    |D(a−b)| ≤ C/S² + o(1),    |D(Z−z)| = O(ε),                     (1)
    d^(3/2) α = σ P(m) + o(1),
    ν d^(3/2) Dα = σ P'(m) Da + o(1),      P(y) = π/(2y)^(3/2).    (2)

The errors tend to zero as ε decreases for fixed large S and fixed
small λ, uniformly over 0 < d ≤ Cε on these returning points.
At fixed masses the bounds persist to arbitrarily small d. Terms
of order ε, for example in the frequency, need not vanish as d
alone tends to zero. The constant on S⁻² is independent of S and λ
in the indicated order of choices.
The derivative error in (2) is absolute in the displayed units.
Section 4 gives a separate two-sided bound at fixed a,Z.

## 2. Integrating the phase derivative before the turn

Fix 0 < η < 1/4. Use R as clock from S to η/d. By integrating the
bounds on p' in note 25 from the maximum, w = |p| is comparable to
1/√R on this interval. This only uses the reference flight. Nearby
flights have smooth section maps to this fixed cut, by transversality.

Use inertial mean longitude ℓ and slow coordinates

    U = (b,h,c/λ,θ),     θ = arg A,      F = dU/dR,      Λ = dℓ/dR.

We can use redundant coordinates on the conserved level. Fix θ = 0
initially. Recover e = Y/R algebraically by taking directions in

    A = (h²/(KR)−1)e − (hp/K) Je,    p = σw,
    w² = 2K/R − 2εb − h²/R².

The matrix on e has both singular values close to one. At fixed R,

    |δw|/w ≤ C(εR |δb| + |δh|/R),
    |δe| ≤ C(1+ε√R)|δU|.

Propagating e as a separate variable by a bound on its absolute
variation would cost an integral of ε/√R. It matters here that the
large derivative of the direction only enters through decaying forces.

Here are bounds from note 23 sections 2 and 3 with this substitution.
Use i for a row other than b and Ω for the physical rate of ℓ.

    |F_b| ≤ C R⁻⁴,      |F_i| ≤ C ε R^(-5/2),      Λ = Ω/(σw),
    Ω = ω(I) + D_u ℓ · T,                         Ω = 1 + O(ε),
    |Λ_ℓ| ≤ C ε R^(-5/2),     |Λ_U| ≤ C(R^(-1/2) + εR^(3/2)).

Subscripts on Λ are partial derivatives. Each F bound also applies
to its ℓ partial, to its U partial after multiplying the bound by
1+εR, and to its R partial after dividing the bound by R.

For details, solve I = E/n + (f/n)(εb + Ψ) as in note 23. At fixed
R the implicit derivative obeys

    |δI| ≤ C λε [|δb| + R⁻³ ((1+ε√R)|δU| + |δℓ|)].

This uses the bounded inner chart derivatives and absorbs the
O(λε/R³) coefficient of δI. The same bound controls δΩ, since the
perturbation in Ω has the factor λε/R³. For the R partial with
U,ℓ fixed, w_R = O(R^(-3/2)), e_R = O(R^(-3/2)) and I_R and Ω_R
are O(λε/R⁴). The velocity V = σw e + h Je/R has size O(1/√R)
and its derivatives cost at most the factors given for F. Insert
these bounds into B', h', c', A' of note 23 and divide by σw.
For instance B' = V·W uses W = O(ε/R⁴) and F_b = −B'/(εσw).
The arg A rate uses A × A'/|A|² with |A| bounded below. These
estimates need no upper bound on εR.

For a unit initial variation let D₀(R) be the running maximum of
1 and |δU|. The scalar integrating factor for δℓ costs at most
exp(Cε/S^(3/2)). Integrating the Λ_U bound and substituting back,

    |δℓ| ≤ C(√R + εR^(5/2)) D₀(R),
    |(δℓ)_R| ≤ C(R^(-1/2) + εR^(3/2)) D₀(R).

Thus |δF_b| is bounded by the following expression. The direct
U partial costs R⁻⁴(1+εR), and εR⁻³ ≤ εR^(-3/2) for R ≥ 1.

    C(R⁻⁴ + R^(-7/2) + εR^(-3/2)) D₀(R).

For the other rows a direct estimate of (∂_ℓ F_i) δℓ would include
a constant times ε² all the way to the cut. Instead put P_i = F_i/Λ.
The exact chain rule along the solution gives

    ∂_ℓ F_i = dP_i/dR − ∂_R P_i − (∂_U P_i) F + P_i ∂_ℓ Λ.

Here |P_i| ≤ C ε R⁻³, |∂_R P_i| ≤ C ε R⁻⁴ and
|∂_U P_i| ≤ C ε R⁻³(1+εR). In particular the last three terms
together are bounded by C ε R⁻⁴, since
(1+εR)(R⁻⁴ + ε R^(-5/2)) ≤ C/R. Multiply by δℓ and integrate the
total derivative by parts. On any subinterval up to R, after
dividing by D₀(R), the costs at variable radius y are at most

| Contribution | Bound up to a constant |
| --- | --- |
| Each boundary | ε y^(-5/2) + ε² y^(-1/2) |
| Integrand after the integration by parts, including the three terms | ε y^(-7/2) + ε² y^(-3/2) |
| Direct integrand from (∂_U F_i) δU | ε y^(-5/2) + ε² y^(-3/2) |

The last row includes any phase average of the force. All the
integrals converge uniformly. The initial chart has bounded first
derivatives by note 23 section 2. Summing the costs from S bounds
D₀(R) by a fixed constant plus a small multiple of itself, with
the multiple below 1/2 for large S and small ε. We obtain a uniform
bound on D₀. From any y up to the cut the remaining increments
in δb and δU_i are respectively

    O(y^(-5/2) + ε/√y),       O(ε y^(-3/2) + ε²/√y).              (3)

## 3. Use mean longitude as clock through the maximum

Let x = dR, v = σp/√d, j = εb/d and let τ be elapsed time in the
chosen direction times d^(3/2). Use the **absolute** increasing clock

    ξ = σ d^(3/2) ℓ,       dξ/dτ = Ω.

In the equations at fixed ξ, ℓ = σ ξ/d^(3/2) has zero variation.
Both endpoint clock readings can vary. Keep x,v,j,h,e,c/λ,θ as
state variables on this part. We can now carry e independently.
In τ the equations have the following form.

    dx/dτ = v,        dv/dτ = −K/x² + d h²/x³ + O(εd²),
    dj/dτ = O(εd²),   de/dτ = O(√d),
    rates of h,c/λ,θ = O(ε d^(3/2)).

Divide by Ω for the ξ equations. Indeed W = O(εd⁴), |V| = O(√d)
and j = −B/d. The energy formula is I = E/n + (f/n)(dj + Ψ)
where dj here is the product d times j. Thus Ω = 1 + O(ε+d)
with state derivatives O(ε+d). All the displayed rate errors have
the same orders for state partials at fixed clock on a compact
collar with x bounded away from zero and |A| near one. This follows
by the same force expansions, now with V = σ√d v e + dh Je/x.
There is no requirement of convergence of ξ partials.

For clarity scale each initial variation by ν, writing Δ = νδ.
At the cut ξ₀, |Δξ₀| is bounded by section 2. The moving initial
state and its Δ variation are bounded too. In particular

    Δj_cut = δb_cut,       |Δe_cut| ≤ C(ν+√d),
    v_cut = sqrt(2K/η − 2j_cut − d h_cut²/η²).

Here j_cut = m + O(εd²), by the value bound for b_R or the
integrals of note 25 starting at η/d. Compare to the radial field
x' = v, v' = −1/x² in ξ, with all other states constant, starting
at x = η, v = sqrt(2/η − 2j_cut). Use exactly the same j_cut and
Δj_cut in the comparison, with Δj_cut in general only O(1). Its
turn x = 1/j_cut lies near one. The two initial velocities differ
by O(ε+d), and so do their scaled variations. Indeed the variation
of the actual velocity is

    (−Δj_cut − d h_cut Δh_cut/η²)/v_cut,

while the comparison has just −Δj_cut divided by its initial velocity.
A common bounded time and compact collar suffice through a short
continuation past the turn, since the limiting velocity crosses
zero with derivative bounded away from zero.

Here is the moving endpoint argument. Write G for the ξ field, y
for the state. The fixed-clock variation starts at
Δy_cut − G_cut Δξ₀. It satisfies the linear equation with coefficient
G_y. On the common interval G and G_y differ uniformly by o(1) from
the limiting field and its state derivative. Subtract the integral
equations for the states, then for the variations, using the same
ξ₀ and Δξ₀ for both fields. The bounded interval and bounded
coefficients give bounded variations and o(1) differences by
Grönwall's inequality. The turn readings differ by o(1) by the
simple crossing. At the event ξ₁ use

    Δξ₁ = −Δv(fixed clock)/G_v,     Δy_end = Δy(fixed clock) + G_end Δξ₁,

where G_v denotes the velocity row. These formulas give bounded
scaled endpoint variations and o(1) differences as well. In particular
ξ₁−ξ₀ agrees in value and Δ variation up to o(1) with

    ∫_η^(1/j_cut) (2/x − 2j_cut)^(-1/2) dx.

For precision, let W be the state variation at a common absolute ξ.
For any slow row i, differentiating the integral with variable limits gives

    Δ(y_end,i − y_cut,i)
      = G_i(ξ₁,y_end) Δξ₁ − G_i(ξ₀,y_cut) Δξ₀
        + ∫_(ξ₀)^(ξ₁) (∂_y G_i)(ξ,y(ξ)) W(ξ) dξ.

Here W' = G_y W with the initial shift above. The oscillating
longitude at a given integration point is identical for the
varied and reference solutions. Consequently there is no ∂_ξ G_i
term, even for the phase-dependent part of the force. This formula
bounds the entire increment including the phase average. Divide
by ν for ordinary derivatives. For b = νj this yields
ν · O(εd²)/ν = O(εd²). For h,c/λ,θ it gives
O(εd^(3/2))/ν = O(ε²√d). This proves (1) by (3) and rotation of
c/λ through the small change in θ. Also Δ(j_cut−m) = o(1).

For the earlier part of the clock difference the exact integral is

    ∫_(dS)^η Ω [2K/x − 2j − d h²/x²]^(-1/2) dx.

The bracket is comparable to 1/x. Its Δ variation is bounded by
C(1 + d/x²), since Δj = δb. The estimate of δΩ in section 2
and the bound on δℓ give ΔΩ = o(1) uniformly. Thus the integrand
and Δ variation are bounded by C√x using d/x ≤ 1/S. For each
fixed lower cut x₀ > 0, on [x₀,η] we have j−m = O(εd²/x₀³)
and Δ(j−m) = o(1) by (3) and the turn estimates. Split the integral
at x₀ and then send x₀ to zero. Adding the two parts gives the
value and Δ variation of

    ∫₀^(1/m) (2/x − 2m)^(-1/2) dx = P(m)

up to o(1). The integral from η to the turn is smooth in its
parameter near one by x = sin²(t)/m. The initial phase and the
frame correction vanish in scaled units, including their Δ variations.
Since Δm = Da this proves (2).

## 4. Inverting even at very small positive binding

At fixed initial z,φ, b = 2β returns and b = −2β escapes fast in
the chosen direction. The component of returns containing 2β has
a left endpoint where M tends to infinity, as in note 25 section 1.
Hence a tends to zero there. By (1) the derivative of a in b is
between 1/2 and 2. Every 0 < a ≤ β therefore has an inverse on
that component. The same argument works along any graph on this
band of b in the stated collars with both slopes at most 100 by
taking the error in (1) sufficiently small. Any other component
would have a right boundary below 2β where the ascent has no
finite turn by openness. It reaches arbitrarily large radii with
strictly positive speed in the chosen direction. By continuity on
each such finite prefix, M tends to infinity and a tends to zero
at that right boundary from inside the component. This contradicts
strict increase and positivity there.
This also identifies the local smooth inverses as z,φ vary.

At fixed a,φ the map z ↦ Z is identity plus an O(ε) displacement
in first derivative and value. Invert by contraction for |Z| ≤ 7,
using the collar up to 7.5. The resulting b,z derivatives in a,Z,φ
are bounded, with the φ derivatives bounded by C/S² + o(1) for b
and O(ε) for z.

Finally the flux argument of note 23 section 5 gives

    0 < c₀ ≤ |∂α/∂φ at fixed a,Z| ≤ C₀.                              (4)

To check uniformity at the maximum use εa = K/R − h²/(2R²).
At fixed h the R derivative with respect to a is −ε/(d²(K−dh²)),
and at fixed a the derivative with respect to h is bounded.
In the energy and momentum equations of note 23 section 2 at
fixed Z,α we have e opposite A, Ψ_R = O(εd⁴) at fixed inner
coordinates and h_I = O(1/λ). The implicit contraction thus still
works, with I_a = O(λε) and h_a = O(ε). The full |R_a| remains
comparable to ε/d². The normal speed |p'| is comparable to d²,
so the flux factor at the turn is comparable to ε just as at S.
The remaining density bounds there are uniform for R ≥ S. Divide
the full determinant bound by the slow block determinant from (1).
This proves (4) with constants independent of the turn radius.

In particular none of these inversions uses a relative error bound
on b−a. That difference at the fixed section can exceed a itself.
