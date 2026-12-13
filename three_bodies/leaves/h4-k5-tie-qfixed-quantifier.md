# h4-k5. The J4 quantifier of note 187: (Q-fixed), with the number theory proved

Leaf `h4-k5-tie-qfixed-quantifier` (core k5-tie; parent H7/H77, note 187 sections 1 to 4). Kind:
reduction with a hand proof and a proved elementary theorem. Program:
[the chemlean file](h4-k5-tie-qfixed-quantifier.chem.py).

**Status: proved-conditional. `strict_closed = false`.** The lemma asks to prove **one of** two
things. This leaf's answer is that the notes' descent yields **(Q-fixed)** — a single formal series
arc `A`, all Taylor coefficients defined, chosen **before** any selected prime, so `B(A)` is a fixed
finite set and a selected prime outside it exists by the infinitude of selected primes — **read from
the notes**, not machine-proved. The substantive step is the read join `J4a` (the notes' descent
meets the prime-free interface); the `J4` gap is therefore **renamed** `J4a`, not reduced. What the
program and hand argument prove unconditionally are the interface theorem (`J4a ⟹ (Q-fixed)`),
Schur's theorem, and the `(Q-bound)` no-go. For note 187's apsidal family the arc's **existence** is
the further open reduction `J4ap`; note 186 §5 itself records that an apsidal launch with `w = 0` is
not covered, and note 187 §2 only sketches the adaptation. So the parent claim's apsidal case is
**not** closed here, and `(Q-fixed)` is established for the notes 125/126 descent only conditionally
on `J4a`.

This pass goes beyond the two earlier attempts on this leaf and the sibling
[arc-before-prime](h4-k5-tie-arc-before-prime.md) in three ways:

* **J4c is proved, not read.** The infinitude of selected primes is **Schur's theorem**, whose
  elementary engine is checked in the program (§3); neither Dirichlet nor Chebotarev is needed,
  because one residue-degree-one prime already gives the reduction.
* **(Q-bound) is refuted as a no-go, not merely "not supplied".** In the only reading in which the
  arc depends on `p_j` (a truncation at the read-off degree), the bad set **always contains the very
  prime it is used at** (§5). So no `P(S)` can ever help, polynomial or not.
* **`B(A)`-finiteness is derived** from the finite-denominator monoid of the recursion (§4), which
  is the actual reason the bad set is both finite and fixed. This models note 124 §4's statement
  that an algebraic power series has all coefficients in one number field with finitely many
  denominator primes; it does not re-prove that statement.

The residual is twofold. `J4a` is the reading that the notes' descent meets the interface; the
quantifier order then follows, but `J4a` is the substantive part of `J4`, so nothing is closed by
naming it. `J4ap` is the **existence** of the adapted apsidal descent, the separate H772 obligation
(§6). Two named `sorry` steps remain: `J4a` (read) and `J4ap` (open).

Joins made by reading (no program checks these; named `sorry` in the program, sourced in §10):

* **J4a. The notes' descent meets the prime-free interface.** Notes 125 §2, §3, §4, §6 (the
  minimal algebraic set `A₀`; the power-series solution; "specialize the coefficients only once";
  the two truncations), transferred in notes 124 §4, 126 §1–§4, 129 §6, 181 §1, 186 §8. The output
  is one formal power series over one number field `K`, all coefficients in `K`, satisfying the
  fixed identities (3), the norm equations and `F = 0`; every building step is prime-free. **Read**;
  §2 states the interface precisely and §4 states why each step is prime-free. The Noether
  normalization the notes invoke (Stacks 10.115.4, 10.116.1, cited by note 125) is used as the notes
  use it and is **not read here**. `J4a` is the substantive half of `J4`: naming it renames `J4`, it
  does not close it.
* **J4ap. The apsidal adaptation exists.** Note 187 §2 (family is apsidal, `w = 0`, outside note
  125 (1) and note 126 (5); the adaptation is sketched, not written). Note 186 §5 says outright that
  an apsidal launch can have `w = 0` and that this case is not covered. Its existence is the separate
  H772 obligation, **not** the quantifier order. Open.

