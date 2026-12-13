# r3-k3. The shift between osculating and centred energy, at order p^4

Lemma `r3-k3-twist-shift-order-p4`. It serves `k3-twist` (kind: computation).
Checks: [r3-k3-twist-shift-order-p4.chem.py](r3-k3-twist-shift-order-p4.chem.py).

**Status: proved-conditional, with a gap found on review (join J-chart).** Every algebraic step is
shown in chemlean. What is not shown is five named joins (J2, J-E, J-sym, J3, J-chart), listed
next. J-chart: the shift is proved for the chart (inner-averaged) energy variable `B`. Where
`D_B` is the physical `B_phys` of note 185 (2), `D_B - D` differs from the chart value by an
`O(p^4 xi^3)` term, the same order as the shift, and it is not shown that this term is zero or
independent of the inner longitude. So item 3, and the `e_start` that uses `B_phys`, are
**not** established; the chart statements (items 1, 2, 4 to 7 with `e_start` read as the chart `e`
at the section) are. The claim is true as stated, with one
correction of form: the statement holds with `W0` the value of `W` **at the section** (so
`W0 = 1 + e cos(phi)` at `theta = 0`, and `W0 = 1 - e cos(phi)` at `theta = pi`). The coefficient
`nu` is explicit: `nu = alpha beta`, the product of the two inner mass fractions.

## Sources, and joins made by reading

* [Note 183](../notes/183-b-polar-torque.md), sections 1 to 3. **Read.** I use `F, G, O_0, T_1,
  T_2` and `d(X,Y1)/dtheta = nu p^4 (F,G) + O(p^5)` as written. **Not rederived** (join **J2**).
  Note 183 defines `nu = alpha beta` (section 1: `alpha, beta` are the two inner mass fractions).
* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 3. **Read.** I use (1), (2), (3):
  `e^2 = 1 - 2 q0 D(t)/(rho K) - 2 q0 U/(rho K p^2)`, with `U = -<Psi>` (join **J-E**).
* [r2-g2-scaled-secular-d-powers](r2-g2-scaled-secular-d-powers.md), sections 2 and 4. **Read.**
  The setting, `J_2 = 2 pi u^-3`, and the first-order formula `I_1 = -2 int W^-3 (dX x + dY y)`
  come from there. Its Lemma A is re-checked here.
* The circular quadrupole mean `<Psi> = gamma a^2 (1 - 3 (k.N)^2)/(4 R^3)`. **Textbook, quoted
  from memory.** Its coefficient is cross-checked against note 183 (section 2). Nothing else rests
  on the quote.
* sympy (exact) and mpmath (quadrature) in the scratchpad. The script is given in section 6.
  The sympy closed form is **exact symbolic work, but not checked by chemlean** (join **J-sym**).
  mpmath is **evidence only**.

Joins that no program checks:

* **J2.** Note 183 section 3, as above.
* **J-E.** Note 185 (1) and (3): the energy relation, with `U` having no additive constant. See
  section 2 for what this join does and does not hold.
* **J-sym.** The closed form of `I_1` in section 5 comes from a sympy Fourier reduction. The
  factorisation of that closed form is shown in chemlean. The closed form itself is not.
* **J-chart (added on review).** Note 185 (2) says `D(t) = -rho B_phys/p^2 + O(p^4 xi^3)`, and
  section 2 says the inverse change of inner entries is `O(p^6 xi^3)`, which is `O(p^4 xi^3)` in
  `D`. Both are the order of the shift. So the osculating `B_phys` at the section carries an
  inner-longitude-dependent term (the oscillating quadrupole) of the same order as the mean `U`.
  Section 2 uses the relation (3) with chart `e` and calls it `e_start`; that identifies chart `e`
  with the conic `e` of `B_phys`. Not shown. Until it is, read `e_start` as the chart value.
* **J3.** The first-order variation formula for `int W^-2`, and `dJ_2/de = -2 int W^-3 cos psi`
  (differentiation under the integral). Hand calculus. Second-order terms are `O(p^8)`.
* Errors of relative size `O(p^2)`: `q0 = 1 + O(p^2)`, `a = 1 + O(p^2)`, `k.N = x (1 + O(p^2))`
  (note 183 section 2 says the circular quadrupole holds to relative `O(p^2)`).

## 1. Setting and the statement

