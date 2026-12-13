# b4-s1-excursions-tangency-open-barrier: the tangency class T_d has no open certificate

Group s1-excursions, residual `s1-excursions-r27` (inventory line "T_d no open certificate").
Node S1, the c1 failure set. Kind: impossibility.

Program: `b4-s1-excursions-tangency-open-barrier.chem.py` (run `uv run chemlean FILE` and
`--sorries`).

**Status: proved-conditional.** This is an independent re-derivation and mechanisation of
`c1-a4-tangency-class-has-no-open-certificate.md`, checked from scratch. Every step is shown
except three textbook facts, named `sorry` (J-flow, J-kepler, J-c1 below). The two sorries the
barrier theorem itself rests on are J-flow and J-kepler; J-c1 is used only for the posed
derivative hypothesis and is not needed for the barrier. This is **not** strict closure.

The claim proved: `mu(s_lam x) = lam mu(x)`; hence at every point `x` of `T_d` each neighbourhood
contains starts with HIT and starts in `B_strict`; no open test is sound for HIT, NOHIT,
`B_strict` or `T_d` at `x`; and `int T_d = empty`. Both hit conventions (`<` and `<=`) are
treated, and `T_d` is shown non-empty under the strict reading. Rational points of `T_d` are
**not** decided here; they are passed to the exact strategy.

## 1. Sources, and what was read

| Source | Read? | Used for |
| --- | --- | --- |
| `c1-a4-tangency-class-has-no-open-certificate.md` | **read in full** | the statement, the scaling proof, the two examples, the conventions |
| `c1-a4-...chem.py` | **read in full** | the algebraic-core idea (1D, rational gaps); this file re-derives it in R^3 |
| `CORE-c1-drift.md` (section 2, strategy A, row a4) | **read** | the judge's verdict on a4 |
| `B-NONH-AUDIT.md` (the r25-r28 line) | **read** | the residual id `s1-excursions-r27` |
| `b4-s1-excursions-failure-set.md` (sibling, residual r28) | **read** | the definition of `T_d` used in the same group |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md` | **read** | the tree, the status words |
| chemlean `docs/specs/language.md`, `docs/specs/sorry.md` | **read** | the language and `sorry` |
| Chenciner-Montgomery (figure eight, Annals 2000) | **quoted from memory, not read** | the second example; nothing rests on it |
| any ODE text; any Kepler text | **not read** | used by name as the textbook facts J-flow, J-kepler |

Nothing in this leaf rests on a source that was only quoted: the two quoted items (the figure
eight; and the "adjacent ODE text") carry no weight. The one paper that could carry weight, the
figure eight, is not needed because the Lagrange example already gives non-emptiness.

## 2. Setting and definitions

Fixed: masses `m_1, m_2, m_3 > 0`, gravity `G > 0`, hit distance `d > 0`. A **start** is
`x = (q, v)`, `q in R^{3n}`, all three gaps `|q_i - q_j|` positive. Its **orbit** is `Phi_t(x)`,
the solution of Newton's equations while there is no collision. Let `m_x(t)` be the least of the
three gaps at time `t`, and

    mu(x) = inf_{t >= 0}  m_x(t)          (the infimum runs while the orbit exists).

- **HIT(x):** some gap is below `d` at some finite time; equivalently `mu(x) < d`.
- **B_strict(x):** the orbit exists for all `t >= 0`, is bounded, and `mu(x) > d`.
- **T_d:** the orbit exists for all `t >= 0`, is bounded, and `mu(x) = d`.

A **certificate** is a test `C` on starts; it is **open** if `{x : C(x)}` is open in the start
space. It is **sound for** a set `S` if `C(x)` implies `x in S`.

The three classes are as in `b4-s1-excursions-failure-set.md`: `B` is bounded diameter
(`limsup S < inf` at the size `S`), `O` is oscillatory, `P` is parabolic. `T_d` sits inside `B`,
disjoint from `O` and `P`. Here we do not need the partition; we need only that `T_d`, `B_strict`,
`HIT`, `NOHIT` are defined as above.

## 3. The scaling law (J-flow)

For `lam > 0` define `s_lam(q, v) = (lam q, lam^(-1/2) v)`. It is a bijection of the start space,
with inverse `s_{1/lam}`, and `s_1 = id`.

**Lemma S.** If `(q(t), v(t))` solves Newton without collision on `[0, T]`, then
`y(t) = lam q(lam^(-3/2) t)` solves Newton without collision on `[0, lam^(3/2) T]`, with start
`s_lam(q, v)`.

*Proof.* Write `tau = lam^(-3/2) t`. Then `y'(t) = lam * lam^(-3/2) q'(tau) = lam^(-1/2) q'(tau)`
and `y''(t) = lam^(-1/2) * lam^(-3/2) q''(tau) = lam^(-2) q''(tau)`. By the equations, `q_i''(tau)`
is `sum_j G m_j (q_j - q_i)/|q_j - q_i|^3` at `q(tau)`, a function of positions alone and
homogeneous of degree `-2`: replacing `q` by `lam q` multiplies it by `lam^(-2)`. Hence
`sum_j G m_j (y_j - y_i)/|y_j - y_i|^3 = lam^(-2) q_i''(tau) = y_i''(t)`. The start is
`y(0) = lam q(0) = lam q` and `y'(0) = lam^(-1/2) v`. No collision since every gap scales by `lam`.
[]

