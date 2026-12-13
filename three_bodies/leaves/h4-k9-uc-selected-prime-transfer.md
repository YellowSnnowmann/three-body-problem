# h4-k9-uc-selected-prime-transfer: one good prime, chosen after the arc

Program: [h4-k9-uc-selected-prime-transfer.chem.py](h4-k9-uc-selected-prime-transfer.chem.py)
(25 theorems, 3 named `sorry`; `uv run chemlean` and `--sorries` run on this file only).
Serves k9-uc, kind reduction.

**Status: proved-conditional.** The transfer lemma itself is proved in full: the Fermat
reduction of `M_(p+4)`, the simultaneous non-vanishing of every fixed scalar the filtration
needs at one prime outside an explicit finite set, the generic-rank transfer of the finite
functional contradiction to characteristic zero, and the arc-before-prime quantifier for a
fixed arc. It is conditional on three inputs that are not proved here: J1/J2 (the filtration's
scalar list is complete and each scalar is a fixed reduction, which is the enumeration and
level-lemma work of `r3-k9-uc-ub-order-ten-row-J5`), J3 (infinitely many selected primes,
Dirichlet/Chebotarev), and J4 (the quantifier: the descent produces the arc before the prime).
No non-Wieferich input and no "all sufficiently large primes" claim is used. J4 is the only one
of the three whose content is a genuine mathematical question about the parent, and section 6
argues the (Q-fixed) reading from the descent sources rather than assuming it.

## Joins made by reading (no program checks them)

* **J1. The filtration scalar list is complete.** The rows that reach the poles used by the
  order-seven-to-order-ten filtration on `U_b` are O7 (pole 5), R7c (pole 4) and the order-ten
  single tide (pole 9), and no other row reaches them at the same level. Read from
  `r3-k9-uc-ub-order-ten-row-J5` sections 6 and 7 and its level sorry
  `the_level_j_plus_one_vanishes_first`. This is the step that decides which scalars must be
  nonzero; it is not rederived here.
* **J2. Each such scalar is the reduction of a fixed algebraic number.** The mass moments are
  proved here (section 2); the units `4w²` and `aN1/4` are the chart identities of
  `r2-g6b-order-seven-row` section 4.4 and `r3-k9-uc-ub-order-ten-row-J5` section 4, read.
