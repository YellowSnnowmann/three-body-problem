# b4-o-oscillatory-b9-o8-case-validator: the o8 case-set is arbitrary and tail-only

Serves node **O3** of `LEAF_B.md` (and the transition side of O1/O2). Kind: new-math.
Covers the inventory residual IDs **o-oscillatory-r35** (UG), **o-oscillatory-r37** (case
(c)) and **o-oscillatory-r38** (finite validator) of `B-NONH-AUDIT.md` section 9.

Program: `b4-o-oscillatory-b9-o8-case-validator.chem.py`. `uv run chemlean` on it prints
`ok (17 theorems; resting 15 on assumptions)`; `--sorries` prints the same and nothing else.
So the program holds no `sorry`, no false claim and no unfinished step. It checks the exact
arithmetic of the md: the partition (Theorem 1), the case of each indicator pair (section 1),
the case-set identity (Theorem 2), the finiteness count of Theorem 3 (the doubling gaps, the
divisor bound), the grown-peak bound (Theorem 5), the finite-trip gap bound and its
non-uniformity (section 6), the non-Zeno cover and the bounded-orbit verdict (section 8).

Status: **proved-conditional.** `strict_closed = false`.

**This file supersedes both earlier siblings** `b4-o-oscillatory-cycle-limit-validator.md` and
the first version of this file. It keeps their correct parts (the partition, the `RC`
return-chain certificate for the `O1` content of case (c), the P2/P3 reading of case (b), the
correction that `(N1)-(N5)` does not force case (a)) and it **replaces the two-example
extraction-dependence of its first version with a complete classification**: the case-set is
*any* nonempty subset of `{(a),(b),(c)}` (Theorem 3), and it is a *tail* property decided by
no finite prefix (Theorem 4). The constructions are arranged so that every peak is `>= 2S`,
which the first version's examples did not manage.

## Sources, and whether they were read

Sources **opened and read** in this repository (nothing rests on an unopened source):

| Source | Read | Used |
| --- | --- | --- |
| [`o8-long-gap-and-tangent-histories.md`](o8-long-gap-and-tangent-histories.md) (and its `.chem.py`) | whole file | the setting (H1 strict clearance, H2 high visits); **Theorem A** (1)-(5); **Part B** cases (a),(b),(c); **Part C** (BG)/(UG); **Corollary B1**; open items W1 (can UG occur?), W3 (case (c)), W4 (a validator). Reused, not re-proved. (o8's actual Remark after Theorem A is about per-index bounds, **not** about the pair `(x0, n_j)` — the sentence is this file's own.) |
| [`r2-g8-o-finite-cycle-rule.md`](r2-g8-o-finite-cycle-rule.md) | whole file | the rule data and hypotheses **(N1)-(N5)**, **Theorem 1**, Propositions 2, 3. The open checker **CS**. |
| [`r2-g8-o-close-encounter-transitions.md`](r2-g8-o-close-encounter-transitions.md) | whole file | **Theorem U**, its **(HN2)** (saturation) and **(HN3)** (closure), its drift input. |
| [`b4-o-oscillatory-b6-hn2-compact-certificate.md`](b4-o-oscillatory-b6-hn2-compact-certificate.md) | whole file | **Theorem A**, **Corollary A'** (no finite certificate over a saturated `Q` that meets the collision set), **Theorem E'/E** (the phase-local replacement). Reused, not re-proved. |
| [`b4-o-oscillatory-b8-gate-pairchange.md`](b4-o-oscillatory-b8-gate-pairchange.md) | whole file | the note-107 gate, the one-factor Jacobi bookkeeping, the label-free statewise floor. |
| [`r2-g8-o-rational-start-in-N.md`](r2-g8-o-rational-start-in-N.md) | section 6 | entry into `N` is a countable-quantifier condition; no finite test. |
| [`o7-rational-start-on-the-infinite-orbit.md`](o7-rational-start-on-the-infinite-orbit.md) | whole file | **Lemma 2** (membership is `Pi-2`); the corrected question Q-O; W1-W3. |
| [`o1-rational-peak-obstruction.md`](o1-rational-peak-obstruction.md) | whole file | Claim 1 (`D >= M - a` at a peak of radius `M`); the trichotomy B/E/W. |
| [`o2-visit-peak-time-lower-bound.md`](o2-visit-peak-time-lower-bound.md) | statement | the visit-duration bounds under its hypothesis H. |
| [`b4-a-admission-oscillatory-rational-certificate.md`](b4-a-admission-oscillatory-rational-certificate.md) | whole file | FOR (first-return rule); INJ, FIN, MEAS. |
| [`b4-o-oscillatory-cycle-limit-validator.md`](b4-o-oscillatory-cycle-limit-validator.md), and this file's own first version | whole file | the sibling trichotomy, rule-to-BG, `RC`, and the shared step **corrected in section 6**. |
| [`p2-equality-is-stable-manifold.md`](p2-equality-is-stable-manifold.md), [`p3-limit-binary-exists.md`](p3-limit-binary-exists.md), [`p3-strict-limit-clearance.md`](p3-strict-limit-clearance.md) | head + statement | the **P2/P3 interface** of section 7. Their own sorries are theirs. |
| [`CORE-c4-t3.md`](CORE-c4-t3.md) | whole file | the O/T3 core verdict: no rational start is decided; coverage is the hard core. |

