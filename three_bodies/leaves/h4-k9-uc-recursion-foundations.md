# h4: foundations of the U_b row recursion

Leaf `h4-k9-uc-recursion-foundations` (serves k9-uc, U_b). Kind: new-math.
Program: [h4-k9-uc-recursion-foundations.chem.py](h4-k9-uc-recursion-foundations.chem.py)
(34 theorems, 15 assertions, 4 named `sorry`; `uv run chemlean` reports
"not finished (15 assertions, 34 theorems; resting 4 on sorry, 17 on assumptions)";
`--sorries` lists the four named in section 9).

**Status: reduced.** The task is to derive, from the Hamiltonian and the Neumann
recursion, the complete row-generating series through t-degree `lN(j+1)`, uniformly in `j`,
including odd multipoles, eccentricity and tilt jets, `loss`, `x,b,d` and `a>0`, and to
re-derive the tide normalisation, the N1/N2 phase convention, the budget and the V4/Lucas
prerequisites, with no read join and no even-tide exclusion.

What is proved here: the Hamiltonian split and the Jacobi bracket (section 1); the
multipole expansion and the tide normalisation, including the fixed scalar `D`
(section 2); the N1/N2 phase convention and the chart (section 3); the operator grading and
the order budget with remaining tides of arbitrary multipole (section 4); the Neumann
recursion, its sign algebra, and the structural uniform-in-`j` derivative family
(section 5); the V4 prerequisites over this recursion (section 6, conditional on RA); Lucas
and the Legendre drop for every odd prime (section 7); and the row census through
`Delta <= 9` with odd multipoles and `a>0` (section 8).

What is **not** proved: the analytic assembly of the `j`-family into one identity in
`(t,T)`, the classification of the second p-adic digit, the lift to characteristic zero,
and the tilt-row pole. These are S1 to S4. The complete series over all `j` is therefore
not constructed; the exact finite recursion and its structural uniformity are.
**Strict closure: no.**

## 0. Sources and joins

* **Read in this pass:** note 129 (all), note 187 (all), note 128 (all), note 126 (all);
  leaves `r3-k9-uc-ub-lucas-drop-J3-proof`, `r3-k9-uc-ub-order-eight-nine-rows`,
  `r3-k9-uc-ub-order-ten-row-J5`, `r2-g6b-ub-seventh-pole-nonvanishing`,
  `r2-g6b-order-seven-row`, `h4-k9-uc-ub-monodromy-nonzero`,
  `h4-k9-uc-complete-row-universe`.
* **Quoted only, nothing rests on them:** notes 74, 124, 125, 127, 130, 181. Where note 129
  or 187 states a fact of those notes, the needed special case is re-derived below.
* **Hand joins (no program checks them):** the Legendre generating function is taken as the
  *definition* of `P_L` (section 1); the parity `Z_L(-e) = (-1)^L Z_L(e)` of a mean tide
  (section 8.1, rule R4); the loss lower bounds `loss >= 1` for `r=1, L<=p` and `r=2, L=p`
  (section 8.1), from Fermat and the drop; the a>0 shape algebra of section 8.4; and the
  p-adic integrality count of section 4.4, which is residual RA.
* **Re-derived so that no read join of notes 129 sec 2-5/7 or 187 sec 1-4 is used:** the
  series shape, the **order** budget (the `Delta`-sum and the inequality (4.2)), the tide
  normalisation, the phase convention, the chart and V4. The one exception is the **p-adic**
  half of the budget, the count `J0+b >= j+loss`, which is read (residual RA, section 4.4);
  V4 is then conditional on it (section 6).
* **Inherited setup, not a proof step:** the inner low-generator cutoff `7p/6` (note 129
  sec 2) that defines which generators are "low"; the linearity estimate that uses it is
  derived in section 4. The level `lN(j+1)` is derived from the budget there too.

## 1. Hamiltonian, Jacobi splitting, multipole expansion

