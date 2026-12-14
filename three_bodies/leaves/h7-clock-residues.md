# H7 clock cubic and linear residues

Serves C-RES1/C-RES2/C-RES3 of `h7-complex-no-arc.md`, hence the clock part of
B1/B2-L. **Result: the three missing calculations are supplied below as hand
proofs.** No false step was found in notes 181 or 186. This is not a strict
closure: the normal-form recurrences and vector-index calculus remain hand
inputs, and there is no chemlean certificate. The independent review's case
repairs are included below; that review is still non-strict.
`strict_closed=false`.

## Joins made by reading (no program checks these)

1. Note 122's polynomial clock, note 124's preliminary transformation, and note
   126's high-order linear recurrence are read, not rederived. So are the
   bracket costs and the excess/degree formulas recalled in section 4. The
   calculations new here start with those formulas.
2. The classification of small-excess inputs follows notes 127 and 177. The two
   general-mass bracket sums, their angular average, the linear Legendre
   quotient, and the finite order-budget enumeration are recomputed here.
3. All identities are polynomial over `Q(i)` until an indicated reduction modulo
   `p`. Angular averages are Laurent constant terms, not real integrals. No
   reality, positivity, boundedness, or restriction on `b,nu` is used.
4. Primes are good for the fixed masses and other fixed constants, and large
   enough for the fixed finite list of `j`. Finite-prime programs are algebra
   checks only, not evidence for the all-prime quantifier.

## Sources actually read

* `h7-complex-no-arc.md`, `h7-clock-residues.review.md`, and notes 181 and
  186, in full.
* For the clock and denominator recurrence: notes 122, 124 and 126, in full.
* For the bracket sums and vector-index count: notes 127 and 177, in full.
* Note 129, in full, for the analogous prime-residue and outer-derivative
  bookkeeping.
* `tests/test_b_axis_cubic.py`, `tests/test_b_axis_weights.py`,
  `tests/test_b_even_sums.py`, `three_bodies/b_axis_weights.py`, and
  `three_bodies/b_even_sums.chem.py`, in full. These check selected modular
  values or scalar identities only.
* No outside paper or textbook was used.

## 1. Notation and all-prime polynomial inputs

Write the fixed inner masses as `alpha,beta`, with `alpha!=beta`, and put

    m=alpha+beta,  n=alpha beta/m,  K=m+c,  f=mc/K,
    rho=-beta/alpha,  d=(p-1)/2,
    M_l=alpha(-beta/m)^l+beta(alpha/m)^l.

Negative moment indices are formal and are used only modulo `p`; Fermat gives

    M_(p-1-l)=M_(-l),  M_(p-3-l)=M_(-2-l)  (mod p).

For either sign suppress `sigma` in the input calculation and put

    h=h_sigma,  g=g_sigma,  G_sigma=Y.g_sigma,  x=G_sigma/(R h).

Define `E_l` for **every** `l>=0` by the angular average

    E_l(x)=-<(1-cos theta) P_l(u)>,
    u=x^2+(1-x^2)cos theta.                                  (E)

Here `< >` is the constant term under `cos theta=(z+z^-1)/2`. Note 127 (5)
also gives the polynomial identity

    E_l(x)=-P_l(x)^2+(1-x^2)P_l'(x)^2/[l(l+1)]  (l>0),

with `E_0=-1` directly from (E). The fraction is reduced modulo `p` only when
`l(l+1)` is `p`-integral. In particular `E_(p-1)=-1` comes from the average
and generating function, not from reducing the fraction at `l=p-1`.
Reduction modulo
`p` gives

    P_(p-1-l)=P_l,  E_(p-1-l)=E_l,  E_(p-1)=E_0=-1,
    sum_(l=0)^(p-1) E_l=0.                                   (S)

Indeed the Legendre generating function through degree `p-1` is
`(1-2ut+t^2)^d`. The last sum is `-2^d <(1-cos theta)^(d+1)>`, and
`<(1-cos theta)^(d+1)>=binom(p+1,d+1)/2^(d+1)=0 mod p`.

## 2. C-RES1: the complete cubic residue

### 2.1 Exhaustive small-excess input and the two general-mass sums

At order `2p+2`, the small-excess list of note 127 section 3 leaves:

