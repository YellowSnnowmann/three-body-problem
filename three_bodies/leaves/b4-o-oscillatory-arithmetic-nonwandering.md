# b4-o-oscillatory-arithmetic-nonwandering

Leaf `b4-o-oscillatory-arithmetic-nonwandering` (node O, residual `o-oscillatory-r48`:
the non-wandering corollary). Program:
`b4-o-oscillatory-arithmetic-nonwandering.chem.py`
(`uv run chemlean`: 15 theorems, resting 9 on `sorry`, 4 on the `given` blocks; the exact
counting, divergence, tail, unit-step, (Z)-arithmetic and complement checks pass).

**Status: proved-conditional.** The non-wandering Lemma is shown by hand, conditional on two
named textbook/join steps: Liouville on the level (`liouville_on_the_level`, reduced to the exact
`div V = 0` check plus the coarea step) and the Herman time change (`the_herman_time_change_...`).
The corrected corollary is stated only with the premise (Z) and the Baire measurability explicit,
both kept open. This supersedes `c4-t3-s1-l2-oscillatory-interior-is-nonwandering.md` in three
places: (a) it removes the worry in that leaf's section 5 item 3 about the time change on the
unbounded part; (b) it separates the Herman-only conclusion (no open O- or B-certificate) from the
(Z)-dependent conclusion (no open set in the whole promise set X_d); (c) it adds the arithmetic
bookkeeping and states that no rational start is decided.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| Liouville on the level (J-L) | Reduced to `div V = 0` (checked exactly) plus coarea, textbook, **not read**. Named `sorry`. |
| The level has no critical point; open sets have positive measure (F1, F2) | Hand, from `c2-m1-c1-...md` section 1 (**read**). |
| Compact region `{gap >= d, size <= R}` finite measure (J-K) | Hand, section 1 below. |
| Unit-step size bound (J-S) | Hand, section 1 below. |
| Borel-Cantelli, first half | Proved inline (step 5) and exhausted in the program. |
| Herman time change `H_e = phi_e (H - e)` (J-T) | Hand, from `c2-m1-c1` section 6 (**read**). |
| Baire category theorem (d-free form, section 4) | Textbook, **not read**. |
| Baire measurability of the promise set X_d (J-Baire) | **Open**. |
| Premise (Z), `mu(P_d) = 0` | **Open**: Chazy, Alekseev, Marchal-Saari **quoted, not read**. |
| Chazy trichotomy / class bounds (J1, J2, J3) | From `r2-g9-t3-chazy-partition.md` and `t3-necessary-semidecidability.md` (**read**). |
| t2 Theorem 7 (P has empty interior), Q_P, Q_T | **Quoted** in the task, **not read**. Used only as a named premise. |

Sources read for this leaf: `c4-t3-s1-l2-oscillatory-interior-is-nonwandering.md`,
`CORE-c4-t3.md`, `c2-m1-c1-certifying-set-with-interior-is-nonwandering.md` (sections 1, 4, 6, 7),
`r2-g9-t3-chazy-partition.md`, `r2-g9-t3-coverage-reduction.md`, `t3-necessary-semidecidability.md`,
`r2-g9-t3-oscillatory-sigma1.md`, `r2-g9-t3-rational-points-on-thin-sets.md` (README line),
`B-NONH-AUDIT.md` section 9, `LEAF_B.md` (node O), `ROUND2.md` (g8-o, g9-t3), `README.md`.
Liouville, Baire, Herman (ICM 1998), Chazy, Alekseev, Marchal-Saari, Alekseev-Moeckel were
**not read** by this author. A float run is a guess; none is used here.

## 0. Setting

Spatial or planar 3-body problem, `G = 1`, masses `m1, m2, m3 > 0`, barycentre at 0. Phase
space `P` (no collision), Hamiltonian `H`, energy `E`, level `N = H^{-1}(E)` (dimension 11),
Liouville measure `mu` on `N`. `phi_t` is the (partial) flow, `T = phi_1`.

- `gap(y)`: least mutual distance. `size(y)`: the **largest** mutual distance (diameter). Any
  other size with "`size <= R` and `gap >= d` is bounded" works the same.
- `NOHIT(d)`: `phi_t(y)` exists for all `t >= 0` and `gap(phi_t(y)) >= d` for all `t >= 0`.
- The **promise set** `X_d`: the `NOHIT(d)` states with no escape with positive limit speed
  (the reading of `r2-g9-t3-chazy-partition.md` section 1). It is forward complete.
