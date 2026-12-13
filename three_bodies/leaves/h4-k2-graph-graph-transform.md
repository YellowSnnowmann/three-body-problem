# h4-k2-graph-graph-transform

Round 4 leaf, kind reduction and correction. It serves the core k2-graph of
[LEAF_B.md](../../LEAF_B.md), section H, on the whole H6 range
`exp(-a/p^3) <= d <= d0`.
Program: [h4-k2-graph-graph-transform.chem.py](h4-k2-graph-graph-transform.chem.py).

**Verdict: proved-conditional. Strict closure: no.** The previous normal-form
route is withdrawn. It used two implications that are false or unproved:
zero action drift does not make a four-dimensional invariant graph unique or
lambda-independent, and an `O(E_N)` transport correction does not follow from a
Neumann series whose gap is only `kappa p^5`.

The replacement is the **direct graph transform in note 185's own chart**. Put
`eps = p d`, `ell = eps^12`, and use

    T = j/ell = t/(d ell),       y = (normal displacement)/ell.              (1)

In this chart all the hypotheses A1 to A6 hold with constants free of `d`.
The previous refutation of A2 was correct only for the different chart
`t/p^12`; its `d >= const p^(8/5)` condition is an artefact of that chart.
No exponential-floor replacement is made here.

The conclusion is a `C^5` invariant graph for the **exact** return map, obtained
by the stable/unstable iteration of h41, with geometric `C^0` convergence and
`d`-uniform constants. If the target exponent is `N_av`, then

    ||h_inf||_{C^5} <= (4 C/kappa) eps^(N_av-5)
                      <= (4 C/kappa) p^(N_av-5).                             (2)

Here `4C/kappa` is `2C'/kappa` after `C'=2C` absorbs the composition factor;
this is the same renaming as h41. In original `(lambda,j,z)` coordinates the
error is at most `C eps^(N_av-65)`, hence at most `C p^(N_av-65)`. In
`(lambda,t,z)` coordinates five `t`-derivatives cost an additional `d^-5`; the
same bound holds after choosing `N_av >= J_gr+70`, which is stronger than, and
therefore allowed by, the prescribed minimum `N_av >= J_gr+65`.

The only unresolved dynamical input left by this leaf is **ROWS**, the leading
divided return field of note 183, together with the analytic conclusions proved
from it in the centred-twist leaf. Their exact content is D1 to D4 below. The
normal form and exponential restoration are not assumed anew here: they are
read from the complete conditional hand proof in
[h4-k2-graph-centered-twist](h4-k2-graph-centered-twist.md). No symplectic Lie
normal form, CH-lambda, lambda-tube, or RC comparison theorem is used.

## Sources and read status

Read in this worktree:

- [LEAF_B.md](../../LEAF_B.md), sections H, H6 and H7; [H-README.md](H-README.md),
  [H-ROUND2.md](H-ROUND2.md), and [H-ROUND3.md](H-ROUND3.md), especially the k2
  obligations.
- [h41-graph-transform-gap.md](h41-graph-transform-gap.md), all sections and its
  program. Its abstract iteration is reused; its old coordinate scale is not.
- Notes [183-b-polar-torque.md](../notes/183-b-polar-torque.md),
  [184-b-polar-band.md](../notes/184-b-polar-band.md), and
  [185-b-shrinking-band.md](../notes/185-b-shrinking-band.md), all. Note 185
  section 5, lines 298 to 313, is the source of the scaling (1).
- [h4-k2-graph-centered-twist.md](h4-k2-graph-centered-twist.md), all. It proves
  the analytic seed, the regular slow field, the implicit zero, the centred
  twist, and the `F`-restoration estimate, conditional on ROWS.
- [h41-section-chart-uniform.md](h41-section-chart-uniform.md), all, for the
  distinction between the singular physical clock and the regular angular map.
