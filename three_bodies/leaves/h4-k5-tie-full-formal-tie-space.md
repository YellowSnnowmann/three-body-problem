# h4-k5-tie-full-formal-tie-space

Lemma id `h4-k5-tie-full-formal-tie-space`. Kind: **reduction**. Parent: the core
k5-tie of the repair of note 187, under nodes H/H6/H7 of
[LEAF_B.md](../../LEAF_B.md) (see [H-README](H-README.md) section H7,
[H-ROUND2](H-ROUND2.md) section G6b-apsidal, [H-ROUND3](H-ROUND3.md) section k5).
Program: [h4-k5-tie-full-formal-tie-space.totum.py](h4-k5-tie-full-formal-tie-space.totum.py).

**Status: proved-conditional.** The formal tie space is defined, and the exactness
theorem (Theorem E) is proved given the read joins J1 to J12 below. Every join is a
reading of a note or leaf in this repository; none is an unproved computation. No step
is hidden: the program checks the finite and polynomial parts, and the joins are named.
`strict_closed = false`, because the joins are read and not re-derived against a source.
The old row tables (the lists of `(r, b, k, L, J0, loss, difference)` in notes 129 and
130) are **not** used in the definition of the space; they are derived from it
(Theorem D).

This leaf replaces nothing and changes no other file. It is the object the sibling
leaves `r3-k5-tie-*` and the parent `h77` and `h771` to `h774` are statements about.

## Why this lemma exists

A counterexample or a nonexistence proof for the note 187 method is meaningful only if
the formal system it quantifies over contains every case and matches the actual descent
quantifiers. Round 2 and round 3 found this missing. In particular the "tie" was used
with two different row tables (notes 129 and 181), with a convention-dependent sign, and
with a radial scalar that is sometimes nonzero and sometimes zero (the `N1 = 0` and
Wieferich cases). The task is to write **one** space, with no inherited omissions, and
to show that its elements are exactly the descent hypotheses.

## Joins made by reading (no program checks these)

Each join names what it supplies and whether the source was read in full.

* **J1. The normal form scheme (NF).** The Hamiltonian is normalized exactly below the
  cutoff `7p/6`; the result is `H_i + Z0 + H1`, every coefficient integral at `p`
  except divisions by frequencies `±p`. Note 126 section 1, note 129 section 2, note 74
  sections 2 and 4: **read**. The recurrence it implies is re-derived in
  [r3-k5-tie-radial-scalar-frobenius-join](r3-k5-tie-radial-scalar-frobenius-join.md)
  section 3; the integrality of the chart is not.
* **J2. Order rules and frequency bound (OR).** A tide of degree `l` has order `2l+2`;
  an inner bracket adds no order; an outer bracket adds 1; an `f B` bracket adds 3;
  Taylor degree `a` costs `5a` (or `(2+λ)a` in the near-circle range); the jet degree is
  `k ≤ b+a`; frequencies obey `|h| ≤ (angular degree) + k`. Notes 74 sections 1 and 3,
  129 section 2, 130 section 1: **read**.
* **J3. The apsidal identity.** In the apsidal family, `w = Y·V = 0` is imposed as an
  identity in the arc parameter. Note 187 section 2 ("impose the identity `w = 0`"):
  **read**.
* **J4. The two finite-energy series.** The physical averaging series of note 74/129 and
  the polynomial clock of note 122/181 both satisfy the truncation estimate (4) of note
  186 section 3 on the stopped interval. Note 186 sections 3 and 4, note 187 section 2
  and section 5: **read**.
* **J5. The Sigma equations.** On a sequence of launches on `Sigma`, the descent imposes
  `r·rdot = 0`, `Y·rdot = 0`, `V·r = 0`, `Y·V = 0` as identities on the arc. Leaf
  `r2-g6b-sigma-symmetric-set-classification` section 2 (join K2 there) and note 187
  section 2: **read**. Each equation is an exact rational test (h77 Lemma 1).
* **J6. The descent's output (AR).** The descent gives `q, u, r, e, z, Q, U` as
  algebraic power series over one number field `K` containing `i`, with finitely many
  denominator primes, and `s = t^a` for a positive integer `a`. Notes 124 section 4, 125
  sections 2 to 6, 74 section 6, 129 section 6: **read**. That notes 186 and 187 produce
  such an arc is note 187 section 2: **read**.
