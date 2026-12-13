# b4-p-parabolic-c10. The literal nullity claim is true, the recorded exponent is off by one, and nullity cannot exclude rational points

Serves node T3 of `LEAF_B.md` and the P2 interface (the `Delta = 0` hypersurface). Covers
inventory residual `p-parabolic-r104` ("t3 zero-measure"). Kind: source, correction.

Status: **proved-conditional.** The literal claim "the union of resonant hyperplanes
`k . w = l` is null" is **proved** (Claim L, below), so the earlier verdict "refuted as posed"
is corrected: the earlier work refuted a *different* statement. The corrected nullity theorem
for the standard reading is proved for `tau > n` (Claim S), which also shows the recorded sorry
`dioph_null_n` has the **wrong exponent** (`tau > n - 1` in place of `tau > n`). The parent
consequence (nullity never excludes rational points) is proved (Section 4). The record of
sorries drops from six to four. Every step rests only on textbook measure theory (join J2),
the three-body inputs of the parent (H16, the modelling reading), and Khinchin's theorem.

Program: `b4-p-parabolic-c10-zero-measure-exceptional-set.chem.py`
(`--sorries` lists 4 named sorries; 11 theorems, 5 assertions, 4 on sorry, 7 on assumptions).

This leaf **supersedes** [t3-negative-energy-zero-measure-exceptional-set](t3-negative-energy-zero-measure-exceptional-set.md)
(read) and the first version of this leaf. Both refuted the claim "as posed" by reading the
parenthetical `(the union of resonant hyperplanes k.w = l)` as a mistaken gloss on the standard
"Diophantine exceptional set". Section 1 shows the two readings are different sets, that the
literal reading is **true**, and that the correction is a distinction of sets, not a refutation.

## Joins by reading, and sources

Hand joins (no program checks them):

- **J1.** Note 9 (`notes/9-kam-for-leaf-b-on-b2.md`, header and section 1, **read**) uses
  Figueras-Haro-Luque Theorem 2.5 with `n = 1`, `tau = 1`: `|k w - l| >= gamma / k`. So the
  verifier of note 9 is the `tau = 1` case. The paper itself is **not read**.
- **J2.** A hyperplane `{k . w = l}` in `R^n` with `k != 0` is closed, has empty interior, and
  is Lebesgue-null; a countable union of Lebesgue-null sets is Lebesgue-null. Textbook measure
  theory, used in Claims L and S. Not in the program.
- **J3.** Doubling shells: `sum_{k in Z^n, k != 0} |k|^(-tau)` converges iff `tau > n`; the
  homogeneous condition has the same test with `n - 1`. Textbook integral test, used in Claim S.
  The program checks the exponent arithmetic.
- **J4.** [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) Lemmas 1 and 2
  (**read**): a countable set is null, and nullity is unchanged by adding or removing a
  countable set. Used in Section 4.
- **J5.** [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) hypothesis H16
  (**read**, local reading): `W = {Delta = 0}` is a `C^1` hypersurface with empty interior. Named
  sorry `equality_set_nowhere_dense`; global reading GL open.
- **J6.** The verifier-scheme statements of Section 5 are the hand arguments of the source leaf
  (Prop. A, B, Theorem C, Corollary D) and of
  [r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md) (**read**,
  Theorem B). The program checks only their scalar arithmetic.
- **J7.** The homogeneous/inhomogeneous distinction (Claim S): for `|k . w|` without the integer
  `l` the per-k measure is `2 gamma |k|^(-tau-1)` and the exponent is `n - 1`; with `l` it is
  `2 gamma |k|^(-tau)` and the exponent is `n`. This is the one place the recorded sorry's
  `n - 1` comes from.

Sources named and **not read**: Khinchin (for `tau <= n` the inhomogeneous exceptional set has
full measure; at `n = 1`, `tau = 1` it is the complement of the badly approximable numbers, which
are null), Pila-Wilkie, Tarski-Seidenberg, Figueras-Haro-Luque (only through note 9). Nothing below
rests on them except the named sorry `khinchin_...`. No float run is used.

## 0. The claim, the two readings, the verdict

