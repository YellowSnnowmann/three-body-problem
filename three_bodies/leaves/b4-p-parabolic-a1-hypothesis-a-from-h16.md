# b4-p-parabolic-a1 (second pass): admissibility from the energy, v* from note 16

Serves node P1 (locate the last outward leg) and the P1/P2/P3 interface of `LEAF_B.md`.
Kind: reduction, second pass. Status: **proved-conditional**, modulo note 15's exterior
bounds, note 16's critical speed (existence and uniqueness), and textbook determinism
only. It is not closed, and it does not prove H16.

Program: [b4-p-parabolic-a1-hypothesis-a-from-h16.totum.py](b4-p-parabolic-a1-hypothesis-a-from-h16.totum.py)
(13 theorems: 2 fully checked, 8 under stated hypotheses, 3 named sorries).

Inventory residuals covered: `p-parabolic-r1` (Hypothesis A / join J6) and
`p-parabolic-r2` (the note-15 `R''` bounds, the compact family, and uniqueness of the
crossing speed).

The first attempt at this lemma is superseded and not edited. Its files are quoted below
where they are criticised. This pass keeps its correct core (the equivalence is true for
the bound pair) and changes what carries the load.

## 0. What this pass changes: a precise obstruction, and a smaller interface

The first attempt claimed that Hypothesis A / join J6 of `p1-zero-speed-iff-gap-zero` is
"derived from H16 rather than assumed". Two defects block that claim, and both are fixed
here.

1. **The first attempt's reduction of A to H16(a) is a relabelling.** In its section 1 it
   states H16(a) as:

   > (a) On an unresolved ascent the inner state stays in a fixed compact family, `r <= a`,
   > ... `-2/R^2 <= R'' <= -1/(2R^2)`; read on the exterior `R >= S`, and the family is
   > fixed (section 6: the crossing data at every outward crossing of `R = S`, `S >= S0`,
   > lie in one compact family independent of `S`, with `r <= a`).

   H16(a) as stated **contains** "r <= a at every outward crossing", which is exactly
   Hypothesis A. Its Lemma 3 then "derives" `r_p <= a` at `t_c` from H16(a). So the
   reduction moves A into the hypothesis; it does not reduce it to anything independent.
   Residual `p-parabolic-r1` is therefore still open after that leaf. This pass derives
   `r_p <= a` from the **energy** (`E < 0`, NOHIT, `R_p -> infinity`), which is not part of
   H16 at all.

2. **The first attempt's equivalence is ill-posed as written.** Its Theorem's right side is
   `g(t_c) = v*(d_c; S1) - R_p'(t_c) = 0`, and its section 3 says "Existence of `v*` is not
   needed for the equivalence and is not claimed here". But `g` is built from `v*`: if no
   speed has `R -> infinity, R' -> 0`, there is no `v*` and the right side has no meaning.
   Existence of `v*` is needed for the biconditional to be a statement at all. It is a
   consequence of H16(a+) and H16(c) plus connectedness (note 16 sections 2 and 4, re-proved in
   `r2-g5-p2-open-searches-halt-off-sigma` steps 1 to 4), and this pass lists it as one of
   the three inputs.

Fixes here, which shrink the interface rather than the claim:

* **Admissibility from the energy** (section 3): the inner Jacobi energy is below
  `-W/(2n)` for all large `t` because the far potential vanishes, so `r_p <= a := 2 m1 m2 / W`,
  a fixed radius. No H16 used.
* **H16(d) is not an independent input** (section 4): "an unresolved-forever shot has
  `R -> infinity, R' -> 0`" follows from the exterior upper bound `R'' <= -1/(2R^2) < 0`
  alone. (Its third clause `R'^2 >= 1/R` is a property of the critical shot in note 16 and
  is used nowhere here.)
* **The monotone-convergence sorry is dropped** (section 4): the first attempt needed "a
  strictly decreasing speed with limit 0 is positive before the limit". Here `R' >= 0` on
  the tail is shown directly, by contradiction, from `R -> infinity` and the upper bound;
  and `R'^2 <= 4/R` then follows from monotonicity of `f = R'^2 - 4/R`, not from a limit.