Units of notes 95, 183, 185. Put `x = cos theta`, `y = sin theta`, `(X, Y1) = e (cos phi, sin phi)`,
`psi = theta - phi`, `W = 1 + e cos psi`, `u^2 = 1 - e^2`. Take `F` omitted, `p -> 0`, `e` in
`(0,1)` fixed. The section is `theta = 0` with `phi` near 0, or `theta = pi` with `phi` near `pi`.
Let `W0` be `W` at the section.

* `e_start`: the eccentricity at the section, from the conic identity,
  `e_start^2 = 1 - 2 q0 D_B/(rho K)`, with `D_B = -rho B_phys/p^2` (osculating outer energy).
* `e0 = sqrt(1 - 2 q0 D(t)/(rho K))`: the energy-anchored (centred) value, `D(t)` from note 185
  section 1.

**Theorem.** With `nu = alpha beta`, `gamma = rho K nu`,

1. `e0^2 - e_start^2 = nu p^4 W0^3 / q0^2 = nu p^4 W0^3 (1 + O(p^2))`.
2. `e0 - e_start = nu p^4 W0^3/(2e) + O(p^6)`, `e` the midpoint of `e0, e_start`. (The task asks for
   `O(p^5)`; this is stronger, since every dropped term is relative `O(p^2)`.) The sign is
   positive for every `phi`: `e0 > e_start`.
3. `D_B - D(t) = -(rho K/(2 q0)) (e_start^2 - e0^2) = gamma p^4 W0^3/(2 q0^3)`
   `= (rho K nu/2) p^4 W0^3 (1 + O(p^2))`. This is the explicit coefficient of the
   `O(p^4 xi^3)` in note 185 (2), with `xi = W0/q0`.
4. `[d/de 2 pi (1-e^2)^(-3/2)] (e0 - e_start) = 3 pi nu p^4 W0^3 (1-e^2)^(-5/2)`.
5. For `0 < e < 1` the coefficient in 4 is positive for **every** `phi`, since
   `W0 >= 1 - e > 0`. It is not "generic": it never vanishes. It is small only where `W0` is small,
   that is the section at apocentre (`e cos(phi) -> -1`), where `W0^3 ~ u^6/8`.
6. Relative to the twist `J_2(e0) = 2 pi u^-3`, the shift is `(3/2) nu p^4 W0^3/u^2`. With
   `u^2 = 2t/(rho K)` this is `(3/4) gamma W0^3 p^4/t`. At pericentre (`W0 = 2`) it is
   `6 gamma p^4/t`: the `p^4/d` term of the `t` chart, with `t = d s`.
7. **Centred chart.** In the chart anchored at `e0`, the term of item 4 is absent. The exact
   remainder is
   `I_c = -(3 pi/2) K/((1+u) u^3)`, `K = C^2 (u^3 - 3u^2 + u + 1) + 2 C e (u+1) - u^3 + u^2 + u + 1`,
   with `C = cos(phi)`. It has a pole of order 3 only, with leading coefficient
   `-(3 pi/2)(1 + C)^2`, so it is `O(p^4)` relative, with no `1/d`.

## 2. Proof of 1 to 3: the energy relation

Note 185 (3) at the section, with `U = gamma (3x^2 - 1) W^3/(4 Q^3)` (`R = Q/W`, `Q = q0/p^2`) gives

    e^2 = e0^2 - 2 q0 U/(rho K p^2) = e0^2 - nu p^4 W^3 (3x^2 - 1)/(2 q0^2).

The chemlean theorem `the_quadrupole_term_in_the_energy_relation_is_nu_p4_w_cubed_times_the_angle_factor`
does this algebra at `q0 = 1`. At the section `x = 1` (theta = 0) or `x = -1` (theta = pi), so
`3x^2 - 1 = 2` (`the_angle_factor_is_two_at_both_sections`). Hence `e_start^2 = e0^2 - nu p^4 W0^3/q0^2`,
which is item 1. Item 2 follows from `(e0 - e_start)(e0 + e_start) = 2e (e0 - e_start)`
(`the_gap_between_centred_and_osculating_e_is_the_energy_term_over_two_e`). Item 3:
`D_B - D = rho K (e0^2 - e_start^2)/(2 q0)`, which is the stated expression. Cross-check: it is
`U/p^2`, and note 185 (2) says `D = -rho B_phys/p^2 + O(p^4 xi^3)`. Same order and shape.