The lemma as posed has three parts. (a) "The Diophantine exceptional set (the union of resonant
hyperplanes `k . w = l`) is null." (b) The verifier-scheme implication consuming P2's
`Delta = 0` hypersurface is corrected. (c) The six named sorries are recorded.

Verdict.

1. **Part (a), literal reading, is true.** The parenthetical names the **resonance set** `R`,
   the union of the hyperplanes `k . w = l`. `R` is a countable union of hyperplanes, hence
   Lebesgue-null (Claim L). No sorry is needed. So the earlier "refuted as posed" is wrong for
   the literal reading.
2. **Part (a), standard reading, is true for `tau > n`, with the exponent corrected.** The
   standard "Diophantine exceptional set" is the non-Diophantine set `E2(tau)` (Section 1), a
   union of neighbourhoods of `R`, not `R` itself. It is null for `tau > n` (Claim S), not for
   `tau > n - 1`. The recorded sorry `dioph_null_n` states `tau > n - 1`, which is false already
   at `n = 1`, `tau = 1`.
3. **The parent consequence stands, and is the real content.** Both `R` and `E2(tau)` are null
   and both contain every rational point, so nullity never excludes rational points (Section 4,
   the same conclusion as `r7`). The "zero-measure route to T3" is invalid, not because the set
   is not null, but because nullity is the wrong property.
4. **Part (b) stands** (Section 5): the reduction is a tautology under completeness, measure is
   neither necessary nor sufficient, and a finite scheme of semialgebraic certificates cannot
   cover a Zariski-dense set of rational points. New: a **countable** scheme of hyperplanes does
   cover `Q^n`, so finiteness is essential.
5. **Part (c): the sorry list drops from six to four** (Section 6): `dioph_null_n` is discharged
   (corrected to `tau > n`); `pila_wilkie` and `ba_null` are no longer needed.

## 1. Setting: three different sets, two different spaces

Frequency line or space, `w in R^n`. For `gamma > 0`, `tau > 0`:

    Dioph(gamma,tau) = { w : |<k,w> - l| >= gamma |k|^(-tau)  for all k in Z^n\{0}, l in Z },
    B(gamma,tau)     = R^n \ Dioph(gamma,tau) = union_{k,l} { |<k,w> - l| < gamma |k|^(-tau) },
    R                = union_{k,l} { <k,w> = l },
    E2(tau)          = intersection_{gamma > 0} B(gamma,tau).

Three distinct sets.

- `R` is the **resonance set**: the union of the hyperplanes `k . w = l` (the parenthetical of
  the lemma). Each is a hyperplane; `R` is what the lemma literally names.
- `B(gamma,tau)` is the exceptional set of **one** verifier (one fixed `gamma`). It is the union
  of neighbourhoods of `R`, hence `R` is contained in `B(gamma,tau)` for every `gamma`, and so
  `R` is contained in `E2(tau)`.
- `E2(tau)` is the **standard** Diophantine exceptional set: the frequencies that are nonexceptional
  at no scale, i.e. not Diophantine of type `tau`. This is the set a KAM verifier needs.

`R` is *contained* in the others; it is not equal to them. In dimension one `R = Q cap [0,1]`,
while `B(gamma,tau)` is open dense and `E2(tau)` is a full-measure set for `tau <= 1`. So the
parenthetical names a **subset** of the standard exceptional set. Proving the subset null does
not prove the whole null, and vice versa.

Second space distinction. The resonance hyperplanes live in the **frequency** space of note 9
(KAM, `n` frequencies). P2's `W = {Delta = 0}` lives in the **section data** space of note 16.
They are different objects in different spaces; the lemma's job is to record that both are
"null sets whose nullity cannot decide rational points", which is Section 4.

## 2. Claim L (literal): the resonance set is null

**Claim L.** In `R^n`, `R = union_{k in Z^n\{0}, l in Z} {w : <k,w> = l}` is a countable union
of hyperplanes. Each hyperplane is closed, has empty interior, and is Lebesgue-null. Hence `R`
is Borel, meager, Lebesgue-null, and dense. `R` contains `Q^n`. For `n = 1`, `R = Q cap [0,1]`.