What is left as input is smaller than H16(a)-(d): the exterior bounds of note 15 together
with the uniform spin floor of note 16 section 6 (input 1), the existence and uniqueness of
`v*` from note 16 sections 1 to 4, and determinism.

## 1. Setting and notation

Positive masses `m1, m2, m3`, `G = 1`. Jacobi coordinates: `p = (1,2)` is the **bound
pair**, `y = (q, u)` its inner state, `r = r_p = |q|`, `Y` the position of body 3 relative
to the barycentre of `p`, `V = Y'`, `R = R_p = |Y|`. Reduced masses `n = m1 m2/(m1+m2)`
(inner), `f = m3(m1+m2)/(m1+m2+m3)` (outer); `A = m1 m2`, `B = m3(m1+m2)`. Total energy
`E = -W < 0`, so `W > 0`. NOHIT: no pair distance falls to `d > 0`, in particular
`r = r_p >= d`. The total spin `L` is conserved; `H = (L + sqrt(n A^2/W))/f` is the outer
angular-momentum bound of note 15.

Write the inner specific energy `eps = |u|^2/2 - (m1+m2)/r`, so the inner part of the
energy is `n eps`. The note-15 "exterior" is the region `R >= S`; on a stretch of it the
pair is the unique nearest one and `r <= a`.

**Note 15 exterior bounds (`note15_exterior_bounds`).** While the pair is nearest and
`R >= S`, with `r <= a` at the start of the stretch, the solution keeps

    r <= a,    |h| = |Y x V| <= H,    -2K/R^2 <= R'' <= -K/(2R^2),      K = m1+m2+m3,

and the inner state stays in a fixed compact family. Hand proof; its scalar steps
(the two `R''` bounds from the radial pull `g` and the spin bound) are checked in
`b_excursion.totum.py` and `b_radial.totum.py`. This is the whole input the `R''` bounds
need; it is **not** H16.

This one input also carries the uniform **spin floor** `|s| >= sigma > 0` of note 16
section 6 (the compact family of note 16 section 1), which the critical speed needs for
its section data. Note 15 gives only the spin **upper** bound `s^2 < n A^2/W`, not a
floor, so the floor is attributed to note 16 section 6, not to note 15; it is bundled
here because both are the same "exterior stretch" input. Section 10 item 2 states what
this floor costs.

**Critical speed (`the_critical_speed_exists_and_is_unique`).** For section data `d` in the
compact family and `S >= S0` there is exactly one speed `v*(d;S)` in `[0, 3/sqrt(S)]`
whose shot has `R -> infinity` and `R' -> 0`; below `v*` the shot turns, above it escapes
fast, and the critical shot is unresolved forever (`R' >= 0, R'^2 <= 4/R` on every prefix).
Note 16 sections 1 to 4. A hand proof under review.

**Determinism (`determinism_of_the_shot`).** The orbit after a crossing is the shot of its
own crossing data (uniqueness for the ODE). Textbook.

## 2. The claim

Fix the bound pair `p`, a section `S1 >= S0`, and an orbit with `E < 0`, NOHIT and
`R_p(t) -> infinity`. Let `t_c` be its last upward crossing of `R_p = S1`. Then

    R_p -> infinity and R_p' -> 0    <=>    g(t_c) = v*(d_c; S1) - R_p'(t_c) = 0,

