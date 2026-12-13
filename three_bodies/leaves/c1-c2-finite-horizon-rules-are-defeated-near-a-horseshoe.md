# c1-c2: finite-horizon rules are defeated near a horseshoe

Core problem c1-drift, strategy C (impossibility), lemma
`c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe`. Second pass.
Program: `c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe.chem.py`
(runs, "not finished": 20 theorems, 13 rest on sorry; `--sorries` lists 9).

**Status: reduced, with a corrected statement.** The statement as posed is ill-posed (section 1).
The corrected statement, Theorem F (section 3), has three parts. Each is proved from named
sorries, which are smaller and more classical than in the first pass. What is new in this pass:

* **The use principle is now shown**, not assumed. The first pass had it as the sorry J-fin.
* **The rational loophole is closed for every rule that names its margin** (part B). This needs no
  rational start of fate O. That was the half the first pass could not reach.
* **The HE half is reduced** from "HE starts are dense near X" (the sorry J-HE) to four
  smaller joins H1, H2, H3, E (part C). With them, the cell holds *rational* starts that leave
  with positive speed, as the task asked.

## Sources and joins made by reading

| Source | Status |
| --- | --- |
| GMPS, arXiv:2207.14351 (Guardia, Martin, Paradela, Seara), abstract, sections 1 and 1.1: Thm 1.1 (Chazy's list), Thm 1.3, Thm 1.4 | **read** in this task (arXiv text fetched). Thm 1.4: a section `Pi`, return map `P` on an open `U subset Pi`, an `M` and a `P^M`-invariant `X` homeomorphic to `N^Z x T`, conjugate to `(omega, theta) -> (sigma omega, theta + f(omega))`. The oscillatory motions of Thm 1.3 lie in `X`. At negative energy only OS, B, PE, HE occur (text after Thm 1.3). |
| GMPS sections 2 to 12 | **not read.** H1, H2, H3 are claims about that structure and are named sorries. |
| Chazy 1922; Arnold, Kozlov, Neishtadt 1988 | **quoted only**, through GMPS Thm 1.1. The escape criterion E is classical but I did not read a proof. Nothing is proved from these; E is a sorry. |
| `c2-m1-a4-no-open-certificate-near-the-horseshoe.md` | read (sections 1 to 3). Source of the window argument, of the margin `u_n`, and of J-sym. |
| `r2-g4-ledger-K5-invariant-set-closure-decidable.md`, `r2-g8-o-autonomous-shift.md` | read in the first pass; the semiconjugacy form of g8 is not used. |
| Weihrauch, *Computable Analysis* (2000), the use principle | **not read** for this file. The principle is proved in section 2, so nothing rests on the book. |

Joins by reading, no program checks them (each is a named sorry):

* **J-top.** `h : X -> N^Z x T` is a homeomorphism for the subspace topology of `Pi`.
* **J-sym-b.** A point of `X` with bounded forward symbols has `inf_n u_n > 0`. (c2-m1-a4 item 1.)
* **J-sym-u.** A point of `X` with forward symbols unbounded has, for every `m > 0` and `T0`, a far
  turn after `T0` with `u < m`. (c2-m1-a4 item 2.)
* **J-cont.** A far turn (apocentre with `R' = 0`, `R'' < 0`) and its margin move continuously with
  the start over a finite time. Implicit function theorem, by hand.
* **H1, H2, H3, E.** Section 5.
* **S-Q.** Not a join. Marks the claim not shown: rational starts of fate O.

No float run is used.

## 1. What is wrong with the statement as posed

1. **"Exact data" makes the rule all-seeing, and "same data" empty.** The data of `x` include `x`
   itself, exactly. A rule with that can compute anything a rule could. And two starts never
   share exact real margins. So the data must be read at finite precision: the rule sees a
   finite list of rational approximations. "Same data up to trip N" then means "same finite
   prefix of approximations". Section 2 shows the set of such starts is open.
2. **"Rational starts of fate O"** cannot be given. Fate O lies in a set of measure zero (it is
   not known to have positive measure; Arnold's Question 1.2 in GMPS). No rational point on it is
   known. Density of the rationals gives rationals in a cell, not of a given fate. Part B gives
   a replacement that does the same work against a rule that names its margin.
3. **"Leaving with positive speed"** in every cell is not in GMPS. Thm 1.3 gives one orbit with
   `OS^- cap HE^+` non-empty. Part C derives density from smaller joins.
4. The hypothesis "`U` meets `cl(X)`" is fine: an open set that meets `cl(X)` meets `X`.
5. "For every N" is kept, and more: `N` may depend on the start (a stopping rule).

## 2. Rules, and the use principle (shown)

A **start** is a point of phase space of the planar problem with centre of mass fixed. With
rational masses, that space is a rational linear subspace, so its rational points are dense.

A **name** of a start `x` is a list of rational vectors `q_1, q_2, ...` with `|q_i - x| < 2^-i`
(each coordinate). A **finite-horizon rule** `R` is a procedure that reads a name of `x` and
halts with a verdict: reject, or accept with a named margin `m > 0`. It may integrate the flow
inside, read trips, compare margins, and choose when to stop. It must be **extensional**: the
verdict does not depend on which name of `x` it is given. Rational starts are given the same
way (for example as the constant name `q_i = x`). Every interval-enclosure kernel run on a box
fits this when the box is part of the input: what it reads is finitely many rational endpoints.

**Use principle.** If `R` halts on `x` with verdict `v`, there is an open set `C(x)` around `x`
on which every start gets `v`.

*Proof.* `R` halts after reading `q_1..q_n`. Each says `lo_i < x < hi_i` per coordinate, with
`lo_i = q_i - 2^-i` and `hi_i = q_i + 2^-i`. Let `d` be the least of `x - lo_i` and `hi_i - x`
over the finitely many `i` and coordinates; `d > 0`. Every `y` with `|y - x| < d` satisfies the
same `n` inequalities (program `one_query_leaves_room_around_the_input`), so `q_1..q_n` begins
a name of `y` (extend it by the approximations of `y`, which meet the later bounds). On that
name `R` runs the same way and halts with `v`. By extensionality `v` is the verdict on `y`. []

A concrete run is checked in `a_concrete_run_is_constant_on_a_neighbourhood`. `C(x)` is the
**cell** of `x`. It is the precise form of "the starts with the same data up to trip N".

**What this does not cover.** A rule that reads a rational start as an exact finite object and
tests an equality (for example `x_1 == 1/2`, or membership of an invariant subspace) is not
extensional over names. Section 6.

## 3. Theorem F (the corrected lemma)

Let `R` be a finite-horizon rule (section 2) and `z` a start whose cell `C = C(z)` meets `X`.

**A. (Rules sound for real starts.)** If `R` is sound for all real starts (accept implies
`inf_n u_n > 0`), then `R` rejects `z` and all of `C`. `C` holds a point `x_u` of `X` with no
margin and a point `x_b` of `X` with a margin, so `R` is also incomplete on `C`. Hence the set of
accepted starts is open and misses `cl(X)`.

**B. (Rules sound only for rational starts, with a named margin.)** If `R` accepts `z` with
margin `m`, then some **rational** start `y` in `C` has a turn with `u < m`. So `R` is not
sound even on rational starts. No rational start of fate O is used.

**C. (Leaving starts.)** `C` holds a non-empty open set of starts of fate `HE^+` (the third body
leaves with positive speed, the inner pair stays bound), so it holds rational ones. `R` sees
them with the same data as `z`.

So for every horizon, fixed or adaptive: in any cell meeting `X` there are rational starts
with the data of `z` that leave with positive speed (C); rational starts with the data of `z`
whose margin drops below any named value (B); and, among real starts, one of fate O (A).

## 4. Proofs of A and B

**Window step (as in c2-m1-a4).** `C cap X` is open in `X` and non-empty. By J-top,
`h(C cap X)` is open in `N^Z x T`, so it holds `J_j x I`: the cylinder of a word `w` on `|k| < j`
times an open arc. Pick `theta` in `I`. Let `s^b` be `w` inside and `1` outside, and `s^u` be `w`
inside, `1` for `k <= -j`, and `k` for `k >= j`. Both lie in `J_j`; `s^b` is bounded, `s^u` is not
(programs `a_window_has_*`, `the_extensions_agree_on_the_window`). Set
`x_b = h^-1(s^b, theta)`, `x_u = h^-1(s^u, theta)`. Both are in `C`.

**A.** By J-sym-u, `x_u` has turns with margin below every `m > 0`, so `inf u_n = 0`. `R` is
sound, so it does not accept `x_u`. By the use principle `R` has one verdict on `C`. So it
rejects all of `C`, `z` included. By J-sym-b, `x_b` has a margin, and it is rejected: `R` is
incomplete. If the accepted set `A` met `cl(X)`, it would meet `X` (`A` is open, by the use
principle); the cell of that point meets `X` and is rejected. Contradiction. []

**B.** `R` accepts `z` with margin `m`. By the use principle, it accepts every start of `C` with
margin `m`, rational or not; soundness on rational starts says every rational `y` in `C` has
`u >= m` at all turns. By J-sym-u, `x_u` has a far turn at some time `t` with `u(x_u) < m/2`.
By J-cont there is an open set `V` around `x_u` such that every `y` in `V` has a turn near `t`
with `u(y) - u(x_u) < m/2`, so `u(y) < m` (program `a_named_margin_is_beaten_near_a_far_turn`).
`V cap C` is open and non-empty, so it holds a rational `y`. Contradiction. []

Note that B uses only **real** points of fate O, to place an open set of rational starts with a
small margin. That is the device that replaces the rational point on a measure-zero set.

**What B leaves open.** A rational-sound rule that accepts with no named value ("some margin
exists") is not refuted by B. But B still says something about it: the margin
`mu(y) = inf_n u_n(y)` has `inf mu = 0` over the rational starts of every open set meeting `X`.
So no bound on the margin is uniform over any cell the rule accepts. Refuting the rule outright
needs a rational start with `mu = 0` in the cell: that is S-Q.

## 5. Proof of C, and its joins

**Joins.**

* **H1.** For points of `X` whose symbols at indices `0..j-1` are at most `B`: the time to reach
  `P^(Mj)` is at most `T(B, j)`; the orbit up to then stays in a compact set `K` free of
  collisions; its crossings of `Pi` are uniformly transverse.
* **H2.** The time from `P^(Mj)(x)` to the next return tends to infinity as the symbol at
  index `j` does (a large symbol is a long excursion; the qualitative half of J-sym).
* **H3.** If `w_n -> w` and the return times of `w_n` tend to infinity, then `w` has final motion
  `HE^+` or `PE^+`. Sketch: `w` does not come back near `Pi`, so its motion is not OS or B; at
  negative energy Chazy's list leaves PE and HE (GMPS, text after Thm 1.3); collision is kept
  away by H1 and the near-circular inner pair.
* **E (Chazy-type escape criterion).** There is an open set `G` (third body far, moving out,
  outer two-body energy above zero, inner pair bound with room) with `G subset HE^+`. Every
  `HE^+` motion enters `G` at late times, and every `PE^+` motion comes, at late times, within any
  distance of `G` (raise the outer velocity slightly). Consequences: `HE^+` is the union of the
  open sets `Phi_-t(G)`, so it is **open**; and `PE^+ subset cl(HE^+)`.

**Proof of C.** `C` is open; pick `p` in `C cap X` and `r > 0` with the closed ball
`B[p, r] subset C`. Run the window step inside `h(B(p, r/2) cap X)`: a word `w` on `|k| < j` and
an arc `I`, `theta` in `I`. For each `M` in N let `s^M` be `w` inside the window, `M` at index `j`,
and `1` elsewhere. All lie in `J_j` (program `the_extensions_agree_on_the_window` checks the
family). Let `q_M = h^-1(s^M, theta)`; all lie in `B[p, r/2]`.

1. The closed ball is compact, so a subsequence `q_M -> q`, with `q` in `B[p, r/2] subset C`.
2. The symbols of `s^M` at `0..j-1` are at most `max(w, 1)`, the same for every `M`. By H1 the
   times `t_M` to reach `P^(Mj)(q_M)` are at most `T`; take a further subsequence `t_M -> t`.
   The orbits up to then stay in the compact collision-free `K`, so the limit orbit does too,
   and the flow is continuous at `(q, t)`. Hence `w_M = P^(Mj)(q_M) -> w = Phi_t(q)`.
3. The symbol of `s^M` at index `j` is `M`. By H2 the return time of `w_M` tends to infinity.
   By H3, `w` is in `HE^+` or `PE^+`. By E, `w` is in `cl(HE^+)`.
4. The orbit of `q` on `[0, t]` is collision-free, so `Phi_-t` is continuous at `w`: there is
   `delta > 0` with `Phi_-t(B(w, delta)) subset C`. Pick `y` in `HE^+ cap B(w, delta)`.
   `HE^+` is invariant under the flow, so `Phi_-t(y)` is in `C cap HE^+`.
5. By E, `HE^+` is open. So `C cap HE^+` is a non-empty open set, and it holds rational starts. []

The start found is in phase space, not on `Pi`. That is enough, because cells are open in phase
space. If one wants starts on `Pi`, flow to `Pi` by H1's transversality.

**Why this is smaller than J-HE.** J-HE asked for density of escape starts near every point of
`X`. H1 and H2 are statements about the GMPS horseshoe at finitely many blocks. H3 and E are
about motions near infinity and do not mention `X` at all. E is a classical Chazy-type lemma.

## 6. The loophole that is left, made precise

Theorem F covers every rule that reads its start through finite approximations. It does not
cover a rule that tests exact equalities of a rational start. Such a rule has, around each
accepted `z`, an accepted set of the form `C cap V` with `V` the zero set of the equalities
it tested, not an open set.

* If `V` is an **invariant subspace** (the isosceles subspace of `c1-b1`, a symmetry plane),
  Theorem F applies again inside `V`, provided `V` carries its own horseshoe with the same
  symbol link. For the isosceles and Sitnikov-type subproblems such horseshoes are reported
  (Moser 1973, GPSV21, both **quoted only** in GMPS section 1.2; nothing rests on them).
* If `V` is not invariant (say `x_1 == 1/2`), nothing above stops the rule. But the rule's
  soundness argument must then use the exact value to say something about all time. A
  finite-horizon reading of trips cannot, since trips beyond the first move continuously in the
  start (J-cont) and so see no difference between `z` and nearby non-rational starts in `V`. Such
  a rule would have to pass through an exact all-time object, which is the conclusion below.
  Making this a theorem would need `V cap X` to be rich near `z`, which is not known: **S-V**.

## 7. Consequences for c1

1. **No uniform margin from finitely many trips.** Near `cl(X)`, a rule sound for real starts
   accepts nothing (A). A rule sound only for rational starts cannot name a margin there (B).
   This holds whether the horizon is fixed, adaptive, or chosen from the margins seen so far.
2. **The cells are mixed.** Every cell meeting `X` holds rational starts that leave with positive
   speed (C) and rational starts whose margin falls below any named value (B). So the finite
   data cannot separate "stays with margin" from "leaves" from "margin decays".
3. **A certificate must use an exact all-time object**: an invariant set with a tight boundary
   (S-exact of K5), a first integral, a symbolic description of the whole orbit, or an exact
   equality of the start (section 6). That is a relative-hardness statement for c1, not a proof
   that some rational start fails M1.
4. This strengthens K5 (enclosures) and c2-m1-a4 Corollary 1 (open certified sets) to all
   finite-horizon rules, and closes the rational gap for named margins.

## 8. What is left (precise)

* **S-top** (J-top): subspace topology of `h`. GMPS section 6, not read.
* **S-sym** (J-sym-b, J-sym-u): with J-G and K6 Theorem S, from c2-m1-a4.
* **S-cont** (J-cont): a far turn with `R'' < 0` persists, and its margin is continuous.
  Elementary (implicit function theorem plus flow continuity), not written.
* **S-H1, S-H2, S-H3**: the GMPS block structure at finitely many blocks, and the non-return
  limit. Need GMPS sections 2 to 12.
* **S-E**: the Chazy-type escape criterion. Classical; could be written with `lasts` on the
  outer Kepler energy with a tidal bound. Not done here.
* **S-Q**: a rational start of fate O in every cell meeting `X`. Open; probably out of reach.
  Only needed against rules that accept without naming a margin.
* **S-V**: rules that test exact equalities on a non-invariant set `V`. Open.
* **S-ext**: spatial and polar starts (GMPS is planar). Not touched; band H is elsewhere.

## Checks

```sh
uv run chemlean three_bodies/leaves/c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe.chem.py
uv run chemlean --sorries three_bodies/leaves/c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe.chem.py
```

Result: "not finished (20 theorems; resting 13 on sorry, 7 on assumptions)". The assumptions are
the `given` blocks of the shown arithmetic. `--sorries` lists nine: J-top, J-sym-b, J-sym-u,
J-cont, H1, H2, H3, E, S-Q. Part A rests on J-top and J-sym; part B adds J-cont; part C rests on
J-top, H1, H2, H3, E. S-Q carries nothing and marks the claim that was not shown. The repo checks
(pytest, ruff, `--sorries` on `general_theorem.chem.py`) were not run, as the task said.
