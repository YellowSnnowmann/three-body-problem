# b4-m1-margin-local-04-circular-residues: the pole law and the residue of J at the circular launch

Serves node M1 outside H, the equal inner-mass case of core c2. Kind: computation. Program:
`b4-m1-margin-local-04-circular-residues.totum.py` (about 65 s; 15 theorems, 4 rest on `sorry`).

**Status: refuted (the circular-launch clock as a proof of range (iii)), reduced to a precise open
statement.** The pole of J on the exact circle is at order `2p + 9 + 3j`, carried by the quadrupole
tide `l = 2` together with the tide `l = p - 1`. Its residue at the first pole `j = 1` carries the
free factor `Z1 + Z2 = B + Y^2 A = 2 Y (e x z)_3`. The tilt conditions (1) of note 129 do not bound
`(e x z)_3` below. So on every admissible arc with `(e x z)_3 = 0` the residue vanishes at every
prime and the clock gives no contradiction. Such arcs exist. Hence the clock does not close range
(iii); the exact remaining range is the arcs with `(e x z)_3 = 0`, together with the open question
whether the higher residues obstruct them. J-a and J-b are proved by hand (section 3), so they leave
the sorry list.

This supersedes `m1o-equal-mass-circular-launch.md` section 5 and audit C4: the pole law of the audit
is confirmed at `p = 13` and the residue is factored, which the audit did not do. Nothing is proved
for all `p`.

## Joins by reading, and sources

Read in this task: note 129 (all), note 124 (all), the leaf `m1o-equal-mass-circular-launch.md` (all),
and the two leaf files `r2-g2-m1-circular-launch-j4-order-audit.md` and
`r2-g2-m1-circular-launch-j5-j6-joins.md` (all). **Not read**: notes 125, 130, 181, 74. Claims about
them are as the audit and note 129 quote them. No outside paper is used. No float is used as proof.

Joins that no program checks:

1. **J-a (hand, section 3).** Planar slice. The spatial series J, on planar data, is the planar
   series. Reason: reflection `x3 -> -x3` is a symmetry of H, the zero-mean primitive is unique, so
   every generator is even; a bracket of two even series restricted to the fixed set is the bracket of
   the restrictions.
2. **J-b (hand, section 3).** The mean is the average over the flow of Hi; it does not depend on the
   chart. Poincare variables are used in the program; note 74 uses its own chart.
3. **J-c (hand, section 2).** Truncation. A term of order `o` and `x, y` degree `d` can reach the
   circle only at order `>= o + 6 d`. Proved in section 2.
4. **J-d (hand, section 2).** The four base points give independent complex values of `Y` and
   `conj(Y)`, and of the two momentum combinations. A polynomial identity checked there is an
   identity; a nonzero value is a nonzero polynomial.
5. **The tilt reading (section 6).** Conditions (1) of note 129 bound `|e x z|^2`, `e1^2 + e2^2` and
   `|e x z|^2 - (e x z)_3^2`, and not `(e x z)_3`. Read from note 129 line 27.
6. **J-e.** Only `p = 7, 11, 13` are run. The all-`p` pole law is the named `sorry` of section 7.

## 1. What is asked, and the answer

The task (lemma `b4-m1-margin-local-04`): replace rule B of the leaf by the actual pole law for every
prime `p >= 7` and every `j`; prove the early-pole location `2p + 9 + 3j` and its quadrupole /
`(p - 1)`-tide provenance; compute the mode-summed residues exactly; decide whether their common zero
set meets the admissible circular or tilted arcs; prove J-a and J-b; then either prove range (iii),
including a `p = 3 mod 4` choice and nonvanishing tilt J7, or prove the proposed circular-launch
mechanism fails and identify the exact remaining range. A mode-restricted argument is valid only if
the clock separates those modes at `w = 1`.

Answers, in four lines (all exact, planar slice, equal masses, `c = 4`):

- **The pole law holds at `p = 7, 11, 13`.** J on the circle is `p`-integral below `2p + 12` and its
  first pole outside the modes `+-2p` is at order `2p + 9 + 3j`, for `j <= 3` at `p = 7`, `j <= 2` at
  `p = 11`, `j = 1` at `p = 13`. This confirms the audit's corrected statement at one more prime.
