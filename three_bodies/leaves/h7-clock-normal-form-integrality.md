# H7 clock normal form and integrality inputs

Serves the remaining source joins of `h7-clock-residues.md`, hence
C-RES1/C-RES2/C-RES3. **Result: the normal-form, degree, recurrence, cost and
small-input classifications have non-strict hand proofs below.** No false source
step was found in these inputs. No finite-prime calculation is used.
`strict_closed=false`: there is no chemlean certificate, and the bracket residues
are not recomputed here. Independent review found four precision repairs, now
included below; the verdict remains sound-with-fixes hand mathematics.

## Joins made by reading (no program checks these)

1. The clock phase space, the canonical Poisson bracket, and the physical
   identities `r^2=q^2`, `e^2=1` are inputs from note 122. The normalized
   Hamiltonian and the order filtration by powers of `s` are also inputs.
2. The general-mass bracket sums and their angular average are deliberately not
   repeated. This note supplies the normal-form and classification facts which
   `h7-clock-residues.md` previously read from notes 122, 124, 126, 127 and 177.
3. All frequency projections are over `Q(i)`. A good prime avoids the finitely
   many fixed mass denominators and the finitely many numerical denominators in
   the chosen truncation. For a fixed finite list of `j`, the cutoff is fixed
   relative to `p`, and `p` is large enough that every factorial and every
   nonzero frequency other than `+-p` is a unit.
4. Arc statements are polynomial or truncated-series statements. They use no
   reality, positivity or special finite-prime examples. Differentiation always
   precedes substitution of an arc or evaluation at its constant outer point.

## Sources actually read

* `h7-clock-residues.md` and `h7-complex-no-arc.md`, in full.
* Notes 122, 124, 126, 127 and 177, in full.
* Note 181, in full, for the exact `U_0,...,U_5` and bracket-budget assertions.
* No external source and no numerical example was used.

## 1. The polynomial clock equations

### Lemma C-NF1 (fast oscillator)

Let `lambda=1`, `A=r(u^2+1)/2`, `D=q.u`, `P=ru`,
`C=(1-u^2)q/2+Du`, and `delta={.,G_0}`, `G_0=n(A-m)`. Then

    delta A=delta C=delta L=0,
    delta r=D,   delta D=A-r,
    delta q=P,   delta P=C-q,

where `L_ij=q_i u_j-q_j u_i`. Consequently, for
`h_sigma=(r-A-sigma iD)/2` and `g_sigma=(q-C-sigma iP)/2`,

    delta h_sigma=sigma i h_sigma,
    delta g_sigma=sigma i g_sigma,             sigma=+-1.

**Proof.** From `delta q=ru` and `delta u=-(u^2+1)q/(2r)`, direct differentiation
gives the first display. For example,
`delta P=D u+r delta u=C-q`; the other entries are the same substitution.
Applying `delta` again and using `delta A=delta C=0` gives
`delta^2(r-A)=-(r-A)`, `delta^2(q-C)=-(q-C)`, `delta^2P=-P`, and
`delta^2D=-D`. Thus the signed combinations diagonalize `delta`. The resulting
identities are polynomial in the listed generators after `P=ru`; no division by
`r` remains. ∎

The scalar brackets needed for degree counting are exactly those in note 122.
They follow by differentiating `r^2=q^2`. The only degree-changing rule is
`[q_i,P_j]=delta_ij r` after multiplication by `n`; brackets with `L` merely
permute vector indices. Thus an inner bracket lowers the number of linear fast
factors by at most one. Frequency projection and `delta` preserve that degree.

### Lemma C-NF2 (outer gradients and tide recurrence)

With `s=R^(-1/2)`, `e=Y/R`, `z=V/s`, the `Y`-gradient of `s^jF(e,z)` is
`s^(j+2)X_jF`, and its `V`-gradient is `s^(j-1)F_z`, where

    X_jF=F_e+e(z.F_z/2-e.F_e-jF/2).

The outer bracket of orders `i,j` has order `i+j+1`; an inner bracket has order
`i+j`. The homogeneous tide polynomials satisfy

    T_0=1, T_1=e.q,
    lT_l=(2l-1)(e.q)T_(l-1)-(l-1)q^2T_(l-2).

**Proof.** The gradient formulas are the chain rule for
`partial R/partial Y=Y/R=e` and `partial s/partial V=0`. The order assertions use
`X_j` and one outer velocity derivative. For the tides, expand

    (1+2s^2 b_i e.q+s^4 b_i^2q^2)^(-1/2)
      =sum_l (-b_i)^l s^(2l)T_l(e,q)

