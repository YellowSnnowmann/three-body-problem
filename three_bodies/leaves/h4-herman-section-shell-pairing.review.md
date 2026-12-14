# Independent review: h4-herman-section-shell-pairing

`strict_closed: false`

**Verdict: sound-with-fixes.** The calculus, tangent-vector composition,
exponent count, and passage to `|r|<=0.51` are correct. In particular, the
leaf proves Dpair **conditionally** on SC1--SC3 and R1--R3. It does not prove
those hypotheses from notes 183--184, and therefore does not give an
unconditional proof of Dpair for the physical section. The required fixes are
to make that conditional status unmistakable in the opening and to correct the
source attribution in section 5. No numerical or algebraic exponent in the
argument needs changing.

## 1. Derivative of the section shell

At fixed `(t,z)`, differentiation of `calF(t,lambda,W)=0` gives

    0 = 2 pi calF_l + calF_{w\setminus z} d_lambda W.

Here `calF_{w\setminus z}` denotes the selected six-by-six block; the full
derivative with respect to all ten `w` coordinates is not square. With only
the energy constraint longitude-dependent, this yields

    d_lambda W = -2 pi calF_{w\setminus z}^{-1}(0,...,0,R_l).

The minus sign and the factor `2 pi` are both correct. Equivalently the input
vector is `(0,...,0,R_lambda)`. Since the block is invertible,
`d_lambda W=0` on the section exactly when `R_l=0` there. On the truncated
model `R=0`, uniqueness of the local implicit solve makes `W`
longitude-independent, so its partial lambda derivative is zero. The exact
averaged shell is not asserted to be longitude-free. This corrects, rather
than repeats, the unsupported exact-shell claim.

The resulting absolute-value estimate is

    |d_lambda W| <= 2 pi C_F C_R p^(N_a-c).

Note 183 section 1 supports arbitrary finite-order remainder bounds with a
preassigned finite number of derivatives, on its working smaller domain. It
does not by itself prove the inverse or graph bounds.

## 2. Pairing and graph-error composition

The two graph tangent vectors are correctly written as

    v_t = d_t W + D_z W.d_t h,
    v_lambda = d_lambda W + D_z W.d_lambda h.

The first `d_lambda W` is the ambient-shell partial derivative at fixed
`(t,z)`; it is not the total lambda derivative along `z=h`. The second display
is precisely the total graph derivative. The leaf keeps this distinction
correctly, and evaluates the shell derivatives at `(t,lambda,h(lambda,t))`.

Bilinear expansion of `Omega_w(v_t,v_lambda)` gives exactly the four terms in
(10). There is no additional shell-pairing term and no sign error. This also
matches the exact formula in h4-herman-density and the corrected formula
(2.3) of h4-k2-graph-invariant-density.

R3 gives both consequences used here: `d_t z_*` is bounded, so `d_t h` is
bounded for small `p`, and the `C^5(lambda,t)` graph estimate bounds
`d_lambda h` by `C_(J_g)p^(J_g)`. The four terms therefore have the following
orders, respectively:

    N_a-3c,   J_g-3c,   N_a-3c,   J_g-3c.

For example, the last term has one factor `p^(-c)` from `Omega_w`, two from
the two copies of `D_z W`, and `p^(J_g)` from `d_lambda h`; bounded `d_t h`
adds no loss. Thus (11) is correct. Under the weaker h42 assumption
`d_t h=O(p^(-c))`, only the third and fourth terms lose one further power,
so the cruder bound (12) is also correct.

The choice `N_a,J_g>=3c+3` gives `|Q|<=C_d p^3` for `0<p<1`.
Choosing additionally `p<pi/C_d` gives `|Q|<pi p^2`, which is Dpair with
`epsilon=1/2`. The weaker sufficient conditions in (17) correctly give
`Q=o(p^2)`. Constants may depend on the orders after those orders have been
fixed; this does not impair the subsequent choice of a smaller `p`.

## 3. Uniformity, inverse size, and domain

The argument needs the six-by-six inverse bound and the `d_t W`, `D_z W`
bounds uniformly on the whole ambient working band, not merely at the
regular energy solve. SC1 assumes exactly that. Note 184 section 3 proves or
asserts only the main energy transversality and qualitative fixed-power
coordinate costs in its hand construction. It does not quantitatively derive
the complete six-by-six inverse estimate. The leaf correctly identifies this
as a chart join later in the text.

Likewise, h42's J1/J4/J7 and h4-k2's CH-lambda/FT discussion do not discharge
SC1--SC3: h42 explicitly reads them as joins, while h4-k2 labels its stronger
section input open. h4-k2's Darboux observation could remove the separate
`Omega_w` inverse-power cost by taking constant coefficients, but retaining
that cost is conservative and causes no error.

There is no hidden order dependence in the conditional argument. SC3 fixes
the exponent `c`; `C_F,C_W,C_Omega,C_R,C_(J_g)` and hence `C_d` may depend on
`N_a,J_g`, but are fixed constants with respect to `p` once sufficiently large
orders are selected. Requiring all those coefficients themselves to be
independent of the orders would be unnecessary for this fixed-`d` Dpair proof.
No `d`-uniform conclusion follows or is claimed.

Finally, h43 places all of `|r|<=2` in `3d<t<4d`, inside the working band.
Consequently `T(lambda,r)` for `|r|<=0.51` stays in the region where the
uniform estimate for `Q` holds. Composition with `T` preserves this `C^0`
bound without any inverse-size factor. The whole closed required cylinder is
covered, and no output-dependent neighbourhood or derivative estimate for
`Q` is used.

## 4. Exact corrections required in the leaf

1. **Opening, lines 3--4.** Replace “Dpair proved from explicit
   section-constraint and graph joins” by “Dpair proved conditionally on the
   explicit hypotheses SC1--SC3 and R1--R3; the section-chart estimates remain
   open analytic joins.” The present wording is defensible only after reading
   section 5, but can be mistaken for a proof from the cited notes.

2. **Section 5, lines 223--224.** Replace “Items 1--2 come directly from the
   form of canonical averaging in note 183” with the following precise
   attribution: item 2 is the differentiated averaged-energy statement of note
   183 section 1; item 1 uses the fixed-`L`, quotient, and two slice
   identifications in note 184 section 3 together with the explicit
   six-constraint list in h4-k2 section 4. Those are identified read joins,
   not a proof of SC1/SC3. R3 is also a read graph join, not a verified output
   of notes 183--184 or h43.

3. **SC1 notation, lines 65--70.** For formal precision, rename the invertible
   block `calF_{w\setminus z}` and say that `W` consists of the six solved
   coordinates together with the four retained coordinates `z`. This removes
   the only ambient/graph notation ambiguity; it does not alter any estimate.

With these qualifications, the leaf's stated result is the right conditional
closure of Dpair. The remaining physical obstruction is exactly the validity
of the section/chart and graph hypotheses, not the pairing calculation.
