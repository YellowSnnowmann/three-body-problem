# c1-c5: if B has empty interior, no open certificate certifies a start

Serves core problem c1-drift, strategy C (impossibility and the counterexample side).
Program: [the checks](c1-c5-local-herman-implies-no-open-B-certificate-on-M1.chem.py)
(`uv run chemlean FILE`, then `--sorries`: 19 theorems; 9 exact finite checks pass; 7 named sorries;
3 theorems rest on them).

**Status: reduced.** This is round 2 of the leaf.

* The implication is proved. It is an equivalence, and it needs only point-set logic and the join J-margin
  (Theorem 1, Corollary 2).
* **New in this round.** A larger local piece (Theorem 7). Assume the window picture of the GMPS horseshoe
  (J-WIN, J-LS+, J-SEC). Then `int B` misses the whole stable set `W^s(X)` and its closure, not only
  `cl(X)`. So no open certificate accepts any start whose orbit falls onto a stable leaf of `X`, or any
  limit of such starts.
* **New in this round.** An exact reduction of the neighbourhood statement as posed (Theorem 6). "B has
  empty interior on some open neighbourhood of `X`" is equivalent to "no point of `X` is a limit of
  `int B`". With Theorem 7, the open part is one precise statement. Can open sets of bounded orbits, lying
  outside `cl(W^s(X))`, accumulate on `X`? That is the sorry `no_point_of_X_is_a_limit_of_interior_of_B`.
* **New in this round.** Why no argument that also works in 2 degrees of freedom can settle it
  (section 7). In 2 degrees of freedom the analogue is false in a celestial model: elliptic islands
  accumulate on a hyperbolic set. So a proof must use the third degree of freedom, or the parabolic
  structure at infinity. This is a hand remark and nothing rests on its source.

Nothing here is `proved`. The neighbourhood statement as posed is neither proved nor refuted.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| J-margin. On the M1 region, "common margin and no last outward leg" is the same as "bounded diameter" (membership of B) | `LEAF_B.md` section B (read). K6 Corollary E (read in part by c2-m1-a4). K3 (header only). Sorry `margin_and_stay_is_membership_of_B`. |
| J-Liouville. Liouville measure, Baire and recurrence give "int B lies in the non-wandering set" | Textbook, recalled, **not read**. Hand proof in `c2-m1-c4` (Lemma 2a, Theorem 2c) and `c2-m1-c1` (read). Sorry `interior_of_B_is_nonwandering`. Used in sections 3 and 4 only. |
| J-GMPS. Every open set of the section that meets the GMPS set X holds a start outside B | `c2-m1-a4` Lemma A4 (read in full). It rests on GMPS arXiv:2207.14351, Thms 1.4 and 6.1. a4 read the statements and **not the proofs**. Sorry `every_open_set_meeting_X_holds_a_start_outside_B`. Theorem 5 only. |
| J-SEC. Near X the return map `P` (or its power `P^M`) of the reduced section is defined, injective and open | The join that K5 and c1-c3 use (c1-c3 header read). Sorry `the_return_map_is_open`. Theorem 7. |
| J-WIN. Windows `Q_k` (k in N). The forward set `X+`. The forward itinerary `iota: X+ -> N^N` is continuous, open on `X+`, and onto | This is the Conley-Moser picture of a horseshoe with vertical strips of full height. GMPS build `X` with an isolating block, strips and cone fields in sections 2.5, 9 and 12. Those sections were **not read** (c2-m1-a4 saw only the outline). So this is a join on an unread construction. Sorry `forward_itinerary_map_is_open_onto_the_full_shift`. Theorem 7. |
| J-LS+. Every point of `Q_k` reaches outer distance `R >= B_k` before its next return, with `B_k -> infinity` | The LS join of `c2-m1-a2` (read). There it is stated for orbits of X. Here it is used for every point of a window. That reading is mine and is not checked against GMPS Prop 6.4. Sorry `a_large_symbol_means_a_far_excursion`. Theorem 7. |
| Herman, *Some open problems in dynamical systems*, Doc. Math. Extra Vol. ICM 1998 II, 797-808, section 7 | **Read** (sections 6 to 7.3, from the EMS Press file). Used for the exact wording of the question (section 4). |
| GMPS, arXiv:2207.14351 | Abstract and Theorem 1.3 seen in a search excerpt here. Statements read in c2-m1-a2 and a4. Proofs **not read**. |
| Baldoma, Giralt, Guardia, arXiv:2312.13819, Theorem E (Newhouse phenomenon in the restricted planar circular problem) | **Statement seen in a search excerpt only**. The paper was not read. **Nothing rests on it.** It is used in section 7 as evidence only. |
| Guardia, Kaloshin, arXiv:1805.00800 (density of collision orbits, restricted problem) | Search excerpt only. Not used. |
| Capinski-Gidea (computer-assisted topological instability) | Abstract only. **Nothing rests on it.** |
| Moser twist theorem; KAM curves bound invariant discs in a 2D section | Recalled, **not read**. Used in section 7 only, which is evidence and not a proof. |