where `d_c` is the crossing data at `t_c`. This is part (b') of
`p1-zero-speed-iff-gap-zero` with Hypothesis A moved from hypothesis to consequence.

Correction (kept from the first attempt). The equivalence is a statement about the **bound
pair**. For a pair that contains the escaping body, `R -> infinity` can hold while no
crossing of that pair is admissible (its `r` grows with `R`), and the right side is
undefined; `p1-zero-speed-iff-gap-zero` section 4 says the same. Under `E < 0` and
`R_p' -> 0` (zero-speed escape) the bound pair is forced at late times
(`b4-a-admission-p3-limit-clearance-total`, correction 4 / section 4: `M_in eps(t) -> E < 0`).
So the pair is not a free choice, and the corrected statement is the one below.

## 3. Admissibility (Hypothesis A) from the energy

This is the new load-bearing step. It replaces the first attempt's use of H16(a)'s
section-6 clause.

**Lemma A (the crossing radial distance is inside the note-15 radius).** Let `p` be the
bound pair (so `r_p` is bounded; this is what "bound pair" names, J-F), `E = -W < 0`, NOHIT
with floor `d`, and `R_p -> infinity`. Then there is a time `T0` with `n eps(t) <= -W/2` for
all `t >= T0`, and then

    r_p(t) <= a := 2 m1 m2 / W      for all t >= T0.

*Proof.* The Jacobi split of the energy is exact (note 15; `b4-a-admission-p3-limit-clearance-total`,
J-B):

    n eps(t) = E - (f/2)|Y'(t)|^2 + m3 (m1/rho1(t) + m2/rho2(t)),

where `rho_i = |x3 - x_i|`. Because `p` is the **bound pair**, `r_p` is bounded; then
`rho_i >= R_p - r_p -> infinity`, since the offset of either body from the pair
barycentre is strictly less than `r_p`. So the far-potential term
`m3(m1/rho1 + m2/rho2)` tends to `0`. The outer kinetic term is nonnegative, so

    n eps(t) = E - (f/2)|Y'(t)|^2 + m3(...) <= E + m3(m1/rho1 + m2/rho2) -> E = -W < 0.

Hence `n eps(t) <= -W/2` for all large `t`, for some `T0`. This uses only the
boundedness of `r_p` (what "bound pair" names, J-F) and the exact split; it does not
need the outer speed to vanish. (In the theorem the stronger `R_p' -> 0` also holds,
which would give `|Y'| -> 0`, but the inequality above is enough and keeps Lemma A's
hypotheses as stated.)

From `n eps <= -W/2` and `n eps >= -m1 m2 / r` (the kinetic part of `n eps = |u|^2/2 - (m1+m2)/r`
scaled by `n` is `>= 0`):

    -m1 m2 / r <= n eps <= -W/2   =>   m1 m2 / r >= W/2   =>   r <= 2 m1 m2 / W = a.

The last inequality is program `a_bound_pair_has_a_short_separation` (`eps = T - m/r`,
`T >= 0`, `eps <= -W/(2n)` gives `r <= 2 m n / W = 2 m1 m2 / W`, with `m = m1+m2`,
`n = m1 m2/m`). QED, on the energy split and NOHIT.

The mechanism "a large radius forces `eps < 0`" is program
`the_far_potential_leaves_the_inner_energy_negative`: `E + 2B/R < -W/2` once `R > 4B/W`.
So for `R >= S0 := max(4B/W, ...)` the admissibility `r_p <= a` holds. This is the content
`p1-zero-speed-iff-gap-zero` isolated as Hypothesis A and the first attempt quoted from
H16(a); it is derived here from the energy, with no H16.

**Corollary A′ (the crossing data are in the compact family).** At `t_c` one has
`d <= r_p(t_c) <= a` and `n eps(t_c) <= -W/2`, so the pair energy is bounded away from `0`
and the pair is a compact elliptic family. The one part of the family not fixed by the
energy is the **spin floor** `|s(t_c)| >= sigma > 0` (note 16 section 1). Note 16 section 6
argues the pair spin is uniformly bounded below; that argument is H16 content and is left
to the H fleet. Note 15's `|h| <= H` gives the outer bound.

## 4. The terminal tail is unresolved, and H16(d) is not needed

Let `t_c` be the last time with `R_p = S1` (it exists: `R_p` is continuous, `R_p -> infinity`,
and `S1` is fixed). At `t_c`, `R = S1` and `R > S1` for `t > t_c`. By Lemma A and Corollary
A′, `r_p(t_c) <= a` for `S1 >= S0`, so note 15 keeps the exterior bounds on `[t_c, infinity)`:
`R >= S1`, `r_p <= a`, `-2K/R^2 <= R'' <= -K/(2R^2) < 0`. (Sections 4 and 5 then work in the
`K = 1` units of note 16, so the same bounds read `-2/R^2 <= R'' <= -1/(2R^2)`; the display
keeps `K` for the physical reading. `S0` is also taken large enough that `t_c >= T0`, which
is possible since `t_c -> infinity` as `S1 -> infinity`.)

**Lemma B (the tail speed is nonnegative).** `R'(t) >= 0` for all `t >= t_c`.

*Proof.* `R'' <= -K/(2R^2) < 0` on the tail, so `R'` is **strictly decreasing**. If
`R'(t1) < 0` for some `t1 >= t_c`, then `R'(t) <= R'(t1) < 0` for all `t >= t1`, so
`R(t) <= R(t1) + R'(t1)(t - t1) -> -infinity`, contradicting `R_p -> infinity` (and
`R >= 0`). Hence `R' >= 0`. QED, on note 15's upper bound.

Also `R'(t_c) > 0`: if `R'(t_c) < 0` then `R < S1` just after `t_c`; and if `R'(t_c) = 0`
then `R''(t_c) < 0` makes `R < S1` just after, both contradicting "`R > S1` for `t > t_c`".
So `t_c` is a genuine upward crossing.

**Lemma C (the fast quantity is nonpositive on the tail).** With `f = R'^2 - 4/R`, `f <= 0`
on `[t_c, infinity)`.

*Proof.* `f' = 2 R'(R'' + 2/R^2)`, and `R' >= 0` (Lemma B) with `R'' >= -2/R^2` gives
`f' >= 0`: `f` is nondecreasing (program `the_fast_quantity_is_nondecreasing_on_an_ascent`).
And `f -> 0` because `R' -> 0` and `4/R -> 0`. A nondecreasing function with limit `0` is
`<= 0`: if `f(t0) > 0` then `f >= f(t0) > 0` for `t >= t0`, so the limit is `>= f(t0) > 0`,
a contradiction. QED, on note 15's lower bound.

**Corollary B+C.** On `[t_c, infinity)`, `R' >= 0` and `R'^2 <= 4/R`: the tail is
**unresolved forever**, and it has `R_p -> infinity, R_p' -> 0` (the hypothesis).

**H16(d) is not needed, and its first two clauses do follow from the exterior bound.**
The theorem below takes `R_p -> infinity, R_p' -> 0` as a hypothesis, so it never uses
H16(d); that is why H16(d) drops out of the interface. Separately, the general statement —
*any* unresolved-forever shot has `R -> infinity, R' -> 0` — is a consequence of
`R'' <= -K/(2R^2) < 0` alone, by a boundedness step the written argument below does not
spell out: an unresolved shot has `R' >= 0`, so `R >= S` and the bound holds; if `R` were
bounded, `R <= R_max < infinity`, then `R'' <= -K/(2R_max^2) = -c0 < 0`, so
`R'(t) <= R'(0) - c0 t -> -infinity`, contradicting `R' >= 0`; hence `R -> infinity`, and `R'^2 <= 4/R` (an unresolved shot excludes a fast
escape, so this holds throughout) then gives `R' -> 0`. (Lemma B below is the special case for the actual
orbit, where `R_p -> infinity` is available directly; the boundedness step is what makes
the statement general.) H16(d)'s third clause `R'^2 >= 1/R` is a property of the critical
shot (note 16 section 2) and is used nowhere here.

Lemma B and Lemma C are the monotone arguments of the first attempt, minus its
"strictly decreasing to 0 is positive" sorry: `R' >= 0` is obtained by contradiction from
`R -> infinity` (indeed from `R >= 0`), and `f <= 0` from `f` nondecreasing with limit `0`,
both without that step.

## 5. The equivalence

**Theorem.** Assume note 15's exterior bounds, the critical-speed statement, and determinism.
Fix the bound pair `p`, `S1 >= S0`, and an orbit with `E < 0`, NOHIT, `R_p -> infinity`. Let
`t_c` be its last upward crossing of `R_p = S1` and `d_c` its data. Then

    R_p -> infinity and R_p' -> 0   <=>   g(t_c) = v*(d_c; S1) - R_p'(t_c) = 0.

*Proof.* (=>) Lemma A and Corollary A′ put `d_c` in the compact family: the energy gives
`d <= r_p(t_c) <= a` and `n eps(t_c) <= -W/2`, and the spin floor `|s(t_c)| >= sigma` is
carried by input 1 (note 16 section 6). Lemma B and Lemma C
make the tail unresolved forever from `t_c`, and it has `R_p -> infinity, R_p' -> 0` by
hypothesis. By determinism the tail is the shot of `d_c`, whose speed is `R_p'(t_c)`; the
critical-speed statement says the unique speed with `R -> infinity, R' -> 0` is
`v*(d_c; S1)`. So `R_p'(t_c) = v*(d_c; S1)` and `g(t_c) = 0`.

(<=) `g(t_c) = 0` means `R_p'(t_c) = v*(d_c; S1)`. The shot of `d_c` at speed `v*` has
`R -> infinity, R' -> 0` by the critical-speed statement; by determinism that shot is the
future orbit, so `R_p -> infinity` and `R_p' -> 0`. QED.

Normalization. Sections 4 and 5 use the `K = 1` units of note 16 (`K = GM = 1`), so
`f = R'^2 - 4/R` and the lower bound is `R'' >= -2/R^2`; in physical units these are
`f = R'^2 - 4K/R` and `R'' >= -2K/R^2`. Section 1 states the bounds in physical units with
`K` written out. Both forms are the same statement.

The scalar core `g = 0 iff v = v*` is program `the_gap_is_zero_exactly_at_the_critical_speed`
(the program checks the forward direction `v = v* => g = 0`; the converse is the same
algebra); the crossing speed range `R' <= 3/sqrt(S)` is program
`an_unresolved_crossing_speed_lies_in_the_family_range`.

**What this is and is not.** Hypothesis A's admissibility `r_p <= a` (and the energy part of
the compact family) is now a **consequence of `E < 0`, NOHIT and `R_p -> infinity`** (given
that `p` is the bound pair, J-F); the compact family's remaining piece is the spin floor of
input 1, which is not derived. H16(d)'s first two clauses are a consequence of the exterior
upper bound (section 4). The equivalence still
rests on the critical-speed statement (existence and uniqueness in note 16 sections 1 to 4,
a hand proof under review) and determinism. It is not proved from first principles. The
original "every outward crossing of every `S >= S0` has `g = 0`" stays false (an early turn
and re-entry, then a late zero-speed departure, has `g > 0` at the early crossing); the
theorem is about the **last** crossing, exactly the corrected (b′) of the parent leaf.

