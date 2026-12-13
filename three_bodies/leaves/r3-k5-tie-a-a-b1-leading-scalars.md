# r3. Leading scalars below order six: the A_a scalar is divisible by p (H773, note 187 section 4)

Serves the repair of note 187 section 4 after the refutations of round 2. Kind: computation.

**Result: (ii) is refuted for A_a, in the strongest form. The A_a scalar is never nonzero.**
At every large selected prime, for every a >= 1 and both signs, the initial frequency-σp
component of the r = 2 row of note 130 is divisible by p. So that row has loss 1 in the count
(2) of note 130. It costs three more orders and starts at difference 7 + λa > 6. **No A_a
occurs at any difference up to six.** This holds given joins J1 to J3 below, which are
readings and short hand arguments. The computation itself is proved by the program.

* **(i) Finiteness.** Proved (program). It no longer matters, since no A_a is left.
* **(ii) "The top function's scalar is nonzero."** False when the top function would be A_a.
  Its scalar c_a(p) ≡ 0 mod p at every large selected prime. It holds for B_1 (multiplier 1/2,
  leaf r2). For the radial term it holds exactly when −c(M_p/p)N_1 ≢ 0 (leaf r2, formula ★).
* **(iii) Independence by the highest pole.** Proved, and now simpler. Below six the only
  candidates are the radial term (difference 5) and B_1 for each sign (difference 5 + δ_σ).
  These never tie within one sign. A tie of A_a with B_1 cannot happen.
* **The key identity (new, proved by the program).** Let T_l = z^l with z = q_1 + i q_2, and
  χ = δ⁻¹T. Then the part of {T_l1, χ_l2} with no factor ε, at Λ = 1, is

      K0(l1, l2) · W^N / (1 − ε̄W/2) = K0 · (1/N) · y ∂_y (W^N),
      K0 = −3 l1 / (l2 (l2² − 1)),   N = l1 + l2,   W = y·exp(ε̄W/2),  y = e^{iλ}.

  The coefficient at frequency p = N + a is K0 · (p/N) · [ε̄^a y^p] W^N. This has a factor p,
  and every other factor is p-integral.

Program: [the chemlean file](r3-k5-tie-a-a-b1-leading-scalars.chem.py). Run results are in section 8.

## Joins made by reading or by hand (no program checks these)

* **J1. The order table and the loss count.** Note 130 section 1, formula (2), and its table.
  The r = 2 row has two single tides with l_1 + l_2 = p − a, b = 0, k = a, loss 0, d = 0, and
  J_0 = j, with every f B bracket after an exceptional division. A row whose initial component
  is divisible by p has loss 1 and costs 3 more orders. Read, not rederived. Sorry
  `r_two_initial_component_is_a_sum_of_single_brackets`, together with J2.
* **J2. The initial component is built from single inner brackets.** In note 129 section 2 the
  r = 2 term at frequency σp in H_1 comes from normalising the low orders. To second order in the
  tides, any Lie normalising scheme gives a sum of {T_l1, χ_l2} with rational coefficients. Here
  χ_l = δ⁻¹(1 − M)T_l, plus brackets {M T, χ}. The latter have frequency below p. Note 129 is
  read; the Lie series to second order is textbook. This leaf needs only that each term is such a
  bracket, **whatever the coefficients**, because each bracket is divisible by p on its own.
* **J3. Top weight and the plane.** Section 2 below. This is a hand argument, written out in full.
  Sorry `only_the_top_weight_holomorphic_part_contributes`.
* **J4. Complex Kepler and Poincaré variables.** Section 3 below, derived by hand from the
  textbook Kepler equation and Poincaré variables. The linearisation that follows is checked by
  the program (`first_order_kepler_coefficient`).
* **J5. Chain rule.** The program differentiates through W using the implicit derivatives
  −i W_λ = W/den and W_E = W²/(2 den), with den = 1 − EW/2. Both are checked as algebra in
  `implicit_derivatives_of_w`. That they are the derivatives follows from differentiating the
  relation iλ = log W − EW/2. This is one line, by hand.