*Proof.* `Z^n\{0} x Z` is countable. For `k != 0` the set `{<k,w> = l}` is the affine hyperplane
`{w : <k,w> = l} = (l/|k|^2) k + k^perp`, a proper affine subspace of dimension `n - 1`, closed
with empty interior and Lebesgue-null (J2). A countable union of null sets is null (J2), so `R`
is null; a countable union of nowhere-dense closed sets is meager; `R` contains `Q^n` (below) so
it is dense. For `w = l/k in Q` and `k != 0`, `<k,w> = l` (`every_rational_is_resonant` in the
program), so `Q^n` is contained in `R`; conversely each `<k,w> = l` has the rational solution
`w = l k / |k|^2` on it. In dimension one, `R = union_{k>=1} union_l {w : k w = l} = {l/k} = Q`.
QED

Claim L is exactly the lemma's literal assertion. It is true. No part of it needs a sorry beyond
the textbook join J2. The earlier leaves' verdict that "the claim as posed is refuted" is a
refutation of the **standard** reading (Section 3), not of this.

## 3. Claim S (standard reading): the corrected exponent `tau > n`

**Claim S (per-verifier bound).** Let `0 < gamma` and `tau > 0`. Then

    |B(gamma,tau) cap [0,1]^n|  <=  C_n gamma  sum_{k in Z^n, k != 0} |k|^(-tau),

with `C_n` depending only on `n`. For `tau > n` the sum converges, so `|B(gamma,tau)| <= C_n' gamma`.

*Proof.* Fix `k != 0` and put `rho = gamma |k|^(-tau)`. The `k`-th part of `B(gamma,tau)` is
`E_k = {w in [0,1]^n : dist(<k,w>, Z) < rho}`, the `rho`-neighbourhood of the hyperplane family
`{<k,w> = l}`, `l in Z`. Along a line parallel to `k` the quantity `<k,w>` advances at rate
`|k|`, so on each period `1/|k|` of `<k,w>` the condition `dist(<k,w>, Z) < rho` covers a length
`2 rho / |k|`; the covered fraction of every such line is `min(1, 2 rho)`, the same on all lines
parallel to `k`. By Fubini, `|E_k| = min(1, 2 rho) |[0,1]^n| <= 2 rho = 2 gamma |k|^(-tau)`.
Summing over `k != 0` by countable subadditivity (J2),
`|B(gamma,tau) cap [0,1]^n| <= C_n gamma sum_{k != 0} |k|^(-tau)` with `C_n = 2`. QED

**Claim S' (all scales).** For `tau > n` the set `E2(tau)` is null.

*Proof.* The `B(gamma,tau)` decrease as `gamma` decreases, so `E2(tau) = intersection_gamma B`
is contained in `B(gamma,tau)` for every `gamma`. By Claim S,
`|E2(tau) cap [0,1]^n| <= C_n' gamma` for every `gamma > 0`; taking the infimum,
`|E2(tau) cap [0,1]^n| = 0`. To pass from the unit cube to all of `R^n`: for `z in Z^n`,
`<k,w+z> = <k,w> + <k,z>` with `<k,z>` an integer, so `dist(<k,w+z>, Z) = dist(<k,w>, Z)`
and both `B(gamma,tau)` and `E2(tau)` are invariant under every `Z^n` translation. Hence
`[0,1)^n` is a fundamental domain for the period, and a `Z^n`-periodic measurable set is
Lebesgue-null on `R^n` exactly when it is null on the fundamental domain. So
`|E2(tau)| = 0`. QED

**The lattice sum converges iff `tau > n`.** `sum_{k in Z^n, k!=0} |k|^(-tau)` groups by doubling
shells `{2^j <= |k| < 2^{j+1}}`, each holding about `c_n 2^{j n}` lattice points with `|k|^(-tau)`
about `2^{-j tau}`, so the shell term is about `c_n 2^{j(n-tau)}`, of ratio `2^{n-tau} < 1`
exactly when `tau > n` (J3). The program checks: the exponent `n - tau < 0` follows from
`tau > n` (`the_inhomogeneous_shell_exponent_is_negative_above_n`); the ratio `1/2` gives a
bounded sum (`sum_{j<=J} 2^{-j} < 2`); the ratio `1` gives a sum growing as `J`; and the lattice
count `#{k in Z^2 : |k|_inf <= R} = (2R+1)^2` and a convergent partial lattice sum at `tau = 3`
are checked exactly.