* the static `l=p` tide, killed modulo `p` at the cubic stage by `M_p=M_1=0`;
* the dilation of the `l=p-1` tide, whose first correction is divisible by `p`
  and vanishes modulo `p`;
* the twice shifted `l=p-3` tide. Since `P_(p-3)=P_2`, after removal of
  `h^p R^(-p-1)` its angular degree is at most two;
* the inner-bracket and outer-bracket sums. Note 127's denominator averaging
  uses only `k=p-1-l` or `k=p-3-l`, hence applies without an evenness premise.

After the same removal, the two sums are exactly

    I = sum_(l=2)^(p-3) M_l M_(p-1-l) E_l(x),
    O = sum_(l=2)^(p-5) M_l M_(p-3-l) E_(l+1)(x),

with respective scalar factors `c^2/(2n)` and `c^2/(2f)`. These are note 181
(2), but now without discarding odd multipoles.

The mass products are

    M_l M_(-l)=alpha^2+beta^2+alpha beta(rho^l+rho^-l),
    M_(l-1) M_(-1-l)=M_(-2)-m^2(rho^l+rho^-l),

because `A_1 A_2=-alpha beta/m^2` for `A_1=-beta/m`, `A_2=alpha/m`.
Define

    F(x)=sum_(l=0)^(p-1) rho^l E_l(x).

Extending the sums and using (S) therefore gives the exact identities

    I = 2 alpha beta F(x)+2m^2,
    O = -2m^2 F(x)+2M_(-1)^2-2m M_(-2) E_1(x).             (Mass)

For `O`, set `j=l+1`. The two omitted endpoint terms contribute `-2M_(-1)^2`;
the two adjacent terms contribute `2mM_(-2)E_1(x)`; the next two vanish since
`M_1=0`. This is the general-`x` form of note 177's appendix. In particular,
the missing low-degree terms are explicit rather than merely asserted:

    c^2 I/(2n)+c^2 O/(2f) = -c m^2 F(x)+L_p(x),
    L_p(x)=c^2m^2/n+c^2M_(-1)^2/f-c^2mM_(-2)E_1(x)/f,
    deg L_p <= 2.                                            (Low)

The static term is treated separately in section 2.4. Every term from the two
sums or the twice shifted tide has angular degree at most two after the
leading term extracted below, and hence at least one more power of `h` after
restoration.

### 2.2 Exact angular average and top coefficient

Since `u=1-(1-cos theta)(1-x^2)`, the generating-function form of (E) gives

    F(x)=-<v ((1-rho)^2+2rho v(1-x^2))^d>,  v=1-cos theta.  (F)

Consequently, modulo terms of degree at most two,

    c^2 I/(2n)+c^2 O/(2f)
      = c m^2 <v ((1-rho)^2+2rho v(1-x^2))^d>.             (Avg)

The coefficient of `x^(2d)` is zero because `<v^(d+1)>=0 mod p`. For
`x^(2d-2)`, choose one factor `(1-rho)^2` and the `-2rho v x^2` part of every
other factor. Choosing instead the constant part of one `2rho v(1-x^2)` factor
again contains `v^(d+1)` and vanishes. Since `<v^d>=binom(2d,d)/2^d`, the exact
coefficient is

    C_p=c m^2 d(1-rho)^2(-2rho)^(d-1) binom(2d,d)/2^d,
    2d-2=p-3.                                                (Cubic)

It is a unit at every good prime: `c,m,d`, `1-rho=m/alpha`, `-2rho`,
`binom(2d,d)`, and `2^d` are all nonzero modulo `p`.

### 2.3 Restore the eccentricity and outer factors

The leading term of the normalized input is therefore exactly

    C_p h^p R^(-p-1) x^(p-3)
      = C_p h^3 G_sigma^p R^(-2p) (R^2/G_sigma^3).          (Restore)

All omitted terms in the two sums and the twice shifted tide have lower angular
degree and hence at least `h^4` after restoration. With `j` basic outer `Z_2`
brackets, the factors `G_sigma^p R^(-2p)` are annihilated by `B_0` modulo `p`.
Thus, after the common factor in `h7-complex-no-arc.md` is removed, the cubic
row is a `j`-independent unit times `R^2/G_sigma^3`. Its scalar has leading
order `3nu` and nonzero leading coefficient `C_p` times the corresponding
nonzero leading coefficients of `h^3` and `(e.g_sigma)^p`.