* **J6.** Rank lifting and the u-chart pole orders, used only in section 7. These are read in
  notes 129 section 7, 130 section 3 and 187 section 2, as in leaf r2.

## Sources

| Source | Status |
| --- | --- |
| Note 130 sections 1 to 4 | read; the table and the loss count are not rederived |
| Note 129 sections 1 to 7 | read; the second-order bracket structure is taken from section 2 |
| Note 187 section 4 | read |
| Leaf r2-g6b-cplus-minus-nonzero-A-a-B1 | read; the B_1 multiplier and formula (★) are reused |
| Kepler equation, Poincaré variables, Lie series to second order | textbook; derived or used in place |
| Lagrange inversion | textbook; **not used** in the proof, only checked at named values as a cross-check |

## 1. (i) The finite set of pairs

Fix the arc and the sign σ. Write d = δ_σ ≥ λ > 0. By J1, A_a first appears at 4 + ad. That is
below six only if aλ < 2, so a < 2/λ (`a_below_six_needs_a_lambda_below_two`). This bound does
not depend on p. The orders 4 + ad increase with a (`one_a_per_sign_per_order`), so each order
has at most one A_a. B_1 appears at 5 + d, and the radial term at 5. A tie of A_a with B_1
below six needs a > 2 (`a_tie_with_b_one_below_six_forces_a_above_two`). After section 5 all of
this is moot for A_a.

## 2. Reduction to one holomorphic bracket (J3, by hand)

**Outer weight.** The tide of multipole l is −c M_l R^(−l−1) Σ_k a_{l,k} (e·q)^(l−2k) |q|^(2k),
with a_{l,0} = binom(2l, l)/2^l. Here e = Y/R. Write e·q = 2G_σ (q·g_{−σ}) + 2G_{−σ}(q·g_σ)
+ e_3 q_3 with G_σ = e·g_σ. A polynomial in e of degree at most l has at most one part of
weight l (in the sense of note 130 section 2), and that part is a multiple of G_σ^l. The relation
e·e = 1 has weight 0, so it cannot create such a part. Only k = 0 reaches degree l. So the G_σ^l
part of the tide is

    −c M_l a_{l,0} R^(−l−1) G_σ^l z_σ^l,      z_σ = 2 q·g_{−σ} = q_1 + σ i q_2.

**The bracket.** The r = 2 row has d = 0, so the bracket is an inner bracket. Outer factors are
constants for it. The result must have outer factor exactly G_σ^(p−a) = G_σ^(l1+l2) (note 130
section 2). Each factor has degree at most l_i in the outer direction, so each must give its own
G_σ^(l_i) part. Therefore the scalar is

    c² M_l1 M_l2 a_{l1,0} a_{l2,0} R^(−(p−a)−2) G_σ^(p−a) × [ the frequency-σp, E_σ^a part of {z^l1, δ⁻¹ z^l2} ],

summed over the splits, with the coefficients of J2. The masses, the binomials and c are
p-integral. M_1 = 0, so l_1, l_2 ≥ 2.

**The plane.** z depends on the inclination only at second order: cos i = 1 − i²/2 enters the
projected position. So the first derivatives of z^l in the inclination variables vanish at zero
inclination, and so do those of δ⁻¹z^l, since H_0 does not see the inclination. The inclination
part of the bracket is a sum of products of such first derivatives, so it is zero there. The
problem is therefore the planar Kepler problem. The final jet has inclination degree 0 (note 130:
the whole factor is E_σ^a).

**The sign.** Take σ = +. The case σ = − is its complex conjugate, and conjugation keeps
divisibility by p.

**Units.** Scaling the inner Kepler problem (μ, reduced mass, Λ ↔ √a) multiplies the bracket by
a constant that does not depend on p. E_σ and ε̄ differ by such a constant.

## 3. Kepler in complex form (J4, by hand)

