# 180. A uniform exterior test across mass equality

Here is a proposed improvement of [note 126](126-b-four-derivatives.md)
section 4. Of its three shrinking lower bounds keep **only**

    (r−A)² + D² ≥ R^(−α).

In particular one finite order and one threshold suffice
for the full compact mass range of that note, with positive
masses, spin slack, outward velocity box and polynomial input
height. Both numbers and α > 0 remain ineffective.
[Note 131](131-b-clock-certificates.md) gives the search
without those constants. This covers a distant outward leg
up to re-entry or fast escape. No hypothesis is made about
the direction of the outer motion or the rate at which the
inner masses approach equality.

I read notes 126, [127](127-b-even-residue.md),
[128](128-b-transverse-launches.md), 131,
[177](177-b-axis-log.md) and [179](179-b-axis-trace.md).
No new outside sources are used. The derivation, arithmetic
and joins to those arguments are by hand.
[Chemlean](../b_axis_parabola.chem.py) checks the velocity
identity, the fourth-power coefficient and determinants.

## 1. The extra velocity term

Use the algebraic arcs and degree-one reductions of note 179,
now allowing Δ = m₁−m₂ to vary. As well as the inverses
in that note adjoin the inverse of m+2K, bounded on the real
family. If Δ(0) ≠ 0 use note 177 directly. If Δ is identically
zero use note 179. Otherwise put ν = ord_t Δ > 0. For large
p, M_(p−2) has order ν and leading coefficient −6 Δ_ν
modulo p by note 128 section 1. As before s = t^b.

Use the residue through N_j+1 from notes 177 and 179 and
divide by s^N_j and the common factor of note 179. This
may give a Laurent series. For each σ the extra term
from N_j−1, with weight σ^j h_σ^p removed, is the jth
outer time derivative of

    L_σ (a_σ·V),            L_σ = σ i M_(p−2)/(4m s).               (1)

All derivatives hold the masses and inner entries fixed.
The term at N_j before differentiation is

    H_(2p+2)^σ / (4cm h_σ^p).

With the two masses replaced by m/2, keeping m fixed,
it gives Q_σ of note 179 after differentiation, since
the factor R^(−p) has zero derivatives and B is conserved.
The difference has coefficients divisible by t^ν by the
integrality over mass parameters. At N_j+1 only the
constant point is needed. When radial, it gives exactly
(2) of note 179, since the masses agree there.

We will separate powers x through x⁴, x = R^(−1/2) on
the central orbit. As in note 179, at the radial constant
point the two signs use X(±T) with X = (1+3WT/2)^(−1/3)
and W² = 2K. Rows j = 1 through 8 separate all four
powers for both signs. In fact after scaling the rows
as in note 177 the two parity blocks are the matrices
checked by the linked scalar program. In each use of this
observation we have a polynomial in x with arc coefficients,
up to the indicated precision for the derivatives. Separate
the coefficients one degree of t at a time. When all lower
ones vanish, only the constant orbit is needed for the
derivatives at that degree.

## 2. When ν ≥ b

If the constant point has 2K−w² ≠ 0 apply note 128.
For nonzero isotropic transverse velocity the argument in
note 179 still works. The additional term (1) is polynomial
of degree at most two in X and cannot cancel the fourth
power singularity. Thus the constant point is radial.

At zero, Q_σ supplies an x² term and (1) an x term.
Separation gives (3) of note 179 and L_σ(0) ξ_σ(0) = 0.
The former excludes ξ_σ(0) = 0. Thus ν > b. The change
to H_(2p+2)^σ now has order greater than b. Repeat the
least order argument in sections 3 and 4 of note 179.
At the first possible degree of B_σ or ρ up to b, the
linear corrections to a_σ·V in (1) are multiplied by
L_σ of positive order, so only L_σ W ξ_σ x is added.
It cannot affect either of the equations on x³ or x⁴.
This yields the same trace contradiction.

## 3. When 0 < ν < b