No float is used. Joins that no program checks: J-margin, J-Liouville, J-GMPS, J-SEC, J-WIN, J-LS+,
the reading of "certificate" in section 1, and the passage from the reduced section to `L` (section 5).

## 1. Setting and words

Fix the masses, `G`, and an energy `E < 0`. `L` is the space a start lives in: the level `{H = E}`, or a
section of it, or an invariant symplectic piece such as the planar problem. "Open" means open in `L`.

* **The M1 region** `M` is the set of starts in `L` with `NOHIT(d)` for some `d`, the same inner pair at
  every turn, and no positive-speed escape (the promise of F2). It is the setting of `c2-m1-c4`.
* **B** is the set of starts of `M` with bounded forward diameter, `limsup S < infinity`. B is forward
  invariant, since a time shift does not change a limsup.
* `G` is the set of starts of `M` that have **STAY with a margin**: `inf u > 0` over the turns, and no last
  outward leg. The margin may depend on the start.
* **J-margin.** `G = B`. Sorry; not re-proved here.
* **A sound certificate** is a rule that accepts a set `U` of starts, each of them in `G`. It is **open** if
  `U` is open in `L`. Any finite test by strict inequalities is open. So is interval arithmetic with a
  slack, or a continuous Lyapunov function with `{V > m}`. A test of an equality (P2, c1-a4) is not.

## 2. Theorem 1 and Corollary 2 (the implication)

**Theorem 1.** Assume J-margin. For `x` in `M`, these are equivalent:
(1) some open sound certificate accepts `x`; (2) `x` is in `int B`.

*Proof.* (1) gives (2): the accepted `U` is open, contains `x`, and lies in `G = B`. (2) gives (1): the rule
"accept `int B`" is an open sound certificate. It is the largest one, and it is not computable. []
(Program: `an_open_certificate_exists_exactly_at_interior_points`. It checks all 355 topologies on 4
points. That checks the logic, not the dynamics.)

**Corollary 2 (the asked implication).** If `R` is inside `M` and misses `int B`, then no open sound
certificate accepts any start of `R`. So every certificate that succeeds on `R` is of equality type or
per-start, as in P2 and c1-a4. [] (Program: `no_interior_of_B_on_a_region_means_no_open_certificate_there`.)

**Dense escape is the same hypothesis.** For `R` open, "`R` minus `B` is dense in `R`" is equivalent to
"`int B` misses `R`" (program `dense_escape_in_an_open_region_is_empty_interior_of_B`). So "wandering
domains, or at least dense escape" in the task is the hypothesis itself, not a stronger condition.

## 3. A margin per start gives a uniform margin on a smaller box