## Statement of the lemma

Fix the apsidal launch family of note 187 §1: unequal rational inner masses summing to one, third
mass `c`, `G = 1`, floor one; the launch hypotheses of note 186 §1 (height `≤ S^B`, `E ≤ −1/4`, all
starting distances `≥ 1`, `μ ≤ T`, `|z| ≤ 1/μ`, `|E+1/2| ≤ ηp²`) with the lower bound `μ ≤ |w|`
**replaced** by the exact apsidal equation `Y·V = 0`; and fixed positive lower bounds on `|nl|` and
`|n²−l²|`. Let `{S_j}` be a contradiction sequence (launch radii `S_j → ∞`), and let `q_j` be the
order/selected prime of notes 124/129/181 at member `S_j`. (I write `q` for the selected prime to
avoid the collision with note 186's `p ≍ S^{−1/2}`, which goes to zero.)

**(Q-fixed) — alternative 1.** There is a single arc `A`, number field `K` and finite derivative
list `d`, chosen without reference to any prime; `B(A)` is a fixed finite set; and a selected prime
`q* ∉ B(A)` exists.

**(Q-bound) — alternative 2.** If the arc depended on `q_j`, one would need `B(A_j) ⊆ {p ≤ P(S_j)}`
with `P` polynomial in the launch data.

**Decision.** The notes' descent yields **(Q-fixed)**. **(Q-bound) does not merely lack a proof: it
is impossible.** In the only reading that would make the arc depend on `q_j`, the bad set contains
`q_j` itself (§5). The read-off degree `b(2q+2+3j)+μ` of note 181 §2 is a coefficient **index** of
the one series, not a truncation defining it.

## 1. The J4 gap

The `J4` gap (named in [r3-k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md)
§5 and in [h4-k5-tie-determinantal-prime-certificate](h4-k5-tie-determinantal-prime-certificate.md)
§6) is the order of the two choices "arc" and "selected prime". The coefficient in `(E_q)` sits at
degree `b(2q+2+3j)+μ` (note 181 §2), so it depends on `q`. If the arc came from a variety whose
**defining** truncation were chosen after `q_j` to reach that degree, then `B(A_j)` would move with
`q_j` and `q_j ∉ B(A_j)` would not follow from the infinitude of primes. This pass reduces the gap to
one reading (`J4a`: the notes' descent is prime-free) and one no-go (`(Q-bound)` is impossible); it
does **not** close it, because `J4a` is exactly the substantive statement and is read, not proved.

## 2. The prime-free interface, and why it yields (Q-fixed)

**Definition (the interface).** A *descent* of the notes' type hands back:

* **(ID1)** one formal power series `A` over one number field `K`, with **every** Taylor coefficient
  in `K` (not a truncation);
* **(ID2)** a construction that uses only the sequence `{S_j}` and **never a prime**;
* **(ID3)** the fixed polynomial identities (3) of note 125, the norm equations, the tie identity
  `Σ_k ε_k c_k f_k = const` of note 187 §3 (over `K`), and `F = 0`;
* **(ID4)** a finite derivative list `d = (d_1,…,d_m)`, fixed by `A`.

**Theorem (interface ⟹ Q-fixed).** Under (ID1)–(ID4):

1. There is a finite `B(A)`, fixed before any prime; and **(ID2)** is exactly what makes it fixed.
2. For every prime `p ∉ B(A)`, the finite equation `(E_p)` of note 187 §4 is the reduction mod `p`
   of an identity of the **same** arc `A`.
3. There is a selected prime `q* ∉ B(A)`.

*Proof.* (2) Clear the identity of (ID3) by the common denominator `c_A` of the finitely many
functions and the factorials `(m−1)!` of the orders, to get an identity in `O_K[1/c_A]`; Taylor
differentiate orders `1..m` at `u = 0` to get a linear system over `K` with matrix `M` (from `A`) and
scalars `s`; reducing `O_K[1/c_A]` at `p` gives `M_p s_p = 0`, i.e. `(E_p)` by §4's bad-set
exclusion. (1) `A`'s coefficients lie in `K` by (ID1), and the recursion that produces them divides
only by the fixed slope, so their denominators use a fixed finite prime set (§4, monoid); the
entries of `M` are polynomials in `A`'s coefficients and the fixed geometric data, so they add
finitely many primes. (3) By Schur (§3) the selected primes are infinite; `B(A)` is finite; the
difference is nonempty. ∎

**(Q-fixed) is a property of the METHOD.** The proof uses (ID1) (all coefficients), (ID2) (the
prime-free construction) and (ID3) (the identities). None mentions `w`, `nl`, or the apsidal
geometry. So any descent meeting the interface yields (Q-fixed), apsidal or not; the family enters
only through (ID3)'s specific data. The notes' descent of notes 125/126 meets the interface by
reading (§4 and the sources in §10); the apsidal adaptation of note 187 §2 meets it too, **if it
exists** (§6).

The proved content is the **implication**. That the notes' descent satisfies its hypothesis is
`J4a`, a read; chemlean has no power series, number fields or algebraic geometry, so the program
cannot check notes 125 §2–§4. This is why the leaf does not close `J4`: the gap is renamed `J4a`.

### 2.1 The two truncations, in hand

Two different integers appear and must not be confused.

* **The specialization truncation** (note 125 §4; note 124 §4). Each coordinate is killed by a
  separable polynomial over `k(t)`; its derivative has finite order `j`; one truncates the unknown
  below `k` with `k > j` and divides by the nonzero slope, then recurses. `j` is fixed by the arc,
  so this `k` is a **fixed integer of the arc**.
* **The final-division truncation** (note 125 §6). The closing contradiction uses
  `k = ⌊(C+1)l⌋ + 1`, with `l` chosen so the count `O(l^{d₀−1})` of conditions is below the
  dimension of `A₀` and `C` the fixed constant of note 125 (4). Both are fixed by `A₀`, so this `k`
  is a **fixed integer of `A₀`**.
* **The read-off degree** `b(2q+2+3j)+μ` (note 181 §2; note 129 §5's `l(N−1)` through `lN`,
  `N = 2q+6+3j`) is a different thing: it is the `t`-degree at which the contradiction is read off,
  and it **grows with `q`**. It is a coefficient **index** of the one series (ID1), not a
  truncation.

By (ID1) the arc is an element of `K[[t]]` (one series, every coefficient in `K`), so reading off at
**any** degree is well defined; this is what makes the `q`-dependent degree harmless.

## 3. The number theory, proved: Schur's theorem

Neither the second alternative nor the (Q-fixed) conclusion needs Dirichlet or Chebotarev. The
infinitude of selected primes is Schur's theorem, proved here.

**Theorem (Schur).** Let `f ∈ ℤ[x]` be nonconstant. The set of rational primes dividing some value
`f(n)` (`n ∈ ℤ`) is infinite; equivalently, `f` has a root modulo infinitely many primes.

*Proof.* Suppose the set is finite, `P = {p_1,…,p_s}` (empty allowed, `s = 0`). Since `f` is
nonconstant it takes infinitely many values, so pick `n_0` with `m := f(n_0) ≠ 0`. Let `M = p_1⋯p_s`
(with `M = 1` if `s = 0`). Write `f(x) − m = (x − n_0) h(x)` with `h ∈ ℤ[x]`. For an integer `t` put
`x_t = n_0 + m M t`; then

    f(x_t) = m + m M t · h(x_t) = m · N_t,      N_t = 1 + M t h(x_t) ∈ ℤ,

so `m | f(x_t)`. For each `p_i`, `x_t ≡ n_0 (mod p_i)`, so `f(x_t) ≡ m (mod p_i)`, and since
`M ≡ 0 (mod p_i)`, `N_t ≡ 1 (mod p_i)`. Now `h` has degree `deg f − 1 ≥ 0` (if `deg f = 1`, `h` is a
nonzero constant), so `t h(x_t)` is a nonconstant polynomial in `t`; hence `|N_t| → ∞`, and some
`t` has `|N_t| > 1`. Then `N_t` has a prime divisor `q`. Since `q | N_t | f(x_t)`, `q ∈ P`, so
`q = p_i` for some `i`; but `N_t ≡ 1 (mod q)`, i.e. `q | (N_t − 1)`. Hence `q | 1`, a contradiction.
(For `s = 0`, `q | N_t | f(x_t)` contradicts `P = ∅` outright.) ∎

**Theorem (selected primes are infinite).** Let `K` be the arc's number field; enlarge it (a fixed
step, no prime) so that `K ⊇ ℚ(i)` and `K` contains every nonzero constant `c_1,…,c_N` whose
reduction must stay nonzero. Let `θ` be an integral primitive element of `K` over `ℚ`, `f` its monic
minimum polynomial, `Δ = disc(f) · ∏_j N_{K/ℚ}(c_j)`. Then for every rational prime `p ∤ Δ` at which
`f` has a root (infinitely many by Schur), there is a ring homomorphism

    ρ : O_K[1/Δ] → 𝔽_p,     with ρ(c_j) ≠ 0 for all j,

so `p` is a **selected prime** (all used denominators are units, `i` lies in the prime field, and the
reduction lands in `𝔽_p`).

*Proof.* Pick a root `r ∈ 𝔽_p` of `f` (exists for infinitely many `p` by Schur). Then the map
`ℤ[θ] → 𝔽_p`, `θ ↦ r`, is a ring homomorphism. Since `disc(f) = [O_K : ℤ[θ]]² · d_K`, `p ∤ disc(f)`
gives `p ∤ [O_K : ℤ[θ]]`, hence `O_K = ℤ[θ] + pO_K`, and the homomorphism extends to `O_K → 𝔽_p`
with image `𝔽_p`: so `P = ker ρ` is a residue-degree-one prime over `p`. Then `i ∈ O_K` has
`ρ(i)² = ρ(−1) = −1`, so `ρ(i) ∈ 𝔽_p` is a root of `x²+1`: `i` lies in the prime field. Finally
`ρ(c_j) = 0` would force `P | (c_j)`, i.e. `p | N_{K/ℚ}(c_j)`; excluded by `p ∤ Δ`. ∎

**No Chebotarev, no Dirichlet.** A root of `f` mod `p` already gives a residue-degree-one prime,
which is all the reduction `ρ` needs; Schur supplies infinitely many such `p`, and `Δ` excludes only
finitely many. This is strictly weaker than "infinitely many primes split completely" (Chebotarev),
and it is exactly what note 124 §4 uses. **This replaces the read join `J4c` of the two earlier
attempts by a proved theorem.** The program checks the engine: the quotient `f(a+M f(a)k)/f(a)` is
an integer and `≡ 1` mod every listed prime (§3 half 1), a prime factor is **new** and is a
root-prime (§3 half 2), and the root-primes of `x²+1` are unbounded in a window.

## 4. The finite bad set B(A), fixed and prime-free

**(Finiteness and fixedness.)** `B(A)` is the set of primes at which one of the finitely many fixed
nonzero data of `A` fails to be a unit. The list depends on which descent produced `A`:

* *Notes 125/126 descent (non-apsidal).* The arc's denominator primes; `h₊h₋` and `e·(q−C)`
  (note 124 (1)); the note-126 (5) factor, which contains `w(K+w²) h₊h₋`; the selected minors of
  `M`; the factorials through the derivative order `N`. Here `w ≥ √K > 0` and `w(3K−w²) ≠ 0` on the
  compact family (note 125 (1), note 126 §3), so `w` and `w(3K−w²)` are genuine nonvanishing
  factors.
* *Apsidal adaptation (note 187 §2).* Here `w = 0` is an **identity** of the arc, so `w` is **not** a
  nonvanishing factor (and `w(K+w²)` vanishes identically, which is why note 126 (5) does not
  apply). Note 187 §2 adjoins the reciprocals of `nl`, `n²−l²`, the squared projection onto the
  binary plane and the tilt numerator `T = |N×z|²`; at the constant point it uses `A, C ≠ 0`, the
  nonzero discriminants `4(A²+J²)`, `4(C²+D²)`, `AD+JC = −nl/2 ≠ 0`, and `z ≠ 0` since `z² = 2K`.
  Any further factors needed by the adapted no-arc argument belong to `J4ap`, the open adaptation,
  not to the quantifier conclusion.

Every factor is a fixed algebraic number of `A` (or a fixed bound on the order), so `B(A)` is finite.
(The earlier draft gave one list which included `w` and `w(3K−w²)` for the apsidal arc; that was
wrong — at `w = 0` they are not nonvanishing data — and is now separated. It did not affect the
conclusion, since the interface theorem needs only finiteness and fixedness.)

**Why it does not depend on `q`:** the coefficients of `A` are built by `+` and `×` from finitely
many generators and the reciprocal of the fixed slope (notes 124 §4, 125 §4). Note 124 §4 states the
conclusion directly for an algebraic power series: "all coefficients belong to one number field and
have only finitely many denominator primes". The denominators of a sum or product involve only the
primes already dividing the factors; so the whole recursion's denominators stay inside the fixed
finite prime set of the generators. Hence the bad primes are fixed by the generators, not by the
read-off degree. (ID2) is exactly this statement read off the construction: **no prime enters the
building of `A`.** The program checks the monoid
(`arc_denominators_stay_in_a_fixed_finite_prime_set`), the finiteness of the factorial part
(`the_factorial_part_of_the_bad_set_is_the_primes_below_the_order`), and the finite-union counting
(`the_bad_set_is_a_finite_union_of_finite_sets`).

**(The usable prime.)** With `B(A)` finite (above) and the selected primes infinite (§3), a selected
prime `q* ∉ B(A)` exists; the program proves the counting lemma
(`a_finite_bad_set_leaves_a_selected_prime`) and exhibits a **non-vacuous** member of the complement
(`a_selected_prime_outside_a_finite_bad_set_exists`) — a real prime outside a named finite set, not
the tautology `X and not X`.

## 5. (Q-bound) is impossible: the moving bad set catches its own prime

**(Q-fixed) and (Q-bound) exclude different objects.** (Q-fixed) excludes one fixed finite set
`B(A)`; (Q-bound) must exclude a **moving** family `B(A_j)`. A fixed set has a fixed maximum; a
moving set indexed by the free prime does not.

**No-go.** In the only reading that makes the arc depend on `q_j`, the arc is the **truncation** at
the read-off degree `D(q_j) = b(2q_j+2+3) + μ` (a degree that grows with `q_j`), and the bad set then
carries the primes dividing the factorial coefficients of a truncation of degree `D(q_j)`, i.e.
**every prime `p ≤ D(q_j)`**. Since `q_j ≤ 2q_j+5 ≤ D(q_j)`, the bad set contains the very prime
`q_j` it is used at:

    q_j ∈ B(A_{q_j})  for every j.

So in that model **no selected prime is ever usable**, whatever the launch data and whatever the
bound `P`. Equivalently, for fixed `S_j` and any fixed bound `P(S_j)` (say `S^4`), the selected
primes are unbounded, so take `q_j > P(S_j)`; then `B(A_{q_j}) ∋ q_j > P(S_j)`, so
`B(A_{q_j}) ⊄ {p ≤ P(S_j)}`. This is a **no-go**, not a gap: `(Q-bound)` cannot be met by any
polynomial, or any function, in the launch data. The program checks both
(`the_moving_bad_set_contains_every_candidate_prime`,
`no_polynomial_bound_S_to_the_four_makes_the_moving_bad_set_bounded`) and that the bad set is fixed
exactly when the truncation is (`the_bad_set_is_fixed_exactly_when_the_truncation_is`).

**The notes never build the moving object.** The notes' truncation is fixed by the variety `A₀`
(§2.1): `l` is chosen so the count `O(l^{d₀−1})` is below `dim A₀`, and `C` is a fixed constant;
neither depends on the read-off degree. So the notes build a **fixed** bad set, and (Q-circular) —
the reading in which `B(A_j)` moves — is not what the notes do. The read-off degree is an index, not
a truncation (`one_coefficient_array_read_at_many_p_dependent_degrees`). (The program checks the
qualitative form with the proxy read-off degree `D(q) = 2q+5`; only the property that the read-off
degree is linear in `q`, hence exceeds `q`, matters, and that holds for `b(2q+2+3j)+μ` for every
fixed `j` and `b ≥ 1` with `μ ≥ 0`.)

**The earlier attempt's `H_height` was misattributed.** Notes 125 §1/§4 and 129 §6 bound the
**size/input height of the launch and sequence data** ("heights at most `R^B`", the estimate
`|P| ≥ s^{Cl}`), not the height of the arc's own generators (the starting coefficients, polynomial
constants and reciprocal slopes). Note 186 §4 says the same in words: "All height arguments here
are at launch. No later state has been approximated by rational data of some assumed height." Note
187 §2's "the required roots and denominators have polynomial height by the same argument as in note
186" is therefore a launch-level statement about the adjoined reciprocals, not a height bound on the
arc's generators. So no polynomial height bound on the arc's data follows from a height bound on the
launch — a second reason (Q-bound) is unavailable. Recorded here, not used as a proof step; it is no
longer needed as a named `sorry`, since §5's no-go does not rest on it.

