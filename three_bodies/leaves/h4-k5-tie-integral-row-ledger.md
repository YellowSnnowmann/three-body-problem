# h4-k5-tie-integral-row-ledger: one finite, integral row ledger for the note-187 tie

Leaf `h4-k5-tie-integral-row-ledger` (kind: computation; tractability 2/5). Serves the repair of
[note 187](../notes/187-b-apsidal-reflection.md) section 4, and through it node H7 (K5 tie sign)
of [LEAF_B.md](../../LEAF_B.md). Program:
[the chemlean file](h4-k5-tie-integral-row-ledger.chem.py).

**Status: proved-conditional.** The finite, integral and scalar-algebra content is shown and
machine-checked. It rests on six joins made by reading: **NF** (normal-form integrality), **OR**
(order and frequency rules), **ID** (eccentricity ideal), **AR** (algebraic arc and selected
primes), **W0** (apsidal identity `w = 0`) and **N181** (not both `c1, c2` vanish). `chemlean
--sorries` on the program lists exactly these six. `strict_closed = false`: no join here is
re-derived against an outside source, and the analytic normal-form integrality is not written out.
No open reduction remains beyond the six reads.

## 1. Statement

Fix unequal rational inner masses `α ≠ γ`, `α + γ = 1`, a positive third mass `c`, and the tilted
transverse launch hypotheses of note 129 (1). Let `p` be a sufficiently large **selected prime**
of the reduction of note 124 section 4, and `N = 2p + 6 + 3j`. A **row** of the normalised
series `J` is a monomial contribution with `r` tides of multipole sum `L`, `b` further tides,
Taylor degree `a`, `J₀` brackets with `f B`, and `d` outer brackets between two tidal parts.

**Lemma (the ledger).** The following hold.

1. **OR-derived count.** A row survives in `p^j J mod p` only if `J₀ + b ≥ j + loss`, and then
   `2r + 3b + 5a + 2(L−p) + 3 loss + d ≤ 6` (note 129 (2)).
2. **Complete enumeration.** The admissible rows through difference 6 are exactly the seven rows
   of Table 1 (§3). Nothing survives below order `N−1`; at order `N−1` only the main radial row
   and the `b`-row occur, and the `b`-row vanishes by ID. So note 129 (3) is the whole order
   `N−1` residue.
3. **p-integrality and denominators.** The only loss of integrality through order `N` is one
   factor `p` per exceptional division; the Legendre top coefficient is `λ_p ≡ 1 mod p`; the
   `B₁` multiplier is exactly `1/2 mod p`; the order-six mass scalar is
   `D = 3c M_(p+2)/4 ≠ 0`.
4. **`A_a` divisibility.** For every `a ≥ 1` the `r = 2` two-tide bracket is divisible by `p`;
   its row has loss 1 and is first at difference at least `7 + λa > 6`. No `A_a` occurs below
   difference seven.
5. **Radial Frobenius.** Modulo `p` the radial column's scalar is `κ_p e₁(t^p)`; it is present at
   difference exactly 5, or absent below `5 + p/l`. It is never first in `(5, 6]`.
6. **`c1, c2` not both zero** (note 181): at a first nonzero order the two nonradial row scalars
   are not both zero. This excludes the empty tie pattern `(0,0)` of the pole comparison.

Items 3 to 6 carry no statement quantified over "all large `p`": one selected prime above a bound
fixed by the arc suffices (Q-fixed, §6). The `N₁ = 0` and Wieferich cases are covered by a
dichotomy at that one prime (§6), not by nonvanishing.

## 2. Sources, with read status