Masses `alpha, gamma` (the binary, `alpha+gamma=1`) and `c` (third body), `K=1+c`, `G=1`.
Put `q=x2-x1`, `u=q'`, `Y=x3-(alpha x1+gamma x2)`, `V=Y'`, `R=|Y|`. In these coordinates

    H = Hi + f B + tides,
    Hi = alpha gamma |u|^2/2 - alpha gamma/|q|,
    f B = (c/K)(|V|^2/2 - K/R) = (c/K)|V|^2/2 - c/R,
    tides = -c alpha/|Y+gamma q| - c gamma/|Y-alpha q| + c/R.

*The kinetic split.* With the centre of mass at rest, substituting the Jacobi velocities into
`sum m_k v_k w_k` gives `alpha gamma u u' + (c/K) V V'` (program
`jacobi_bilinear_form_splits`). Hence `(q,alpha gamma u)` and `(Y,(c/K)V)` are canonical
pairs and the Poisson bracket splits as `{.,.} = {.,.}_i + {.,.}_o`, the first using only
`q,u` and the second only `Y,V`.

*The pair distances.* `x3-x1 = Y+gamma q` and `x3-x2 = Y-alpha q` (program
`jacobi_pair_distances`), so the potential is a function of `q,Y` only.

*The multipole expansion.* Use the generating function
`(1-2xt+t^2)^(-1/2) = sum_L P_L(x) t^L`, which is the definition of the Legendre
polynomials (`P_2=(3x^2-1)/2`, `P_3=(5x^3-3x)/2`). For `X=Y.q/(|q|R)` and `t=|q|/R`,

    1/|Y-x| = R^(-1)(1 - 2X t + t^2)^(-1/2) = sum_L P_L(X) |x|^L / R^(L+1).

Apply this to `x=-gamma q` and `x=alpha q`. Since `P_L(-X)=(-1)^L P_L(X)`,

    -c alpha/|Y+gamma q| - c gamma/|Y-alpha q|
      = -c sum_L [alpha(-gamma)^L + gamma alpha^L] P_L(X) |q|^L / R^(L+1).

Write `M_L = alpha(-gamma)^L + gamma alpha^L`. Then `M_0=1` and `M_1=0` identically
(program `dipole_moment_vanishes`), so the `L=0` term cancels the `+c/R` in `tides` and

    tides = -c sum_{L>=2} M_L P_L(X) |q|^L / R^(L+1).                            (1.1)

Moreover `M_2=alpha gamma` and `M_3=alpha gamma(alpha^2-gamma^2)` (program
`mass_moments_two_three_four`). This derives the tide normalisation from the potential; no
note is read for it.

## 2. Tide normalisation and the fixed scalar D

The inner position `q` runs on the reference unit circle in the plane normal to `k`. Write
`Y = Y1 e1 + Y2 e2 + Y3 k`, with `e1,e2` an orthonormal basis of the outer plane, and
average `q=cos(t)e1+sin(t)e2`. Then `<cos^2>=<sin^2>=1/2`, `<cos sin>=0`, so
`<(Y.q)^2> = (Y1^2+Y2^2)/2`, and the mean of `P_2` over the circle is

    <P_2> = (3 (Y1^2+Y2^2)/(2R^2) - 1)/2 = (R^2 - 3Y3^2)/(4R^2)                  (2.1)

(programs `circle_mean_of_Y_dot_q_squared`, `circle_mean_of_P2`).

Take the `(p+2)`-tide. By Lucas `P_{p+2}(X)=X^p P_2(X)` mod `p` (section 7). On the
circle, with `z=e^(i lambda)` and `g_sigma=(e1 - sigma i e2)/2`, `G_sigma=Y.g_sigma`, we have
`X=(G_+ z+G_- z^(-1))/R`, and in characteristic `p` the `z^(sigma p)` coefficient of
`X^p P_2(X)` is `(G_sigma/R)^p` times the mean of `P_2` (the frequencies `0` and `+-2` of
`P_2` cannot reach `p` with `p>3`). Substitute (2.1) into (1.1) with `L=p+2` and `|q|=1`:

    tide_{sigma,p+2} = -c M_{p+2} G_sigma^p R^(-2p) (R^2-3Y3^2)/(4R^5)
                     = G_sigma^p R^(-2p) ( C_sigma R^(-3) + D Y3^2 R^(-5) ),      (2.2)
    C_sigma = -c M_{p+2}/4,      D = 3c M_{p+2}/4.                               (2.3)