### 2.4 The unrestricted static row

The static `l=p` input cannot contribute with only `j` uncancelled divisions:
its factor `M_p` makes the result vanish after multiplication by `p^j`. With
`j+1` basic brackets, divide its integral primitive by `p` before reduction.
On the exact circle `P_p(X)=X^p mod p`, so its frequency-`sigma p` part is an
integral `j`-independent scalar times

    G_sigma^p R^(-2p-1).

Again `B_0` kills `G_sigma^p R^(-2p)` modulo `p`. The extra outer derivative
and its factor `-A/(sigma i)` therefore give exactly the unrestricted
`B_0(R^-1)` row at degree `3b`. No residue of `M_p/p` is needed.

This completes the cubic and static input calculations, conditional only on
the explicitly read normal-form classification.

## 3. C-RES2: the complete linear residue

The coefficient formula for a Legendre polynomial and `P_(p-1)(X)=1 mod p`
show that every positive-degree coefficient is divisible by `p`. Its top
coefficient is

    Lambda_p=binom(2p-2,p-1)/2^(p-1).

It has exact `p`-adic valuation one, and more precisely

    binom(2p-2,p-1)/p
      = (prod_(k=1)^(p-2)(p+k))/(p-1)!
      = (prod_(k=1)^(p-2)(1+p/k))/(p-1)
      = -1 (mod p),
    Lambda_p/p=-1 (mod p).                                   (Lambda)

For the last congruence reduce the `p`-integral expression modulo `p`: every
factor `1+p/k` is `1`, and `(p-1)!=-(p-2)! mod p`. No harmonic-sum congruence
is needed. The displayed product identity itself is exact over `Q`.

Start with

    U_0=-c M_(p-1) h R^(-p) T_(p-1)(Y/R,g).

Homogenization uses `g^2=h^2`. A term of angular degree `p-1-2q` contains
`h^(1+2q)`. Thus only the top term has one factor of `h`; every positive-degree
lower term has at least `h^3` and a Legendre coefficient divisible by `p`, so
it is integral after the required division by `p`.

The constant Legendre term is a separate case: its coefficient is the unit
constant of `P_(p-1)(X)=1 mod p`, and its homogenized inner factor is `h^p`.
It is not asserted to be integral before differentiation. With the `j+1`
basic outer brackets, its first uncancelled outer derivative acts on
`R^(-p)` and supplies the missing factor of `p`; subsequent derivatives
preserve integrality. This restores integrality after differentiation and
division by `p`, and its eccentricity order is at least `pnu`.

For the top term, `M_(p-1)=m mod p` and (Lambda) give, after that division,

    U_(0,top)/p = c m h G_sigma^(p-1) R^(-2p+1)
      = c m h G_sigma^p R^(-2p) (R/G_sigma)  (mod p).       (Linear)

With `j+1` basic brackets, the `p`th powers are again killed by outer
differentiation. The additional outer derivative and its factor
`-A(0)/(sigma i)` leave the row `B_0(R/G_sigma)` before the last `j`th-power
bookkeeping. Its multiplier is a unit: after the common extraction it is the
nonzero signed scalar `-c m A(0)/(sigma i)` times the nonzero leading
coefficient of `h` and `(e.g_sigma)^p`. It is independent of `j`.

Each positive-degree lower Legendre term occurs no earlier than `b+3nu` above
`bN_j`, while the constant term occurs no earlier than `b+pnu`. Both orders
exceed `mu`, since `b+3nu>3nu>=mu` and `p>=3`. Thus the claim about all other
Legendre terms is an order exclusion, not an assumption that they vanish.

## 4. C-RES3: denominator and order exclusion

### 4.1 The input valuations

The vector-index conventions of notes 177 and 181 assign one index to `q,P,C`,
two to `L`, and zero to the other scalar entries, with `q^2=r^2` used to reduce
indices. For a term with `D_0` as in note 177,

    sum(l)=D_0-1-O-d_0,
    order-2D_0=d_0+2h_0+2I+O.                              (Index)

On the circle, rotation frequency is bounded by the number of vector indices.
Off the circle, a scalar entry in an extreme frequency component supplies a
factor `h_sigma`. These are bilinear polynomial statements and work modulo any
fixed power of the arc variable.