| Source | Status |
| --- | --- |
| Note 74 sections 1 to 6 | **read** (order rules, factorial/denominator count, frequency bound, descent) |
| Note 122 sections 1 to 2 | **read** (outer field `B₀`, order/degree recurrence) |
| Note 124 sections 1 to 4 | **read** (prime denominators, reduction, the elementary new-prime step) |
| Note 126 sections 1 to 3 | **read** (recurrence `χ = δ⁻¹((1−M)H + {Z,χ})`, `B₀`, four derivatives) |
| Note 127 sections 1 to 5 | **read** (equal-mass next denominator; the Legendre sum identities) |
| Note 129 sections 1 to 7 | **read in full** ((2), (3), (4), the `j = 1,2` argument, height descent) |
| Note 130 sections 1 to 5 | **read in full** (the difference count (2), the narrow rows, `A_a`, `B_a`) |
| Note 177 sections 1 to 4 | **read** (axis-log determinant, the three powers of the radius) |
| Note 181 sections 1 to 5 | **read in full** (the three functions, pole comparison, "the list of `j`") |
| Note 187 sections 1 to 5 | **read in full** (apsidal family, pole comparison, order six) |
| Leaf `r2-g6b-cplus-minus-nonzero-A-a-B1` | **read** (formula (★), the `B₁` multiplier, `D`) |
| Leaf `r2-g6b-phase-convention-N1-N2`, `r2-g6b-sigma-symmetric-set-classification` | **read** |
| Leaf `r3-k5-tie-a-a-b1-leading-scalars`, `-radial-scalar-frobenius-join`, `-n1-zero-order-six-audit`, `-pole-comparison-on-G-eq-F`, `-single-convention-derivation`, `-cancel-branch-next-order`, `-wieferich-per-prime-audit`, `-ub-excluded-by-hypothesis-and-order-ten` | **read** |
| Notes 125, 128, 185, 186 | **not read here**; used only as quoted by 129, 181, 187 (marked where load-bearing) |
| Murray and Dermott ch. 2; Kepler equation, Poincaré variables, Lie series | textbook; **used in place** |
| Silverman (1988); Wieferich infinitude | **quoted only**; nothing rests on either |

No claim below rests on a source that was only quoted; each such use is a named join.

## 3. The integral row ledger

### 3.1 OR: order and frequency rules (join), and inequality (2) (derived)

**OR (join).** A tide of multipole `l` has order `2l+2` (note 74 §1). An inner bracket adds 0
order, an outer bracket adds 1, and an `f B` bracket adds 3 (note 126 §1: `B₀` has weight +3 in
`s = R^{−1/2}`). A Taylor term of degree `a` in `Q, U` costs `5a` order (note 129 §2), or
`(2+λ)a` in the narrow band (note 130 §1). Frequencies obey `|h| ≤ L + k` on a jet of degree `k`
with multipole sum `L`, with `h ≡ L mod 2` when `k = 0` (note 74 (2)).

The frequency bound and the parity clause `k = 0 ⟹ L ≡ p (mod 2)` are used in the enumeration.
`OR` is a read join: the program does not re-derive the weight of `B₀`.

**Inequality (2), derived.** With OR, a row's order is `order = 2L + 2r + 6b + 3J₀ + d + 5a`
(the `b` further tides taken at their minimum order 6). Its survival requires `J₀ + b ≥ j + loss`.
From `order ≤ N = 2p + 6 + 3j` and the survival inequality,

    order − 3(J₀ + b − j − loss) − 2p − 3j = 2r + 3b + 5a + 2(L−p) + 3 loss + d ≤ 6.     (2)

This is exactly (2) of note 129, here derived from the two counts rather than read
(`inequality_two_follows_from_the_two_counts`).

### 3.2 The complete enumeration through difference 6

Write `Lm = L − p` and `e = J₀ − j − loss + b ≥ 0` for the survival slack. The **difference** of
a row from the baseline `2p + 3j` is

    diff = 2 Lm + 2r + 3b + d + 5a + 3 loss + 3e.

The admissible rows with `diff ≤ 6` are enumerated by the program over the finite ranges
`r ≥ 1`, `b, a ≥ 0`, `0 ≤ k ≤ b+a`, `Lm ≥ −k`, `k = 0 ⟹ Lm` even, `0 ≤ d ≤ r+b−1`, `e ≥ 0`, with
the **loss rule** of note 129 §3 (and its correction in the `r3` radial-scalar leaf): `loss = 1`
iff `r = 1` and `L ≤ p`, or `r = 2`, `L = p`, `k = 0`. The result is Table 1.

**Table 1. The integral row ledger through difference 6.**