Program `p_plus_two_tide_normalisation` checks (2.2)-(2.3) as a polynomial identity. The
`r=3, L=p` row contributes to the same `R^(-3)` shape, so the total `C_sigma` is unknown;
`D` is fixed by the `(p+2)`-tide alone. By Fermat, on the selected primes
`M_{p+2} = alpha gamma (alpha^2-gamma^2)`, so

    D = 3c alpha gamma (alpha^2-gamma^2)/4,                                       (2.4)

which is nonzero exactly when `alpha != gamma` (program `D_is_the_fixed_nonzero_tide_scalar`).
This derives note 129's `D` and its mean formula without reading them.

## 3. The N1/N2 phase convention and the parabolic chart

Let `e1,e2,k` be an orthonormal basis with `e1,e2` in the outer plane and `k` the binary
normal. Write

    N = N1 e1+N2 e2+n k,   P = P1 e1+P2 e2+l k,   n=k.N, l=k.P,
    g_+ = (e1 - i e2)/2,   g_- = (e1 + i e2)/2,
    A = N.g_+ = (N1-iN2)/2,  C = N.g_- = (N1+iN2)/2,
    J = P.g_+ = (P1-iP2)/2,  D = P.g_- = (P1+iP2)/2.                              (3.1)

The parabolic chart of the zero-energy Kepler orbit is `Y(u)=(1-u^2)N+2uP`,
`R=1+u^2`, `aT=u+u^3/3`; the two time signs are `u` and `-u`. Then

    G(u) = Y(u).g_+ = A(1-u^2)+2Ju,
    F(u) = Y(-u).g_- = C(1-u^2)-2Du,   Y3 = n(1-u^2)+2lu.                        (3.2)

At `u=+-i` (`1-u^2=2`, `Y3=+-2(n+-il)`):

    G(i)=2(A+iJ)=(N1+P2)+i(P1-N2),   G(-i)=2(A-iJ)=(N1-P2)-i(P1+N2),
    F(i)=2(C-iD)=(N1+P2)+i(N2-P1),   F(-i)=2(C+iD)=(N1-P2)+i(N2+P1).             (3.3)

These are `(3.1)-(3.3)` as exact complex algebra (programs `phase_weights_are_conjugate_pairs`,
`chart_values_at_plus_minus_i`). Also

    AD+JC = (N1P1+N2P2)/2.                                                        (3.4)

Indeed `2(AD+JC)=(N1-iN2)(P1+iP2)+(P1-iP2)(N1+iN2) = 2(N1P1+N2P2)`, the imaginary parts
cancelling (program `apsis_cross_term_is_minus_nl_over_two`). At an outer apsis `Y.V=0`, so
`N.P=N1P1+N2P2+nl=0` and `AD+JC=-nl/2`. On exact `U_b` (`N2=0`, `l^2=n^2`) this gives
`A=C=N1/2` and `N.P=0` gives `P1=-nl/N1` (program `u_b_forces_equal_weights_and_P1`).

This derives the phase convention and every chart identity the monodromy leaf uses; the
launch phase and any external phase join are not assumed.

## 4. Grading, budget and level filtration

Let `s=R^(-1/2)`. Give `R` degree `-2`, `Y` degree `-2`, `V` degree `+1`. Then `d/dY`
has degree `+2` and `d/dV` degree `-1`. From `f B = (c/K)V^2/2 - c/R`:

* each outer bracket `B0 = V.d/dY - K Y/R^3 . d/dV` has degree `1+2 = 3`, and its second
  term has degree `-2+6-1 = 3` (program `B0_has_degree_three`); this is the `+3` per `f B`
  bracket;