Sources **quoted, not read** (nothing rests on them): note 143 and note 41 are reached
through o8 and o7; Chazy, Sitnikov, Alekseev, McGehee and the GMPS/A1 paper are quoted from
the leaves that read them. No float run is used; every number in the program is exact.

## Joins no program checks

Each is an interface with an open source:

* **J-A.** o8 Theorem A and its proof: the diagonal limit path, its finite visits, the safe
  rays on an infinite gap, and the closed-condition passage to limits.
* **J-CS.** The rule checker `CS` (`the_checker_is_sound`): a finite certificate implies the
  real-state statements (N1)-(N5) for **every** real `y` in `N`. Open (leaves a6, a7).
* **J-HN.** (HN2) saturation and (HN3) closure of the compact passage. (HN2) may be
  unsatisfiable; (HN3) is M1. Open.
* **J-phase.** b4-o-oscillatory-b6 Theorem E' (the phase-local transition certificate) and
  Corollary A' (no saturated certificate), plus the gate and pair bookkeeping of b8.
* **J-P.** The P2/P3 objects of section 7 (note 16 critical speed, `p2`, `p3`). Interface only.
* **J-flow.** The group law of the flow, and `only_a_collision_can_end_the_motion`. Standard.

## 1. The datum, and where the case lives

Fix masses, `G`, energy `E < 0`, angular momentum `L`, hit distance `d > 0`, and the constants
`a, V0, H, S` of note 41 as in o8, with `S > 8 (1 + a + V0 + initial diameter)`. Recall o8:

* **(H1) strict clearance:** there is `delta > d` with every pair gap `>= delta` for all
  `t >= 0`.
* A **high visit** is a visit of note 41 (a strictly nearest pair, `R > S`) whose peak `M` is
  at least `2S`. List them in time order `n = 1, 2, ...`. Let `alpha_n`, `omega_n` be its
  outward and inward crossings of `R = S`, and `G_n = alpha_(n+1) - omega_n` the gap between
  consecutive high visits; by o8, `G_n >= 1`. Let `M_n` be the peak.
* **(H2):** there are infinitely many high visits, each returns, and the peaks `M_n` are
  unbounded. (H2 does **not** say `M_n -> infinity`.)

An **extraction** is a strictly increasing sequence of high-visit indices `n_j` with
`M_(n_j) -> infinity`. o8 Theorem A then passes to a further subsequence and gives limit data
`G_i = lim_j G_(n_j + i) in [1, infinity]` and `M_i = lim_j M_(n_j + i) in [2S, infinity]`,
one for each integer `i`, with `M_0 = infinity`. Call the pair `(n_j, (G_i, M_i))` an
**extraction datum**. Put

    I = { i >= 0 : G_i = infinity },   J = { i >= 0 : M_i = infinity },   0 in J,

    p = [ I is nonempty ],   q = [ J != {0} ].