**The notes leave the apsidal case open.** Note 186 §5 (its closing paragraph) says: "an apsidal
launch can have `w = 0` and both signed time branches can then share their critical values ... Neither
case is covered." That is the notes' own boundary. It is why `J4ap` is an open reduction rather than
a consequence of the notes' descent: note 187 §2 *proposes* the adaptation (impose `w = 0`, adjoin
the reciprocals) but does not carry it out.

## 6. The apsidal family: the quantifier is not the gap; existence is (J4ap)

Note 187 §1 **replaces** note 186 §1's `μ ≤ |w|` by the exact apsidal equation `Y·V = 0`, so
`w = e·z = 0`. But note 125 (1) requires `√K ≤ e·z = w ≤ √(3K)` and note 126 (5) needs
`w(3K − w²) ≠ 0`. So the note-187 arc is **not literally** the notes 125/126 descent; it needs the
adapted apsidal descent that note 187 §2 sketches (adjoin the reciprocals of `nl` and `n²−l²`, the
squared projection and the tilt numerator, all bounded on the real sequence; impose `w = 0`).

**The quantifier order is a property of the method, not of the family** (§2) — but for the apsidal
family it is conditional on the adaptation existing. The proof of the interface theorem uses only
(ID1)–(ID3); none mentions `w`. Note 187 §2's adaptation is built from the **same** kind of steps —
a `ℚ`-defined minimal algebraic set, one specialization, a fixed truncation, plus adjoined
reciprocals (prime-free elements) and the prime-free equation `w = 0` — so **if** the adapted descent
produces an arc, that arc is prime-independent by (ID1)–(ID3), apsidal or not. **What is open is
existence, not the quantifier order:** whether note 187 §2's sketch goes through is `J4ap`, the
content of H772, a different obligation. The notes do not supply it: note 186 §5 says the apsidal
`w = 0` case is not covered. The program's `the_apsidal_case_inherits_q_fixed` records this:
(Q-fixed) holds for the apsidal family **given** `J4ap`; since `J4ap` is open, the parent's apsidal
case is **not established here**.