Take μ = 1. The circle of radius 1 has frequency 1. Let a be the semimajor axis, e the eccentricity,
ϖ the longitude of pericentre, u the eccentric anomaly, β = √(1 − e²), ε = e e^{iϖ} and
ε̄ = e e^{−iϖ}. Put W = e^{i(u+ϖ)}. From z = a e^{iϖ}(cos u − e + iβ sin u) and
M = u − e sin u, λ = M + ϖ:

    z/a = ((1+β)/2) W − ε + ε²/(2(1+β)W),
    iλ  = log W − (ε̄W − ε/W)/2.

(Expand cos u and sin u in e^{±iu} = W e^{∓iϖ}, e^{±iϖ}/W. Then use e^{2iϖ}(1 − β) = ε²/(1 + β).)

**Poincaré chart.** Λ = √a = m², Γ = Λ(1 − β), ζ = √(2Γ) e^{iϖ}, ζ̄ = √(2Γ) e^{−iϖ}. The pairs
(λ, Λ) and (−ϖ, Γ) are canonical, since dM∧dL + dω∧dG = dλ∧dΛ + d(−ϖ)∧dΓ. Then {ζ, ζ̄} = −2i, and

    {f, g} = f_λ g_Λ − f_Λ g_λ − 2i (f_ζ g_ζ̄ − f_ζ̄ g_ζ).

From e² = (Γ/Λ)(2 − Γ/Λ) we get ε = (ζ/m)√(1 − Γ/(2Λ)), and the same for ε̄ with ζ̄.
H_0 = −1/(2Λ²), so δ = {·, H_0} = n ∂_λ with n = Λ^(−3). The derivative is taken at fixed
Λ, ζ, ζ̄.