and differentiate the generating function. The displayed Legendre recurrence is
the coefficient identity. The sum over masses has no `l=1` term because
`sum_i m_i b_i=0`. ∎

### Lemma C-NF3 (finite homological splitting)

Every polynomial `F` of inner degree at most `k` has a unique decomposition
`F=MF+delta chi`, with `MF` invariant and `chi` of zero mean. Both are polynomial
of degree at most `k`. Only division by nonzero integer frequencies occurs.

**Proof.** Diagonalize monomials using `h_sigma,g_sigma` and the invariant
variables. Lemma C-NF1 gives integral frequencies of absolute value at most `k`.
On a nonzero frequency `r`, take `chi_r=F_r/(ir)`. Uniqueness follows since
`delta` is injective on the zero-mean subspace. Note 122's successive
`X=delta M/(lambda k^2)` algorithm is a polynomial implementation of the same
projection; it introduces no trigonometric or eccentricity series. ∎

Increasing-order Lie normalization therefore leaves earlier orders unchanged.
Modulo any fixed cutoff every Lie series is finite. Its inverse is obtained by
reversing the steps and changing the sign of each generator.

## 2. The preliminary transformation

### Lemma C-P1 (exact removal of the point-mass energy)

Put `B=V^2/2-K/R`, `k=(1+2fB/n)^(-1/2)`, `tau=n log k`, and `chi=D tau(B)`.
With `L_chi H={H,chi}`, `exp(L_chi)` is the inner dilation

    q|->kq,  u|->u/k,  r|->kr,  D|->D,  P|->P,
    A|->r(u^2/k+k)/2=A/k-frkB/n,

together with the outer `B_0`-flow for time

    D tau'(B)/f=-D/(1+2fB/n),
    B_0=V.del_Y-KY/R^3.del_V.

In particular its leading outer displacement is `-DV`, and

    G_0+frB |-> n(A/k-m).

**Proof.** Since `B` and `D` are invariant under the generator, the inner and
outer calculations close exactly. On the inner variables the parameter-`v`
dilation is `q|->k^vq,u|->k^-vu`. Substitution and `k^-2-1=2fB/n` give

    n[r(u^2/k+k)/2-m]+frkB=n(A/k-m).

For an outer function `H`, the canonical momentum `fV` gives
`{H,B}=B_0H/f`. Thus the derivative along `exp(L_chi)` is
`D tau'(B)B_0H/f`. Finally `tau'/f=-(1+2fB/n)^(-1)`. This proves the sign and
normalization of note 124's leading displacement `-DV`; no extra factor `f` is
to be inserted in its shifted-tide formulas. ∎

### Lemma C-P2 (integrality and invariant uniqueness)

Through a fixed cutoff below `3p`, the preliminary map and its inverse introduce
no denominator `p`. Undoing the dilation has corrections of order two carrying
`B`; undoing the outer shift starts at order three and carries `D`. The
preliminary step does not change note 122's normalized invariant.

**Proof.** Powers of `k` and `k^-1` have binomial coefficients with denominators
supported at two after fixed constants are removed. Each outer flow derivative
adds three orders. Thus all factorial indices through the cutoff are `<p`. The
inverse changes the sign of the shift and uses `k^-1` in place of `k`; the same
estimate applies. The outer shift contains `D`, and every nonidentity dilation
term contains `B`.

For uniqueness, interpolate `chi` by `v chi`, renormalizing all positive orders.
Write `H_v=T_vG` and `(partial_vT_v)T_v^-1=L_psi`. Jacobi gives
`0=delta{H_v,psi}`. At the first positive order of `psi`, lower-order brackets
are already invariant and the new term is a nonzero-frequency `delta psi_j` if
it is nonzero. An invariant zero-mean term is zero. Induction on order gives
`delta psi=0`, and then `partial_v(T_v^-1G_0)=0`. Therefore
`T_v^-1Z_v=G-T_v^-1G_0` is independent of `v`. This is a finite-order formal
argument, not an analytic convergence assertion. ∎

The cutoff below `3p` here is arithmetic: it controls factorial denominators in
the preliminary map. It is distinct from the looser algebraic cutoff below `4p`
in C-R1, which discards products of two high generators. In the application
through `2p+5+3j`, choose `p`, for the fixed finite list of `j`, large enough that
this order is below `3p`. The `4p` recurrence truncation alone would not prove
preliminary integrality.

