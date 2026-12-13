# b4-m2-transfers-b1-carry-iff-diameter: M2.MARGIN_ACROSS_CHANGES <=> bounded diameter

Group `m2-transfers`, residual ids **m2-transfers-r1** (the orbit-level carry, the M2 node) and
**m2-transfers-r38** (the indexed pair-change sandwich, `B_min`/`B_max`). Kind: **reduction**.
Program: [b4-m2-transfers-b1-carry-iff-diameter.chem.py](b4-m2-transfers-b1-carry-iff-diameter.chem.py)
(29 theorems, **no `sorry`**; `--sorries` lists nothing).

**Status: proved-conditional, and it is a reduction.** The equivalence
`MAC <=> BR <=> BD` is proved, in exact arithmetic, and the pointwise far-turn sandwich it needs is
**re-derived here by algebra**, so the equivalence no longer rests on the two textbook calculus
`sorry`s (Taylor integral remainder, mean-value inequality) of
[b4-m2-transfers-uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.md). The two algebraic
model steps (the pair-force cancellation of J-acc and the Jacobi split of J-split) are also checked
in this program, given the Newton-law and energy equations. It **reduces M2
to bounded turn radii**. It does **not** prove bounded radii for any start. `strict_closed = false`:
the analysis steps (far-set topology, NFD, the sequence step) are hand joins that no
program checks, and the open decision `Q_II` is the exact, separate residual.

## 1. The claim, and how it is stated

Fix one exact orbit, `G > 0`, masses `m_1, m_2, m_3 > 0`, energy `E = -W < 0` (the negative-energy
branch; `E = 0` is section 7). Assume **NOHIT**: every gap is `>= d > 0` for all time, so the motion
is global and analytic. **No gate hypothesis** is assumed anywhere.

Put `Sigma2 = m_1 m_2 + m_1 m_3 + m_2 m_3`, `b_0 = G Sigma2/W`,
`delta = min` over ordered pairs `(a,b)` of `m_a/(m_a+m_b)` in `(0, 1/2]`, and the section

    S = max(8 b_0, 6 b_0, 2 b_0/delta),

finite from the masses, `G` and `W` alone. For a nearest pair `{i,j}` with third (far) body `k`:
`q = x_j - x_i`, `r = |q|`, `Q = x_k - (m_i x_i + m_j x_j)/(m_i+m_j)`, `R_k = |Q|`,
`Rmax = max_k R_k`, `B_k = G m_k (M - m_k)` with `M = m_1+m_2+m_3`, and the **margin**
`u = E_pair(i,j) - E`.

A **far turn** `t_n` is a time with `Rmax(t_n) > S` that is a local maximum of `Rmax`; put
`R_n = Rmax(t_n)` and let `u_n` be the margin of the nearest pair at `t_n`. Beyond `S` the nearest
pair is strict and locally constant and `Rmax = R_k` for its far body (section 4), so `u_n` and its
far body `k_n` are well defined. Let `B_min = min_k B_k`, `B_max = max_k B_k`.

Define three statements about the orbit:

* **MAC** (`= M2.MARGIN_ACROSS_CHANGES`). There is `m > 0` with `u_n >= m` at every far turn.
* **BR.** `Sigma := sup_n R_n < infinity` (bounded turn radii; `sup` over the empty set is 0).
* **BD.** `sup_{t >= 0} diam(t) < infinity` (bounded diameter).

> **Theorem.** Under NOHIT, with no gate: **(A)** `MAC <=> BR`; **(B)** under NFD, `BR <=> BD`;
> hence `MAC <=> BR <=> BD`.

(A) uses the pointwise sandwich of section 3; (B) is section 6. **No disjunction is needed**:
`MAC` is the M2 obligation, and no "carry across changes" or "rule changes out" clause appears in
it (the pair changes between turns, and the sandwich is uniform over the far body). The constants
`c B_min`, `C B_max`, `u* = c B_min/Sigma` and the section `S` are functions of the masses, `G`,
`W` and the orbit's own `Sigma` only: no gate, switch count or pair history enters (section 5).

## 2. Joins made by reading, and sources

Model inputs that are read, not propositions (the physics, not proved in any leaf):

* **Newton's law.** The three-body acceleration is `a_a = G sum_{b != a} m_b F(x_b - x_a)` with
  `F(z) = z/|z|^3`, and the orbit follows it. The **algebra** that this gives in the Jacobi chart,
  `Y'' = -G M (beta F(D_1) + alpha F(D_2))`, is **checked here** (`J1`, J-acc), no longer read from a
  sibling.