**What is proved here and what is joined.** Note 183 gives the flow, not the energy. Lemma A
(`the_eccentricity_rate_of_note_183_is_an_exact_derivative_plus_a_spin_term`, a polynomial identity
in chemlean) shows from 183's `F, G` alone:

    (1/2) d(e^2)/dtheta = nu p^4 [ -(1/4) d/dtheta( W^3 (3x^2 - 1) ) - (3/2) u^2 W x y ].

The first part is exactly the derivative of the term above, with the same `nu p^4/2 * W^3 (3x^2-1)`
size. The second is `d(e0^2)/dtheta`, since `d log q0 = 3 nu p^4 W x y` (note 183 section 3) and
`d(e0^2) = -u^2 d log q0`. So the **coefficient and the shape** of item 1 are checked by an
independent source (183's `F, G` against 185's quadrupole). What 183 cannot give is the **additive
constant** of the conserved quantity `e^2 - e0^2 + nu p^4 W^3 (3x^2-1)/2`. It is one number per
orbit, and it is zero by energy conservation, with `U` the potential that vanishes at infinity.
That is join J-E. (The earlier leaf r2-g2 section 4.1 says the first order of note 185 (4) follows
"from note 183 alone". That is slightly too strong, for this reason.)

The statement is **not** an artefact of a bad choice of `U`: if `U` carried a constant `kappa`,
`D` would absorb it, because `D(t)` is defined from the total `E`.

Section symmetry (`the_flow_of_note_183_is_odd_under_the_half_turn_of_the_section`): `F, G` are odd
under `(X, Y, x, y) -> -(X, Y, x, y)`, so the section `theta = pi` with direction `phi` behaves as
`theta = 0` with direction `phi + pi`. That gives `W0 = 1 - e cos(phi)` there.

## 3. Proof of 4 to 6: the chart term

`J_2(e) = int_0^(2 pi) W^-2 dtheta = 2 pi u^-3` (r2-g2 section 2, `j_two_from_the_recursion`).
Then `dJ_2/de = 6 pi e u^-5` (`du = -e/u`; `the_osculating_chart_term_is_three_pi_nu_w0_cubed_over_u_to_the_fifth`).
Multiply by `(e0 - e_start) = nu p^4 W0^3/(2e)`: the factor `e` cancels and the result is
`3 pi nu p^4 W0^3 u^-5`. That is item 4. It equals `nu p^4 A`, with `A = 3 pi W0^3 u^-5`, the
same `A` as in r2-g2 section 4.2.

Item 5: `the_w0_cubed_factor_is_positive_for_every_phi_and_every_e_below_one`.
Item 6: `the_relative_size_of_the_osculating_term`: `A/J_2 = 3 W0^3/(2u^2)`.

**Sign, and a slip in r2-g2.** The osculating-chart twist is the frozen value at `e_start` plus
`nu p^4 I_1`. With `I_1 = A + I_c` (section 5) this reads
`J_2(e_start) + nu p^4 A + nu p^4 I_c = J_2(e0) + nu p^4 I_c`, since `J_2(e0) = J_2(e_start) + nu p^4 A`
(`e0 > e_start`, `J_2` increasing). So `2 pi u0^-3 = 2 pi u_start^-3 + nu p^4 A`. The line in
r2-g2 section 4.3 reads `- nu p^4 A`; the sign there is a typo. Nothing else in r2-g2 uses it.

## 4. Why A is "the shift" and not a separate effect

`I_1 = -2 int W^-3 delta W dtheta`, with `delta W = dX x + dY y` the drift of `W` from its
section value (join J3). Write the drift from the *centred* base point `(e0 cos phi, e0 sin phi)`:

    delta_c W = delta W - (e0 - e_start) cos psi.

Then `I_1^c = I_1 + 2 (e0 - e_start) int W^-3 cos psi = I_1 - (e0 - e_start) dJ_2/de = I_1 - A`.
This is the change of base point, an identity at this order. So `I_c := I_1^c = I_1 - A`
is the centred-chart first-order correction, and "A cancels in the centred chart" means exactly that
`I_c` has no `u^-5` pole. Section 5 shows that, with the exact value of `I_c`.

