# 175. Initial clearance excludes even varying tilt directions

Consider the two-parameter construction of
[note 170](170-b-rational-tilt.md). For each mass triple

    (1,2,3),    (1,1,1),    (1,1,2),    (3,4,5)

all sufficiently small ε and t > 0 give strict hits
**uniformly over all normalized height directions**.
There is no height or rationality restriction on these
directions. The result persists in a neighborhood of
each mass ratio. It concerns the specified velocities
and positions of that family. It does not exclude
survivors with other choices of in-plane velocity.

I read notes 170, [171](171-b-raised-floor.md),
[172](172-b-local-tilt.md), [173](173-b-gram-graph.md) and
[174](174-b-gram-directions.md). No outside sources are
used. The coefficient formulas, interpolation arguments
and limiting contradiction are by hand. The checks are
[the centre identity](../b_gram_center.py) and a
[cover of the possible directions](../b_gram_clearance.py).
[The tests](../../tests/test_b_gram_clearance.py) check
the mass grid and the four covers.

## 1. Why the first projection vanishes

Keep the notation x, a, A, ε, r = t² and h of notes
173 and 174. We show the identity

    (A⁵ + 5 A³ + 4 A) a(h) = 0.                                 (1)

It puts the first-order tilt term entirely in the
0, ±i, ±2i spectral spaces, so Pλ a(h) = 0. This holds
for all masses in the band.

Here are explicit formulas for the verification. Write L
for W of note 170 minus its unweighted mean. Its three
entries are the coefficients of r in the squared physical
lengths. For a triple v let M(v) be the symmetric matrix
with diagonal v₁,v₂ and off-diagonal (v₁+v₂−v₃)/2.
At ε = 0 put

    E₀ = [2 1; 1 2],     E₁ = M(L),      S = [0 −3; 3 0],
    C₀ = M(3 (J/√3) X W),      s = weighted mean(L)/4.

The coefficient of r in f is s. The scaled Gram blocks
of a are

    positions      (E₁ − 2s E₀)/2,
    cross          √3 (C₀ − s S/2)/6,
    velocities     (3 E₁ + Sᵀ E₀⁻¹ C₀ + C₀ E₀⁻¹ S
                         + 3 h hᵀ + 3s E₀)/6.

Indeed the position Gram matrix is E₀+r E₁ to first
order. The deformation has trace zero on the plane, so
the oriented area has no linear change. This makes the
physical cross block S+r C₀ to this order by the prescribed
rates. The corrections to velocity are linear combinations
of the two positions with coefficient matrix r E₀⁻¹ C₀
to first order. The normal products contribute 3 r h hᵀ.
Finally use the three scale factors of note 174 section 3.

The test evaluates (1) exactly in ℚ(√3) at heights
(1,0), (0,1), (1,1), sufficient by homogeneity of degree
two. For mass interpolation normalize the masses to
u,v,w with sum one and put P = uv+uw+vw. After multiplying
by P³(ρ²+12) the entries of a have degree at most eight
in u,v. To see this, W has denominator P(ρ²+12) and
numerator degree at most three since B is affine.
XW has denominator P²(ρ²+12) and numerator degree at most
five. The matrix J/√3 on triples has denominator P and
numerator degree at most two. In fact, for z a mean-zero
triple put y = (Id−B)z. Its first two output entries are

    −2w (y₂−y₃)/(3P),    2v (y₁−y₃)/(3P)

by note 170. The third is fixed by centering and the
factors w,v cancel when dividing by their pair weight.
The extra weighted mean in s also fits the asserted
denominator. Since A is affine, the cleared left side
of (1) has degree at most thirteen. Check the 105 mass
triples proportional to

    (i+1,j+1,14−i−j),      i,j ≥ 0,      i+j ≤ 13.

The successive line argument of note 173 proves (1)
identically.

## 2. A necessary condition on the limiting direction

