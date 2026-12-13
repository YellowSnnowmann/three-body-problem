# b4-m1-margin-b7 (corrected): the equal-mass first-order Melnikov term, the inner eccentricity, and the second-order obstruction

Residual id `m1-margin-r12`, group `m1-margin`, node M1 outside H (one margin for all trips, same
pair on consecutive trips, equal inner masses). Program:
[b4-m1-margin-b7-equal-mass-splitting-h6b-h6c.chem.py](b4-m1-margin-b7-equal-mass-splitting-h6b-h6c.chem.py)
(13 theorems; `--sorries` lists 3 named steps, section 6). This file only; nothing else edited.

**Status: reduced.** The lemma asks for **H6b** (a second-order version of GMPS Theorem 4.3 for
`m0 = m1`, linear-in-`z` first harmonic to `o(Theta^(-3/2)) e^(-a)` and power-law linear part to
`o(Theta^-6)`) and **H6c** (the resulting `Theta^-3` ring modulation is not identically zero).
Neither is proved; both remain open. This pass reads GMPS Appendix C first-hand, corrects the
**previous pass of this same leaf**, and records the exact first-order data:

1. **The `m = 0` term of `L^[1]` is given exactly by GMPS eq. (283)**,
   `L^[1]_{m=0} = (N2 nu~/4) (xi0/eta0)^{1/2} C_1^{2,0} N(1,1,1)`, and the first-order Hansen
   coefficient is `C_1^{2,0} = -L0^4 e_c + O(e_c^3) != 0` (an exact integral, section 3).
2. **The inner eccentricity is not a free `O(1)` constant.** GMPS (272), with (10) and (19), give
   `e_c = sqrt(eta0 xi0) sqrt(2 L0 - eta0 xi0) / L0 = sqrt(2/L0) |z| + O(|z|^3)`. So
   `C_1^{2,0} = -L0^4 e_c = O(|z|)`, and the `m = 0` term is
   `beta conj(z)` with `beta = -(N2 nu~/4) L0^{7/2} sqrt2 N(1,1,1)`: **homogeneous of degree 1 in
   `z`** (a `conj(z)` slope), exactly like the `eta0` slope, **not degree 0**.
3. **The relative size is `Theta^-3`, independent of `|z|`.** `|beta| ~ L0^{7/2} Th^{-3/2} e^{-a}`
   and the `eta0` slope is `|alpha| ~ L0^{7/2} Th^{3/2} e^{-a}`, so `|beta/alpha| ~ Th^{-3}`. That
   is the earlier leaves' value (`c2-m1-b4`'s frozen `1/(6 lambda)` up to a constant).
4. **H6b is still needed, and why.** The `m = 0` term's contribution to the scattering map (161) is
   one `z`-derivative, `beta ~ Th^{-3/2} e^{-a}`, super-exponentially small and below the power-law
   `Theta^-6` remainder. So the map has to be controlled to exponentially small precision: H6b.

The previous pass of this leaf took `e_c` to be `O(1)` and concluded the `m = 0` term was degree 0
and the ratio `Theta^-3/|z|`. **Both are retracted here**; `c2-m1-b4`, `c2-m1-b5` and `b4-m1-margin-b8`
all size the ring modulation at `Theta^-3`, and this pass agrees with them.

`strict_closed = false`. No start is produced. Nothing in `LEAF_B.md`, `general_theorem.chem.py`,
or any other leaf is edited.

## 0. Sources, read status, joins by reading

| Source | Status |
| --- | --- |
| GMPS = Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1. | **Read this pass** (fetched text, /tmp/gmps-read/2207.txt): the eccentricity `e_c = (1/L) sqrt(L^2 - Gamma^2)` and its Poincare form `e_c = (1/L) sqrt(eta xi) sqrt(2L - eta xi)` (eqs. (10), (15), (19)); eq. (272); Proposition 4.2 (lines 1075-1113); Theorem 4.3 with (36)-(41) (1118-1185); Remark 4.4; eq. (161) (line 4452); and **Appendix C in full** (Lemma C.1, Lemma C.2, eqs. (278)-(284) with the `C_q^{n,m}`, the `N(q,m,n)` integrals and their printed leading values). |
| GMPS sections 5, 7, 8, 10-12, Appendices A-B | **not read.** Nothing below rests on them. |
| `c2-m1-b4-audit-where-gmps-use-n3.md` | read in full. Sections 4, 7 are used (parity, the pole-order rule, the two `Theta^-3` parts). |
| `c2-m1-b5-equal-mass-fixed-pair-oscillatory-orbit.md` | read in full. T2 and the ring modulation. |
| `b4-m1-margin-b8-equal-mass-t1-t3-t4.md` | read. T1', T3', T4; RB. |
| `CORE-c2-m1.md` | read. |
| GMS16, GSMS17, Heggie-Rasio, `[DKdlRS19]` | **quoted only** (GMPS cite them for the `N` and `C` values). Nothing here rests on them beyond the GMPS formulas typed. |