## 6. The exact interface to H16 and note 15

Three inputs, and nothing else:

1. **`note15_exterior_bounds`** — note 15's exterior bounds: `-2K/R^2 <= R'' <= -K/(2R^2)`,
   `|Y x V| <= H`, `r <= a` on a nearest-pair exterior stretch with `r <= a` at the start,
   and the compact family of note 16 section 1, including its uniform spin floor
   `|s| >= sigma > 0` (note 16 section 6; note 15 alone gives only the upper bound
   `s^2 < n A^2/W`). Used for: the strict concavity behind Lemma B, the lower
   bound behind Lemma C, and the compact family. Its scalar core
   (`R'' = h2/R^3 - g` with `0 <= h2 <= H2`, `(7/8)K/R^2 <= g <= (16/9)K/R^2`,
   `R >= 8 H2/(3K)`, giving both `R''` bounds) is program
   `the_kepler_data_give_the_exterior_acceleration_bounds`.
2. **`the_critical_speed_exists_and_is_unique`** — note 16 sections 1 to 4: exactly one
   speed `v*(d;S)` with `R -> infinity, R' -> 0`, and its defining behaviour. Used for BOTH
   directions. This is the genuinely global input; note 16 is a hand proof under review and
   is the H fleet's item.
3. **`determinism_of_the_shot`** — textbook ODE uniqueness.