## 3. Degree, excess and the small-excess classification

### Lemma C-D1 (degree and excess)

Before the inverse preliminary map, a positive-order term has inner degree at
most half its order. Define its excess by `order-2 degree`. Then:

* a static tide of multipole `l` has degree `l+1`, order `2l+2`, excess zero;
* a preliminary `B`-factor adds two to excess, and an outer shift adds one;
* a pure point term `A B^r` has degree one and even excess `2r`;
* an inner bracket adds at least two to the sum of excesses, and an outer bracket
  at least one;
* `delta`, frequency projection and primitive formation preserve degree.

**Proof.** Sum the leaf degrees and orders. An inner bracket decreases the degree
bound by one and adds the orders; an outer bracket does not decrease the inner
degree and adds one to the order. Lemma C-NF3 proves the last assertion. Induction
on the finite Lie construction proves the bound and the excess rules. ∎

In particular, excess is nonnegative. An excess-zero term is an original tide or
`Z_2=fAB`, or a frequency operation on one. Every bracket and every preliminary
correction has positive excess.

### Lemma C-D2 (refined tree formulas)

Expand a term into tide leaves, pure point leaves, `d_0` preliminary outer
shifts, `h` extra powers of `B`, `I` inner brackets and `O` outer brackets. Let
`N=1+I+O` be the number of leaves and let `D_0` be its degree bound. Then

    D_0=sum(l)+N+d_0-I,
    order-2D_0=d_0+2h+2I+O.                         (Tree)

The frequency is at most `D_0`. If `Q` pure point leaves occur, it is at most
`D_0-Q`, because their only inner factor `A` is invariant.

**Proof.** For a tide leaf use degree `l+1` and order `2l+2`; for a pure point
leaf use degree one and order `2r+2`, including its `r` in `h`. A shift adds one
`D` and three orders. An inner bracket reduces degree by one; an outer bracket
adds one order. Summing gives (Tree). The frequency bound follows from the fast
linear representation. An invariant `A` leaf contributes degree but no
frequency, and neither kind of bracket can create a fast frequency in it. ∎

### Lemma C-D2a (the first two high inputs)

At order `2p`, frequency `sigma p` comes only from the static tide `l=p-1`.
At order `2p+1`, it comes only from the once shifted tide `l=p-2`.

**Proof.** In the even case `D_0=p` and excess zero, so C-D1 leaves exactly the
static tide. In the odd case `D_0=p` and excess one. Thus `d_0+O=1` with all
other counters zero. The shift case gives `l=p-2`; the outer-bracket case is
zero for two static tides and has maximum frequency `<p` if it contains a pure
point leaf. ∎

### Lemma C-D3 (complete inputs at order `2p+2`)

A frequency `sigma p` component of `H_(2p+2)` has excess at most two. Before
reduction modulo `p`, its only possible sources are:

1. the static tide `l=p`;
2. the first `B`-correction in the `k^p` dilation of the tide `l=p-1`;
3. the twice shifted tide `l=p-3`;
4. an inner bracket of two static tides with `l+k=p-1`;
5. an outer bracket of a static tide and a once shifted tide, with total
   multipole index `p-3`.

All other tree shapes either have smaller maximum frequency or vanish as outer
brackets of `V`-independent static tides. A chain containing `Z_2` and one outer
bracket loses at least one frequency by Lemma C-D2.

**Proof.** Frequency `p` forces `D_0>=p`, while the order gives `D_0<=p+1`.
If `D_0=p+1`, (Tree) gives excess zero, leaving only a static tide with `l=p`.
If `D_0=p`, the excess is two. The nonnegative solutions of
`d_0+2h+2I+O=2` are exactly

    (d_0,h,I,O)=(2,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,2),(1,0,0,1).

The first three give items 3, 2 and 4. `O=2` with only static tides vanishes;
if a pure point leaf is present, `D_0-Q<p`. The last solution gives item 5.
There is no bracket with a tide of order `2p` in `H`, since that tide has not yet
been normalized. Thus no unlisted high-generator cross term occurs. The index
relations follow directly from `D_0=p`. ∎

The dilation coefficient is the linear coefficient of
`k^p=(1+2fB/n)^(-p/2)`, namely `-pfB/n`; it vanishes modulo `p`. The static
`tide l=p` has moment `M_p=M_1=0 mod p`. These are exact all-good-prime
statements, not examples.

## 4. The high-order linear recurrence and its cost

### Lemma C-R1 (linear recurrence)