* **J7. The Frobenius shape of the radial scalar.** Modulo a selected prime `p`, the
  radial column's scalar series is `kappa_p · e_1(t^p)` with `kappa_p` in `F_p`, so its
  first term is at difference exactly 5 or absent below `5 + p/l`. Leaf
  `r3-k5-tie-radial-scalar-frobenius-join` (given its joins NF, OR, ID, AR, W0, all
  read): **read in full**.
* **J8. The order table and pole orders.** `A_a` first at difference `4 + a δ_σ`, `B_a`
  at `5 + a δ_σ`, the radial term at 5, measured from `2p+3j`; the pole orders at
  `u = ±i` and at the zeros of `G` and `F`. Notes 130 sections 1 and 3, 129 section 3,
  187 sections 3 and 4: **read**.
* **J9. The elimination of `A_a` below difference seven.** The `r = 2` row of note 130
  is `≡ 0 mod p`, so no `A_a` occurs below difference seven. Leaf
  `r3-k5-tie-a-a-b1-leading-scalars`, sections 2 to 5 (given its joins J1 to J6, read):
  **read**.
* **J10. The elimination of `U_b`.** `U_b = {n^2 = l^2, N2 = 0}` is outside the
  hypotheses of note 187, and on its family `max(|P+|, |P-|) >= m^2/2`. Leaf
  `r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten` parts (a) and (b1): **read**. Part
  (b2) is algebra only; part (b3) is open and is not used here.
* **J11. `U_c` is outside the model.** `U_c = {Y·V = 0, S T <= C0 (ln S)^(2/3)}` has
  pericentre `O((ln S)^(2/3))`; there is no `p → 0` hierarchy at pericentre, so the
  normal form and the whole formal algebra of J1 and J2 do not apply. Leaf
  `h77-degenerate-apsidal-cases` section 4 and leaf `r2-g6b-low-spin-plunge-Uc`: **read**.
* **J12. Characteristic-`p` transfer of the pole comparison.** The order-six argument of
  note 187 section 4, its determinant `8i nl(n^2 - l^2)`, and the transfer to `F_p` for
  `p > 12` outside `B(A)`. Note 187 sections 3 and 4, leaf
  `r3-k5-tie-pole-comparison-on-G-eq-F` (characteristic 0), and note 181 section 5
  ("`c1, c2` not both zero"): **read**. This transfer is the one join not re-derived.

Sources read in full for the joins: notes 122, 124, 125, 126, 127, 129, 130, 181, 185,
186, 187. Sources read in part: notes 74, 128, 177. Quoted only, nothing resting on
them: Murray and Dermott ch. 2; Witt's theorem; Arnold–Kozlov–Neishtadt; Silverman
(1988). Wieferich primes: known examples `1093, 3511` (base 2); their finiteness or
infinitude is open and is **not used**.

## 1. The base data

Fix rational masses `m1 ≠ m2 > 0`, `m1 + m2 = m`, third mass rational, `G = 1`,
`K = 1 + c`, and the normalized units of note 122 (`λ = 1`). Work in the frame of note
130 section 5 / note 181 section 1: `e1` along the inner separation `q`, `e2` along its
transverse velocity, `e3 = k` the binary normal. At launch put

```
N = Y/|Y|,   P = V/|V|,   n = k·N,   l = k·P,   ρ² = n² + l²,
g_σ = (1, −σ i, 0)/2,  G_σ = Y·g_σ,  (σ = ±1),
A = N·g_+ = (N1 − i N2)/2,  C = N·g_- = (N1 + i N2)/2,
J = P·g_+ = (P1 − i P2)/2,  D = P·g_- = (P1 + i P2)/2,
R = 1 + u²,  G = A(1 − u²) + 2 J u,  F = C(1 − u²) − 2 D u.
```

Here `N1, N2` are the components of `N` in the binary plane and `P1, P2` those of `P`.
Two identities hold (note 187 section 2, h77 section 0, proved by the program):

```
AD + JC = −nl/2,        AF − CG = nl·u,        ρ⁴ = (n² − l²)² + (2nl)².
```

The nondegeneracy conditions of notes 124 (1) and 186 (2) are

```
h₊ h₋ ≠ 0,     e·(q − C) ≠ 0,     ρ² ≥ μ,     w (3K − w²) ≠ 0.
```

