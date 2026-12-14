# H7 complex algebraic no-arc premise

Serves H7, blocker B1/B2-L of `h7-local-unit-existence.md`.
Result: **neither the physical nor the clock CNA is closed.** The regular-arc
order transport and the complex critical-point pole calculations are proved
below. The remaining obstructions are explicit prime-normal-form and residue
computations, stated as P-RES and C-RES below. No counterexample to either CNA
was found.

**Micro-obligation B1, `strict_closed = false`:** all proofs here are hand
proofs. Independent review found both conditional residue-to-CNA reductions sound with fixes;
the two logarithmic-derivative constants and full affine lift have been corrected. There is no
chemlean certificate for the series, their residues, the pole calculations, or the no-arc conclusions.

## Joins made by reading (no program checks these)

1. The formal series are those of notes 74 and 122, with the physical
   near-circular fractional perturbation of note 130 and the clock transition
   presentation of notes 181 and 186. Their normal-form recurrences define the
   coefficients; this leaf does not rederive the recurrences.
2. Notes 124, 126, 129, 130, 181 and 186 are hand proposals, not established
   theorems. Equations quoted as **open residue inputs** below are not promoted
   to facts. The geometric arguments which use them are proved here.
3. The notes do not print one finite generator list for the full rotated-chart
   variety. Section 2 specifies the closure required by their arguments. A
   purported smaller `W` omitting any listed coordinate or equation is not the
   presentation treated here. In particular, no ratio is replaced by a real
   inequality.
4. All squares and inner products on an arc are bilinear, not Hermitian. No
   positivity, reality, boundedness, subpower growth, height bound, or real
   threshold is used. No example or bounded subfamily stands for the quantifier
   over arcs.
5. Standard prime-field reduction of a finitely generated characteristic-zero
   algebra, and the parabolic chart of note 128, are hand mathematics. The
   reduction argument is checked in section 1; the chart identities used in the
   pole proofs are recomputed in sections 4 and 5.

## Sources actually read

* `h7-local-unit-existence.md`, its independent review,
  `h7-effective-tree-descent.md`, its review, and `h7-node-search.md`, in full.
* Notes 124, 126, 129, 130, 181 and 186 in full.
* For the actual coefficient and chart definitions: notes 74, 122, 125, 127,
  128 and 177 in full.
* No outside paper or textbook was opened. The finite-prime programs mentioned
  in the notes were not run and are not used as evidence for an all-prime claim.

## 1. Exact claims and the common reduction

Let `K` be a number field and `a` a positive integer. An admissible arc is a
tuple in `K[[t]]`, algebraic over `K(t)`, satisfying every equation of the
specified `W`, with small variable `s=t^a`, and with `F=0` in `K[[t]]`. Here
`F` is evaluated coefficient by coefficient after substituting the arc. The
claims are:

* **CNA-P:** no such arc for the physical near-circular presentation in section
  2.1 and its physical-time series.
* **CNA-C:** no such arc for the clock presentation in section 2.2 and its
  polynomial clock series.

Both claims allow genuinely complex arcs and arbitrary common ramification.
Neither assumes that a coefficient, an eccentricity, or an outer coordinate is
bounded.

For either arc, all its finitely many coordinate coefficients lie in a finitely
generated `Q`-subalgebra of `K`; this is the prepared-tail recursion checked in
`h7-local-unit-existence.md` Lemma B2-L3. Adjoin the reciprocal of every fixed
nonzero coefficient needed below: the units coming from `W`, the finitely many
nonzero leading coefficients of the signed eccentricity series, and any fixed
nonzero determinant selected in a geometric independence argument. Reduce
modulo infinitely many maximal ideals for which the image of `i` still satisfies
`i^2=-1`. This gives prime-field reductions, with `p` odd and `p=1 mod 4`, on
which all those selected quantities remain nonzero. There are infinitely many
such reductions by the primitive-element argument of note 124 section 4 applied
over `K(i)`.

