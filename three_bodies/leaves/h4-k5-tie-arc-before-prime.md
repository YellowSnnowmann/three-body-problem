# h4-k5. Q-fixed: the arc is chosen before the selected prime

Leaf `h4-k5-tie-arc-before-prime` (core k5-tie; parent H7/H77, note 187 §2–§4). Kind:
reduction. Program: [the chemlean file](h4-k5-tie-arc-before-prime.chem.py).

**Status: proved-conditional.** This leaf attacks the `J4` gap named by
[r3-k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md) §5 and by
[h4-k5-tie-determinantal-prime-certificate](h4-k5-tie-determinantal-prime-certificate.md) §6: the
order of the quantifiers "arc" and "selected prime". The result is the **Q-fixed** statement of
note 187 (§2 corrected form): the algebraic arc `A`, its number field `K`, and its finite derivative
list are fixed **before** the selected prime; the finite bad set `B(A)` is written down; and a
selected prime outside `B(A)` exists. The proof of prime-independence rests on the descent of notes
125 and 126, read as written, and on the characteristic-0 identity of note 187 §3; both are named
read joins (`J4a`, `J4b`). Under the strict rule this is **not closure**: `J4a`, `J4b`, `J4c` are
read joins and the parent still needs the tie sign and the degenerate sets.

Program: `uv run chemlean three_bodies/leaves/h4-k5-tie-arc-before-prime.chem.py` passes its
polynomial/arithmetic theorems; `--sorries` lists exactly `J4a`, `J4b`, `J4c`. I did not run
`--sorries` on `general_theorem.chem.py`, the full tests, or ruff.

## Statement

Fix the apsidal family of note 187 §1: unequal rational inner masses summing to one, third mass `c`,
`G = 1`, floor one; the launch hypotheses of note 186 §1 (height `≤ S^B`, `E ≤ −1/4`, all starting
distances `≥ 1`, `μ ≤ T`, `μ ≤ |w|`, `|z| ≤ 1/μ`, `|E+1/2| ≤ ηp²`); the exact apsidal condition
`Y·V = 0`; and fixed positive lower bounds on `|nl|` and `|n² − l²|`. Let `{S_j}` be the
contradiction sequence of note 186 §8 (launch radii `S_j → ∞`), and let `p_j` be the order/selected
prime of note 124/129/181 at member `S_j` (so `p_j → ∞`). The sequence is indexed by the launch
radius; `p_j` is read off at member `S_j`.

**(Q-fixed) — the lemma.** Then

1. there is a single algebraic arc `A` over a single number field `K`, with a single finite
   derivative-order list `d = (d_1,…,d_m)`, determined by `{S_j}` alone and **not** by any `p_j`;
2. there is a finite bad set `B(A) ⊂ Primes`, depending only on `A` and `d`, such that for every
   prime `p ∉ B(A)` the finite equation `(E_p)` of note 187 §4 is the reduction mod `p` of an
   identity of `A`;
3. the selected primes `{p_j}` are infinite, so there is a selected prime `p* ∉ B(A)`; indeed
   `p_j ∉ B(A)` for all but finitely many `j`, since `p_j → ∞` and `B(A)` is finite.

Consequently the chain `A, K, d → B(A) → p_j ∉ B(A) → (E_{p_j}) holds` is non-circular: `B(A)` is
fixed before any `p_j` is read off, and only then is infinitude (equivalently `p_j → ∞`) used, to
show `Primes \ B(A) ≠ ∅` among the selected primes.

**What this is not.** It does not prove the arc exists (that is the descent of notes 125/126), nor
that `(E_{p*})` is inconsistent (that is the pole comparison of
[r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md) and the certificate
matrix of the determinantal leaf). It supplies exactly the missing quantifier order between them: the
arc object and its bad set are primes-independent, so the one-prime repair of note 187 is well posed.

## Joins made by reading (no program checks these)

* **J4a. The descent produces one arc, before any prime.** Notes 125 §1–§6 and 126 §1–§4 (the
  exterior descent), transferred in notes 129 §6, 181 §1 and 186 §8. The output is a single
  algebraic arc over a single number field, defined by fixed polynomial identities, not depending on
  the truncation order `p`. **Read**, and the derivation of prime-independence is given in §2 below
  from the notes' own steps. Nothing external.
* **J4b. The characteristic-0 identity of the arc.** That the closed arc identity
  `Σ_k ε_k c_k f_k = const` of note 187 §3 holds over `K` (the pole comparison). Read from the pole
  comparison leaf and note 187 §3. **Read**; its own joins (the Sigma data, the row form) are not
  re-derived here.
