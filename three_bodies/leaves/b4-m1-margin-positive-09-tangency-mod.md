# b4-m1-margin-positive-09-tangency-mod: MOD from an exact certificate, and T_d on rational starts

Group `m1-margin`, residual ids **m1-margin-r7** (MOD) and **m1-margin-r8** (TD). Serves node M1
outside subtree H and the parent `what_is_left_is_open` through node D. Program:
[b4-m1-margin-positive-09-tangency-mod.chem.py](b4-m1-margin-positive-09-tangency-mod.chem.py)
(13 theorems; 5 rest on named sorries, 2 on assumptions; `--sorries` lists the 5).

**Status: proved-conditional for MOD; the rational-T_d existence is proved; TD for the excursion
part is reduced, not decided.** `strict_closed = false`. The MOD extraction is proved on top of two
quoted inputs (the turn sandwich, and Tarski-Seidenberg computability). The tangency class `T_d`
**does** contain an exact rational start (new; it settles the "rational points of `T_d`" open item of
c1-a4), with a finite exact equality certificate `mu(x) = d`. The excursion part `T_d^exc`, which is
what meets M1, is **not** decided: no rational M1 start is exhibited in it and none is excluded.

## 0. Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `c1-c4-margin-procedure-decides-B-on-M1.md` (all) | **read in full.** MOD and TD are defined in its section 5; its Theorems 5-7 (models A, B, C) are the essentiality input. |
| `c1-a4-tangency-class-has-no-open-certificate.md` (all) | **read in full.** Lemma S (flow scaling), Corollary 2 (no open certificate), Example 1 (Lagrange non-emptiness), Section 6 (rational points open). |
| `c1-a3-failure-set-is-O-P-or-tangency.md` (all) | **read in full.** The definitions of B, O, P, `T_d`, turn, launch, and M1. |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` (all) | **read in full.** `u_* = c B_min/D` with `c = 275/686`; the failure set is O, P, `T_d`. |
| `CORE-c1-drift.md` (all) | **read in full.** Defines `T_d^exc` (section 4.1): the part of `T_d` whose gap tends to `d` along excursions; "whether `T_d^exc` meets M1 is unknown". |
| `b4-m1-margin-positive-01-compact-trichotomy.chem.py` (all) | **read in full.** The turn sandwich `(275/686) B_k <= u R <= (345/343) B_k` and the direction-A step `c B_min <= u R`, `R <= D  =>  u >= c B_min/D`. |
| `b4-m1-margin-positive-08-global-turn-m2.md` (all) | **read in full.** The B certificate is a compact forward-invariant set `J` through `x0`; MOD is the effective diameter bound. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md` | **read.** |
| Turing 1936, Tarski-Seidenberg, Painleve, ODE texts, GMPS, Chenciner-Montgomery | **quoted, not read.** Named only through the leaves above. Nothing rests on any of them. |

Joins that no program checks:

* **J-def.** Turn, launch, `T_d`, `T_d^exc`, exact certificate, M1, M1+ (from c1-a3, c1-c4).
* **J-central.** The collinear Euler configuration is a central configuration. The program checks the
  force balance in T1 (one instance); that the general collinear family is central is textbook.
* **J-soft.** The five soft properties P1-P5 of c1-c4 section 9a, and its model C (Theorem 7).

No float run is used in any claim. Every program number is an exact fraction.

## 1. The two statements, and what each asks

**MOD** (c1-c4 section 5). On `B_strict` inside M1+, an upper bound for `sup_t size(x,t)` is
computable from `x`. The task sharpens it: *extract a computable `D_max` from the exact invariant
certificate*, giving `MOD` and `u_* = c B_min/D_max` with the proved sandwich constant `c = 275/686`.

**TD** (c1-c4 section 5). `T_d` is decidable within M1+: for a bounded `x`, "`mu(x) = d`" against
"`mu(x) < d`". The task fixes the class: decide TD for exact rational bounded starts; either prove
`T_d^exc` contains no rational M1 start, or exhibit one with a finite exact equality certificate
`mu(x) = d`; and prove whether `T_d^exc` meets M1.

Here `mu(x) = inf_{t>=0} g(t)` is the infimum of the least gap, `B_strict` is bounded + global +
`mu > d`, and `T_d` is bounded + global + `mu = d` (strict reading of hit: a gap `= d` is not a hit;
this is the convention of `general_theorem`). `T_d^exc` (CORE-c1-drift section 4.1) is the sub-part
of `T_d` whose gap tends to `d` along **excursions**, equivalently whose launch margin `J_n -> 0`.

**Two separate mechanisms are asked for, and they are genuinely different.** MOD is *compactness*: a
certificate that exhibits an invariant set turns a lower-semicomputable supremum into an upper bound.
TD is *exact arithmetic*: an equality `mu = d` is not an open condition (c1-a4), so it needs an
invariant or an algebraic identity, not an enclosure.