* **The energy.** `E = K - U` with `K = (1/2) sum m_a |x_a'|^2` and `U = G sum_{a<b} m_a m_b/r_ab`,
  and `E_pair` the two-body energy of the nearest pair. The **algebra** giving the Jacobi split
  `u = B_k/R - motion + tide` (with the kinetic-energy identity `J0`) is **checked here** (`J2`,
  J-split), no longer read from a sibling.

Joins that no program checks:

* **J-rad (hand).** At `R' = 0`, `R R'' = |Y'|^2 + Y.Y''` (differentiate `R^2 = Y.Y` twice). Hand
  calculus, section 3.2.
* **J-farset (hand).** The far set `F = {t : Rmax(t) > S}` is open, the nearest pair is locally
  constant on it, a bounded component ends at `Rmax = S`, and an interior maximum above both ends
  is a smooth turn of one fixed pair. Hand, section 4.
* **J-NFD (hand).** Under NFD, bounded turn radii give a bounded diameter, with the NFD constant `L`
  retained. Hand, section 6.
* **J-seq (hand).** The step from the pointwise sandwich to `sup`, `inf`, `liminf`, `limsup` over
  the turn sequence, including empty and finite sequences. Hand, section 5.
* **J-turn (hand).** A far turn is a local maximum of `Rmax` above `S`; beyond `S` it is a smooth
  apocentre of one fixed pair (`R' = 0`, `R'' <= 0`).

Sources:

| Source | Status |
| --- | --- |
| [b4-m2-transfers-uniform-turn-sandwich.md](b4-m2-transfers-uniform-turn-sandwich.md) / `.chem.py` | **read in full.** E1, E2, the three-valued `B` form, and the two calculus `sorry`s C1 (Taylor), C2 (mean value) that section 3 removes. Its A2, A3 state J-acc, J-split, whose algebra is re-checked here as J0-J2. |
| [c2-m1-a1-margin-iff-bounded-apocentres.md](c2-m1-a1-margin-iff-bounded-apocentres.md) / `.chem.py` | **read in full.** The Jacobi split (§3.1), the acceleration formula (§3.3), the pair-change remark (§1), J-seq and J-time; J-acc and J-split are re-derived here, not just read. |
| [b4-m2-transfers-section-and-kink-repair.md](b4-m2-transfers-section-and-kink-repair.md) | **read in full.** Lemma 4.3 (the delta strict far body), Lemmas 5.1-5.3 (the far-set kink exclusion), §3. |
| [b4-m2-transfers-b5-interface-completion.md](b4-m2-transfers-b5-interface-completion.md) | **read in full.** Theorem 4.1 (the equivalence with `L` retained), the far set (§2), the NFD step, the reading position on the core. |
| [b4-m2-transfers-b9-switch-carry.md](b4-m2-transfers-b9-switch-carry.md) | **read in full.** Theorem C (`MAC <=> BR <=> BD` for all pair histories), the combined interface. Names itself a superseder of this leaf; this leaf stays the `r1`/`r38` form. |
| [b4-m2-transfers-all-pair-trichotomy.md](b4-m2-transfers-all-pair-trichotomy.md) | **read (head, §"residual ids" and the trichotomy).** The T/A/V package, the Rmax form, the B/O partition, the two open questions `Q_II` and an explicit O orbit. |
| [b4-m2-transfers-b4-caseii-diameter.md](b4-m2-transfers-b4-caseii-diameter.md) | **read (head, §1, §9, §10).** `Q_II` stated exactly, the parent assembly `MAC <=> BR <=> BD`, the `(2/21)` and `104/441` margin forms. |
| [c5-s2tail-B5-what-is-left-of-the-margin-core.md](c5-s2tail-B5-what-is-left-of-the-margin-core.md) / `.chem.py` | **read (head and §4, §7 through the leaves above).** Theorem 4.1 with `L`, the §7 proviso. |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md), [CORE-c2-m1.md](CORE-c2-m1.md) | **read.** `Q_II`, `NB`, `ID`; the M1 equivalent form. |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [leaves/README.md](README.md), [leaves/ROUND2.md](ROUND2.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) §7 | **read.** Node M2; residual ids `r1`, `r38`; "M2 reduces to bounded diameter = `Q_II`". |
| chemlean `docs/specs/language.md` | **read in full.** |
| note 107 (the gate) | **quoted only, through the leaves above.** Nothing here rests on it: the equivalence is proved without it. |
| GMPS (arXiv:2207.14351), Zhao, Fejoz, Herman, Sitnikov, Chazy | **not read, not used.** Nothing here rests on them. |

