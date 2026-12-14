# Independent review: H7 clock normal form and integrality inputs

`strict_closed=false`

**Verdict: sound-with-fixes as hand mathematics.** I found no counterexample to
the stated input classifications or denominator exclusions. The clock equations,
preliminary transformation, tree formulas, recurrence, and the `U_1`--`U_5`
conclusions are consistent with direct expansion and with notes 122, 124, 126,
127, 177 and 181. One displayed differentiation identity is wrong, and several
exhaustiveness and cutoff steps need to be written more precisely. The scalar
bracket calculations and the passage to the residue table remain source joins.
Nothing here is a strict proof or a chemlean certificate.

## Scope

I read `h7-clock-normal-form-integrality.md`, `h7-clock-residues.md`, its
independent review, and notes 122, 124, 126, 127, 177 and 181. This review
checks the normal-form argument rather than treating agreement with those notes
as a certificate. The earlier repairs to the constant Legendre term and the
shifted `l=p` case are present in the current residue leaf.

## 1. Polynomial clock and homological equations

C-NF1 is correct. Direct substitution gives

    delta r=D,  delta D=A-r,  delta q=P,  delta P=C-q,

with `A,C,L` fixed, and the displayed eigenvectors have eigenvalues `sigma i`.
The bracket table lowers the fast linear-degree bound by at most one. The
recurrence for `T_l`, the two outer gradient orders, and the vanishing summed
`l=1` tide are also correct.

C-NF3 correctly replaces the iterative polynomial primitive by the unique
zero-mean frequency primitive. On a frequency-`r` component the primitive is
`F_r/(ir)`. Thus no squared frequency denominator is required. Increasing-order
normalization and the finite inverse Lie series have the stated form.

**Required correction.** In the proof of C-NF2, replace

    partial R/partial Y=e/R

by

    partial R/partial Y=Y/R=e.

The displayed operator `X_j` is the correct one; only its justification contains
the erroneous derivative.

The canonical bracket conventions, `r^2=q^2`, `e^2=1`, the normalized
Hamiltonian, and the identification of the final invariant with note 122's `J`
remain inputs from note 122. No universal polynomial clock identity is certified
here.

## 2. Preliminary transformation and inverse

C-P1 checks out, including the potentially confusing factor of `f`. The inner
map is `q,r -> kq,kr`, `u -> u/k`, and

    A -> A/k-f r k B/n.

Consequently the transformed `G_0+frB` is exactly `n(A/k-m)`. The outer flow
time is `D tau'(B)/f=-D/(1+2fB/n)`, whose leading displacement is `-DV`. No
extra factor `f` belongs in the shifted-tide formulas.

The inverse uses the opposite outer flow and inverse dilation. Nonidentity
dilation terms start at order two with a factor `B`; outer-shift terms start at
order three with a factor `D`. For a fixed finite list of `j`, sufficiently
large `p` makes all factorial and fixed-constant denominators integral. The
interpolation argument in C-P2 adequately explains why the preliminary step
does not change the normalized invariant, as a finite-order formal argument.

**Required precision.** C-P2's arithmetic cutoff is below `3p`, whereas C-R1
also uses the algebraic truncation below `4p`. These must not be conflated. In
the actual application through `2p+5+3j`, choose `p` for the fixed finite list
of `j` so that this order is below `3p`; then the preliminary factorial bound
applies. The looser `4p` truncation only simplifies the high-order Lie
recurrence and is not, by itself, a preliminary-integrality bound.

## 3. Degree, excess, and small-excess inputs

The tree formulas

    D_0=sum(l)+N+d_0-I,
    order-2D_0=d_0+2h+2I+O

are correct for static tides, pure point leaves `A B^r`, preliminary shifts, and
both bracket types. Frequency operations preserve the degree bound. A pure point
leaf contributes an invariant `A`, so each such leaf lowers the maximum possible
nonzero frequency by one.

C-D2a is exhaustive. At order `2p`, frequency `p` forces excess zero and the
static `l=p-1` tide. At order `2p+1`, it forces one shift or one outer bracket;
two static tides have zero outer bracket, and a pure point leaf loses a unit of
frequency.

C-D3 is also exhaustive. At `D_0=p`, the five nonnegative solutions of

    d_0+2h+2I+O=2

are exactly those displayed. They give the twice shifted tide, the first
dilation correction, one inner bracket, two outer brackets, or one shift and one
outer bracket. The two-outer-bracket case vanishes for static tides and loses
frequency if a pure point leaf occurs. The coefficient of `k^p` is `-pfB/n`, and
`M_p=M_1=0 mod p`. The shifted `l=p` case needed later in `U_4` is correctly
restored in C-I2.

This establishes the **shapes** of the inputs. It does not independently derive
the scalar weights of the general-mass inner and outer sums, the averaging of
their two primitive denominators, the explicit twice-shifted `l=p-3` formula, or
the restoration of `h` and the outer powers. Those calculations are still joined
to notes 127/177/181 and to the conditional calculation in
`h7-clock-residues.md`.

## 4. High recurrence and cumulative denominators

The recurrence

    chi=delta^-1(1-M)(H+{Z,chi})