A second, sharper check of the cancellation. In the centred chart the drift of `e` is
`e - e0 = -nu p^4 W^3 (3x^2-1)/(4e)` (item 1 with `W0` replaced by `W`). This carries no constant,
and it is a multiple of `W^3`, as note 185 (4) says. Its contribution to `I_1` is
`(1/(2e)) int cos psi (3x^2 - 1) dtheta`, which is **zero**
(`the_p4_w_cubed_piece_of_the_eccentricity_has_no_mean_against_cos_psi`: `cos psi (3x^2-1)` has the
periodic primitive `X (2y - y^3) + Y (x - x^3)` modulo `x^2 + y^2 = 1`). The r2-g2 text called this
term bounded; it is exactly 0. What is left in `I_c` comes from the direction drift and from `d log q0`.

## 5. The exact I_1, and the cancellation, by symbolic integration

The Fourier reduction (script in section 6) gives, for all `e` in `(0,1)` and all `phi`,
with `C = cos phi` and `u^2 = 1 - e^2`:

    I_1 = 3 pi N / (8 e^2 u^5),
    N = e^2 u^4 (12C^2 - 4) + e^2 u^2 (-4 e^2 C^2 + 2 e^2 - 8 e C^3 - 8 e C - 18 C^2 - 9)
        + e^2 (12 e^2 C^2 - 6 e^2 + 8 e C^3 + 8 e C + 6 C^2 + 17) - 16 e u^2 C + 16 e C
        + 2 u^5 (5u - 4)(2C^2 - 1) - 5 u^4 (2C^2 - 1) + 6 C^2 - 3.

Facts, in order of strength:

* **Exact algebra (chemlean).** `N - 8 e^2 (1 + e C)^3 = -4 u^2 (1 - u) K`
  (`the_numerator_of_i_one_minus_the_osculating_term_is_u_squared_times_a_polynomial`).
  The polynomial `8 e^2 (1 + eC)^3 = 8 e^2 W0^3` is exactly `N`'s share of `A`. So the `u^-5` pole
  of `I_1` is `A` and nothing else: it cancels exactly in `I_c = I_1 - A`.
* **Exact algebra (chemlean).** With `e^2 = (1-u)(1+u)`: `2 (1+u) u^3 I_c = -3 pi K`
  (`the_centred_chart_twist_correction_has_a_u_to_the_minus_three_pole_only`). So
  `I_c = -(3 pi/2) K/((1+u) u^3)`.
* `K -> (1 + C)^2` at `u = 0, e = 1`
  (`the_leading_coefficient_of_the_centred_correction_is_a_square`). So
  `I_c u^3 -> -(3 pi/2)(1 + cos phi)^2`: negative, never positive, zero only at `phi = pi`.
  In relative terms, `nu p^4 I_c/J_2(e0) -> -(3/4)(1 + cos phi)^2 nu p^4`.
* **Numbers (evidence, mpmath at 25 digits, quadrature of `-2 int W^-3 (dX x + dY y)` with
  `dX, dY` themselves integrated numerically).** `I_1` against `A + I_c`:

| e | phi | quadrature | closed form `A + I_c` |
|---|---|---|---|
| 0.05 | 1 | 5.28315650277 | 5.28315650277 |
| 0.3 | 3 | 1.57411292296 | 1.57411292296 |
| 0.8 | pi/2 | 97.423309219 | 97.423309219 |
| 0.95 | pi | 7.91949340135 | 7.91949340135 |
| 0.99 | 0 | 1322906.0465 | 1322906.0465 |

  The earlier table of r2-g2 (`(I_1 - A) u^3 = -18.8` at `phi = 0`) matches `-(3 pi/2) * 4 = -18.85`.
  At `phi = 1`: `-(3 pi/2)(1 + cos 1)^2 = -11.2`, also matching.
* **Exact symbolic checks done in sympy (not kept as files; script below).** The circle means of
  `F` and `G` vanish identically in `e, phi` (so `dX, dY` are periodic), and the closed form above is
  the sum of the Fourier pieces. (The energy identity of section 2 is the chemlean Lemma A, not a
  sympy integration; a first sympy attempt at it was too slow and was dropped.)

The "does not vanish for generic phi" demand is met in a stronger form: item 5 (no zero at all
for `e < 1`). In the centred chart the leading coefficient `-(3 pi/2)(1+cos phi)^2` does have one
zero, at `phi = pi`, where the section is at apocentre and `W0 = 1 + e cos phi` is smallest. There
the `u^-3` pole is replaced by a lower one. This is a statement about the size of `I_c`, not about
`A`, and it does not touch item 5.

## 6. The script (sympy, exact)