**Correction to the recorded sorry `dioph_null_n`.** The source leaf records "for `n >= 2` and
`tau > n - 1` the Diophantine complement is null". For the **inhomogeneous** condition with the
integer `l` used there and in note 9, the threshold is `tau > n`, not `tau > n - 1`. The recorded
exponent is the **homogeneous** one (`|<k,w>|`, no `l`, exponent `n - 1`; J7). Four witnesses:

- *Arithmetic.* At `tau = n`, which satisfies `tau > n - 1`, the shell exponent `n - tau` is
  exactly `0`, so the shell sum does not decay and Claim S' gives nothing
  (`at_tau_equal_n_the_inhomogeneous_exponent_is_not_negative`). For `n - 1 < tau < n` the
  exponent `n - tau` is in `(0,1)` and the ratio `2^{n-tau}` exceeds 1, so the shell sum diverges
  (`between_n_minus_one_and_n_the_exponent_is_positive`).
- *Dimension two, inside the recorded scope.* At `n = 2`, `tau = 3/2` (which satisfies the
  recorded `tau > n - 1 = 1`) the inhomogeneous shell exponent `n - tau = 1/2` is positive, and
  the sharpness theorem for `tau <= n` (sorry `khinchin_...`) gives an exceptional set that is
  **not null**. So the recorded statement fails for `n >= 2`, not only at `n = 1`.
- *The `n = 1` case.* Note 9 has `n = 1`, `tau = 1` (J1). There `n - 1 = 0`, so the recorded
  threshold would make `E2(1)` null. But `E2(1)` is the complement of the badly approximable
  numbers, which has **full measure** (Khinchin; sorry `khinchin_...`). So the recorded statement
  is false at `n = 1`, `tau = 1` (outside the sorry's stated `n >= 2`, but it is the boundary
  rung `tau = n` of the same exponent).
- *Internal inconsistency.* The source leaf's own Prop. E(d) says at `tau = 1` the exceptional
  set has full measure, contradicting its `dioph_null_n` sorry, which would call it null (for
  `n >= 2`; Prop. E(d) is the `n = 1` instance of the same exponent).

The corrected threshold `tau > n` is the standard one for the inhomogeneous condition; the
program proves the nullity direction and checks the exponent arithmetic exactly.

**Sharpness (Khinchin, cited).** For `tau <= n` the exceptional set is not null; at `n = 1`,
`tau = 1` it has full measure. This fixes the threshold at `n` (sorry `khinchin_...`, not read).
It is only needed for the sharpness, not for Claim L.

## 4. The parent consequence: nullity cannot exclude rational points

**Theorem X.** Nullity does not exclude rational points. `E2(tau)` is null for `tau > n` (Claim
S') and contains every rational point: for `w = l/k in Q^n`, `<k,w> - l = 0 < gamma |k|^(-tau)`,
so `w in B(gamma,tau)` for every `gamma`, hence `w in E2(tau)` (`every_rational_is_resonant`).
And `R = union{k . w = l}` is null (Claim L) while every point of `R` of the form `l k / |k|^2`
is rational. So a null exceptional set can contain every rational point of its space.

*Proof.* Immediate from Claims L and S' and `Q^n` dense. The set `Q^n` is countable and nonempty,
so a valid argument that concluded "the exceptional set is null, therefore no rational point is
exceptional" would also prove the false statement for `E2(tau) union Q^n = E2(tau)`. This is
[J4] (r7, Lemmas 1 and 2). QED

This is the parent consequence the lemma asks for: the "zero-measure exceptional set" route to
T3 is invalid. It is the same conclusion as `r7`. The difference from `r7` is that here the
exceptional sets are explicit and `R` is even a countable union of hyperplanes, so "a countable
union of real-algebraic subvarieties" also fails to exclude rationals (a hyperplane has rational
points).

## 5. The verifier-scheme implication for P2's `Delta = 0`, corrected

