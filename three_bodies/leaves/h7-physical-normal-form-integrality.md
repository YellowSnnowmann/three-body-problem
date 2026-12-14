# H7 physical normal-form integrality

Serves the NF join of `h7-physical-residues.md`, hence P-RES1 and P-RES2 of
`h7-complex-no-arc.md`. **Result: NF has a non-strict hand proof for every fixed
finite `j` and every sufficiently large selected prime.** No counterexample to
NF was found. In particular, the Kepler chart is regular: its Cartesian
Jacobian at the circle has determinant exactly `-a_0^2`, not merely an
uncomputed nonzero multiple of a power of `a_0`.

`strict_closed = false`. This is hand mathematics, not a chemlean certificate.
Independent review found it sound with one Jacobian-entry and block-permutation fix, now applied.
It proves NF only. The Legendre, mass,
rotation-weight and scalar residue calculations are still those of
`h7-physical-residues.md`.

## Joins made by reading (no program checks these)

1. The finite Lie normalization is the physical-time construction of notes 19,
   74, 129 and 130, not the regularized clock recurrence of note 122. In
   particular `fB` is outer-only in the physical series. The inner bracket with
   `Z_2=fAB` in note 126 is a clock-series operation and is not substituted
   here.
2. The cutoff is `C=7p/6`. Orders are compared as real multiples of their fixed
   common denominator. The cutoff need not itself lie on the order lattice.
3. The order/frequency classification, the `loss` assertions and the final
   scalar formulas are read from `h7-physical-residues.md` sections 2 to 5 and
   checked against notes 129 and 130. This file supplies their previously
   assumed denominator, inverse-step and chart premises. It does not recompute
   the Legendre coefficients.
4. The words **integral** and **unit** below refer to
   `R_p=Z_(p)[i]`, or to Laurent polynomials in `a_0` with coefficients in that
   ring. Fixed nonzero mass and normalization constants are inverted before
   choosing the primes. Selected primes can in particular be restricted to the
   infinitely many prime-field reductions used by the parent CNA.

## Sources actually read

* `h7-physical-residues.md`, especially joins 1 and 3 and sections 2, 4, 5 and
  7; and the physical P-RES statements in `h7-complex-no-arc.md` section 4.
* Notes 74, 124, 126, 127, 129 and 130 in full. Note 122 in full for the finite
  Lie recurrence and bracket order convention, and note 19 in full for finite
  averaging and inverse Lie steps.
* No outside paper was opened. No numerical example, finite-prime calculation,
  real inequality, bounded substitution or float run is used below.

## 1. Standing hypotheses and exact bounds

Fix rational `0<lambda<=1`, the fixed physical masses and `j>=1`. Put

    N=N_j=2p+6+3j,       C=7p/6,       Kmax=floor(N/(2+lambda)).

Choose `p` larger than a bound `P(j,lambda)` which also excludes the finitely
many primes in the fixed mass, normalization and chart constants. In
particular, make `p` large enough that

    Kmax<p,          N/6<p,          2C>N,
    N/2<2p,
    C/2+(N-C)/(2+lambda)<p.                              (Bounds)

The last left side is `p` minus a fixed positive multiple of `p`, plus a
constant depending only on `j`; the other inequalities are also linear in `p`.
Thus (Bounds) is satisfiable for all sufficiently large selected primes. No
uniform bound in `j` is claimed.

**Lemma NF0 (input and factorial denominators).** Every unnormalized multipole
coefficient and every outer Kepler coefficient is integral. Every factorial in
a low Lie exponential has index at most `N/6`, and every factorial in a Kepler
Taylor or eccentric-anomaly inversion needed below has index at most `Kmax`.
Consequently all these factorials are units.

**Proof.** A multipole is obtained from an inverse square root, whose degree
`l` coefficient is a central binomial coefficient divided by `4^l`, multiplied
by fixed mass factors. Its denominators therefore contain only two and fixed
mass primes. A nontrivial low normalizing generator is a tide term of order at
least six, so its `m`th Lie power vanishes above `N` when `6m>N`. Finally

    6n+(2+lambda)a<=N

