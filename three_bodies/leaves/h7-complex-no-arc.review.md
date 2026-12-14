# Independent review: H7 complex algebraic no-arc premise

**Verdict: sound-with-fixes for both conditional reductions;
`strict_closed = false`.** Assuming exactly the residue and denominator inputs
named in the leaf, I find no counterexample to either

    P-RES1 and P-RES2  =>  CNA-P,
    C-RES1, C-RES2 and C-RES3  =>  CNA-C.

Two displayed logarithmic-derivative constants are wrong, but their corrected
values are nonzero and the independence conclusions still hold. The last
physical lifting paragraph also needs to retain explicitly the extra low-pole
scalar unknowns acknowledged just before it. Neither repair needs a new residue
input. This review does not prove P-RES or C-RES and closes neither CNA, B1,
B2, NS, nor H7.

## Scope and sources

I read `h7-complex-no-arc.md`, `h7-local-unit-existence.md`, and notes 124, 126,
129, 130, 181 and 186 in full. I checked the chart against note 128 and the
coordinate definitions against the relevant parts of notes 74 and 122. These
notes are hand proposals. In particular, agreement with their displayed residue
formulas is not independent verification of those formulas. No finite-prime
calculation is used here as evidence for an all-prime statement.

## 1. Presentation and prime-reduction audit

The presentations contain the side conditions used by the geometric arguments.

* The physical root equation `rho^d=s`, with `s=t^a` and regular `rho`, really
  does imply `d|a`; it does not select a bounded or integer-order subfamily.
  The reference-chart perturbations and the alternative moving-binary chart are
  both identified. The latter expressly includes its square roots, rotation,
  frame nondegeneracy, and every chart denominator, including `r`, transverse
  speed, Jacobian and `1+n_3`. A real inequality such as positive transverse
  speed is not substituted for these polynomial coordinates.
* The single physical directional unit makes `T`, `P12`, `Qtilt` and
  `w(3K-w^2)` nonzero on the whole arc and after reduction. These give,
  respectively, a nondegenerate outer plane, both nonzero `e.g_sigma`, the tilt
  condition at the later critical point, and separation of the signed critical
  value sets. The wider-velocity argument does not need the extra factors
  `3w^2-K` or `2K-3w^2`: those belonged to the shorter two-derivative argument,
  not to the independence argument used here.
* The clock presentation includes the normalized clock identities, regularized
  tide coordinates, the same directional unit, the fixed fractional root, and
  the binary-frame reciprocals. It also includes `H_c/x_c`, `x_c^2/H_c`,
  `(r-A_c)/H_c` and `D_c/H_c` in cross-multiplied form. It correctly does not
  adjoin `1/H_c` itself.
* All squares and inner products are bilinear. I found no use of positivity,
  reality, bounded coordinates, subpower growth, or a real height bound in the
  no-arc implications. Those issues belong to the construction of an arc, not
  to its exclusion.

The prime-field reduction is also the right one for this argument. Whole series,
not just their constant terms, are reduced. Finitely many unit constants,
nonzero leading coefficients, and selected determinants can all be preserved at
once. Adjoining `i` and choosing infinitely many prime-field reductions with
`p=1 mod 4` makes both `c^p=c` and `c^(p-1)=1` valid for nonzero constant `c`.
A general residue-field extension would not justify those two steps. Preserving
the first nonzero coefficient handles an unknown positive order; an identically
zero series is the separate infinite-order case.

## 2. Clock reciprocal and order algebra

Section 2.2 is correct. With `x_c=t^a` and `rho_c^d=x_c`, regularity gives
`rho_c=t^b` up to a unit and `a=db`. Regularity of `X_c` and `Y_c` gives

    b <= ord_(rho_c) H_c <= 2b.

In particular `H_c` is not identically zero and its order `nu` is finite and
positive. The equations for `U_c,V_c` imply

    (U_c-iV_c)(U_c+iV_c)=1.

Neither factor can vanish at zero. Since

    2h_sigma=H_c(U_c-sigma i V_c),

both signed factors have exactly order `nu`, equal to the order of `H_c`.
Thus `0<nu<=2b` and `b<=nu` hold over every number field and survive the prime
reduction. Preserving nonzero leading coefficients, rather than constant terms,
is the correct specialization step. This discharges the note-181 order premise
without a real estimate.

## 3. Chart, directional nonvanishing, and fifth pole