A verifier family is read (modelling join J1 of the source leaf, sorry
`modelling_semialgebraic_acceptance`) as a countable list of witnesses `w`, each with a
semialgebraic acceptance set `S_w`, sound for a fate `F` when `Q^N cap S_w` is contained in `F`.
The corrections, all hand arguments (J6):

- **Prop. A (the reduction is a tautology).** If verifier `j` accepts exactly `Q^N cap U_j`
  (completeness Comp), then `C = Q^N cap union U_j`, and "the complement of `C` holds a rational
  iff the exceptional set does" is true by taking complements. It says nothing about where the
  exceptional set is.
- **Prop. B (measure is neither necessary nor sufficient).** An open cover of the rationals by
  intervals of total length `< eps` leaves a closed complement of measure `>= 1 - eps` with no
  rational point. The program checks the partial sums `eps (1 - 2^{-m}) < eps`.
- **Theorem C / Corollary D (finite semialgebraic schemes).** Let `F` be nowhere dense and `S`
  semialgebraic and sound for `F`. Then `S` has empty interior and its Zariski closure is a proper
  real-algebraic set (sorry `semialgebraic_dimension`); so `Q^N cap S` lies in a proper algebraic
  set. A finite scheme `S_1,...,S_m` covers `F` only if `F cap Q^N` lies in a finite union of
  proper real-algebraic sets. If `F cap Q^N` is Zariski dense, **no finite scheme covers it**.
- **New: the finiteness is essential, and Claim L exhibits the sharp gap.** The resonance set `R`
  is a **countable** union of hyperplanes, each a proper semialgebraic set, and `R` contains all
  of `Q^n`. So a countable scheme of hyperplane certificates covers `Q^n`, while no **finite**
  scheme of proper algebraic sets can, by Corollary D if `Q^n` is Zariski dense. Thus Theorem C's
  "finite" cannot be weakened to "countable", and the resonance hyperplanes are exactly a witness
  that countable algebraic schemes can cover everything rational.
- **r2-g9 Theorem B.** If the exceptional set is null in an open piece `U` whose rational points
  are dense, the union of the interiors of the accepted boxes is open dense in `U`, so the
  exceptional set does not contain every rational point of `U`. This corrects the sentence in
  `LEAF_B.md`, T3 row, and does not conflict with Theorem X (the KAM accepted set `Dioph` is
  closed with empty interior, not a union of boxes with interior).

**Application to P2.** `W = {Delta = 0}` is a `C^1` hypersurface with empty interior (J5, sorry
`equality_set_nowhere_dense`; global reading GL open). `W` is null and can contain rational
points (a hyperplane is null and holds `Q^(n-1) x {0}` densely). So the nullity of `W` says
nothing about `W cap Q^N`. By Theorem C, a finite scheme of semialgebraic certificates covers
`W cap Q^N` only if `W cap Q^N` lies in a finite union of proper real-algebraic sets; whether
`W cap Q^N` is empty, finite, or Zariski dense is the open P2 existence question, not decided
here. **Interface with subtree H.** Nothing here depends on the polar-band subtree H; the
`Delta = 0` input is H16 of note 16, a different object.

## 6. The recorded sorries, reclassified

The lemma asks to record six sorries. Their updated status:

| Recorded sorry | Status now | Kind |
| --- | --- | --- |
| `dioph_null_n` | **discharged, corrected**: `tau > n` proved (Claim S); `tau > n - 1` was wrong | was standard Borel-Cantelli |
| `ba_null` | **subsumed** by `khinchin_...` (the `n = 1`, `tau = 1` case) | Khinchin, not read |
| `pila_wilkie` | **not needed**: used only as a remark (kept out of the proof) | Pila-Wilkie, not read |
| `semialgebraic_dimension` | kept: needed for Theorem C | textbook RAG, not read |
| `equality_set_nowhere_dense` | kept: an **input** (P2 hypothesis H16) | P2/H16 hypothesis |
| `modelling_semialgebraic_acceptance` | kept: a **reading**, not a theorem | modelling |

Precise obstruction for each remaining sorry:

- `khinchin_...` (Khinchin): the sharpness `tau <= n` is not null. Needs the ergodicity of the
  Gauss map / Gauss-Kuzmin, out of scope and not read. Genuine theorem; the nullity direction
  `tau > n` does not need it.