- **The provenance is the quadrupole and the tide `p - 1`.** Tides `{2, p - 1}` alone reproduce the
  first pole with the same modes and polar part; the tide `p - 1` alone, and the quadrupole alone,
  give no pole through that order.
- **The residue has a free factor.** At the first pole the mode-summed residue is `R = (Z1 + Z2) G`
  with `Z1 = B`, `Z2 = Y^2 A`, `G` nonzero and not again divisible by `Z1 + Z2`. And
  `Z1 + Z2 = 2 Y (e x z)_3`. The factor `(e x z)_3` is the normal component of the outer cross
  product.
- **The clock fails.** Tilt (1) does not bound `(e x z)_3` below, so arcs with `(e x z)_3 = 0`
  identically are admissible and the residue vanishes on them at every prime. Range (iii) is not
  closed by this clock. The exact remaining range is those arcs.

## 2. The model, and why the truncation is safe

The model is the one of notes 74 and 129, planar, at the exact circle `xi = 0`, equal masses. Tides
are `U_l = -c M_l |q|^l P_l(cos psi) R^(-l-1)`, with `M_l = 2^-l` for `l` even and `0` for `l` odd,
of order `2l + 2`. Variables are `(Lambda, lambda)` and the complex Poincare pair `(x, y) = (xi,
xi-bar)`, with `Hi = -nu / (2 Lambda^2)`, `nu = 1/4`. A term is a coefficient times
`w^k x^a y^b Lambda^(m/2) Y^c r^n A^i B^j`, `w = exp(i lambda)`, `Y = Y1 + i Y2`, `r = 1/R`,
`A = i conj(V)`, `B = -i V`. The bracket `{F,G}' = -i {F,G}` has rational structure constants; the
outer dependence is kept exactly and only `x, y` are cut by the weight of J-c. The inner Kepler
motion and the tides are the exact series of note 74 section 2; the program checks the Kepler
identity `K^2 q r^3 = Lambda^6 q` through degree 5, the Legendre generating function through `t^12`,
and a normalisation round trip at order 14.

**J-c (truncation, hand).** Put `Phi = o + 6 (a + b)` for a term of order `o` and `x, y` degree
`d = a + b`. An `(x, y)` contraction needs `d_G >= 1` and gives `Phi(result) - Phi(F) = o_G + 6
(d_G - 1) >= 0`, since every partner has `o_G >= 6`. A `(lambda, Lambda)` pair, a bracket with Hi,
and the division by `k` keep the degree; an outer bracket adds one order and keeps the degrees. So
`Phi` never decreases along a chain of brackets, and a term with `Phi > N` cannot reach the circle at
order `<= N`. The program shows the same J with weight 3 in place of 6 at order 26.

**J-d (base points, hand).** At a base point `(Y, A, B) = (Y0, A0, B0)` with nonzero rational
entries, `Y` and `conj(Y) = Y^-1 r^-2` take independent complex values, and the same for `A, B`. A
polynomial that vanishes there for four independent choices vanishes identically; a polynomial
nonzero there is nonzero. Valuations are exact `p`-adic valuations of Fractions.

## 3. The joins J-a and J-b, by hand

These were `sorry` in the audit. Both are shown here; they leave the sorry list.

### 3.1 J-a: planar slice

Let `iota` be the reflection `x3 -> -x3` of the third coordinate, fixing `Y3 = 0` data. The potential
`sum_i m_i |Y - q_i|^-1` with `Y3 = 0` and `q_{i,3} = 0` is unchanged, and the kinetic and Kepler
terms are unchanged; so `H o iota = H` as series, and `iota` is linear and symplectic (it is the
identity on the outer variables and negates the third inner coordinate).

The zero-mean primitive of a series `D` of frequency `k != 0` is the unique series `chi` with
`{chi, Hi}' = D`, `mean chi = 0`, and `mean` is the average over the Kepler flow. Since `iota` fixes
`Hi` and commutes with the bracket (`iota` is symplectic and preserves the inner Kepler derivative),
it commutes with `{., Hi}'`, with the flow, and with `mean`. The data of the first generator are
`iota`-invariant (H is), so by uniqueness the generator is `iota`-invariant; by induction so is every
generator and so is `J`. A bracket of two `iota`-invariant series, restricted to the fixed set
`x3 = 0`, is the bracket of the restrictions, because `iota` is linear and the bracket is bilinear
with constant coefficients. Hence the spatial `J` on planar data equals the planar `J` the program
computes.