The common chart calculation is sound. The formula

    D(U_0)=2w(3K-w^2)/(3L^3)

is correct, and `D(U_0)!=0` makes the two signed critical-value sets unequal.
At a critical value present on only one branch, the other branch is meromorphic
in the time difference. Its square-root expansion therefore has only even
powers.

At the selected `u_0=+-i`, the displayed forms `(Crit)` have the right orders:
`R` has a simple zero in `v=u-u_0`, while the time difference has a double zero.
Consequently `B_0(R^-1)` has a nonzero cubic pole and `B_0(R/G_sigma)` a nonzero
simple pole when `G_sigma(u_0)!=0`.

The proof of that directional nonvanishing is valid. If `G_sigma(u_0)=0`, the
quadratic formula for `G_sigma` forces a double zero. The null vectors `Y(u_0)`
and `g_sigma` would then be proportional, forcing `Y_3(u_0)=0`. But

    sum_(j=1,2)(e_3.b_j)^2 = Qtilt/T != 0

in an orthonormal basis of the outer plane, so `Y_3(u_0)` cannot vanish. This
uses the analytic tilt unit, not merely nonvanishing at the launch point.

The physical fifth-order-pole contradiction then goes through. On the singular
branch, `D(e.g_sigma)Y_3^2/R^5` has a fifth-order pole with nonzero leading
coefficient: `D!=0` from unequal masses, `e.g_sigma!=0` from `P12`, and
`Y_3!=0` from the tilt. The `C_sigma/R^3` terms have order at most three, and
all retained perturbative terms are regular or have at most a simple pole;
previously eliminated arc scalars can only reintroduce functions with order at
most three. The other signed branch contributes only even powers. Hence no
term can cancel the odd fifth-order pole. This is a genuine contradiction to
the lifted constant identity, not a real-only positivity argument.

## 4. Required corrections to the independence calculations

### 4.1 Physical regular functions

Equation `(PA)` omits a factor two in the logarithmic derivative of
`R^(2a-2)`. The correct calculation is

    d log(A_a/(tau-tau_0)^(a-1))/dv |_(v=0)
      = 2(a-1)/u_0-(a-1)/(3u_0)+a u_0
      = (5-2a)u_0/3,

not `(a+2)u_0/3`. For every positive integer `a`, `5-2a!=0`, and `u_0!=0`.
Thus the first odd coefficient at square-root degree `2a-1` is still nonzero.
The successive cubic-pole, simple-pole and regular-coefficient elimination is
unchanged.

### 4.2 Clock regular function

Equation `(CC)` makes the same omitted-factor-two error for `R^2`. The correct
value is

    d log[(R^2/G_sigma^3)/(tau-tau_0)]/dv |_(v=0)
      = 2/u_0-1/(3u_0)+3u_0
      = 4u_0/3,

not `7u_0/3`. It is still nonzero. Therefore the cubic, linear and regular clock
functions remain linearly independent modulo constants after restoring the two
signs of time. The same wrong constants occur in notes 130 and 181; they are not
evidence for an additional hidden cancellation.

### 4.3 Physical final lifting system

The sentence saying that the final finite derivative system is only in `C_+,C_-`
is too compressed for the arc calculation. At difference six there can also be
constant multiples of `B_0(R^-1)`, `B_1`, and the admitted `A_a` functions,
coming from scalar series already killed modulo `t^(dl)`. The repair is to lift
the full fixed-width affine system, with those extra scalars included as
unknowns alongside `C_+,C_-`. Consistency at infinitely many primes still gives
a characteristic-zero solution by the same nested-affine-space argument. The
result is `(Pole)` plus the listed lower-pole terms, not literally `(Pole)` alone.
Section 4.3 already uses those terms in its next sentence, so this is a
clarification of the lift, not a new geometric or residue assumption.

## 5. Physical transport and exact P-RES blockers

Subject to `(PA)` being corrected, the fractional-order transport is sound.

* At a first difference below six, at most one `A_a` per sign can be new. Only
  `B_1` can be the first perturbative `B_a` for a sign, provided its multiplier
  is nonzero. The unperturbed cubic-pole function may occur at the same order.
  Independence on one branch and then the other kills every candidate leading
  scalar. Finitely many function subsets give finitely many determinants that
  can be preserved in the reduction.