| # | r | b | a | k | Lm = L−p | d | loss | e | diff | function / note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 5 | main radial row, `J₀ = j+1`, order `N−1` |
| 2 | 2 | 1 | 0 | 1 | −1 | 0 | 0 | 0 | 5 | `b`-row, killed by ID |
| 3 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 6 | `r=1, L=p+2, J₀=j`, order `N` |
| 4 | 1 | 1 | 0 | 1 | −1 | 0 | 1 | 0 | 6 | `r=1, b=1, L=p−1, k=1` |
| 5 | 2 | 1 | 0 | 1 | −1 | 1 | 0 | 0 | 6 | `r=2, b=1, L=p−1, k=1, d=1` |
| 6 | 2 | 2 | 0 | 2 | −2 | 0 | 0 | 0 | 6 | `r=2, b=2, L=p−2, k=2` |
| 7 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | `r=3, L=p, J₀=j`, order `N` |

Rows 1, 3, 7 are the `b = 0` list of note 129 §4 (`r=1,L=p,J₀=j+1`; `r=1,L=p+2,J₀=j`;
`r=3,L=p,J₀=j`). Rows 4, 5, 6 are the `b > 0` list of note 129 §3 (before the mean-quadrupole
vanishing). The program checks that the enumeration equals Table 1
(`ledger_through_difference_six_is_complete`), that the minimum difference is 5
(`nothing_below_order_N_minus_one`), and that the only two rows at difference 5 are rows 1 and 2
(`the_only_two_rows_at_order_N_minus_one`).

### 3.3 No omitted row at order N−1 survives ID

**ID (join).** The row `r=2, b=1, L=p−1, k=1` (row 2) vanishes at zero eccentricity: the mean
quadrupole preserves the ideal of functions that vanish there, and the Poisson entries coupling
eccentricity to the other slow variables vanish on the circle (note 129 §3 last paragraph, note
74 §4). Read, not re-derived.

By §3.2 the only non-main row at order `N−1` is row 2, and by ID it vanishes
(`id_kills_the_only_nonmain_row_at_order_N_minus_one`). Also all rows with `a ≥ 1` are precluded
by the count alone under the `5a` cost (`no_a_above_zero_under_the_note_129_count`); the `A_a`
rows of note 130 belong to the narrow count and are removed by divisibility in §4.3. **Hence no
omitted row at `N−1` survives ID, and note 129 (3) is the whole order `N−1` residue.**

## 4. The scalars

### 4.1 The Legendre top coefficient and p-integrality

The tide of multipole `p` contributes at frequency `σp` the top monomial `λ_p (G_σ/R)^p` with
`λ_p = binom(2p,p)/2^p` (note 129 §4; r3 radial-scalar §2 re-derives it as an identity, not a
congruence). By Vandermonde `binom(2p,p) = Σ_k binom(p,k)² ≡ 2 mod p`, and `2^p ≡ 2 mod p`, so
`λ_p ≡ 1 mod p` (`legendre_top_coefficient_is_one_mod_p`, checked at `p = 13, 17, 29, 101, 1009,
10007`). The mass moment `M_p = α(−γ)^p + γα^p = αγ(α^{p−1} − γ^{p−1})` is divisible by `p` by
Fermat, giving the single `loss = 1` of the main row. All other denominators through order `N`
are factorials and chart denominators with index `< p` (note 74 §2), hence units; the only possible
loss is one factor `p` per exceptional division (join NF).

### 4.2 The B₁ multiplier is 1/2 mod p

The `B₁` scalar is the frequency-`σp` part of the top Legendre term of the multipole `p−1`, times
`(e·g_σ)^p E_σ`, after removing the common factors of note 129 (4) and one factor `p` (join N181's
structure; note 130 §2). Its multiplier is

    M_(p−1) · [binom(2p−2, p−1)/p] / 2^(p−1) · (p−1)/2  mod p.