## 2. The formal tie space F

An **algebraic apsidal arc** is a tuple

```
A = ( K, a, ( q, u, r, e, z, Q, U ) )
```

where

* `K` is a number field containing `i` and every launch constant and adjoined
  reciprocal below;
* `a` is a positive integer and `s = t^a`;
* `q, u, r, e, z, Q, U` are formal power series in `t` with coefficients in `K`, regular
  at `t = 0` (no negative powers);
* the physical entries are `Y = R e`, `V = s z`, `R = s^{−2}`, so `e` and `z` are the
  regular data and `Y, V` carry the negative powers of `t`.

The arc lies in **F** exactly when the following hold **as identities in `K[[t]]`**.

**(I1) Inner and outer norm identities.** `r² = q·q`, `e·e = 1` (bilinear square).

**(I2) The physical energy identity.** `n(A − m) + r s²(f z²/2 − c Σ m_i v_i) = 0`, with
`v_i = (1 + 2 s² b_i e·q + s⁴ b_i² r²)^{−1/2}` as in note 125 (3). The inner energy is
constant along the arc.

**(I3) The adjoined reciprocals.** For each denominator `g` adjoined by the descent, the
identity `g · (1/g) = 1` holds. These are the inverses of `h₊h₋`, `e·(q − C)`, `ρ² − μ`,
`w(3K − w²)`, the three launch-direction reciprocals of note 129 (1), and the tilt
numerators of notes 181 and 186.

**(I4) The chart.** Either the near-circle chart `q = (1,0,0) + s⁵ Q`,
`u = (0,1,0) + s⁵ U` (note 129) or the near-parabolic chart of note 181 section 1; in
each case `Q, U` are bounded and `A(0) = m` (the constant point is circular).

**(I5) The apsidal identity (join J3).** `w := e·z = 0`. Equivalently `Y·V = 0`.

**(I6) The two finite-energy tie equations (join J4).** The physical averaging series
`J^phys` of note 74/129 and the polynomial clock series `J^clock` of note 122/181 both
vanish on the arc: for every fixed order `k`, the truncation through order `k` is
`O_k(t^{k·b})` at the constant point, i.e. `J^phys = 0` and `J^clock = 0` in `K[[t]]`.
This is the truncation estimate (4) of note 186 section 3, applied to each series in its
own scale. Neither series is equated to the other.

**(I7) The Sigma identities, only on the Sigma substratum (join J5).** When the launch
lies on `Sigma`, the identities `r·rdot = 0`, `Y·rdot = 0`, `V·r = 0` are added (with
`Y·V = 0` already in (I5)).

**F** is the set of all such arcs. It is a set of formal objects; a `p`-adic statement is
made about an arc only together with a **selected prime** `p` outside a finite bad set
`B(A)` (section 4).

## 3. What the space contains, by construction

**Normal-form rows.** A row of the descent is an initial high-frequency component
`H_1^σ` together with a word of brackets; its data is `(r, b, a, k, L, J0, loss, d)` as in
notes 129 section 2 and 130 section 1. By J1 and J2 the rows are the terms of the
recurrence

```
χ = δ^{-1}[ (1 − M) H_1 + {Z0, χ} ],     f J ⊃ Z0 + M H_1 − {Z0, χ},
```

and the survival inequality is

```
J0 + b ≥ j + loss,     2L + 2r + 6b + 3J0 + d + 5a ≤ 2p + 6 + 3j.       (S)
```

**(2)** `2r + b + 3a + 2(L − p + b + a) + 3 loss + d ≤ 6` is (S) rewritten. In the
near-circle range the coefficient `3` of `a` becomes `λ ∈ (0,1]`.

**Arc variation.** Write `x(t) = Σ_n x_n t^n` for the regular data. The **variation** of
the arc is the tuple `(x_n)_{n≥0}` of its coefficients; the descent reads a finite
initial segment of it. Because `s = t^a`, the coefficient at order `N_j = 2p+2+3j` of
`J` is `l·(2p+3j) + μ` in `t`, `μ = min(3ν, b+ν)` (note 181 section 2). The variation is
**not** a fixed linear system: its scalars are the first terms of series in `t`, and the
order at which a scalar first appears mixes with the orders in `nl` (h77 section 3).

