# b4-m1-margin-a3-per-start-trichotomy: the per-start trichotomy and the margin join on a compact J

Group `m1-margin`, node M1 outside H, hard cores c1 and c2. Inventory residual covered:
**m1-margin-r18** ("trichotomy adoption"), at the per-start level. Kind: integration. Program:
[b4-m1-margin-a3-per-start-trichotomy.chem.py](b4-m1-margin-a3-per-start-trichotomy.chem.py)
(`uv run chemlean FILE`: 13 theorems, 3 resting on a named `sorry`, 8 on `assumptions`;
`--sorries` lists the three).

**Status: proved-conditional.** Three things are proved by hand and their arithmetic checked by
chemlean: (1) the per-start trichotomy is exhaustive and exclusive; (2) the **margin join** — a
bounded diameter on the compact forward-invariant `J = cl{phi_t(x)}` gives the common turn margin
`u_* = (2/21) c_min / sup_n R_n`, read off the turn pinch at the turn, with **no H input and no sum
over trips**; (3) the **soft constant `(2/21)` is algebraic** — its proof needs neither a Taylor
integral remainder nor a mean-value inequality, so the two real-analysis `sorry`s of
`b4-m2-transfers-uniform-turn-sandwich` are **not** on this leaf's support. This last point
**retracts an error of the first attempt**, which had attributed the soft pinch to those two
sorries. The second disjunct of the task's lemma (a non-open exact certificate for one rational
start) is **not produced**; it is not a `sorry` of this proof, because the lemma is a disjunction
and the first disjunct is supplied — section 4 states the obstruction as the open hard core. No
rational start is decided, in either direction. `strict_closed = false`: three hand joins remain.