No float appears in any claim; the program is exact rational arithmetic.

## 3. The pointwise far-turn sandwich, by algebra (this is the new step)

The first pass imported the sandwich from uniform-turn-sandwich, which rests on two `sorry`s. Both
are removable. Keep the notation `R = |Y|`, `b_t = |Y + t q|`, `s = Y.q`, `w = B_k/R`, and let
`motion = (f/2)|Y'|^2`.

### 3.1 The tide remainder is algebraic (no Taylor integral)

`tide = B_k ( beta e_1 + alpha e_2 )` with `e_1 = g(alpha) - g(0) - alpha g'(0)`,
`e_2 = g(-beta) - g(0) + beta g'(0)`, `g(t) = 1/b_t` ([uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.md)
§3.1: the first-order terms cancel — **checked:** `A0`, the split is pure algebra in
`g(alpha), g(-beta), g(0), g'(0)` given `alpha + beta = 1`;
[c2-m1-a1](c2-m1-a1-margin-iff-bounded-apocentres.md) §3.2).
Put `e(t) = g(t) - g(0) - t g'(0) = 1/b_t - 1/R + t s/R^3`, so `e_1 = e(alpha)`, `e_2 = e(-beta)`.

**Lemma T1 (algebraic).** With `b = b_t` and `b^2 = R^2 + 2 t s + t^2 r^2` (the identity
`|Y+tq|^2 = R^2 + 2 t Y.q + t^2 r^2`),

    e(t) = ( (b-R)^2 (b+2R) - b t^2 r^2 ) / ( 2 R^3 b ),

so `e(t)` is fixed by `(b, R, t, r)` alone: `s` is eliminated. Given `|b - R| <= |t| r`
(reverse triangle) and `b >= 7R/8`, `|e(t)| <= (8/7) t^2 r^2 / R^3`. **Checked:** `A1`, `A2`, `A3`,
`A4` (identity, upper bound, lower bound, the combined `(8/7)` bound). `[]`
*Proof of the bound.* The identity is a rational-function identity in `b, R, t, r` given
`b^2 = R^2 + 2ts + t^2r^2` (`A1`). Since `(b-R)^2 <= t^2 r^2`, the term `(b-R)^2(b+2R)` is at most
`t^2 r^2 (b+2R)`, so `e(t) <= t^2 r^2/(R^2 b)` (`A2`); the square term is non-negative so
`e(t) >= -t^2 r^2/(2R^3)` (`A3`); and `b >= 7R/8` makes `1/(R^2 b) <= (8/7)/R^3`, giving both
sides `(8/7) t^2 r^2/R^3` (`A4`). `[]`

At a far turn `|t| <= rho = max(alpha, beta) <= 1` and `b_t >= R - rho r >= R - r >= 7R/8` (as
`r <= R/8`, section 4), so

    |tide| <= B_k ( beta alpha^2 + alpha beta^2 ) (8/7) r^2/R^3 = B_k (8/7) alpha beta r^2 / R^3.

With `alpha beta <= 1/4` and `r <= R/8`: `(8/7) alpha beta r^2/R^3 <= 1/(224 R)`, so

    |tide| <= B_k / (224 R) = w / 224.                                       (**checked:** `A4b`)

This replaces the Taylor integral remainder C1 by one algebraic identity and two algebraic
inequalities, at the price of the constant `1/224` (the leaf's C1 route gives `2/343`; only
positivity is needed).

### 3.2 The motion bound needs no mean-value theorem

At an apocentre (`R' = 0`, `R'' <= 0`), J-rad gives `R R'' = |Y'|^2 + Y.Y''`, hence

    |Y'|^2 = R R'' - Y.Y'' <= -Y.Y'' <= R |Y''|.

By J-acc, `|Y''| = G M | beta F(D_1) + alpha F(D_2) | <= G M ( beta/|D_1|^2 + alpha/|D_2|^2 )`, and
`|D_1|, |D_2| >= R - rho r`, so `|Y''| <= G M / (R - rho r)^2`. Therefore

    motion = (f/2)|Y'|^2 <= (f/2) R G M/(R - rho r)^2 = (w/2) (R/(R - rho r))^2.