- `R_d`: states of `X_d` with `liminf size < infinity` (bounded `B_d` or oscillatory `O_d`);
  `P_d`: states of `X_d` with `size -> infinity` (parabolic). `X_d = R_d` union `P_d`.
- `Omega`: `y` is non-wandering if for every neighbourhood `W` of `y` and every `T0` there is
  `t > T0` with `phi_t(W)` meeting `W`.

## 1. Facts

**(F1, F2).** `mu` has a smooth positive density in coordinates, so open sets have positive
measure and compact sets finite measure. `N` has no critical point (`q . grad U = -U`).

**(F3) Liouville (J-L).** `phi_t` is a diffeomorphism from its open domain `D_t` onto its image
and keeps `mu`: `mu(phi_t A) = mu(A)` for Borel `A` in `D_t`. The program checks the elementary
half: the Hamiltonian field `V = (dH/dp, -dH/dq)` has `div V = 0`, term by term
(`hamiltonian_divergence_vanishes_exactly`). The passage to the level measure is the coarea step,
textbook, not read.

**(J-K) Compactness.** `K(R, d) = {y in N : gap >= d, size <= R}` is compact. Positions are
bounded by `R` (barycentre 0), kinetic energy is `E + U(q) <= E + C/d` with
`C = m1 m2 + m1 m3 + m2 m3`, so momenta are bounded; the set is closed in `N` and avoids
collisions, hence compact. So `mu(K(R, d)) < infinity`.

**(J-S) Unit step.** On `gap >= d` every speed is at most `v(d) = sqrt(2 (E + C/d) / m_min)`, so
`|size(phi_t y) - size(phi_s y)| <= c (t - s)`, `c = 2 v(d)`. Put `c0 = c`.

## 2. Statement

**Lemma.** Fix `d > 0`, `E`. Let `U` be open in `N` with `U` inside `R_d`. Then `U` is inside
`Omega`.

(The task asks for `U` inside `O_d`; the proof never uses `limsup size = infinity`, so it holds
for the larger class `R_d`.)