- `M_(p−1) = αγ^{p−1} + γα^{p−1} ≡ α + γ = 1` by Fermat.
- `binom(2p−2, p−1)/p ≡ −1`: `(2p−2)! = (p−1)!·p·Π_{k=1}^{p−2}(p+k)` and `Π(p+k) ≡ (p−2)!`,
  so `binom/p ≡ (p−2)!/(p−1)! = 1/(p−1) ≡ −1`; in particular `p` divides `binom(2p−2,p−1)`
  exactly once.
- `2^{p−1} ≡ 1` and `(p−1)/2 ≡ −1/2`.

Product `= 1·(−1)·1·(−1/2) = 1/2 mod p` (`b_one_multiplier_is_one_half_mod_p`, checked at
`p = 13, 101, 1009, 1093, 10007`). This equals the value re-derived by hand in the r2 leaf §2.

### 4.3 The A_a two-tide bracket is divisible by p

The `r = 2` row of note 130 (two single tides with `l₁ + l₂ = p − a`, no `f B` bracket before the
divisions) has initial component a sum of inner brackets `{T_{l₁}, χ_{l₂}}` with rational
coefficients fixed by the normalising scheme (join N181's structure/OR; Lie series to second order,
textbook). In its top-weight part (`σ = +`; `σ = −` is the conjugate), the bracket reduces to

    {z^{l₁}, χ_{l₂}}|_{ζ=0, Λ=1} = (K₀/N) · y ∂_y (W^N),   K₀ = −3 l₁/(l₂(l₂²−1)),  N = l₁+l₂,

and its coefficient at frequency `p = N + a` (with `x = ε̄/2`) is `K₀ · (p/N) · [x^a y^p] W^N`
(`a_a_bracket_carries_a_factor_p`; the bracket identity, homological equation and linearised
Kepler coefficient are checked symbolically in the r3 a-a-b1 program).

- `[x^a y^p] W^N` is `p`-integral, since `a < p` (r3 a-a-b1 §3).
- `N = p − a ∈ [1, p−1]` is a unit; `K₀` has denominator `l₂(l₂−1)(l₂+1)`, all factors in
  `[1, p−1]`, a unit.
- The mass/binomial/chart weights are `p`-integral, and the rational scheme coefficients are
  `p`-integral for large `p`.

So for every `a ≥ 1` the initial component is `≡ 0 mod p`: the row has `loss = 1`, costing three
more orders. By note 130 (1) its difference is at least `2·2 + λa + 3 = 7 + λa > 6`. **No `A_a`
occurs at any difference up to six** (`no_a_above_zero_...` in the count form; the divisibility is
the r3 a-a-b1 result). This is the **first refutation carried** (§7).

### 4.4 The order-six mass scalar D

`D = 3 c M_(p+2)/4` with `M_(p+2) = α(−γ)^{p+2} + γα^{p+2} ≡ −αγ³ + γα³ = αγ(α²−γ²) mod p`
(note 129 (4); note 187 §4). For unequal positive masses `α ≠ γ` this is nonzero
(`order_six_mass_scalar_is_nonzero_for_unequal_masses`, checked exactly; `= −2/27` for `α = 1/3`).
No launch variable enters `D`. This proves the note-129 section-4 statement that `D` is a fixed
nonzero number for all large `p`.

### 4.5 Radial Frobenius

The radial column's scalar is `c₊ − c₋ = −i c (M_p/p)(h₊ + h₋)` with `h_σ = (e·g_σ)^p`. Reduction
is a ring map, and on `F_p[[t]]` the Frobenius law `h(t)^p = h(t^p)` holds (Fermat coefficientwise,
`(x+y)^p = x^p + y^p`), so `h₊ + h₋ = e₁(t^p)`
(`frobenius_power_of_a_prime_field_series`, `radial_scalar_is_frobenius_of_first_component`; r3
radial-scalar §§5, 7). The function `D^m(1/R)` vanishes on the apsidal arc for odd `m` (the clock
is `T`-even, so `1/R` is even): the parity propagates, each of `Du = −hu³`, `Dh = v−Ku`,
`Dv = −2Khu³` flipping the `h`-parity (`radial_row_vanishes_in_odd_derivative_order`, `m ≤ 7`).
Hence row `m = j+1` is `−c (M_p/p) i^m e₁(t^p) D^m(1/R)`, zero for odd `m` (join W0). Its first
term is at `t`-degree 0 (difference exactly 5) or at `t`-degree `≥ p` (difference `≥ 5 + p/l`);
it is never first in `(5, 6]`.