**Proposition 3.** (By hand, with Baire; textbook, not read.) Let `U` be open with `U` inside `B`. Put
`K_{n,m} = { x : all gaps >= 1/m, S(phi_t x) <= n for all t >= 0 }`. This set is closed in `L`, by the
argument of c2-m1-c4 Theorem 2c. The sets `K_{n,m}` cover `U`. By Baire one of them has interior in `U`.
There the diameter bound `n` and the floor `1/m` are uniform, and by J-margin so is the margin. So an open
certificate for margins per start gives an open certificate with one margin on a smaller box. It does not
give one margin on the first box.

## 4. The hypothesis against Herman's question (now read)

Herman (section 7.3, read) asks this for the n-body problem **in space**, `n >= 3`. Fix the centre of
mass. Reparametrise the flow so that it is complete. Is the non-wandering set nowhere dense in every
energy level? He adds: "this would imply that the bounded orbits are nowhere dense and no topological
stability occurs". He also asks a local question (section 7.3, last paragraph). It concerns the
**planetary** regime, one large mass and small ones: are there wandering domains near circular coplanar
orbits? Our M1 regime is hierarchical: a tight pair and a far third body. It is not planetary, so
Herman's local question is not ours.

**Proposition 4.** Assume J-Liouville. Then `int B` lies in the non-wandering set `Omega`. (Section 3
gives an open piece in one `K_{n,m}`. That set has finite measure and is forward invariant, so
recurrence applies. Sorry `interior_of_B_is_nonwandering`.)

```
Omega nowhere dense on R   =>   int B misses R   <=>   no open sound certificate on R
```

The middle statement is what c1 needs. It may be strictly weaker than the left one, because an open set
of `Omega` could be made of oscillatory starts, which are not in B. Two cautions on the left statement.
Herman's question is spatial, while `L` may be planar. The planar level has empty interior in the spatial
level, so neither form gives the other directly (hand remark).

## 5. The local piece near the GMPS set X

`X` is the GMPS invariant set. Its inner masses are unequal and its angular momentum is large. It is
conjugate to `N^Z x T`. "Interior in the reduced section" `L_Theta` (fixed energy and angular momentum,
rotation divided out, dimension 4) is the strongest reading. Suppose `U` is open in `L` and lies in `B`.
Then its trace on one level of angular momentum, reduced, is open in `L_Theta` and lies in `B`. So a
statement "`int_{L_Theta} B` misses `A`" gives "`int_L B` misses the preimage of `A`" (hand join).

**Theorem 5 (round 1).** Assume J-GMPS. Then `cl(X)` misses `int B`. So no open sound certificate
accepts a point of `cl(X)`. *Proof.* An open `U` around `x` in `cl(X)` meets `X`. By Lemma A4 it holds
a start outside `B`. So `x` is not in `int B`. []

**Theorem 6 (new: the neighbourhood statement, exactly).** In any topological space, take sets `X` and
`B`. There is an open `R` that contains `X` and misses `int B` if and only if `X` misses `cl(int B)`.
The same holds with `cl(X)` in place of `X`.

*Proof.* If `X` misses `cl(int B)`, take `R = L minus cl(int B)`. It is open, contains `X`, and misses
`int B`. Conversely, an open `R` that misses `int B` also misses `cl(int B)`. A point of `R` in
`cl(int B)` would have `R` as a neighbourhood meeting `int B`. So `X`, which is inside `R`, misses
`cl(int B)`. [] (Program: `a_neighbourhood_of_X_free_of_interior_iff_X_misses_the_closure_of_interior`.
It checks every topology on 4 points and every `X` and `B`.)

So the task's second half asks for "dense escape on a neighbourhood of X". That is exactly the
statement **"no point of X is a limit of int B"**: open sets of bounded orbits do not accumulate on
`X`. Theorem 5 gives only "no point of `X` is **in** `int B`". The program's
`a_point_can_miss_the_interior_and_still_touch_its_closure` shows the gap between the two is real in
point-set terms.

**Theorem 7 (new: int B misses the stable set of X).** Assume J-SEC, J-WIN and J-LS+. Let
`X+` be the set of points whose forward `P^M`-orbit stays in the windows, and let
`W^s(X) = union over m >= 0 of P^{-mM}(X+)`. Then `int B` (in `L_Theta`) misses `W^s(X)` and also
`cl(W^s(X))`. So no open sound certificate accepts any point of `cl(W^s(X))`. Since `X` is inside `X+`,
this contains Theorem 5, on different joins.