Normalize below `2p`, writing the result `G_0+Z+H`, where `H` starts at `2p`.
Truncate below `4p`. The sum `chi` of all high generators satisfies

    chi=delta^-1(1-M)(H+{Z,chi}),
    normalized high input=MH.

Before undoing the lower transformations, the inverse high transformation gives

    Z+MH-{Z,chi}.

**Proof.** Since two high orders have sum at least `4p`, the transformed high
part is `H-delta chi+{Z,chi}`. Its oscillatory part vanishes exactly when the
displayed recurrence holds. `delta^-1` exists on that subspace by C-NF3.
Bracketing with the invariant `Z` preserves frequency. Terms `{MH,chi}` and all
quadratic `chi` terms lie beyond the cutoff, giving the inverse formula. ∎

Only frequency `+-p` can create a bad division: the degree bound puts every
other frequency below `2p` for the fixed cutoff. Derivatives and brackets are
`p`-integral. Hence the recurrence counts the total denominator valuation; it
does not assume that an individual high correction has a simple pole.

### Lemma C-R2 (operations and relative costs)

Call an outer bracket with `Z_2` **basic**. It costs three orders and acts by a
fixed scalar times `A B_0`; each recurrence bracket is accompanied by one
frequency division. Relative to a basic uncancelled bracket, the complete list
through five spare orders is

| operation | extra cost | arithmetic and outer factor |
| --- | ---: | --- |
| inner `Z_2` | 2 | cancels one division by applying `delta`; carries `B` |
| inner `Z_4` | 4 | cancels one division; carries `B^2` |
| outer `Z_4` | 2 | carries `B` |
| inner `Z_6` | 3 | no general cancellation |
| outer `Z_6` | 4 | no general cancellation |
| inverse preliminary dilation | 2 | carries `B` |
| inverse outer shift | 3 | carries `D` |

There is no extra-cost-one operation. Any further uncancelled division costs at
least three. Later inverse homological steps start at cost six.

**Proof.** `Z_2` and `Z_4` are fixed nonzero constants times `AB` and `AB^2`.
Their inner brackets apply `delta`, which multiplies a frequency-`sigma p`
primitive by `sigma ip`, cancelling its displayed denominator. Their actual
costs are two and four. Replacing one basic bracket but retaining the same number
of uncancelled divisions requires an additional basic bracket, giving extra
costs `(2-3)+3=2` and `(4-3)+3=4`. The outer costs are five and seven for
`Z_4,Z_6`, hence extras two and four. Inner `Z_6` costs six, hence extra three.
Lemma C-P2 proves the inverse rows. There are no normalized orders three or
five, and a low inverse generator acting on a high input adds at least six.
Spare costs add along a chain, so the table is a cost alphabet rather than a
list of only one-operation chains. In particular, two cost-two operations and a
cancelled bracket followed by a nonbasic bracket must be counted whenever their
combined budget permits them. The two global truncations in section 4.2 of
`h7-clock-residues.md` exclude those combinations: spare cost at least four
above a basic `U_2` chain starts at least `4b` above `bN_j`, and more than
`j+1` retained divisions also starts at least `4b` above it. Both exceed `mu`.
Thus C-R2 and that companion budget together, not C-R2 alone, exhaust the
chains. ∎

At the constant point of every admitted arc, `B=0` from `z^2=2K` and `D=0` from
positive eccentricity order. `B_0(B)=0`, so a `B` factor survives all subsequent
basic outer derivatives and still vanishes on evaluation. The same statement for
`D` needs no invariance: it is evaluated after all differentiations.

For a source `U_l=H_(2p+l)^sigma`, the order remaining after `j` basic brackets
is `2+Delta-l` when aiming `Delta` orders above `N_j=2p+2+3j`. Fewer than `j`
uncancelled divisions vanish after multiplication by `p^j`; chains with more
than `j+1` are excluded by the companion global order truncation above. For
`U_0`, the first nonvanishing uncancelled
outer derivative also differentiates a `p`th power. Its nonvanishing linear chain
uses `j+1` basic brackets. The static `l=p` tide in `U_2` likewise uses `j+1`
basic brackets. The once-`p`-divisible top Legendre coefficient in the linear row
and the moment `M_p` in the static row supply the additional fixed integrality
gains already computed in `h7-clock-residues.md`; these gains only improve the
valuation bounds for competing terms.

## 5. Vector indices and the remaining small inputs

### Lemma C-I1 (index bound)