Hand joins (no program checks them; named in section 6):

1. **J-283** (read this pass): eq. (283) for `L_1^{[1]}`, the `C_q^{n,m}` definition (280) and its
   integral (284), the printed symmetry `C_q^{n,m}(e_c) = (-1)^(q+m) C_q^{n,m}(-e_c)` just below
   (284), and the printed leading values of `N(1,1,1)`, `N(1,2,0)`, `N(1,0,2)`.
2. **J-272** (read this pass): eq. (272) with (10) and (19), `e_c = sqrt(eta0 xi0) sqrt(2 L0 -
   eta0 xi0) / L0`. This is the join the previous pass missed.
3. **J-45** (read): the scattering map (161), `S^j = (eta0 - i d_xi L(j pi,.), xi0 + i d_eta L(j pi,.)) + O(Theta^-6)`, with `L` the first-order Melnikov potential.
4. **J-par** (read, `c2-m1-b4` section 4): the swap `q -> -q` makes `L^[1]` odd in `z`.
5. **J-ecc** (textbook, recalled): `C_1^{2,0}(L0,e_c)` is the `q = 1` Fourier coefficient of
   `rho~^2` in the Kepler problem; its integral (284) is over the eccentric anomaly.

## 1. The lemma, and the verdict

Notation as in `c2-m1-b4` and `b4-m1-margin-b8`. GMPS bodies 0 and 1 are the inner pair,
`m0 = m1 =: m > 0`; body 2 the far body, `m2 > 0`. `L0` in `[1/2, 2]`, `Theta` large,
`Theta_tilde = Theta - L0` (`Th`), `G0 = Th + eta0 xi0`, `nu = nu_tilde`, `a = nu Th^3/(3 L0^3)`,
`lambda = 3a = nu Th^3/L0^3`, `kappa = nu pi L0^4 Th^-3`, `z = eta0` with `xi0 = conj(eta0)`,
`e_c` the inner eccentricity, and `D0 = {rho Th^-2 <= |eta0| <= rho Th^(-3/2)}`.

| Piece | Verdict |
| --- | --- |
| `m = 0` term of `L^[1]` is exactly `(N2 nu~/4)(xi0/eta0)^{1/2} C_1^{2,0} N(1,1,1)` | **read** (GMPS eq. (283)) |
| `C_1^{2,0} = -L0^4 e_c + O(e_c^3) != 0` | **proved** (exact integral, program); O(cubic) uses the **read** symmetry |
| `e_c = sqrt(2/L0) |z| + O(|z|^3)`, so `C_1^{2,0} = O(|z|)` | **read** (GMPS (272), (10), (19)) |
| the `m = 0` term is degree 1 in `z` (a `conj(z)` slope), not degree 0 | **proved** (from the two above) |
| relative size `|beta/alpha| ~ Theta^-3`, independent of `|z|` | **proved** (exact exponents) |
| `N(1,1,1) != 0` (leading saddle term) | **open** (GMPS print only `O(G0^(-3/2))`) |
| H6b: second-order (exponentially small) control of the map | **open** -- new mathematics |
| H6c: ring modulation not identically zero | **reduced** to the two above |

## 2. The `m = 0` term of `L^[1]`, read exactly (GMPS (283))

Appendix C writes `L^[1] = L_1^{[1]} + L_2^{[1]} + L_geq^{[1]}`, with the quadrupole piece

    L_1^{[1]} = (N2 nu~/4)[ (xi0/eta0)^{1/2} C_1^{2,0} N(1,1,1)
                          + (xi0/eta0)^{-1/2} C_1^{2,2} N(1,2,0)
                          + (xi0/eta0)^{3/2} C_1^{2,-2} N(1,0,2) ].

GMPS's printed leading values (below (284)) are `N(1,1,1) = e^(-a) O(G0^(-3/2))`,
`N(1,2,0) = sqrt(pi/2) G0^(3/2) e^(-a)(1 + O(G0^(-3/2)))`, `N(1,0,2) = e^(-a) O(G0^(-9/2))`, and
`(xi0/eta0)^{-1/2} C_1^{2,2} = -3 L0^4 sqrt(2/L0) eta0 + O(eta0^2 xi0)`,
`(xi0/eta0)^{1/2} C_1^{2,0} = O(xi0)`.

* The **second** mode is the `eta0` slope: `-3 L0^4 sqrt(2/L0) eta0` times `N(1,2,0)`, i.e.
  `~ N2 nu L0^(7/2) |z| G0^(3/2) e^(-a)`, matching Prop 4.2's
  `-(3 N2 nu/4) sqrt(pi) L0^(7/2) Th^(3/2) eta0`.
  It is **degree 1** in `z`.