for `n` tides and final physical Taylor degree `a`, giving
`n+a<=N/(2+lambda)`. Lemma NF2 below shows that no larger small-coordinate jet
is needed. Since `2+lambda<=3`, `Kmax<p` by (Bounds). ∎

## 2. The Kepler chart and its Jacobian

Write `a=a_0`, `r(F)=(cos F,sin F)`, and let `J` be the positive quarter turn.
The chart of note 74 is

    theta=F-(Je).r(F),
    q/a^2=r(F)-e-Je [(Je).r(F)]/(1+beta),
    beta=sqrt(1-e^2),
    u=q_F/[a^3(1-e.r(F))],                                 (Chart)

followed by the spatial rotation

    I+C+C^2/(1+n_3),      Cx=(e_3 x n)x x,
    n_3=sqrt(1-n_1^2-n_2^2).                              (Rotation)

Here `x` in the last display means vector product. Only the displayed chart is
used; no real square-root ordering is needed in its formal Taylor algebra.

**Lemma NF1 (finite chart integrality).** For every fixed `k<p`, the degree-`k`
jets of `q,u` in the four small variables `e_1,e_2,n_1,n_2` are integral linear
combinations of finite trigonometric polynomials in `theta`, with Laurent
polynomial dependence on `a`. The same holds after composing with the physical
Taylor perturbation through degree `a<Kmax`. Only powers of two, unit geometric
series and factorials of indices at most the jet degree occur.

**Proof.** Both square roots are binomial series with constant one. The two
factors `(1+beta)^-1` and `(1+n_3)^-1`, and the velocity denominator
`(1-e.r(F))^-1`, are geometric series whose constant terms are respectively
`2,2,1`. Thus all their coefficients are integral.

For the eccentric-anomaly inversion introduce one total-degree marker `x` and
write

    F=theta+x phi(F),      phi(F)=(Je).r(F).

Lagrange inversion gives

    [x^k]F=(1/k!) (d/d theta)^(k-1) phi(theta)^k.             (LI)

For a vector multidegree, extract the corresponding coefficient of this
identity. The remaining multinomial coefficients are integers. Hence the
inverse through degree `k` uses only factorials of indices at most `k`.
Substitution of that inverse into `r(F)` and `r'(F)` again uses only Taylor
factorials of indices at most `k`, and produces finite trigonometric
polynomials. Multiplication by the integral rotation and Laurent powers of `a`
preserves integrality. The physical perturbation adds only Taylor factorials
of indices at most `a`. ∎

The Jacobian estimate needs a separate check because `(q,u)` are not canonical
Delaunay variables. The following calculation supplies it.

**Lemma NF2 (exact circular Jacobian and Poisson matrix).** The forward
Jacobian from `(a,n_1,n_2,e_1,e_2,theta)` to `(q,u)` has determinant `-a^2` at
the circular point, independently of `theta`. Its inverse jet at every fixed
finite order is integral. Consequently the Poisson matrix in the chart and the
linear map from physical `(Q,U)` launch perturbations to chart variations are
integral. The Poisson matrix is independent of `theta`.

**Proof.** Rotational equivariance reduces the determinant to `theta=0`. At
`e=n=0`, put `r=r(0)` and `t=Jr`. For an eccentricity variation `E`,

    delta F=(JE).r,
    delta q=a^2(t delta F-E),
    delta u=a^-1[-r delta F+t(E.r)].                       (Variation)

The last formula includes both the variation of `q_F` and that of
`(1-e.r)^-1`. The columns in the order
`(a,n_1,n_2,e_1,e_2,theta)` and rows `(q_x,q_y,q_z,u_x,u_y,u_z)` therefore are

    [ 2a   0   0  -a^2     0       0  ]
    [  0   0   0    0   -2a^2     a^2 ]
    [  0  a^2  0    0      0       0  ]
    [  0   0   0    0     a^-1   -a^-1]
    [-a^-2 0   0  a^-1     0       0  ]
    [  0   0  a^-1  0      0       0  ].                  (Jac)