## 5. N₁ = 0, Wieferich primes, and the single prime

Fix an arc `A` (join AR) and a finite derivative list, both without reference to `p` (Q-fixed; §6).
At a selected prime `p` the radial scalar is `κ_p e₁(t^p)` with `κ_p = −c (M_p/p)` up to a unit.
Exactly one holds (`radial_scalar_is_frobenius_of_first_component`):

- **(a)** `κ_p N₁ ≠ 0`. The radial term is present at difference exactly 5.
- **(b)** `κ_p N₁ = 0`. There is no term below `t^p`, i.e. below difference `5 + p/l > 6`.

Case (b) contains `N₁ = 0` (then `e₁(t^p)` has no term below `t^p` at every prime), and, for
`N₁ ≠ 0`, exactly the Wieferich primes of the mass ratio `a₁/a₂`: `κ_p = 0` iff
`q(a₁) = q(a₂) mod p`, i.e. `(a₁/a₂)^{p−1} ≡ 1 mod p²`. For `α = 1/3` these are `1093, 3511`
(only `1093` is selected, `3511 ≡ 3 mod 4`). **Nothing needs infinitude or finiteness of Wieferich
primes**: at each fixed prime the dichotomy holds, and one prime above a bound fixed by `A`
suffices. This is the **N₁ = 0 / Wieferich repair** of note 187 §4: the radial term is a multiple
*possibly zero* of `φ`, never a required nonzero column.

## 6. Pole comparison, reality and parity

**Tie sign in one convention.** Every signed term is `κ_s Φ_s(T)` with `T` the real launch time and
`s = ±1` the sign of the inner frequency `s·p`; every derivative is `d/dT`. Integrating `E F`
(`E = e^{s w T}`) by parts gives division factor `−1/(s w)` per division, and `−1/(s i) = s i`, so
the factor for `n` divisions is `(s i)^n = s^n i^n`; the ratio `s=−1` to `s=+1` is `(−1)^n`. The
"time replaced by `s` times time" is the same sign counted from the other side: the chain-rule sign
`s^k` cancels the division sign `s^n` when the term is written with `Ψ_s(T) = φ_s(sT)`
(`single-convention-derivation` §§2–3, program-checked algebra). On the symmetric set `Σ`,
`Φ_−(T) = Φ_+(−T)`, so the pair sum is `κ₊ Φ₊^{(k)}(0)·(1 + q (−1)^{n−k})` with `q = 1` on `Σ`.
With the count `n = k` (join OR; re-derived for the radial row in r3 radial-scalar §3) **every row
doubles** on `Σ`.

**Reality/parity.** The clock is `T`-even and rotation-invariant, so `J_{−p} = J_p ∘ T`; at a
symmetric launch `T x₀ = g x₀`, hence `J_{−p} = J_p`, and reality makes the pair `2 J_p`
(`reality-parity-principle`, read). This avoids the count `n = k` for the radial row and agrees
with the single-convention sign.

