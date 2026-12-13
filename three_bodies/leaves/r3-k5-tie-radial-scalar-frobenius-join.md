# r3-k5. The radial scalar is a Frobenius image of the first component

Serves N1 = 0 and the Wieferich cases of note 187. Kind: computation. Discharges the sorry
`radial_scalar_is_frobenius_of_first_component` of leaf `r2-g6b-cplus-minus-nonzero-A-a-B1`,
down to five read joins (NF, OR, ID, AR, W0 below). Second attempt. It replaces the first.

Program: [the chemlean file](r3-k5-tie-radial-scalar-frobenius-join.chem.py). It runs: 29
theorems, 5 sorries, 7 theorems resting on them. I ran `--sorries` on this file only. It lists
exactly NF, OR, ID, AR and W0. I did not run it on `general_theorem.chem.py`, and I ran neither
the test suite nor ruff, as the task says.

**Status: proved given five read joins.** This time formula (3) of note 129 is rederived. Its
three parts were open in the first attempt (S1, S2, S3). Now:

* **S1 is proved, exactly.** The frequency-σp part of the tide of degree p is
  −c M_p λ_p G_σ^p R^(−2p−1) e^(iσpθ), with λ_p = binom(2p,p)/2^p = 1 mod p. This holds as an
  identity, before reducing mod p (section 2).
* **S2 is proved from the recurrence of notes 126 and 129.** The recurrence comes from the Lie
  transform (section 3). Its closed form has j+1 divisions by (iσp) and j+1 flow derivatives B₀.
  B₀ is the outer Kepler flow derivative D. It is not "±D". The sign conventions of δ and of the
  bracket give only a factor common to both columns. So the column ratio is (−1)^(j+1) whatever
  the conventions are. This also proves J3 (n = k) of leaf `r3-k5-tie-single-convention-derivation`
  for the radial row.
* **S3 is reduced to the order rules and one vanishing row.** I derive inequality (2) of note 129
  and search every row at order ≤ N−1. Two rows survive. One is the main row. The other
  (r = 2, b = 1, L = p−1, k = 1) needs the ideal argument of note 129 section 3 (join ID). The
  losses used in the count are proved from a Legendre lemma (section 4).
* **S4 is reduced.** The selected-prime reduction of note 124 section 4 is now read, and its
  elementary step is reproduced. What is left is that the descent arc is algebraic over a number
  field (AR).
* **S5 is unchanged.** It is the read join W0.

**Result.** On the apsidal arc, modulo a selected prime p, row m = j+1 of the radial term is

    −c (M_p/p) i^m e_1(t^p) D^m(1/R)   for m even,      0 for m odd,                   (R)

up to a unit common to both columns and to all rows of one j. In 187's signed time
c₊ − c₋ = −i c (M_p/p) e_1(t^p). The first term is at t-degree 0, which is difference exactly 5.
Otherwise it is at t-degree p or more, which is difference at least 5 + p/l, above 6. It is never
first in (5, 6].

## Joins made by reading (no program checks these; each is a named sorry)

* **NF. The normal form scheme.** The Hamiltonian is normalized exactly below the cutoff 7p/6.
  The result is H_i + Z₀ + H₁. Every coefficient through order N is integral at p, except for
  divisions by frequencies ±p. Z₀ = f B + (terms that contain tides). The high generators do not
  interact, since twice the cutoff exceeds N. The low inverse steps are integral and raise order.
  Note 129 section 2, note 126 section 1, note 74 section 2 (factorials and chart denominators
  below p). **Read.** The integrality of the chart is not rederived. The recurrence that follows
  from NF *is* derived here (section 3).
* **OR. Order rules and the frequency bound.** A tide of degree l has order 2l+2. An inner
  bracket adds no order, an outer bracket adds 1, and an f B bracket adds 3. Taylor degree a
  costs 5a. The jet degree is k ≤ b+a. Frequencies obey |h| ≤ (angular degree) + k, by rotation
  equivariance (note 74 (2)). Note 74 sections 1 and 3, note 129 section 2. **Read.** The +3 of an
  f B bracket is checked here: D has weight +3 (section 3).
* **ID. The b > 0 row vanishes.** The row r = 2, b = 1, L = p−1, k = 1 is zero at the circle. The
  mean quadrupole preserves the ideal of functions that vanish at zero eccentricity. Note 129
  section 3, last paragraph, and note 74 section 4. **Read, not rederived.**