* The resulting scalar congruences modulo `t^(dl)` remove the whole contribution
  of each eliminated row through the next order window. P-RES2 then forces each
  finite `delta_sigma` to be at least one. At difference six, the only new
  perturbative functions are those stated in the leaf. Their pole orders are too
  low to affect the fifth-pole conclusion.

The following remain **unproved**, and are sufficient for CNA-P when taken
together:

1. **P-RES1, all-prime normal-form table.** For every fixed `j`, prove the
   `p^j` integrality and vanishing below `N_j-1`; the order/frequency inequality
   and all cancellations of remaining tides; the complete unperturbed residues
   `(P0)` and `(P1)`, including the three-tide term `C_sigma` and the fifth-pole
   coefficient `D`; and the full fractional perturbative list `(P2)`. The last
   part must prove that no other perturbative row survives and that the scalar
   multipliers have the stated `(e.g_sigma)^p E_sigma^a` form and are independent
   of `j`.
2. **P-RES2, first perturbative multiplier.** For `a=1`, prove simultaneously
   with `(P2)` that the complete multiplier of the `B_1` row is nonzero modulo
   `p` for all sufficiently large selected primes. It is not enough to observe
   separately that `M_(p-1)`, the once-`p`-divisible Legendre coefficient, and
   `(p-1)/2` are units: one must also exclude every second top-weight
   contribution. Without this, an earlier `B_1` row can survive and the claimed
   lower-order elimination has a gap.

The fifth-pole geometry itself is not an open blocker once these inputs are
granted.

## 6. Clock transport and exact C-RES blockers

The order comparison is exhaustive. Since `nu>0` and `nu<=2b`,

    mu=min(3nu,b+nu)<=b+nu<=3b.

If `mu=3nu`, then `nu<=b/2`, so `mu<3b`; if `mu=b+nu`, equality with `3b` is
possible and the unrestricted third row must be retained. At least one of the
cubic and linear rows always attains `mu`, including when both do. The third row
can also occur only at `3b`. Comparing odd powers kills all coefficients in pole
order, and a nonzero cubic or linear multiplier then gives the contradiction.
No subcase based on the relative sizes of `3nu`, `b+nu`, and `3b` is omitted.

The following remain **unproved**, and are sufficient for CNA-C together with
the reciprocal/order presentation above:

1. **C-RES1, cubic residue.** Establish the complete two-tide bracket sum,
   including the static `l=p` cancellation through `M_p`, the dilation
   cancellation, and the Legendre average. Prove that `(Cubic)` is the full
   normalized top angular coefficient and that no omitted term of the same
   weight survives. Restoring `h_sigma^p R^(-p-1)` must yield exactly the cubic
   row with a nonzero multiplier independent of `j`.
2. **C-RES2, linear residue.** Starting with the displayed `U_0`, prove the full
   primitive-and-outer-derivative calculation. The once-`p`-divisible top
   Legendre coefficient and `M_(p-1)=m mod p` supply the nonzero scalar, but the
   required input is the complete residue, including the proof that all other
   angular terms carry at least `h_sigma^3` and have the stated integrality after
   division by `p`.
3. **C-RES3, denominator and order audit.** For each fixed finite list of `j`
   and all sufficiently large `p`, prove integrality and vanishing below the
   attacked coefficient; the two alternatives for `U_1`; the basic-bracket order
   bounds for `U_3,U_4` and their energy-factor exclusions; the circular
   vanishing of `U_5`; and the exclusions for extra brackets and inverse
   preliminary steps in `U_0,U_1,U_2`. This includes every way of retaining `j`
   uncancelled factors of `p`. The table cannot be used without this audit.

The corrected three-function independence and the order algebra are not further
open inputs.

## 7. Coverage and status

The leaf covers the two H7 series uses that matter here: the physical fractional
near-circular expansion, in either the reference or moving-binary chart, and the
polynomial clock transition expansion. The older integer `s^5` physical band is
not silently needed for the note-186 argument. No real-only, bounded-coordinate,
or bounded-subfamily replacement has been made.

The two wrong constants and the abbreviated final lifting system should be
repaired in the leaf, but they do not invalidate either conditional implication.
The actual mathematical blockers remain exactly P-RES1/P-RES2 and
C-RES1/C-RES2/C-RES3 as delimited above. All arguments are hand mathematics;
there is no chemlean certificate for the series, residue inputs, chart,
independence, or no-arc conclusion. Therefore **`strict_closed = false`**.