- [r2-g2-p0-ledger-h41-h43.md](r2-g2-p0-ledger-h41-h43.md), section 3. It already
  observed that a `d`-dependent base scale removes the old A2 ceiling. The
  present proof uses note 185's sharper scale and verifies the full nonlinear
  and differentiated hypotheses rather than only the ledger entry.
- [h4-k2-graph-absolute-graph-error.md](h4-k2-graph-absolute-graph-error.md),
  section 4, and [h4-k2-graph-exponential-assembly.md](h4-k2-graph-exponential-assembly.md),
  sections 1 and 8. The latter independently identifies the failed transport
  step of the previous version of this leaf.
- [r3-k2-graph-twist-size-five-derivatives.md](r3-k2-graph-twist-size-five-derivatives.md),
  all, as a check of the twist derivative bookkeeping. Its older quoted-input
  route is not needed here.

The previous version of this file and its program were read before replacement.
The return-comparison, symplectic-lie and lambda-tube leaves were also read;
none is a premise of the present proof.

No external paper is used. Neishtadt, Arnold-Kozlov-Neishtadt,
Hirsch-Pugh-Shub and Fenichel were not read and are not cited as proof.
Taylor with integral remainder, Faa di Bruno, the inverse and implicit function
theorems, Arzela-Ascoli, Banach's fixed-point theorem, and the exponential series
bound are standard facts used from memory; the analytic steps needed here are
written below. No float run is used.

## Joins and named inputs

- **ROWS (open, read from note 183).** The divided return field has the leading
  part displayed in section 2 below. The centred-twist leaf derives D1 to D4
  from it. This is the one substantive physical input not reproved in this file.
- **J-CT (read dependency).** D1 to D4 are the conclusions of the centred-twist
  leaf, not new assertions proved independently here. That leaf's proof was
  read in full; its only named dynamical sorry is ROWS.
- **J-frame.** The block diagonalisation and weighted eigenbasis below are hand
  linear algebra from D1 and D3. The chemlean program checks scalar arithmetic,
  not matrices or differentiation.
- **J-iteration.** The contraction and `C^5` limit are hand functional analysis,
  written in sections 4 and 5. The program does not check convergence.
- **J-identification.** The restricted exact return map is written in the
  coordinates of the comparison lemma by definition; no separate return
  comparison theorem is invoked.

Consequently `strict_closed=false`: there is an open physical input and no
second-agent check of this revised whole argument. What is new is that the graph
construction itself is no longer an open reduction.

## 1. Data supplied by the centred normal form

Write `Z_NF(j,z)` for the angle-free averaged section return and `z_*(j)` for its
implicit zero. The centred-twist leaf gives the following, uniformly for
`0<d<=d0`, small `p`, and `j` in a fixed enlargement of `[2,5]`.

- **D1 (regular return).** `Z_NF` has `d`-free `C^8(j,z)` bounds. The zero
  `z_*(j)` has bounded derivatives through the order needed below, and
  `z_*(dj)` has `d`-free derivatives in `j`. The proof is regular dependence of
  the angular flow, not elapsed physical time.
- **D2 (twist).** On `z=z_*(j)`,
  `omega_NF=p^-3 d^-3/2 P(j)(1+R(j))`, with `P,R` and their derivatives through
  order eight bounded independently of `p,d`. More generally the full mixed
  `(j,z)` derivatives of `p^3 d^(3/2) omega_NF` are bounded independently of
  `d`; the main term has no `z`-derivative and the corrections have the same
  regular angular form.
- **D3 (hyperbolic divided rows).** At either alignment, with
  `Delta=2 pi a0 p^3`, the divided linearisation has fast eigenvalues
  `+/-sqrt(6)+o(1)` and, after eliminating the fast variables, slow eigenvalues
  `+/-(sqrt(Lambda) e(j)+o(1))` after division by `p^2`. Here
  `Lambda=(15-35 nu+w^2)/32>0` and `e(j)` is bounded below independently of `d`.
  Thus the map eigenvalues are respectively `1+/-Delta(sqrt(6)+o(1))` and
  `1+/-Delta p^2(sqrt(Lambda)e(j)+o(1))`.