* a tide of multipole `L` has degree `2(L+1)` from `R^(-L-1)`;
* a Taylor jet `q=q0+s^5 Q` of degree `a` costs `5a`;
* an outer bracket between two tide-holding terms costs `1` each (`d`);
* an inner bracket, a division `delta^(-1)=1/(sigma i p)`, and the mean projection cost
  `0` in `s` (the division costs one `p`).

Hence a row with `r` initial tides of multipole sum `L`, remaining tides `L_j`, `J0` `f B`
brackets, `d` outer brackets and jet cost `a` has

    ord = 2L + 2r + sum_j (2L_j+2) + 3 J0 + d + 5a.                              (4.1)

Write `L=p+Lp`, `J0 = j + loss + x - b` (three definitions: `loss` the p in the initial
component, `b` the number of remaining tides, `x` the excess `f B` brackets), and
`S = sum_j (2L_j-1)`. Since `sum_j(2L_j+2) = 3b+S`,

    ord - (2p+3j) = Delta = 2Lp + 2r + S + 3 loss + 3x + d + 5a.                 (4.2)

With `N(j)=2p+6+3j` this is `ord = N(j)+Delta-6` (program `delta_is_order_minus_N_plus_six`,
with `S` the general surplus). A remaining quadrupole (`L_j=2`) contributes `3` to `Delta`;
a remaining octupole (`L_j=3`) contributes `5`, i.e. surcharge `2`; a remaining `Z_L`
contributes `2L-1` (program `remaining_tide_cost_is_2L_minus_one`).

*The level.* The retained t-degree is `l N(j+1)`, so `Delta <= 9`. Each row at a fixed
`Delta` has row data `(r,b,Lp,a,k,loss,x,d,L_j)` independent of `j`; only
`J0 = j+loss+x-b` depends on `j`.

*Linearity of the low generators.* The inner low-generator cutoff is `7p/6` (carried from
the normal-form setup of note 129; this is the one input the grading takes from it). Two low
generators then have order at least `7p/3`. The retained order is `N(j+1)=2p+9+3j`. If
`p>27+9j` then `7p/3 > 2p+9+3j`, so products of two low generators are beyond the retained
order and the recursion acts linearly (program `two_low_generators_are_beyond_the_retained_order`).

### 4.4 The p-adic integrality count (residual RA)

`J0+b >= j+loss`, equivalently `x>=0`, is the condition that the contribution survives
multiplication by `p^j`. It is note 129 sec 2's count: `j+loss` exceptional divisions each
put one `p` in the denominator, and the f B or tide factors provide the compensating
factors. I re-derive the *order* budget (4.1)-(4.2) but not this p-adic count. It is used
only to take `x>=0` in the census; it does not enter the grading.

## 5. The Neumann recursion and the generating family

Write the partly normalised Hamiltonian as `Hi+Z0+H1`, with `Z0` the frequency-zero part
below the cutoff and `H1` the part to be removed. Let `M` be the mean over the inner angle
and `delta = ad_{Hi}` the inner Kepler derivative (`delta = i` times the frequency on the
reference circle). The sum `chi` of the remaining generators is determined by

    chi = delta^(-1)[ (1-M) H1 + {Z0, chi} ].                                     (5.1)

*Derivation of (5.1) and the sign.* The canonical image of `H` under the flow of `chi` is
`H + {H,chi} + ...`, and `{H,chi} = -delta chi + {Z0,chi} + {H1,chi}`. Setting the
frequency-nonzero part to zero gives (5.1). Before undoing the low generators, the inverse
application to the normal form is

    f J = Z0 + M H1 - {Z0, chi}.                                                  (5.2)

The forward change `-delta chi + {Z0,chi}` equals `-(1-M)H1`, so the high part `H1` becomes
`M H1`; (5.2) is the inverse map, whose `-{Z0,chi}` is the second-order `{M H1,chi}` term
dropped (program `normal_form_forward_and_inverse_signs`). This derives the series shape of
note 129 sec 2; it is not read.

*The Neumann solution.* Iterating (5.1),

    chi = sum_{n>=0} (delta^(-1) ad_{Z0})^n delta^(-1) (1-M) H1.