## 7. N1 = 0, Wieferich, and the degenerate launches (not discarded)

The quantifier conclusion is per-arc and discards no launch.

* **`N1 = 0` and Wieferich.** The radial column's scalar mod `p` is `κ_p e_1(t^p)`, present at
  difference exactly `5` or absent below `5 + p/l` — a **dichotomy at one prime**, not a
  nonvanishing claim ([r3-k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md)
  §3, [h4-k5-tie-radial-column-dichotomy](h4-k5-tie-radial-column-dichotomy.md)). The usable prime
  `q*` of §4 is one prime outside `B(A)`; no statement about the infinitude of non-Wieferich primes
  is invoked or needed. `N1 = 0` is the absent case at every prime; the Wieferich primes are the
  absent case for `N1 ≠ 0`.
* **Degenerate launches.** `U_a` (`nl → 0`), `U_b` (`n² = l²`, `N2 = 0`), `U_c` (low-spin plunge)
  are **outside note 187's hypotheses** (which bound `|nl|` and `|n²−l²|` below), and the descent
  needs its adjoined coordinates bounded (note 125 §1, note 187 §2). For `U_a` the reciprocal `1/nl`
  is unbounded, so the descent's coordinate bound fails there: `U_a` is **named, not discarded**.
  `U_b` is likewise outside note 187; `U_c`'s fate is the open decision problem KM. They belong to
  the jet-tree obligations of
  [h4-k5-tie-determinantal-prime-certificate](h4-k5-tie-determinantal-prime-certificate.md) §8 and
  [h4-k5-tie-degenerate-launches-cover](h4-k5-tie-degenerate-launches-cover.md). `J4ap` is separate
  from them.