Assign one vector index to `q,P,C`, two to `L`, and zero to scalar fast entries,
using `q^2=r^2`. Inner brackets and frequency operations do not increase the
index count, and preliminary outer shifts do not change it. In the notation of
C-D2 the count is at most

    sum(l)=D_0-1-O-d_0.                              (Index)

On the circular locus every index has rotation weight at most one.

**Proof.** The initial tide has `l` indices from `T_l`; `r` and `A` have none.
The inner bracket table only contracts or permutes indices. The equality in
(Index) uses `N-I=1+O`. At `h_+=h_-=0`, one has `r=A,D=0`; since `r` is a unit,
`u^2=1`, hence `C=0`, `P^2=q^2`, and `q.P=rD=0`. Thus the fast motion is an
orthogonal rotation in the `q,P` plane even in the truncated bilinear ring.
This proves the weight bound without a real circular limit. ∎

### Lemma C-I2 (the five exclusions)

For sufficiently large `p`, with `s=t^b` and `ord_t h_sigma=nu>0`:

* `U_1` has at least `h_sigma^2` before reduction and at least
  `h_sigma^(p-1)` modulo `p`.
* `U_3=O(t^(2nu)) mod p`.
* `U_4=O(t^nu) mod p`.
* `U_5` vanishes on the circular point modulo `p`.

**Proof.** For `U_1`, the only small-excess source is the once shifted
`l=p-2` tide. Its extreme component has `p-2` factors `h_sigma` and one from
`D`. The Legendre reduction `P_(p-2)(X)=X mod p` leaves all `p-1` factors.

For `U_3`, `D_0<=p+1`. At `D_0=p+1` the excess is one. The sole shifted tide
has `l=p-1`; since `P_(p-1)=1 mod p`, its shift derivative vanishes. An outer
bracket of static tides is zero, and a `Z_2` target would require the absent
order-`2p` lower generator. At `D_0=p`, the excess is three, so `O+d_0` is odd
and hence positive. Thus (Index) gives at most `p-2` vector indices, rather
than merely `p-1`. Frequency `p` therefore requires all `p` linear factors to have signed
frequency `sigma`, including at least two scalar factors; each supplies
`h_sigma`. This proves the second item.

For `U_4`, `D_0<=p+2`. At `D_0=p+2` excess zero leaves the static `l=p+1`
tide, which is even under `(q,u)|->(-q,-u)` and cannot have odd frequency `p` on
the circular locus. At `D_0=p+1`, (Index) forces `O=d_0=0`. The two-excess
possibilities are the dilation of the `l=p` tide, killed by `M_p=0 mod p`, and
an inner bracket of static tides with `l+k=p`. A pure `Z_2` leaf would again
require an absent generator of order `2p+2`. In a pair of positive tides with
`l+k=p`, one index lies strictly between `(p-1)/2` and `p`. The all-prime
Legendre symmetry `P_l=P_(p-1-l) mod p` lowers its angular degree before the
bracket, so the index bound becomes `<p`. At `D_0<=p`, (Index) is already `<p`.
Thus no frequency `p` survives modulo `t^nu`.

For `U_5`, `D_0<=p+2`. If `D_0<=p+1`, parity of `O+d_0` makes (Index) `<p`.
At `D_0=p+2` the excess is one. A single shift is the shift of the `l=p` tide,
killed by `M_p`; an outer bracket of static tides is zero; and a `Z_2` outer
bracket would require an absent high lower generator. Hence the circular value
is zero. ∎

The Legendre symmetries used here follow from the generating-function identity
through degree `p-1`,

    (1-2Xt+t^2)^(-1/2)=(1-2Xt+t^2)^((p-1)/2)  mod p,

whose right side is reciprocal. This is an identity for every odd `p`, not a
finite-prime inference.

## 6. Coverage and remaining status

C-D3 exhausts the inputs to the general-mass cubic calculation. C-R1/C-R2
exhaust every bracket and inverse-preliminary chain in the fixed finite order
budget. C-I2 supplies the input valuations used by C-RES3. Combining them with
the order bookkeeping in `h7-clock-residues.md` gives the claimed exclusions for
every sufficiently large good prime and every admitted complex arc. No evenness
assumption on multipoles and no finite-prime example enters these proofs.

No false source display was found. In particular, C-P1 checks the potentially
confusing factor `1/f` in the preliminary outer shift. The calculations here
are nevertheless hand proofs. Strict closure still requires formalization and
independent checking of the polynomial
Lie algebra, the tree classification, the recurrence valuation argument, and
their joins to the residue formulas. `strict_closed=false`.