- **D4 (restoring the exact remainder).** The exact return minus
  `(Z_NF,omega_NF)` has `C^8(j,z)` norm at most

      C eps^-B exp(-b0/p^3),                                                   (3)

  with fixed finite `B,b0` independent of `d`. For every prescribed `Q`, after
  enlarging `Q` finitely and choosing `a` small with a strict margin in
  `a(B+Q+1)<b0`, the same error is `o(eps^Q)`, uniformly on the H6 range.
  Fixed powers of `p` are absorbed by the spare exponential.

The leading divided rows needed for D1 and D3 are precisely ROWS:

    (2 u2 + w Y1/4, 3 u1, v, Lambda X Y1).                                    (4)

The centred-twist proof derives D2 and D4 from the weighted analytic normal
form; it does not assume a pole-free remainder as a separate hypothesis.

## 2. A1 to A6 in the chart `ell=eps^12`

Use a smooth eigenbasis supplied by D3. The two fast blocks are uniformly
hyperbolic after division by `Delta`; the eliminated slow block is uniformly
hyperbolic after division by `Delta p^2`. Giving the fast coordinates a fixed
large weight makes the divided coupling as small as desired. All these matrices
and their `j`-derivatives are bounded independently of `d`, since D1 bounds
their input and the denominators in D3 are bounded away from zero.

After that fixed diagonalisation, write the exact map as

    x=(lambda,T),   x+ = F(x,y),   y+ = D(T)y + r(x,y).                       (5)

The normal-form part has zero `j`-drift and zero normal displacement at
`z=z_*`. Only the exponentially small exact remainder changes those values.

**A1 (whole-cylinder extension).** Replace `j` in every coefficient and
increment by a plateau equal to `j` on the working band and constant outside a
slightly larger fixed band. Rescale afterwards by (1). This is note 184's
extension transported to `j`; it preserves every `C^6` or `C^7` bound and does
not introduce `d`. The lift of `F` is the large lambda shift plus a bounded
term, which is all the inverse lemma requires.

**A2 (all shear derivatives).** For a mixed derivative with `k>=0` derivatives
in `T` and `l>=0` in `y`, `k+l>=1`, chain rule gives

    D_T^k D_y^l omega_NF = ell^(k+l) D_j^k D_z^l omega_NF.                     (6)

The normal form is lambda-free. D2 therefore gives

    |D_T^k D_y^l omega_NF|
      <= C ell^(k+l) p^-3 d^-3/2
       = C eps^9 (eps^12)^(k+l-1) d^(3/2)
      <= C eps^9 <= C p^9.                                                     (7)

The displayed `d^(3/2)` is the important sign: it is positive, not `d^-5/2`.
The exact error is below any fixed power of `eps` by D4 and hence obeys the same
bound after enlarging `C`. Thus every derivative of `F-id` of orders 1 to 6 is
at most `C eps^9`, with `C` free of `d`.

**A3 (diagonal gaps and derivatives).** D3 gives stable entries at most
`1-kappa p^5` and unstable entries at least its reciprocal. Both fast gaps,
of order `p^3`, and slow gaps, of order `p^5`, dominate this bound. A derivative
of order `k>=1` in `T` costs `ell^k`, while `D_j^k D` is `d`-free by D1. Hence
these derivatives are at most `C ell^k p^3 <= C ell`, and in particular at most
`C eps^12`. This proves the required `C eps^12` bound without any power floor
in `d`.

**A4 (the nonlinear remainder).** Let `Q=Z_NF-D Z_NF` be the nonlinear part in
the normal displacement. Since `y=(z-z_*)/ell`,

    r_NF = ell Q(j,z_*+ell y).                                                 (8)

Taylor's integral remainder at `y=0`, and D1, give for every derivative of
order at most seven

    ||r_NF||_{C^7(x,y)} <= C ell = C eps^12.                                    (9)

