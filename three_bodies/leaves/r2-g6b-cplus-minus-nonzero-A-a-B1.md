# r2. A_a, B_1 and the radial scalar (H773, note 187 section 4)

Serves G6b-apsidal / H773. Kind: computation. Round 2, second attack.

**Result: refuted as stated, with corrected statements.** The refutation of "c₊ − c₋ ≠ 0 at all large selected primes" rests on the case N₁ = 0 and on join 4 (a sorry). A single Wieferich prime such as 1093 does not refute "sufficiently large"; for N₁ ≠ 0 the question is open. Two of the four claims are
false as written. The corrected forms are proved, given two named readings.

* **Counting** (4 + aδ = 5 + δ < 6 forces δ < 1 and a > 2). Proved by the program.
* **"No A_a with a > 2 exists"** at the fixed power 2 + λ. Not excluded by the count whenever λ < 2/3. That an A_a with a > 2 actually occurs is not shown.
* **B_1 leading scalar nonzero.** Proved for every finite δ_σ > 0. The multiplier is
  rederived here by hand. Its value mod p is exactly 1/2. Only the structure of the
  scalar (note 130 section 2) is taken by reading.
* **c_+ − c_- ≠ 0 at all large selected primes.** False. The new point of this round
  is an exact formula. Modulo a selected prime p,

      c_+ − c_-  ≡  −i·c·(M_p/p)·N₁(t^p)                                         (★)

  (up to the common unit of (3) in note 129). Here N₁(t) is the first binary-axis
  component of the outer position series e(t), and N₁(0) = N₁ is that component of the
  launch direction N. So the claim fails at **every** prime when N₁ = 0. Such launches
  meet every hypothesis of note 187; an exact example is checked. When N₁ ≠ 0, the claim
  fails exactly at Wieferich-type primes of the mass ratio, for example p = 1093 for
  α = 1/3. Whether there are infinitely many such primes is an open problem.
* **Why 187 survives.** By (★) the radial term is present at difference exactly 5, or it
  is absent through every difference below p/l. It is never first at a difference in
  (5, 6]. This settles the "order six" warning of the first attempt.

Program: [the chemlean file](r2-g6b-cplus-minus-nonzero-A-a-B1.chem.py). It runs: 21
theorems, 2 sorries (both named below).

## Joins made by reading (no program checks these)

1. **The order table.** A_a first appears at difference 4 + aδ_σ and B_a at 5 + aδ_σ,
   measured from 2p+3j, with δ_σ = λ + v_σ. From note 130 sections 1 and 3. Read, not
   rederived.
2. **The bound on a.** From (2) of note 130 with r = 2, b = 0, L = p − a:
   4 + λa ≤ 6. Read, not rederived.
3. **The structure of the B_1 scalar.** It is the frequency-σp part of the top Legendre
   term of the multipole p − 1, times (e·g_σ)^p E_σ, after removing the common factors of
   (4) in note 129 and one factor p. Note 130 section 2, read. The extraction of the
   common factors is quoted, not rechecked. Sorry `b_one_scalar_structure_from_note_130`.
   The multiplier inside it is rederived in section 2 below.
4. **The radial residue.** Formula (3) of note 129, statement read, derivation quoted.
   Together with the signed-time convention of note 187 section 2 it gives (★). Sorry
   `radial_scalar_is_frobenius_of_first_component`.
5. **The list of base functions.** That at a first order below six the only functions are
   the radial one, A_a = R^(2a−2)/G_σ^a, and B_1 = B₀(R/G_σ). From note 187 section 4 and
   note 130 section 2. Read. Their pole orders are recomputed by hand in section 4.