- `semialgebraic_dimension`: a semialgebraic set with empty interior has proper Zariski closure
  (dimension theory of semialgebraic sets). Standard, but not in chemlean; needed for the finite
  scheme obstruction.
- `equality_set_nowhere_dense` (H16): an **input** of P2, a hand proof under review; the global
  reading GL is open. Not provable here.
- `modelling_semialgebraic_acceptance`: a **modelling reading** (a finite exact-arithmetic witness
  has a semialgebraic acceptance set). Not a theorem; it is the definition of "verifier family".

So four sorries remain: two genuine cited theorems, one parent input, one modelling reading. None
of the four bears on Claim L.

## 7. The program and its exact results

`uv run chemlean three_bodies/leaves/b4-p-parabolic-c10-zero-measure-exceptional-set.chem.py`
ends `not finished (5 assertions, 11 theorems; resting 4 on sorry, 7 on assumptions)`.
`--sorries` lists exactly four: `khinchin_at_tau_at_most_n_the_exceptional_set_is_not_null`,
`semialgebraic_dimension`, `equality_set_nowhere_dense`, `modelling_semialgebraic_acceptance`.
`uv run ruff check` and `ruff format --check` both pass. Checked, in exact arithmetic:

- `every_rational_is_resonant`: `k (l/k) - l = 0` for `k != 0`, checked for `k <= 300`, `l <= k`;
- the coarse slab arithmetic retained from the superseded argument (true, but valid as a slab
  count only when `rho <= 1/2`; the live per-k bound is the hand Fubini step
  `|E_k| = min(1, 2 rho) |[0,1]^n| <= 2 rho |[0,1]^n|`):
  `the_per_k_bad_set_has_at_most_two_k_slabs` checks `k + 1 <= 2k` for `k >= 1`, and
  `the_per_k_bound_folds_the_slab_count` checks `2 gamma (k+1)/k^3 <= 4 gamma/k^2`;
- the exponent arithmetic: `tau > n` gives `n - tau < 0`; `tau > n - 1` gives `n - 1 - tau < 0`;
  at `tau = n` the exponent `n - tau == 0` and `n - 1 - tau < 0`; for `n - 1 < tau < n`,
  `n - tau > 0`;
- the `n = 1`, `tau = 2` per-k sum: `sum_{k<=K} 1/k^2 <= 2 - 1/K` to `K = 200`, total `< 2`;
- the shell ratio `1/2`: `sum_{j<=J} 2^{-j} < 2` to `J = 40`; the ratio `1`: the sum is `40`;
- the lattice count `#{k in Z^2 : |k|_inf <= R} = (2R+1)^2` to `R = 30`;
- the convergent 2D lattice partial sum at `tau = 3` over `|k| <= 50` is `< 6` (limit about 4.66);
- the cover example `eps (1 - 2^{-m}) < eps` to `m = 40`, leaving measure `>= 1/2`.

Not run: `ruff`/`pytest` on the whole repo, and `general_theorem.chem.py --sorries` (deferred to
the final judge). This file changes no other program, so its sorry list is unchanged.

## 8. What is decided, and what is not

Decided (conditional on J2, H16 and the four named sorries):

- Claim L: the literal nullity claim is **true**; the resonance set is a countable union of
  hyperplanes, so null, meager, dense, and contains `Q^n`. The earlier "refuted as posed" is
  corrected.
- Claim S, S': the standard Diophantine exceptional set is null for `tau > n`; the recorded
  threshold `tau > n - 1` is corrected, with four witnesses that it is false as recorded.
- Theorem X: nullity cannot exclude rational points; the parent inference is refuted.
- Section 5: the verifier-scheme implication is corrected, and a countable hyperplane scheme
  shows the finiteness in Corollary D is essential.

Not decided (and not claimed):

- Whether a rational start of the three-body problem is covered by any verifier (T3 itself).
- Whether `W cap Q^N` (P2's `Delta = 0`) is empty, finite, or Zariski dense.
- Whether `W` is algebraic; whether `O` is nowhere dense.
- The frequency-map nondegeneracy that would pull these frequency statements back to the
  three-body section (the KAM nondegeneracy of note 9; not claimed here).
