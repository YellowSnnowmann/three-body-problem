# Independent review: H7 physical prime residues

**Overall verdict: sound as a conditional hand derivation; `strict_closed = false`.**
I find no mathematical defect in the claimed P-RES2 computation. Its stripped multiplier is
exactly `1/2 mod p`, and the top-weight enumeration is exhaustive. The P-RES1 budget, row
classification, displayed functions, and `C_sigma,D` formulas also follow from the stated
normal-form and chart readings. They are not an unconditional derivation from the Hamiltonian.
The optional raw-`A_a` vanishing is correct only after its additional second-order Lie and
complex-chart joins; it is not a consequence of NF alone.

No hand proof here is strict. This review closes neither P-RES1, P-RES2, CNA-P, B1, nor H7 in
the strict sense.

## Sources checked

I read `h7-physical-residues.md` against `h7-complex-no-arc.md`, notes 74, 124, 126, 127, 129
and 130, and the cited derivations in `r2-g6b-cplus-minus-nonzero-A-a-B1.md`,
`r3-k5-tie-a-a-b1-leading-scalars.md`, and
`r3-k9-uc-ub-lucas-drop-J3-proof.md`. I also checked the independent tide normalization in
`h4-k9-uc-recursion-foundations.md` and the normal-form bookkeeping discussion in
`h4-k5-tie-division-count-rederivation.md`. Agreement with notes 129 and 130 is not by itself
independent proof of their normal-form premise. No finite-prime calculation is used as evidence
for an all-prime conclusion here.

## Component verdicts

| Component | Verdict | Reason and remaining dependency |
| --- | --- | --- |
| Legendre Drop/Lucas and mass identities | **sound** | The generating-function proofs are polynomial identities over the prime field. The mass reductions use only Fermat and fixed nonzero mass denominators. |
| Exact order budget | **sound** | Subtracting three times `J_0+b>=j+loss` gives exactly the displayed (Budget). All its terms are nonnegative. |
| Unperturbed row classification | **sound, conditional on NF/order readings** | The three rows in (Rows01), the three eliminated remaining-tide configurations, and the denominator count agree with the order and frequency rules. |
| Fractional row classification | **sound, conditional on NF/order readings** | For `a>=1`, the budget really leaves only the one- and two-tide rows in the table. The `r=2,b=1` row has the required mean quadrupole elimination, and the static two-tide outer bracket is zero. |
| (P0), (P1), (CD), (Dunit), (Pole5) | **sound, conditional on NF** | The radial powers, circular means, mass factors, derivative counts, and fifth-pole coefficient are correct. The unknown three-tide part is allowed to remain unevaluated. |
| General fractional functions and scalar form (P2) | **sound, conditional on NF** | Saturated rotation weight forces `E_sigma^a` and `(G_sigma/R)^(p-a)`. Both radial extraction calculations are correct. |
| **P-RES2 and the exact `B_1` multiplier** | **sound, conditional on NF/(P2)** | There is one exceptional `p` to cancel, the top Legendre coefficient has valuation exactly one, the degree-one frequency-`2 sigma` contribution is unique up to its `p-1` positions, and the result is `1/2 mod p`. |
| Optional raw-`A_a` vanishing | **sound, conditional on the additional Lie/chart joins** | The displayed bracket and Lagrange formulas imply an extra factor `p` for every split. The reduction of the full initial two-tide component to those brackets is separately assumed, not proved from NF. |

## 1. P-RES2: exhaustivity and exceptional-p cancellation

For `L=p-1`, write the homogeneous Legendre terms using `k` radial factors. There are
`p-1-2k` angular position factors. At first eccentricity order, those angular factors have
frequency at most `p-2k`; the `k` radial factors can raise the total by at most `k`. Thus the
total is at most `p-k<p` when `k>=1`. This confirms the leaf's conclusion and also makes the
roles of its separate angular and radial bounds explicit. Only `k=0`, the top Legendre term,
can contribute at frequency `sigma p`.

