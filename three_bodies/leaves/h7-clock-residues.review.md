# Independent review: H7 clock cubic and linear residues

`strict_closed=false`

**Verdict: sound-with-fixes as hand mathematics; not strict and not yet an
exhaustive written proof of C-RES2/C-RES3.** The general-mass cubic sum, its
angular average, and its top coefficient are correct. The Legendre quotient and
linear row are also correct after one omitted integrality argument is restored.
The denominator budget has the right order bounds, but its `U_4` input list
omits a case. All normal-form inputs and the passage to the pole comparison
remain hand joins. No finite modular test changes that status.

## Scope and sources read

I read `h7-clock-residues.md`, `h7-complex-no-arc.md`, and notes 181 and 186 in
full. I also read the cited normal-form sources 122, 124, 126, 127, 129 and 177,
and the cited files `tests/test_b_axis_cubic.py`,
`tests/test_b_axis_weights.py`, `tests/test_b_even_sums.py`,
`three_bodies/b_axis_weights.py`, and
`three_bodies/b_even_sums.chem.py`. No outside source was used. Agreement with
notes 181 or 177 is not treated as independent proof; the formulas below were
re-expanded directly.

## 1. C-RES1: cubic residue

**Component verdict: the displayed general-mass algebra and residue are
correct, conditional on the disclosed input classification. Hand-pass, not
strict.**

### Two tides and low-degree terms

The two product identities in `(Mass)` are correct. In particular, extending
the first sum gives its constant term `(alpha+beta)^2-2 alpha beta`, which is
killed by `sum E_l=0`, and its two cross terms give `2 alpha beta F`. The four
omitted endpoint terms contribute exactly `2m^2`; the two adjacent terms vanish
because `M_1=0`.

For the second sum, the change `j=l+1` gives the product
`M_(-2)-m^2(rho^j+rho^-j)`. Its omitted `j=0,p-1` pair contributes
`+2M_(-1)^2`, its omitted `j=1,p-2` pair contributes
`-2mM_(-2)E_1`, and the `j=2,p-3` pair vanishes. Thus the general-`x` formula
for `O`, including its endpoints, is right. This also agrees with note 177's
appendix at `x=0`, where `E_1=1/2`.

The combined coefficient of `F` is

    c^2 alpha beta/n-c^2m^2/f = c^2m-cmK = -cm^2,

using `n=alpha beta/m`, `f=mc/K`, and `K=m+c`. The low-degree polynomial
`L_p` and its degree bound are therefore correct. Neither an even-multipole
premise nor a specialization to equal masses is needed.

### Angular average and cubic coefficient

The generating-function identity gives directly

    F(x)=-<v((1-rho)^2+2rho v(1-x^2))^d>,

with no missing sign or factor. The `x^(2d)` coefficient contains
`<v^(d+1)>=0 mod p`. In degree `x^(2d-2)`, the term with one constant rather
than one `-x^2` factor again contains `v^(d+1)`. The only survivor is the
displayed choice of one `(1-rho)^2` factor and `d-1` factors `-2rho v x^2`.
Hence `(Cubic)` is exactly

    C_p=cm^2d(1-rho)^2(-2rho)^(d-1)binom(2d,d)/2^d.

Every factor is a unit at a good sufficiently large prime; in particular
`binom(p-1,(p-1)/2)` is nonzero modulo `p`. Restoration gives
`h^3G_sigma^(p-3)R^(-2p+2)`, equivalently
`h^3G_sigma^pR^(-2p)(R^2/G_sigma^3)`. Outer differentiation kills the extracted
`p`th-power factor modulo `p`, leaving the stated `j`-independent cubic row.
The static `l=p` row also has the right mechanism: `M_p` supplies the extra
factor `p` needed with `j+1` brackets, and `P_p(X)=X^p mod p` leaves the
unrestricted `B_0(R^-1)` row without needing a residue for `M_p/p`.

A small precision repair is advisable: define `E_l` by the angular average for
all `l`, and use the displayed derivative formula only where its denominator
is `p`-integral. At `l=p-1`, the expression `l(l+1)` is divisible by `p`; the
average and generating function, not a direct reduction of that fraction, give
`E_(p-1)=-1`.