This reduction is applied to the **whole coordinate series**, not just to their
constant terms. If `E_sigma` is not identically zero, its first nonzero
coefficient is one of the finitely many preserved coefficients. If it is
identically zero, its order is infinite. This handles the unknown leading order
in note 130 without adding infinitely many equations to `W`.

The leading term of either series gives

    z(0)^2 = 2K,                                      (L)

using `A(0)=m` for the clock or the circular normalization for the physical
series. There is no cubic term. The directional unit equations in section 2
survive reduction. Fermat's congruence in the prime field gives
`c_sigma^p=c_sigma` and `c_sigma^(p-1)=1` for every nonzero constant `c_sigma`.
It also gives the mass-moment formulas used below. A larger residue field must
not be substituted for the prime field in these two steps.

## 2. Presentation audit: what `W` must contain

The following is the finite algebraic closure required by the actual arguments.
All auxiliary square roots, chart coordinates and reciprocals are ordinary
regular coordinates with polynomial equations. A real square root or a positive
lower bound is not part of CNA.

### 2.1 Physical near-circular fractional presentation

Choose the fixed rational `lambda` and positive integer `d` of note 130, with
`n=d(2+lambda)` an integer. Adjoin `rho` and impose

    rho^d=s.

The launch perturbation equations are

    q-(1,0,0)=rho^n Q,          u-(0,1,0)=rho^n U,

in the reference chart. For the moving-binary form of note 130 section 5, use
instead the equivalent finite eccentric-anomaly chart of note 74 section 2,
including its square-root coordinates, rotation, and reciprocal coordinates for
`r`, the nonzero transverse speed, the nonzero chart Jacobian, `1+n_3`, and every
other denominator in that chart. These are polynomial chart equations, not
analytic function symbols. The coefficients of `F` are the resulting physical
series coefficients, written in order `rho`; equivalently they are the original
`J_j` with `s^j=rho^(dj)` and the fixed Taylor coefficients in `Q,U`.

Put

    w=e.z,       T=z^2-w^2,       P12=e_1^2+e_2^2,
    Qtilt=T-T_3^2,                g_sigma=(1,-sigma i,0)/2,

in the binary frame. Adjoin `u_dir` and impose

    D_dir u_dir=1,
    D_dir=T P12 Qtilt w(3K-w^2).                         (D)

Also impose `e^2=1` and the fixed mass and chart identities. Equation (D) is the
actual wider-velocity condition used by note 186 section 4. It deliberately
uses note 130's independence argument, not the stronger extra factors
`3w^2-K` and `2K-3w^2` needed by the shorter note-129 section-5 argument.

The product `D_dir` gives all of the following units at zero and after prime
reduction:

* `T`, so the outer plane is nondegenerate;
* `P12=4(e.g_+)(e.g_-)`, so both `e.g_sigma` are nonzero;
* `Qtilt`, which is used at the critical point, not merely at `t=0`;
* `w(3K-w^2)`, which separates the two signed critical-value sets.

On an arc with `s=t^a`, regularity of `rho` forces `d|a`; put `l=a/d`. Thus the
arc has exactly the form `s=t^(dl)` used in notes 129 and 130. No integer-order
subfamily has been assumed.

### 2.2 Clock transition presentation

Use the normalized clock equations of note 122 with `lambda=1`, including
coordinates for

    r,q,u,e,z,A,D,C,P,v_1,v_2,

with their definitions and

    r^2=q^2,       e^2=1,
    v_i^2(1+2s^2 b_i e.q+s^4 b_i^2 r^2)=1,
    n(A-m)+r s^2(f z^2/2-c sum_i m_i v_i)=0.             (E)

Include the binary-frame coordinates and all their regularizing reciprocals as
above, and the directional coordinate `u_dir` satisfying (D), with `T,P12,Qtilt`
computed in that frame.

Write the small variable as `x_c` to avoid confusing it with a vector component.
Adjoin the fixed root required by note 181, `rho_c^d=x_c`. Adjoin the independent
coordinates `H_c,X_c,Y_c,U_c,V_c,Z_c` with equations

    H_c^2=(r-A_c)^2+D_c^2,
    x_c X_c=H_c,              H_c Y_c=x_c^2,
    H_c U_c=r-A_c,             H_c V_c=D_c,
    U_c^2+V_c^2=1,