At `k=0`, a degree-one variation has available frequencies `0,+-1,+-2`. To obtain `sigma p`
from `p-1` factors, exactly `p-2` must be circular factors of frequency `sigma` and exactly one
must be the frequency-`2 sigma` eccentricity variation. There are `p-1` positions for that
factor. No choice involving frequency zero or a negative frequency reaches the top frequency,
and degree one forbids two varied factors. The eccentric-anomaly expansion in the leaf gives

    q_(2 sigma)=g_sigma E_sigma/2,

so the complete inner coefficient is indeed `(p-1)/2 * G_sigma^(p-1)E_sigma`. There is no
second top-weight chart contribution. Variations of semimajor axis or longitude leave the
circular frequency unchanged, and the first inclination variation has no component along the
planar `g_sigma`.

The one-tide row has `loss=1` and `J_0=j+1`. Its initial component supplies the factor `p`
that cancels the otherwise additional exceptional division; after stripping that factor, the
remaining primitive and inverse-step factors are units. This is consistent with both the order
budget and note 130 section 2.

The arithmetic is exact:

    b_(p-1)=binom(2p-2,p-1)/2^(p-1),
    b_(p-1)/p
      = product_(k=1)^(p-2)(p+k)/(p-1)! * 2^(-(p-1))
      = -1 mod p.

The displayed cofactor is a `p`-adic unit, so `v_p(b_(p-1))=1`, not merely at least one.
Together with `M_(p-1)=1 mod p` and `(p-1)/2=-1/2 mod p`, this gives

    mu_p = 1*(-1)*(-1/2) = 1/2 mod p.

For finite-order `E_sigma`, the parent reduction preserves its nonzero leading coefficient;
`e.g_sigma` and all fixed chart and normalization factors are also preserved units. Therefore
the full leading `B_1` scalar is nonzero for every sufficiently large selected prime. If
`E_sigma` is identically zero, that is the parent's separate infinite-order case, not a failure
of the multiplier computation.

## 2. Order budget and fractional rows

The subtraction yielding (Budget) is correct, including the placement of `3 loss`, `d_1`, and
`lambda a`. For `a=0`, parity and the two loss rules leave exactly

    (r,L,J_0)=(1,p,j+1), (1,p+2,j), (3,p,j).

The two-tide `L=p,k=0` loss is justified: one multipole degree exceeds `(p-1)/2`, Drop lowers
its angular degree, and the total angular degree is then below `p`. The remaining-tide cases
are the three configurations of note 129, and the mean-quadrupole ideal argument eliminates
them on the circular evaluation.

For `a>=1`, `r>=3` is impossible. A one-tide row pays `loss=1`, forcing `b=0`, `k=a`, and
`L=p-a`. For two tides, `b` can only be zero or one. The `b=1` case again forces the outside
mean quadrupole and vanishes; the `b=0` case has `k=a,L=p-a`. Their respective differences
from `2p+3j` are `5+a lambda` and `4+a lambda`. No missing fractional row was found.

The radial extraction is also correct. For one tide,

    R^(-(p-a)-1) (G_sigma/R)^(p-a) / (G_sigma^p R^(-2p))
      = R^(2a-1)/G_sigma^a,

and replacing the static exponent `1` by `2` for two tides gives
`R^(2a-2)/G_sigma^a`. The extra outer derivative in the one-tide row gives precisely `B_a`
rather than `A_a`.

## 3. Unperturbed residues and the fifth-order pole

The degree-`p` tide leaves `R^-1` after extracting `G_sigma^p R^(-2p)`, and its mass factor
becomes `M_p/p`. This yields (P0), including the `j+1` primitive signs.

For the degree-`p+2` tide, Frobenius makes the frequency-`sigma p` part of `X^pP_2(X)` use only
the circular mean of `P_2`; cross terms cannot correct the frequency by `+-2`. The mean is

    1/4-3Y_3^2/(4R^2).