## 8. The two refutations carried

* **Refutation 1.** "The radial scalar `c₊ − c₋` is nonzero at all large primes" is **false** (the
  per-prime dichotomy). **Consequence for the quantifier:** `B(A)` must not contain a
  radial-nonvanishing factor; §4 defines `B(A)` without one, and the usable prime comes from
  finiteness alone. No non-Wieferich infinitude is invoked.
* **Refutation 2.** "Order seven on `U_b` is empty" is **false** (`O7` exists at `Δ = 7` with pole
  `5`), and the order-ten row is not the leading obstruction. **Consequence:** the quantifier lemma
  is about the arc and its bad set, not about which `U_b` row is leading; `U_b` stays open and is not
  claimed closed here.

## 9. What is proved, and what is not

**Proved here (program + hand).**

* **Schur's theorem** (complete elementary proof, §3) and the **infinitude of selected primes** (§3):
  the reduction mod `p` needs only a residue-degree-one prime, which Schur supplies for infinitely
  many `p`; no Chebotarev or Dirichlet. This discharges the number-theoretic half of the lemma
  (`J4c`), which the earlier attempts read.
* The interface theorem (§2): (ID1)–(ID4) ⟹ (Q-fixed), with the usable prime from a fixed finite
  `B(A)` and infinitely many selected primes, and a concrete non-vacuous witness (§4, program).