If the assertion fails, take a sequence of survivors
with ε,t tending to zero. Normalize max |hᵢ| = 1.
Section 1 of note 174 gives upper and positive lower
bounds on r/ε. For this conclusion real heights are
allowed. The required cancellation follows directly
from the construction. The sign bound of note 171
section 2 only uses y = −C B g in this case, with no
appeal to the classification of rational zeros. A zero
binding deficit would force equal sides by note 79,
contradicting W ≠ 0.

Pass to a subsequence with h converging to h* and
r/ε converging to k > 0. The first component of the
projected equation in note 174, divided by ε after (1),
gives

    B(h*) + k C(h*) = 0.

Clearance at launch imposes three additional conditions.
Indeed the physical squared lengths are 2+r Lᵢ+O(r²)
and d² = 2−4ε+O(ε²). Therefore

    4 + k Lᵢ(h*) ≥ 0.

Put d₁ = Re(conjugate(B) C). Eliminating k gives the
necessary conditions

    Im(conjugate(B) C) = 0,       d₁ ≤ 0,
    4 |C|² − d₁ Lᵢ ≥ 0     for all three pairs.                 (2)

No division by C is needed.

## 3. A finite cover

The complex coefficients B,C and real entries Lᵢ are
homogeneous in h of degrees two, four and two. Evaluate
on (1,j) and interpolate at j = −1,0,1 for the quadratics
and j = −2,−1,0,1,2 for the quartic. Reversing the lists
of coefficients gives the polynomials on (j,1). These
two charts for −1 ≤ j ≤ 1 suffice by simultaneous sign
symmetry. The program evaluates by interval Horner
recursion. It discards a closed subinterval only on a
strict failure of (2), otherwise bisecting it. Failure
to finish a cover gives no conclusion.

The complete outward interval checks at 160 bits give
the following counts of final subintervals and maximum
numbers of bisections along a path.

| Masses | (1,j) count | Depth | (j,1) count | Depth |
| --- | ---: | ---: | ---: | ---: |
| 1,2,3 | 14 | 5 | 13 | 5 |
| 1,1,1 | 11 | 5 | 12 | 5 |
| 1,1,2 | 15 | 5 | 14 | 5 |
| 3,4,5 | 12 | 4 | 18 | 6 |

Thus no limiting direction exists for the indicated
masses. Each exclusion is strict on a compact interval,
and the coefficients vary continuously in the masses.
The same finite collection of exclusions persists in
a neighborhood. The identities above hold throughout
that neighborhood, which may be taken inside the band.
The next section gives a conservative threshold for the four listed triples.

## 4. One explicit range

For the four triples we claim it suffices that

    0 < ε ≤ 10⁻¹⁶⁰,       0 < r = t² ≤ 10⁻¹⁶⁰.

These constants are chosen to simplify the error bounds.
As in note 170 take ε = 1/N and write the actual floor as
√2 (1−γ ε⁶)/(1+ε), with 0 ≤ γ ≤ 1 to allow for truncation.
Normalize max |hᵢ| = 1. Assume survival.

First |Wᵢ| ≤ 2 by the nonnegative unit row sums of the
gap operator and W = 6(B−Id)H₀/(ρ²+12) from note 170.
The range of the three squared height differences is
at least 3/4. Indeed the smallest of three distances
on a line is at most half the largest, which is at
least one. Since H₀ = −C B W with C < 15, the range
of W is at least 1/20. Hence min Lᵢ ≤ −1/60. Each
squared physical length is

    2 + r Lᵢ + r² dᵢ,     |Lᵢ| ≤ 4,     0 ≤ dᵢ ≤ 100

by the two deformation vectors of note 170. As
d² ≥ 2−4ε−4ε⁶, clearance gives

    r ≤ 500 ε,      4 + (r/ε) Lᵢ ≥ −10⁻¹⁵⁰.                     (3)

Hereafter B,C denote the two complex coefficients of
note 174, rather than the gap operator and shift scalar.

### A bound for the initial expansion