* **J4c. Infinitely many selected primes.** Schur's theorem / the elementary argument of note 124 §4
  (a nonconstant integer polynomial has a root modulo infinitely many primes); equivalently Dirichlet
  or Chebotarev for `K(i)/ℚ`. Textbook, **not** formalised in chemlean.
* **The definition of "selected prime".** Primes at which all used denominators are units, `i` lies in
  the prime field, and reduction lands in `𝔽_p` (join 6 of
  [r2-g6b-cplus-minus-nonzero-A-a-B1](r2-g6b-cplus-minus-nonzero-A-a-B1.md), from note 129 §5).

## Sources

| Source | Status |
| --- | --- |
| Note 187 §1–§5 | **read** |
| Note 186 §1–§8 (esp. §4, §8) | **read** |
| Note 125 §1–§7 | **read** |
| Note 126 §1–§4 | **read** |
| Note 129 §1–§6 | **read** |
| Note 130 §1–§4, note 181 §1–§2 | **read in part** |
| Note 124 §1–§4 | **read** |
| Leaf `r3-k5-tie-wieferich-per-prime-audit` (md + chem) | **read** |
| Leaf `h4-k5-tie-determinantal-prime-certificate` (md + chem) | **read** |
| Leaf `r2-g6b-cplus-minus-nonzero-A-a-B1` (md) | **read** |
| Leaf `r3-k5-tie-pole-comparison-on-G-eq-F` (md) | **read** |
| Schur, Dirichlet, Chebotarev | textbook; **not read here**, stated as `J4c` |
| Murray–Dermott, Silverman (1988) | **not read**; nothing rests on them |

## 1. Notation

Fix an arc `A` with constant point data `(A, C, J, D, n, l, a, K)` over a number field `K`. Put
`R = 1+u²`, `G = A(1−u²)+2Ju`, `F = C(1−u²)−2Du`, and `k = AD + JC = −nl/2 ≠ 0`. At a selected
prime `p` and first difference `ρ < 6`, the equations of note 187 §3–§4 read

    M_p s_p = 0,                                                        (E_p)

where the columns of `M_p` are finite derivative lists of the **present** functions — the radial
`f_0 = −2au/R³`, at most one `A_a = R^{2a−2}/G_σ^a` per sign, `B_1 = (a/R)(R/G_σ)'` per sign — and
`s_p` is the vector of their scalars in `𝔽_p`. The entries of `M_p` are algebraic numbers of `K`.
The scalars come in two kinds: **non-radial** (a fixed algebraic number of `K` times a power-free
reduction) and **radial** (`κ_p ψ_p(t^p)`, `κ_p = −ic(M_p/p)` up to a unit).

## 2. Prime-independence of the arc (the substantive step)

The descent of notes 125/126 is a proof by contradiction. Suppose the conclusion fails; then there
is a sequence `{S_j}` with `S_j → ∞` such that, for **each fixed** integer `k`, the truncated energy
value satisfies (note 125 §1 (2))

    F_{<k} = O_k(s^k),      s = S^{−1/2}.                                (2)

The descent extracts one arc from this sequence. I trace the three steps and show none depends on
the primes `p_j`.

**(R1) The arc is defined by fixed identities.** By note 125 §2, choose a closed algebraic set `A₀`
over `ℚ` of least dimension containing infinitely many sequence points, and pass to one irreducible
component over `ℚ`. `A₀` is the zero set of a prime ideal over `ℚ`; equivalently it is defined by the
**fixed** polynomial identities (3) of note 125 and the two norm identities:

    vᵢ²(1 + 2s²bᵢ e·q + s⁴bᵢ²r²) = 1,   n(A−m) + r s²(f z²/2 − c Σ mᵢ vᵢ) = 0,   g (1/g) = 1,
    r² = q²,   e² = 1.                                                   (3)

The sequence (2) enters only as an **asymptotic** (`F_{<k} = O_k(s^k)` for each fixed `k`); it is
used in §5–§6 to show the completed element is zero. It is not part of the equations defining `A₀`.
Hence `A₀` depends on the sequence as a set of points, not on the orders `p_j`.

**(R2) The number field is fixed.** By note 125 §4, the coefficients of the arc lie in one finitely
generated `ℚ`-subalgebra of `ℂ` (obtained by a separable polynomial over `k(t)` and a single
specialization), which is then reduced at a single maximal ideal; its residue field `K` is a number
field. One maximal ideal, one `K`. No prime `p_j` enters.

**(R3) The truncation is fixed.** The final polynomial division of note 125 §6 uses the truncation

    k = ⌊(C+1) l⌋ + 1,