Indeed the value is `O(ell^3 |y|^2)`, and a `y`-derivative of order `k>=1`
carries `ell^(k+1)` times a bounded derivative of `Z_NF`; a `T`-derivative only
adds another factor of `ell`. The exact perturbation is smaller than any fixed
power by D4, so A4 holds for the exact map.

**A5 (the forcing at the zero graph).** At `y=0`, `r_NF=0` exactly. Therefore
`r(x,0)` consists only of the exact restoration error, divided by `ell` in the
normal row. Its `C^6` norm is at most

    C eps^-(B+12) exp(-b0/p^3).                                                (10)

Derivatives in `T` gain factors of `ell`, so they do not worsen (10). Given
`N_av`, apply D4 with `Q=N_av+B+13`. Then the right side is `o(eps^(N_av+1))`,
hence at most `C eps^N_av` for small `p`. The threshold is chosen once from
`N_av,B,b0`; it is independent of `d`.

**A6 (smallness).** All thresholds above depend only on the masses, the fixed
normal-form constants, `C,kappa,N_av,M_gr`, and the chosen exponential margin.
None depends on `d`.

This verifies A1 to A6 in the chart that note 185 actually specifies. It also
shows why the older `T=t/p^12` hypotheses were the wrong object to test.

## 3. Geometric convergence in a `C^6` ball

For a graph `h`, put `f_h(x)=F(x,h(x))` and

    n_s(h)=(D_s h_s+r_s(.,h)) o f_h^-1,
    n_u(h)=D_u^-1(h_u o f_h-r_u(.,h)).                                        (11)

A2 and Faa di Bruno give `||D^m(f_h-id)||<=C' eps^9` for `1<=m<=6`. The inverse
function argument of h41 then gives the same estimate for `f_h^-1`, and
composition in `C^6` costs at most `1+C'' eps^9`. No large shear survives: (7)
has already bounded the derivative that caused the old failure.

Split `r(x,h)=r(x,0)+R(x)h`, with `R` an integral of `D_y r`. A4 and A5 give

    ||r(.,h)||_{C^6} <= C eps^N_av + C' eps^12 ||h||_{C^6}.                    (12)

Consequently, on a ball of radius `rho<=eps^M_gr`,

    ||n(h)|| <= (1-kappa p^5+C eps^9) rho+C eps^N_av
              <= (1-kappa p^5/2) rho+C eps^N_av,                               (13)

for small `p`, because `eps^9<=p^9` and `C p^4<=kappa/2`. If
`N_av>=M_gr+7`, the ball is invariant. The smaller radius
`rho_*=(4C/kappa)eps^(N_av-5)` is invariant as well, and iteration from zero
stays in it.

For two graphs, the same estimates and the inverse-difference bound give

    |n(h1)-n(h2)|_0 <= (1-kappa p^5+C eps^9)|h1-h2|_0
                      <= (1-kappa p^5/2)|h1-h2|_0.                            (14)

Thus iteration converges geometrically in `C^0`. Uniform `C^6` bounds and
Arzela-Ascoli give a `C^5` limit with fifth derivatives Lipschitz and norm at
most `rho_*`; uniqueness of the `C^0` limit makes the whole sequence converge.
Continuity of (11) gives `n(h_inf)=h_inf`, and (11) then says exactly that the
exact map sends its graph to itself. This proves (2), without a lambda-free
assumption on `h_inf` and without a transport correction.

## 4. Original coordinates and prescribed exponents

In `(lambda,j,z)` coordinates,

    z=z_*(j)+P(j) ell h_inf(lambda,j/ell),                                     (15)

where `P` and its derivatives are `d`-free by J-frame. Five `j`-derivatives of
the composition cost at most `ell^-5`; discarding even the favourable factor
`ell` in (15) gives the conservative bound

    ||z-z_*||_{C^5(lambda,j)} <= C eps^(N_av-65) <= C p^(N_av-65).             (16)

If `N_av>=J_gr+65`, this is at most `C p^J_gr`. Since `t=dj`, five
`t`-derivatives cost an additional `d^-5`, so

    ||z-z_*||_{C^5(lambda,t)} <= C p^(N_av-65) d^(N_av-70).                    (17)