* **AR. The arc.** The descent gives e(t), z(t) as algebraic power series over a number field
  that contains i, with finitely many denominator primes. Note 124 section 4 and note 74 section
  6 (the series step): **read**. That the descent of notes 186 and 187 produces such an arc:
  read in note 187 section 2. Note 186 is **not read**.
* **W0. w = 0 on the arc.** The apsidal family imposes Y·V = 0 as an identity in t. Note 187
  section 2 ("impose the identity w = 0"). **Read.**

## Sources

| Source | Status |
| --- | --- |
| Note 129 sections 1 to 5 | read in full; (3) rederived here, given NF, OR, ID |
| Note 126 section 1 (recurrence, B₀, division by σ i p) | read |
| Note 74 sections 1 to 5 | read |
| Note 124 section 4 (reduction to the prime field) | read; its elementary step reproduced |
| Note 187 sections 1 to 4 | read |
| Leaf r2-g6b-cplus-minus-nonzero-A-a-B1, joins and section 1 | read |
| Leaf r3-k5-tie-single-convention-derivation | read (md) |
| Notes 127, 128, 186 | **not read**; nothing here rests on them (127's lemma is proved in section 4) |
| Legendre generating function (1−2xt+t²)^(−1/2) | textbook, used for M_l |
| Lucas, Fermat, (x+y)^p = x^p + y^p mod p | textbook, proved in place |
| Wieferich primes 1093, 3511 (base 2) | known; found here by exact search |
| Silverman (1988), on infinitely many non-Wieferich primes under abc | **quoted only**; nothing rests on it |

## 1. The statement, corrected

Three points of the task statement change. The first attempt found them too.

1. **M_p is not a^p + b^p − (a+b)^p.** Note 129 uses M_l = α(−γ)^l + γα^l, with α+γ = 1. Write
   α = a₁/s, γ = a₂/s, s = a₁+a₂. Then for odd p,
   M_p = αγ(α^(p−1) − γ^(p−1)) = a₁a₂(a₁^(p−1) − a₂^(p−1))/s^(p+1). With the Fermat quotient
   q(a) = (a^(p−1)−1)/p this gives M_p/p = a₁a₂(q(a₁) − q(a₂))/s^(p+1) mod p.
2. **The formula holds on the apsidal arc.** Off w = 0 the odd rows survive, with scalar
   h₊ − h₋ = −i e_2(t^p) and not e_1.
3. **"Up to the common unit" is needed.** My derivation gives a factor f^j and a sign (±1)^(j+1).
   Both are common to the two columns (section 3). Note 129 hides these as "the common −1/f".

## 2. The initial component (S1, proved)

**The tide.** On |q| = 1, U = −c Σ_l M_l R^(−l−1) P_l(Y·q/R). This comes from the Legendre
generating function for 1/|Y − aq| with a = −γ and a = α. The dipole cancels, since M₁ = 0.
(`tide_mass_moment_and_dipole`.)

**The frequency-σp part, exactly.** Write q = Σ_σ g_σ e^(iσθ), with g_σ = (1, −σi, 0)/2, and
G_σ = Y·g_σ. Then Y·q = G₊e^(iθ) + G₋e^(−iθ). P_p has only monomials x^n with n ≤ p and n ≡ p
mod 2. The monomial x^n has frequencies 2k−n, for 0 ≤ k ≤ n. These reach ±p only when n = p and
k ∈ {0, p}. So the frequency-σp part of P_p(Y·q/R) is λ_p (G_σ/R)^p, where λ_p is the top
coefficient of P_p:

    λ_p = binom(2p,p)/2^p.

There is no other term. This is an identity, not a congruence
(`single_tide_sigma_p_part_is_exactly_lambda_G_sigma_to_the_p`, exact for p < 60, and the
argument above is general). Hence

    H₁^σ = −c M_p λ_p G_σ^p R^(−2p−1) e^(iσpθ).                                      (I)

**One factor p.** binom(2p,p) = 2 mod p, by Lucas, or by Vandermonde's sum of squares. And
2^p = 2 mod p. So λ_p = 1 mod p (`top_coefficient_of_legendre_p_is_one_mod_p`, checked for
p < 3000). Also p divides M_p, by Fermat, for every prime p that does not divide a₁a₂s (all large p). So H₁^σ/p = −c (M_p/p) G_σ^p R^(−2p−1) e^(iσpθ) mod p.
This is the "loss = 1" of the main row, and it gives the constant of (3).

At jet degree k = 0, (I) is the whole frequency-σp part of H₁ that uses one tide and no other.
Every low generator contains a tide. So brackets of U_p with low generators have b ≥ 1. They
belong to other rows (section 4).

## 3. The divisions (S2, proved from the recurrence)

**The recurrence.** Take NF. Let χ be the sum of the high generators, and use the transform
F ↦ exp({·, χ})F. Terms of degree 2 in χ, and {H₁, χ}, have order ≥ twice the cutoff, which is
more than N. So through order N:

    exp({·,χ})(H_i + Z₀ + H₁) = H_i + Z₀ + H₁ + {H_i, χ} + {Z₀, χ}.

Let δχ = −{H_i, χ}, the inner Kepler derivative (the sign is a convention; see below). The high
part is normalized when H₁ − δχ + {Z₀, χ} = M H₁. {Z₀, ·} preserves frequency, since Z₀ is a
mean and the Poisson matrix does not depend on θ. So

    χ = δ⁻¹[(1−M)H₁ + {Z₀, χ}],          f J ∋ Z₀ + M H₁ − {Z₀, χ},

where the second line is exp(−{·,χ}) applied to Z₀ + M H₁. This is note 129 section 2 and note
126 section 1, now derived from NF.

**Solving it.** On e^(iσpθ)F, with F a function of the outer and slow variables, δ = θ'∂_θ
multiplies by iσp, since θ' = a₀^(−3) = 1 on the circle. In physical units B is outer only. So
{fB, F} = ∓ f B₀F, where B₀ = V·∂_Y − KY/R³·∂_V. This B₀ is the generator of the outer Kepler flow,
so B₀ = D, the time derivative along that flow, with no sign ambiguity. Take only f B brackets
(J₀ = j+1, b = 0). By induction, χ_n = (∓f B₀/(iσp))^n H₁^σ/(iσp), and the last bracket gives

    −{fB, χ_j}/f = −(∓1)^(j+1) f^j (iσp)^(−(j+1)) B₀^(j+1) H₁^σ.                       (II)

The program checks (II) exactly over Gaussian rationals. It checks both sign conventions for δ,
both for the bracket, both σ, j = 0 to 5, p = 5, 7, 13, and two choices of H
(`recurrence_gives_j_plus_one_divisions_and_j_plus_one_flow_derivatives`). The counts:

* **j+1 divisions, j+1 derivatives (n = k).** The first division acts on H₁. Then each bracket is
  followed by a division, except the last bracket. This is the count that the convention leaf
  took by reading (its J3). The "integral of a force" count n = k+1 does not occur. The final
  −{Z₀, χ} supplies one derivative and no division.
* **Column ratio (−1)^(j+1).** The conventions of δ and of the bracket give (±1)^(j+1). That
  factor is the same for σ = ±1. The σ-dependence is σ^(−(j+1)) = σ^(j+1) only
  (`column_ratio_is_minus_one_to_the_j_plus_one_whatever_the_conventions`). In note 129's
  normalization the factor is (−1/(σi))^(j+1) = (σi)^(j+1), since −1/(σi) = σi.
* **Order.** D has weight +3 in s (u = 1/R weighs 2, h = Y·V weighs −1, v = V·V weighs 2). So
  each f B bracket adds 3, and the main row has order 2p+2+3J₀ = N−1 at J₀ = j+1
  (`each_flow_derivative_raises_the_order_by_three`).

**The p-th power leaves the brackets.** B₀(g^p F) = g^p B₀F + p g^(p−1)(B₀g)F. A term in which B₀
hits G_σ^p or R^(−2p) = (Y·Y)^(−p) gains a factor p. It then vanishes in p^j J mod p. So mod p,
B₀^(j+1)(G_σ^p R^(−2p) R^(−1)) = G_σ^p R^(−2p) B₀^(j+1)R^(−1)
(`pth_power_leaves_the_flow_brackets_mod_p`). Then evaluate at θ = 0 (the launch, with q = (1,0,0)
at a = 0), Y = e, V = z, R = 1. With (I), (II) and one factor p from M_p,

    p^j J_(N−1) = (unit) · (−c)(M_p/p) Σ_σ (−1/(σi))^(j+1) (e·g_σ)^p (B₀^(j+1)R⁻¹)(e,z)  mod p,

where the unit is common to both σ. This is (3) of note 129, given that the main row is the only
row (section 4). Along the arc, Q and U enter only with s⁵. So the s^(N−1) coefficient is this
same expression at (e(t), z(t)), as a series in t.

## 4. Only the main row (S3, reduced to OR and ID)

**Inequality (2).** A row has r tides of multipole sum L in its initial component. It also has b
further tides, Taylor degree a, jet degree k ≤ b+a, J₀ brackets with f B, and d outer brackets
between parts that both contain tides (0 ≤ d ≤ r+b−1, and d = 0 if J₀ = 0). It survives in p^j J
mod p only if J₀ + b ≥ j + loss. By OR its order is 2L+2r+6b+3J₀+d+5a. Subtract
3(J₀+b−j−loss) ≥ 0 from "order ≤ N" to get

    2r + 3b + 5a + 2(L−p) + 3·loss + d ≤ 6,

which is (2) of note 129 rewritten (`inequality_two_of_note_129_follows_from_the_two_counts`).
For order ≤ N−1 the right side is 5.

**The losses (proved, given OR).**

* *Lemma (Legendre drop).* For n < p, P_n mod p has degree ≤ p−1−n. Proof:
  P_n(x) = Σ_k binom(n,k) binom(n+k,k) ((x−1)/2)^k. If n+k ≥ p, with k ≤ n < p, then p divides
  (n+k)! once and does not divide n! k!. So p divides binom(n+k,k).
  (`legendre_below_p_drops_degree_mod_p`, exact for p < 60.) This is the "reduces to
  P_(p−1−L)" of note 129, which cites note 127. I did not read note 127. The lemma is proved here
  instead.
* *r = 1, L = p.* p divides M_p, so loss = 1.
* *r = 1, p−k ≤ L < p.* Mod p the angular degree is ≤ p−1−L. So the frequency is ≤ p−1−L+k < p
  (since k ≤ L). The frequency-σp part is divisible by p, so loss = 1.
* *r = 2, L = p, k = 0.* Take l₁ > l₂. Then l₁ ≥ (p+1)/2, and the reduced total degree is
  (p−1−l₁) + l₂ = 2p−1−2l₁ ≤ p−2 < p. So loss = 1.
  (`losses_for_one_tide_below_p_and_two_tides_summing_to_p`.)

The step from "angular degree" to "frequency" is the rotation bound of OR, applied mod p. It
holds because the brackets are equivariant and have integral coefficients.

**The search.** The program lists every (r, b, a, k, L, J₀, d) with the losses above, survival,
and order ≤ N−1. It uses p = 101, 103, 107 and j = 3 to 8, with ranges wider than (2) allows.
Exactly two rows remain, both at order exactly N−1 (`rows_at_order_N_minus_one_and_below`):

    main row:  r = 1, b = 0, a = 0, k = 0, L = p,   J₀ = j+1, d = 0, loss = 1;
    b-row:     r = 2, b = 1, a = 0, k = 1, L = p−1, J₀ = j−1, d = 0, loss = 0.

Nothing is below N−1. The b-row is the second case of note 129's list, and it vanishes by ID.
Both losses matter. Without the r = 2 loss, the row r = 2, L = p would survive. Without the
r = 1 loss below p, rows with L = p−1 would survive.

The search covers sample p and j. The general statement is the hand inequality above: (2) with
5 on the right leaves finitely many (r, b, a, k, L−p, d) independent of p and j, and the search
lists them.

## 5. The radial function is even (proved)

With u = 1/R, h = Y·V, v = V·V: D u = −h u³, D h = v − K u, D v = −2K h u³. Each rule flips the
parity of the h-degree. So every monomial of D^m u has h-degree ≡ m mod 2. Hence D^m(1/R) = 0 on
h = 0 for odd m, and is nonzero there for even m (m ≤ 12 in the program). At R = 1, v = 2K this
gives D²u = 3w²−K and D³u = 5w(2K−3w²), the formulas of note 129 section 5. By W0 the functions
D^m(1/R)(e(t), z(t)) vanish as series for odd m.

## 6. Selected primes (AR, plus a step reproduced from note 124)

By AR all the coefficients of the arc, i, and the required reciprocals lie in one number field,
in a ring O[1/d]. Note 124 section 4 gives infinitely many primes p with a ring map O[1/d] → F_p.
Take an integral primitive element with monic minimal polynomial F. Given finitely many primes
with product M and an a with F(a) ≠ 0, the number F(a + M F(a) k)/F(a) is 1 mod M. For large k it
has a prime factor outside the list, at which F has a root (`schur_step_gives_a_new_prime_with_a_root`
checks the congruence on examples; the argument is general). Since i maps to a root of x²+1, every
selected prime has p ≡ 1 mod 4 (checked p < 2000). A nonzero algebraic number whose reciprocal was
adjoined stays nonzero at every selected prime.

## 7. Signs and the Frobenius step (proved)

By section 3, row m = j+1 is, up to the common unit,
−c (M_p/p) Σ_σ (σi)^m h_σ D^m(1/R), where h_σ = (e·g_σ)^p. This equals
−c (M_p/p) i^m [h₊ + (−1)^m h₋] D^m(1/R).

* m odd: D^m(1/R) = 0 on the arc (section 5). The row is zero.
* m even: the bracket is h₊ + h₋.

In signed time, d^j/dT^j f'(σT) = σ^j f^(j+1)(σT). So the scalar of f'(σT) in column σ is
c_σ = −c (M_p/p) iσ h_σ. At an apsis f is even, so f'(σT) = σf'(T), and
c₊f'(T) + c₋f'(−T) = (c₊ − c₋)f'(T), with c₊ − c₋ = −i c (M_p/p)(h₊ + h₋)
(`sign_convention_signed_time_equals_row_sum_for_even_rows`,
`sigma_squared_makes_the_signed_time_difference_a_sum`).

**Frobenius.** Reduction is a ring map, so the reduction of (e·g_σ)^p is the p-th power of the
reduction of e·g_σ. That series lies in F_p[[t]] (section 6). For h in F_p[[t]],
h(t)^p = h(t^p) (Fermat on each coefficient, and (x+y)^p = x^p + y^p). Since g₊ + g₋ = (1,0,0),

    h₊ + h₋ = (e·g₊ + e·g₋)(t^p) = e_1(t^p).

This gives (R), and c₊ − c₋ = −i c (M_p/p) e_1(t^p)
(`pth_power_of_a_prime_field_series_is_its_value_at_t_to_the_p`,
`the_two_projections_add_to_the_first_component`).

## 8. The dichotomy, and the exact vanishing (proved, given (R))

Let κ_p = −c (M_p/p) in F_p and N_1 = e_1(0). The scalar κ_p e_1(t^p) has terms only at t-degrees
0, p, 2p, and so on. Exactly one of two cases holds.

* **(a)** κ_p N_1 ≠ 0 in F_p. Then there is a term at t-degree 0, which is difference exactly 5.
* **(b)** κ_p N_1 = 0 in F_p. Then there is no term below t^p, that is, below difference
  5 + p/l. This is above 6 when p > l.

So the radial term is first at difference 5, or is absent through (5, 6]
(`radial_scalar_series_is_present_at_zero_or_absent_below_p`).

**When κ_p = 0.** With a₁ ≠ a₂ and p not dividing a₁a₂s, κ_p = 0 iff q(a₁) = q(a₂) mod p, that is
(a₁/a₂)^(p−1) = 1 mod p². So p is a Wieferich prime to base a₁/a₂. For α = 1/3 (base 2) the
search finds exactly 1093 and 3511 below 4000. Only 1093 is selected, since 3511 = 3 mod 4. For
α = 1/8 (base 7), p = 5 is one (`named_wieferich_cases`,
`quotient_vanishes_exactly_at_wieferich_primes_to_base_a1_over_a2`). Whether there are infinitely
many is open. Nothing here uses either answer.

**When N_1 = 0 mod p.** If N_1 = 0 exactly, this holds at every p. Then the scalar starts at
t^(p·ord e_1) or is zero. If N_1 ≠ 0, adjoin 1/N_1 in AR. Then N_1 ≠ 0 at every selected prime.

So at each selected prime, the first term is at t^0 iff p does not divide N_1 · (M_p/p) in F_p.

## 9. What 187 gets, and what is open

At each fixed selected prime the radial column is present at difference 5 or absent below
5 + p/l. This is J1 of leaf `r3-k5-tie-wieferich-per-prime-audit`. It now rests on NF, OR, ID, AR
and W0 only, all of them joins to notes of this repository, read. Nothing needs "κ_p N_1 ≠ 0 at
all large p", which is false when N_1 = 0.

Open, and stated precisely:

* **ID** is the only real gap left in the count. At order N−1 it must kill exactly one row:
  r = 2, b = 1, L = p−1, k = 1. Note 129 argues this with the eccentricity ideal. I read the
  argument and did not redo it.
* **NF and OR** are the normal form and the order rules of notes 74, 126 and 129. The recurrence
  and its closed form are derived here. The integrality of the chart is not.
* **AR and W0** are the descent's output, as note 187 states it.
* **Scope.** This is (3) of note 129, for a circular binary. Note 187 section 4 works in the
  nearly circular series of note 130. That its radial term has the same structure is read in the
  r2 leaf (its join 4). I did not check it against note 130.

I changed no other file.
