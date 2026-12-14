# h4-herman-section-shell-pairing: the longitude derivative comes from energy alone

**Status: Dpair proved conditionally on SC1--SC3 and R1--R3; not strictly closed.**
The section-chart estimates remain open analytic joins. The exact averaged section cannot in general be chosen with
`d_lambda W=0`. On the truncated normal form it is longitude-free. On the exact
averaged section its longitude derivative is nonzero precisely when the energy
remainder has a nonzero longitude derivative. That derivative is arbitrarily
high order. With the fixed chart costs stated below, this proves
`|Q|<2*pi*p^2` uniformly on `|r|<=0.51`. The return-map estimates R1--R3 alone
do not supply the section-constraint estimate.

`strict_closed: false`

## Sources actually read, and joins by reading

Read in this worktree:

* [h4-herman-density](h4-herman-density.md), all, especially its exact formula
  (4) and Dpair;
* [h43-herman-normal-form](h43-herman-normal-form.md), all, including R1--R3;
* [h42-area-density-and-crossing](h42-area-density-and-crossing.md), all,
  including its constraint calculation and J1--J7;
* [h4-k2-graph-invariant-density](h4-k2-graph-invariant-density.md), all;
* [note 183](../notes/183-b-polar-torque.md), sections 1--2; and
* [note 184](../notes/184-b-polar-band.md), sections 3--5.

No external source or float computation is used. Note 183 supplies the
longitude-free averaged terms and the arbitrarily high-order longitude-dependent
remainder. Note 184 supplies the explicit section coordinates, the regular
energy solve, and the invariant graph construction. The six-constraint graph
formulation and its fixed inverse-power costs are read from h42 and h4-k2; they
are not machine-checked. In particular, this is a hand proof conditional on
those analytic joins, not strict closure of the physical claim.

## 1. The actual section equations

Fix `d>0`. All constants below may depend on `d`; `p` tends to zero. On the
working band use the averaged coordinates

    (I,l,w),    I=1+p^2 t,    l=2 pi lambda,
    Omega=dI^dl+Omega_w,