Write s₀ = ε+r. With γ fixed, each component of the
initial x extends analytically to |ε|,|r| ≤ 10⁻⁹
and has magnitude at most 1000 there. Here squared
norms in the formulas are extended by bilinear products.
To check the bound, use the formulas in
[the expansion](../b_gram_family.py) with the extra
factor 1−γ ε⁶. Each of the two position vectors varies
by less than 10⁻⁸ in Euclidean norm, so its Gram entries
change by less than 10⁻⁷. Their determinant has magnitude
above two. The floor is within 10⁻⁸ of √2, and the
inertia and f are within 10⁻⁶ of one. In particular the
square root of f d²/12 has the analytic branch near
1/√6. The three prescribed rates have magnitude below
1000 |r|. Indeed |(XW)ᵢ| ≤ 16 by unit row sums in
X = 9 B_gap/ρ²−Id. Passing from maximum norm to metric
norm costs at most three by note 169, and back costs
at most √10. Thus each right side in the two Gram
solves is bounded by 1500 |r|. Each solved coefficient
has magnitude below 10⁴ |r| by the determinant bound.
The in-plane velocities have norm below five, and the
normal products add at most 12 |r| to each physical
velocity Gram entry. Both scaling factors have magnitude
below two. These bounds imply the asserted majorant.

Apply the ordinary one-variable Cauchy coefficient bound
along (ε,r) = z (ε,r)/s₀, using the real parameters on
the right. Summing the tail from degree j costs at most
2000 (10⁹ s₀)ʲ. Equivalently this follows by integrating
the power series against the j-th Fourier character on
the circle and then summing a geometric series. In
particular

    |x| ≤ 2 · 10¹² s₀,     |x−r a| ≤ 2 · 10²¹ s₀²,
    |x−r a−ε² b−εr c−r² e| ≤ 2 · 10³⁰ s₀³.

There is no pure ε term, and the coefficients through
degree two are unaffected by γ. The original δ is
at most 10⁻⁴⁰ in absolute value by these estimates,
the squared physical lengths above and the scale change.
Indeed the scaled mean squared speed differs from one
by at most 4 |x| in the new frame, and f−1 has magnitude
below 10 s₀ on these real data. If δ ≤ 0 note 79 already
excludes survival, so we are inside the band.

In the notation of note 172 we have η ≤ 10²⁴ (ε²+r).
To see this, |a| ≤ 10¹² by the coefficient estimate,
so |x| ≤ 10¹² r + 2 · 10²¹ s₀². The three scalar
deviations and √A in η are each at most 4 |x|, by
taking the three pair products from the Gram matrix,
and h² in that note is at most 10r by the normal
velocity formula. Also f−1 ≥ ε−10r from the length
formulas. The necessary inequality of note 172 now
gives r ≥ 10⁻⁵⁰ ε.

### Transferring the interval margins

For the four triples the projection sum is at most 1000,
checked when computing the coefficients. The bilinear
operator of the integral J in note 174 has norm at most
2 · 10⁹ by integrating exp(−t/2) times 1000 · 1000²
from note 173. Replace J(x) by r² J(a), at cost at most

    2 · 10⁹ (|x| + r |a|) |x−r a|.

Apply the projection, using (1) and Pλ b = 0. The
initial expansion bounds and note 173 (1) give

    |ε r B + r² C| ≤ 10⁶² s₀³.

Since s₀ ≤ 501 ε and r ≥ 10⁻⁵⁰ ε, division by ε r gives

    |B + k C| ≤ 10⁻³⁸,     k = r/ε.

The covers in section 3 in fact require |C|, |Lᵢ| ≤ 10⁶
and a strict violation of at least one inequality or
equality in (2) by more than 10⁻¹⁶. The last display
gives |Im(conjugate(B) C)| ≤ 10⁻³² and
|d₁+k|C|²| ≤ 10⁻³². Hence d₁ ≤ 10⁻³², and by (3)

    4 |C|² − d₁ Lᵢ ≥ −10⁻¹⁵⁰ |C|² − 10⁻³² |Lᵢ|.

These errors are smaller than the certified margin.
This contradiction proves the explicit range.