**The ε-free part.** Top weight means no factor ε. A term e^{imλ} ε̄^k ε^(k') of z^l has
m = l + k − k'. So the frequency-p, degree-a part with k' = 0 is the restriction to ζ = 0.
The bracket needs the first order in ζ. Write E = ζ̄/m, and let W_0 solve iλ = log W_0 − E W_0/2.
At ζ = 0 we have ε̄ = E and W = W_0. To first order in ζ:

    z / Λ² = W_0 + ζ c(W_0),    c = (W²ζ̄² + 4Wmζ̄ − 24m²) / (8m²(2m − Wζ̄)).

This is checked in `first_order_kepler_coefficient`. It uses ε̄ = E(1 − ζζ̄/(8Λ)), ε = ζ/m and
(1 + β)/2 = 1 − ζζ̄/(4Λ), and linearises the λ relation at fixed λ.

Since W_0 = y exp(E W_0/2) with y = e^{iλ}, it is a power series in (E, y). Its E^k coefficient
is y^(k+1) times a rational number whose denominator divides k!: compare the E^k coefficients of
both sides, by induction on k. So W_0^N has p-integral coefficients up to E-degree a < p.

## 4. The bracket in closed form (program)

From here on W means W_0. Every function below is Λ^s W^N times a rational function of W, m, ζ̄,
to first order in ζ. Each derivative is applied to the rational part, with the chain rule (J5).
For example, −i ∂_λ acts as R ↦ (NR/W + R_W)·W/den.

**χ_l2.** Since dλ = den dW/(iW), the zero-mean λ-antiderivative of z^l2 is

    χ_l2 = −i Λ^(2 l2 + 3) W^l2 (C_0 + ζ C_1),
    C_0 = (2(l2+1)m − l2 W ζ̄) / (2 l2 (l2+1) m),
    C_1 = −(−W²l2²ζ̄² + W²l2ζ̄² − 4Wl2²mζ̄ + 4Wmζ̄ + 24l2²m² + 24l2m²) / (16 W m³ (l2 − 1)(l2 + 1)).

The program checks that n ∂_λ χ_l2 = z^l2 at orders ζ⁰ and ζ¹
(`chi_two_solves_the_homological_equation`). Both parts are W^(l2−1) times polynomials in W with
no constant term. So they have no frequency-0 part, and this is δ⁻¹(1 − M) z^l2. In any case, a
frequency-0 addition to χ would change the bracket only at frequencies near l_1, far below p.

**The bracket.** The program checks (`top_weight_bracket_of_two_tides`) that at ζ = 0

    {z^l1, χ_l2} = Λ^(2N+3) W^N · (−6 l1) / (l2 (l2² − 1) m (2m − Wζ̄))
                 = K0 Λ^(2N+2) W^N / den,          K0 = −3 l1 / (l2 (l2² − 1)).

This holds for symbolic l1, l2 and to all orders in ε̄ at once. No truncation in eccentricity is
made, because W is kept exact.

**It is a λ-derivative.** −i ∂_λ W^N = N W^N/den (`top_weight_bracket_is_a_lambda_derivative`). So

    {z^l1, χ_l2} |_(ζ=0, Λ=1) = (K0/N) · y ∂_y (W^N).

## 5. The factor p

Take Λ = 1 and x = ε̄/2. The coefficient of x^a y^p, with p = N + a, is

    K0 · (p/N) · [x^a y^p] W^N.

* [x^a y^p] W^N is p-integral, since a < p (section 3).
* N = p − a lies in [1, p − 1], so it is a unit. K0 has denominator l2(l2 − 1)(l2 + 1) with
  2 ≤ l2 ≤ p − a − 2, so it is a unit too (`k0_and_n_are_units_mod_p`).
* So for a ≥ 1, **every split's bracket is p times a p-integral number.** The weights
  M M a a c² of section 2 are p-integral. The rational coefficients of J2 do not depend on p, so
  they are p-integral for large p. The sum over splits is therefore ≡ 0 mod p.

For a = 0 the factor p/N is p/p = 1, and nothing is gained. This agrees with note 129 section 3,
where the r = 2, L = p row loses its p through the binomial a_{l,0} instead.

**Conclusion (C1).** At every large selected prime and for every a ≥ 1, the initial component of
the r = 2 row is ≡ 0 mod p. By J1 the row has loss 1. Count (2) of note 130 then gives at least
2·2 + λa + 3 = 7 + λa > 6. **The A_a row contributes nothing at any difference up to six.**
Its scalar c_a(p) of note 130 section 2 is 0 in F_p.

The program checks the last step with the real weights at p = 13, 17, 29, 37 and a = 1, 2, 3,
with α = 1/3 (`a_scalar_is_zero_mod_p_at_named_primes`). That is a check at named primes. The
proof is the bullet list above.

## 6. Cross-checks (evidence, not part of the proof)

* **An independent coordinate system.** In a scratch run with sympy (not kept in the repo), I
  computed {z^l1, δ⁻¹z^l2} in Delaunay variables (M, L), (ϖ, G). Kepler's equation was solved as
  a series in e, truncated at degree a + 2, with l1 and l2 symbolic. Coefficient of
  e^{ipλ} ε̄^a, for a = 0, 1, 2, 3:

      K_a = −3 l1 p^a / (2^a a! l2 (l2² − 1)),

  exactly K0 (p/2)^a / a!. This matches section 5 with the Lagrange value
  [x^a y^p] W^N = N p^(a−1)/a!. The same run checked that {z^l1, z^l2} = 0 at every frequency
  through degree a, and that no component has a negative power of e. It also checked the Jacobi
  identity {T_1, χ_2} − {T_2, χ_1} = δ{χ_1, χ_2} at a = 1.
* **The B_1 row.** For one tide l = p − 1, the extremal coefficient of z^l at y^p ε̄ is
  l(l+1)⁰/2 = (p − 1)/2 (`w_power_coefficients_match_lagrange_at_named_values` at small values;
  in general it is Lagrange). This is the multiplier (p − 1)/2 of note 130 section 2 and leaf r2.
  So the chart and the normalisation here agree with the B_1 computation that was proved before.
  B_1 is not divisible by p: the one-tide coefficient has p^(a−1), not p^a.
* **Why p^a.** In the ε-free sector, i λ = log z − ε̄z/2 (at Λ = 1). Eccentricity acts there as
  a shift of the mean longitude. A frequency-p function then picks up p once for each power of ε̄.
  For two tides the circular answer is itself a λ-derivative. For one tide it is not, which
  costs one p.

## 7. What this does to (ii), (iii) and note 187

**(ii), corrected.** At a first order ρ < 6, the functions with possibly nonzero scalars are the
radial term (ρ = 5 only) and B_1^σ (ρ = 5 + δ_σ). The B_1 scalar is nonzero for finite v_σ (leaf r2).
The radial scalar is −i c (M_p/p) N_1(t^p) (leaf r2, ★). It is present at difference exactly 5
or absent below p/l. No A_a scalar is ever nonzero below difference seven. So "the top
function's scalar is nonzero" is true when the top function is B_1, and true by definition for
the radial term when it is present. When the top function would be A_a, the statement is false:
the scalar is 0.

**(iii), simplified.** Take any relation Σ c_f f = constant among the radial term, B_1^+ and B_1^−.
* The radial term is the only one with a cubic pole at u = ±i, so its coefficient is 0.
* At a zero of G only B_1^+ has a pole, of order exactly 2, so its coefficient is 0. The same
  holds for B_1^− at the zeros of F.
* The zeros of G and F are disjoint and avoid ±i (J6; checked for the exact example of leaf r2).

The question of A_a against lower orders no longer arises. The previous attempt's lemma
("independence for every equal-order subset, whatever the A_a scalars") stays true but is no
longer needed.

**Repair of note 187 section 4 (not made, as instructed):**
* Replace "at most one A_a for each sign" by "no A_a: the r = 2 row has loss 1 (this leaf)".
  Delete the sentences on 4 + aδ_σ = 5 + δ_σ < 6 and on the higher pole of A_a.
* The finite list below six is radial and B_1^±. The final step stands: B_1 nonzero forces
  5 + δ_σ ≥ 6, so δ_σ ≥ 1 or v_σ = ∞.
* At difference six, note 130 section 4 lists "A_a with aδ_σ = 2". By (C1) these are absent too,
  since 7 + λa > 6. Only B_1 with δ_σ = 1 is left.
* Note 129 section 7, row two (the function 1/G at s³): the same identity with a = 1 shows its
  scalar is ≡ 0 mod p. Note 129 did not need it nonzero, so nothing there breaks.

## 8. Program and checks

`uv run chemlean three_bodies/leaves/r3-k5-tie-a-a-b1-leading-scalars.chem.py` passes 14
theorems: 9 rest on assumptions (the nonzero denominators they are given), and 2 rest on sorry.
It reports "not finished" because of the sorries. `--sorries` lists exactly two:

* `r_two_initial_component_is_a_sum_of_single_brackets` (J1 and J2: reading of notes 129 and 130,
  and the textbook Lie series);
* `only_the_top_weight_holomorphic_part_contributes` (J3: the hand argument of section 2).

Neither sorry stands for a computation. The bracket identity, the homological equation, the
linearised Kepler coefficient and the unit checks are proved by the prover for symbolic
l1, l2, W, ζ̄, m. The series checks are exact, at named values.

## 9. Status

| Claim | Verdict |
| --- | --- |
| (i) finitely many pairs (a, order), independent of p | **proved** (program), given J1 |
| (ii) top function's scalar nonzero mod large p | **false for A_a**: c_a(p) ≡ 0 for all a ≥ 1, at all large selected p (given J1 to J3). True for B_1 (leaf r2). For radial, see leaf r2 (★) |
| key identity {z^l1, δ⁻¹z^l2}_(ε-free) = (K0/N) y∂_y W^N | **proved** (program), given J4 and J5 |
| (iii) independence modulo constants below six | **proved**, given J6; with no A_a the list is radial and B_1^± |
| "no A_a with a > 2 exists" (refuted by count in leaf r2) | now **true for every a ≥ 1**, by divisibility rather than by counting |

## 10. What is open

* J1 and J2 are readings of notes 129 and 130. In particular, the r = 2 initial component is a
  combination of single brackets {T_l1, χ_l2}, and the loss rule of (2) applies to it. A direct
  check would rewrite note 129 section 2 for the r = 2 row with the scheme of note 74. I did not
  read note 74.
* J3 is a hand argument. It is short, but no program checks the reduction from the tide to z^l.
* The Delaunay cross-check is a sympy run in a scratch directory, for a ≤ 3 only. It is
  evidence, not proof.

I changed no other file.