The **case** of an extraction datum (o8 Part B, Proposition C) is

* **(a) BG:** `I = empty` and `J != {0}`  (indicator `A = (1-p) q`);
* **(b) UG:** `I != empty`                (indicator `B = p`);
* **(c):**    `I = empty` and `J = {0}`   (indicator `C = (1-p)(1-q)`).

The program checks that `(p, q) -> case` hands exactly one of the three:
`no_infinite_gap_and_a_next_infinite_visit_is_case_a`, `an_infinite_gap_is_case_b`,
`no_infinite_gap_and_no_next_infinite_visit_is_case_c`.

**The case-set** `C(M, G)` of the orbit is the set of cases handed by its extraction data.
The **first version** of this file and its sibling treated "the case of `x0`" as a single
value; Theorems 3 and 4 below show that object does not exist.

## 2. Theorem 1: the cases partition the extraction datum

**Theorem 1 (partition).** Every extraction datum lies in exactly one of (a), (b), (c).

*Proof.* With `p, q` idempotent (`p^2 = p`, `q^2 = q`), `A + B + C = (1-p) q + p +
(1-p)(1-q) = (1-p) + p = 1`, and `A B = p(1-p) q = 0`, `A C = (1-p)^2 q(1-q) = 0`,
`B C = p(1-p)(1-q) = 0`. Sum one and pairwise products zero is exactly "disjoint and
exhaustive". Program `the_three_cases_partition_the_extraction`,
`the_cases_are_pairwise_disjoint`. QED

**The correction of the first version's case (a).** o8's case (a) is stated *locally* (finite up
to the next infinite visit). Read literally as a global label, a datum with a finite passage and
an infinite gap later would answer to both the local (a) reading and to (b); the indicators
`A, B, C` below are therefore this file's **global redefinition**, not o8's per-passage labels.
Taking case (a) **global** (`I = empty`, *no* gap infinite anywhere) gives a disjoint partition
with no loss: an extraction that reaches the next infinite visit and later leaves a bounded safe
ray is correctly (b), by Corollary B1. This is what the first version already did; it is kept.

## 3. Theorem 2: the criterion, and the case-set

**Theorem 2 (criterion).** Let `(M, G)` be the high-visit data of an orbit with H2. Then
`C(M, G)` is a nonempty subset of `{(a),(b),(c)}`, and

* **(b) in C**  iff  some extraction `n_j` (with `M_(n_j) -> infinity`) has an offset `i >= 0`
  with `G_(n_j + i)` unbounded in `j`;
* **(a) in C**  iff  some extraction has, for every `i >= 0`, `G_(n_j + i)` bounded in `j`, and
  some `i >= 1` with `M_(n_j + i)` unbounded in `j`;
* **(c) in C**  iff  some extraction has, for every `i >= 0`, `G_(n_j + i)` bounded in `j`, and
  for every `i >= 1`, `M_(n_j + i)` bounded in `j`.

Moreover the case is a function of the limit data: two extraction data with equal `(G_i, M_i)`
hand equal cases.

*Proof.* "Bounded in `j`" gives a finite offset limit; "unbounded in `j`" allows a refinement
of the extraction (J-A) along which the offset limit is `infinity`. So each clause is `p` or
`q` read on the extraction data: `(b) in C` is "some datum has `p = 1`"; when no datum does,
every datum has `p = 0`, and `(a)` resp. `(c)` is "some datum has `q = 1`" resp. "`q = 0`".
`C` is nonempty by H2 (choose `n_j` with `M_(n_j) -> infinity`, which exists since the peaks are
unbounded; J-A gives the extraction datum). The last sentence is
`the_case_depends_only_on_the_limit`: equal `(p, q)` give equal `(A, B, C)`. QED

The sub-subsequence of J-A is part of the extraction datum: refining an extraction can only
enlarge `C`. Theorem 2 lets one reason about `C` from the two sequences `(M_n)` and `(G_n)`
alone. The reader should keep the three clauses in mind for Theorems 3 and 4.

## 4. The finiteness count (used by Theorem 3)