6. **Selected primes.** Primes at which all used denominators are units, i lies in the
   prime field, and reduction lands in the prime field F_p (note 129 section 5: "reduce to
   the prime field as in note 124", and its use of (e·g_σ)^p = e·g_σ). Read in 129, not in 124.

## Sources

| Source | Status |
| --- | --- |
| Note 187 sections 1 to 4 | read |
| Note 130 sections 1 to 4 | read; the order table and the extraction are not rederived |
| Note 129 sections 3 to 5 | read (formulas (3), (4), the j = 1, 2 argument) |
| Note 124 | not read; only its role as cited by 129 |
| Kepler expansion to first order in e | textbook; rederived in the program from E = M + e sin M |
| Fermat, Wilson-type congruence, (x+y)^p ≡ x^p + y^p mod p | textbook; proved in place where used |
| Wieferich primes 1093, 3511 for base 2 | known values; checked here by exact computation |
| Silverman (1988): abc implies infinitely many non-Wieferich primes | **quoted only**; nothing rests on it |

## 1. The counting (proved)

Fix a sign σ and write δ = δ_σ > 0, finite. By join 1 the orders are 4 + aδ for A_a and
5 + aδ for B_a.

* Orders grow with a (`a_a_orders_increase_with_a`, `b_one_starts_before_every_higher_b`).
  So for one sign at most one A_a occurs at a given order, and B_1 comes before every B_a
  with a ≥ 2.
* A tie A_a = B_1 means 4 + aδ = 5 + δ, that is (a − 1)δ = 1
  (`tie_equation_is_a_minus_one_times_delta_equals_one`). Its order is 5 + δ, below six
  iff δ < 1 (`tie_below_six_forces_delta_below_one`). Then a > 2
  (`tie_with_delta_below_one_forces_a_above_two`).
* a = 1 never ties (`a_equal_one_never_ties`). a = 2 ties only at δ = 1, order 6
  (`a_equal_two_ties_only_at_order_six`). For a ≥ 3 the tie is at δ = 1/(a − 1) ≤ 1/2
  (`delta_at_a_tie_is_one_over_a_minus_one`).

So the line "4 + aδ_σ = 5 + δ_σ < 6, then δ_σ < 1 and a > 2" of note 187 is correct.

**"No A_a with a > 2 exists" is not supported as stated.** The count allows it; whether such an A_a occurs is not shown. An A_a below six needs aδ < 2, and
δ ≥ λ, so aλ < 2. A value a ≥ 3 below six needs 3λ < 2
(`a_above_two_below_six_needs_lambda_below_two_thirds`), and is allowed by the count
for every λ < 2/3. Since λ ≤ min(1, 2ε), this covers every ε < 1/3. Example: λ = 1/2,
δ = 1/2, a = 3 gives 4 + 3/2 = 5 + 1/2 = 11/2 < 6 (`tie_example_lambda_one_half_a_three`).
Only λ = 1 leaves a = 1 alone (`lambda_one_allows_only_a_below_two`). Note 187 does not
make this claim; it only says the tie forces a > 2. The count does not say whether
the scalar of such an A_a is nonzero. Section 4 shows the argument does not need to know.

**(C1, proved.)** At a first order ρ < 6 and a sign σ with δ_σ finite: B_1 occurs only if
ρ = 5 + δ_σ; A_a only for the single a with aδ_σ = ρ − 4; a tie forces a ≥ 3 and
δ_σ = 1/(a − 1), hence λ ≤ 1/2.

## 2. The B_1 leading scalar (proved, given join 3)

**(C2.)** Let v_σ be finite. At every large selected prime the B_1 coefficient on the arc
has nonzero leading term, at difference exactly 5 + δ_σ. This holds for every finite
δ_σ > 0, so in particular in (0, 1).

By join 3 the scalar is a product of four pieces. Each is nonzero mod p.

**(i) The common factors** of (4) in note 129: −1/f with f = c/K, and powers of i. Units
for large p.

**(ii) (e·g_σ)^p.** In the prime field (join 6), Fermat on coefficients and
(x + y)^p ≡ x^p + y^p give, for a series h(t) = Σ h_k t^k with h_k in F_p,

    h(t)^p ≡ Σ h_k^p t^(kp) = h(t^p).

So (e·g_σ)^p ≡ (e·g_σ)(t^p). Its constant term is A = N·g₊ or C = N·g₋ in the notation of
note 187. Both are nonzero algebraic numbers, so nonzero mod p for large p. The rest of the
series sits at t-orders ≥ p, which is beyond every fixed difference.

**(iii) E_σ.** Its leading coefficient is nonzero because v_σ is finite. It is algebraic,
so nonzero mod p for large p.

**(iv) The multiplier.** I rederive the claim of note 130 section 2 here.

*Which term.* The tide of multipole L = p − 1 is a sum of terms
(Y·q)^(L−2k) |q|^(2k) |Y|^(2k) over R^(...), with the top term k = 0 carrying the top
Legendre coefficient. At first order in inner eccentricity, the position q has parts at
frequencies ±1 (circle), ±2 and 0 (from E), and |q|² has parts at ±1 only. A product of
p − 1 − 2k factors of Y·q and k factors of |q|², linear in E, reaches frequency at most
p − 2k. Frequency σp therefore needs k = 0 and the E-part at frequency 2σ in exactly one
of the p − 1 factors. That gives (p − 1) choices, times G_σ^(p−2) times the frequency-2σ
coefficient.

*The frequency-2σ coefficient.* Kepler's equation E = M + e sin M, to first order in e,
gives x = cos M + (e/2) cos 2M − 3e/2 and y = sin M + (e/2) sin 2M
(`kepler_first_order_in_eccentricity_x`, `..._y`; the first-order Taylor step is by hand).
With the eccentricity vector at angle ϖ and mean longitude θ, the complex position is
z = e^(iθ) + (ε̄/2) e^(2iθ) − 3ε/2, where ε = E₁ + iE₂. Splitting z into x and y, the
frequency +2 part of (x, y) is (ε̄/2)·(1, −i)/2 = g₊·E₊/2, with E₊ = E₁ − iE₂. The −
frequency is the complex conjugate. This matches "g_σ E_σ/2" in note 130.

*The value mod p.* The multiplier after removing E_σ and one p is

    M_(p−1) · [binom(2p−2, p−1)/p] / 2^(p−1) · (p − 1)/2.

* M_(p−1) = αγ^(p−1) + γα^(p−1) ≡ α + γ = 1 by Fermat.
* binom(2p−2, p−1)/p ≡ −1. Proof: (2p−2)! = (p−1)! · p · ∏_{k=1}^{p−2} (p + k), and
  ∏ (p + k) ≡ (p − 2)! mod p. So binom/p = ∏(p + k)/(p − 1)! ≡ (p−2)!/(p−1)! =
  1/(p − 1) ≡ −1. In particular p divides binom(2p−2, p−1) exactly once.
* 2^(p−1) ≡ 1, and (p − 1)/2 ≡ −1/2.

So the multiplier is ≡ 1·(−1)·1·(−1/2) = **1/2 mod p**, for every prime p not dividing
the denominators of α, γ. The program checks each step exactly at p = 13, 101, 1009,
1093, 3511, 10007 with α = 1/3 (`legendre_top_coefficient_has_one_p_and_cofactor_minus_one`,
`b_one_multiplier_is_one_half_mod_p_at_named_primes`). Those are checks at named primes.
The proof for every p is the hand argument above.

The product of the four nonzero pieces is nonzero. ∎ (given join 3)

**Use in 187.** At a first order ρ < 6, B_a with a ≥ 2 cannot be present, since B_1 for
that sign would have a nonzero scalar at the earlier order 5 + δ_σ (section 1). It also
gives 187's final step: if all orders below six vanish, then 5 + δ_σ ≥ 6, so δ_σ ≥ 1 or
v_σ is infinite.

## 3. The radial scalar: an exact formula, and the claim is false

### 3.1 The sign convention, resolved

Write h_σ = (e·g_σ)^p and f = 1/R. By (3) of note 129, the radial part of row j is

    −c (M_p/p) Σ_σ (iσ)^(j+1) h_σ f^(j+1)(0),        since −1/(σi) = iσ.

Note 187 writes this with signed time: (iσ)^(j+1) f^(j+1)(0) = i^j · iσ · d^j/dT^j[f′(σT)]
at T = 0. The common i^j is a row factor shared by all columns (as in note 129 (5)).
So the scalar of the signed-time function f′(σT) is

    c_σ = −c (M_p/p) · iσ · h_σ.

The extra σ is the "sign from an extra derivative in the residue formula" of 187
section 2. At an apsidal launch f is even, so f′(σT) = σ f′(T). Hence the two columns
merge into c₊ f′(T) − c₋ f′(T): this is 187's **difference** c₊ − c₋. And

    c₊ − c₋ = −i c (M_p/p) (h₊ + h₋)

(`sigma_squared_is_one_so_the_radial_sign_cancels`). So 187's "difference" is the **sum**
of the two p-th powers. This also matches the direct view: f^(j+1)(0) = 0 for j even,
so only the rows with j odd see the radial term, and there it carries h₊ + h₋.

### 3.2 The formula (★)

In the prime field, by the series identity of section 2 (ii),

    h₊ + h₋ ≡ (e·g₊)(t^p) + (e·g₋)(t^p) = e₁(t^p),

since e·g₊ + e·g₋ = e₁ (`sum_of_the_two_projections_is_the_first_component`). This is
(★). At the constant point e = N (note 187: |e| = 1, the outer position is along N), so
the constant term is N₁, the component of N on the binary's first axis.

The factor M_p/p is a constant. For p odd,
M_p = α(−γ)^p + γα^p = αγ(α^(p−1) − γ^(p−1)). Write α : γ = a₁ : a₂ in lowest terms.
Then M_p/p ≡ 0 mod p exactly when a₁^(p−1) ≡ a₂^(p−1) mod p², that is, when p is a
Wieferich prime to the base a₁/a₂.

### 3.3 Consequences

**Case N₁ = 0.** Then e₁(t^p) has no term below t^p. So c₊ − c₋ ≡ 0 mod (p, t^p) at
every selected prime. The claim "c₊ − c₋ ≠ 0 at all large selected primes" fails at
**every** prime, in the sense that matters: no nonzero scalar at any order below p/l.

Such launches meet all hypotheses of note 187. The exact example, with the binary normal
k as third axis, is

    N = (0, 3/5, 4/5),    P = (3/5, −16/25, 12/25),    n = 4/5,  l = 12/25.

Both are unit vectors, N·P = 0, nl = 48/125, n² − l² = 256/625. A = −3i/10 and
C = 3i/10, so AC = 9/100 ≠ 0 while A + C = 0. AD + JC = −nl/2 holds, which checks that
my g_σ convention agrees with 187's. Both discriminants A² + J² and C² + D² are nonzero
(`apsidal_launch_with_first_component_zero_meets_note_187`, exact arithmetic with
i = turn(1/4)). The remaining hypotheses of 187 section 1 (height, energy, speed,
clearance) do not involve N₁. Projection onto the binary plane and tilt are nonzero
since n² < 1 and n² + l² > 0.

**Case N₁ ≠ 0.** The leading coefficient of c₊ − c₋ is −i c (M_p/p) N₁ mod p. It vanishes
exactly at the Wieferich primes to base a₁/a₂. For α = 1/3, γ = 2/3 the base is 1/2, and
p = 1093 and p = 3511 are such primes. Only 1093 is a selected prime: 3511 ≡ 3 mod 4, so i is not in its prime field. The program checks this exactly, and checks that
p = 13, 101, 1009, 10007 are not (`mass_moment_quotient_vanishes_at_wieferich_primes`).
Note 1093 ≡ 1 mod 4, so i lies in its prime field. So "nonzero at all sufficiently large
selected primes" is equivalent to "only finitely many selected primes are Wieferich primes
to base a₁/a₂". That is an open problem. The usual heuristic expects infinitely many
Wieferich primes; that heuristic is quoted only and nothing here rests on it.

**Corrected statement (C3, proved given join 4).** At each large selected prime,
c₊ − c₋ ≡ −i c (M_p/p) N₁(t^p). Hence exactly one of two things holds:

* (a) −c (M_p/p) N₁ ≢ 0 mod p. The radial term is present with nonzero scalar at
  difference exactly 5, and its scalar has no further terms below difference 5 + p/l.
* (b) It is ≡ 0. Then c₊ − c₋ ≡ 0 mod (p, t^p), and the radial term is absent at every
  difference below p/l. That includes all of (5, 6].

### 3.4 Why 187 survives, and what changes

Note 187 needs only that at the first order with a nonzero scalar, the functions present
are independent modulo constants. It works one prime at a time ("fix the arc and an
arbitrary sufficiently large selected prime"). So a prime where case (b) holds simply has
one fewer function. Nothing requires c₊ − c₋ ≠ 0.

(★) also closes the warning of the first attempt. The radial term can only be first at
difference 5. At order six, "its lower coefficients vanished as a series" holds exactly:
in case (b) the whole radial series is zero below t^p. The order-six step of 187 sees
no radial scalar at all, since case (a) was already eliminated at difference 5.

One sentence of 187 section 4 should be read with care: "For the radial term use the
difference of its two scalar series". Its value is a sum of p-th powers. It is not a
quantity that can be assumed nonzero.

## 4. Independence at a first order below six (given join 5)

I recomputed the pole orders in the u-chart of 187 section 2. There R = 1 + u², G and F
have simple zeros, none at u = ±i, and no common zero (AD + JC = −nl/2 ≠ 0). B₀ acts as
± (a/R) d/du. Here a is 187's time scale, not the index of A_a.

* **Radial.** (1/R) d/du (1/R) = −2u/R³. Since R = (u − i)(u + i) and u ≠ 0 at ±i, the pole at
  u = ±i has order exactly 3. It is regular at the zeros of G and F.
* **A_a = R^(2a−2)/G^a.** At a zero u₀ of G, R(u₀) ≠ 0, so the pole has order exactly a.
  At ±i it is regular (it vanishes for a ≥ 2).
* **B_1 = (1/R) d/du (R/G).** R/G has a simple pole at u₀ with residue R(u₀)/G′(u₀) ≠ 0.
  Its derivative has a double pole, and 1/R is regular and nonzero there. So the order is
  exactly 2. At ±i, (1/R)(R′/G − RG′/G²) = 2u/(RG) − G′/G². Its pole there is at most simple.
* The functions for the other sign have the same shape at the zeros of F.

**Independence.** Suppose a linear combination of the present functions is constant.

1. At u = ±i only the radial function has a pole of order 3; all others have at most a simple
   pole. So its coefficient is zero.
2. At a zero u₀ of G: if A_a with a ≥ 3 is present, it alone has a pole of order ≥ 3, so its
   coefficient is zero. Then B_1 alone has a double pole; zero. If a ≤ 2, A_a and B_1 cannot
   both be present (section 1: no tie below six), and the one present has its own pole.
3. The same at the zeros of F for the other sign. These zero sets are disjoint from those of G.

This holds whether or not the scalar of A_a (a ≥ 2) is nonzero. If it is zero, A_a is
simply absent. So the open question of the first attempt does not matter.

**(C4, proved given join 5.)** At any first order below six, the functions with nonzero
scalars are independent modulo constants.

## 5. Status of each claim

| Claim of the task | Verdict |
| --- | --- |
| 4 + aδ = 5 + δ < 6 forces δ < 1, a > 2 | **proved** (program) |
| no A_a with a > 2 at the power 2 + λ | **not excluded by the count** for λ < 2/3 (existence not shown); the claim holds only when λ ≥ 2/3 forces a ≤ 2 (e.g. λ = 1 forces a = 1) |
| B_1 leading scalar nonzero, δ_σ ∈ (0, 1) | **proved** for all finite δ_σ > 0, given join 3; multiplier ≡ 1/2 mod p |
| c₊ − c₋ ≠ 0 at all large selected primes | **false**: fails at every prime when N₁ = 0 (exact example); for N₁ ≠ 0 it fails exactly at Wieferich primes of α:γ (1093 for α = 1/3); "all large p" is then an open problem |
| what 187 actually needs | (C3) and (C4): proved given joins 4, 5 |

## 6. What is open

* Join 3 (the extraction of the common factors from (4) of note 129, as note 130 uses it)
  and join 4 (formula (3) of note 129) are read, not rederived. These are the two sorries.
* Join 1 (the order table of note 130) is read, not rederived.
* Whether the scalar of A_a for a ≥ 2 is ever nonzero. Section 4 shows 187 does not need it.
* Suggested edit to note 187 section 4 (not made, as instructed): replace "the difference of
  its two scalar series" with (★). Say that the radial term is either first at difference 5
  or absent below p/l.

I changed no other file.