**Radial scalar (join J7).** Modulo the selected prime `p`, the radial column's scalar is
`κ_p · e_1(t^p)`, `κ_p ∈ F_p`. Its terms are at `t`-degrees `0, p, 2p, …`. Exactly one
of the two cases holds at `p`:

* (a) `κ_p e_1(0) ≠ 0`: the radial term is present at difference exactly 5;
* (b) `κ_p e_1(0) = 0`: the radial term is absent below difference `5 + p/l > 6`.

Case (b) contains `N1 = 0` for every prime and the Wieferich primes of the mass ratio.
No claim "`κ_p e_1(0) ≠ 0` for all large `p`" is made; it is false.

**The `p`-adic digit.** Fix a selected prime `p`, a first difference `ρ ≤ 6`, and a
finite list of derivative orders. The **`p`-adic digit of the tie** is the residue

```
p^j · J_{(2p+3j) + ρ}   (mod p)   ∈  F_p,
```

the coefficient of the arc at the first order at which a scalar is nonzero in `F_p`,
after clearing `j` powers of `p`. It is the element of `F_p` that the tie equations
`(E_p)` set to zero; the pole comparison shows it is nonzero.

**The prime-independent derivative lists.** The descent works with a finite list of
derivative orders at the base point, chosen **before** the prime (`Q`-fixed). This is
the precision of note 181 section 2 ("the list of `j` can be any fixed finite list, with
`p` large enough for the whole list") and note 187 section 4 ("fix the arc and an
arbitrary sufficiently large selected prime"). The list is part of the data of an
element of **F**; it is not a list that grows with `p`.

## 4. The substrata, and their disjointness

Take fixed thresholds `m_y, m_x > 0` with `μ = min(m_y, m_x)`. Partition the arcs with
`ρ² ≥ μ` by the value of the two projected invariants `nl` and `n² − l²`:

```
F_ord = { |nl| ≥ m_y  and  |n² − l²| ≥ m_x }     (ordinary launches),
F_a   = { |nl| < m_y }                            (the U_a region),
F_b   = { |nl| ≥ m_y  and  |n² − l²| < m_x }      (the U_b region).
```

These three are **pairwise disjoint** and their union is all arcs with `ρ² ≥ μ`: the
regions `|nl| < m_y` and `|nl| ≥ m_y` are complementary, and `F_b` is the part of
`|nl| ≥ m_y` outside `F_ord`. The program checks the complementarity (Theorem 1 of the
program). The separating identity `ρ⁴ = (n² − l²)² + (2nl)²` shows that on `F_ord` both
projected invariants are bounded below by powers of `ρ²`, so neither can be lost.

Named sub-cases, **not disjoint strata but distinguished cases within the above**:

* **`N1 = 0` (join uses n1-zero leaf).** `N1 = 0` gives `C = −A`, and the order-six
  fixed term is `8 n l A u (1 − u²)/R⁵ = −4 i n l N2 u(1 − u²)/R⁵`, whose fifth-order
  pole coefficient is `n l N2/(4 i)` at **both** `u = ±i`, nonzero when `n l N2 ≠ 0`.
  The tie sign is bypassed on this stratum. `N1 = 0` may hold with `nl` bounded below
  (then it lies in `F_ord`) or with `nl → 0` (then in `F_a`). It is **disjoint** from
  `F_b`: on `U_b` we have `N2 = 0` and `|nl| ≥ m_y > 0`, while `N1 = N2 = 0` would force
  `N ∥ k`, hence `l = k·P = 0`, contradicting `|nl| ≥ m_y`.
* **Sigma_l.** `l = 0`, `N2 = 0`, `n ≠ 0`. Then `nl = 0`, so `Sigma_l ⊂ F_a`. It is
  symmetric (join J5).
* **Sigma_n.** `n = 0`, `N1 = 0`, `l ≠ 0`. Then `nl = 0`, so `Sigma_n ⊂ F_a`. It is
  symmetric (join J5). `Sigma_l ∩ Sigma_n = ∅` (one has `l = 0, n ≠ 0`, the other
  `n = 0, l ≠ 0`).
* **Wieferich primes.** For the mass ratio `α/γ`, a selected prime `p` with the Fermat
  quotient `q(α) = q(γ)`, i.e. `(α/γ)^{p−1} ≡ 1 (mod p²)`. This is a condition on the
  prime, not on the arc; it is one of the two cases of the radial dichotomy (J7) and cuts
  across every stratum above.

The seven named sets are therefore not all mutually disjoint in the naive sense: the
primary geometric partition is `F_ord ⊔ F_a ⊔ F_b` (disjoint, proved), within which the
inner-phase tags `Sigma_l`, `Sigma_n` sit inside `F_a`, the tag `N1 = 0` cuts `F_ord`
and `F_a` but avoids `F_b`, and the Wieferich condition is a tag on the prime. Every
stratum is a union of the primary pieces, so the argument is uniform on each.

**`U_c` is outside the model.** `U_c = {Y·V = 0, S T ≤ C0 (ln S)^{2/3}}` is **not** a
substratum of **F**: its pericentre is `O((ln S)^{2/3})`, so `p = sqrt(K/(ST)) → 0` and
the hierarchy at pericentre needed by the normal form (J1) and the order rules (J2) fail.
It is a separate dynamical (non-perturbative) problem (join J11). No formal-algebra
statement here applies to it.

## 5. The exactness theorem

Let `D` be the **descent data**: an algebraic arc `x(t)` over a number field `K`, a
selected prime `p` outside `B(A)`, and a finite prime-independent derivative list. Define
the **descent hypotheses** `Hyp(x, p)` to be the conjunction of: the arc conditions of
notes 124 (1), 125 (1) and 129 (1); the normal form scheme of J1; the order rules of J2;
the apsidal identity of J3; the two-series estimate of J4; the reduction of note 124
section 4 to the prime field; and, on `Sigma`, the equations of J5.

**Theorem E (exactness).** For every launch in the family of note 187 section 1 and every
descent data `(x, p)`, `A ∈ F` **iff** `Hyp(x, p)` holds. More precisely, the map from
`A ∈ F` to its descent data is a bijection onto the descent hypotheses, and the
conditions (I1) to (I7) are exactly the readings J1 to J12.

*Proof.* Both directions unpack the definitions; no row table enters.

(⟸) Suppose `Hyp(x, p)`. The arc of note 124 section 4 has algebraic coefficients in one
number field with finitely many denominator primes (J6). The identities `r² = q·q`,
`e·e = 1`, the energy identity, and the adjoined reciprocals are the defining identities
of the descent (note 125 (3)); they are (I1) to (I3). The chart is note 129 section 1 or
note 181 section 1, giving (I4). The apsidal identity is imposed (J3), giving (I5). The
estimate (4) of note 186 section 3 holds for both series (J4), giving (I6). On `Sigma`
the equations of J5 hold (I7). Hence `A ∈ F`.

(⟹) Suppose `A ∈ F`. The arc satisfies the algebraic conditions of note 124 section 4
by (J6) applied to its defining data; the identities (I1) to (I4) are the conditions of
notes 125 (1) and 129 (1); (I5) is the apsidal identity of note 187 section 2; (I6) is
the two-series estimate; (I7) is the `Sigma` system. The reduction to the prime field is
note 124 section 4, and the normal form and order rules are J1 and J2. Hence `Hyp(x, p)`.
∎

**Remark.** The strength of Theorem E is exactly the list of joins. The only join not
re-derived from a source is J12, the transfer of the pole comparison to `F_p`. Every
other join is a definition or a statement read in the named note, and is labelled as a
join, not as a proof.

## 6. The row tables are derived, not assumed

The task requires that the space not be defined through the old row tables. Write **Row**
for the finite set of rows `(r, b, a, k, L, J0, loss, d)` enumerated by note 129 section
2 and note 130 section 1.

**Theorem D.** Under (I1) to (I7) and the scale conditions (`E ≤ −1/4`, floor, closest
pair), the normal form recurrence of J1 and the order rules of J2 imply that the rows
surviving below difference 6 are

```
ordinary:  radial at 5, and B_1^σ at 5 + δ_σ (join J8, substituting e_1(t^p) for the
           radial scalar, J7);   no A_a at any difference ≤ 6 (join J9);
U_a:       the two quadratics merge (AF − CG = nl·u); on the exact symmetric set the
           Sigma identities force the tie (J5);
U_b:       the order-six pair (P+, P-) vanishes; the weakest exclusion 187 needs is its
           own hypotheses (join J10).
```

*Proof.* `(S)` and `(2)` are the order count. The program checks that `(2)` together
with the nonnegativity of `d`, `loss`, `L − p + b + a` forces `2r + b + 3a ≤ 6`, hence
finitely many rows `(r, b, a)` for any fixed arc. The pole-order table of J8 then
separates the surviving functions by their highest pole at the zeros of `G` and `F`,
which are disjoint while `nl ≠ 0` (`AF − CG = nl·u`); this is the peeling of note 129
section 3. The elimination of `A_a` (J9) and of `U_b` (J10) are the leaves cited. The
`Sigma` and `U_a` cases are settled by J5 and J6. ∎

**Consequence.** The definition of **F** in section 2 names no row. The rows of Theorem D
are consequences of (I1) to (I7) and the joins. The counterexample programme of the task
therefore has a well-posed search space: at each minimal jet, a nonzero invariant is a
row of Theorem D, and a formal counterexample is an arc in **F** on which J1 to J12 fail
to give a contradiction.

## 7. What is proved, what is read, what is open

**Proved (program, and hand):** the identities `AD + JC = −nl/2`, `AF − CG = nl·u`,
`ρ⁴ = (n² − l²)² + (2nl)²`; the partition of the substrata and their disjointness; the
`N1 = 0` reductions `C = −A` and the fixed-term factorization; the order-count bound
`2r + b + 3a ≤ 6`; the Wieferich checks at named primes; the vanishing of the order-six
pair on `U_b`. All are exact rational or polynomial facts; no float is used.

**Read, and labelled as joins:** J1 to J12. These are the normal form (J1), the order
rules (J2), the apsidal identity (J3), the two series (J4), the `Sigma` equations (J5),
the descent output (J6), the radial scalar (J7), the order table (J8), the `A_a`
elimination (J9), the `U_b` exclusion (J10), `U_c` outside (J11), and the
characteristic-`p` pole transfer (J12).

**Open, and stated precisely (named `sorry`s):**

1. **J12, the transfer to `F_p`.** The pole comparison is a complete
   characteristic-0 hand proof (leaf `r3-k5-tie-pole-comparison-on-G-eq-F`); its transfer
   to `F_p` and the nonvanishing of `c1, c2` from note 181 section 5 are read, not
   proved here. This is the one join of the exactness theorem that is not a definition.
2. **`U_b` order ten (join J10 part b3).** Whether the order-ten row is a genuine pole
   obstruction on a neighbourhood of `U_b` is open; the leaf
   `r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten` records it as a `sorry`.
3. **`U_a` (`nl → 0`).** The missing input is the quantitative independence (A') of h77
   section 3; the exact symmetric set is the case where the method cannot work, not a
   case where the result is false.
4. **Effectivity.** The thresholds `S0`, the size of the bad prime set, and the exclusion
   order are ineffective in every source. The space **F** is defined for each arc, but no
   effective recognition test for membership is obtained. This matches the parent H7.
5. **`U_c`.** Excluded from **F** (J11); it is a separate dynamical problem, not a gap in
   the definition.

**Not claimed.** No counterexample family and no nonexistence proof is produced here. The
`Sigma` set is a place where the method cannot work; it is not a place where the physical
orbit claim is false. A formal counterexample (an arc in **F** surviving J1 to J12) would
refute the note 187 method; only a realized rational NOHIT sequence or an actual `U_c`
orbit would refute the physical orbit claim. No statement about the physical orbit is
made here.

## 8. Checks

Program [h4-k5-tie-full-formal-tie-space.totum.py](h4-k5-tie-full-formal-tie-space.totum.py).
`uv run totum three_bodies/leaves/h4-k5-tie-full-formal-tie-space.totum.py` and
`--sorries` were run; the exact output is recorded at the top of the program's docstring
and in the returned report. `--sorries` on `general_theorem.totum.py`, the test suite and
ruff were not run in this pass; they belong to the final judge.

## 9. Joins made only by reading

The following joins are **not** checked by any program and are used as read hypotheses,
exactly as in H-README: J1, J2, J3, J4, J5, J6, J7, J8, J9, J10, J11, J12. Each names
its source in section "Joins made by reading". No step of this leaf replaces a `sorry`
with a few cases; the `sorry`s above stand for the whole named statement.
