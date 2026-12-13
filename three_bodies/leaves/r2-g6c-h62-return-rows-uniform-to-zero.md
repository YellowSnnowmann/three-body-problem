# r2-g6c: the divided return rows are uniform down to t = 0 (serves H62)

Serves H62 of [LEAF_B.md](../../LEAF_B.md). Kind: new-math.
Program: [r2-g6c-h62-return-rows-uniform-to-zero.chem.py](r2-g6c-h62-return-rows-uniform-to-zero.chem.py)
(18 theorems, 3 named `sorry`, no failure).

**Status: proved-conditional.** The lemma is true once its range and
its scope are stated. The one hand join named in the task (the lower
limit of primitives at theta = pi) is **proved** here, not just argued
(section 4). What remains is three named steps that are read or
textbook (section 8). Nothing is false. Two points of the statement
need correcting, and one thing that does **not** stay bounded at
t = 0 must be named so that nobody uses the lemma for it (section 6).

## Sources and joins by reading

| Source | Status |
|---|---|
| Note 185 s.3 (the lemma's text), s.2 (chart, eq (1)) | **read** |
| Note 183 s.2 (frame, rows (2)), s.3 (drift of C, eq (3), (4)), s.4 (eq (5)) | **read**; the algebra of (4) and (5) is **not re-derived** here |
| Note 184 s.3 (chart, rows, gaps, the T = t/p^12 scaling) | **read** (the part quoted in the task); not re-checked line by line |
| Sibling leaves [perturbation-rates-xi3](r2-g6c-h62-perturbation-rates-xi3.md) (first 70 lines), [angular-root-to-apocentre](r2-g6c-h62-angular-root-to-apocentre.md) (whole), [h24-lambda-assembly-and-saddle](h24-lambda-assembly-and-saddle.md) (first 160 lines) | **read**; used as stated, they are themselves conditional |
| ODE differentiability, Gronwall, implicit function theorem | textbook, not looked up, hypotheses checked below |
| Note 52, 89, 95, 100, 101, 104, 105 | **not read** for this leaf. Nothing rests on them beyond what the notes above quote |

Joins no program checks:

- **S (structure).** With `F` omitted the slow equations in theta have
  a right side that is `C^k` on the closed set
  `S^1 x Z x [0, t1]` (theta mod 2 pi, slow vector `z`, `t`), with a
  Taylor expansion in `p` whose coefficients are `C^k` on that set. Its
  entries are polynomials in `W, x, y, X, Y1, e0(t)` times smooth
  factors (`q0`, `l`, `1/(1-Omega)`). This is notes 183 s.2 to s.4
  and 185 s.3, via the sibling leaves. Read, not re-derived.
- **HU.** The `p^12 xi^3` part of `U` is `p^12 xi^3 u` with `u` bounded
  in `C^k`, including `xi = 0` and the `zeta` slot. Owned by leaf H61.
- **J-Lambda.** `Lambda = (15 - 35 nu + w^2)/32 >= 25/128`, and the slow
  derivative along the fast graph is `Lambda |A|^2`. Leaf h24, itself
  conditional.
- **J-iter.** The `C` and `phi` row cancellations need `g0` to see only
  `O(p^4)` variations (section 3). Read from note 183, not re-derived.
- **J-theta.** `dtheta/dchi = 1 - Omega = 1 + O(p^4)` and bounded, so
  theta is a good independent variable through `xi = 0`.

A float run was not used anywhere. Every number below is exact.

## 1. What is claimed, made precise

Write `F` omitted, `0 <= t <= t1` (small), `0 < p <= p0`, `z` in a
compact set `Z`, section at `theta = theta0` with `theta0 = 0`
(alignment) or `pi` (opposition). Rows of note 183 (2) / note 184 s.3:
the first two components of the increment over one turn
(`theta0 -> theta0 + 2 pi`) divided by `Delta = 2 pi a0 p^3`, the last
two divided by `Delta p^2` (with `C` row divided by `Delta p^4`, see
section 3).

**Claim (corrected).**

1. The rows `R_p(z, t)` are `C^k` on `Z x [0, t1]`, and
   `R_p = R_0 + p R_1` with `R_0` the explicit circle-mean row of
   notes 183 (2), (4), (5) and `|R_1|_{C^k}` bounded **independently of
   p and of t in [0, t1]**.
2. The `p^12 xi^3` part of `U` changes `b, C` by `O(p^9)` and `A` by
   `O(p^10)` per turn, and this is `O(p^2)` or smaller in every
   divided row (section 3).
3. For `p` small the zero `z_*(t)` of the rows exists, is unique in a
   fixed ball `|z - z_0| <= eta` with `eta` independent of `t` and `p`,
   and is `C^{k-1}` in `t` on `[0, t1]` (one sided at 0).
4. The two pairs of multipliers are `1 +- Delta (sqrt 6 + O(p))` and
   `1 +- Delta p^2 (sqrt(Lambda) e + O(p))`, with `e` in `[3/4, 1]`;
   the gaps are bounded below uniformly in `t`.

Corrections to the statement as worded:

- **(a) Range.** `t >= 0`. For `t < 0` the point `W = 0` lies on the
  circle and the orbit is hyperbolic. "Down to t = 0" is a one sided
  statement. (Same as in the angular-root leaf, section 8.)
- **(b) Order of the `C` row.** The statement lists `dC/dchi = O(p^3)`.
  That is the pointwise rate. The row is `p^4` per unit `Delta`, so
  four powers of `p` cancel by the zero frozen mean of `x y W`. The
  cancellation is needed **with all derivatives in `z` and `t`**. The
  same holds for `A`: its pointwise rate is `nu p^4 (F, G)`, not
  `O(p^5)`, and the `phi` row needs the zero means of `F, G`. The
  statement is silent on both. They are shown in sections 3 and 4.
- **(c) Scope.** Only the rows (the `z` part). The inner-longitude
  part of the return map is **not** uniform at `t = 0` (section 6).

## 2. Why nothing degrades as t goes to 0

The task says the integrands "use only W, q0, the spin frame, and e
bounded from zero". This is right, and it is the whole mechanism. The
proof that the constants do not degrade is a compactness argument. It
has three parts.

**(i) The domain is compact and the variable is theta.** The rows
integrate over `theta` in a fixed interval `[theta0, theta0 + 2 pi]`
and `dtheta/dchi = 1 + O(p^4)` (J-theta). The interval does not depend
on `t`. (Integration in physical time would depend on `t`; the note
says "there is no estimate here by elapsed physical time".)

**(ii) No negative power of `xi` or `W` enters.** Per unit chi the
perturbation rates are `xi` times a negative power of `p` (leaf
perturbation-rates, section 0), for every multipole: the quadrupole is
`p^6 xi^3`, the octupole `p^8 xi^4`, and everything else smaller in
`xi`-order, never lower than `xi^3`. So the right side in theta is a
polynomial in `W = q0 xi` with bounded coefficients. The chi rate
`p^3 xi^2` cancels two powers of `xi` and no more.

**(iii) The only place `t` enters is `e0(t)`.** From (3), `e` is the
smooth root near `e0 = sqrt(1 - 2x)`, `x = q0 D(t)/(rho K)`, and
`D(t) = t (I + I_inf)/(2 I^2 I_inf^2)` is smooth in `t` through 0.
At `x = 0`, `e0 = 1` is regular: `d e0/dx = -1/e0` and `e0 >= 7/8` give
`|d e0/dx| <= 8/7` (program: `e0_is_regular_in_x_near_zero`). The root
`e` is `C^k` in `(t, psi, phi, z)` through `t = 0, psi = pi` with
bounds independent of `p` (angular-root leaf, section 3: the factor
`W^3` is a polynomial in `e, cos psi`, so `G` is smooth where `W = 0`).

Hence the right side in theta is `C^k` on the **closed** set
`S^1 x Z x [0, t1]` with `C^k` Taylor coefficients in `p` (hypothesis S).
Every constant below is a sup norm of finitely many derivatives of
those coefficients on this compact set. A compact set does not know
about `t -> 0`. The constants therefore cannot degrade.

What *would* break the argument, and does not occur: a factor
`1/W`, a factor `1/xi`, a theta-interval whose length depends on `t`,
or a chart singular at `e = 1`. For the last: `X = e cos phi`,
`Y1 = e sin phi` are Cartesian, and `e` itself is a smooth function
of `(t, psi, phi, z)`; the divided rows have the single slow angle
`phi` and the parameter `t`.

## 3. The cost of the p^12 xi^3 part, row by row

Per unit chi the rates of the `M xi^3` part (`M = p^12`) divided by
`dchi/dtime = sqrt(K q0) p^3 xi^2` are `M xi / p^3` for the inner
elements and `h`, and `M xi / p^2` for `A` and the extra `N` rate
(leaf perturbation-rates, section 0; program
`u_part_cost_per_revolution`). With `xi` bounded and one revolution
`2 pi` in chi:

| quantity | per revolution | divide by | row remainder |
|---|---|---|---|
| `b` (so `u = b/p^2`, row `u1,u2`) | `p^9` | `p^2 * Delta = p^5` | `p^4` |
| `C` | `p^9` | `Delta p^4 = p^7` | `p^2` |
| `v = (C - sigma p)/p^2` | `p^7` | `Delta p^2 = p^5` | `p^2` |
| `A` (so `phi`, row `phi`) | `p^10` | `Delta p^2 = p^5` | `p^5` |

(program `u_part_in_divided_rows_is_far_below_O_p`). All four are
`O(p)` and in fact `O(p^2)`. The task's figures `O(p^9)`, `O(p^10)`
are confirmed. Derivatives in `z` and `t`: by HU `u` is `C^k`, so each
derivative of the remainder has the same order. There is no loss of
a power of `p` per derivative here because the remainder carries no
inner phase (that is the point of "F omitted").

The pointwise rates the lemma lists are consistent with the rows
(program `pointwise_rates_are_consistent_with_the_rows`):
`db/dchi = O(p^5)` gives `du/dchi = O(p^3)`, so a revolution
(`Delta = p^3`) gives an O(1) row `D0 u = 2 u2 + ...`; and
`dC/dchi = O(p^3)` gives `dv/dchi = O(p)`.

**The variational flow.** The pointwise rates are `O(p^3)` in `u`,
`O(p^4)` in `(X, Y1)`, but `O(p)` in `v` (see above: `dv/dchi = O(p)`).
So, corrected after review, `z(theta) - z0 = O(p)` on the circle (the
`v` entry; `O(p^3)` in `u`, `O(p^4)` in `X, Y1`), and the flow map has
derivatives `1 + O(p)` in every order up to `k` (Gronwall on the
variational equations, with coefficients bounded by `S`). That is enough
for bounded divided increments. An earlier draft said `O(p^3)` for all
entries; that contradicted the `v` rate in the same section. **Join
J-iter (read, inside S, not checked):** the frozen integrand `g0` of the
`C` row depends on the slow entries only through `X, Y1` and the scale
factors, whose variations are `O(p^4)`, not through `u` or `v`. The
`p^4` gain of (4) needs this; with `O(p)` variation of `v` entering `g0`
the iterated term would be `p^4`, not `p^7`. Note 183 s.3 is the source. This is textbook (sorry `smooth_dependence_and_taylor_in_a_parameter`).

**The cancelling rows.** For `C` and `phi` the pointwise size exceeds
the row size by `p^4` and `p^1`. Write the right side as
`p^3 g0(theta; z, t) + p^4 g1 + p^5 g2 + ...` for `C` and
`p^4 f4 + p^5 f5 + ...` for `(X, Y1)` (hypothesis S). The row needs

    mean_theta g0 = 0  and  mean_theta f4 = 0       for all z, t        (M0)

(`mean(x y W) = 0` for every `X, Y1`: program
`frozen_mean_of_xyW_is_zero_for_every_X_Y`; the means of `F, G`
vanish, note 183 s.3). The next order is the iterated term: insert
`z(theta) - z0` into `g0`. This gives (4) and its companions (5), a
`C^k` function of `(z, t)` through `W`, `x`, `y`, `X`, `Y1`, `e0(t)`.
That algebra is note 183's; it is not re-derived. Its dependence on
`t` is only through `X, Y1` having the length `e(t)`.

## 4. The hand join at theta = pi, proved

**Claim.** Moving the section from `theta = 0` to `theta = pi` changes
the lower limit of every primitive in note 183 s.3. This does not
change the leading rows. In particular (4) holds as written with
`X, Y1` the values at the section.

**Setting.** The iterated term of section 3 is, for one slow entry `i`
(`X`, `Y1`, or a scale factor `s` among `C, H, l`, whose p^4
variations are primitives of `W x y`), the circle mean

    c(theta0) = (1/2 pi) int_{theta0}^{theta0+2pi}
                  d_i g(theta; z) P_i(theta; theta0) d theta,
    P_i(theta; theta0) = int_{theta0}^{theta} f_i(theta') d theta',

summed over `i`. Here `g` is the frozen integrand (for the `C` row,
`-2 x y W (...)` times the frozen scale factors), `f_i` is the
`p^4`-rate of entry `i` per unit theta, `f_i` is `2 pi`-periodic with
**zero mean** (M0), so `P_i` is periodic.

**Proof.** The frozen mean is zero for every value of every entry:

    mean_theta g(theta; z, s) = 0   for all (X, Y1, s)                (M1)

since `g = s * x y W` times a factor that does not depend on theta,
and `mean(x y W) = mean(xy) + X mean(x^2 y) + Y1 mean(x y^2) = 0` by
parity. Differentiate (M1) in each entry: `mean_theta d_i g = 0` for
every `i` (M2). (Program: `derivatives_of_the_frozen_integrand_have_zero_mean`;
by parity every moment with an odd exponent is zero up to degree 6,
`odd_degree_moments_vanish_up_to_degree_six`, which covers quadrupole
to hexadecapole.)

Now differentiate `c` in `theta0`. The boundary terms are
`d_i g P_i` at `theta0 + 2 pi` minus at `theta0`. Both vanish: `P_i`
is periodic and `P_i(theta0; theta0) = 0`. The inside term is
`-(1/2 pi) f_i(theta0) int d_i g d theta = 0` by (M2). So

    d c / d theta0 = 0,

and `c(0) = c(pi)`. Equivalently: a change of lower limit adds a
constant `c_i` to `P_i`, and `mean(d_i g (P_i + c_i)) = mean(d_i g P_i)
+ c_i * 0` (program `primitive_constant_drops_out_of_a_circle_mean`).
The terms without a primitive (the `Omega` term, `O0`) are means of
periodic functions and do not depend on `theta0`. QED.

**What this does and does not say.**

- It uses (M1) for **all** values of the entries, not only at the
  point. That holds because the entries enter `g` as free parameters
  (`X, Y1` through `W`, a constant factor `s`). A hidden constraint,
  such as `X^2 + Y1^2 = e^2` being used to cancel something, would
  need a second look. It is not used: `e` is fixed, `phi` free, and the
  derivative `d_i` with `i = X, Y1` is understood at fixed `e`
  through the chart `X = e cos phi`, `Y1 = e sin phi`. Then `d_phi` of
  `x y W` is a combination of `x^2 y` and `x y^2`, so (M2) still holds.
- The values `z(theta0)` at the two sections differ by `O(p^3)` in
  `u`, by `O(p)` in `v`, and by `O(p^4)` in `X, Y1` (section 3). `T`
  is evaluated at the section value; the change is inside the `O(p)`
  of the row. The rows at `theta = pi` are therefore the rows at
  `theta = 0` conjugated by the half-turn flow map, which is
  `1 + O(p)`, so the zero `z_*` and the multipliers agree up to `O(p)`
  (corrected after review from `O(p^3)`; nothing else uses it).
- At opposition the equilibrium has `X = -e`, `Y1 = 0`, so `W = 1 + e` at
  the section. "The section is near periapsis in both cases" is then
  correct, and the integration interval `[pi, 3 pi]` passes
  `psi = pi` (apocentre, `xi = 0`) in its middle.

So the join is closed for the `C` row at order `p^4`, and for
`(X, Y1)`. For the first two rows (`u1, u2`) the leading row is the
circle mean of an O(1) function with no primitive, so it is
independent of `theta0` outright.

## 5. The zero and the gaps persist to t = 0

By section 2 and 3, `R_p = R_0 + p R_1` in `C^k` on `Z x [0, t1]`
uniformly. The limit `R_0` at `p = 0` is the explicit row
(notes 183 (2), (5)): the fast rows `(2 u2 + w Y1/4, 3 u1)` and, on
the fast graph, `(phi', v') = (v, Lambda X Y1)`. Its zero is
`u1 = 0, u2 = -w Y1/8, Y1 = 0, v = 0`, for either `phi = 0` or `pi`,
at every `e`.

**Nondegeneracy.** The `4 x 4` limit matrix `N_0(0)` of leaf h24 has
determinant `6 (tphi - t2 b/2) = 6 S21` (program
`limit_determinant_at_k_zero_is_six_S21`, a Leibniz expansion with
unknown entries), and `S21 = Lambda e^2` (J-Lambda). With
`Lambda >= 25/128` and `e >= 3/4`,

    det N_0(0) >= 6 * (25/128) * (9/16) = 675/1024 > 0

(program `lambda_e_squared_is_bounded_below_uniformly`; the product
bound is `225/2048`). This lower bound does not involve `t` except
through `e in [3/4, 1]`; at `t = 0`, `e = 1` the bound is better.

**Implicit function theorem.** `R_p` is `C^k` with `|R_p - R_0|_{C^1}
<= C p`, the Jacobian of `R_0` is invertible with a bound on its
inverse independent of `t`, and `R_0` is `C^k`. The standard
quantitative implicit function theorem gives: for `p <= p0` there is a
unique zero in the ball of radius `eta`, `eta` and `p0` depending only
on `C^2` norms and the inverse bound. These do not depend on `t`.
The zero `z_*(t)` is `C^{k-1}` in `t` on `[0, t1]` (one sided at 0)
with bounded derivatives. This is textbook; hypotheses are those of
sections 2 and 3.

**Gaps.** The multipliers are the eigenvalues of `I + Delta J_p(z_*)`
with the block scalings of leaf h24 sections 3 to 5. The blocks are
`M_p = M + O(p)`, `B_p = [[b, 0], [0, 0]] + O(p)`,
`C_p`, `D_p` as there; each is a function of `(z_*(t), t)` with
`C^1` bounds uniform in `t` (section 3). The fast pair is
`+-sqrt 6 + O(p)`, the slow pair `+-p^2(sqrt(Lambda) e + O(p))`.
Thus the gaps persist to `t = 0`, with `e` there equal to 1 and the
slow gap `sqrt(Lambda)`.

## 6. What does not stay bounded at t = 0

**This lemma says nothing about the inner-longitude part of the return
map.** The circuit time in physical time is

    int dchi / (sqrt(K q0) p^3 xi^2)  ~  int d psi / W^2.

Program `antiderivative_identity_for_the_circuit_time` checks the
polynomial step `1 - e^2 = W - (e cos psi + e^2)`, which gives
`1/W^2 = [d/dpsi(-e sin psi / W) + 1/W]/(1 - e^2)`. Hence
`int_0^{2 pi} d psi / W^2 = 2 pi (1 - e^2)^(-3/2)`, using the textbook
`int d psi / W = 2 pi (1 - e^2)^(-1/2)`. With `1 - e0^2 = 2x` (program
`one_minus_e0_squared_is_two_x`), the circuit time and the shift
`omega(t, z)` of note 184 s.3 grow like `t^(-3/2)`, and their
`t`-derivatives like `t^(-5/2)`, as `t -> 0`. This is the clock of
note 185's opening ("the angular equations, which stay regular, from
the clock, which does not"). So:

- The statement "`F` minus the identity has derivatives of orders one
  through seven `O_d(p^9)`" in note 184 s.3 is for a fixed band `d`.
  Its constants do depend on `d`, and they must be re-derived in the
  thin band. That is H63 and H64, not this lemma.
- Rows of the `(t, z)` map are uniform. The `lambda` row is not.
  "Constants must not degrade" holds for the former and fails for the
  latter, and the invariant-circle argument of H4 (twist `Omega_0'(t)`)
  must use the thin-band scaling `j = t/d, eps = p d` of note 185 s.4,
  not the fixed-band constants.

Also not claimed: that an actual orbit reaches `psi = pi` at
`t = 0`; the neglected `F` (exponentially small per circuit, note 185
s.3: `O(p^-5 exp(-b0/p^3))` change in `t`); derivatives in `p`
(only `p` in `(0, p0]` is used, as in the angular-root leaf).

## 7. Summary of what is shown

| Step | Status |
|---|---|
| Costs `p^9, p^9, p^10` per turn from the `p^12 xi^3` part | shown (exponent algebra, program) |
| Costs are `O(p^2)` or less in each divided row | shown (table in section 3, program) |
| No degradation as `t -> 0` | shown given S and HU (compactness, section 2) |
| Hand join at `theta = pi` | **proved**, section 4 (parity plus differentiation in `theta0`) |
| Nondegeneracy `det N_0(0) >= 675/1024`, uniform | shown given `Lambda`, `e >= 3/4` |
| Zero `z_*(t)` and gaps to `t = 0` | shown given the three named steps |
| Order of the rows (4), (5) themselves | **not re-derived** (note 183) |
| Inner longitude row at `t -> 0` | **not** uniform, out of scope, see section 6 |

## 8. Named sorries

`uv run chemlean --sorries` on the program lists three:

1. `structure_hypothesis_S`: smoothness of the slow right side on the
   closed set, with the Taylor expansion in `p`. Notes 183 s.2 to 4,
   185 s.3 and the sibling leaves. Read, not re-derived. This is the
   step that does the real work: every claim of uniformity reduces to
   it. If a coefficient in note 183 had a hidden `1/W`, S would fail
   and so would the lemma. The sibling leaves check the exponents and
   the form (`xi^3` at least), not the coefficients.
2. `hypothesis_form_of_U`: HU, owned by H61.
3. `smooth_dependence_and_taylor_in_a_parameter`: textbook ODE theory.

I did not run `--sorries` on `general_theorem.chem.py`. No other file
was changed.