## 2. MOD: the extraction is effective, and it needs the certificate

### 2.1 The exact invariant certificate

An **exact invariant certificate** for a start `x0` is a pair `(J, code)` where:

* `J` is a compact subset of the collision-free phase space with all gaps `>= d`;
* `J` is forward invariant (`phi_t J` is contained in `J` for all `t >= 0`) and `x0` is in `J`;
* `code` is a finite exact description of `J`: either rational polynomial inequalities defining a
  semialgebraic set, or `J = cl{phi_t y : t in R}` for an exactly-given periodic or
  relative-equilibrium point `y`.

The shapes named by the tree (node A, `b4-m1-margin-positive-08` section 7) are a periodic orbit, an
exact torus through `x0`, and a hyperbolic set with an explicit bounded part. Section 3 below exhibits
`J` for the rigid start.

### 2.2 The extraction theorem

> **Theorem MOD-1 (extraction).** Let `(J, code)` be an exact invariant certificate for `x0`. Then
> `D_max := sup_{y in J} diam(y)` is computable from `code`, and `sup_{t>=0} diam(phi_t x0) <= D_max`.

*Proof.* `J` is compact and `diam` is continuous (a maximum of three continuous gap functions, each
continuous off collision), so the supremum is attained and equals a maximum. If `J` is semialgebraic,
`diam` is semialgebraic, and by Tarski-Seidenberg (S1) the maximum over `J` is a real-algebraic number
computable to any precision; isolating it and rounding up gives a rational `D_max` with
`D_max >= sup_J diam`. If `J = cl{phi_t y}`, `diam` is `T`-periodic along the orbit, so
`D_max = max_{t in [0,T]} diam(phi_t y)`, again computable. Since `x0` is in `J` and `J` is forward
invariant, `phi_t x0` is in `J` for all `t >= 0`, so `diam(phi_t x0) <= D_max` at every time. QED.

This is exactly what a lower-semicomputable estimate cannot give. `sup_t diam` is always
lower-semicomputable (the mode `P3` of c1-c4 section 9a: `diam > D'` is a `Sigma_1` event). An
**upper** bound is a `Pi_1` object, and the certificate is what supplies it: `D_max` is `sup` over the
whole invariant set at once, not over finite windows.

### 2.3 The margin is the proved sandwich constant

> **Theorem MOD-2 (margin).** With `D_max` as above and `c = 275/686`, every far turn of the orbit
> obeys `u >= u_* := c B_min / D_max > 0`.

*Proof.* At a turn the pointwise sandwich S2 gives `c B_k <= u R` with `B_k >= B_min`, and `R <= diam
<= D_max` (R is one gap). So `u >= c B_min/R >= c B_min/D_max`. This is the direction-A step of
`b4-m1-margin-positive-01` (its T3), checked there and re-checked here (`T6b`). QED.

Because `J` is compact and forward invariant, `R <= D_max` at every time, so the same `u_*` holds at
**every** turn, with no sum over trips: MOD-1 into MOD-2 gives the uniform-in-`n` margin of c1-a2
item 2.

### 2.4 The certificate is essential: no soft argument gives MOD

> **Theorem MOD-3 (essentiality).** MOD does not follow from the five soft properties P1-P5.

*Proof.* c1-c4 section 9b, model C: `mu(e, lam) = 2 d lam`, `size(e, lam) = lam (1 + k(e))` with
`k(e)` the halting time of program `e`. Model C satisfies P1-P5, `B_strict` is decidable
(`2 d lam > d` iff `lam > 1/2`), yet no computable `N(e) >= size(e,1)` exists, since it would decide
halting (c1-c4 Theorem 7, its S5 here). So property P3 (lower-semicomputability of size) and the
rest of P1-P5 do not give MOD; a genuine invariant (the certificate `J`) is required. QED.

**Consequence.** MOD-1 is not "sup diam is finite, so it is computable": that is exactly the soft
claim model C refutes. The extraction uses the invariant `J` in an essential way, which is the sense
in which the task's demand is met and the soft-argument shortcut is refused.

### 2.5 A concrete instance: `D_max = 10`

For the rational rigid start of section 3, `J` is the periodic orbit itself, the diameter is constant
`= 10`, `B_min = 2`, and `u_* = (275/686)(2/10) = 55/686 > 0` exactly (program `T6`). The turn margin
is vacuous there (no far turns, since `R = 7.5 < S1`), but `D_max = 10` is the genuine effective
diameter bound; MOD-1 and MOD-2 are read off it.

## 3. TD: `T_d` has an exact rational point

### 3.1 The collinear Euler relative equilibrium

Take masses `m1 = m2 = m3 = 1`, `G = 1`, positions `q1 = (-5,0)`, `q2 = (0,0)`, `q3 = (5,0)`.