Since `Z0` has frequency zero, every `delta^(-1)` on the frequency `sigma p` is division by
`sigma i p`. Thus a term of `-{Z0,chi}` is an initial term `T_init` of `H1` at frequency
`sigma p`, then `n_div` divisions, each followed by a `{Z0,.}` bracket (the last one being
the outer `-{Z0,chi}`), then the brackets with the undone low generators.
This is (5.1)-(5.2) iterated; the operation list is: sums, products, inner and outer
brackets, `delta^(-1)`, `M`, the projection to `sigma p`, the Taylor jets, and evaluation.
This is exactly the list V4's hand lemmas S2/S3 need (section 6).

*Uniformity in j.* At a fixed `Delta` the row data are `j`-independent (section 4). Each
increase of `j` by one adds one division and one `f B` bracket, so on the time function it
acts as multiplication by a fixed nonzero constant and one `B0`. Hence the equation at
index `j` is the `j`-th `T`-derivative of one germ `F_Delta(T)`. The chart `aT=u+u^3/3` is
invertible at `u=0` (`dT/du = R/a != 0`), and the germ is rational in `u`; so it is
analytic on a fixed disc and the derivative family is uniform in `j` by Cauchy estimates.
If all derivatives at `T=0` vanish, the germ is identically zero there. This is the
structural uniformity; **assembling the second p-adic digit and the arc variations into
one identity in `(t,T)` is S1/S2.**

*p-integral number field.* The coefficients of the recursion lie in the ring
`Z_(p)[i, alpha,gamma,c, N,P, Q,U, L]` localised at the finitely many nonzero adjoined
algebraic numbers (join 1 of note 129: `nl`, `n^2-l^2`, the squared projection, the tilt
numerator) and at the excluded primes of the Lucas/mass moment reductions. The only
denominators are powers of `2` (Legendre and chart), the adjoined nonzero scalars, and the
exceptional divisions `sigma i p`. This is the "exact recursion over a p-integral number
field"; the program checks the algebra over the rationals, and the p-integrality is the
displayed description of the denominators.

## 6. V4 prerequisites, re-derived over this recursion

V4: with `b=0` and `x=0`, no nonzero term has `d>0`. Its hand lemmas:

* **S1 (outer bracket of V-free functions).** `{F,G}_o = sum_i (dF/dY_i dG/dV_i -
  dF/dV_i dG/dY_i)`; if neither depends on `V`, every summand vanishes (program
  `outer_bracket_of_two_velocity_free_functions_is_zero`).
* **S2 (closure).** The operations of the derived recursion map V-free inputs to V-free
  outputs: sums/products/constants; inner brackets (differentiate only in `q,u`); outer
  brackets of two V-free functions; `delta^(-1)`, `M` and the `sigma p` projection (functions
  of the inner angle with `Y,V` as parameters); the inner chart and Taylor jets; evaluation
  after all differentiation. By induction on the recursion tree, a term built from `Hi` and
  tides alone is V-free.
* **S3 (tide content).** `Hi` depends on the inner action only and `f B` on `Y,V` only, so
  both are killed by `(1-M)`; every generator at positive order holds a tide. Hence the
  tide-free part of `Z0` is exactly `f B`.
* **Counting.** With `J0=Ji+Jz+Jr`, `b=bz+br`, and one `Z0` factor per division holding an
  `f B` or a tide, `Jz+bz>=n_div>=j+loss`, so `x>=Ji`; `x=0` gives `Ji=0` and `Jr+br=0`
  (program `extra_bracket_count_is_at_least_the_fB_leaves_inside_the_initial_term`,
  `x_zero_forces_no_fB_leaf_inside_the_initial_term`). The middle inequality is the p-adic
  integrality count, residual RA; V4 is therefore proved conditional on RA.

With `b=0,x=0`: every `Z0` factor is `f B`; every `d`-node lies inside `T_init`; `Ji=0`
makes `T_init` V-free; by S2 both operands of every `d`-node are V-free; by S1 the node is
zero. This is V4, proved here over sections 1-5, conditional on RA; the V4 leaf's R1-R5 are
no longer read.