Put r₀ = b−ν and ε = t^r₀. Before t^r₀ in the residue
scaled at N_j−1, only the first moment term after
removing t^ν can contribute. The four rows of note 177
therefore give, with d₀ = z−w e,

    a_σ·e = O(ε),       d₀ = O(ε),       ρ = d₀² = O(ε²).

We need derivatives through t^h with h = min(2r₀,b).
As before impose z² = 2K to compute them. The error
O(s²) even after multiplication by L_σ = O(1/ε)
has order 2b−r₀ > b.

It is convenient to measure direction from the **terminal**
ray of this central parabola. Let E be the limiting direction
and D the limiting transverse unit direction multiplied
by √ρ. These are formal expressions obtained from e,d₀
by rotation through 2 arcsin(√ρ/W) as in note 179.
Explicitly, with c₁ = √(1−ρ/W²),

    E = (1−2ρ/W²)e + 2c₁ d₀/W,
    D = −2ρ c₁ e/W + (1−2ρ/W²)d₀.

Thus E² = 1, E·D = 0 and D² = ρ. Set U = a_σ·E,
T₀ = a_σ·D, both O(ε). At x put c_x = √(1−ρ x²/W²).
Rotation back through 2 arcsin(x√ρ/W) gives exactly

    a_σ·Y/R = U(1−2ρ x²/W²) − 2 T₀ x c_x/W,
    a_σ·V   = W U x c_x − T₀ x².                                (2)

For the velocity use the radial speed W x c_x and the
transverse speed √ρ x². The formulas use no division by
√ρ and remain valid for isotropic d₀.

### The unequal part of the middle term

Through t^h the change in H_(2p+2)^σ from replacing both
inner masses by m/2 contributes only a multiple of x²,
of order at least ν. Here is why. By homogeneity take out
x^(2p+2). For any fixed finite jet in outer time the
factor x^(2p) is one in characteristic p. The arguments
of the remaining unit-radius polynomial are Y/R,V/x.
They differ from E,W E by O(ε), with longitudinal changes
O(ε²) by the rotation formulas. At E,W E each transverse
derivative of the polynomial is O(ε) by the rotation
argument in note 177 section 3, now modulo ε. For the
static l = p term use its angular pth power as there.
The same is true of the difference **after division by Δ**.
Indeed reflection holds termwise independently of the
masses and the static angular factor is unchanged. The
mass coefficient differences divide by Δ in the localized
polynomial ring with the mass inverses. Thus the discarded
variation is O(t^ν ε²), strictly beyond degree h.

### Two powers that cannot cancel

Now use (1), (2) and the equal-mass Q_σ. At degree zero
only the following polynomial remains for each sign,

    (L_σ W U)₀ x + (−L_σ T₀−m/2)₀ x².

Here the subscript outside parentheses denotes constant
coefficient. Separation forces U = o(ε) and T₀ to have
order exactly r₀, since L_σ has order −r₀ with nonzero
leading coefficient. In particular replacing c_x by one
in L_σ W U x c_x costs o(ε²). The extra term (1) thus
has no x³ or x⁴ through degree h.

For Q_σ use S(v) = 1/2−3v²/8+O(v⁴), directly from the
polynomial in note 179. Since U = o(ε), the only term
besides a multiple of x² through order ε² is

    3m x²(−2 T₀ x/W)²/8 + 3(−T₀ x²)²/2
    = 3(m+W²) T₀² x⁴/(2W²).

If h = 2r₀ the coefficient on x⁴ at degree h is nonzero.
If h = b the logarithmic term contributes a nonzero x³
at that degree, as in note 179. Either one contradicts
separation, also when both degrees agree. This concludes
the no-arc argument.

## 4. Scope

The same descent as in note 179 now needs no mass difference
reciprocal or imposed mass equality. Only the eccentricity
reciprocal has subpower growth. The result is uniform as
claimed. It still requires an eccentricity lower bound at
the specified scale and height control at the section.
Neither is supplied on general later trips by this argument.