For `N_av>=J_gr+70` this is at most `C p^J_gr`, uniformly in `d`. Choosing the
larger exponent is permitted by the task's inequality `N_av>=max(M_gr+7,J_gr+65)`;
no case or bound is weakened. The genuinely exponential forcing also permits
any larger fixed exponent if a downstream consumer needs one.

## 5. The restricted return map is the comparison lemma's `G`

Parametrize the exact graph by `(lambda,j)`. Choose the centred model twist

    omega_0(j)=omega_NF(j,z_*(j)),                                            (18a)

and let `e1` be the **full** lambda increment minus `omega_0(j)`. Thus `e1`
contains both the exponentially small restoration error and the difference
caused by evaluating the normal-form frequency on the exact graph rather than
on `z_*`. The exact restricted return is

    G(lambda,j)=(lambda+omega_0(j)+e1(lambda,j), j+e2(lambda,j)),             (19)

with `e2` the exact `j` increment. The normal row has zero drift by invariance,
and the normal-form `j` row is fixed. Since the graph displacement is bounded
by `C ell^(N_av-5)` in `C^5`, D2 makes the frequency difference equally small.
D4 and the `C^5` graph bounds therefore give

    ||e||_{C^5(lambda,j)} <= C eps^-B exp(-b0/p^3),                            (20)

with a larger fixed `B` absorbing restriction and coordinate factors. At the
H6 floor this is at most `C p^-m exp(-(b0-Ba)/p^3)` for fixed `m`, and the
choice in A5 makes it smaller than any prescribed `eps0`. No RC theorem or
normal-form transport is involved.

The twist of (18) differs from the centred model twist only by composition with
a `C^5` graph whose scaled displacement is arbitrarily small. D2 supplies its
size and nonvanishing derivative after taking `N_av` large enough. Hence (19)
is exactly the `G` consumed by the shear/comparison lemma: the same base
coordinates, the same restoration error, and no normal drift. Area preservation
and zero flux are separate parent inputs and are not asserted here.

## 6. What was false before, and what remains open

The old chart `T_old=t/p^12` really is nonuniform. The centred twist gives

    partial_T_old omega = p^9 Omega_0'(t),   |Omega_0'(t)| comparable to d^-5/2,

so its direct one-step margin requires `p^4 d^-5/2` small. That implies a power
floor `d >= const p^(8/5)`, incompatible with the exponential H6 floor. This is
a refutation of that coordinate choice, **not** of the graph and not of the
correctly rescaled direct transform.

The previous lambda-independent normal-form argument is not retained. A pure
rotation at fixed action preserves every graph `z=h(lambda,j)`, including
lambda-dependent ones. Moreover its transported exact graph would require the
full differentiated fixed-point argument. Sections 2 to 5 supply that argument
directly, so both gaps are removed rather than renamed.

Still open:

- **ROWS:** the explicit leading divided return field and its differentiated
  small corrections, read from note 183. D1 to D4 depend on it through the
  centred-twist leaf.
- A second-agent review of this new argument.
- For the parent, area/exactness, flux, the shear chart and Herman input, and
  the localisation and crossing arguments of H64. This leaf supplies only the
  invariant graph and the identification (19).

The H6 range remains `exp(-a/p^3)<=d<=d0`. No `d>=p^s` restriction is used.

## 7. Checks

Run:

    uv run chemlean three_bodies/leaves/h4-k2-graph-graph-transform.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-graph-transform.chem.py
    uv run ruff check three_bodies/leaves/h4-k2-graph-graph-transform.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k2-graph-graph-transform.chem.py

The exact outputs are recorded with this revision. The program checks the
scaling identities, derivative exponents, fixed-point constants, exponent
choices, and the `t`-coordinate correction. It does not prove functional
analysis or dynamics. Full-repository tests and `general_theorem --sorries`
belong to the final judge and were not run. No float computation is evidence.