Group the columns as `(a,n_1,n_2,e_1)` and `(e_2,theta)`, and the rows as
`(q_x,q_z,u_x,u_z)` and `(q_y,u_y)`. The horizontal and vertical block determinants are
respectively `a` and `a`. The row grouping from the displayed order is an odd permutation, so
the full determinant is `-a^2`.

Away from the circle, every entry of the forward Jacobian is integral by the
same binomial and geometric expansions as in NF1. Evaluating at `F=0` avoids
all eccentric-anomaly inversion factorials. Formal inversion is a unit
geometric series because the constant determinant `-a^2` is a unit at the
reference `a=1`. The canonical Poisson matrix transforms using that inverse
and its transpose; passing from velocities to canonical momenta multiplies by
fixed mass units. Its independence of `theta` follows because `theta`
translation is the Kepler Hamiltonian flow, exactly as in note 74 section 2.
The launch map uses the same inverse Jacobian at `a=1`. ∎

**Jet bound used in NF0 and below.** For a Lie subexpression, each inner
bracket differentiates a previously required input jet at most once and
requires at least one further tide. Outer brackets, averaging, primitives and
the integral Poisson matrix do not increase that requirement. Thus, for a
final term with `n` tides and Taylor degree `a`, no input jet beyond degree
`n+a` is needed. This is the induction stated in note 74 section 2, now with
the inverse Jacobian controlled by NF2.

## 3. Frequency divisions below and above the cutoff

Let `M` denote the frequency-zero projection and `delta` the inner Kepler
derivative. On a Fourier component of nonzero integer frequency `h`,

    delta X_h=i h a^-3 X_h,
    delta^-1 X_h=(a^3/(i h))X_h.                            (Primitive)

The power `a^3` is a unit Laurent factor. At the reference circle `a=1`, the
exceptional divisor at `h=sigma p` is exactly `sigma i p`.

**Lemma NF3 (complete frequency division audit).** A component at order `d_0`
which can contribute to a final coefficient through order `N` has

    |h|<=d_0/2+(N-d_0)/(2+lambda).                         (Freq)

Below `C`, every nonzero frequency divisor is a unit. Throughout `N`, only
`h=+-p` can be exceptional. Taking means and nonzero-frequency primitives
preserves every Fourier and rotation-weight label.

**Proof.** Multipole sum `L` at order `d_0` satisfies `L<=d_0/2`. If `k` small
variables are needed, rotation equivariance gives `|h|<=L+k`. Each remaining
small variable costs either a further tide, of order at least six, or a final
Taylor order `2+lambda`. Since `2+lambda` is the smaller cost,
`k<=(N-d_0)/(2+lambda)`. This proves (Freq). The right side is increasing in
`d_0`, so (Bounds) makes it below `p` for `d_0<C` and below `2p` throughout
`N`. A nonzero integer `h` below `p` in absolute value is prime to `p`; an
integer below `2p` and divisible by `p` is `0` or `+-p`. The zero mode is
removed before a primitive. Mean and primitive operations act separately on
each Fourier coefficient, and the Poisson matrix is `theta`-independent by
NF2. ∎

**Lemma NF4 (low normalization and inverse).** All normalizing steps strictly
below `C`, and all their inverse steps through `N`, are integral. Their input
`H_1` and normalized low part `Z_0` are integral. Every nonidentity inverse low
step strictly raises order, by at least six.

**Proof.** Induct in increasing order. NF1-NF3 make the splitting and primitive
integral, and NF0 makes every Lie factorial a unit. Brackets differentiate
integral polynomial or finite chart coefficients and hence preserve
integrality. The inverse is obtained by reversing the sign of the same finite
list of generators, so the same estimate applies. A generator has order at
least six; an inner bracket adds that order and an outer bracket adds one
more. This proves strict order growth. ∎

## 4. The high recurrence, including its inverse

After NF4 write the partly normalized Hamiltonian as

    H_i+Z_0+H_1,

with `Z_0` mean, `H_1` starting at `C`, and `fB` included in `Z_0`.

**Lemma NF5 (exact linear high recurrence).** Through `N`, the high generator
sum `chi` satisfies

    chi=delta^-1[(1-M)H_1+{Z_0,chi}],                       (Rec)