* The **first** mode is the `m = 0` (Hansen) term. The prefactor `(xi0/eta0)^{1/2}` has modulus 1
  and equals `e^{-i psi}` on the real slice, `psi = arg eta0`. The coefficient is
  `C_1^{2,0} = -L0^4 e_c`, and `e_c = O(|z|)`, so the term is `beta conj(z)` with
  `beta = -(N2 nu~/4) L0^{7/2} sqrt2 N(1,1,1)`: **degree 1** in `z`.

**The correction.** The previous pass of this leaf identified the `m = 0` term with a degree-0 pure
rotation mode `A e^{-i psi}` and sized `|A| ~ Theta^{-3/2} e^{-a}`. That is right only if `e_c` is
`O(1)`. But `e_c = sqrt(2/L0)|z| + O(|z|^3)` (GMPS (272)), so `C_1^{2,0} = -L0^4 e_c` carries one
power of `|z|` and the term is `beta conj(z)`, degree 1 -- a `conj(z)` slope, exactly the picture of
`c2-m1-b4` and the frozen model. GMPS's own bound `(xi0/eta0)^{1/2} C_1^{2,0} = O(xi0)` says the same:
its modulus is `|C_1^{2,0}| = L0^4 e_c = O(|z|)`, not a constant.

## 3. The exact first-order Hansen coefficient and the eccentricity

From GMPS (284), `C_q^{n,m}(L0,e_c) = L0^{2n}/(2 pi) int_0^{2 pi} (a^2 e^{iE} + (e_c^2/4a^2) e^{-iE}
- e_c)^m (1 - e_c cos E)^{n+1-m} e^{-i q (E - e_c sin E)} dE`. To first order in `e_c`, with
`q = 1, n = 2, m = 0`:

    (1 - e_c cos E)^3 -> 1 - 3 e_c cos E,   e^{-i(E - e_c sin E)} -> e^{-iE}(1 + i e_c sin E),

and the three elementary integrals are `int_0^{2pi} e^{-iE} dE = 0`,
`int_0^{2pi} cos E e^{-iE} dE = pi`, `int_0^{2pi} sin E e^{-iE} dE = -i pi`. Hence

    C_1^{2,0} = L0^4/(2 pi) [ -3 e_c pi + i e_c (-i pi) ] = L0^4/(2 pi) [ -2 pi e_c ] = -L0^4 e_c + O(e_c^3).

The remainder is `O(e_c^3)`, not `O(e_c^2)`, because GMPS's printed symmetry just below (284),
`C_q^{n,m}(e_c) = (-1)^(q+m) C_q^{n,m}(-e_c)`, makes `C_1^{2,0}` odd in `e_c`; the linear term
`-L0^4 e_c` is the whole odd first-order part, so the next term is cubic. This is what makes the
`O(|z|^3)` remainders below correct.

So `C_1^{2,0} != 0` for every `e_c != 0`. (The program checks the integral and the nonzero value.)

**The eccentricity is not free.** GMPS (10) gives `e_c = (1/L) sqrt(L^2 - Gamma^2)`; with the
Poincare relation `Gamma = L - eta xi` (their (15), (19)) this is
`e_c = (1/L) sqrt(eta xi) sqrt(2 L - eta xi)`, and (272) writes the same with `L = L0 + Lambda`,
`eta = eta0 + alpha`, `xi = xi0 + beta`. At `eta0, xi0` with `xi0 = conj(eta0)` and `|z|` small,

    e_c = (1/L0) sqrt(eta0 xi0) sqrt(2 L0 - eta0 xi0) = sqrt(2/L0) |z| + O(|z|^3).

So `C_1^{2,0} = -L0^4 e_c = -L0^{7/2} sqrt2 |z| + O(|z|^3) = O(|z|)`. This is the exact published
object `(xi0/eta0)^{1/2} C_1^{2,0} = -L0^{7/2} sqrt2 xi0 + O(|z|^3)`, matching GMPS's `O(xi0)` bound.

## 4. The corrected size of the ring modulation

On the real slice

    L^[1] = alpha eta0 + beta conj(z) + O(|z|^3) = |z| ( alpha e^{i psi} + beta e^{-i psi} ),

with `alpha ~ -(3 N2/4) sqrt(pi) L0^{7/2} nu e^{-a} Th^{3/2}` (Prop 4.2) and
`beta ~ -(N2 nu/4) L0^{7/2} sqrt2 N(1,1,1) ~ L0^{7/2} Th^{-3/2} e^{-a}`. Both coefficients are
`O(1)` in `|z|`. So `|L^[1]| = |z| |alpha + beta e^{-2 i psi}|`, and the psi-dependent modulation is

    |beta| / |alpha| = C Th^{-3},   independent of |z|.