where `l` is a degree chosen so that the number of rational linear conditions `O(l^{d₀−1})` is
strictly smaller than the dimension (`d₀ = dim A₀`), and `C` is the fixed constant of note 125 (4).
Both `d₀` and `C` are fixed by `A₀`, so `l` and `k` are fixed by `A₀`. Notes 126 §4 (mass
variation), 129 §6 and 181 §1 (the `s = t^b` arc with `ord_t h₊ = ord_t h₋ = ν`) repeat the same
construction; each time the arc comes from a minimal algebraic set and a single specialization.

Therefore `A`, `K`, `b`, and the derivative list `d` are fixed by `{S_j}` alone. **This is
(Q-fixed).** In particular a truncation "chosen after `p_j` to reach degree `b(2p+2+3j)+μ`" is
**not** what the notes do: the degree `b(2p+2+3j)+μ` is the order at which one later reads off the
contradiction (note 181 §2), not the truncation that defines the arc.

## 3. Every finite equation is a reduction of an arc identity

By (J4b), the closed identity

    Σ_k ε_k c_k f_k = const                                          (*)

of note 187 §3 holds over `K`, with `f_k ∈ {f_0, f_1, A_a, B_1}` (the row scalars `ε_k c_k` fixed
algebraic numbers of `K`, and on Sigma `F = G`). Multiplying (*) by the common denominator
`d_A ∈ O_K \ {0}` of the five functions and by the factorials `(m−1)!` of the functional orders
turns it into an identity in `O_K[1/c_A]` for a fixed `c_A`. Taking Taylor derivatives of orders
`1..m` at `u = 0` gives a linear system over `K` with matrix `M` and coefficients `s`; reducing
`O_K[1/c_A]` at a prime `p` outside the finite bad set `B(A)` of §4 gives `M_p s_p = 0`, i.e. `(E_p)`.

So `(E_p)` is the reduction mod `p` of an identity of the **same** arc `A`, for every `p ∉ B(A)`.
This is clause (2) of the lemma.

## 4. The exact bad set B(A)

A prime `p` (of `O_K`, over a rational prime `p`) lies in `B(A)` iff `p` divides one of the following
fixed algebraic numbers of `A`. Equivalently, `B(A)` is the set of prime divisors of the fixed
nonzero algebraic integer

    Δ(A) = (arc denominator) · ∏(six geometric factors) · ∏(selected minors) · D · B_1 · N!·c_A.

Concretely, `p ∈ B(A)` iff `p` divides one of:

* **(arc denominators)** the field discriminant `disc(K/ℚ)` (so the reduction of `K` at `p` is
  étale), the denominators of `A, C, J, D, a, z, w, G'(z), F'(w)`, and of the adjoined reciprocals
  of the nonvanishing factors; the common denominator `c_A` of `(*);`
* **(the six geometric nonvanishing factors)** the numerators and denominators of
  `w = N·z`, `w(3K−w²)`, `T = |N×z|²`, `e₁²+e₂²`, `|e×z|²−(e×z)₃²`, `1−(k·N)²` (and, if used,
  `1−(k·m)²` and the ratios `H/s^δ, (r−A)/H, D/H, s²/H` of note 181 §1). Each is a fixed algebraic
  number with a positive lower bound on the real sequence (notes 186 §4, 129 §6, 181 §1); adjoining
  its reciprocal only enlarges `K` by a fixed element;
* **(selected minors)** the norms of the `m×m` minors of the finite derivative matrix `M` — that is,
  every prime at which the rank of `M` drops (equivalently, dividing the algebraic number
  `det of one nonzero minor`). By §3 and the determinantal leaf, one such minor is nonzero in `K`;
* **D** = `3c M_{p+2}/4`, whose reduction is the fixed nonzero number `3c αγ(α²−γ²)/4` (note 129 §4,
  read through the `N1=0` leaf);
* **B₁** multiplier numerator `1/2` — so its bad primes are `2` and the primes dividing `α, γ`
  (r2-g6b-cplus-minus §2: the multiplier is `≡ 1/2 mod p` for every prime not dividing
  `den(α), den(γ)`);
* **(factorials through the derivative order)** all primes `≤ N`, where `N = max_k d_k` is the
  chosen derivative order, together with `2` (the `1/(m−1)!` in the functionals and the `4 = 2²`
  in the radial coefficient).

Every factor is a fixed algebraic number of `A` or a fixed bound on the derivative order, so `B(A)`
is finite and depends only on `A` and `d`, not on `j`.

## 5. Existence of a selected prime outside B(A) (J4c)