By **J-flow** (uniqueness of solutions from a start, textbook) the curve `y` is exactly the flow
of `s_lam x`:

> **Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x)** for all `t >= 0` for which either side exists.

The program checks the whole algebraic core: that the true pairwise distances are rational and fold
in, that the Newton force is homogeneous of degree `-2` in R^3 with masses `1, 2, 3` on rational
positions with rational pairwise distances, for `lam` on both sides of `1` (as close as `99/100`
and `101/100`); that squared distances scale by `lam^2`; and the exponent bookkeeping
`lam · lam^(-3/2) = lam^(-1/2)`, `lam^(-1/2) lam^(-3/2) = lam^(-2)` (checked in doubled form, so no
root appears). What is **not** program-checked is existence and uniqueness (J-flow) and the chain
rule itself.

**Corollary (gaps and the infimum).** The gap of `y` at `t` is `lam` times the gap of `q` at
`tau`. So `m_y(t) = lam m_x(tau)`. Since `tau = lam^(-3/2) t` runs over all of `[0, inf)` when `t`
does, and the orbit of `s_lam x` is global iff that of `x` is,

    mu(s_lam x) = lam mu(x).

The program checks `min(lam * gaps) = lam * min(gaps)` on exact rational gap records. The orbit of
`s_lam x` has diameter `lam` times that of `x`, so it is bounded iff `x`'s is. (Energy scales as
`E/lam`, so its sign is kept; the bounded global orbits are the negative-energy ones.)

## 4. The theorem, and the barrier

**Theorem 1.** Let `x in T_d`. For every `lam < 1`, `s_lam(x)` has HIT; for every `lam > 1`,
`s_lam(x)` is in `B_strict` with floor `lam d`. Since `s_lam(x) -> x` as `lam -> 1`, every
neighbourhood of `x` contains starts of both kinds.

*Proof.* `mu(s_lam x) = lam d` by the corollary. If `lam < 1` then `lam d < d`, so by the
definition of an infimum there is `t` with `m(t) < d`: HIT. If `lam > 1` then `mu = lam d > d`,
and the orbit is global and bounded: `B_strict`, floor `lam d`. Neighbourhood: `s_lam` is
continuous in `lam` and equals the identity at `lam = 1`. []

**Corollary 2 (no open certificate at a point of `T_d`).** Let `C` be open and `x in T_d` with
`C(x)`. Let `U` be the open acceptance set, `x in U`.

- `C` is not sound for NOHIT: `U` contains a HIT start (`lam < 1`).
- `C` is not sound for HIT: `U` contains a `B_strict` start (`lam > 1`), which never hits.
- `C` is not sound for `B_strict`: `U` contains HIT starts.
- `C` is not sound for `T_d`: `mu(s_lam x) = lam d != d` for `lam != 1`, so `s_lam x` is not in
  `T_d`.

So no open test can prove any of the answers `{HIT, NOHIT, B_strict, T_d}` at `x`. In particular
`int T_d = empty`: an open `U` through `x in T_d` would itself be an open test sound for `T_d`,
against the last bullet. Along the curve `{s_lam x}` the class `T_d` is met at `lam = 1` alone,
since `lam -> lam d` is strictly monotone (the program checks `lam d = d iff lam = 1`, and that
distinct `lam` give distinct curve points).

The arithmetic of Corollary 2 is exact and checked. Its one topological input is **J-top**: an open
set `U` containing `x` contains a whole arc `{s_lam x : |lam - 1| small}`, because `s_lam x -> x`.
That is continuity of `lam -> s_lam x`, a one-line fact, listed as a join below.

**Corollary 3 (what this does to c1).** A certificate for `B_strict` is a test whose acceptance set
lies in `B_strict`. If it is open it never accepts a point of `T_d`, nor a point of `cl HIT` that
lies in `T_d`. So any verifier built from open tests alone must answer "unknown" at a point of
`T_d`, or search for ever. The obstruction is a level set of `mu` (`{mu = d}`) that is transverse
to the scaling flow (since `mu` is strictly monotone along scaling curves). That `T_d` is a
hypersurface is **not** claimed: `mu` is an infimum over infinite time and its continuity is not
shown. The difference from the P2 leaf: this proof needs neither a stable manifold nor an estimate.