with `w` ten-dimensional. After fixing angular momentum and energy, quotienting
by the angular-momentum rotation, and imposing the two slice conditions, the
section is cut by six constraints. Write them as

    calF(I,l,w)=(F^0(I,w), H'(I,l,w)-E)=0,

where `F^0` has five components. The five components comprise the three
angular-momentum constraints and the two slice constraints. They do not depend
on `l`. The averaged energy has the form

    H'(I,l,w)=H_0(I,w)+R(I,l,w),                         (1)

where `H_0` contains every longitude-free term, including the `p^12 D` term of
note 183 (1), and `R` is the remainder after averaging.

On a neighbourhood of the compact working band, retain `z` as four complementary
`w`-coordinates and solve the other six as `W(t,lambda,z)`. Thus `W` consists of those six solved
coordinates together with the four retained coordinates `z`.

The section-chart hypotheses needed for this solve are as follows.

* **SC1 (regularity and fixed cost).** The six-by-six block `calF_{w\setminus z}` is
  invertible on the working band. There is a fixed finite `c>=0` such that,
  uniformly there,

      ||calF_{w\setminus z}^(-1)|| <= C_F p^(-c),
      ||d_t W||+||D_z W|| <= C_W p^(-c),
      ||Omega_w|| <= C_Omega p^(-c).                    (2)

  The norm of `Omega_w` is its bilinear-form norm in these coordinates. One may
  enlarge `c` so that the same exponent serves all three bounds.
* **SC2 (energy remainder).** For every prescribed finite `N_a`, after choosing
  the averaging order sufficiently high,

      |d_l R| <= C_R p^(N_a)                              (3)

  on the working band. This is the differentiated remainder assertion of note
  183 section 1; all other terms in (1) have zero `l`-derivative.
* **SC3 (order independence).** The exponent `c` in SC1 does not grow with the
  chosen averaging order `N_a` or graph order `J_g` below.

SC1--SC3 are the section content of h42's J1, J2, J4 and J7. Note 184 section 3
checks the main energy transversality: energy recovers the outer eccentricity
length, and the derivative of `rho B` with respect to that length tends to
`rho K |A|`, which is nonzero on the band. It also states that returning to the
section coordinates costs only fixed powers. The complete uniform six-by-six
inverse estimate in (2) remains a read chart join.

For the graph, use R3 of h43:

    ||h-z_*||_{C^5(lambda,t)} <= C_(J_g) p^(J_g)           (4)

for every prescribed `J_g`, with `z_*(t)` smooth and having bounded derivatives.
Thus `d_t h` is bounded independently of `p`, while

    |d_lambda h| <= C_(J_g) p^(J_g).                        (5)

Finally, R1--R3 and the twist argument of h43 give the inverse
`t=T(lambda,r)`, with the whole closed cylinder `|r|<=0.51` contained in
`3d<t<4d`. Consequently every uniform section and graph bound above applies on
that entire cylinder.

## 2. Why the exact shell is not longitude-free

Differentiate the constraint identity at fixed `(t,z)`:

    0=2 pi calF_l+calF_{w\setminus z} d_lambda W.

By (1) and the longitude independence of `F^0`,

    calF_l=(0,...,0,R_l),
    d_lambda W=-2 pi calF_{w\setminus z}^(-1)(0,...,0,R_l).             (6)

Equivalently the last entry can be written as `R_lambda`, since
`R_lambda=2 pi R_l`. This gives two conclusions.

First, on the **truncated** normal form, where `R=0`, every constraint is
longitude-free and hence `d_lambda W=0`. This is a genuine property of the
model section, not an extra smallness assertion about the graph.

Second, on the **exact averaged** section, invertibility of `calF_{w\setminus z}` makes

    d_lambda W=0  on S   if and only if   R_l=0  on S.      (7)

Thus one cannot set the shell derivative to zero while retaining the same fixed
energy and slice constraints unless the actual averaging remainder is
longitude-free on the section. No such identity is asserted or derived in notes
183--184. Changing the slice or leaving the fixed energy level to force it would
change the return-map problem and is not justified by the existing data.

Nevertheless (6) is exactly the estimate needed. By SC1--SC2,

    |d_lambda W| <= 2 pi C_F C_R p^(N_a-c).                 (8)

The shell is therefore not generally longitude-free, but its longitude tangent
is arbitrarily high order up to the fixed chart loss `p^(-c)`.

## 3. The full pairing, including the graph

On `M={z=h(lambda,t)}` put

    v_t=d_t W+D_z W.d_t h,
    v_lambda=d_lambda W+D_z W.d_lambda h,
    Q=Omega_w(v_t,v_lambda).                               (9)

All functions of `W` are evaluated at `(t,lambda,h(lambda,t))`. Expansion of (9)
gives the four different terms

    Q=Omega_w(d_t W,d_lambda W)
      +Omega_w(d_t W,D_z W.d_lambda h)
      +Omega_w(D_z W.d_t h,d_lambda W)
      +Omega_w(D_z W.d_t h,D_z W.d_lambda h).             (10)

There is no second copy of the shell term. Equation (10) is just bilinearity
applied to the two complete tangent vectors.

Use (2), (5), (8), and boundedness of `d_t h`. After absorbing the fixed
dimension, the frame constants, and the bound for `d_t h` into `C_*`, this gives

    |Q| <= C_* (p^(N_a-3c)+p^(J_g-3c))                      (11)

uniformly on the working band. The orders are obtained as follows:

* the first and third terms of (10) are `O(p^(N_a-3c))`;
* the second and fourth terms are `O(p^(J_g-3c))`.

The third and fourth terms use the stronger consequence of R3 that `d_t h` is
bounded. If one assumes only h42's weaker `|d_t h|<=C p^(-c)`, the same argument
instead gives

    |Q| <= C_* (p^(N_a-4c)+p^(J_g-4c)).                     (12)

Either estimate is sufficient; (11) is the sharper one under the stated R3.

## 4. Dpair on the whole required cylinder

Choose finite integers

    N_a,J_g >= 3c+3.                                       (13)

This is permitted by SC2 and (4), and SC3 keeps `c` fixed while these orders are
chosen. Then (11) yields a constant `C_d` such that, for all small `p`,

    |Q(lambda,t)| <= C_d p^3                                (14)

throughout the working band. Composition with `T` preserves the uniform bound,
so

    |Q(lambda,T(lambda,r))| <= C_d p^3
    for every lambda in R/Z and |r|<=0.51.                  (15)

If `C_d>0`, choose `0<p<min(1,pi/C_d)`, in addition to all previous thresholds.
Then

    |Q| <= C_d p^3 <= pi p^2 < 2 pi p^2.                    (16)

This is Dpair with `epsilon=1/2`. More generally, before specializing (13), the
exact sufficient order condition from (11) is

    N_a>3c+2,    J_g>3c+2,                                (17)

which gives `Q=o(p^2)`. Under the weaker bound (12), replace `3c` by `4c` in
(13) and (17).

The estimate is on the fixed cylinder `|r|<=0.51`, not on a neighbourhood
selected after Herman's theorem returns an invariant curve. No derivative
smallness of `Q` is used.

## 5. Exact remaining analytic input and obstruction

Relative to the explicit hypotheses SC1--SC3 and R1--R3, Dpair is proved. The
part not supplied by R1--R3 themselves is now precisely visible:

1. the section constraints other than energy must be longitude-independent;
2. the energy remainder must satisfy (3) at arbitrarily high prescribed order;
3. the six-constraint solve must have the uniform estimate (2); and
4. the chart cost `c` must be independent of the chosen averaging and graph
   orders.

Item 2 is the differentiated averaged-energy statement of note 183 section 1. Item 1 uses the
fixed-`L`, quotient, and two slice identifications in note 184 section 3 together with the explicit
six-constraint list in h4-k2 section 4. Those are identified read joins, not a proof of SC1/SC3.
R3 is also a read graph join, not a verified output of notes 183--184 or h43. Items 3--4 are the
remaining section-chart analytic joins. Note 184 describes the regular energy solve and asserts
fixed coordinate costs, but does not give a complete quantitative derivation of every entry of the
six-by-six inverse.
Accordingly this leaf does not claim strict closure.

The precise obstruction if only an order-dependent cost `c_(N_a,J_g)` is known
is the replacement of (11) by

    |Q| <= C (p^(N_a-3 c_(N_a,J_g))
              +p^(J_g-3 c_(N_a,J_g))).                     (18)

If the exponents do not exceed `2`, this estimate does not imply `Q=o(p^2)`;
the return-map normal form and graph smallness do not repair that chart loss.
Likewise, without (6) or an equivalent direct bound on `Omega_w` applied to the
full vectors in (9), no return-map error bound determines the shell pairing.
These are failures of the available estimates, not counterexamples to the
physical density.

Thus the useful correction to the previous reduction is not to seek
`d_lambda W=0` for the exact averaged shell. It is to derive (6) and verify the
fixed-cost inverse estimate SC1/SC3. Once those section joins are accepted, the
Dpair estimate itself follows with explicit orders and on the entire target
strip.