**Pole comparison (char 0).** With `f₃ = R²/G³`, `f₁ = (a/R)(R/G)'`, `f₀ = a(1/R)'/R`, let
`al f₃ + be f₁ + ga f₀ = const`. Comparing the cubic pole of `f₃` at a simple zero `z` of `G`,
then the double pole of `f₁`, then the cubic pole of `f₀` at `u = ±i`, forces `al = be = ga = 0`
(`pole-comparison-on-G-eq-F` §2, a complete hand proof over char 0 given the residues). So if
`c1` or `c2` is nonzero, the identity is impossible. Combined with **N181** (`c1, c2` not both
zero), the pattern `(2,2)` (Verdict D, the reading of §6) is decisive; the empty pattern `(0,0)`
is exactly the cancel branch of §7(b). The transfer of this comparison to `F_p` is a **read**
(note 187 §3–4, as in the wieferich leaf's J7), not re-derived here.

## 7. The two refutations, carried through

**(a) The A_a refutation.** The `r = 2` two-tide bracket is `≡ 0 mod p` for every `a ≥ 1` (§4.3),
so `c_a(p) = 0` in `F_p` for all `a` and both signs. Consequences: the note-130 §4 line "`A_a` with
`aδ_σ = 2`" at difference six is empty; note 129 §7 row two has scalar `≡ 0 mod p`; and the S3
mention of `A_a` in the `n1-zero` leaf is stale. The corrected note-187 §4 statement is: the finite
list below six is the radial term and `B₁^±`; "at most one `A_a` per sign" becomes "no `A_a`". The
`A_a` refutation is *conditional and was unverified* (its check was cancelled in round 3); the
program here re-checks the unit and divisibility steps at named primes but the bracket identity
rests on the read joins, so its status stays **proved-conditional**.

**(b) The cancel-branch refutation.** The task premise "rows 1, 2 cancel yet the order-six term
survives" is **false** (`cancel-branch-next-order` §3). By the parity law the pair factor of the
order-six row is also `1 + (−1)^{e+m}`; in the notes' list all rows have the same parity class, so
either all double (`Σ` closed for the single quadratic) or all cancel. In the cancelling
convention the order-six coefficient is `16 i A n l`, which is `0` on `Σ` since `n l = 0` there;
the value `8A(n²−l²)` holds only in the doubling convention. So the cancel branch has no survivor
of the listed type through difference 6, and note 187 has no argument on `Σ` in that branch; the
first survivor, if any, is at difference `≥ 7` (needs `S_count` and `S_next`). This second
refutation is carried as: **the order-six term does not rescue the cancel branch.**

## 8. Program and checks

```
uv run chemlean three_bodies/leaves/h4-k5-tie-integral-row-ledger.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-integral-row-ledger.chem.py
```

- `chemlean` reports: `not finished (21 theorems; resting 6 on sorry, 3 on assumptions)`.
- `--sorries` lists exactly **NF, OR, ID, AR, W0, N181** — the six reads. No sorry stands for a
  computation: the enumeration, the inequality (2), the Lambda/B₁/D arithmetic, the Frobenius
  law, the parity propagation, and the ID no-survivor check are all proved by the prover.

I did not run the full test suite, `ruff`, or `--sorries` on `general_theorem.chem.py` (full-repo
checks belong to the final judge). No other file was edited; no round-1/2/3 leaf was changed.

## 9. Status

| Claim | Verdict |
| --- | --- |
| OR-derived inequality (2) | **proved** (program), given OR |
| complete enumeration through difference 6 (Table 1) | **proved** (program), given OR and the loss rule |
| nothing below `N−1`; only rows 1, 2 at `N−1` | **proved** (program) |
| no omitted row at `N−1` survives ID | **proved**, given ID |
| `λ_p ≡ 1`, `B₁` multiplier `≡ 1/2`, `D ≠ 0` | **proved** (program + hand) |
| `A_a` bracket `≡ 0 mod p`, first at `≥ 7 + λa` | **proved-conditional** given OR and the a-a-b1 joins |
| radial Frobenius `κ_p e₁(t^p)`; never first in `(5,6]` | **proved-conditional** given AR, W0, OR |
| `N₁ = 0` and Wieferich cases | **proved-conditional** (dichotomy at one prime) |
| tie sign in one convention; reality/parity | **proved-conditional** given the count `n = k` (OR) |
| pole comparison char 0 forces `al = be = 0` | **proved** (hand), transfer to `F_p` a read |
| `c1, c2` not both zero | **read** (N181) |
| both refutations carried to note 187 | **proved-conditional** |

**Open after this leaf.** (1) NF: the normal-form integrality of notes 74/126/129 is read, not
written out. (2) ID at order `N−1` is read. (3) AR/W0: that the descent produces the Q-fixed
algebraic arc with `w = 0`. (4) N181. (5) The transfer of the pole comparison to `F_p`. These are
the six named sorries; none is a computation. **No H node closes**, since H also needs S, T2 and
T3; this leaf closes only the integral-row-ledger obligation of the K5-tie repair.