This is the earlier leaves' `Theta^-3` (and `c2-m1-b4`'s frozen `1/(6 lambda)`, up to a constant).
The previous pass of this leaf gave `Theta^-3/|z|`; it had divided by an extra `|z|` by treating the
`m = 0` coefficient as `O(1)`. On `D0` the modulation is `Theta^-3` at every radius.

### 4.1 A caution at the ring itself

The ring of zero rotation is at `|z| = r* = (2/sqrt(pi)) L0^(1/2) Theta^(9/2) e^(-a)` (`b8` section
4), which is **below** the inner rim `rho Theta^-2` of `D0` (exponent gap `13/2`, and `e^(-a)` beats
every power). At `|z| = r*` the two coefficients `alpha` and `beta` are both `O(1)` in `|z|` and the
modulation is still `Theta^-3`; but `r*` itself is exponentially small, so the ring is not inside
`D0` and any reading there needs the same exponentially small control as H6b.

## 5. Why H6b is still needed (the exact obstruction)

The scattering map is printed (161) only to the **power-law** `Theta^-6`:
`S^j = (eta0 - i d_xi L(j pi,.), xi0 + i d_eta L(j pi,.)) + O(Theta^-6)`. The `m = 0` term's
contribution to the map is one `z`-derivative of `beta conj(z)`, i.e. `beta ~ Th^{-3/2} e^{-a}`.
Since `e^(-a) = e^(-nu Th^3/(3 L0^3))` beats every power of `Theta`, that contribution is **below**
the `Theta^-6` remainder of (161). So the printed map cannot see it; the map has to be controlled to
exponentially small precision. That control is exactly **H6b**, and the previous leaves'
"second-order" framing is right in kind.

The first-order part of the ring breaker is the exact published object `beta`, whose nonvanishing
reduces to `N(1,1,1) != 0` (open). H6c needs H6b to rule out cancellation of the `Theta^-3`
modulation, so it is conditional on H6b as before.

## 6. Sorries, joins, and where this stops

The program names three `sorry` steps, and five theorems rest on a `sorry`:

```
n_one_one_one_saddle_integral_is_nonzero          (a sorry)
h6b_second_order_splitting                         (two sorries: H6b(i) and H6b(ii))
```

The other two that rest on them are `the_first_order_conj_z_slope_is_nonzero_given_n_one_one_one`
and `h6c_ring_modulation_is_not_identically_zero`; the assembly `b7_equal_mass_splitting_h6b_h6c`
rests on all of them. The joins J-283, J-272, J-45, J-par, J-ecc (section 0) are made by reading.
GMPS Proposition 4.2, Theorem 4.3, Remark 4.4, eq. (161) and Appendix C were **read**; nothing rests
on a source only quoted.

The program gives `not finished (13 theorems; resting 5 on sorry)`; `--sorries` lists the named
steps above.

## 7. What this does and does not do

* It does **not** prove H6b or H6c. The second-order (exponentially small) control of the map is
  not done; H6c is conditional on it.
* It **does** correct the previous pass of this leaf: the `m = 0` term of `L^[1]` is the degree-1
  `conj(z)` slope `beta conj(z)`, not a degree-0 rotation mode, because the inner eccentricity
  `e_c = sqrt(2/L0)|z| + O(|z|^3)` carries one power of `|z|` into `C_1^{2,0} = -L0^4 e_c`.
* It **does** fix the relative size at `Theta^-3`, independent of `|z|`, in agreement with
  `c2-m1-b4`, `c2-m1-b5` and `b4-m1-margin-b8`.
* It **does** give the exact first-order coefficient `C_1^{2,0} = -L0^4 e_c != 0`, so the first-order
  ring breaker is nonzero iff `N(1,1,1) != 0`.
* It **does** locate the exact obstruction: the `m = 0` term's map contribution carries `e^(-a)`
  and is below (161)'s power-law remainder, so the map needs exponentially small precision.
* It produces **no** start and changes no `LEAF_B.md` row.

`uv run chemlean --sorries three_bodies/general_theorem.chem.py` is left to the final judge: this
leaf edits no shared file and does not touch `what_is_left_is_open`.

## 8. Program run

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-b7-equal-mass-splitting-h6b-h6c.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-b7-equal-mass-splitting-h6b-h6c.chem.py
uv run ruff check three_bodies/leaves/b4-m1-margin-b7-equal-mass-splitting-h6b-h6c.chem.py
uv run ruff format --check three_bodies/leaves/b4-m1-margin-b7-equal-mass-splitting-h6b-h6c.chem.py
```

Results: `not finished (13 theorems; resting 5 on sorry)`; `--sorries` lists the three named steps
of section 6; ruff check and format pass. No float is used in the program; every number is an exact
`Fraction` or a `show` identity.