**Sharper form (Lemma').** Fix `d`. Let `x` in `N` be such that every neighbourhood `W` of `x`
has `mu(W cap R_d) > 0`. Then `x` is in `Omega`.

Lemma follows from Lemma': `U` open inside `R_d`, and `x` in `U`, give `W cap R_d = W` for any
`W` inside `U`, and `mu(W) > 0` by F1.

## 3. Proof of Lemma'

Suppose `x` is not in `Omega`. Then there are an open neighbourhood `W` of `x` and an integer
`T0` with `phi_t(W) cap W` empty for all `t > T0` (`phi_t` taken on the part of `W` where it
exists). Shrink `W` (it is open) so that `mu(W cap R_d) > 0`; the hypothesis holds for every
neighbourhood. Since Lemma' is only about points `x` with the hypothesis, and `mu(W cap R_d) > 0`,
this is the only place measure positivity is used, and `x` may be replaced by any point of `W`.

**Step 1: `W' := W cap R_d` is forward complete and Borel.** `W'` is inside `X_d`, so `phi_t` is
defined on it for all `t >= 0`, hence `T^n = phi_n` is defined on `W'` for all `n >= 0`. `X_d` is
Borel: `NOHIT(d)` is a countable intersection over `n` of the closed sets
`{y in D_n : gap(phi_s y) >= d, s in [0, n]}`; the promise condition is Borel by definition of
the class (it is the set where a liminf holds), and `R_d` is Borel as `{liminf size < infinity}`,
a countable union over `R` of `{size(T^n y) < R for infinitely many n}` (Borel). So `W'` is Borel
with `mu(W') > 0`.

**Step 2: discretise.** For integer `R >= 1` let
`A_R = {y in X_d : T^n y in K(R, d) for infinitely many n >= 0}` (a Borel limsup). If `y` is in
`R_d`, then `size(phi_t y) <= R` for arbitrarily large `t`, for some integer `R`. By J-S,
`size(T^n y) <= R + c` for `n = floor(t)`, and `gap >= d`. So `T^n y` is in `K(R + c, d)` for
infinitely many `n` (different far-apart `t` give different `n`). Hence `R_d` is inside the union
over integer `R` of `A_R`, and `W'` is inside the union of `W' cap A_R`. Since `mu(W') > 0`, some
`R` has `mu(W' cap A_R) > 0`. Fix it and write `K = K(R + c, d)` (absorbing the constant `c`),
compact of finite measure by J-K.

**Step 3: the bounded multiplicity count.** For `n >= 0` let `E_n = {y in W' : T^n y in K}`.

(a) `T^n(E_n)` is inside `K`, and `mu(T^n E_n) = mu(E_n)` by F3 (`T^n` is injective and keeps
`mu`, and `W'` is in its domain).

(b) **Multiplicity.** Let `z` in `N`, and let `n < m` be integers with `z` in `T^n(W')` and
`z` in `T^m(W')`, say `z = T^n y = T^m y'` with `y, y'` in `W'`. By injectivity, `y = T^(m-n) y'`,
so `phi_(m-n)(y')` is in `W'`. If `m - n > T0` this contradicts the choice of `W`. So `m - n <= T0`,
and the integers `n` with `z` in `T^n(W')` lie in a window of length `T0`; there are at most
`T0 + 1`:

    sum_n 1[z in T^n W'] <= T0 + 1.

(c) **Sum.** Each `T^n(E_n)` is inside `K`. Integrate (b) over `K`:

    sum_n mu(E_n) = sum_n mu(T^n E_n)
        = int_K sum_n 1[z in T^n W'] dmu
        <= (T0 + 1) mu(K) < infinity.

The program `bounded_multiplicity_count` checks the same inequality exhaustively for all
permutations, sets `W` and `K` on 6 points.

**Step 4: Borel-Cantelli, shown.** Let `L` be the set of `y` in `W'` lying in infinitely many
`E_n`. For every `N0`, `L` is inside the union over `n >= N0` of `E_n`, so
`mu(L) <= sum_{n >= N0} mu(E_n)`, a tail of the convergent series, which tends to 0 as `N0` grows.
Hence `mu(L) = 0`. The geometric model of this tail is `tail_of_a_summable_series_tends_to_zero`.

**Step 5: contradiction.** By Step 2, `W' cap A_R` is inside `L`: a point `y` of `W'` with
`T^n y` in `K` infinitely often lies in infinitely many `E_n`. So `mu(W' cap A_R) = 0`, against
the choice of `R`. Hence `x` is in `Omega`. []

Where each hypothesis went: forward completeness (Step 1) puts `W'` in the domain of every `T^n`;
`gap >= d` gives the compact `K` (J-K) and the unit step (J-S); `liminf size < infinity` gives
infinitely many visits to `K`; Liouville (F3) gives `mu(T^n E_n) = mu(E_n)`; positive measure of
`W'` (F1 plus the hypothesis) is the only place measure is positive; wandering gives the
multiplicity bound. `limsup size = infinity` is not used; nothing needs `E < 0`.

## 4. The measure joins, and the Herman time change

**Liouville.** The one non-elementary measure join is F3. It splits: (i) `div V = 0`, exact,
checked (`hamiltonian_divergence_vanishes_exactly`); (ii) the induced level measure is preserved,
the coarea step, named `sorry`. Nothing else in the proof hides a measure fact. In particular
Borel-Cantelli is shown (Step 4), not cited.

**Compactness and the unit step** (J-K, J-S) are hand inequalities, both elementary and both
reusable; the program checks the unit-step consequence used in Step 2
(`unit_step_stays_in_the_next_compact_region`).

**The correct Herman time change (J-T).** Herman works with `H_e = phi_e (H - e)`, `phi_e > 0`
smooth outside collisions, chosen to make the flow complete. On the level `H = e` the field of
`H_e` is `phi_e X_H`, so the orbits are those of `X_H` run at the rate `phi_e`, and the level
measure is `mu / phi_e` (`dH_e = phi_e dH` there). To transfer the lemma:

1. The new measure `mu / phi_e` is positive on open sets and finite on compacta (`phi_e` smooth
   positive).
2. If `y` is in `R_d` (new flow), then `y` is in `R_d` for the old flow (same orbits), so its
   orbit returns to a compact `K` infinitely often in old time; and since `phi_e` is bounded above
   and below on the compact `K` and a neighbourhood of it, the returns happen in new time too.
3. The new flow is complete on the level by Herman's choice of `phi_e`.

Then the lemma, applied to the new flow with the new measure, shows `int(U)` is in the new
non-wandering set, for `U` open inside `R_d`.

**What this fixes.** `c4-t3-s1-l2` section 5 item 3 worried that on an unbounded orbit the rate
`phi_e` is not bounded, so the unit-step join J-S might fail for the new flow. It does not: the
proof needs a finite measure only on the compact return region `K` and its neighbourhood, where
`phi_e` is bounded; the unbounded part of the orbit is never integrated against. The join J-T is
therefore clean, and the only hypothesis it needs is Herman's own completeness. Named
`the_herman_time_change_preserves_the_conclusion`; hand, from `c2-m1-c1` section 6 (read).

## 5. Consequences

**Corollary 5.1 (Herman only, no (Z)).** If `U` is open and `U` is inside `R_d`, then `U` is in
`Omega`. So `int(R_d)`, `int(O_d)` and `int(B_d)` are all inside `Omega`. Under Herman's
conjecture (`Omega` nowhere dense in `N`), `R_d`, `O_d` and `B_d` have empty interior, so **no
open set of `N` is a robust O-certificate or B-certificate**. This needs the Lemma and Herman
only. It is the strongest statement available without (Z).

**Corollary 5.2 (the corrected Corollary 4.3', with (Z) and Baire).** Let `U` be open inside the
promise set `X_d`. Assume (Z) `mu(P_d) = 0`. Since `U` is inside `X_d = R_d` union `P_d`,
`mu(U cap R_d) = mu(U) - mu(U cap P_d) >= mu(U) - mu(P_d) = mu(U)`. Now take any point `x` of `U`
and any neighbourhood `W` of `x`; shrinking, take `W` open inside `U`. Then
`W` is inside `X_d = R_d` union `P_d`, so `mu(W cap R_d) = mu(W) - mu(W cap P_d) >= mu(W) -
mu(P_d) = mu(W) > 0` (F1). So every neighbourhood of `x` meets `R_d` in positive measure, and
Lemma' gives `x` in `Omega`. Hence `U` is inside `Omega`, and Herman (`Omega` nowhere dense) forces
`U` empty:

> (Z) `mu(P_d) = 0` for every `d` **and** `Omega` nowhere dense in `N` (Herman) imply `X_d` has
> empty interior for every `d`, and, by Baire, `X = union_k X_(1/k)` has empty interior.

The (Z)-arithmetic of the last step is `zero_measure_p_forces_zero_measure_of_its_subset`. Note
where the splitting `W` inside `X_d = R_d` union `P_d` is used: it is what turns `mu(W cap R_d) =
mu(W) - mu(W cap P_d)` into a statement about `P_d` alone. Without (Z) the two equalities
`mu(W cap R_d) = mu(W)` are unavailable, and only `S = supp(mu|R_d) cap U` is inside `Omega`.

Two premises are explicit and open. **(Z)** is the measure-zero claim for the parabolic final
motions; it is not proved and not refuted here (the classical Chazy/Alekseev/Marchal-Saari
statements are **quoted, not read**). **(J-Baire)** is the Baire measurability of the promise set
`X_d`: the closure argument of Step 1 holds only for plain `NOHIT(d)`, and "no positive-speed
escape" is not shown open, closed or Borel. Without both, Corollary 5.2 is not available and only
Corollary 5.1 stands.

**Corollary 5.3 (measure zero is not coverage).** Corollary 5.1 removes open O-certificates but
says nothing about a single rational start. A null set can contain every rational point
(`r2-g9-t3-rational-points-on-thin-sets`), so `mu(O_d) = 0` and even `int(O_d) = empty` do not
exclude `x0` in `O_d` for a given rational `x0`. This is why the corollary is an obstruction to
open verifiers only, and why the arithmetic route of section 6 is the one that could decide a
start.

## 6. The arithmetic alternative

The task's strategy: decide the rational oscillatory question for an exact rational start `x0` by
its effective arithmetic, not by a positive construction. Fix `x0` (rational masses, positions,
velocities). The question "is `x0` in `O`?" is decided by one of two effective routes, and neither
is completed here.

**Route (N), effective exclusion.** Certify `x0` in `B` or in `P` by a finite rational trapping
certificate, so `x0` is not in `O` and O-coverage for `x0` is **vacuous** (a legitimate verdict,
not a positive O certificate). Relative to `X`, `B` is `Sigma_2` and, under J2, `P` is `Sigma_2`
(`t3-necessary-semidecidability.md` section 3). A `Sigma_2` membership has the form "there is a
finite rational datum `w` and, for all later `t`, a closed condition". The infinite-time part
needs a forward-invariant rational set, which is exactly node M (confinement) for `B` and node P
(parabolic departure) for `P`, both open. Route (N) is therefore as hard as the confinement
problem and the P2 equality problem, but it is arithmetic in form: a rational trapping region is
finitely many rational inequalities, checked exactly.

**Route (P), thin-structure certificate.** Place `x0` on a proper invariant `Q-variety` `V` of
the level (a level set of a rational first integral beyond the classical ones, or a symmetry
stratum), and decide the itinerary on `V`. Membership `x0` in `V` is a finite exact test
(rational arithmetic). This is the "exact thin-structure membership certificate". It is blocked
by `A1` / `H0(M_c)` (open, `CORE-c4-t3.md` section 4.2) and by the existence of such an `x0`
(none is known, `CORE-c4-t3.md` section 4.3).

**Why the measure route cannot replace it.** Corollary 5.1 is a statement about open sets, and by
Corollary 5.3 a null, nowhere dense set can hold every rational point. So no measure or category
argument decides `x0`. Any decision of `x0` must use exactness (an algebraic identity) or a finite
trapping certificate, which is the whole content of routes (N) and (P).

The program states this as `the_arithmetic_alternative_is_open`; it is a named `sorry`, not a
result.

## 7. Recursion-theoretic bookkeeping (completed)

Relative to `X` (`t3-necessary-semidecidability.md` section 3, read):

| Set | class | why |
| --- | --- | --- |
| `B` | `Sigma_2` | "there is `R`, for all `t`, `size <= R`" |
| `P` | `Sigma_2` (J2) | "there is a pair and `T`, for all `t >= T`, `r <= a` and `R >= b`" |
| `O` | `Pi_2` (J1, J2, J3) | `O = X minus (B union P)`; complement of a `Sigma_2` union |

The program `O_is_the_complement_of_B_and_P` checks the set algebra
`O = X minus (B union P)` in a finite model. So the non-wandering lemma's topological statement
(Corollary 5.1: no open O-certificate under Herman) sits alongside the recursion-theoretic
statement (O is `Pi_2`, not obviously `Sigma_1`): an open-certificate obstruction is a
*topological* obstruction, and T3 asks for a *recursive* one (`Delta_1` relative to `X`). They are
different obstructions, and Corollary 5.1 supplies only the first.

## 8. Honest verdict

- The Lemma is **true** and **proved** by hand, conditional on Liouville on the level (F3, a named
  textbook step, its elementary half checked) and on the Herman time change (J-T, a clean hand
  join). The counting, the tail, the compactness and the unit step are shown; nothing else rests
  on a textbook.
- Corollary 5.1 (Herman only: no open O- or B-certificate) needs **no** (Z). This is sharper than
  `c4-t3-s1-l2`, which tied the O-conclusion to (Z).
- The corrected Corollary 4.3' (no open set in `X_d`, hence no open certificate of any kind) needs
  **(Z)** and the **Baire measurability** of `X_d`; both are open. Only the support-of-R_d
  conclusion of Corollary 5.1 is used where (Z) is unproved.
- No rational start is decided, in either direction. Route (N) and route (P) of section 6 are
  both open for every `x0`.
- **Not closed.** A second agent must check the proof and confirm (Z) and J-Baire stay open. This
  leaf does not close node O.

## 9. Sorries, by name

1. `liouville_on_the_level` (F3 / J-L). Textbook coarea; the `div V = 0` half is checked.
2. `the_compact_region_has_finite_measure` (J-K). Hand, section 1.
3. `a_unit_step_moves_size_by_a_constant` (J-S). Hand, section 1.
4. `the_herman_time_change_preserves_the_conclusion` (J-T). Hand, section 4.
5. `the_promise_set_has_the_baire_property` (J-Baire). Open.
6. `the_parabolic_set_is_null` ((Z)). Open premise.
7. `the_arithmetic_alternative_is_open`. The two routes of section 6, open.
   (`the_lemma` waits on 1 to 4; `the_corrected_corollary_4_3_prime` on 5 and 6 as well.)

## 10. Checks

```
uv run chemlean three_bodies/leaves/b4-o-oscillatory-arithmetic-nonwandering.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-arithmetic-nonwandering.chem.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-arithmetic-nonwandering.chem.py
```

`chemlean`: not finished (15 theorems; resting 9 on `sorry`, 4 on the `given` blocks). The seven
`sorry` names above are listed by `--sorries`; `the_lemma` waits on 1 to 4 and
`the_corrected_corollary_4_3_prime` on 5 and 6 as well. `ruff`: all checks passed. No change to
`general_theorem.chem.py`; no repository `sorry` is discharged.