Removed from the first attempt's interface: H16(a)'s section-6 clause (admissibility is
derived here), H16(d) (its first two clauses are derived here), H16(b)/(c) as separate items
(their content is inside item 2), and the monotone-convergence sorry.

## 7. Joins by reading (no program checks these)

* **J-A.** The energy split `n eps = E - (f/2)|Y'|^2 + m3(m1/rho1 + m2/rho2)` and the limit
  `n eps(t) -> E` for the bound pair, in Lemma A. The split is note 15 / P3 J-B; the limit
  uses `|Y'| -> 0` (from `R' -> 0` and `|h| <= H`) and `rho_i -> infinity` for the bound
  pair (note 15's "some pair stays near", `b4-a-admission-p3-limit-clearance-total` IV.1).
  Program checks only the algebraic consequence `r <= 2 m1 m2/W`.
* **J-B.** Lemma B: a single real-analysis step — `R' < 0` at a time with `R'' < 0` forever
  after forces `R -> -infinity`, contradicting `R -> infinity`. Shown here by hand; not
  checked as a trajectory by the program.
* **J-C.** Lemma C: a nondecreasing real function with limit `0` is `<= 0`. Shown by hand
  from monotonicity; the program checks only `f' = 2R'(R''+2/R^2) >= 0` on an ascent.
* **J-D.** The trichotomy turn / fast escape / unresolved, and that a fast escape and a
  turn are incompatible under the exterior bounds. The scalar bullets are programs
  (`a_fast_escape_keeps_a_positive_radial_speed`,
  `at_a_turning_point_the_fast_quantity_is_negative`,
  `a_shot_that_ever_descends_stops_growing`); that they cover every claim about the actual
  orbit is by reading the definitions, as in `r2-g5-p2-open-searches-halt-off-sigma` section 2.
* **J-E.** Determinism, and the identification of the actual tail with the shot of `d_c`
  (named sorry).
* **J-F.** That `p` is the bound pair at late times under `E < 0` and `R_p -> infinity`
  (`b4-a-admission-p3-limit-clearance-total`, correction 4). Read, not re-proved here.

## 8. Sources, and whether they were read

* `three_bodies/notes/15-b-excursion.md`: **read in full.** The exterior bounds, the energy
  split, the "some pair stays near" limit, and the spin-loss argument are its content.
* `three_bodies/notes/16-b-radial-graph.md`: **read in full**, sections 1 to 9. Sections 1
  to 4 (existence, uniqueness, the clock) are the critical-speed input; section 6 (uniform
  crossing family) and section 9 (Lipschitz) are **not** used here. Note 16 says it needs review.
* `b4-a-admission-p3-limit-clearance-total.md`: **read in full** (sections 0 to 6). Its
  J-B energy split, IV.1 (the bound pair on the tail) and correction 4 are used.
* `b4-a-admission-p3-limit-clearance-total.totum.py`: **read** (the `the_total_energy_forces_a_bound_inner_pair_on_the_tail` theorem).
* `r2-g5-p2-open-searches-halt-off-sigma.md`: **read in full.** Its H16(a+)/(c), the
  trichotomy of section 2, and "existence of `v*` is a consequence" (v) agree with sections
  4 and 5 here.
* `p2-equality-is-stable-manifold.md`: **read in full.** Its section 1 states H16 as used by
  the fleet; the external reading of H16(a) there matches note 16 section 2.
* `p1-zero-speed-iff-gap-zero.md` and `.totum.py`: **read in full.** The corrected (b′),
  Hypothesis A and join J6 are the objects handled here; the old leaf is not edited.
* `c3-p2-s2-l1-decidable-iff-computable-separation.md`: **read in full.** Its use of
  H16(a+), (c), J1, J3, J5 and the `v*` dovetail agrees with sections 5 and 6.
* `b4-p-parabolic-a1-hypothesis-a-from-h16.md` and `.totum.py` (the first attempt):
  **read in full.** Criticised in section 0; superseded.
* `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md`,
  `CORE-c3-p2.md`: **read** (P, S2 and p-parabolic sections).
* No external paper was read. No source is quoted. No float run is used.

## 9. Checks run

```
uv run totum three_bodies/leaves/b4-p-parabolic-a1-hypothesis-a-from-h16.totum.py
  -> not finished (13 theorems; resting 3 on sorry, 8 on assumptions)

uv run totum --sorries  ...same file...
  -> three named sorries, no error:
     note15_exterior_bounds
     the_critical_speed_exists_and_is_unique
     determinism_of_the_shot

uv run ruff check ...same file...        -> All checks passed!
uv run ruff format --check ...same file... -> 1 file already formatted
```

Counted: 13 theorems; 2 fully checked (`at_a_turning_point_the_fast_quantity_is_negative`,
`the_exterior_upper_bound_is_a_negative_acceleration`); 8 proved from their stated
hypotheses with `given(...)` (the scalar inequalities of sections 3 to 5); 3 named sorries
(the inputs of section 6). No false theorem was reported. `pytest` and
`general_theorem.totum.py --sorries` are not run here, deferred to the final judge as the
task says; the owned program itself is ruff-clean and formatted.

Two repair passes on these files. **First pass** (adversarial verification): four
interface/write-up defects were found and fixed, none in the checked algebra. (1) The spin
floor `|s| >= sigma` of note 16 section 6 was needed to apply the critical-speed statement
but was attributed to note 15, which gives only the upper bound `s^2 < n A^2/W`; it is now
stated explicitly as part of input 1 with the correct source. (2) The claim that H16(d) is
not independent had a written argument that used the hypothesis `R_p -> infinity`; section 4
gives the general boundedness argument, and notes that the theorem never uses H16(d) at all.
(3) Sections 4 and 5 were written in the `K = 1` units of note 16 while section 1 wrote `K`
out; a normalization note was added. (4) Existence of `v*` is a consequence of H16(a+) and
H16(c) (with connectedness), not H16(b); and `S0` is taken large enough that `t_c >= T0`.
**Second pass** (this round): (a) the owned program was made ruff-clean and formatted (import
block, the nested-`given` style combined into one `with`, and two long lines); (b) Lemma A's
proof had used `|Y'| -> 0`, which is not among Lemma A's stated hypotheses (it is available
only under the theorem's `R_p' -> 0`); the proof now uses the boundedness of `r_p` (the
content of "bound pair") and the nonnegativity of the outer kinetic term, so
`n eps <= E + far -> E < 0` without any outer-speed limit. The claim is unchanged and not
weakened. (c) Section 4 now says explicitly that an unresolved shot excludes a fast escape,
so `R'^2 <= 4/R` holds. (d) The program's gap docstring now states that it checks
`v = v* => g = 0` (the converse is the same algebra), matching section 5. The program was
rerun after every edit: unchanged (13 theorems, 3 sorries, no error). Markdown 400 lines
(<500).

## 10. What is left, and the honest status

1. **Note 16 sections 1 to 4 (the critical speed).** This is the only global input, and it
   is a hand proof under review. It is the H fleet's item; a second-agent sound check of
   note 16 would close the remaining dependency. Until then this leaf is `proved-conditional`
   and `strict_closed` is false.
2. **The spin floor.** The compact family of note 16 needs `|s| >= sigma > 0` at the
   crossing; the energy gives `d <= r <= a` and `n eps <= -W/2` but not the floor. Note 16
   section 6 argues it is uniform; that argument is used only through item 1 and is not
   re-proved here.
3. **Determinism.** Textbook ODE uniqueness; named sorry.
4. **The pair.** The equivalence is false for a pair containing the escaping body, as
   `p1-zero-speed-iff-gap-zero` and the first attempt both say; the corrected statement is
   for the bound pair, forced at late times by `E < 0` and a zero-speed escape (`R_p' -> 0`).

Not claimed: a proof of H16, a proof of note 15, or any decision of a rational start.