The selected primes are those that reduce `K(i)` injectively into `𝔽_p`; by Schur's theorem they are
infinite. Here is the elementary form used in note 124 §4. Let `α_0` be an integral primitive element
of `K(i)` with monic minimum polynomial `f ∈ ℤ[x]`. For a nonconstant integer polynomial `f`, choose
`a` with `f(a) ≠ 0`. Given a finite list of primes with product `M`, the integer
`f(a + M f(a) k)/f(a)` is `≡ 1` modulo each listed prime and has magnitude above one for large `k`;
any prime factor is new and gives a root of `f` modulo that prime. Excluding the denominator primes
of `K(i)`, such a root defines the required reduction. So the selected primes are infinite. Since
`B(A)` is finite, some selected prime `p* ∉ B(A)` exists. This is clause (3).

## 6. The conditional in the task: if the descent produced A_j after p_j

The task asks to meet either of two alternatives if the descent produced `A_j` after `p_j`: rebuild
its diagonal truncation so the arc is prime-independent, **or** prove a uniform bound
`B(A_j) ⊆ {p ≤ P(S)}` with `P` polynomial in the launch data.

I claim the first alternative holds for the notes' descent, so the `A_j`-after-`p_j` case does not
arise. The diagonal sequence's truncation order is the running index `k`; the arc is not the
truncation but the minimal algebraic set `A₀` of (R1), fixed by the identities (3). The truncation of
note 125 §6 is fixed by `A₀` (R3). Hence the arc is already prime-independent, and no rebuild is
needed. This is exactly the content of §2.

If instead the descent were read so that the arc depends on `p_j`, then `B(A_j)` would move with
`p_j`, `p_j ∉ B(A_j)` would **not** follow from infinitude, and a uniform bound `P(S)` would be
required. Notes 186 §8 and 187 §2 state no such bound, and I did not find one: note 125 §6's
truncation grows with the arc's dimension and the constant `C`, not polynomially in the launch data.
So on the truncation reading the lemma is genuinely open, and I record that as the residual
alternative rather than substituting an infinitude assertion for it.

## 7. Consequences carried

* **N1 = 0 and Wieferich cases (degenerate launches not discarded).** The dichotomy of the per-prime
  audit — the radial column is present at difference exactly 5, or absent below `5 + p/l` — is a
  statement at the single prime `p*`; it needs only one usable prime, which §5 supplies. No launch is
  discarded: `N1 = 0` gives case (b) at every prime, Wieferich primes give case (b) for `N1 ≠ 0`, and
  in both the descent's independence argument runs on the sub-list without the radial column
  (r2-g6b-cplus-minus §4). The degenerate sets `U_a, U_b, U_c` are handled by the same arc, once it
  exists; this leaf does not discard them, but it also does not complete them (they stay open as in
  `h77-degenerate-apsidal-cases`).
* **The two refutations.** (i) "The radial scalar is nonzero at all large primes" is false; §4 does
  not list it (the radial factor is optional), and §5 uses only one prime. (ii) "Order seven is empty
  on `U_b`" is false; the bad set of §4 is the generic quadratic divisor and does not separate the
  order-seven row, which needs the next jet — this leaf does not claim otherwise.
* **Reality/parity and the tie sign.** The parity input (`J_{−p} = J_p` on Sigma) is an input to the
  certificate, not a step here; §3 only fixes that the characteristic-0 identity `(*)` holds over
  `K`, whatever the sign convention.

## 8. What is proved, and what is not

**Shown (program + hand).** The quantifier-order logic (§2, program truth table); the set arithmetic
that `B(A)` is finite and `Primes \ B(A)` is nonempty given infinite selected primes (§4–§5, program);
the arithmetic of the bad-set factors (denominators, factorials, B₁ multiplier, a concrete
rank-persistence example §4–§5, program); the reduction from `(*)` to `(E_p)` modulo `B(A)` (§3).

**Read joins (named sorries).** `J4a` (the descent produces one prime-independent arc, §2), `J4b` (the
characteristic-0 identity `(*)`, §3), `J4c` (infinite selected primes, §5). The residual alternative
(the truncation reading, §6) is recorded as open, not assumed away.

**Not shown.** The tie sign; the degenerate sets `U_a, U_b, U_c`; the transfer of the rank statement to
`𝔽_p` from a source (read from the h772 leaf, not re-derived). Under the strict rule this leaf is
**not closed**; it closes the J4 quantifier gap conditionally on `J4a`–`J4c`.

## 9. Checks

`uv run chemlean three_bodies/leaves/h4-k5-tie-arc-before-prime.chem.py` — passes its arithmetic and
logic theorems; `--sorries` lists exactly `J4a`, `J4b`, `J4c`. No other file was edited.