### Still assumed from the normal form

This calculation does not independently derive the exhaustive small-excess
list, the two bracket weights, the twice-shifted-tide formula, or the dilation
cancellation. Those are joins to notes 127/177/181, not consequences of the
finite tests or of the angular identity.

## 2. C-RES2: linear residue

**Component verdict: correct row and nonzero multiplier, but the written
integrality proof has a constant-term gap. Sound-with-fixes, not strict.**

The quotient calculation is exact. From

    binom(2p-2,p-1)/p
      = (prod_(k=1)^(p-2)(1+p/k))/(p-1)

one obtains `-1 mod p`, and Fermat gives `2^(p-1)=1 mod p`. Thus
`Lambda_p/p=-1 mod p` and `v_p(Lambda_p)=1`. Together with
`M_(p-1)=m mod p`, the signs in `U_0` give the displayed positive `cm` top
scalar. Restoration yields
`hG_sigma^pR^(-2p)(R/G_sigma)`, and the extra outer derivative gives the
nonzero, `j`-independent multiplier of `B_0(R/G_sigma)`. Lower positive-degree
Legendre coefficients are divisible by `p`, contain at least `h^3` after
homogenization, and occur no earlier than `b+3nu`, which exceeds both
`3nu` and `b+nu`.

The omitted case is the **constant Legendre term**. Since
`P_(p-1)(X)=1 mod p`, its coefficient is `1`, not divisible by `p`. Therefore
the blanket sentence in section 3 that every non-top term “is integral after
division by `p`” is false if applied before differentiation. Its `h^p` factor
does not repair `p`-integrality. The required argument, present in note 181 but
not carried into this leaf, is that with the `j+1` basic outer brackets the
first uncancelled derivative acts on `R^(-p)` for this angular constant term
and supplies the missing factor `p`; subsequent derivatives preserve
integrality. Positive-degree lower terms instead use their divisible Legendre
coefficients. With that case split restored, the claimed linear residue and
order exclusion stand.

## 3. C-RES3: valuations and exhaustive order budget

**Component verdict: the principal bounds are consistent with notes 177/181,
but the claimed exhaustive input enumeration is incomplete as written.
Hand-blocked pending the case repair and the normal-form joins below.**

### Input valuations

The index formulas `(Index)` are those of note 177, and the `h`-order uses are
algebraic: an extreme-frequency scalar contribution supplies `h_sigma`, while
on the truncated circle the bilinear orthogonality relations suffice for the
rotation bound. The stated bounds for `U_1`, `U_3`, and `U_5`, including the
unreduced `h^2` alternative for `U_1`, match the cited arguments.

There is a concrete omission for `U_4`. At `D_0=p+1`, the excess-two equation
allows

    d_0=1,  h_0=I=O=0,

namely a single once-shifted tide with `l=p`. This is the dilation of the
`p` tide, and it is killed by `M_p=0 mod p`. Note 181 explicitly lists it;
section 4.1 of the reviewed leaf jumps directly to an inner bracket of static
leaves. The remaining inner-bracket and pure-`Z_2` exclusions are as stated.
Adding the omitted dilation repairs the conclusion, but the current text is
not exhaustive.

### Bracket and inverse-step costs

The relative cost table agrees with note 181: inner `Z_2/Z_4` cancel a
division and cost `+2/+4`; outer `Z_4` costs `+2`; inner/outer `Z_6` cost
`+3/+4`; inverse dilation costs `+2` and carries `B`; inverse outer shift costs
`+3` and carries `D`. There are no `Z_3/Z_5` terms. At the constant point
`z^2=2K` gives `B=0`, and positive equal orders of `h_+,h_-` give `D=0`.
Since `B_0(B)=0` and the basic outer derivative holds inner entries fixed,
these factors persist through the remaining basic derivatives.

The `U_0` count correctly requires `j+1` retained divisions because the first
uncancelled derivative of the `p`th powers gains another factor `p`. The
`U_1` alternatives, the `U_2` cubic/static rows, and the exclusions for
`U_3,U_4,U_5` have the right orders. The displayed inequalities are valid for
positive integers `b,nu`, with `nu<=2b` available from the parent presentation,
and a fixed finite list of `j` permits a prime bound making all factorial and
nonexceptional frequency denominators units.