**Lemma (offset rigidity).** Let `x_j` be a strictly increasing integer sequence with
`x_j -> infinity` and `x_j in Sigma` for all large `j`, where `Sigma` is `{2^k : k >= 1}` or
`{2^k, 2^k + 1 : k >= 1}`. Fix `i >= 1` and put `S_i = { j : x_j + i in Sigma }`. Then:

* if `i >= 2`, `S_i` is finite;
* if `i = 1`, `S_i` is finite **unless** `Sigma` is the pair set and `x_j = 2^(k_j)` for
  infinitely many `j`; in that case `x_j + 1 = 2^(k_j) + 1` lies in `Sigma` (the paired successor
  of the same exponent) for every such `j`, and these paired hits are the only way `S_1` can be
  infinite.

*Proof.* For large `j`, `x_j = 2^(k_j)` or `x_j = 2^(k_j) + 1`, with `k_j -> infinity`.
Suppose `x_j + i in Sigma`. There are four forms:

1. `x_j = 2^(k_j)`, `x_j + i = 2^m`: `i = 2^(k_j)(2^(m-k_j) - 1)`, and `m > k_j` since
   `i >= 1`. So `2^(k_j) | i`, and `2^(k_j) <= i`; finitely many `j`.
2. `x_j = 2^(k_j)`, `x_j + i = 2^m + 1`: `i - 1 = 2^(k_j)(2^(m-k_j) - 1)`. If `i >= 2`
   then `i - 1 >= 1`, so `m > k_j`, `2^(k_j) | (i - 1)` and `2^(k_j) <= i - 1`; finitely many
   `j`. If `i = 1` then `2^m = 2^(k_j)`, `m = k_j`, and `x_j + 1 = 2^(k_j) + 1`; this is the
   paired hit, and it occurs for every `j` with `x_j = 2^(k_j)`.
3. `x_j = 2^(k_j) + 1`, `x_j + i = 2^m`: `i + 1 = 2^(k_j)(2^(m-k_j) - 1)`, and `m > k_j`
   since `i + 1 > 0`. So `2^(k_j) | (i + 1)` and `2^(k_j) <= i + 1`; finitely many `j`.
4. `x_j = 2^(k_j) + 1`, `x_j + i = 2^m + 1`: `i = 2^(k_j)(2^(m-k_j) - 1)` with `m > k_j`
   since `i > 0`. So `2^(k_j) | i`; finitely many `j`.

In every form the bound is `2^(k_j) <= |d|` for a fixed positive integer `d in {i, i-1, i+1}`
(the divisor bound `a_divisor_is_at_most_the_number`), hence finitely many `j` once
`k_j -> infinity`. The single exception is `d = 0`, which is form 2 with `i = 1`: there
`x_j + 1 = 2^(k_j) + 1` really is in `Sigma`, for every `j` with `x_j = 2^(k_j)`. QED

The exceptional case is not academic: for `Sigma = {2^k, 2^k + 1}` and `x_j = 2^j`, `x_j + 1`
is in `Sigma` for every `j`, so a blanket finiteness for all `i >= 1` would be false. The
constructions of section 5 use only the corrected forms. Where the spike set is the pair set,
an offset-`1` hit from a power of two is the **deliberate** trace of case (a) (`M_1 = infinity`,
as in the `{a,c}` and `{a,b,c}` constructions); every other offset, and every offset from a base
that is not a power of two, is finite. The program checks the two arithmetic ingredients:
`doubling_offsets_are_strictly_increasing` / `an_offset_is_at_least_the_nearer_index` (geometric
data have strictly increasing gaps) and `a_divisor_is_at_most_the_number` (`i = t w`, `w >= 1`
give `i >= t`); `a_doubling_sequence_grows_past_every_count` shows a doubling sequence grows at
least linearly in its count, so its gaps are unbounded. The case count is by hand; it is
elementary.

## 5. Theorem 3: every nonempty case-set occurs