## 7. Lucas and the Legendre drop for every odd prime

*Lucas for binomials.* Over `F_p`, `(1+t)^p = 1+t^p`. For `0<=a,k0<p`, `b,k1>=0`,

    C(a+pb, k0+pk1) = C(a,k0) C(b,k1) mod p.                                     (7.1)

*The drop.* Put `N(l,k)=prod_{j=1}^k (l+j)(l-j+1)` and `c(l,k)=N(l,k)/(k!)^2` for all
`l,k>=0` (so `c(l,k)=0` for `k>l`). As polynomials in an integer `x`,
`N(-1-x,k)=N(x,k)`: the `j`-th factor at `-1-x` is `(j-1-x)(-x-j) = (x-j+1)(x+j)`, the
`j`-th factor at `x`. For `0<=l<=p-1`, `l=p-1-m` is congruent to `-1-m` mod `p`, so
`N(l,k)=N(m,k) mod p`; for `k<p`, `k!^2` is a unit in `Z_(p)`, so `c(l,k)=c(m,k) mod p`
for `k<p`. Hence, with `P_L(X)=sum_k c(L,k) y^k`, `y=(X-1)/2`,

    P_l = P_(p-1-l) mod p,   0 <= l <= p-1.                                       (7.2)

The sign is `+1` only: if `-P_m=P_m` then `2P_m=0`, false for odd `p` and `P_m` nonzero;
`P_m` is nonzero because its leading coefficient `C(2m,m)` is not divisible by `p` when
`2m<p`.

*Lucas for P.* Put `W=1-2Xt+t^2` and `F(t)=W^(-1/2)=sum_n P_n(X) t^n`. Mod `p`,
`W^p = W(X^p,t^p)`, so `W^(p/2) = (W^p)^(1/2) = (W(X^p,t^p))^(1/2) = 1 + O(t^p)`: the
constant term is `1` and every other term has `t`-degree a multiple of `p`. Hence
`W^((p-1)/2) = W^(-1/2) W^(p/2) = F(t) (1+O(t^p))`, so its coefficient of `t^m` is `P_m`
for `0 <= m < p`. Also `W^(-p/2) = (W^p)^(-1/2) = (W(X^p,t^p))^(-1/2) = sum_k P_k(X^p) t^(pk)`.
In the product `W^((p-1)/2) W^(-p/2) = F(t)`, the coefficient of `t^(p+m)` with `0<=m<p`
receives only `k=1` from the second factor (since `p+m-pk` must lie in `[0,p-1]`), so it is
`P_m . P_1(X^p) = X^p P_m`:

    P_(p+m) = X^p P_m mod p,   0 <= m < p.                                        (7.3)

The program checks (7.1) for `p=3,5,7,11`, and (7.2) for `p<=23`; (7.2)-(7.3) for every
odd prime are the hand proofs above.

## 8. The row census through Delta <= 9, without an even-tide exclusion

### 8.1 The counting rules

Rows are `(Delta; r,b,Lp,a,k,loss,x,d; remaining multipoles L_j)`. Rule R1 is the order
formula (4.2); the remaining rules are:

* **R2 (frequency).** `Lp+k >= 0` and `k <= b+a`. A tide of multipole `L_i` has frequencies
  of parity `L_i`; a circle form of degree `L+k` below `p` has no frequency `p`.
* **R3 (parity).** `Lp + k_e` is even, `k_e` the eccentricity part of the internal jet.
* **R4 (even/odd remaining tide).** A mean tide `Z_L` satisfies `Z_L(-e)=(-1)^L Z_L(e)`:
  `e -> -e` is a half turn of the orbit, `q -> -q`, `P_L(-X)=(-1)^L P_L(X)`. So an even
  remaining tide is even in `e`: its inner bracket at `e=0` is first order and its
  contribution goes through the outer bracket (`d>0`); an odd remaining tide is odd: its
  outer part vanishes at `e=0` (`d=0`) and it acts through the inner bracket on one
  eccentricity jet (`k_e=1` per odd tide).