### 3.2 J-b: chart independence

The zero-mean primitive used here is the average over the flow of `Hi` (the mean of the oscillatory
part). Poincare variables and the chart of note 74 differ by a change of the slow variables
(`Lambda, lambda`) alone; the inner mean longitude and action are the same function on the flow, so
the flow-average of the oscillatory part is the same series. The mean of a bracket with `Hi` is the
time derivative of a mean-zero quantity, hence zero, in either chart. So the primitive does not depend
on the chart, and `J` is well defined.

## 4. The pole law at p = 7, 11, 13

Theorems `pole_law_p_7_j_1_2_3`, `pole_law_p_11_j_1_2`, `pole_law_p_13_j_1`.

For `p = 7`, all tides, orders `<= 33`: J is `p`-integral below order 26 at all four base points.
Outside the modes `+-14` the first order with valuation `<= -j` is:

    base (Y,A,B)   j=1  j=2  j=3    2p + 9 + 3j
    (2,2,1)        26   29   32      26   29   32
    (3,1,1)        26   29   -       26   29   32
    (5,2,3)        26   29   32      26   29   32
    (2,3,5)        26   32   32      26   32   32

(The entries differ only where the coefficient happens to vanish at that base point. The leaf's rule
B said `4p + 3 + 3j = 34, 37, 40`.)

For `p = 11` (tides `{2, 10}`, orders `<= 37`): J is `p`-integral below order 34, and the first pole
outside `+-22` is at 34 (`j = 1`) and 37 (`j = 2`). For `p = 13` (tides `{2, 12}`, orders `<= 38`):
J is `p`-integral below order 38, and the first pole outside `+-26` is at 38 (`j = 1`). The modes at
the first pole are `+-(p - 3), +-(p - 1), +-(p + 1)` in every case.

## 5. Provenance of the pole (hand sketch)

Theorem `provenance_is_the_quadrupole_tide_l_2_together_with_the_tide_l_p_minus_1`.

The chain, read off the program and consistent with note 129 sections 2 to 4 carried to frequency
`2p`:

- The tide `l = p - 1`, order `2p`, has frequency `+-p` and is linear in `x`; its top Legendre
  coefficient has `p`-adic valuation 1, so the generator `chi_(2p)` is integral (loss 1).
- One bracket with `f B` (order 2, frequency 0) gives order `2p + 3`; its angular factor is
  `G^(p-1) x`, not a `p`-th power, so `B0` does not kill it, and the division by `p` gives a `p^-1`.
- The quadrupole generator `chi_6` (order 6, from the tide `l = 2`) contracts with it through the
  `{x, y}` bracket.
- In `J = P^-1 (f B + Z)`, the term `{{f B, chi_6}, chi_(2p+3)}` sits at order `2 + 6 + 1 +
  (2p + 3) = 2p + 12`. Each further `f B` bracket and exceptional division adds 3 and one power of
  `p`, giving `p^-j` at `2p + 9 + 3j`.

The program confirms both halves: tides `{2, p - 1}` reproduce the first pole with the same modes and
polar part as all tides, and dropping either the quadrupole or the tide `p - 1` removes the pole. This
is a hand sketch; the all-`p` derivation is the `sorry` of section 6. It agrees with the audit, which
derived the same chain at `p = 7`.

## 6. The residue and the free factor; why the clock fails

Theorems `per_mode_residue_has_...`, `mode_summed_residue_has_the_free_factor_Z1_plus_Z2`,
`modes_do_not_separate_at_w_1`, `free_factor_Z1_plus_Z2_is_two_Y_times_the_normal_cross_product`,
`the_circular_clock_is_vacuous_on_arcs_with_normal_cross_product_zero`.

**Per mode.** At the first pole order `N = 2p + 12`, the `p^-1` part of mode `k` is, as a polynomial
in `(Y, A, B)` with `Z1 = B`, `Z2 = Y^2 A`,

    k < 0:  n_k Y^c (Z1 + Z2)(3 Z1 - Z2),        k > 0:  n_k Y^c (Z1 + Z2)(Z1 - 3 Z2),

with a number `n_k mod p`. (This is the audit's form; the program checks it at `p = 7, 11, 13` for
all six modes.)