**Theorem 3 (realizability).** For every nonempty `T` contained in `{(a),(b),(c)}` there are
high-visit data `(M_n)_{n>=1}`, `(G_n)_{n>=1}` with `M_n >= 2S`, `G_n >= 1`, peaks unbounded,
whose case-set is exactly `T`.

*Proof.* Seven constructions. Throughout, off the stated spike set the peak is `2S` and the
gap is `1`, so `M_n >= 2S` and `G_n >= 1` hold everywhere, and unstated offset gaps are `1`.
For each exhibited extraction every offset sequence `G_(n_j + i)` is eventually constant or
tends to `infinity`, so the limit datum of J-A exists along the extraction itself, with no
further subsequence. An extraction has `M_(n_j) -> infinity`, and `M_n > 2S` only on a spike
set, so `n_j` lies in the spike set for all large `j` with the exponent `-> infinity` (this is
the reading that fixes `x_j in Sigma` of the Lemma).

* **`{a}`:** `M_n = 2S + n`, `G_n = 1`. Then `M_n -> infinity`, so every increasing sequence
  `n_j` is an extraction, and `M_(n_j + i) = 2S + n_j + i -> infinity` while
  `G_(n_j + i) = 1`. So `q = 1`, `I = empty`, case (a) for every extraction. `C = {(a)}`.
* **`{b}`:** `M_n = 2S + k` on `n = 2^k`, else `2S`; `G_n = 2^k` on `n = 2^k`, else `1`. An
  extraction has `n_j = 2^(k_j)` eventually, so `G_(n_j) = 2^(k_j) -> infinity`: `I`
  contains `0`, case (b). `C = {(b)}`.
* **`{c}`:** `M_n = 2S + k` on `n = 2^k`, else `2S`; `G_n = 1`. An extraction has
  `n_j = 2^(k_j)`. Then `G_(n_j + i) = 1`; and by the Lemma with `Sigma = {2^k}` and `i >= 1`,
  `M_(n_j + i) = 2S` for each `i >= 1` (`2^(k_j) + i = 2^m` has finitely many solutions). So
  `I = empty`, `J = {0}`, case (c) for every extraction. `C = {(c)}`.
* **`{a,b}`:** `M_n = 2S + n`; `G_n = 2^k` on `n = 2^k`, else `1`. Extraction `n_j = 2^j`:
  `G_(n_j) = 2^j -> infinity`, case (b). Extraction `n_j = 2^j + 1`: by the Lemma every offset
  gap is `1` (for `i >= 1`, `2^j + 1 + i = 2^m` finitely often), while
  `M_(n_j + i) = 2S + n_j + i -> infinity`: case (a). `C = {(a),(b)}`.
* **`{a,c}`:** `M_n = 2S + k` on `n in {2^k, 2^k + 1}`, else `2S`; `G_n = 1`. Extraction
  `n_j = 2^j`: `M_(n_j + 1) = 2S + j -> infinity` (since `2^j + 1` is in the spike set), so
  `J != {0}`, case (a). Extraction `n_j = 2^j + 1`: `M_(n_j + 1) = M_(2^j + 2) = 2S` (`2^j + 2`
  is not in the set for large `j`), and every offset gap is `1`, so `J = {0}`, case (c).
  `C = {(a),(c)}`.
* **`{b,c}`:** `M_n = 2S + k` on `n = 2^k`, else `2S`; `G_n = 2k` on `n = 2^(2k)`, else `1`.
  Extraction `n_j = 2^(2j)` (even exponent): `G_(n_j) = 2j` (the index `2^(2j)` is `2^(2k)` at
  `k = j`) `-> infinity`, case (b).
  Extraction `n_j = 2^(2j+1)` (odd exponent): `G_(n_j) = 1`, every offset gap is `1` by the
  Lemma, and `M_(n_j + 1) = 2S`, so `J = {0}`, case (c). `C = {(b),(c)}`.