**Second repair round (what this version fixes).** (a) `S2` is made precise. It is not the
"nearest-pair geometry" of `b4-m2-transfers-b3-trichotomy` Lemma 5.2 — that lemma takes a nearest
pair as *input*. The load-bearing step is that the pair M1-hyp fixes on the orbit of `x` stays the
nearest pair on the limit orbits that make up `J`; `c2-m1-c4` open point 5 flags exactly this as
unshown ("Fixed pair on limit orbits. Not shown, not used"). `S2` now names that unshown property,
and the uniformity-over-`J` claim is marked as resting on it. (b) The converse is stated in the
form the source gives (`R <= b0 + c_max/u_*` from `u <= c_max/(R - b0)`), with the `6/5` bound
`R <= (6/5) c_max/u_*` shown as the **derived** corollary for `R >= 6 b0`; `6/5` is not `a1`'s
sharp upper side `345/343`. Program `T6` checks both. The retraction of the first attempt's
provenance error (section 2.1) stands.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [c2-m1-c4-rescope-node-m1.md](c2-m1-c4-rescope-node-m1.md) | **read in full.** The per-start trichotomy (Thm 1), the `J-margin` sorry and its open point 4, the interior dichotomy (Thm 2c), the open-certificate bar (Thm 3). This leaf supplies the `J-margin` join and corrects the statement (far-turn margin). |
| [r2-g4-ledger-K3-margin-from-diameter-bound.md](r2-g4-ledger-K3-margin-from-diameter-bound.md) | **read in full.** Direction A (a diameter bound gives a margin), direction B, (F3) `r <= P/e`, (F4) `R <= diam`, (F5) `u <= B_k/(R-r)`; the safe-prefix reading of H. |
| [b4-m1-margin-positive-01-compact-trichotomy.md](b4-m1-margin-positive-01-compact-trichotomy.md) | **read in full.** The H-free margin equivalence with the sharp constant `275/686`; the six quoted turn inputs; the Case II routing. This leaf is the same equivalence at the task's soft constant and with the corrected provenance. |
| [b4-m1-margin-a1-turn-sandwich-jacobi-split.md](b4-m1-margin-a1-turn-sandwich-jacobi-split.md) | **read in full.** The sharp sandwich `(275/686) B/R <= u <= (345/343) B/R` and the derivation of `R >= 8r`, `R >= 2h^2/(GM)` from the section. `a1` is **sorry-free** — it removed the two calculus `sorry`s its predecessors kept — so it holds no calculus `sorry` here. Its sharp upper side `345/343` is **not** used: the converse uses the soft upper side `u <= c_max/(R - b0)` from `b3` Lemma 5.3 (U), and quotes `6/5` only as the derived corollary for `R >= 6 b0`. |
| [b4-m1-margin-a2-margin-iff-bounded-diameter.md](b4-m1-margin-a2-margin-iff-bounded-diameter.md) | **read in full.** The corrected equivalence: the compact-phase **strict floor** is a separate clause; the margin is over far turns; `u_* = (275/686) B_min/D`. This leaf adopts that correction and the same constant shape. |
| [b4-m2-transfers-b3-trichotomy.md](b4-m2-transfers-b3-trichotomy.md) | **read sections 5, 6 and 9 and the checks block** (Lemma 5.1 nearest gap, 5.2 strict far body, 5.3 soft pinch, Lemma B4 trichotomy, Prop B4', the sharp pinch). Its Lemma 5.3 and section 9 derive the pinch from the algebraic force bounds `Phi >= c_k/(R+r)`, `K <= c_k R/(2(R-r)^2)`; no Taylor remainder and no mean-value inequality appear. This is the provenance this leaf restores. **Caveat for `S2`:** Lemma 5.2 takes a nearest pair as *input*; it does not show that the M1-hyp pair is nearest on limit orbits. |
| [b4-m1-margin-positive-02-exact-invariant.md](b4-m1-margin-positive-02-exact-invariant.md) | **read in full.** Theorem E (`K*` exists iff bounded); the refuted relative-equilibrium family and *why* (a collinear central configuration has `R` comparable to `r`, so it makes no trip); the OS2 / rational-membership obstruction. The routing of the second disjunct. |
| [m0-confinement-bound.md](m0-confinement-bound.md) | **read the statement and the nearest-gap proof** (`g <= P/e`). Quoted through K3 (F3) and b3 Lemma 5.1; nothing new rests on it. |
| [b4-m2-transfers-uniform-turn-sandwich.md](b4-m2-transfers-uniform-turn-sandwich.md) | **not read in this session.** Its two calculus `sorry`s (Taylor remainder, mean-value inequality) are cited only through `positive-01` for the *sharp* constant. **They are not load-bearing here** (T2, T4 in the program prove the soft constant algebraically; the sharp constant is itself available `sorry`-free from `a1`). |
| `three_bodies/fact_what_is_left.chem.py` | **not read in this session.** The section size `S1` and the turn definition are as quoted in `a1` section 6 and `positive-01`; nothing new rests on them beyond that quote. |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [ROUND2.md](ROUND2.md), [CORE-c1-drift.md](CORE-c1-drift.md), [CORE-c2-m1.md](CORE-c2-m1.md) | read. Node M, the two hard-core verdicts (both "no node closes"). |
| GMPS (arXiv:2207.14351), Chazy classes, Herman, Liouville, Baire, Wintner/Saari | **quoted, not read.** Named for orientation only. Nothing here rests on any of them; the one GMPS use is stated as its own interface (section 5). |

## Joins made by reading, and the named sorries

Joins that no program checks (each is a named `sorry` in the program, or a hand step below):

| Join | Name | Statement, and where it is proved |
| --- | --- | --- |
| J-rad | `S1` | At a far turn `R' = 0`, `R'' <= 0`: the radial identity `R R'' = |Y'|^2 + Y.Y''` and Newton's law give `K = (f/2)|Y'|^2 <= c_k R/(2(R-r)^2)`. Newton's law and the force bound; `b4-m2-transfers-b3-trichotomy` J1. Hand calculus; the only analytic input of the pinch. |
| J-near | `S2` | The prescribed pair `{i,j}` is the nearest pair at far turns of **every limit orbit** in `J`, so `r = g <= b0 = Sigma/e`. `b4-m2-transfers-b3-trichotomy` Lemma 5.2 gives only the half that **takes a nearest pair as input** (uniqueness, strict far body). The half this leaf needs — that the pair fixed by M1-hyp on the orbit of `x` stays nearest on the limit orbits that make up `J` — is **not** in that source and is not proved here: it is `c2-m1-c4` open point 5 ("Fixed pair on limit orbits. Not shown, not used"). `S2` names that unshown property; it is the load-bearing gap of the uniformity-over-`J` claim. |
| J-cont | `S3` | A motion kept in a compact gap-floor set exists for all `t >= 0`, the flow is continuous there, and `J = cl{phi_t(x)}` is compact and forward invariant. `for_ever_after`, `only_a_collision_can_end_the_motion`; textbook ODE. |
| J-def | — | A far turn of the far body is `R' = 0`, `R'' <= 0`, `R >= S`. A trip is a maximal interval with `R > S`. |
| J-tri | — | `d_i, d_j <= R + r` and `d_i, d_j >= R - r` and `R <= max(d_ik, d_jk) <= diam` (triangle; hand; the lower side is not needed for the soft pinch). |
| J-seq | — | The step from the pointwise pinch to `sup`, `inf`, `liminf`, `limsup` of the turn sequence, including the empty and finite cases (hand). |
| J-diam | — | At a turn `R - b0 <= diam <= R + b0`, so `sup_n R_n <= D := sup_t diam <= sup_n R_n + b0`. `b4-m2-transfers-b3-trichotomy` Prop B4'. |
| J-chazy | — | The naming (ii) = O, (iii) = P of the Chazy classification. Only the `limsup`/`liminf` content is used. |

The two real-analysis facts (the Taylor integral remainder and the mean-value inequality), kept
as `sorry`s in `b4-m2-transfers-uniform-turn-sandwich` (and removed by `a1`), are **not** joins of
this leaf: the soft constant is algebraic (T2, T4).

## 1. Setting and statement

`G = 1` (else put `G` in every `c_k`), masses `m_1, m_2, m_3 > 0`, `E = -W < 0`, `NOHIT(d)` (every
gap `>= d > 0` for all `t >= 0`). Fix the inner pair `{i, j}` and far body `k`:

    Sigma = m1 m2 + m1 m3 + m2 m3,   b0 = Sigma / W,   M_p = m_i + m_j,
    c_k = m_k M_p,   c_min = min_k c_k,   c_max = max_k c_k,
    q = x_j - x_i,   r = |q|,   Y = x_k - (m_i x_i + m_j x_j)/M_p,   R = |Y|,
    u = E_pair - E,   diam(t) = the largest of the three gaps.

`S >= max(S1, 8 b0)` is the section (`S1` the explicit size of `fact_what_is_left`). A **far turn**
is a time with `R' = 0`, `R'' <= 0`, `R >= S`; `R_n` and `u_n` are its radius and margin. Let
`J = cl{ phi_t(x) : t >= 0 }` and `D = sup_t diam(t)`.

**M1-hyp** is: `E < 0`, `NOHIT(d)`, the same inner pair `{i, j}` at every far turn, no positive-speed
escape, and `x` outside the polar band `Z_delta`.

**Lemma (per-start trichotomy, with the margin join).** Under M1-hyp, exactly one holds:

* **(i)** `sup_t diam(t) < infinity`. Then `J` is compact and forward invariant, every gap on `J`
  is `>= d`, and at every far turn of every orbit in `J` the common margin
  `u >= (2/21) c_min / sup_n R_n >= (2/21) c_min / D > 0` holds. (The words "of every orbit in
  `J`" depend on `S2`, the fixed pair on limit orbits; section 2.2 step 5.)
* **(ii)** `limsup_t S(t) = infinity` and `liminf_t S(t) < infinity` — fixed-pair OS+ (node O).
* **(iii)** `liminf_t S(t) = infinity`, i.e. `S(t) -> infinity` (nodes R and P).

Here `S(t)` is the largest of the three gaps, so `S(t) = diam(t)`. The margin is over **far turns**,
not all turns; the compact-phase **strict floor** `inf gap > d` is the separate clause (i-c) that
`a2` found is needed, and is not implied by the margin.

**Two corrections to the first attempt's statement.** (a) The margin is claimed at far turns only:
inside the section a turn can have `u <= 0` (the far body is not far, so `E_pair` can be very
negative), so "a common margin at every turn" is false; `c2-m1-c4` Thm 1 states the margin over all
turns and this is too strong. (b) The margin is `>= (2/21) c_min / sup_n R_n` where `sup_n R_n` is
over the far turns; when the far-turn set is empty the clause is vacuous and `sup_n R_n` is read as
`0` (margin `+infinity`, vacuously true). These are the `a2` corrections, adopted here.

## 2. The margin join, and why the soft constant is algebraic

This is the step `c2-m1-c4` left as the `J-margin` sorry and flagged in its open point 4 ("I have
not re-checked that K3's hypotheses hold on a compact `J`").

### 2.1 The soft constant is algebra (the correction)

At a far turn the margin is `u = Phi - K`, `Phi = m_k (m_i/r_ik + m_j/r_jk)` (the interaction) and
`K = (f/2)|Y'|^2` (the outer kinetic energy), from the Jacobi split. Two **algebraic** bounds hold:

* `Phi >= c_k/(R+r)`: the far gaps are `r_ik, r_jk <= R + r` (triangle, J-tri), so
  `m_i/r_ik + m_j/r_jk >= M_p/(R+r)`. Program: **T3**.
* `K <= c_k R/(2(R-r)^2)`: at a far turn `R'' <= 0` and the force bound give this (J-rad, `S1`).

With `x = r/R <= 1/6` (the far-turn hypothesis `R >= 6r`, from T7),

    u >= c_k/(R+r) - c_k R/(2(R-r)^2) = (c_k/R) [ 1/(1+x) - 1/(2(1-x)^2) ] = (c_k/R) F(x),

and `F(x) >= 2/21` for `0 <= x <= 1/6` is the **polynomial** inequality

    1 - 5x + 2x^2 >= (4/21)(1+x)(1-x)^2,   equivalently   17 - 101x + 46x^2 - 4x^3 >= 0,

which holds since `17 - 101x >= 1/6` (as `x <= 1/6`) and `46x^2 - 4x^3 = x^2(46-4x) >= 0` (as
`0 <= x <= 1/6 < 46/4`). Program: **T2** (both forms), **T4** (the chain). So

    u >= (2/21) c_k / R   at every far turn,                                     (PINCH)

with `c_k` the far body's own constant; and `c_k >= c_min` gives `u >= (2/21) c_min/R`.

**This retracts the first attempt.** It said `S1` "the soft turn pinch ... whose calculus inputs are
the two sorries of `b4-m2-transfers-uniform-turn-sandwich` (Taylor remainder and mean-value
inequality)". That is wrong: the soft constant comes from `b4-m2-transfers-b3-trichotomy`
Lemma 5.3 (and its section 9 sharp form `104/441`), both of which use the same **algebraic** force
bounds above. No Taylor remainder and no mean-value inequality enter. The two sandwich sorries
live only in `b4-m2-transfers-uniform-turn-sandwich` (the sharper constant `275/686` is itself
derived in `a1` **without** them); since only positivity of the constant is ever used, they are not
on this leaf's support. The one genuine analytic input of (PINCH) is J-rad (`S1`), the radial
identity and the kinetic bound. The far-turn arithmetic `x = r/R <= 1/6` additionally uses
`r <= b0`, which is `S2` — the fixed-pair-on-limit-orbits property, not a calculus fact.

### 2.2 The margin join

Let `D = sup_t diam < infinity`.

1. **Existence.** `NOHIT(d)` keeps the motion collision-free for all `t >= 0` (J-cont), so
   `phi_t(x)` is defined for every `t >= 0`.
2. **Compactness.** `diam(t) <= D` bounds the positions (the centre of mass is at rest; every body
   is within `D` of every other, hence within a fixed ball). The kinetic energy is `U - W <= U <=
   Sigma/d` (energy split, `E < 0`, gaps `>= d`), so the velocities are bounded. Hence `phi_t(x)`
   lies in a compact set for all `t`, and `J` is compact. (This is elementary, no Painlevé needed
   for compactness; J-cont is used for forward invariance.)
3. **Forward invariance.** `phi_t` is continuous (J-cont) and `phi_s(phi_t(x)) = phi_{s+t}(x)`, so
   `phi_s(J) <= J` for `s >= 0`.
4. **Gap floor.** The gaps are continuous on the collision-free set and `>= d` on the orbit, so
   `>= d` on `J`.
5. **Margin, uniformly over `J`.** Let `y in J` and `tau` a far turn of the orbit of `y` (if the
   orbit of `y` has none, the claim is vacuous for `y`). At `tau`, `R >= S >= 8 b0` and, by J-near,
   `r <= b0 <= R/8`, so (PINCH) applies **at the state** with the state's own `c_k` (the pinch uses
   only `R`, `r`, `E`, the masses and the turn conditions `R' = 0`, `R'' <= 0`):

        u >= (2/21) c_k / R >= (2/21) c_min / R >= (2/21) c_min / D > 0.

   The last inequality is `R <= diam <= D` (J-tri). Because `D` is the diameter of the whole of
   `J`, not of one safe prefix, the bound is the **same number** for every far turn of every orbit
   in `J`: this is the common margin `u_* = (2/21) c_min / D`. No sum over trips appears; the
   margin is a function of `D` alone. Program: `T5_a_radius_ceiling_gives_the_common_margin`,
   `T4_the_two_force_bounds_give_the_soft_pinch`, and the finite model
   `T9_the_margin_holds_at_every_far_turn_of_every_orbit_in_J`. []

   **The one unshown input of this step.** `y in J` is a limit of states on the orbit of `x`, so
   "far turn of the orbit of `y`" is not literally a far turn of the orbit of `x`. The step
   `r <= b0` uses `S2`: that the pair M1-hyp fixes on the orbit of `x` remains the nearest pair on
   the limit orbits that make up `J`. `b4-m2-transfers-b3-trichotomy` Lemma 5.2 does not supply
   this — it takes a nearest pair as input — and `c2-m1-c4` open point 5 records it as unshown.
   The uniformity of `u_*` over `J` therefore rests on `S2`, which is the leaf's load-bearing gap.

**Why the `J-margin` sorry is discharged.** `c2-m1-c4` used K3, "conditional on H and RETURN".
Here the diameter bound is the **hypothesis**, so H is not invoked (there is no `D_max` to source),
and RETURN is not needed on `J`: a far turn is defined by the state, and the margin claim is
vacuous at a state whose orbit has no far turn. The safe-prefix reading of H ("a bound uniform over
all safe prefixes") is replaced by the single number `D = diam(J)`, uniform over `J` by
construction. This is the same H-free route as `b4-m1-margin-positive-01` section 2, with the
task's soft constant and the corrected, algebraic provenance.

**The converse (margin => diameter).** If there is `u_* > 0` with `u >= u_*` at every far turn, and
RET holds (no final outward leg: `liminf_t R(t) <= S`), then at a turn the **soft upper side**
`u <= c_k/(R - r) <= c_max/(R - b0)` (Jacobi split with `r <= b0`; this is
`b4-m2-transfers-b3-trichotomy` Lemma 5.3 (U)), so `R <= b0 + c_max/u_*`; with the pair bound
`r <= b0` and J-diam, `diam <= 2 b0 + c_max/u_* < infinity`. Program:
`T6_a_margin_floor_gives_the_radius_ceiling`, which proves `R <= b0 + c_max/u_*` and, for
`R >= 6 b0`, the derived corollary `R <= (6/5) c_max/u_*`. The `6/5` is the **soft derived**
constant (`6/5 = 1/(1 - 1/6)`, from `R/(R - b0) <= 6/5`), not `a1`'s sharp upper side `345/343`;
the sharp form would only improve the converse. So, under RET, bounded forward diameter is
equivalent to a compact forward-invariant `J` with a gap floor and a uniform far-turn margin. []

## 3. The trichotomy is exhaustive and exclusive; the edge cases

Let `ls = limsup_t S(t)` and `li = liminf_t S(t)` in the extended reals, so `li <= ls`. The four
sign patterns of (`ls` finite?, `li` finite?) are `(T,T)`, `(T,F)`, `(F,T)`, `(F,F)`. The pattern
`(T,F)` is impossible since `li <= ls`. The remaining three are in bijection with (i), (ii), (iii):

* `(T,T) -> (i)` bounded diameter: `ls` finite iff `sup_t diam` finite (a continuous function on
  `[0, infinity)` is eventually bounded and bounded on each compact interval);
* `(F,T) -> (ii)` fixed-pair OS+;
* `(F,F) -> (iii)` `S -> infinity`.

A three-way partition is exhaustive and mutually exclusive by construction. Program:
`T8_the_trichotomy_is_exhaustive_and_exclusive`. This needs no dynamics, not even `E < 0`; it is
`c2-m1-c4` Thm 1 and `b4-m1-margin-positive-01` T6. []

**Edge cases (fixed from the first attempt).**

* **No far turn.** If `R(t) < S` for all `t`, case (i) may still hold (bounded diameter), and the
  margin clause is vacuous; `sup_n R_n` is read as `0` and `u_* = +infinity`. The first attempt
  wrote `u_* = (2/21) c_min / sup_n R_n` with no case for the empty set; that is ill-defined and is
  fixed here.
* **Finitely many far turns.** `sup_n R_n = max_n R_n` is finite; (PINCH) holds at each, so
  `u_* = (2/21) c_min / max_n R_n > 0`. No change to the argument.
* **Plateau turns** (`R` constant on an interval: `R' = R'' = 0`): every point is a grazing turn,
  so (PINCH) holds at each; the far-turn set can be a continuum, and `sup_n R_n` is its supremum.

The passage from the `limsup`/`liminf` definition to the Chazy names is a reading join (J-chazy):
(ii) is the Chazy class O (one body leaves a bound pair and returns), (iii) is the class P. Only the
`limsup`/`liminf` content is used. Under "no positive-speed escape", (iii) is the zero-speed part of
P (node P1-P3); the positive-speed part is settled by node F2 from a finite-time witness.

## 4. The second disjunct: a precise obstruction, not a sorry

The task's lemma allows either the margin join (section 2, done) **or** a non-open exact certificate
for one rational start. I do **not** produce the latter. It is **not** a `sorry` of this proof: the
lemma is a disjunction and the first disjunct is supplied. It is the open hard core, and the
obstruction is exact:

By `b4-m1-margin-positive-02` Theorem E, in the M1 regime a compact forward-invariant `K*` through
`x0` with a gap floor and `u >= u_0 > 0` exists **iff** `x0` is bounded (case (i)). So "produce a
non-open exact certificate for one rational start" is exactly "exhibit one rational start in case
(i), with an exact, measure-zero, per-start invariant object through it". The admissible shapes and
their status, as that leaf found:

| Shape | Status |
| --- | --- |
| exact periodic orbit = relative equilibrium | **refuted** for the writable family: only the collinear one is rational, and a collinear central configuration has `R` comparable to `r` (never `R >= 8r`), so it reaches no section and makes no far turn (not M1) |
| exact periodic orbit = comet-type | open: no rational realisation known |
| a posteriori KAM torus with exact frequency | OS1 quoted only; **OS2** (exact rational membership) open |
| algebraic invariant variety | open: needs a non-integrability statement the repo does not have |
| bounded part of a hyperbolic set | real starts only (GMPS `X`); **rational membership in `X`** open |

Both open routes are the thin-rational question: a positive-measure family can miss every rational
point, and a measure-zero complement can hold them all. No rational start is decided by any leaf in
the tree. This leaf satisfies the first disjunct and leaves the second open. No refuted leaf is used
as a premise.

## 5. Planar and equal inner masses; the GMPS and H interfaces

* **Planar and equal inner masses.** The soft pinch (PINCH) uses no sign of `m_i - m_j` and no
  dimension: the Jacobi split, the triangle inequality `r_ik, r_jk <= R + r`, the kinetic bound and
  the algebra `F(x) >= 2/21` hold in any dimension and for `m_i = m_j` alike. So the trichotomy and
  the margin join hold for planar orbits and for `m_i = m_j`. Nothing in sections 2 and 3 needs
  `m_i != m_j`.
* **GMPS interface (stated, not used).** GMPS (arXiv:2207.14351) give real planar starts with a
  fixed unequal inner pair and `liminf u_n = 0` (kind (ii), node O), so M1 does not hold for all
  real starts. This is **quoted, not read**: it is the same interface `c2-m1-a3`/`c2-m1-a4` state,
  conditional on the unread proofs U (uniform pair control) and LS (symbol size). This leaf uses it
  only to say that (ii) is non-empty for real starts; nothing here rests on it, and it reaches no
  rational start.
* **H interface (stated, not used).** A start inside the polar band `Z_delta` is excluded by
  M1-hyp and is left to subtree H. H's output is a uniform diameter bound `D_max` on its band; fed
  into section 2 that gives `u_* = (2/21) c_min/D_max` there. H emits only its own obligation
  ("bound the diameter of every safe prefix in the stated family"). No H input is used here.
* **Oscillatory counterexamples.** A kind-(ii) orbit has `limsup R_n = infinity` and `inf_n u_n = 0`
  (the upper side of (PINCH), `u_n <= c_max/(R_n - b0) -> 0`). So M1 fails for it, and the margin
  join of section 2 is exactly what a kind-(i) start must supply instead. The real kind-(ii)
  instances are the GMPS ones above; no rational kind-(ii) start is known.
* **Structural invariant / certificate.** The `J` of case (i) is the structural certificate: a
  compact forward-invariant set with a gap floor and one common margin. Section 2 shows it exists
  exactly when the diameter is bounded, and `c2-m1-c4` Thm 2c/Thm 3 show it cannot be open in the
  start (near the GMPS set it cannot exist at all). So the certificate is non-open and per-start,
  which is the content of section 4.

## 6. What is shown, and what is open

**Shown (checked by chemlean, exact arithmetic).** `T1` the far-body constants are positive; `T2`
the soft constant `(2/21)` is algebraic; `T3` the interaction bound is the triangle inequality;
`T4` the two force bounds give the pinch; `T5` a radius ceiling gives the common margin; `T6` a
margin floor gives the radius ceiling; `T7` the nearest-gap bound and `R >= 8r`; `T8` the
trichotomy is exhaustive and exclusive; `T9` the margin is one number over `J` (finite model);
`T10` the assembly.

**Hand (sections 2 to 5).** The compactness and forward-invariance steps; the uniform-over-`J`
reading of the margin (conditional on `S2`); the `limsup`/`liminf` reading of the trichotomy; the
routing of the second disjunct.

**Named `sorry`s (3), none a calculus fact.** `S1` J-rad (the radial identity and the kinetic
bound at a far turn); `S2` J-near — the prescribed pair is the nearest pair on **limit orbits** in
`J`, an unshown property (`c2-m1-c4` open point 5), not the input-taking
`b4-m2-transfers-b3-trichotomy` Lemma 5.2; `S3` J-cont (Painlevé continuation and flow continuity).
**No Taylor remainder and no mean-value inequality appear** (this is the correction to the first
attempt, which had 4 sorries including those two analytic facts attributed to the pinch).

**Open.** The second disjunct (section 4): no rational start is decided, in either direction. `S2`
(fixed pair on limit orbits, `c2-m1-c4` open point 5) is unshown, and the uniformity over `J`
rests on it. The GMPS interface (U, LS) is quoted, not read. The compact-phase strict floor (i-c)
of `a2` is not supplied. `strict_closed = false`.

## 7. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-a3-per-start-trichotomy.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-a3-per-start-trichotomy.chem.py
uv run ruff check three_bodies/leaves/b4-m1-margin-a3-per-start-trichotomy.chem.py
```

Exact result: the first prints the `@main` line and
`not finished (13 theorems; resting 3 on sorry, 8 on assumptions)`. `--sorries` lists exactly the
three hand-join sorries `S1_the_radial_identity_and_the_kinetic_bound_at_a_far_turn`,
`S2_the_inner_pair_is_the_nearest_pair_beyond_the_section`,
`S3_painleve_continuation_and_flow_continuity`. `ruff check` reports `All checks passed!` and
`ruff format --check` reports `1 file already formatted`. No float is used in any claim.
`ruff`/`pytest` and `--sorries` on `general_theorem.chem.py` belong to the final judge; no file
there changed.