*Proof.* Suppose `y` is in `int B` and `P^{mM} y` is in `X+`.

1. **int B is forward invariant.** `P` is open (J-SEC) and `P(B)` is inside `B`. So `P(int B)` is an open
   set inside `B`, hence inside `int B`. (Program: `an_open_map_keeps_the_interior_of_a_forward_invariant_set`.
   It checks every topology on 4 points, all 256 maps and every `G`.) So `z = P^{mM} y` lies in
   `V = int B`, and in `X+`.
2. **A cylinder in V.** `V` meets `X+` in a set that is open in `X+` and contains `z`. By J-WIN its image
   under `iota` is open in `N^N` and contains `s = iota(z)`. So it contains a cylinder: every sequence that
   starts with `s_0 ... s_n`, for some `n`.
3. **An unbounded sequence in the cylinder.** Let `t_k = s_k` for `k <= n`, and `t_k = k` for `k > n`. Then
   `t` is in the cylinder, and for every bound `K` the index `n + K + 1` carries a symbol above `K`.
   (Program: `every_cylinder_holds_an_unbounded_sequence`.) J-WIN (onto) and step 2 give `z'` in `V`
   and `X+` with `iota(z') = t`.
4. **z' escapes.** `P^{kM} z'` lies in `Q_{t_k}`. By J-LS+ it reaches `R >= B_{t_k}` before its next return.
   Since `t_k -> infinity`, `R` is unbounded at arbitrarily late times, so `limsup S = infinity`. (The
   diameter is at least a fixed multiple of `R`, as in c2-m1-a4.) So `z'` is not in `B`. But `z'` is in
   `V`, which lies inside `B`. This is a contradiction.
5. **Closure.** `int B` is open and misses `W^s(X)`, so it misses `cl(W^s(X))`.
   (Program: `an_open_set_missing_A_misses_the_closure_of_A`.) []

**What Theorem 7 does not give.** It does not give an open region. `cl(W^s(X))` would be a neighbourhood
of `X` only if the starts that fall onto a stable leaf of `X` were dense near `X`. Nothing here shows
that. Typically `W^s(X)` is a lamination by stable leaves over a Cantor set, and I know no result that
its closure has interior in this setting. So:

**Corollary 8 (a sufficient condition, not shown).** If `W^s(X)` is dense in an open `R` containing
`X`, then `B` has empty interior on `R`, and no open certificate accepts any start of `R`.

**The open statement, made smaller.** By Theorems 6 and 7, the neighbourhood statement as posed is
equivalent to this: there is no sequence of open sets `V_j` of bounded orbits, each lying outside
`cl(W^s(X))`, that accumulates on a point of `X`. By Proposition 3 each `V_j` may be taken inside one
`K_{n_j,m_j}`, so each is non-wandering. Suppose the bounds `n_j` and `m_j` stayed bounded. Then
the limit point would lie in one closed set `K_{n,m}`, so it would have bounded forward diameter. Hence
at points of `X` with unbounded forward symbol, which are dense in `X` by A4, the pairs `(n_j, m_j)`
must be unbounded. That narrows the
picture. It does not decide it.

## 6. The previous attempt, kept and corrected

Round 1 claimed `cl(X)` only, and said the neighbourhood version "is equivalent to the local
Herman-type question". The second part is sharpened here. The neighbourhood version is equivalent to
`X ∩ cl(int B) = ∅` (Theorem 6). It is implied by "Omega nowhere dense near X" (Proposition 4). It is not
known to be equivalent to that.

## 7. Why the neighbourhood statement needs the third degree of freedom (evidence)

This section is a hand remark. Nothing proved above rests on it.

1. **In 2 degrees of freedom the analogue is false in a celestial model.** In a 2D section, an elliptic
   periodic point with a nonzero twist coefficient is surrounded by invariant curves. This is the Moser
   twist theorem, recalled and not read. Each curve bounds an invariant open disc, so the disc lies in
   `int B` whenever the region is bounded. Baldoma-Giralt-Guardia Theorem E (statement seen in a search
   excerpt only) treats the restricted planar circular problem, which has 2 degrees of freedom. For a
   residual set of energies in Newhouse intervals, the homoclinic class of a Lyapunov orbit at `L3` is
   accumulated by such elliptic orbits. If that is right, then `X ∩ cl(int B) ≠ ∅` there, with `X` that
   hyperbolic set.
2. **So no proof of the neighbourhood statement can use only hyperbolicity, symplecticity and symbolic
   dynamics.** These are all present in the 2-degree-of-freedom picture, where the conclusion fails. A
   proof must use something absent there. One candidate is the third degree of freedom: in the 4D
   section, invariant 2-tori do not separate (c1-c3), so KAM tori around an elliptic orbit need not bound
   an open invariant set. Another is the parabolic structure at infinity that is special to `X`.
3. **The same split appears inside this repo.** The isosceles subsystem (c1-b1 to c1-b5) has 2 degrees of
   freedom. There, a certified invariant circle that encloses a start (c1-b5) is an open certificate
   inside the subsystem. It is not open in `L`, so it does not contradict Corollary 2.
4. I know no source that shows Newhouse tangencies near the GMPS set, or that rules them out.

## 8. What c1 gets out of it

* **Exact relative statement.** A start has an open sound margin certificate exactly when it is an
  interior point of the bounded set (Theorem 1). So an open margin procedure that accepts even one start
  shows that `int B` is not empty. By Proposition 4 it then shows that `Omega` has interior, which answers
  the bounded-orbit part of Herman's question in the negative (on `L`).
* **What open methods cannot do.** No open method succeeds on `cl(W^s(X))`, under the Theorem 7 joins.
  This covers summing per-trip losses with slack, a renormalised margin on a box, and robust
  enclosures. The reason is that each of them accepts an open box inside `G`. This is a corollary. It does
  not refute H3 for one excursion.
* **Where a margin must come from there.** An exact fact about the start, or an invariant subsystem that
  is not open in `L`. Not shown here.

## 9. What this does not say

1. Nothing about rational starts. A start in `B` can have an exact proof that is not open.
2. It does not decide whether `int B` is empty anywhere in `M`.
3. Equal inner masses: J-GMPS and J-WIN need unequal inner masses. For an equal pair, only Corollary 2
   applies, under its hypothesis.
4. The polar band H is not treated.
5. "A complete margin procedure decides B against O or P" is in c1-c4, not here.
6. Finitely many trips, robust enclosures, unions of tori: these are covered only through Corollary 2.

## 10. Sorries, by name

1. `margin_and_stay_is_membership_of_B` (J-margin). Theorem 1.
2. `interior_of_B_is_nonwandering` (J-Liouville). Sections 3 and 4.
3. `every_open_set_meeting_X_holds_a_start_outside_B` (J-GMPS). Theorem 5.
4. `the_return_map_is_open` (J-SEC). Theorem 7.
5. `forward_itinerary_map_is_open_onto_the_full_shift` (J-WIN). Theorem 7.
6. `a_large_symbol_means_a_far_excursion` (J-LS+). Theorem 7.
7. `no_point_of_X_is_a_limit_of_interior_of_B` (OPEN). This is equivalent to the neighbourhood statement
   by Theorem 6. It is not expected to be provable now, and section 7 says why.

`--sorries` lists these 7. Three theorems wait on them: `interior_of_B_misses_the_stable_set_of_X`,
`the_lemma` and `the_neighbourhood_statement`.

## Checks

```sh
uv run chemlean three_bodies/leaves/c1-c5-local-herman-implies-no-open-B-certificate-on-M1.chem.py
uv run chemlean --sorries three_bodies/leaves/c1-c5-local-herman-implies-no-open-B-certificate-on-M1.chem.py
```