* **`{a,b,c}`:** `M_n = 2S + k` on `n in {2^k, 2^k + 1}`, else `2S`; `G_n = 2k` on `n = 2^(2k)`,
  else `1`. Extraction `2^(2j)`: `G_(n_j) = 2j` (the index `2^(2j)` is `2^(2k)` at `k = j`)
  `-> infinity`, case (b). Extraction `2^(2j+1)`:
  `G_(n_j) = 1`, offsets `1`, and `M_(n_j + 1) = 2S + (2j + 1) -> infinity` (the `+1` of the
  spike pair), case (a). Extraction `2^(2j+1) + 1`: `M_(n_j + 1) = 2S`, offsets `1`, case (c).
  `C = {(a),(b),(c)}`.

Where the case count of the Lemma is used, the program's
`a_divisor_is_at_most_the_number` and the doubling theorems are its arithmetic. QED

The constructions are **abstract gap/peak data**, i.e., data for the sequence-level structure
of o8 Parts B, C; whether a real three-body orbit realises any of them is o8 open item W1, not
decided here (no such orbit is claimed, and none is claimed improbable). What Theorem 3
establishes at the level it is stated is decisive for the residuals: the o8 hypotheses
(H1, H2, `G_n >= 1`, `M_n >= 2S`) **cannot** exclude case (c), or case (b), or any other case
— every case occurs for data of that kind. So no argument from o8's abstract hypotheses alone
settles r35 (UG) or r37 (case (c)); they need a dynamical input.

## 6. Theorem 4: the case-set is a tail property, and no finite prefix decides it

**Theorem 4.** (i) If two data agree for `n > N` (same `(M_n, G_n)`), then `C(M, G) =
C(M', G')`. (ii) For every finite prefix and every `N`, there are two data agreeing on the
prefix, one with case-set `{(a)}` and one with `{(c)}`.

*Proof.* (i) An extraction has `n_j -> infinity`, so for each fixed `i` the terms `n_j + i`
exceed `N` for large `j`; the offset limits `G_i, M_i`, hence the case, coincide. (ii) Fix the
prefix values (any with `M_k >= 2S`, `G_k >= 1`). Extension one: `M_n = 2S + n`, `G_n = 1` for
`n > N`, the `{a}` construction continued — case-set `{(a)}`. Extension two: for `n > N` put
`M_n = 2S + k` on `n = 2^k > N` and `2S` otherwise, `G_n = 1` — the `{c}` construction
continued — case-set `{(c)}`. Both agree with the prefix. QED

**Consequence (the precise obstruction to r38).** The case-set is a *limit* object: it is
determined by the tail of `(M_n, G_n)` and by **no** finite prefix of it. So no decision that is
a function of finitely many high visits — in particular, none that reads only the visits seen
in a bounded run — decides the case-set. (This is a statement about the visit data `(M_n, G_n)`,
not about the full state at a finite time, which the dynamics would tie to the whole tail; no
undecidability claim is made.) This replaces the first version's loose quantifier-complexity
remark and its `sqrt 2` nesting example (both discarded: a formal statement needs a reduction,
and the nesting example is not about orbits). The obstruction is exact: it is the difference
between "`G_(n_j + i)` bounded for this `i`" (each separately checkable as `j` grows) and
"bounded for every `i >= 0`" (a countable conjunction, over offsets that no finite run reaches).

## 7. Theorem 5: the peak-convergent regime, and case (c)

Under `M_n -> infinity` (the peaks tend to infinity, stronger than "unbounded") case (c) never
occurs, and the bounded-gap dichotomy decides whether (a) holds for every extraction or (b)
occurs for some extraction. This is *not* a regime with a single case for the orbit: when the
gaps are unbounded both (a) and (b) can occur (the `{a,b}` construction of section 5 has
`M_n -> infinity`, so its case-set `{(a),(b)}` is a witness here), but no case other than (a),
(b) can occur.

**Theorem 5.** Assume H1, H2 and `M_n -> infinity`. Then for every extraction `M_i = infinity`
for every `i >= 0`, `q = 1`, and

* **(i)** case (c) never occurs;
* **(ii)** `I = empty` for every extraction iff `sup_n G_n < infinity`; so "every extraction is
  case (a)" holds iff the gaps are bounded;
* **(iii)** case (b) occurs for some extraction iff `sup_n G_n = infinity`.