* `B(A)` is finite and fixed, by the finite-denominator monoid of the recursion (§4, program).
* Both truncations are fixed integers of the arc, and the read-off degree is an index that grows
  (§2.1, three theorems).
* The **(Q-bound) no-go** (§5): in the moving model the bad set contains its own prime, so no `P`
  works (program).
* The apsidal family inherits (Q-fixed) given `J4ap` (§6).

**Read joins (named `sorry`).** `J4a` (the notes' descent meets the prime-free interface, §2). This
is the substantive half of `J4`: the descent is read from notes 125 §2–§4, 126 §1–§4, 129 §6, 181 §1
and 186 §8, and no program checks it. `J4` is therefore **renamed** `J4a`, not reduced. The notes'
Noether-normalization inputs (Stacks 10.115.4, 10.116.1, cited by note 125) are used as the notes
use them and are **not read here**.

**Open.** `J4ap` (the adapted apsidal descent exists, §6 — the H772 obligation; note 186 §5 says the
apsidal `w = 0` case is not covered). The tie sign and the pole comparison are inputs from sibling
leaves; the degenerate sets `U_a, U_b, U_c` stay open (§7). Under the strict rule this leaf is **not
closed**: `J4a` is read and `J4ap` is open. In particular `(Q-fixed)` is **not** established for the
family note 187 uses; it is established only for any descent read as meeting the interface, and for
the notes 125/126 descent conditionally on `J4a`.

**Reduction in open content.** The earlier attempt on this leaf carried four `sorry` steps
(`J4a`, `J4c`, `J4ap`, `Hh`); this pass proves `J4c` (Schur, §3), removes `Hh` from the proof path
(§5's no-go does not need it), and leaves exactly `J4a` and `J4ap`.

## 10. Sources

| Source | Status |
| --- | --- |
| Note 187 §1–§5 | **read** (full) |
| Note 186 §1–§8 | **read** (full) |
| Note 125 §1–§7 | **read** (full) |
| Note 126 §1–§4 | **read** (full) |
| Note 129 §1–§7 | **read** (full) |
| Note 124 §1–§4 | **read** (full) |
| Note 181 §1–§5 | **read** (full) |
| Leaves `h4-k5-tie-arc-before-prime`, `h4-k5-tie-determinantal-prime-certificate`, `h4-k5-tie-pole-comparison-fp`, `h4-k5-tie-nonzero-scalars-outside-ba`, `h4-k5-tie-radial-column-dichotomy`, `r3-k5-tie-wieferich-per-prime-audit`, `r3-k5-tie-pole-comparison-on-G-eq-F` | **read** |
| H-ROUND3.md k5 section, LEAF_B.md H/H6/H7, H-README.md, H-ROUND2.md | **read** |
| Notes 128, 130, 122, 74, 19, 177, 100, 95, 89 | **not read here**; used only through the sibling leaves |
| Stacks 10.115.4 (Noether normalization), 10.116.1 (dimension formula) | **not read here**; used only as note 125 uses them, nothing new rests on them |
| **Schur's theorem** | **proved here** (§3); no source needed |
| Dirichlet, Chebotarev | **not used** (Schur suffices) |
| Silverman (1988); Wieferich infinitude | **not used**; nothing rests on them |
| Murray–Dermott; Arnold–Kozlov–Neishtadt | **not read**; nothing rests on them |

This repair pass re-read note 187 §1–§2, note 186 §4–§5, note 124 §4, note 125 §1–§4, note 126 §3
and note 181 §2. The Stacks lemmas (10.115.4, 10.116.1) behind the Noether normalization were
**not read**: note 125 itself says it read only their statements and used them without checking
their proofs. No floating-point run is used anywhere in this leaf; every numeric check is exact
integer arithmetic in the program.

## 11. Checks

`uv run chemlean three_bodies/leaves/h4-k5-tie-qfixed-quantifier.chem.py` →
`h4-k5-tie-qfixed-quantifier: READ from notes 125/126 (J4a), the notes' descent yields (Q-fixed); J4c
proved (Schur, no Chebotarev); (Q-bound) refuted as a no-go; residual is J4a (read) and the apsidal
descent's existence (J4ap, open)`,
`not finished (20 theorems; resting 5 on sorry, 3 on assumptions)`, exit 0.
`uv run chemlean --sorries` on the same file lists **exactly TWO** named sorries: `J4a`
(`the_notes_descent_meets_the_prime_free_interface`) and `J4ap` (`the_apsidal_descent_exists`); the
three assemblies `the_interface_yields_q_fixed`, `a_usable_selected_prime_exists_under_q_fixed`,
`the_apsidal_case_inherits_q_fixed` are the remaining "resting" theorems (2 + 3 = 5), and the 3
theorems resting on "assumptions" are the two `given`/`show` lemmas
`a_finite_bad_set_leaves_a_selected_prime` and `the_bad_set_is_a_finite_union_of_finite_sets`,
together with the assembly `a_usable_selected_prime_exists_under_q_fixed` that uses them.
`uv run ruff check` → `All checks passed!`; `uv run ruff format --check` → `1 file already
formatted`. I did not run the full test suite, repo-wide ruff, or `--sorries` on
`general_theorem.chem.py`. Only the two owned files were written; nothing was committed.