**No split into central and tidal parts, so no mean-value inequality C2 is used** (this is the
improvement on [c2-m1-a1](c2-m1-a1-margin-iff-bounded-apocentres.md) §3.3, which bounds
`|F(D_1) - F(Y)|` by the mean-value inequality; bounding `|Y''|` directly is cruder but needs
nothing). With `R >= 8r`, `rho <= 1`: `(R/(R-rho r))^2 <= (8/7)^2`, so

    motion <= (32/49) w.                                                      (**checked:** `A5`, `A6`)

### 3.3 The new sandwich

`u = w - motion + tide`. With section 3.1 and 3.2:

    u >= w - (32/49) w - w/224 = (3759/10976) w,     u <= w + w/224 = (225/224) w.

**Checked:** `A7`, `A8` (`A7` the floor `3759/10976 > 0`; `A8` `0 < 3759/10976 < 1 < 225/224`). So
at every far turn, with `w R = B_k`,

    c B_k <= u_n R_n <= C B_k,     c = 3759/10976,   C = 225/224.             (S)

This is the pointwise far-turn sandwich. Its two constants differ from the imported `275/686` and
`345/343`; the equivalence uses only `c > 0` and `C < infinity`, so the change is irrelevant to it
(section 5). `[]`

## 4. The far set is kink-free beyond the section (J-farset, J-turn)

**Lemma F1 (the nearest gap is at most `b_0`).** `E = K - U = -W` and `K >= 0` give `U >= W`; each
term `G m_a m_b/r_ab <= G m_a m_b/g`, so `W <= U <= G Sigma2/g`, hence `g <= G Sigma2/W = b_0`.
**Checked:** `B1`. `[]`