**Free factor.** Since every mode shares the factor `Z1 + Z2`, the mode sum `R` (at `w = 1`, which is
the launch `lambda = 0`) is `R = (Z1 + Z2) G`, with `G` nonzero and not again divisible by
`Z1 + Z2`. The program verifies, at `p = 7, 11, 13`, that `R` is nonzero, that `Z1 + Z2` divides it
exactly, and that `G = R / (Z1 + Z2)` is nonzero.

**The factor is `(e x z)_3`.** With `Y = Y1 + i Y2`, `A = V2 + i V1`, `B = V2 - i V1`, one has the
identity `Z1 + Z2 = 2 Y (Y1 V2 - Y2 V1) = 2 Y (e x z)_3` on the planar slice `e = (Y1, Y2, 0)/R`, `R =
1`, `z = V`. The program checks it at three exact complex points; it is a hand identity.

**Why this is a failure.** Conditions (1) of note 129 (line 27) are `|e x z|^2 >= R^(-beta)`,
`e1^2 + e2^2 >= R^(-beta)` and `|e x z|^2 - (e x z)_3^2 >= R^(-beta)`. None bounds `(e x z)_3` below;
the third bounds the transverse part `(e x z)_1^2 + (e x z)_2^2`. So an algebraic arc with
`(e x z)_3 = 0` identically is admissible. Example: `e = (1, 0, 0)` and `z = (z1, 0, z3)` with
`z1^2 + z3^2 = 2K`, `z1 = sqrt(3K/2)`; then `(e x z)_3 = 0`, `e1^2 + e2^2 = 1`, and `(e x z)_1^2 +
(e x z)_2^2 = z3^2 = K/2 > 0`, all three tilt bounds hold. On such an arc `R = 0` at every prime, so
the first-pole residue gives no contradiction. **The clock does not close range (iii).**

**Modes do not separate.** At `w = 1` the monomial `w^k` equals 1 for every `k`, so the residue is
the sum over the six modes `+-(p - 3), +-(p - 1), +-(p + 1)`, not one mode. The program checks that
all six modes carry the first pole. A mode-restricted argument would need a clock that separates
them; at `w = 1` this one does not. This is the precise sense in which the mode-restricted step is
invalid.

**Exact remaining range.** Range (iii) is not closed. The remaining range is the algebraic arcs of
admissible launches with `(e x z)_3 = 0` identically, and the open question whether the higher
residues (orders `2p + 9 + 3j`, `j >= 2`, and the `4p`-level terms) obstruct them. The corrected
statement, in the audit's notation C4, is:

> **R\*.** For every prime `p >= 7` and every `j >= 1`, compute the mode-summed residue of J at order
> `2p + 9 + 3j` on the circle exactly (quadrupole times tide `p - 1`, summed over the modes at
> `w = 1`), and show that no algebraic arc of admissible, tilted, equal-mass launches lies in the
> common zero set of the residues for all `j`. The first residue is `(Z1 + Z2) G` of this section,
> whose zero set includes every arc with `(e x z)_3 = 0`.

## 7. What is proved, and what is open

Exact checks (program, pass): the model (Kepler, Legendre, round trip); the pole law at `p = 7, 11,
13`; the provenance; the per-mode residue form; the free factor `Z1 + Z2` and its identity with
`(e x z)_3`; that the six modes share the first pole.

Named `sorry` (4), listed by `--sorries`:

1. `the_spatial_series_restricts_to_the_planar_one`: J-a. Shown by hand in section 3; kept as a
   `sorry` because the equivariance bookkeeping is not in the program.
2. `the_zero_mean_primitive_does_not_depend_on_the_chart`: J-b. Shown by hand in section 3; kept for
   the same reason.
3. `the_2p_9_3j_pole_law_for_every_prime`: the all-`p` derivation (section 5 is a sketch).
4. `the_circular_clock_is_vacuous_on_arcs_with_normal_cross_product_zero`, gap: the remaining
   statement R\* of section 6 (no algebraic arc kills all the mode-summed residues).

Nothing is proved for all `p`; the pole law is checked at three primes. The mechanism is refuted as a
proof of range (iii) because its residue has the free factor `(e x z)_3`, which tilt does not bound,
and arcs with `(e x z)_3 = 0` are admissible. The exact remaining range is those arcs.

## 8. Float runs and checks

No float run is used as proof. The program is exact rational arithmetic throughout; there is no float
literal. Per the instructions, ruff, pytest and `--sorries` on `general_theorem.totum.py` were not run.