has the correct sign for `L_chi H={H,chi}`. Two high generators interact only
beyond the `4p` algebraic cutoff. Before the lower inverse steps, the normalized
positive part is therefore `Z+MH-{Z,chi}`. Expansion of the recurrence counts
the initial primitive division, one further division for each recursive bracket,
and no new division after the last inverse bracket. This is a cumulative
valuation count, not an assertion that each individual correction has a simple
pole. At the actual cutoff all nonzero exceptional frequencies other than `+-p`
are units.

The relative costs in C-R2 agree with note 181. In particular, an inner
`Z_2/Z_4` bracket applies `delta` and cancels an existing primitive denominator;
retaining the same number of uncancelled divisions then requires an additional
basic bracket. The outer `Z_4` factor `B` persists because `B_0(B)=0`. The
inverse-shift factor `D` is evaluated only after all outer differentiation.
There is no extra-cost-one operation.

**Required precision for the exhaustiveness claim.** State that spare costs add
across a chain, and include combinations as well as the one-operation table. In
particular, two cost-two operations and a cancelled bracket followed by a
nonbasic bracket must be included when the budget permits them. The companion
residue leaf already supplies the two necessary global truncations: spare cost
at least four above a basic `U_2` chain starts at least `4b` above `bN_j`, and
more than `j+1` retained divisions starts at least `4b` above it. Both exceed
`mu`. C-R2 alone is a cost alphabet, not a literal enumeration of all chains;
the claim in section 6 is valid only together with that companion budget.

The special `U_0` count is also necessary: an uncancelled outer derivative of a
`p`th power supplies an additional factor `p`, while a preceding cancelled inner
bracket leaves `B` or `B^2`. The static `l=p` row separately has the divisible
moment `M_p`. These gains must not be double-counted with the `delta`
cancellation.

## 5. Vector indices and `U_1`--`U_5`

The index formula

    sum(l)=D_0-1-O-d_0

is correct. Inner brackets contract or permute indices, and a preliminary shift
adds only the scalar `D`. Modulo `t^nu`, the circular relations are algebraic:
`r=A`, `D=0`, `u^2=1`, `C=0`, `P^2=q^2`, and `q.P=0`. Thus the rotation-weight
argument works in the truncated bilinear ring without a real circular limit.

The four input conclusions are correct:

* `U_1` comes only from the once shifted `l=p-2` tide. It has at least `h^2`
  before reduction and `h^(p-1)` after `P_(p-2)(X)=X mod p`.
* `U_3` has no excess-one survivor. The shift of the `l=p-1` tide vanishes
  because `P_(p-1)=1 mod p`; two static tides have zero outer bracket; and the
  required order-`2p` lower generator is absent. At `D_0=p`, at least two scalar
  extreme-frequency entries supply `h_sigma`.
* `U_4` includes both excess-two possibilities at `D_0=p+1`: the shifted/dilated
  `l=p` tide, killed by `M_p`, and an inner bracket with `l+k=p`. In the latter,
  one index lies strictly between `(p-1)/2` and `p`, and
  `P_l=P_(p-1-l) mod p` strictly lowers the index bound before bracketing. The
  static `l=p+1` tide has the wrong parity for odd frequency `p`.
* `U_5` has too few indices unless `D_0=p+2`; there the shift of the `l=p` tide
  is killed by `M_p`, the static outer bracket is zero, and the required lower
  `Z_2` target is absent.

**Required correction to the written `U_3` proof.** At `D_0=p`, `(Index)` by
itself gives only `sum(l)<=p-1`. Add that the excess is three, so `O+d_0` is
odd and hence positive. Then `sum(l)<=p-2`, which is the bound used in the next
sentence.

The Legendre reflection identities follow from the reciprocal generating
function through degree `p-1`; they are all-prime polynomial congruences, not
finite-prime evidence.

## 6. Remaining joins and strict status

Even after the corrections above, the following remain hand joins:

1. Note 122's canonical clock algebra, physical polynomial quotient, fast
   splitting, low-order Lie construction, and identification of `J`.
2. The preliminary map's transformed scalar tide formulas, inverse factorial
   estimates, and their exact composition with the lower normalizing steps.
3. The scalar bracket weights, denominator averaging, shifted-tide expressions,
   and restoration used in C-RES1; C-D3 supplies only their admissible shapes.
4. The recurrence's cumulative valuation count and the full additive chain
   budget, including the companion residue leaf's two global truncations.
5. Homogenization by `g_sigma^2=h_sigma^2`, differentiation before arc
   substitution, equal positive signed orders of `h_sigma`, and evaluation at
   `B=D=0` after all differentiations.
6. The common prime bound for fixed masses, fixed constants, and a fixed finite
   list of `j`, and the absence of any reduction of a nonintegral fraction
   before the prescribed primitive-and-derivative calculation.
7. The downstream cubic/linear/static residues, three-function independence,
   and pole comparison. These are not consequences of the normal-form leaf.

None of these universal claims has a chemlean certificate. Accordingly the
normal-form leaf is a credible conditional hand proof after the stated repairs,
but **C-RES1/C-RES2/C-RES3 and CNA-C remain non-strict and
`strict_closed=false`**.