The resulting input facts are:

* `U_1` has at least `h^2` before reduction. Its once shifted `l=p-2` tide has
  at least `h^(p-1)` modulo `p`, by `P_(p-2)(X)=X`.
* `U_3` is `O(t^(2nu))` modulo `p`. At `D_0=p+1`, the excess-one possibilities
  are those of note 177 section 3 and vanish. At `D_0=p`, the vector-index
  count is at most `p-2`; frequency `p` forces all `p` linear entries to have
  frequency `sigma`, so at least two scalar entries supply `h`.
* Modulo `t^nu`, `U_4` is `O(t^nu)`. At `D_0<=p` there are too few vector
  indices. At `D_0=p+2`, the sole static `p+1` tide is even and cannot carry
  odd frequency `p`. At `D_0=p+1`, the excess-two equation also permits
  `d_0=1` and `h_0=I=O=0`: a single once-shifted tide with `l=p`. This
  dilation is killed by `M_p=0 mod p`. The only other sufficiently large
  index count is an inner bracket of static leaves with total index `p`. One
  Legendre index is strictly between `(p-1)/2` and `p`; `P_l=P_(p-1-l)`
  lowers the index bound before the bracket. A pure `Z_2` leaf would require
  an absent lower generator of order `2p+2`.
* `U_5` vanishes on the circle modulo `p`. For `D_0<=p+1`, the index sum is
  below `p` by the parity of `O+d_0`. At `D_0=p+2`, a single shift of the `p`
  tide is killed by `M_p`; an outer bracket of static tides is zero; and the
  `Z_2` target is absent as above.

These arguments use the whole index sum, including odd multipoles. They do not
use a real circular limit: modulo `t^nu`, `D=0`, `r=A`, `C=0`, and `q,P` have
equal bilinear square and are orthogonal, which is all the rotation argument
requires.

### 4.2 Exhaustive bracket-cost budget

Start at `2p+3j`, as in note 181 section 4. An outer `Z_2` bracket costs three
and is called basic. Relative to that cost:

    inner Z_2: +2, cancels a division, and carries B;
    inner Z_4: +4, cancels a division, and carries B;
    outer Z_4: +2 and carries B;
    inner Z_6: +3;       outer Z_6: +4;
    inverse preliminary dilation: +2 and carries B;
    inverse outer shift: +3 and carries the inner factor D.

There is no `Z_3` or `Z_5`; a further uncancelled division costs at least
three. All factorials and nonexceptional frequency denominators are units.
The recurrence, rather than an assumption about an individual high correction,
counts the total number of uncancelled powers of `p`.

`B_0(B)=0`, and the constant arc point satisfies both `B=0` (from `z^2=2K`)
and `D=0`. Hence a spare two-order `B` factor or the inverse dilation vanishes
at the required evaluation, and the inverse outer shift vanishes there too.
For `U_0`, the first uncancelled outer derivative of the `p`th powers supplies
one further factor of `p`, so `j+1` uncancelled divisions are required. A
preceding cancelled inner bracket leaves a factor `B` or `B^2`, killed by the
basic outer derivative. The possible inner `Z_6` after such a bracket has
total extra cost five; only inner `Z_2` can precede it, and that bracket leaves
`B` fixed. These are the exceptional subcases in note 181 section 4, not extra
unbudgeted chains.

Let `q` be the number of retained uncancelled divisions. Terms with `q<j`
vanish after multiplication by `p^j`. Two truncations make the following
low-budget table exhaustive rather than merely a list of examples:

* spare cost at least four above a basic `U_2` chain starts at least `4b`
  above `bN_j`, and `4b>3b>=mu`;
* if `q=j+1+r` with `r>=1`, the source and bracket costs give order at least
  `b(l+1+3r)>=4b` above `bN_j`, so every chain with more than `j+1` retained
  divisions is also beyond `mu`.

Orders in the table are above `bN_j`, and `B=0` or `D=0` means vanishing at
the constant point.