For a genuinely exhaustive rewrite, two implicit budget truncations should be
stated rather than left to the table: spare cost at least four above a basic
`U_2` chain already contributes at least `4b>3b>=mu`, and any chain with more
than `j+1` retained divisions is later for the same reason. These are valid
exclusions, but the table itself is a low-budget summary, not an enumeration
of every chain.

## 4. Exact modular and chemlean checks: evidence only

The cited computations do not prove any all-prime or general-arc claim.

* `test_b_axis_cubic.py` checks the top coefficient of the two finite sums for
  six primes and two mass triples. It does not check the static/dilation input
  classification, general-`x` endpoint derivation as a theorem, restoration,
  outer derivatives, or bracket budgets.
* `test_b_axis_weights.py` and `b_axis_weights.py` check selected primes and
  masses at the radial value `x=0`. They do not prove the general-`x` sum or
  its connection to the full clock normal form.
* `test_b_even_sums.py` checks selected finite-prime equal-mass identities.
  `b_even_sums.chem.py` certifies only scalar algebraic identities and parabolic
  chart algebra; it does not certify the Legendre generating-function argument,
  the prime reductions, the normal form, or the residue table.
* There is no cited exact test of the complete linear primitive-and-derivative
  calculation or of C-RES3.

These are useful exact finite evidence and algebra checks, not proof for all
sufficiently large primes. No finite-prime calculation is needed for the
hand verifications above, and none can close the universal quantifier.

## 5. Remaining normal-form and evaluation joins

Even after the two case repairs, all of the following remain unproved by a
program and must stay explicit:

1. **Clock construction:** note 122's polynomial coordinates, `q^2=r^2`
   reduction, fast-frequency splitting, primitives, finite Lie recurrence, and
   identification of the resulting invariant `J`.
2. **Preliminary transformation:** note 124's exact dilation and outer
   `B`-flow, their inverses, the transformed tide formulas, factorial bounds,
   and integrality below the exceptional frequencies.
3. **High-order recurrence:** note 126's linear recurrence and last-bracket
   formula, including cumulative `p`-adic valuation rather than an assumption
   that each high correction has only one denominator `p`.
4. **Input classification:** notes 127/177/181's small-excess enumeration,
   frequency projections and averaging of the two denominators, scalar bracket
   weights, the shifted `l=p-3` tide, and the dilation cancellation for C-RES1.
5. **Vector-index exclusions:** the degree/index bounds, parity rules, extreme
   frequency `h`-factors, circular rotation argument modulo `t^nu`, reduced
   Legendre degree bounds before brackets, and absence of the required lower
   `Z_2` generators for `U_3,U_4,U_5`.
6. **Complete chain enumeration:** every retained-division count, all basic
   and cancelled brackets, all inverse preliminary steps through the cutoff,
   preservation of `B`/`D` factors, and the omitted shifted `l=p` case in `U_4`.
7. **Arc evaluation:** substitution after polynomial differentiation, equal
   positive orders of the signed `h` factors, evaluation at `B=D=0`, the common
   scalar extraction and signed-time bookkeeping, prime-field Fermat steps, and
   the single prime bound for a fixed finite list of `j`.
8. **Downstream use:** the three-function independence and pole comparison in
   `h7-complex-no-arc.md` remain hand mathematics, not consequences of these
   residue identities.

There is also a separate downstream numerical discrepancy. From the parent's
own `(Crit)`, the logarithmic derivative for the regular clock function starts
with `1/u_0`, not `2/u_0`, so the value is note 181's `7u_0/3`, not the parent's
`4u_0/3`. Both are nonzero, and this does not affect any residue verdict or the
independence conclusion. It does mean the parent pole calculation should not be
described as an independently checked exact constant.

## Status

C-RES1 is a correct conditional hand calculation. C-RES2 needs the constant
Legendre term's first-derivative integrality argument. C-RES3 needs the omitted
shifted `l=p` tide restored and still depends on the full normal-form audit.
No component has a chemlean certificate covering its actual universal claim.
Consequently **C-RES1/C-RES2/C-RES3 are not strict, CNA-C remains conditional,
and `strict_closed=false`**.