## 5. The two hit conventions

Let hit mean "some gap `<= d`" instead of "some gap `< d`". Then `T_d` is understood as the
bounded global orbits with `mu = d` and **no gap ever equal to `d`** (the infimum not attained).

- **Theorem 1 survives.** For `lam < 1`, `mu(s_lam x) = lam d < d`, so there is `t` with
  `m(t) < d` (below `d`, hence `<= d`): HIT under both readings. For `lam > 1`, `mu = lam d > d`
  so `m(t) >= mu > d` for all `t`: no hit under either.
- **Corollary 2 survives**, with the same proof: it only uses the infimum values `lam d`, and
  `lam d != d` for `lam != 1`.
- **Example 1 does not survive.** The Lagrange orbits reach their least gap `d` at pericentre. Under
  `<` that is not a hit, so they are in `T_d`; under `<=` it is a hit, so they are **not**. The
  program checks the range of `gap^2` and that its minimum `d^2` is attained but never beaten.
- **Non-emptiness under `<=` is not decided here.** It needs a bounded global orbit whose gap
  approaches `d` without reaching it; none is given. This is the one place the two conventions
  differ in what is shown.

## 6. T_d is not empty: the Lagrange example

**Example 1 (elliptic Lagrange family; hand proof + exact checks).** Take equal masses `m`, any
`G`, and let `mu~ = G m / sqrt(3)`. Let `q_0(t)` be a planar Kepler orbit of parameter `mu~`,
semi-major axis `A`, eccentricity `e in (0, 1)`, and let `q_j(t) = R(2 pi j / 3) q_0(t)` for
`j = 0, 1, 2` (`R` a rotation).

*Check.* The three positions sum to `0` and form an equilateral triangle of side `sqrt(3)|q_0|` at
every time. The pull on body `j` is `G m sum_k (q_k - q_j)/(sqrt(3)|q_0|)^3`. The program checks the
two exact identities on the rational triangle `(2/3,-1/3,-1/3)`, `(-1/3,2/3,-1/3)`, `(-1/3,-1/3,2/3)`:

- all three pairwise squared gaps are `2`, and each `|q_j|^2 = 2/3`, so `side^2 = 3|q_j|^2`;
- `sum_{k != j} (q_k - q_j) = -3 q_j` for each `j`.

Hence the pull on body `j` is `G m (-3 q_j)/side^3`. With `side^2 = 3|q_j|^2`, i.e.
`side = sqrt(3)|q_j|`, this is `-G m q_j /(sqrt(3)|q_j|^3) = -mu~ q_j/|q_j|^3`: the Kepler field of
parameter `mu~`. The program checks the constant by squaring off the root,
`9|q|^2/side^6 = (1/3)|q|^2/|q|^6`, using `side^6 = 27|q|^6`. By rotation equivariance each `q_j`
satisfies the Kepler equation, so this is a solution of the three-body problem (Lagrange).

It exists for all time, is periodic, bounded and collision free (**J-kepler**), and **every gap
equals `sqrt(3)|q_0(t)|`**, ranging over `[sqrt(3) A (1-e), sqrt(3) A (1+e)]`. Put
`d = sqrt(3) A (1-e)`. Then `mu(x) = d` for every start `x` on the orbit, no gap is below `d`, and
the orbit is bounded and global: every phase is in `T_d` (strict reading). For `0 < e < 1`, a start
at a phase other than pericentre has all three initial gaps above `d`. By Theorem 1, `s_lam x` has
HIT for `lam < 1` close to `1`, and since the initial gaps are `> d` there, the hit comes **after
time 0**, at the scaled pericentre. For `e = 0` (the rigid triangle, side `a = d`) the gaps are
constant and the scaled starts with `lam < 1` hit already at time 0; use `e > 0` when the starts
must be admissible.

**Rational starts.** Not claimed. In Example 1 the positions need `sqrt(3)` and the velocities
involve roots. Whether `T_d` has a point with exact rational masses, positions, velocities, gravity
and `d` is **not decided here**; it is passed to the exact strategy (a Sigma-like equality
question, as in the P2 leaf). The program does check that Lemma S keeps rationality: `lam = mu^2`
with rational `mu` sends rational `(q, v)` to rational `(mu^2 q, v/mu)`. So **if** a rational point
of `T_d` exists, the rational starts near it on both sides also do.

**Example 2 (quoted).** The figure eight of Chenciner and Montgomery is a periodic collision-free
orbit of three equal masses; its least gap over a period is some `d`, attained, so it is in `T_d`
for that `d`. Quoted from memory, not read. Nothing rests on it; Example 1 already gives
non-emptiness.

## 7. The posed derivative hypothesis (not needed), and its counter-model

