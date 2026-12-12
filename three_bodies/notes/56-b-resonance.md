# 56. Local control of actions near one resonance

This is the local estimate for [note 55](55-b-resonant-drift.md).
I read the analytic estimates in [note 52](52-b-averaging.md).
Here we use finite Fourier sums and a fixed unperturbed
Hamiltonian. The proof is by hand throughout. In particular
the domain estimates, canonical changes and join to the
geometric argument in note 55 have no computer check.
No external source is used.

## 1. Statement

Use three canonical actions I and angles θ of period 2π.
Let K be a large positive integer, p a real centre and
r = K⁻¹². Use a fixed strip width s > 0. For 0 < a ≤ 1 let

    U(a) = { |I−p|∞ < ar,    |Im θ|∞ < as }.

Assume H = h(I) + D(I,θ) is holomorphic there for a = 1,
periodic in the angles and real on real arguments. Assume h
is bounded by a fixed constant and the supremum norm of D
is at most K⁻¹⁰⁰⁰. Write ω = ∇h. Let V be a real linear
subspace of dimension zero or one in the action space.
For all integer vectors k outside V with 0 < |k|₁ ≤ K,
assume

    |k·ω(I)| ≥ K⁻⁹                                                   (1)

throughout the **complex** action polydisc of U(1).

Let Π denote orthogonal projection onto the perpendicular
space of V. On any real orbit segment of length at most
exp(K^(1/4)) in time, staying in |I−p|∞ ≤ r/2,

    |Π(I(t)−I(t₀))|₂ ≤ K⁻¹⁰⁰                                        (2)

for any two times on the segment. This holds for all large
enough K uniformly in p and V. No lower bound is needed
on the divisors for k in V, even if they vanish. The proof
controls only the projection while the orbit stays in the
stated box.

## 2. A single change of variables

Set N = floor(√K) and δ = 1/(4N). At step j = 0,…,N−1
take a = 1−jδ. Suppose the current Hamiltonian is

    h + Z + F,      ‖Z‖ ≤ K⁻⁹⁹⁵,       ‖F‖ ≤ m ≤ K⁻¹⁰⁰⁰

in supremum norm on U(a). Here Z is a trigonometric
polynomial with all indices in V. Initially Z = 0 and F = D.
We keep the same h in every step. Constants C may increase
between bounds and can depend on s.

Write F = A+B+T. In the Fourier series use indices with
|k|₁ ≤ K for A and B, in V for A and outside V for B.
Put all higher modes in T. At any fixed complex I in the
polydisc, the Fourier coefficients satisfy

    |Fₖ| ≤ m exp(−as |k|₁).

Indeed move each angle integral to imaginary height opposite
to the sign of its index, and let the absolute height tend
to as. The vertical sides cancel by periodicity. The series
represents F on smaller strips by the Laurent series in
exp(iθⱼ) in each of the three annuli. The bound gives absolute
convergence there. Since there are at most (2K+1)³ low
indices,

    ‖A‖, ‖B‖ ≤ 27 K³ m         on U(a),
    ‖T‖ ≤ C δ⁻³ exp(−sδK/2) m  on U(a−δ).

For the second bound take out half the exponential decay
and sum the other half as three geometric sums over the
integers. In particular the tail is at most m/4 for large K.

Use the generator

    χ = Σ Fₖ(I) exp(i k·θ) / (i k·ω(I))

over the indices of B. By (1) it is holomorphic and
‖χ‖ ≤ 27 K¹² m on U(a). Opposite indices ensure reality
on real data. With the convention X_χ G = {G,χ}, so
I′ = −∂θχ and θ′ = ∂Iχ, we have {h,χ} = −B.

Measure displacement by the maximum of the component changes
in actions divided by r and in angles divided by s, lifting
the angles continuously. Cauchy's estimate on U(a−δ/4)
bounds the speed in this norm by

    C ‖χ‖ / (rsδ) ≤ C K^(49/2) m ≤ K²⁶ m.

This is less than δ/4. The time v maps Φᵥ for |v| ≤ 1
therefore take U(a−δ) into U(a−δ/2). They are holomorphic
and preserve real data. Indeed on smaller polydiscs the
analytic field has bounded derivative, giving existence and
holomorphic dependence by Picard iteration for short time.
The uniform displacement bound keeps the paths in the
interior, so finitely many such intervals suffice. Uniqueness
gives the inverse with negative time wherever the two maps
are used. These maps preserve the canonical form. In matrix
notation their derivative M solves M′ = J χ″ M with J the
constant canonical skew matrix. Then Mᵀ J⁻¹ M has zero
derivative by symmetry of the Hessian.

For any bounded holomorphic G on U(a), the same Cauchy
estimate on its differential in the displacement norm gives

    ‖G ∘ Φᵥ − G‖ ≤ C δ⁻¹ K²⁶ m ‖G‖ ≤ K²⁷ m ‖G‖

on U(a−δ). For h use the exact identity instead,

    h ∘ Φ₁ = h − ∫₀¹ B ∘ Φᵥ dv.

Thus the pulled back Hamiltonian has the form h + Z + A + F₊
with

    F₊ = T + (Z+F) ∘ Φ₁ − (Z+F) − ∫₀¹ (B ∘ Φᵥ − B) dv.

The supremum norm on U(a−δ) satisfies

    ‖F₊‖ ≤ m/4 + K²⁷ m (K⁻⁹⁹⁵ + m + 27 K³ m) ≤ m/2.

All smallness tests used here hold for sufficiently large K.
In particular δK ≥ √K/4 while δ⁻¹ ≤ 4√K.

## 3. Following the original motion

Use mⱼ = K⁻¹⁰⁰⁰ 2^(−j). The cumulative cost for Z is
at most 27 K³ Σ mⱼ ≤ 54 K⁻⁹⁹⁷ ≤ K⁻⁹⁹⁵. This closes the
induction. After N steps we have on U(3/4)

    H ∘ Φ = h + Z_final + F_final,
    ‖F_final‖ ≤ K⁻¹⁰⁰⁰ 2^(−N),

where Φ is the composite taking the new coordinates to
the old ones. Every index of Z_final lies in V. The total
displacement in the normalized norm is at most

    Σ K²⁶ mⱼ ≤ 2 K⁻⁹⁷⁴ ≤ K⁻⁹⁷³.

For real points in the closed half polydisc one can apply
the inverse steps in succession. The partial sums of the
same displacement bound keep the intermediate points within
radius 5r/8 for large K, where every step in either direction
is defined. The inverse is thus defined smoothly along the
given orbit segment. By preservation of the canonical form
it takes that orbit to a solution for the displayed transformed
Hamiltonian with the same time parameter.

For the transformed action I* we have

    d(Π I*)/dt = −Π ∂θ F_final.

Indeed the derivative of each Fourier mode of Z_final
points along its index. On real points of radius at most
5r/8 the angular derivative has Euclidean norm at most
C K⁻¹⁰⁰⁰ 2^(−N) by Cauchy on a fixed smaller angle strip.
Integrating and allowing for the two endpoint changes gives

    |Π ΔI|₂ ≤ 2√3 r K⁻⁹⁷³ + C K⁻¹⁰⁰⁰ exp(K^(1/4)) 2^(−N).

The right hand side is smaller than K⁻¹⁰⁰ for all sufficiently
large K. This proves (2).