* **R5 (loss).** `loss>=1` for `r=1, Lp<=0` (Fermat `M_p=0` and the drop) and for `r=2,
  Lp=0` (one multipole in `((p-1)/2,p)`, the drop); otherwise `loss>=0`. `loss` counts
  further p's in the coefficient and is free above its lower bound.
* **R6 (V4).** `d>0` requires `b>0` or `x>0`.
* **R7 (a).** `a>=2` costs `10>9`. For `a=1`, saturation gives `Lp=-1`, `k_e=1`, `b=0`.

### 8.2 What the surplus multipoles admit at Delta <= 9

A remaining `Z3` costs `5`; `Z4` costs `7`; `Z5` costs `9`; two `Z3` cost `10`.

* `Z4` (even): it needs `d>=1` to contribute (R4). The cheapest admissible configuration is
  `Lp=-1, r=2, d=1`: `Delta = -2+4+7+1 = 10 > 9`. (With `r=1` and `Lp<=0`, R5 forces
  `loss>=1`, adding `3`; with `Lp>=0` it is at least `0+4+7+1 = 12`.) So no `Z4` at
  `Delta<=9`.
* `Z5` (odd): it costs `9`, acts with `k_e=1` and `d=0` (R4), and `Lp=-1` is the parity
  boundary. With `r=2`, `Delta = -2+4+9 = 11`; with `r=1`, R5 forces `loss>=1`, giving
  `-2+2+9+3 = 12`; with `Lp>=1` it is larger. So no `Z5`.
* `Z3`: at most one (two cost `>=10`), and it supplies `k_e=1`. This is the octupole family.

So the admissible remaining multipoles are: any number of `Z2` (even, outer brackets or
`k_e=0`), or exactly one `Z3`. This is the content of "no even-tide exclusion": the
`Z2`-only restriction is replaced by the general cost/parity analysis, and the odd `Z3` is
included.

### 8.3 The census

`EVEN`: `Z2` remaining tides, `a=0`, `k_e=0`, `Lp` even, `Lp>=0`. `OCT`: one `Z3`,
`a=0`, `k_e=1`, `Lp` odd, `Lp>=-1`, `d=0`. `APOS`: `a=1`, `b=0`. `TILT`: `k_t=1` at
`Lp=2` with a mean `Z2`, cost `0` (its normal dependence), `d=0` at `Delta=9`.

Rows are listed as tuples, and each column header gives the tuple order. `EVEN` rows are
`(r,b,Lp,loss,x,d)`; `OCT` rows are `(r,b,Lp,k,loss,x,d)` with `k=1`; `APOS` rows are
`(r,Lp,a,k,loss)` with `a=k=1`; `TILT` rows are `(r,b,Lp,k_e,k_t,loss,x,d)` with
`k_e=0,k_t=1`.

| Delta | even rows | octupole rows | a>0 | tilt |
|---|---|---|---|---|
| 5 | (1,0,0,1,0,0) | - | - | - |
| 6 | (1,0,2,0,0,0), (3,0,0,0,0,0) | - | - | - |
| 7 | (2,0,0,1,0,0) | (2,1,-1,1,0,0,0) | (2,-1,1,1,0) | - |
| 8 | (1,0,0,1,1,0), (1,0,0,2,0,0), (1,1,0,1,0,0), (2,0,2,0,0,0), (4,0,0,0,0,0) | (1,1,-1,1,1,0,0) | (1,-1,1,1,1) | - |
| 9 | (1,0,2,0,1,0), (1,0,2,1,0,0), (1,1,0,1,0,1), (1,1,2,0,0,0), (3,0,0,0,1,0), (3,0,0,1,0,0), (3,1,0,0,0,0) | (1,1,1,1,0,0,0), (3,1,-1,1,0,0,0) | - | (1,1,2,0,1,0,0,0) |