This section tests the statement as originally posed, since the task asks for it. It is **not** used
for the barrier.

> *If the gap, along times `t_k` with `gap(t_k) -> d`, has a derivative along a direction `v` that
> stays away from zero, then every neighbourhood of `x` has starts that hit and starts in
> `B_strict`.*

- **The B half is not provable from a derivative at `x`.** The future of a nearby start after `t_k`
  is a statement about infinite time; a derivative at `t_k` says nothing about it. Theorem 1 gives
  the B half, but at a different nearby start (on the scaling curve, not along `v`).
- **The hit half needs uniformity in `k`.** Let `a_k = gap(t_k) - d >= 0`, `a_k -> 0`, and
  `f_k(eps) = gap(t_k)(x + eps v) - d` with `f_k'(0) = g_k`, `|g_k| >= c > 0`. For fixed `k`,
  `f_k(eps) = a_k + g_k eps + o_k(eps)`. To get `f_k(eps) < 0` on a given small range one needs
  `a_k < c|eps|/2` **and** the `o_k` term smaller than `c|eps|/4`; the first wants `k` large given
  `eps`, the second wants `eps` small given `k`. They pull opposite ways. A uniform hypothesis (U)
  — `|f_k'(eps) - g_k| <= c/2` for all `k` and all `|eps| <= rho` — closes the hit half (pick the
  sign of `eps` against `g_k`; take `k` with `a_k < c s/2`), but (U) is equi-`C^1` control of an
  infinite family, a bound on second derivatives of the flow uniform in time, not something a
  verifier can check.
- **The implication is false without (U): an abstract counter-model.** On the line take
  `f_k(eps) = a_k (1 + c eps/(2 a_k))^2 = a_k + c eps + c^2 eps^2/(4 a_k)`. Then `f_k >= 0`,
  `f_k(0) = a_k -> 0`, `f_k'(0) = c`, so the derivative at `0` is bounded away from zero, and no
  `f_k` goes below `0` (it touches `0` at `eps = -2 a_k/c`). So "non-degenerate derivative at `x`
  along `t_k` implies a hit nearby" is false for general families. This is an abstract counter-model,
  **not** a three-body orbit.

## 8. Joins made by reading (no program checks them)

1. **J-flow.** Existence and uniqueness of solutions of the Newton field, `C^infinity` off the
   collision set. Textbook; identifies the scaled curve with the flow (Lemma S). Named `sorry`.
2. **J-kepler.** The planar Kepler problem has periodic elliptic orbits passing every phase.
   Textbook; used in Example 1. Named `sorry`.
3. **J-c1.** `C^1` dependence of the finite-time flow on the start, gap smooth off collision. Used
   only in section 7. Named `sorry`, not used by the barrier.
4. **J-top.** An open set `U` containing `x` contains a curve arc `{s_lam x : |lam-1| small}`
   (continuity of `lam -> s_lam x`), used in Corollary 2. One line; listed here.
5. **J-def.** The definitions of section 2 (`mu`, HIT, `B_strict`, `T_d`, open test) are the
   reading of the task fixed here. Same reading as `c1-a4` and `b4-s1-excursions-failure-set`.
6. **J-bound.** "Bounded iff bounded" and "global iff global" for the scaled orbit, from the
   diameter scaling and the orbit existence bijection (one line each, section 3).

## 9. What is shown, and what is not

* **Shown:** Lemma S's algebraic core and exponent bookkeeping, exactly; the gap/infimum law
  `mu(s_lam x) = lam mu(x)`; Theorem 1 and Corollaries 2 and 3; `int T_d = empty`; the Lagrange
  force identity, the constant `mu~ = Gm/sqrt(3)`, and non-emptiness of `T_d` under the strict
  reading; the two-convention classification of the Lagrange orbit; rational preservation of
  `s_lam`.
* **Not shown:** J-flow, J-kepler, J-c1 (textbook); whether `T_d` is non-empty under the `<=`
  reading; whether `T_d` has a rational point; that `T_d` is a hypersurface (`mu` continuous).
* **Not made lax:** the statement is not weakened. The derivative hypothesis is dropped because it
  is unnecessary, not because the conclusion failed; the `<=` gap in non-emptiness is reported, not
  hidden; no case is dropped.
* **Float runs:** none. Every number here is a `Fraction`.

## 10. Check

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-tangency-open-barrier.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-tangency-open-barrier.chem.py
```

`--sorries` lists exactly three: `the_flow_scales_with_the_start` (J-flow),
`kepler_orbits_exist_and_are_periodic_for_each_eccentricity` (J-kepler), and
`a_finite_touch_crosses_d_off_c1_dependence` (J-c1). The barrier theorem
`the_tangency_class_has_no_open_barrier_given_the_textbook_steps` rests on the first two only.
`general_theorem.chem.py` was not touched.