Consequently the single-tide contribution is exactly

    -cM_(p+2)/4 * R^-3 + 3cM_(p+2)/4 * Y_3^2 R^-5.

The three-tide row has saturated angular degree and weight `p` and no outer derivative before
the common `B_0^j`; hence it can add only a `p`-integral, `j`-independent multiple of `R^-3`.
Thus (CD) is exhaustive even though `C_(3,sigma)` is not computed. P-RES1 does not require that
unknown coefficient to be computed.

The mass reduction and unequal-mass hypothesis make `D` a fixed nonzero number at all large
selected primes. At `R=v(1+v/(2u_0))`, the coefficient of `v^-5` in the signed summand is
exactly `D(e.g_sigma)Y_3(u_0)^2`, before the fixed chart-time factor. A term of the form
`C_sigma/R^3` cannot affect that coefficient. (Dunit) and (Pole5) are sound.

## 4. Exact remaining NF premise

The remaining NF obligation is not another evaluation of `mu_p`, `C_sigma`, or `D`. It is the
normal-form/integrality theorem from which those evaluations start. For each fixed `j` and all
sufficiently large primes, one must still derive from the actual finite Lie normalization:

1. the preliminary and inverse transformations and the finite eccentric-anomaly chart are
   `p`-integral through `N_j=2p+6+3j`, with all factorial and chart denominators controlled;
2. below the cutoff only primitive divisions at frequencies `+-p` can introduce new powers of
   `p`, with the stated frequency and small-coordinate bounds;
3. the high generator and pre-inverse observable satisfy

       chi=delta^(-1)[(1-M)H_1+{Z_0,chi}],
       fJ=Z_0+MH_1-{Z_0,chi};

4. the inverse low steps preserve integrality, an inner bracket with the quadratic mean cancels
   a frequency division, an `fB` bracket costs three orders and acts by `-B_0`, and the other
   bracket/order rules used in (Budget) hold;
5. consequently the surviving terms have no denominator worse than `p^j`, with exactly the
   derivative and primitive chains used in (P0)-(P2).

Parts of P-RES1 **are proved non-strictly rather than merely assumed**: the budget algebra, the
finite row classification from the stated rules, the radial and angular extraction, the `C/D`
computation, the fifth-pole coefficient, and the general scalar forms are all derived in the
leaf. What remains assumed is NF itself and the original normal-form recurrence behind it.
Thus the parent's P-RES1 should be described as **hand-derived modulo NF**, not as strictly
closed or as an unconditional all-prime theorem.

## 5. Conditional raw-`A_a` cancellation

The optional sharpening needs two inputs beyond NF as stated: every relevant initial two-tide
component must be a fixed-rational sum of single brackets
`{z^l1,delta^(-1)z^l2}`, and the top-weight planar reduction must justify the displayed complex
Poincare-chart bracket identity for every summand.

Given those joins, the computation is correct. For `W=y exp(xW)` and `N=p-a`, Lagrange
inversion gives

    [x^a y^(N+a)]W^N=N p^(a-1)/a!,
    [x^a y^p](K_0/N)y d/dy(W^N)=K_0 p^a/a!.

For `a<p`, the denominator `a!` and the split denominators are prime to `p`; hence every split
is divisible by `p`. Summing preserves that divisibility. The raw two-tide component therefore
has `loss=1`, and a contribution at the same cleared denominator level needs one additional
three-order outer bracket, moving the row from difference `4+a lambda` to at least
`7+a lambda`. This establishes the conditional raw-`A_a` statement, but neither its Lie/chart
joins nor NF is strict or proved in this file.

## Final status

`strict_closed=false`. No counterexample or missing top-weight `B_1` term was found. The exact
`1/2 mod p` multiplier is sound. The substantive remaining blocker for P-RES1/P-RES2 is NF;
the optional no-`A_a` sharpening additionally retains its separately named second-order Lie
and complex-chart joins.