and, before undoing the low steps,

    fJ=Z_0+MH_1-{Z_0,chi}.                                 (Inv)

All terms are finite sums. Each path has the same initial frequency `sigma p`.
No high Lie factorial occurs.

**Proof.** Since `2C>N`, no product or bracket containing two high generators
or high inputs survives. With `L_chi={.,chi}`, the oscillatory change of the
forward high transformation is `-delta chi+{Z_0,chi}`. Equation (Rec) says
precisely that this cancels `(1-M)H_1`. Applying the inverse to
`Z_0+MH_1` leaves the displayed terms: `{-MH_1,chi}` contains two high terms
and is above `N`. Each recurrence bracket has positive order, so expansion is
finite. Finally `Z_0` has frequency zero and NF2 makes the Poisson matrix
`theta`-independent, so brackets with `Z_0`, mean projection and primitive all
preserve the initial frequency. ∎

**Lemma NF6 (bracket costs and integrality).** In (Rec)-(Inv):

* a bracket with `fB` is outer-only, raises order by three and acts by `-B_0`;
* a bracket with a normalized tide raises order by at least six in its inner
  part and seven in its outer part;
* an outer bracket between two tide-containing terms supplies the additional
  order `d_1=1` recorded in the residue budget;
* all coefficient differentiations are integral. Pairing a primitive with the
  `theta`-derivative part of an inner bracket by a mean tide cancels its
  frequency denominator; every other part is covered by the generic division
  count below.

In particular

    {fB,chi}_outer=-B_0 chi,
    B_0=V.del_Y-KY/R^3.del_V.                                (Bcost)

**Proof.** `B` has order two. The inner bracket with it vanishes, while an
outer bracket adds one to the sum of orders. Direct differentiation gives
`{B,chi}=-B_0 chi`; the physical mass factors cancel in `{fB,chi}`. A mean
tide has order at least six, proving the next two bullets. The additional
outer-bracket order is exactly the order convention of note 122 section 2. If
`Z` is mean, the part of `{Z,delta^-1X_h}` differentiating `X_h` in `theta`
contains the factor `ih`, cancelling the primitive denominator. Its
coefficients are integral by NF2. All remaining operations are ordinary
integral derivatives followed by at most one primitive. ∎

## 5. Valuation and order count

Consider one path from an initial frequency-`sigma p` component. Use exactly
the notation of `h7-physical-residues.md`: `r,L,k` describe that component;
`b` is the number of outside tides; `a` is final Taylor degree; `J_0` counts
brackets with `fB`; and `d_1` counts outer brackets joining two expressions
which both contain tides. Let `loss=1` when the initial component has a known
factor `p`, and zero otherwise. A larger numerator valuation only improves the
estimate.

**Lemma NF7 (denominator/order inequality).** After clearing the known
numerator factor, the pole order of the path is at most `J_0+b-loss` whenever
that number is nonnegative, and is zero otherwise. Hence a term which survives
multiplication by `p^j`, or has a worse denominator, must satisfy

    J_0+b>=j+loss,
    2L+2r+6b+3J_0+d_1+(2+lambda)a<=N.                       (Count)

All omitted terms are integral after multiplication by `p^j`. No path has a
pole worse than the number allowed by (Count).

**Proof.** A path with `J_0+b` brackets has exactly that many associated
primitives, counting the initial one and none after the final bracket. Each
nonzero exceptional primitive divides by `sigma i p`, a valuation-one divisor;
all other primitives are integral by NF3. A `theta`-derivative cancellation
in NF6 can only reduce the pole. Subtracting `loss` accounts for one known
factor `p` in the input. This proves the valuation statement.

For order, the initial `r` tides cost `2L+2r`, each outside tide costs at
least six, each `fB` bracket costs three by NF6, each listed outer bracket
costs one additional order and final Taylor degree costs `2+lambda` per degree.
This is the second line of (Count). It includes brackets which occurred while
constructing `H_1`, not just the visibly written high recurrence. NF4 makes
undoing the low steps harmless for integrality. ∎