* **J3. Infinitely many selected primes.** The selected primes are those of the descent
  (`p = 1 mod 4`, splitting in the arc's number field, and lifting the finite equations).
  Dirichlet and Chebotarev are textbook and not formalised. Used only to know that a selected
  prime outside the finite `B(A)` exists.
* **J4. Arc before prime (Q-fixed).** The arc, its finite functional list and `B(A)` are fixed
  before the selected prime. Note 187 sections 3 and 4 say "fix the arc and an arbitrary
  sufficiently large selected prime", which is (Q-fixed) in form. Section 6 below argues from
  the descent sources (note 125 section 4, note 129 sections 5 and 6) that the descent produces
  one fixed algebraic arc, so the (Q-fixed) reading is the correct one for the parent. Whether a
  parent that instead truncates after `p` would give nothing is the (Q-circular) alternative
  audited in `r3-k5-tie-wieferich-per-prime-audit` section 5; the only missing statement there
  is a uniform polynomial bound on `B(A)`, which notes 186 and 187 do not supply.
* **J5. Reduction of a characteristic-zero solution.** The finite equations have coefficients
  that are fixed algebraic numbers of the arc; reducing at a prime outside their denominators
  is a ring homomorphism, so a characteristic-zero solution reduces to a solution mod `p`. The
  precise form needed (a solution whose denominators divide the pivot minor, hence are units at
  the prime) is Lemma 5.4 below.
* **J6. The chart and the row shapes.** `Y(u) = (1-u²)N + 2uP`, `R = 1+u²`,
  `Y3 = n(1-u²)+2lu`, `aT = u+u³/3`, `A = (N1-iN2)/2`, `C = (N1+iN2)/2`, and `Y.V = 0` at
  launch. Read from note 187 section 2 and `r2-g6b-order-seven-row`; the phase convention of
  `A, C` is not checked by anybody.

## Sources

Read in this session: `r3-k9-uc-ub-order-ten-row-J5.md` (sections 3.2, 4, 5, 6, 7, 9) and its
program; `r3-k5-tie-wieferich-per-prime-audit.md` (all) and its program;
`r2-g6b-order-seven-row.md` (sections 1, 3, 4, 5);
`r3-k9-uc-ub-order-ten-pole-not-in-span.md`; `r3-k9-uc-ub-order-eight-nine-rows.md`;
`r3-k9-uc-ub-v4-outer-bracket-rule.md`; `H-ROUND3.md` (the k5 and k9 sections and the summary);
`H-README.md`; `LEAF_B.md` sections H, H6 and H7; note 187 (all);
note 186 (sections 1 to 8, with section 8 the descent here); note 129 (sections 5 and 6, the
"No algebraic arcs" step and the height descent, and section 7); note 125 (sections 1 to 4, the
diagonal sequence, the minimal algebraic set, the local calculation and "specialize the
coefficients only once"); note 181 section 2 as quoted inside the audit. Quoted only, nothing
rests on them: notes 74, 126, 127, 128, 130. Dirichlet, Chebotarev, Fermat's little theorem, the
unique factorisation of ideals in a Dedekind domain, Cramer's rule and linear algebra over a
field are textbook; each use is stated where it occurs. No float run anywhere; every computation
is exact integer or rational.

## 1. The lemma, stated exactly

Fix the inner masses `α, γ > 0` with `α + γ = 1` and `α ≠ γ` (the floor is one, inner masses
unequal), the mass scale `c`, and the arc `A` of the note 187 section 4 descent through
`U_b = {n² = l², N2 = 0, |nl| ≥ μ > 0}`. Let `K_A` be the number field generated by all the arc
data used below (it contains `i`, adjoined by the descent). Let `L` be the finite list of
Laurent coefficient functionals at `u = ±i` and Taylor coefficient functionals at the launch
that the filtration evaluates. Let `S` be the finite list of fixed scalars that must be nonzero
for the filtration's deductions to be valid (section 3).

**Theorem (selected-prime transfer).** Assume J1, J2 and J6. Then every member of `S` is
nonzero in characteristic zero, and for every prime `p` outside the explicit finite set
`B(A)` of Lemma 4.2 (which contains the prime divisors of the arc denominators and
`2, 3, 5, 7`) the following hold simultaneously:

1. `M_(p+4) ≡ αγ(α²-γ²)(α²+γ²) ≠ 0` in `O_{K_A}/P` for every prime `P` over `p`;
2. every member of `S` is nonzero in `O_{K_A}/P`;
3. the finite functional matrix has the same rank at `P` as over `K_A`;
4. the finite filtration system has no solution mod `P`;
5. hence, by J5, it has no solution over `K_A`: the fixed-functional contradiction transfers to
   characteristic zero.

Under J3 a selected prime outside `B(A)` exists. Under J4 it can be chosen after the arc, so the
quantifier is arc-before-prime. The finite set `B(A)` depends on `A` and `L` only, not on the
chosen prime.

The proof is sections 2 to 5; section 6 discusses the quantifier, and section 7 records what
this does and does not give the parent.

## 2. The mass-moment scalar

**2.1 Fermat step.** For an odd prime `p`, Fermat's little theorem in the form `x^p ≡ x` gives
`x^(p+k) ≡ x^(1+k)` for every fixed `k ≥ 0`. With `p + 4` odd,

    (-γ)^(p+4) = -γ^(p+4) ≡ -γ^5,        α^(p+4) ≡ α^5.

Therefore

    M_(p+4) = α(-γ)^(p+4) + γα^(p+4) ≡ -αγ^5 + γα^5
            = αγ(α^4 - γ^4) = αγ(α²-γ²)(α²+γ²).                              (2.1)

The algebra is the theorem `fermat_step_for_odd_primes` /
`mass_moment_p_plus_four_reduces_to_a_fixed_scalar`. The same step gives

    M_(p+2) ≡ -αγ^3 + γα^3 = αγ(α²-γ²),
    M_(p-1) ≡ α + γ = 1,
    M_p     ≡ -αγ + γα = 0,                                                 (2.2)

the last identically in `p`. So `M_(p+4)` is not a Fermat quotient: it is the reduction of the
fixed number `αγ(α²-γ²)(α²+γ²)`, while `M_p` is divisible by `p` and `M_p/p` is the genuinely
`p`-dependent Fermat-quotient-type object.

**2.2 Integer form and the explicit excluded primes.** With `α = a/m`, `γ = g/m`, `a + g = m`,

    αγ(α²-γ²)(α²+γ²) = a g (a-g)(a²+g²) / m^5.                             (2.3)

So the fixed reduction is nonzero in `F_p` exactly when `p ∤ m a g (a-g)(a²+g²)`
(theorem `reduced_scalar_in_integers`). For positive unequal masses this defining number is
nonzero in characteristic zero: `a, g > 0`, `a ≠ g`, `a²+g² > 0`, `m > 0`
(`the_fixed_scalar_is_nonzero_for_unequal_positive_masses_a_above_g` and the `g`-above-`a`
variant). The program checks the identity and the exclusion on windows: for `α = 1/3` the bad
primes are the divisors of `−30`, and `M_(p+4)` equals the fixed reduction and is nonzero at
every prime `11 ≤ p < 200`; for `α = 2/5`, `a²+g² = 13` and `M_(p+4) ≡ 0` at `p = 13` while it
is nonzero at the other primes in the window. These windows are checks of the arithmetic, not a
proof for every `p`; the proof for every `p` is (2.1) and (2.3).

## 3. The scalars the filtration needs, and why each is fixed

The filtration at the top t-degree compares Laurent coefficients at `u = ±i` in increasing pole
order (J1). Its deductions have the form `c · u = 0`, where `c` is an unknown scalar of a row and
`u` is the leading coefficient of that row with `c` factored out. To conclude `c = 0` we need
`u ≠ 0`; `c` itself is not required to be nonzero. The list `S` is therefore the list of these
units, not the list of unknown scalars. On `U_b` (`n² = l²`, `N2 = 0`, `n² ≤ 1/2`, so
`N1² = 1 - n² ≥ 1/2 > 0` and `n ≠ 0`):

| quantity | where | value / why nonzero in characteristic zero |
| --- | --- | --- |
| `M_(p+4)` | single tide, pole 9 | `αγ(α²-γ²)(α²+γ²) ≠ 0` by 2.1-2.2 |
| `D̄ = 3c αγ(α²-γ²)/4` | order-six fixed row | `α ≠ γ`, `α, γ, c ≠ 0` |
| O7 pole-5 unit | `∝ Y3(±i)² = 4w²`, `w = n+il` | `|w|² = n²+l² = 2n² > 0`, so `w ≠ 0` |
| R7c pole-4 unit | `a N1 / 4` (order-seven leaf (7), 4.4) | `a ≠ 0` (chart scale), `N1 ≠ 0` on `U_b` |
| `u_10 = 105 c M_(p+4) n⁴ N1` | single tide, pole 9 | `c, n, N1 ≠ 0`, `M_(p+4) ≠ 0`, `105 ≠ 0` |
| `105`, `64`, `c`, `m` | row constants and denominators | fixed nonzero, denominators by choice |

The O7 unit is complex; over `K_A ∋ i` its nonzero-ness is the nonzero-ness of the element
`4w²`. The list `S` also includes the finitely many nonzero maximally-size minors of the
functional matrix, one per rank level (section 5). Every member of `S` is either one of the fixed
algebraic numbers displayed above or a determinant of fixed algebraic entries of the arc. By J2,
`S` is complete.

**Legendre factors are fixed reductions too.** The row functions contain `P_L` evaluated at the
fixed arguments `Y·q/(|q|R)`. For `L = p + m` with fixed `m`, the Lucas congruence of
`r3-k9-uc-ub-order-ten-row-J5` section 1 (proved there by the generating function, for `m = 4`
and by the same argument for every fixed `m`) gives `P_(p+m)(X) ≡ X^p P_m(X) ≡ X P_m(X) mod p`;
for `(p-1)/2 < L < p` the Legendre drop gives `P_L ≡ ±P_(p-1-L) mod p`
(`r3-k9-uc-ub-lucas-drop-J3-proof`). Either way the value is the reduction of a fixed algebraic
number of the arc. These values occur only in the fixed row coefficients and in the finitely
many minors, so Lemma 4.2 covers them. The unknown two-tide scalar `c7/p` is not one of them: it
is the coefficient that the drop analysis forces to vanish.

**What is deliberately not in `S`.** The R7c scalar `c7/p` (a Fermat-quotient-type residue of a
sum of mass moments, `r2-g6b-order-seven-row` section 4.4), the O7 scalar, and any row carrying
`M_p/p` are **not** required to be nonzero. The filtration forces them to vanish, or the
enumeration places them below the poles used. This is the precise point where a Wieferich-type
input could re-enter: if a row carrying `M_p/p` reached pole 9 at the same level, the
coefficient at that pole would contain the Fermat quotient `M_p/p`, which is not a fixed
reduction, and the simultaneous-non-vanishing statement would be false. J1 (the enumeration and
the level lemma of `r3-k9-uc-ub-order-ten-row-J5`) is exactly the assertion that this does not
happen. This leaf does not hide that dependency; it isolates it.

## 4. Simultaneous non-vanishing at one prime

Fix the reduction data of the descent: for each rational prime `p` under consideration, a prime
`P` of `K_A` over `p` at which the arc and all its data reduce (the descent supplies it; `p` is
"selected" only if this reduction has the required properties, J3). For `0 ≠ θ ∈ K_A` and such a
`P`, write `v_P(θ)` for the normalised valuation.

**Lemma 4.1 (finiteness).** Let `0 ≠ θ ∈ K_A`. The set of rational primes `p` for which some
prime `P` over `p` has `v_P(θ) ≠ 0` is finite.

*Proof.* In a Dedekind domain every nonzero fractional ideal has a unique factorisation into
prime ideals, with only finitely many nonzero exponents. Apply this to the principal fractional
ideal `(θ)`: only finitely many prime ideals occur with a nonzero exponent. Each such prime lies
over one rational prime, and there are finitely many of them. QED.

**Lemma 4.2 (simultaneous non-vanishing).** Let `θ_1, ..., θ_r ∈ K_A` be nonzero. Let `B` be the
union, over `i`, of the finite sets of Lemma 4.1 for `θ_i`, together with the rational primes
dividing a denominator occurring in the arc data and `{2, 3, 5, 7}`. Then `B` is finite and
explicit, and for every `p ∉ B` and the chosen prime `P` over `p`, all `θ_i mod P` are defined
and nonzero.

*Proof.* `B` is a finite union of finite sets (Lemma 4.1) and a finite set. For `p ∉ B` the
chosen `P` has `v_P(θ_i) = 0` for every `i` by construction, so each `θ_i` is a unit at `P` and
`θ_i mod P ≠ 0`. The denominators of the arc data are invertible at `P` because their primes are
in `B`. QED.

The important point is that each `θ_i` is controlled **individually**, not through the norm of a
product: a product of units can hide one factor with a positive valuation and another with a
negative one. The norm is only a computable bookkeeping device for the rational case: for
`r = n/d` in lowest terms, the set is the prime divisors of `n d`, which is what the program
computes. Lemma 4.2 is the correct simultaneous statement.

Apply Lemma 4.2 to the members of `S` of section 3 together with one nonzero maximal minor
`δ(A)` of the functional matrix at each rank level (section 5). Then
`B(A) = B(S ∪ {δ(A)})` is finite and explicit, and for `p ∉ B(A)` all members of `S` and all
witness minors are nonzero mod `P`. In particular
`M_(p+4) mod P = αγ(α²-γ²)(α²+γ²) ≠ 0` by 2.1-2.3. The program checks the mechanism on the
concrete `U_b` list of section 3: the bad set of the fixed scalars is exactly `{2,3,5,7}`, and
every prime `11 ≤ p < 500` makes all members nonzero
(`the_concrete_scalar_product_is_nonzero`,
`every_prime_in_the_window_outside_the_bad_set_makes_all_scalars_nonzero`,
`the_bad_set_is_exactly_the_stated_prime_divisors`). The window is evidence for the mechanism;
the all-`p` statement is Lemma 4.2. (The program's `prime_divisors_of_product` computes the union
of the individual numerator and denominator prime sets, which is the rational reading of
Lemma 4.2, not a cancellation-prone product norm.)

The field fact behind one stage is separate and exact: if `u ≠ 0` and `c u = 0` then `c = 0`
(`nonzero_unit_forces_the_unknown_scalar_to_vanish`). This is why the unknown, `p`-dependent
scalars of the filtration are conclusions, not hypotheses.

## 5. Generic rank and the transfer to characteristic zero

**5.1 The finite system.** After J1 the filtration is a finite sequence of fixed operations on
the arc: extract the Laurent coefficient at `u = +i` (or `-i`) of the identity at a fixed
t-degree, and extract Taylor coefficients at the launch. Each yields a linear equation in the
finite unknown vector of row scalars. The coefficients are fixed algebraic numbers of `A`;
call the resulting finite matrix `M(A)` and the right-hand side `b(A)`. The filtration's
triangular form is

    stage 1 (pole 5):  c_O · u_O + (terms of rows absent at pole 5) = 0,
    stage 2 (pole 4):  c_R · u_R + (terms of rows absent at pole 4) = 0,
    stage 3 (pole 9):  (fixed part) + u_10 = 0 with u_10 ≠ 0 and the right-hand side having no
                       pole 9.                                                  (5.1)

"Terms absent at the pole" is J1: the corresponding functionals vanish on those rows. So (5.1)
is a finite augmented system whose inconsistency is witnessed by a nonzero fixed minor: the
`1 × 1` minors `u_O`, `u_R`, `u_10` in the triangular elimination, equivalently the fixed
functionals `L_5, L_4, L_9` that annihilate the lower span and not the top row (the dual
formulation of note 187 section 4's "finite algebraic linear combination ... annihilates that
span and not the fixed function").

**5.2 Rank does not drop.** Let `r` be the rank of `M(A)` over `K_A`, and let `δ(A) ≠ 0` be a
nonzero `r × r` minor. Its determinant is a fixed nonzero element of `K_A`. Every `(r+1) × (r+1)`
minor is zero over `K_A`, hence reduces to zero at every prime. Include `δ(A)` among the `θ_i`
of Lemma 4.2: for `p ∉ B(A)` we have `δ(A) mod P ≠ 0`, so `rank(M(A) mod P) = r`. This is the
"generic rank" statement: the rank over the number field is attained mod `P` outside the finite
bad set of the witness minor, and it cannot rise because the higher minors are identically zero.

**5.3 Inconsistency transfers.** Include one nonzero augmented minor (when the system is
inconsistent over `K_A`) among the `θ_i` of Lemma 4.2 as well. For `p ∉ B(A)` the augmented rank
strictly exceeds `rank M(A) mod P`, so the finite system has no solution mod `P`. Conversely, if
it has no solution mod `P` for one such `p`, then it has no solution over `K_A`: for if
`s` were a solution over `K_A`, reduce it as follows. The system is `M(A) s = b(A)` with entries
integral at `P`. Choose `r` independent columns of `M(A)`; the `r × r` minor `δ(A) ≠ 0` is a
fixed element of `K_A`, a unit at `P` for `p ∉ B(A)`. Cramer's rule writes the unique solution
of that square subsystem as `(adjugate)/(δ(A))`, with integral adjugate entries, so this
solution lies in `O_{K_A}[1/δ(A)] ⊂ O_{K_A,P}` and reduces at `P` to a solution mod `P`
(Lemma 5.4). This contradicts the mod-`P` inconsistency. Hence the finite fixed-functional
contradiction transfers from `F_P` to characteristic zero. The logic is checked as a truth table
in `a_char_zero_solution_reduces_to_a_mod_p_solution`.

**Lemma 5.4 (a solution may be taken integral at `P`).** Let `M` be an integral matrix and `b`
an integral column at `P`, `p ∉ B(A)`. If the system `M s = b` has a solution over `K_A`, it has
one over `O_{K_A,P}`, and that solution reduces to a solution mod `P`.

*Proof.* Consistency over `K_A` means `b ∈ col(M)`, equivalently `rank M = rank [M | b]` over
`K_A`; both are determined by the vanishing of minors, which are integral and unchanged by
localising at the unit `δ(A)`. Let `N` be the `r' × r` matrix of `r` independent columns of `M`;
then `col(N) = col(M) ∋ b`, since `rank M = r`. Choose `r` rows of `N` forming an invertible
`r × r` submatrix, with determinant `δ(A) ≠ 0`, a fixed element of `K_A`, a unit at `P` for
`p ∉ B(A)`. Cramer's rule writes the unique solution (`N` has full column rank `r`)
`x = N_1^{-1} b_1 = adj(N_1) b_1 / δ(A)`, with integral adjugate entries, so
`x ∈ δ(A)^{-1} O_{K_A} ⊂ O_{K_A,P}`. Extend `x` by zeros on the other columns to `s ∈
O_{K_A,P}^c`; then `M s = N x = b` exactly, on every row. Reducing modulo `P` is a ring
homomorphism on `O_{K_A,P}` (J5), so `s mod P` solves `M s ≡ b` in `O_{K_A}/P`. QED.

The program checks the mechanism exactly: `determinant_rank_transfer_window` shows a `3 × 3`
matrix of determinant `8` keeps rank 3 mod every prime `p < 200`, `p ≠ 2`, and drops at `p = 2`;
`augmented_minor_transfer_window` shows a system inconsistent over `Q` (augmented minor `−9`)
that stays inconsistent at every prime `p < 200`, `p ≠ 3`, but becomes consistent at the bad
prime `3`, where the rank drops. That is exactly the failure the explicit bad set excludes.
`integral_consistent_system_has_a_minor_bounded_solution` shows the Cramer step of Lemma 5.4 in
the smallest case: `[[2,1],[1,3]] s = (1,1)` has determinant `5` and the unique solution
`(2/5, 1/5)`, whose denominators divide `5`, so it reduces at every prime `p ≠ 5`.

## 6. The arc-before-prime quantifier

The theorem of section 1 is (Q-fixed): `A`, `L`, `S`, `M(A)` and `B(A)` are defined first, then
a selected prime `p ∉ B(A)` is chosen. Two facts verify that the transfer's own steps are
independent of the prime choice:

1. **The filtration is a fixed finite computation.** Its operations (Laurent extraction at
   `u = ±i`, Taylor extraction at launch, Gaussian elimination on `M(A)`) reference only the arc
   and the finite list `L`. None inspects `p` or changes `A`. The only `p`-dependence is the
   final evaluation of the fixed reductions, and `B(A)` controls it.
2. **The prime enters only through Lemma 4.2 and Lemma 5.2.** Both are statements about the
   reduction of fixed elements; neither chooses or modifies the arc. So a per-arc selected prime
   is enough *provided the arc was fixed first*, which is J4.

**Why the descent does fix the arc (reading J4).** The (Q-fixed) reading is not an extra
assumption; it is what the descent of the notes constructs. In note 125 section 1 the failure
hypothesis gives, for arbitrarily large fixed orders `p`, points with `F_<k = O_k(s^k)` for
**each fixed** `k`; a diagonal sequence with `p` increasing and `s` decreasing produces one
limit for which `F_<k = 0` for every fixed `k` (note 125 section 1, "the diagonal choice").
Section 2 passes to the **minimal** closed algebraic set over `Q` containing infinitely many of
these points — a fixed finitely generated domain, independent of any prime. Section 4
("specialize the coefficients only once") shows all the series coefficients lie in one finitely
generated `Q`-subalgebra, specialised at one maximal ideal to a number field. The result is a
**single** algebraic power series arc over a number field, and the equations `(E_p)` at each
selected prime are the reductions of its identities. Note 129 sections 5 and 6 do the same for
the circular-transverse case: section 5 reduces to the prime field, derives the fixed system
`(5)` over the complex numbers from equations solvable at infinitely many primes, and section 6
adjoins the reciprocals of the finitely many nonvanishing conditions and runs the height descent
of notes 125 and 126. In both, the arc is the single object the descent produces; the number of
conditions used to cut it out is finite by Noetherianity and fixed by the launch data, not by
`p`. Hence `A`, `L` and `B(A)` are fixed before the prime: (Q-fixed), and the arc-before-prime
quantifier holds.

**What would break it — the (Q-circular) alternative.** If a parent instead chose the descent's
truncation order *after* `p`, so that the algebraic arc came from a variety defined with `p` in
its degree (as would happen if the coefficient at degree `b(2p + 2 + 3j) + μ` of note 181
section 2 were used to *define* rather than to *test* the arc), then the arc `A_j` would depend
on `p_j`, `B(A_j)` would move with `p_j`, and `p_j ∉ B(A_j)` would not follow from the
infinitude of selected primes. Note 125 section 4's "specialize the coefficients only once" is
exactly what rules this out: the coefficients are specialised at one maximal ideal, not one
maximal ideal per prime. The k5 audit section 5 states the honest replacement if that reading
fails: a uniform polynomial bound `P(S)` on the bad set, with `p_j > P(S)`, would suffice, and
notes 186 and 187 do not supply one. This leaf does not supply it either; it records that the
descent as written is (Q-fixed). The second `p`-adic digit (the "lift" of K5 in
`r3-k9-uc-ub-order-eight-nine-rows` section 6.4) is a different input: the transfer of this leaf
applies to the finite system once it is written down, independently of how the lift is obtained;
if the lift's arc is chosen after `p`, the same (Q-circular) issue recurs there and is not fixed
here.

The premise that remains read, not derived here, is J6 in the form used by r3-k5: that the
finite derivative equations of the arc hold in `F_{p_j}` for the member `S_j`. That is the
output of the descent, taken as a hypothesis of the sequence; it is what makes the reduced
system `(E_p)` the reduction of the arc's identities.

## 7. What this gives the parent U_b filtration, and what it does not

**It gives.** At one selected prime `p` outside the explicit `B(A)`, the units of the three
filtration stages and `M_(p+4)` are all nonzero, and the finite matrix keeps its rank. Therefore
the mod-`p` contradiction of the order-ten route — O7 forced to zero, R7c forced to zero, then
`105 c M_(p+4) n⁴ N1 = 0` with a nonzero coefficient — transfers to characteristic zero: the
finite system has no solution over `K_A`. This is the step the parent needs to go from "the
order-ten row is nonzero mod `p`" to "the tie is impossible over the complex numbers", without
a non-Wieferich hypothesis and without an "all sufficiently large primes" claim. The single
prime is supplied by J3; the excluded set is explicit; the unknown scalars are conclusions of
the equations, not coefficient hypotheses.

**It does not give.** Exact `U_b` exclusion remains open for three separate reasons, none of
which is hidden here.

1. **Completeness of the list (J1).** If a row carrying a Fermat-quotient coefficient reached
   pole 9, or if O7 and R7c were not independent as functions at the relevant poles, the
   triangular system (5.1) would not be the reduction of the equation and the transfer would not
   apply. The enumeration and the level sorry `the_level_j_plus_one_vanishes_first` of
   `r3-k9-uc-ub-order-ten-row-J5` are exactly this. If they are wrong, the order-ten route gives
   no obstruction; that would be a refutation of the Q10 route, not a gap in this transfer.
2. **The pole-cancellation obligations.** The two `b = 1, d = 1` fixed rows that may reach
   pole 9, the `a > 0` rows, and the arc variations of lower rows are the other leaves' open
   points (`r3-k9-uc-ub-order-ten-pole-not-in-span` section 4,
   `r3-k9-uc-ub-order-ten-row-J5` section 9). This leaf says nothing about them.
3. **The quantifier (J4).** The arc-before-prime quantifier holds for the descent as written
   (section 6). Under a (Q-circular) descent the selected prime may lie in the moving bad set and
   the argument gives nothing; the missing statement is a uniform polynomial bound on `B(A)`,
   which this leaf does not prove.

So this leaf proves the transfer and no more. It does not close `U_b`, and it does not say the
order-ten row is an obstruction; it says that *if* the filtration is complete and leading, then
its scalar obstruction at one arc-selected prime is a characteristic-zero obstruction.

**No weakening.** The claim was not narrowed to make it pass. The simultaneous-non-vanishing
statement is about the fixed units that the filtration genuinely needs; it is not a statement
that the unknown or Fermat-quotient scalars are nonzero, which would be false or open. If the
`M_(p+4)` reduction or the unit non-vanishing failed at every prime, the lemma would be false and
the Q10 route with it; the program and the proof show they do not fail outside the explicit set.

## 8. Program results, sorries, joins

`uv run chemlean three_bodies/leaves/h4-k9-uc-selected-prime-transfer.chem.py`:

    selected-prime transfer: 25 theorems checked; 3 named sorries (J1/J2, J3, J4)
    ...: not finished (25 theorems; resting 3 on sorry, 6 on assumptions)

`uv run chemlean --sorries ...` lists exactly three:

1. `the_filtration_needs_only_these_fixed_scalars` (J1, J2). The list is complete and each
   member is a fixed reduction. Depends on `r3-k9-uc-ub-order-ten-row-J5` sections 6-7 and its
   sorry `the_level_j_plus_one_vanishes_first`, and on `r2-g6b-order-seven-row` section 4.4.
   The arithmetic of the mass moments and the concrete `U_b` list is proved here; completeness is
   not.
2. `selected_primes_are_infinite` (J3). Dirichlet/Chebotarev, textbook; not formalised.
3. `arc_is_fixed_before_the_prime_is_chosen` (J4). The transfer is proved for (Q-fixed), and
   section 6 argues from the descent sources (note 125 sections 1, 2, 4; note 129 sections 5, 6)
   that the descent as written is (Q-fixed). The residual read premise is J6 (the equations lift
   at `p_j`); the uniform polynomial bound for a (Q-circular) descent is not supplied.

The six "assumptions" are the `given` blocks that set up each symbolic check (the mass relation
`a+g=m`, the definitions of the fixed scalars, and the field facts), not extra open steps.

`uv run chemlean` and `--sorries` were run on this program only. The full test suite, `ruff`, and
`--sorries` on `general_theorem.chem.py` were not run. No other file was edited.