> **Theorem TD-1 (rational point of `T_d`).** The start
> `x = (q, v)` with `q = ((-5,0),(0,0),(5,0))` and `v = ((0,-1/2),(0,0),(0,1/2))` is a rational
> solution of the three-body problem, bounded, global and collision-free, and with `d = 5` its least
> gap is `5 = d` for all time. So `x` is in `T_d`.

*Proof.* By T1, the net acceleration on body `i` is `-omega^2 q_i` with the single value
`omega^2 = 1/100` (`omega = 1/10`, rational): body 2 has its two pulls `(5,0)/125` and `(-5,0)/125`
cancel; body 1 has `(q2-q1)/|q2-q1|^3 + (q3-q1)/|q3-q1|^3 = (1/25, 0) + (1/100, 0) = (1/20, 0) =
-(1/100)(-5,0)`; body 3 mirrors it. Hence the rotation `q_i(t) = R(t/10) q_i(0)` is an exact solution
(a relative equilibrium). By T2 the initial velocities are `v_i = omega * perp(q_i)`, rational, and
the motion is `q_i(t) = R(t/10) q_i(0)`. Under a rigid rotation every gap is constant, equal to
`|q1-q2| = 5`, `|q3-q2| = 5`, `|q3-q1| = 10`; so the least gap is `5` at all times, and the orbit is
`20 pi`-periodic and collision-free. By T3 the energy is `E = 1/4 - 1/2 = -1/4 < 0`. Thus bounded
(`diam = 10`), global, and `mu = 5 = d`: the start is in `T_d`. QED.

**The exact equality certificate.** The claim `mu(x) = d` is certified finitely by: (a) the closed-form
identity `q_i(t) = R(t/10) q_i(0)` (a linear-ODE check with rational data); (b) the force balance T1,
evaluated as exact rational arithmetic; (c) reading off the three constant gaps. No enclosure, no
limit, no float. Against `mu(x) < d`: a generic perturbation of the velocities gives a non-circular
orbit whose least gap dips below `5`, so the equality is a non-open event (c1-a4 Corollary 2). This
**decides the open item** of c1-a4 section 5 ("whether `T_d` has a point with exact rational data") in
the affirmative, on the strict reading of hit.

> **Theorem TD-2 (a rational family).** For every rational `u > 0` the start with positions
> `(-5u^2,0),(0,0),(5u^2,0)`, velocities `(0,-1/(2u)),(0,0),(0,1/(2u))`, masses `(1,1,1)`, `G = 1`,
> is a rational solution with least gap `5 u^2`; with `d = 5 u^2` it is a rational point of `T_d`.

*Proof.* Scaling positions by `t = u^2` multiplies the required `omega^2 = 5/(4 (5t)^3)` by `t^{-3}`,
so `omega = 1/(10 u^3)` is rational, and `v_i = omega * perp(q_i) = (0, ±1/(2u))` is rational. The
gaps scale by `u^2`. Checked exactly at `u = 2` (program T5): positions `(-20,0),(0,0),(20,0)`,
`omega = 1/80`, floor `20`. QED.

### 3.2 The rigid points are not in `T_d^exc`

> **Theorem TD-3 (no excursion).** The rational point of TD-1 has no excursion (no time with `R >
> S1`), so it lies in `T_d \ T_d^exc`. The same holds for every rigid point of TD-2.

*Proof.* For the TD-1 data, `P0 = m1m2 + m1m3 + m2m3 = 3` and `|E| = 1/4`, so `a = G P0/|E| = 12`
(program T3). The largest gap is `S = 10 < 2a = 24`, so the orbit never has `S > 2a`: there is no
excursion, and `R` (the far-body distance) is bounded by `7.5 < S1 >= 8a = 96`. A rigid rotation has
constant gaps, so `diam = 10` throughout and no turn of the R-form occurs. Hence the orbit is in `T_d`
but not in `T_d^exc`. The TD-2 dilates are rigid as well. QED.

So the cheap route — an exactly-certifiable rational `T_d` point — produces only **rigid** points, and
rigid points are never in `T_d^exc`. The construction therefore does **not** answer whether `T_d^exc`
meets M1; it isolates exactly where the difficulty is.

### 3.3 What `T_d^exc ∩ M1` really asks

`T_d^exc` requires a genuine hierarchy: a bound inner pair `{i,j}` and a far body `k` whose distance
`R` makes excursions beyond `S1`, with the inner-pair excursion gaps tending to `d` from above
(equivalently the launch margin `J_n -> 0`). M1 adds that the inner pair is the **same** at every
excursion. Combining:

> **Theorem TD-4 (reduction).** `T_d^exc ∩ M1` is non-empty iff there is a rational start with `E < 0`,
> NOHIT(d), infinitely many excursions through `S1` with the same inner pair, and launch margin
> `J_n -> 0` (equivalently, inner-pair periapsis tending to `d` from above). This is an exact-equality
> problem on the periapsis sequence, not a boundedness or drift statement.

*Proof.* Immediate from the definitions: `T_d^exc` is exactly `T_d ∩ {J_n -> 0}` (CORE-c1-drift
section 4.1; c1-a2 section 3 item 3), and M1 is "same inner pair on excursions" (c1-a3 section 1).
`T_d` already carries bounded + global + `mu = d`; the only additional content of `T_d^exc` is the
vanishing launch margin along the excursion sequence. QED.

**Whether this set is non-empty is open.** It is not settled by TD-1/TD-2/TD-3 (no excursions), and
it is not settled by the compactness certificate of section 2 (a bounded M1 orbit can have
`J_n -> 0`; that is the tangency case). It is the same exact-equality family as P2/c3 (equality at the
escape threshold) and as `int T_d = empty` (c1-a2-T). No rational M1 start in `T_d^exc` is exhibited
here, and none is excluded.

### 3.4 What is decided for TD, and what is not

* **Decided.** For a **rigid** rational start, `mu(x) = d` is decidable and certified exactly: it holds
  iff the configuration is a rational central configuration whose least gap equals `d` (TD-1, TD-2).
  The exact invariant is the rigid rotation. This is a genuine fragment of TD.
* **Reduced, open.** For an **excursion** rational start (the M1 case proper), `mu(x) = d` is the
  vanishing of the launch margin `J_n -> 0` (TD-4), which is an exact equality and is open. The rigid
  certificate does not reach it.

So TD as posed — decide `T_d^exc ∩ M1` — is **reduced**, not closed.

## 4. What this does to c1 and the tree

* **MOD.** Supplying the exact invariant certificate `(J, code)` gives, by MOD-1 and MOD-2, a computable
  `D_max` and the margin `u_* = c B_min/D_max` with the proved constant `c = 275/686`. MOD is thus no
  longer a separate soft obligation: it is the *effective form of the B certificate* (node A). Its
  essentiality (MOD-3) says node A cannot be replaced by "sup diam is finite".
* **TD.** `T_d` has exact rational points (TD-1, TD-2), non-vacuously. But the M1-relevant part
  `T_d^exc` needs a hierarchy, and no rational instance is produced or excluded (TD-4). TD for M1
  rational starts stays open, in the same exact-equality family as P2 and `int T_d`.
* **Effect on c1.** c1 on M1+ is: decide B_strict (c1-c4 Theorem 1) plus TD (c1-c4 Theorem 4). The
  first is made effective by MOD-1 and MOD-2 **given the certificate**; the second is decided only in
  the rigid case. c1 is not closed for any rational M1 start. `strict_closed = false`.

## 5. Hand joins remaining

1. **Tarski-Seidenberg computability** (S1): the max of a semialgebraic function on a compact
   semialgebraic set is computable. Textbook; used only in MOD-1.
2. **The pointwise turn sandwich** (S2): `c B_k <= u R <= C B_k`. Imported from
   `b4-m2-transfers-uniform-turn-sandwich`; its two calculus sorries stand there.
3. **Painleve continuation / flow continuity** (S3): used only for the global existence clause.
4. **Flow scaling** (S4): `mu(s_lam x) = lam mu(x)`. Hand-proved in c1-a4 Lemma S.
5. **Soft-property independence** (S5): c1-c4 Theorem 7 (model C). Imported.
6. J-def, J-central, J-soft (section 0).

## 6. Check

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run ruff check three_bodies/leaves/b4-m1-margin-positive-09-tangency-mod.chem.py
uv run chemlean three_bodies/leaves/b4-m1-margin-positive-09-tangency-mod.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-09-tangency-mod.chem.py
```

Results: ruff clean; `chemlean` reports "not finished (13 theorems; resting 5 on sorry, 2 on
assumptions)"; `--sorries` lists the 5 named inputs above. No false claim; no float run.
`general_theorem.chem.py` was not touched, so its sorry list is unchanged (not re-run here).

## 7. Verdict

**proved-conditional for MOD; proved for the rational-`T_d` existence; reduced for TD on M1.**
`strict_closed = false`.

* MOD-1 (effective `D_max` from an exact certificate) and MOD-2 (`u_* = c B_min/D_max`) are proved on
  top of S1-S3. MOD-3 shows the certificate is essential (no soft argument gives MOD).
* TD-1/TD-2 give the first exact rational points of `T_d` with a finite equality certificate; TD-3
  shows they are rigid and lie outside `T_d^exc`; TD-4 reduces `T_d^exc ∩ M1` to a precise
  exact-equality problem that remains **open**.
* No theorem was weakened, no bound widened, no case dropped. Nothing rests on a source that was only
  quoted.