**Lemma NF8 (the surviving inverse chain).** In every row left by the order
and vanishing classification of `h7-physical-residues.md`, `b=0` and
`J_0=j+loss`. Its pole order is exactly `j` if its displayed stripped scalar
is nonzero. The residue is obtained by applying

    chi |-> -B_0 chi/(sigma i p)                             (Step)

`J_0` times to the fixed stripped input, followed by the overall inverse
factor `-1/f`. Thus after multiplication by `p^j` the only remaining frequency
factors are powers of `-1/(sigma i)`, and the outer derivatives are exactly
the powers of `-B_0` asserted in the table. Nonidentity low inverse steps do
not alter those two leading residues.

**Proof.** The classification gives `b=0` and the stated value of `J_0`.
Equality in the denominator inequality means every allowed exceptional
division is present; NF6 turns each bracket-plus-primitive pair into (Step).
The initial component and all its angular scalars precede those repeated
steps. A low inverse generator has order at least six, so a nonidentity
inverse correction to a first singular input occurs at least six orders later.
It cannot contribute to the immediately following residue row; all earlier
inputs already vanish after multiplication by `p^j` and reduction. The
ordinary overall normalization supplies `-1/f`. ∎

**Lemma NF9 (independence of `j`).** For fixed `r,L,a,sigma` in any surviving
row, the stripped scalar before the displayed `B_0` derivatives is integral
and independent of `j`.

**Proof.** The cutoff `C` and every low normalizing step below it are
independent of `j`. Increasing `j` only enlarges the discarded high tail and
adds repetitions of (Step). For fixed `r,L,a`, the required input component of
`H_1` therefore does not change. Its coefficient is integral before the
exceptional divisions by NF4, and its known `loss` is divided out in the
stripped scalar. The remaining fixed chart and normalization factors are
integral by NF1-NF2. ∎

## 6. Consequence for the physical residue table

**Theorem NF (non-strict).** For each fixed `j` and all sufficiently large
selected primes, the physical normal-form premise NF in
`h7-physical-residues.md` is true. More precisely:

1. All operations other than the exceptional divisions identified in NF3 are
   integral, including finite Lie factorials, Kepler direct and inverse jets,
   Poisson-matrix inversion, launch Taylor expansion and every low inverse
   step.
2. The high part satisfies (Rec)-(Inv), with no nonlinear high-generator term
   through `N_j`.
3. Every possible pole obeys NF7. In the surviving rows the divisions and
   outer brackets are exactly those in NF8, and the stripped input scalars are
   integral and independent of `j` by NF9.

Substituting these statements into the order, rotation-weight and scalar
arguments of `h7-physical-residues.md` proves its conditional P-RES1 table and
removes NF as a separate hypothesis. Its already explicit `(Mu)`, `(Cofactor)`
and `(B1unit)` calculations then give P-RES2 with multiplier `1/2 mod p`.
There is no further hidden normal-form denominator assumption in that table.
This does not strictly close P-RES, CNA-P or H7, because all these arguments
remain uncertified hand proofs.

## 7. Audit of attempted failure modes

* **A singular circular Jacobian:** ruled out by the exact determinant `-a^2`
  and matrix (Jac), not by a vague smoothness assertion.
* **A factorial reaching `p`:** ruled out by `N/6<p` for Lie exponentials and
  `Kmax<p` for chart and physical Taylor expansions.
* **A frequency `+-2p` or an exceptional division below the cutoff:** ruled
  out by (Freq) and the two cutoff inequalities in (Bounds).
* **Nonlinear high Lie terms or high factorials:** impossible since `2C>N`.
* **A pole hidden in undoing the low steps:** impossible by NF4; nonidentity
  steps also raise order by at least six.
* **Treating the clock bracket `Z_2=fAB` as physical `fB`:** not done. The
  physical `fB` is outer-only, and NF6 uses the actual mean-tide derivative
  cancellation instead.
* **Extra outer derivatives inside a fixed residue scalar:** excluded by the
  complete order count in NF7 and the minimal inverse chain in NF8, not by
  inspecting a sample prime.

No false estimate or remaining mathematical blocker to NF was isolated. The
remaining gap to a strict result is formalization and independent checking,
not another identified all-prime denominator case.

`strict_closed=false`.