| source and chain | earliest order or exact fate |
| --- | --- |
| `U_0`, `j+1` basic brackets | `b+nu`; the unit linear row of section 3 |
| `U_0`, lower Legendre terms | at least `b+3nu` |
| `U_0`, up to two spare orders | `B=0`; no one-spare-order operation exists |
| `U_1`, `j` retained divisions | at least `(p-1)nu-b` |
| `U_1`, `j+1` retained divisions | at least `2b+2nu`, using unreduced `h^2` |
| `U_2`, `j` basic brackets | `3nu`; the unit cubic row of section 2 |
| `U_2`, two spare orders | `B=0`, or at least `2b+2nu` after one inner differentiation |
| `U_2`, three spare nonbasic orders | `D=0`, or at least `h^2` and hence zero on the circle |
| `U_2`, `j+1` basic brackets | `3b`; the unrestricted static row |
| `U_3`, basic brackets | at least `b+2nu`; two spare orders give `B=0` |
| `U_4`, basic brackets | at least `2b+nu`; no spare nonbasic order remains |
| `U_5`, basic brackets | degree `3b`, but zero on the circle modulo `p` |
| `U_l`, `l>=6`, basic brackets | at least `4b` |

For example, the `U_1` bounds differ because its source is one order above
`2p+2`, while `j+1` rather than `j` basic brackets add three more orders. The
`U_2` two-spare-order inner differentiation lowers `h^3` only to `h^2`, giving
`2b+2nu`, not a competing term at `mu`.

Finally,

    2b+2nu>mu,  b+2nu>mu,  2b+nu>mu,  b+3nu>mu,
    (p-1)nu-b>3b>=mu  for p>4b+1,

because `b,nu` are positive integers and `mu=min(3nu,b+nu)<=3b`. Every source
and every way to retain the required powers of `p` is therefore either later
than `mu`, zero at the constant point, or one of the three rows. Before taking
the coefficient there is no nonintegral fraction that has to be reduced modulo
`p`. This proves the denominator and order exclusion for every fixed finite
list of `j`, with a prime bound depending on that list and on `b` only through
the displayed harmless inequality.

## 5. Status for the clock independence argument

The three retained functions and their orders are exactly

    R^2/G_sigma^3 at 3nu,
    B_0(R/G_sigma) at b+nu,
    B_0(R^-1) at 3b,

with the first two multipliers nonzero and independent of `j`, and the third
unrestricted. No other input or bracket chain attains `mu`. This is the exact
residue table required by the three-function independence argument in
`h7-complex-no-arc.md`.

The review suggested changing the parent's regular-function logarithmic
derivative from `4u_0/3` to `7u_0/3`. That suggestion is rejected. The
parent's `(Crit)` gives `d log(R^2)/dv=2/u_0` at `v=0`, not `1/u_0`, so

    2/u_0-1/(3u_0)+3u_0=4u_0/3,

using `u_0^2=-1`. The parent's value is correct; no change to
`h7-complex-no-arc.md` is needed.

Accordingly, C-RES1, C-RES2 and C-RES3 now have non-strict hand proofs, with no
example substituted for an all-prime or all-arc assertion. The remaining joins
are explicit and keep `strict_closed=false`:

1. Note 122's clock coordinates, `q^2=r^2` reduction, frequency splitting,
   primitives, finite Lie recurrence, and identification of `J`.
2. Note 124's preliminary dilation and outer `B`-flow, their inverses,
   transformed tides, factorial bounds, and integrality below exceptional
   frequencies.
3. Note 126's high-order recurrence and last-bracket formula, including its
   cumulative `p`-adic valuation count.
4. Notes 127/177/181's small-excess input classification, frequency
   projections, bracket weights, shifted `l=p-3` tide, and C-RES1 dilation
   cancellation.
5. The degree/index and parity bounds, extreme-frequency `h` factors,
   circular rotation modulo `t^nu`, reduced Legendre degrees before brackets,
   and absence of the required lower `Z_2` generators.
6. The complete basic/cancelled bracket and inverse-step enumeration through
   the cutoff, including preservation of the `B` and `D` evaluation factors.
7. Arc substitution after polynomial differentiation, equal positive signed
   `h` orders, evaluation at `B=D=0`, common scalar and signed-time extraction,
   prime-field Fermat steps, and the common prime bound for a fixed finite
   list of `j`.
8. The downstream three-function independence and pole comparison. These are
   hand mathematics, not consequences of the residue identities.

None of these joins or the new calculations has a chemlean certificate covering
its actual universal claim.