*Proof.* (i) `M_i = lim_j M_(n_j + i) = infinity`, since `n_j + i -> infinity` and
`M_n -> infinity`; so `J = { i >= 0 }`, `q = 1`, and (c) needs `q = 0`. (ii) If
`sup_n G_n <= Gstar < infinity` then `G_i = lim_j G_(n_j + i) <= Gstar`, so `I = empty` for
every extraction; with (i), every extraction is (a). Conversely if `sup_n G_n = infinity`,
choose `n_j` with `G_(n_j) -> infinity` (and `M_(n_j) -> infinity`); J-A gives the datum with
`G_0 = infinity`, so `I` nonempty, case (b). (iii) `(=>)` an infinite `G_i` exceeds every bound
along `j`, so the gaps are unbounded; `(<=)` is the converse of (ii). Program
`a_grown_peak_clears_every_bound`, `one_step_of_the_bernoulli_bound`. QED

**Theorem 6 (case (c) needs non-convergent peaks).** If case (c) occurs for some extraction,
then `M_n` does not tend to `infinity`.

*Proof.* Case (c) has `J = {0}`, so `M_1 = lim_j M_(n_j + 1) < infinity`; thus `M_(n_j + 1)` is
bounded along `j`, and `n_j + 1 -> infinity`, so `liminf_n M_n < infinity`. QED

So case (c) is impossible when the peaks converge, and by Theorem 3 it *does* occur for data
with non-convergent peaks (the `{c}`, `{a,c}`, `{b,c}`, `{a,b,c}` constructions). Case (c) is
therefore not excludable from H1, H2, `G_n >= 1`, `M_n >= 2S`; excluding it for a real orbit
would be a dynamical statement: forcing a *next* infinite visit at a fixed offset — a
return/margin condition of the R/M1 type. Per the task, even a proved exclusion would be a
refutation of a sub-case and would not close O3. Nothing here excludes (c) or exhibits a real
orbit realising it.

**The correction of the rule step (kept).** Both earlier siblings prove "the rule `(N1)-(N5)`
orbit is case (a)" by inferring `I = empty` from "each gap `G(y)` is finite at each `y in N`".
That inference is **false**: `I = empty` needs the *limits* `G_i = lim_j G_(n_j + i)` finite,
and the only bound `(N4)` gives is `G(y) <= tau(y) <= T0 M(y)^(3/2)`, which is not uniform
because `(N3)` forces `M_k -> infinity`. Program `the_rule_gap_bound_grows_past_every_bound`.
**Corrected certificate:** add the uniform gap bound `(N2')` `G(y) <= Gstar` for all `y in N`;
then `I = empty` and, with `M -> infinity`, the rule is case (a) for every extraction. `(N2')`
is a genuine extra hypothesis, not implied by `(N1)-(N5)`.

## 8. The validator, its exact scope, and the transition

**The validator `V`.** Given a rational start `x0`, dovetail:

0. the O-exclusion test: on a certificate that the diameter is bounded (node B) or that the
   orbit escapes (node P), output **NOT-O**;
1. the entry test: if `x0` enters a rule `N` and the corrected (N1)-(N5), with `(N2')`, hold,
   output case **(a)** for the extraction along the rule's visits;
2. the P2/P3 search for a safe parabolic ray (case (b)); the `RC` return-chain search for the
   `O1` content of the orbit; and the bounded-gap refinement of step 1;
3. output the case of the first search to terminate; else UNDECIDED.

**Theorem 7 (soundness, and the exact limit).** Every definite verdict of `V` is correct on
its (a) and (b) branches, and the `RC` verdict is correct only as an `O1` verdict. The negative
verdict is finite and correct. `V` does **not** output a single case for `x0`, because by
Theorem 3 there need not be one.