Not kept as a file (the task allows two files). It reproduces `I_1`. The last step substitutes
`c = (w + 1/w)/2`, `s = (w - 1/w)/(2i)`, `w = exp(i phi)`, takes the real part, and sets
`cos 2phi = 2C^2 - 1`.

```python
import sympy as sp
e,u=sp.symbols('e u',positive=True); c,s=sp.symbols('c s',real=True); z,lam,q=sp.symbols('z lam q')
I=sp.I; x=(z+1/z)/2; y=(z-1/z)/(2*I); X=e*c; Y=e*s; W=1+X*x+Y*y
O0=-sp.Rational(3,4)*W*x**2; T1=(15*x**2-9)*x; T2=(15*x**2-3)*y
F=(W**2*T2+6*W*x*y*(X+x))/4+O0*Y; G=(-W**2*T1+6*W*x*y*(Y+y))/4-O0*X
def laurent(f):
    P=sp.Poly(sp.expand(f*z**12),z); return {m[0]-12:co for m,co in P.terms()}
def prim(f):  # periodic primitive: the z^0 coefficient is the circle mean, which is 0
    d=laurent(f); return sp.expand(sum(co*z**k/(I*k) for k,co in d.items() if k!=0))
pF,pG=prim(F),prim(G)
dX=sp.expand(pF-pF.subs(z,1)); dY=sp.expand(pG-pG.subs(z,1))  # zero at theta=0
d=laurent(sp.expand(dX*x+dY*y))   # delta W as a Laurent polynomial in z = exp(i theta)
w,wb=sp.symbols('w wb')          # z = w*zp,  zp = exp(i psi), w = exp(i phi), wb = 1/w
coef={k:sp.expand(a*(w**k if k>=0 else wb**(-k))) for k,a in d.items()}
def Ck(k):  # int cos(k psi) W^-3 dpsi = (1/2) d^2/dlam^2 of 2 pi/q ((q-lam)/e)^k at lam = 1, q = u
    f=2*sp.pi/q*((q-lam)/e)**k; D=lambda g: sp.diff(g,lam)+(lam/q)*sp.diff(g,q)
    return sp.expand(D(D(f))/2)
I1=0
for k in range(12):
    ak=coef.get(k,0)+(coef.get(-k,0) if k>0 else 0)
    if sp.expand(ak)!=0: I1+=-2*sp.expand(ak)*Ck(k).subs({lam:1,q:u})
```

The identity `int_0^(2 pi) cos(k psi)/(lam + e cos psi) dpsi = (2 pi/q)((q - lam)/e)^k`,
`q = sqrt(lam^2 - e^2)`, is classical. `W^-3` is `(1/2) d^2/dlam^2` of `1/(lam + e cos psi)` at
`lam = 1`. The sine parts of `delta W` integrate to zero against the even `W^-3`. After the
substitutions above, `sp.simplify` of the real part gives the displayed `N`.

## 7. What is shown, and what is not

Shown (chemlean): every algebraic step in sections 2 to 5, and Lemma A, the half-turn symmetry,
and the zero of the `W^3` piece.

Not shown (named sorries, `--sorries`):

* **J-chart-physical-vs-chart-B.** That `D_B` of `B_phys` equals the chart `D_B` to `o(p^4 xi^3)`.

* **J2-note-183.** Note 183's `F, G` and zero means.
* **J-E-energy-relation.** The additive constant in note 185 (3); the coefficient is cross-checked.
* **J-sym-closed-form-of-I1.** The Fourier reduction of section 6, checked by quadrature only.
* **J3-first-order-variation.** The first-order formula, `dJ_2/de`, and the `O(p^6)` error terms.

**Verdict for the leaf.** The `p^4/d` reading is sharp, not evidence: `D_B - D(t)` is
`(gamma/2) p^4 W0^3 (1 + O(p^2))`, strictly positive, and the `t_B` chart carries
`3 pi nu p^4 W0^3 u^-5` exactly. It cancels in the `e0`-centred chart and leaves
`-(3 pi/2) K/((1+u) u^3)` times `nu p^4`.

## 8. Checks run

`uv run chemlean three_bodies/leaves/r3-k3-twist-shift-order-p4.chem.py` prints
"not finished (14 theorems; resting 1 on sorry, 11 on assumptions)". `--sorries` lists exactly
J2-note-183, J-E-energy-relation, J-sym-closed-form-of-I1, J3-first-order-variation. No test suite
and no ruff were run.