The program builds these sets (`even_rows`, `octupole_rows`, `positive_a_rows`,
`tilt_rows`) and asserts the counts `1,2,1,5,7` (even), `0,0,1,1,2` (octupole),
`0,0,1,1,0` (a>0), `0,0,0,0,1` (tilt). The even and octupole tables reproduce exactly the
`EVEN` and `OCT` tables of the second-pass leaves at `Delta<=9`; the a>0 rows are rows one
and two of note 129 sec 7, now with the shapes derived in section 8.4.

These are the *admissible* rows, not the live set: whether a row's scalar is fixed nonzero,
unknown, or zero is a separate question (the second-pass leaves answer it for several rows).

### 8.4 The a>0 row shapes

At `a=1` the saturation `L+k=p` gives the angular `G_sigma^L/R^L`. For `r` tides of total
multipole `L` on the circle, the product of (1.1) is `G_sigma^L R^(-(2L+r))`. Extracting
`G_sigma^p R^(-2p)` leaves
`G_sigma^(-a) R^(2a-r)` with `a=p-L`. For `r=2` this is `R^(2a-2)/G_sigma^a = A_a`; for
`r=1` it is `R^(2a-1)/G_sigma^a`, and the extra `-B0` is absorbed into the coefficient,
giving `B_a = B0(R^(2a-1)/G_sigma^a)`. At `a=1`: `A_1=1/G_sigma` (`Delta=7`, row two) and
`B_1=B0(R/G_sigma)` (`Delta=8`, row one). This derives the `a>0` shapes needed at `Delta=7,8`
from (1.1); it is hand algebra, and the program only tags the rows, it does not check the
shapes.

## 9. What is not shown

Named `sorry`s (in the program and here):

* **S1 `analytic_assembly_of_the_j_family`.** Assemble the rows at a fixed `Delta` into one
  analytic germ in `T` on a fixed disc, uniformly in `j`, and continue it along the arc.
  Section 5 derives the derivative-family structure; the assembly, the arc variations and
  the uniform constants are not written out.
* **S2 `second_digit_term_classification`.** Classify every term of the second p-adic digit
  at order `N(j+1)` (rational, leading logarithm, single time-convolution, arc variation).
  Only the first-digit row universe is derived here.
* **S3 `lift_k5_to_characteristic_zero`.** Lift the second-digit mod-p system to
  characteristic zero and show one solution serves every `j`.
* **S4 `tilt_row_pole_order`.** The pole order at `u=+-i` of the `Delta=9` tilt row and its
  `Delta=10` companion.

Residuals (distinct from the census rules R1-R7):

* **RA.** The p-adic integrality count `J0+b>=j+loss` (section 4.4) is not re-derived. This is
  the p-adic half of note 129 sec 2's budget; the order half, the inequality (4.2), is
  re-derived in section 4. RA is used only to take `x>=0` in the census and to conclude
  `x=0 => Ji=0` in V4 (section 6), so V4 is conditional on it.
* **RB.** The census death rules R2-R7 rest on the hand loss bounds, the frequency bound,
  and the even/odd dichotomy, and one raw input of the cut-off theory (`7p/6`) is taken
  from note 129 sec 2 (section 0). The exact live subset at `Delta<=9` is not determined
  here; the admissible universe reproduces the established second-pass tables.
* **RC.** The complete series over all `j` is not constructed; only the exact finite
  recursion and its structural derivative family are. "Uniformly in j" is shown for the
  row classes and the analytic germs, not for the assembled identity.
* **RD.** The Legendre polynomials are used through their standard generating function; the
  notes' `P_L` is the same object. This is a definition, not a quoted theorem, but it is a
  hand identification.

## 10. Checks

    uv run chemlean three_bodies/leaves/h4-k9-uc-recursion-foundations.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-recursion-foundations.chem.py

The first reports "not finished (15 assertions, 34 theorems; resting 4 on sorry, 17 on
assumptions)" and no false claim; the second lists S1 to S4. The program is clean under
`uv run ruff check` and `uv run ruff format --check`. The full test suite and `--sorries`
on `general_theorem.chem.py` are not run here; they belong to the final judge.
No float run; the program is exact integer and rational arithmetic.