where `A_c` is the clock scalar `A`. Define

    h_sigma=(r-A_c-sigma i D_c)/2,

so `H_c^2=4h_+h_-`, `2h_sigma=H_c(U_c-sigma i V_c)`, and

    (U_c-iV_c)(U_c+iV_c)=1.                              (N)

These are cross-multiplied polynomial equations. They do **not** adjoin `1/H_c`;
indeed `H_c(0)=0` on the arcs of interest.

If `x_c=t^a`, then `rho_c=t^b` with `a=db`. Regularity of `X_c=H_c/x_c` and
`Y_c=x_c^2/H_c` gives

    b <= ord_(rho_c) H_c <= 2b.                         (O)

By (N), neither `U_c(0)-iV_c(0)` nor `U_c(0)+iV_c(0)` is zero. Consequently

    ord_(rho_c) h_+=ord_(rho_c) h_-=ord_(rho_c) H_c=nu,
    0 < nu <= 2b,       b <= nu.                         (O')

This proves the exact order premise (1) of note 181 over every number field and
after prime reduction. In particular, the signed factors have equal orders even
though both vanish at zero. Their nonzero **leading coefficients**, not their
constant terms, are preserved in the reduction of section 1.

## 3. A common complex parabolic chart

This section proves the chart facts used by both variants. At the constant outer
point put `L^2=T`, choose either square root, and set

    B=L^2/(2K),       U_0=w/L,       a=K/(B L),
    D(U)=U+U^3/3,     D(U)-D(U_0)=a tau,
    Y=B(1-U^2,2U),    R=B(1+U^2),
    V=2aB(-U,1)/(1+U^2).                                (Chart)

The basis is an orthonormal basis of the nondegenerate outer plane. The chart
has the same Gram matrix as `(e,z)` at time zero. Reversing time gives the other
signed branch.

On one branch the critical values are

    (+-2i/3-D(U_0))/a,
    D(U_0)=2w(3K-w^2)/(3L^3).

Their negatives are the critical values on the other branch. Since (D) makes
`D(U_0)` nonzero, the two two-element sets are not equal. Choose a critical time
present on one branch and absent on the other. The other branch is then
meromorphic in `tau`, hence has only even powers of the square root of the time
difference.

At the selected `u_0=+-i`, put `v=u-u_0`. Up to nonzero constant factors,

    R=v(1+v/(2u_0)),
    tau-tau_0=(u_0/3)v^2(1+v/(3u_0)).                   (Crit)

Thus `R` has a simple zero in the square-root coordinate `v`. For any linear
`G=Y.g_sigma` with the initial circular `g_sigma`,

    G=A_g(1-u^2)+B_g u.

If `G(u_0)=0`, substitution of `u_0^2=-1` gives `G'(u_0)=0`, so `G` would have a
double zero. But `Y(u_0)` and `g_sigma` are nonzero null vectors. A two-dimensional
totally isotropic plane cannot lie in `g_sigma^perp`, so `Y(u_0)` and `g_sigma`
would be proportional. That forces `Y_3(u_0)=0`.

The actual tilt unit prevents this. In an orthonormal basis of the outer plane,

    sum_(j=1,2)(e_3.b_j)^2=1-(e x z)_3^2/T=Qtilt/T,

which is nonzero by (D). Hence `Y_3(u_0)!=0` and `G(u_0)!=0`. This proves the
critical-point directional condition, rather than inferring it from reality.

## 4. Physical CNA: proved pole part and exact residue blockers

### 4.1 Open input P-RES1: the all-prime coefficient table

For each fixed `j>=1`, put `N_j=2p+6+3j`. The required unperturbed statement is
note 129 sections 2 to 4:

1. `p^j J` is `p`-integral through order `N_j`, with no worse denominator than
   `p^j`, and vanishes modulo `p` below `N_j-1`.
2. At `N_j-1`, after removing the common `-1/f`, its residue is

       -c(M_p/p) sum_sigma (-1/(sigma i))^(j+1)
         (e.g_sigma)^p B_0^(j+1)(R^-1).               (P0)

3. At `N_j`, after the same removal, it is

       sum_sigma (-1/(sigma i))^j (e.g_sigma)^p
         B_0^j(C_sigma/R^3+D Y_3^2/R^5),               (P1)

   with `D=3cM_(p+2)/4`, reducing to the fixed nonzero number
   `3c alpha gamma(alpha^2-gamma^2)/4`, and `C_sigma` integral and independent
   of `j`.

Here `B_0=V.del_Y-KY/R^3.del_V`, and differentiation precedes evaluation at
`Y=e,V=z,R=1`. The exact open computation is the order/frequency count (2) of
note 129, including the elimination of all terms with remaining tides, followed
by the two residue evaluations (P0)-(P1). Finite small-prime checks do not prove
it.

For perturbation degree `a>=1`, define

    E_sigma=E_1-sigma i E_2,       G_sigma=Y.g_sigma,
    A_a=R^(2a-2)/G_sigma^a,
    B_a=B_0(R^(2a-1)/G_sigma^a).                       (PAB)

The additional required statement from note 130 sections 1 and 2 is that the
only perturbative rows, after the same extraction, have scalar coefficients
independent of `j`, proportional to `(e.g_sigma)^p E_sigma^a`, multiplying

    B_0^j A_a   at difference 4+a lambda from 2p+3j,
    B_0^j B_a   at difference 5+a lambda from 2p+3j.   (P2)

All omitted rows must vanish by the displayed order count and mean-quadrupole
argument. This is part of P-RES1, not a separate geometric assumption.

### 4.2 Open input P-RES2: the first perturbative multiplier

For `a=1`, the scalar multiplier of the `B_1` row must be nonzero modulo `p` for
all sufficiently large selected primes. Note 130 section 2 reduces this to the
product of the unit mass moment `M_(p-1)`, the once-`p`-divisible Legendre
coefficient

    binom(2p-2,p-1)/2^(p-1),

and the first eccentricity variation `g_sigma E_sigma/2`, whose extracted top
frequency multiplier is `(p-1)/2`. The open computation is to prove this unit
statement simultaneously with (P2), including the absence of a second top-weight
contribution. Without it, note 130's elimination of all terms before difference
six has a genuine gap.

### 4.3 Proved independence and final pole, conditional only on P-RES

Let `v_sigma=ord_t E_sigma/(dl)`, possibly infinite, and
`delta_sigma=lambda+v_sigma`. A nonzero scalar in (P2) first occurs at the stated
order. At any first difference below six, at most one `A_a` per sign occurs. Of
the `B_a`, only `B_1` can be the earliest one for a sign; this uses P-RES2. The
unperturbed `B_0(R^-1)` may also occur.

At the critical point of section 3, `B_0(R^-1)` has a cubic pole in `v`, while
`B_1=B_0(R/G_sigma)` has a simple pole because `R` has a simple zero and
`G_sigma` is nonzero. Each `A_a` is regular, but its odd coefficient of degree
`2a-1` is nonzero. Indeed (Crit) gives

    d log(A_a/(tau-tau_0)^(a-1))/dv |_(v=0)
      =2(a-1)/u_0-(a-1)/(3u_0)+a u_0
      =(5-2a)u_0/3 != 0.                               (PA)

Comparing odd Laurent coefficients therefore kills first the cubic-pole
coefficient, then the simple-pole coefficient, then the regular coefficient.
The other signed branch has only even powers. Repeating at the other branch's
unique critical value kills both signs. There are finitely many subsets of
candidate functions. Linear independence modulo constants supplies a finite
full-rank list of positive derivative rows for each subset; after preserving the
chosen nonzero determinant, the same rows work in the prime reduction.

Consequently every candidate scalar before difference six vanishes as a series
modulo `t^(dl)`, and P-RES2 forces both `delta_sigma>=1` or infinite. At
difference six the only new perturbative functions are `A_a` with
`a delta_sigma=2` and `B_1` with `delta_sigma=1`. They have pole order at most
one; coefficients of previously eliminated scalars can only add the same
lower-pole functions at the constant outer point.

Finally, lift the full fixed-width affine system from (P1). Its unknowns include `C_+,C_-` and
the extra scalar multiples of `B_0(R^-1)`, `B_1`, and admitted `A_a` functions left by series killed
modulo `t^(dl)`. Every finite list of positive derivative rows is solvable at infinitely many
selected primes. The nested characteristic-zero solution spaces stabilize, so one full complex
solution solves every row. Thus (P1) would make (Pole) hold up to the listed lower-pole terms:

    sum_sigma (e.g_sigma)[C_sigma/R^3+D Y_3^2/R^5](sigma tau)
      =constant.                                       (Pole)

At the selected critical point, `C_sigma/R^3` has pole order at most three, all
lower-order terms have order at most three, and the other branch is even. But
`D(e.g_sigma)Y_3^2/R^5` has a **nonzero fifth-order pole**: `D!=0` because the
masses are unequal, `e.g_sigma!=0` by `P12`, and `Y_3!=0` by section 3. It cannot
cancel. This contradicts (Pole).

**Proved implication.** P-RES1 and P-RES2 imply CNA-P for every complex regular
algebraic arc satisfying all of section 2.1. The unproved part is precisely the
prime-normal-form table and its first perturbative multiplier, not the
fractional-order transport or the pole comparison.

## 5. Clock CNA: proved order/pole part and exact residue blockers

### 5.1 Open inputs C-RES1 and C-RES2: cubic and linear residues

Set

    N_j=2p+2+3j,       mu=min(3nu,b+nu).

The coefficient under attack is the coefficient of `rho_c^(b N_j+mu)` in `p^j J`.
After removing

    -(-A(0))^j i^(-j)/(fm),

the table of note 181 section 2 must hold at the constant outer point:

| order above `b N_j` | function before the `j`th `B_0` derivative | multiplier |
| --- | --- | --- |
| `3nu` | `R^2/G_sigma^3` | nonzero, independent of `j` |
| `b+nu` | `B_0(R/G_sigma)` | nonzero, independent of `j` |
| `3b` | `B_0(R^-1)` | unrestricted |

Only rows attaining `mu` are retained, and the two signs are evaluated at signed
time as in section 3.

**C-RES1 (cubic).** The required cubic high-frequency input is note 181 (2).
After removing `h_sigma^p R^(-p-1)`, its top angular degree is exactly `p-3`,
with nonzero coefficient proportional to

    c m^2 d(1-rho_m)^2(-2 rho_m)^(d-1)
      binom(2d,d)/2^d,
    d=(p-1)/2,       rho_m=-m_2/m_1.                   (Cubic)

Restoring the factors gives the cubic row. The open computation is the complete
two-tide bracket sum, including the static `l=p` cancellation by `M_p`, the
dilation cancellation, and the Legendre average leading to (Cubic). The displayed
coefficient is visibly nonzero for large `p`; what remains unproved here is that
it is the coefficient of the full normalized input and that no omitted term has
the same weight.

**C-RES2 (linear).** Starting from

    U_0=-c M_(p-1) h_sigma R^(-p) T_(p-1)(Y/R,g_sigma),

the once-`p`-divisible top Legendre coefficient and `M_(p-1)=m mod p` must give
the nonzero linear row. All other Legendre terms must contain at least `h_sigma^3`
and be integral after the required division by `p`. The open computation is this
full primitive-and-outer-derivative residue, not just the nonzero Legendre scalar.

### 5.2 Open input C-RES3: denominator and order exclusion

The following is the exact remaining order audit from note 181 sections 3 and 4.
For all sufficiently large `p`, relative to each fixed finite list of `j`:

* every contribution below the stated coefficient is `p`-integral and vanishes
  after multiplication by `p^j`;
* `U_1` either loses a `p` or occurs no earlier than `2b+2nu` above `bN_j`;
* with basic brackets `U_3` occurs no earlier than `b+2nu`, and `U_4` no earlier
  than `2b+nu`; their two spare orders carry a factor of the outer Kepler energy
  and vanish at the constant point by (L);
* `U_5` vanishes at the circular point modulo `p`;
* extra brackets or inverse preliminary steps in `U_0,U_1,U_2` either introduce
  such an energy factor, vanish at the circle, or raise the order beyond `mu`.

These inequalities use `2b+2nu>mu`, `b+2nu>mu`, and `2b+nu>mu`, all immediate
from `b,nu>0`. The unproved computation is the normal-form/vector-index count
establishing the bullet list, including all ways to retain `j` uncancelled
factors of `p`. The table in section 5.1 must not be used without it.

### 5.3 Proved independence and contradiction, conditional only on C-RES

At the critical point of section 3:

* `B_0(R^-1)` has a nonzero cubic pole;
* `B_0(R/G_sigma)` has a nonzero simple pole;
* `R^2/G_sigma^3` is regular, and its first odd coefficient is nonzero because

      d log[(R^2/G_sigma^3)/(tau-tau_0)]/dv |_(v=0)
        =2/u_0-1/(3u_0)+3u_0=4u_0/3 != 0.             (CC)

Comparing odd powers kills the three coefficients in pole order, first on one
sign and then on the other. As in the physical case, finitely many derivative
rows therefore give a preserved full-rank determinant.

By (O'), `nu>0` and `nu<=2b`. Hence `3nu>0`, `b+nu>b`, and

    mu=min(3nu,b+nu) <= 3b,

with strict inequality for at least the defining minimum. At least one of the
first two rows attains `mu`. Its multiplier is nonzero by C-RES1 or C-RES2. The
third row is unrestricted, and all other rows are excluded by C-RES3. The
independence argument forces every coefficient to vanish, including a nonzero
one. This is a contradiction.

**Proved implication.** C-RES1, C-RES2 and C-RES3 imply CNA-C for every complex
regular algebraic arc satisfying all of section 2.2. The reciprocal/order join
is closed; the exact open part is the prime residue table and its denominator
count.

## 6. Arguments tried, coverage, and status

* **Real arcs or positivity:** not used and insufficient for the parent CNA.
  All nondegeneracy comes from polynomial unit equations and complex null-vector
  geometry.
* **Constant arcs or examples:** do not address the quantifier. No example was
  substituted for an arbitrary arc, and no counterexample was found.
* **Dropping the fractional root:** invalid for note 130. The equations
  `rho^d=s=t^a` prove the needed divisibility `d|a`; they do not restrict the
  family.
* **Dropping the clock ratios:** invalid. Without `H_c/x_c` and `x_c^2/H_c`,
  `nu` need not be finite and positive. Without `U_c,V_c`, the two signed orders
  need not agree. With the full equations, (O') is proved.
* **Keeping only constant-term directional conditions:** sufficient for the
  starting units, but not by itself for the critical point. Sections 3 to 5 use
  `Qtilt` analytically in the chart and prove `G_sigma!=0` and `Y_3!=0` there.
* **Assuming all lower physical scalars vanish without P-RES2:** invalid. If the
  `B_1` multiplier vanished modulo `p`, an earlier uncancelled row could remain.
* **Using only the cubic clock residue:** invalid. The linear row is needed when
  `mu=b+nu<3nu`, and the unperturbed row must be included when `mu=3b`.
* **Bounded-coordinate or subpower shortcuts:** irrelevant to CNA and not used.
  They belong to B4 and do not repair any open residue formula.

The physical and clock variants therefore have different remaining blockers.
For CNA-P they are P-RES1/P-RES2, including fractional perturbative orders and
the fifth-pole residue. For CNA-C they are C-RES1/C-RES2/C-RES3, including the
cubic two-tide sum and the signed-eccentricity order count. The geometric pole
and independence steps for both are hand-proved above. Neither CNA, B1, B2, NS,
nor H7 is closed, and `strict_closed=false`.