**Lemma F2 (the far body is the strict maximiser).** Let `{i,j}` be a nearest pair, `g = r_ij`,
`k'` the third body, `D` the largest gap. By [section-and-kink-repair](b4-m2-transfers-section-and-kink-repair.md)
Lemma 4.1 `D >= Rmax`; suppose `Rmax > S >= 2 b_0/delta`, so `delta D > 2 b_0`. As `g <= b_0 < D`,
the largest gap is `r_{k'i}` or `r_{k'j}`; say `r_{k'i} = D`. The reverse triangle gives
`r_{k'j} >= r_{k'i} - r_ij >= D - g >= D - b_0 > 2 b_0/delta - b_0 >= b_0 >= g`, so `{i,j}`
is the **strict** nearest pair. Also

    R_{k'} = |Q_{k'}| >= r_{k'i} - (m_j/M_p) g >= D - g >= D - b_0,
    R_i = |x_i - c_{jk'}| <= r_ij + (m_{k'}/(m_j+m_{k'})) r_{jk'} <= b_0 + (1 - delta) D,

and `delta D > 2 b_0` gives `D - b_0 > b_0 + (1-delta) D`, i.e. `R_{k'} > R_i` (and `R_{k'} > R_j`):
`Rmax = R_{k'}`, realised by the third body of the strict nearest pair. **Checked:** `B2`, `B3`
(the strict-nearest arithmetic and the `delta D > 2b_0 => D - b_0 > b_0 + (1-delta)D` comparison).
`[]`

This is the step the first pass left as a hand wave ("`Rmax = R_k` for the fixed far body"): it is
not a consequence of the nearest pair being strict alone, but it follows from the size `2 b_0/delta`
in the section. It is what makes `Rmax = R_{k_n}` well defined.

**Corollary F3 (no kink).** `Rmax` is continuous (a max of three continuous functions, the flow
continuous under NOHIT), so `F = {t : Rmax > S}` is open; by F2 the pair is strictly nearest on `F`,
and by continuity it is locally constant; on a component one `R_k` is smooth. A bounded component
ends at `Rmax = S`; an interior maximum of `Rmax` above both ends is a smooth turn `R' = 0`,
`R'' <= 0` of one fixed pair. Hence **no far turn sits on a change of the nearest pair**: the
far-set kink is closed beyond `S`. This is [section-and-kink-repair](b4-m2-transfers-section-and-kink-repair.md)
Lemmas 5.1-5.3 and [b5-interface-completion](b4-m2-transfers-b5-interface-completion.md) §2. `[]`

So the far turns are exactly the smooth apocentres of the far body beyond `S`, and `u_n` is the
margin of that far body's nearest pair. The far set is finite, infinite, or empty; it is indexed in
time.

## 5. The two directions of MAC <=> BR (J-seq)

Since `B_min <= B_{k_n} <= B_max`, (S) gives, uniformly over the three values of `B_n = B_{k_n}` and
over which of the other two bodies is `i` or `j`,

    c B_min <= u_n R_n <= C B_max.                                             (P)

**Checked:** `C0` (the three values of `B_k`) and `C1` (the indexed squeeze, `r38`). Nothing depends
on the pair being the same at two turns, on the gate, or on how often the pair changed.

**BR => MAC (`C3`).** If `Sigma = sup_n R_n < infinity`, then at every far turn
`u_n = (u_n R_n)/R_n >= c B_min/R_n >= c B_min/Sigma =: u* > 0`. The bound is regenerated at each
turn from the turn state, so it is uniform over every stretch and every switch. `[]`

**MAC => BR (`C2`).** If `u_n >= u* > 0` at every far turn, then `u* R_n <= u_n R_n <= C B_max`, so
`R_n <= C B_max/u* < infinity`, i.e. `BR`. `[]`

`C2` and `C3` are stated for **arbitrary** `c > 0` and `C > 0`, so the equivalence does not use the
sharp constants of section 3: **the two calculus `sorry`s are off the critical path twice over** —
they are removed in section 3, and even had they stayed, only the existence of a positive `c` and a
finite `C` would matter.

**The liminf/limsup form (`C4`, `C4b`).** If `R_n >= N` then `u_n <= C B_max/N`; along a sequence
`R_n -> infinity`, `u_n -> 0`, and `u_n > 0` always, so `inf_n u_n = 0`. Conversely
`0 <= u_n <= e` and `u_n R_n >= c B_min` give `R_n >= c B_min/e`, so a margin tending to 0 forces
`R_n -> infinity`. Hence `liminf u_n = 0 <=> limsup R_n = infinity`. `[]` (J-seq.)

**Empty and finite turn sets (`C7`, `C8`).** No far turns: (P) holds vacuously, `sup_n R_n = 0 <
infinity`, and every `m > 0` is a common margin: `MAC` and `BR` both hold. A finite nonempty set has
`sup_n R_n = max_n R_n`, finite, so `u* = c B_min/max R_n > 0`. `[]`

## 6. BR <=> BD under NFD (J-NFD)

**NFD** is `liminf_t diam(t) < infinity` (no final departure). Since `rho <= diam`, NFD gives a finite
`liminf_t rho`; the NFD constant `L` is any number with `L > liminf_t rho` (finite).

**BD => BR (`C5`).** `R_n = Rmax(t_n) <= diam(t_n) <= D` for a diameter bound `D`. `[]`

**BR => BD (J-NFD).** Write `rho(t) = Rmax(t)`. For any time, `rho(t) <= diam(t) <= rho(t) + g(t)`
with `g = gmin <= b_0` (the far radius is at most the largest gap, and the largest gap is at most
`rho + gmin`: the farthest pair has one endpoint in the nearest pair `{i,j}` and the other in
`{i,j}` or is the far body `k`, and `|x_i - x_k| <= |x_i - X_{ij}| + R_k <= gmin + rho`). So it
suffices to bound `rho`. Let `L > liminf_t rho` be the NFD constant and
`M = max(S, R(0), Sigma, L)`. Suppose some `T` has `rho(T) > M`. Then `T` is far (`rho(T) > M >= S`),
in a component `C` of `F`. Let `s_1` be the left end of `C`: either `s_1 = 0` with
`rho(0) = R(0)`, or `s_1 > 0` and `Rmax(s_1) = S` (F3), so `rho(s_1) <= max(R(0), S) <= M`. Choose
`s_2 > T`: if `C` has a right end, `Rmax(s_2) = S <= M`; if `C` is unbounded, NFD gives `s_2 > T` with
`rho(s_2) <= L <= M` (this `s_2` need not lie in `C`, but only `rho(s_2) <= M` is used). In both
cases both end values are `<= M < rho(T)`, so the maximum of `Rmax` on `[s_1, s_2]` is interior and
above both ends; by F3 it is a far turn with `R_n >= rho(T) > M >= Sigma`, contradicting
`Sigma = sup_n R_n`. Hence `rho <= M` and `diam <= M + b_0`. The order kernel is checked (`C6`,
`C6b`). `[]`

This is [b5-interface-completion](b4-m2-transfers-b5-interface-completion.md) Theorem 4.1(c-d) with
the NFD constant `L` retained.

## 7. Edge cases

* **`E = 0`.** Then `W = 0`, `b_0` is not finite, and this section `S` does not exist; the
  equivalence is then vacuous (no far turns above an infinite section). The zero-energy branch is F3,
  not the negative-energy Q branch. With the generic far-turn hypotheses `R >= 8 r` the sandwich (S)
  of section 3 holds for any energy (the proof of §3 uses only `R >= 8r`, `R'' <= 0` and the exact
  identities), so (A) holds for any orbit with such far turns; only the explicit finite section needs
  `W > 0`.
* **Empty / finite turn sets.** On the bounded branch with a vacuous or positive margin (`C7`, `C8`).
* **Grazing (`R'' = 0`).** Still an apocentre (`R' = 0`, `R'' = 0 <= 0`), so both halves of (S)
  apply.
* **Ties.** Beyond `S` the nearest pair is strict (F2), so no far turn is a tie. The band-transfer
  state identity is a statement about one state and does not carry; the carry is the sandwich at
  turns.
* **Symmetry.** Not used. Beyond `S` strict uniqueness holds for every orbit (F2), symmetric or not.
* **Final departure (kind P).** Excluded by NFD. Without NFD, `BR` can hold while `BD` fails (a
  monotone outward leg with no turn); this is why (B) needs NFD.

## 8. The precise obstruction

**`Q_II` is not a step of the equivalence; it is the whole remaining content of `BR`.** The
equivalence `MAC <=> BR <=> BD` is a statement about one orbit: (A) and (B) hold for every
orbit with the stated hypotheses, and they carry no orbit-level input. Consequently they cannot
produce a common margin for any start, and cannot decide `BR` for any start: for a generic orbit both
`MAC` and `BR` may hold or both fail, and the equivalence does not say which. Precisely:

* **(O1) Tightness.** (A) is proved from the two inequalities of (P) alone, and each direction uses
  exactly one of them (`C2` the upper, `C3` the lower). So `MAC` and `BR` are equivalent *because*
  `u_n R_n` is squeezed between positive multiples of `B_k`; the equivalence is a relabelling, not a
  bound. A proof of `BR` for a start must therefore supply an orbit-level input the equivalence does
  not contain: a per-orbit certificate (a spin floor `|ell_P| >= sigma_0 > 0` for all time, a re-entry
  gap floor, or an `ID` handoff) or an exact rational kind-O start. Thus the reduction is **tight**:
  any statement strictly stronger than "`MAC <=> BR`" is already `BR` itself.
* **(O2) The single open decision.** On the negative-energy branch with no hit and no final
  departure, `BR` for a given exact start is exactly **`Q_II`** (`is_kind_O_empty_in_case_II`): the
  bounded half of the B/O trichotomy, in Case II (`2 W d <= m_i m_j`). It is hard core **c5**
  ([CORE-c5-s2tail.md](CORE-c5-s2tail.md)); the first pass, this leaf and
  [b4-m2-transfers-b4-caseii-diameter](b4-m2-transfers-b4-caseii-diameter.md) all end here. The
  B/O partition is exhaustive and exclusive (`C9`): `bdd in {0,1}`, `isB = bdd`, `isO = 1 - bdd`,
  `isB + isO = 1`, `isB * isO = 0`. **`Q_II` is not proved, no rational kind-O start is exhibited,
  and no node closes.** It is stated as the exact residual, not weakened.
* **(O3) What blocks strict closure.** The equivalence itself is shown by hand and by program with
  **no `sorry`**, but `strict_closed = true` also needs a second-agent sound check, no read-only
  join and no open reduction. The two algebra steps formerly read from a sibling (J-acc, J-split) are
  now checked here (`J0`-`J2`), conditional only on the Newton-law and energy equations, which are
  the physical model and are not propositions of any leaf. The four hand joins J-rad, J-farset,
  J-NFD, J-seq are not machine-checkable, and `Q_II` is open but is *not* part of the equivalence.
  So the honest status is **proved-conditional**, and it is a reduction.

**What changed from the first pass.** (i) The sandwich is re-derived by algebra (§3), so the
equivalence no longer imports the two calculus `sorry`s C1 and C2; the program has no `sorry` at
all. (ii) The far-set step `Rmax = R_k` is proved (§4, F2), not hand-waved. (iii) The equivalence is
shown to hold for arbitrary constants (§5, `C2`, `C3`), so it is independent of the sandwich's sharp
values. (iv) The `STAB`-disjunction detour of the first pass is dropped: the M2 obligation is `MAC`
alone (`LEAF_B.md` M2 row, `b4-m2-transfers-b9-switch-carry` §1), and no disjunction is needed.
(v) The two algebra steps formerly read from a sibling, J-acc (the pair-force cancellation) and
J-split (the Jacobi split of the margin), are re-derived and checked here as `J0`-`J2`.

## 9. The M2 obligation, and the parent assembly

The audit states the M2 obligation as **carry one margin across every nearest-pair change or rule
the changes out** ([B-NONH-AUDIT.md](B-NONH-AUDIT.md) §7). The reduction says: the carry is not a
per-switch quantity. At a far turn `u_n` is read from the turn state (`u = E_pair - E`) and the
sandwich bounds `u_n R_n` by `c B_min` and `C B_max` with **no switch, gate or pair-history term**, so
there is nothing to lose across a change. A genuinely changing-pair orbit meets M2 exactly when it is
bounded; if it is not bounded it is kind O, and M2 routes it to node O rather than claiming a margin.
This is the exact content of residual `r1`.

**Parent assembly.** For every exact orbit with `E < 0`, NOHIT and NFD, with pair changes and no gate:

    M2.MARGIN_ACROSS_CHANGES  <=>  sup_n R_n < infinity  <=>  sup_t diam(t) < infinity,

with the common margin `u* = (3759/10976) B_min/Sigma > 0` (equivalently the `104/441` sharp form of
[b5-interface-completion](b4-m2-transfers-b5-interface-completion.md)). M2 adds **no independent
obstruction** beyond the node-R/node-O pair. The one per-orbit input the assembly does not supply is
`Q_II`, owned by the S2/tail and O fleets. **H** is not used, renamed or edited here; where a theorem
needs the H uniform bound it enters only as a finite diameter and Theorem (B) gives `u*`.

## Verdict

`MAC <=> BR <=> BD` is proved (§3-§6), with no `sorry`, for every exact orbit with `E < 0`, NOHIT and
NFD, with pair changes allowed and **no gate**, from the pointwise far-turn sandwich (re-derived by
algebra in §3), the algebraically checked model steps J-acc and J-split (`J0`-`J2`), and the hand
joins J-rad, J-farset, J-NFD, J-seq. The Newton-law and energy equations themselves are the physical
model, read, not proved.
It **reduces** M2 to bounded turn radii (the B side of the B/O trichotomy). The single remaining open
step is the per-start decision `Q_II`; it is not weakened and no rational start is decided.
`strict_closed = false`.

## Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-b1-carry-iff-diameter.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b1-carry-iff-diameter.chem.py
```

Both report (`ok`, no `sorry`):

    b4-m2-transfers-b1-carry-iff-diameter: MAC <=> BR <=> BD, and the far-turn sandwich is
    re-derived by algebra (second-difference identity + crude bounds, no Taylor integral) so the
    equivalence carries no sorry; constants c = 3759/10976, C = 225/224, gate-free section 8 b0.
    The pair-force cancellation and the Jacobi split are checked here (J0-J2, on the given
    Newton-law and energy equations). The hand joins (radial identity, far-set topology, NFD,
    sequence) and the open Q_II = BR-for-a-start are stated, not proved.
    three_bodies/leaves/b4-m2-transfers-b1-carry-iff-diameter.chem.py: ok (29 theorems; resting 27 on assumptions)

`--sorries` lists **nothing** (no `sorry`). The 27 "resting on assumptions" rest on their `given`
hypotheses, not on `sorry`. `uv run ruff check` reports "All checks passed!" and
`uv run ruff format --check` reports "1 file already formatted" on the program. No float is used in
any claim. Markdown is under 500 lines. Full-tree checks (ruff/pytest over everything, `--sorries` on
`general_theorem.chem.py`) were not run: no file there changed, and the final judge runs them. Only
the two owned files were edited; no other file was touched; nothing was committed.