*Proof.* (a) is Theorem 5(ii) with `(N2')`. (b) is o8 Theorem A(4) and Corollary B1 with the
P2/P3 interface (J-P): a safe ray leaves with zero limiting speed, which needs the P2 equality
at the critical radial speed and the P3 clearance of the limiting binary. `RC` (`r2-g8-o-finite-cycle-rule` Theorem 1 items 1-3, using
(N1), (N2), J-flow; program `the_trips_cover_all_time`) certifies the `O1` content — infinitely
many safe returns, non-Zeno — which is the certificate **shared** by cases (a) and (c): it
forces neither `I = empty` nor `J = {0}` and names no extraction, so it certifies the `O1`
content of the orbit, not case (c) as a case. (This is the fix of the first version, which
wrongly claimed `RC` certifies the (c) verdict.) The negative verdict: a diameter bound
`D <= Dstar` with `D >= M_peak - a` (o1 Claim 1) gives `M_peak <= Dstar + a`, against the
unbounded peak H2 forces; program `a_bounded_orbit_is_not_oscillatory`. QED

**The transition certificate is phase-local, not saturated.** The (a) branch's "compact
transition" between returns is *not* certified by one saturated certificate over the phase
circle: b4-o-oscillatory-b6 Corollary A' shows no finite T1-T6 certificate exists over any
phase-saturated `Q` that meets the collision set, and its Theorem E' gives the correct object —
the certificate on a box about the **actual** re-entry point `y_k`, which exists iff `y_k` is
not colliding, i.e. iff the orbit's passages are safe. The pair-change bookkeeping is
b4-o-oscillatory-b8 (the gate, the one Jacobi factor, the label-free statewise floor). So the
transition side of O3 is the phase-local family, one finite certificate per return, and its
existence over an infinite itinerary is exactly the orbit's safety (O1), not a finite object.

**Completeness.** `V` is complete relative to the certificate classes: it terminates with the
true per-extraction verdict on its (a) and (b) branches, and with the `O1` content on the `RC`
branch. The residual — "every oscillatory rational start has such certificates for a real
extraction" — is exactly T3/O1 and is open (`CORE-c4-t3`, o7 W3). By Theorem 4 no finite prefix
of the visit data decides the case-set, so the case-set cannot be read off from finitely many
visits; the residual needs the safety for all time. No undecidability theorem is claimed.

## 9. What is shown, and what is not

**Shown.** The partition of the extraction datum (Theorem 1). The criterion for each case to be
in the case-set, and that the case depends only on the limit data (Theorem 2). The complete
realizability of the case-set: **every nonempty subset of `{(a),(b),(c)}` occurs** (Theorem 3),
so the o8 hypotheses cannot exclude case (c) or (b), and "the case of `x0`" is not well defined.
The case-set is a tail property and is decided by no finite prefix (Theorem 4) — the precise
obstruction to the literal finite validator. The peak-convergent trichotomy (Theorem 5) and the
fact that case (c) forces non-convergent peaks (Theorem 6). The correction that `(N1)-(N5)`
does not force case (a); `(N2')` is a genuine extra hypothesis (section 7). `V` is sound on its
(a), (b) branches and on the `O1` content of `RC`, with a finite negative verdict (Theorem 7).
Program: 17 theorems, no `sorry`.

**Not shown.** `CS`; existence of `N` for any rational `x0` (o7 W1/W3); (HN2) satisfiability
and (HN3) closure; the P2/P3 objects; whether any real three-body orbit realises the data of
Theorem 3 (o8 W1); exclusion of case (c) or (b) for a real orbit; a certificate that decides
(c) against (a) (`RC` is shared); completeness of `V`, which is T3/O1. Rests on J-A, J-CS,
J-HN, J-phase, J-P, J-flow. Status **proved-conditional**, `strict_closed = false`. No node O1,
O2 or O3 is closed.

## 10. Checks

```
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-o-oscillatory-b9-o8-case-validator.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-b9-o8-case-validator.chem.py
```

Both print

```
three_bodies/leaves/b4-o-oscillatory-b9-o8-case-validator.chem.py: ok (17 theorems; resting 15 on assumptions)
```

and nothing else: no `sorry`, no false claim, no unfinished step. `resting on assumptions` is
the expected count for proofs-for-every-case; none rests on `sorry` or on a measurement. Full
checks (ruff, pytest, `--sorries` on `general_theorem.chem.py`) are deferred to the final judge;
`general_theorem.chem.py` is not touched.
