# h7-shared-5-h-j-ivt-a1: a continuous advance of spread at least `pi` attains a quarter turn

Shared join **H-J-IVT** of the H cluster, independent attempt **1/3** (a1). Exact statement, as
the task gives it:

    A is continuous in e, and an advance spread of length >= c0/p^3 >= 2 pi > pi > 0;
    hence some point has A = pi/2 + k pi, so A mod pi attains a quarter turn.

The consumer is
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
section 4, the sentence "Since `A` is continuous in `e` (the slow data), `A mod pi` covers all of
`[0, pi)` and attains `pi/2`."

Program: [h7-shared-5-h-j-ivt-a1.chem.py](h7-shared-5-h-j-ivt-a1.chem.py).
`uv run chemlean` on it: `ok (7 theorems; resting 5 on assumptions)`, exit 0.
`uv run chemlean --sorries`: the same line, no sorry listed, exit 0.
`uv run ruff check` and `uv run ruff format --check`: both clean.

**Status: proved-conditional; not strictly closed.** The implication is a theorem with a complete
proof in section A: a real function continuous on a closed interval whose spread is at least `pi`
attains every residue modulo `pi`, in particular a quarter turn. What is *not* proved here are
the two hypotheses of the exact statement, because they are **hypotheses**: continuity of the
advance `A` in `e` (analysis base B2, continuous dependence of the flow), and the spread
`c0/p^3 >= 2 pi` (the consumer's J-KEPLER together with the band attainment J-ATTAIN). The
spread is **not** re-derived from the eccentricity constraint; that would repeat the known
error described in section 0. Strict closure is barred by the standard-analysis base (section E)
and by the missing independent second-agent check, exactly as for
[h6-shared-join-19-h-t-continuity](h6-shared-join-19-h-t-continuity.md) and
[h7-shared-4-h-j-exponent-a3](h7-shared-4-h-j-exponent-a3.md).

**Joins made by reading, at the top.** (i) The consumer's J-KEPLER: the outer-Kepler limit of
note 183 (1) and the ellipse integral give `A = (2 pi/(p^3 sqrt K))(1-e^2)^(-3/2)(1+O(p^2))`;
this leaf uses it only as the source of the spread hypothesis, and does not re-derive it.
(ii) J-ATTAIN of [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md): on the band the
eccentricity actually realizes an interval whose `(1-e^2)^(-3/2)` spread is at least `c(d)`; the
constraint `d <= e <= 1-d` alone does not give this. (iii) The standard-analysis base B0, B1, B2,
B4 of section E, which is stated and used, not read from any tree file. The IVT rule itself uses
no read join.

## 0. What this attempt corrects from the previous one

I read the previous attempt,
[h6-shared-join-35-h-j-ivt](h6-shared-join-35-h-j-ivt.md), in full, with its program. Its IVT
proof (its section A) is correct. Two things around it are not, and this attempt avoids them.

1. **It derived the spread from the window, which is not established.** Its section C.1 says: "as
   `b` runs over the fixed interval `[b0,b1]`, `e` runs over a fixed interval
   `I_e = [e_-,e_+]`". That presumes the band realizes every `b` in the window. But
   [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md) section 3 shows the listed sources
   supply only the constraint `d <= e <= 1-d`, not its attainment; the realized spread could be
   zero as far as containment alone says. That gap is named **J-ATTAIN** there. This leaf
   therefore keeps the spread as the hypothesis the task's exact statement supplies (H-SPREAD in
   section B) and does not pretend to prove it. The IVT rule is proved *given* the spread.
2. **It reported `proved` while treating continuity as derived.** Its section C.2 derives
   continuity from the flow's `C^1` dependence on initial data. That is a standard analysis fact,
   not a chemlean check and not a statement of this tree. Here continuity is hypothesis H-CONT
   (section B.1), supported by note 183 section 1's "smooth dependence through one revolution"
   and by B2, but explicitly not machine-checked.

A third, cosmetic correction: any displayed `c(d)` must be the **positive** difference
`f(1-d) - f(d)` with `f(e) = (1-e^2)^(-3/2)`, because `f` is strictly increasing; the ordering in
the task statement is wrong (the sibling [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md)
section 0 and [h6-shared-join-34-h-j-spread](h6-shared-join-34-h-j-spread.md) section 0 make the
same correction). This leaf needs only `c0 > 0`, so the correction changes no conclusion, but the
positive form is the one that makes the spread a lower bound.

## 1. The shared statement

**SJ-IVT.** Let `u < v` be real and `A : [u,v] -> R` continuous. Suppose

    A(x_1) - A(x_0) >= L      for some   x_0, x_1 in [u,v]   and some   L >= pi > 0.

Then for every real `r` there are `x` in `[u,v]` and an integer `k` with

    A(x) = r + k pi .

In particular, with `r = pi/2`, some point has advance `pi/2 + k pi`: a quarter turn modulo `pi`.
If `A(x_0) > A(x_1)`, interchange `x_0` and `x_1`; the conclusion is unchanged.

**Range form.** If `A` is continuous on the closed interval `[u,v]` and
`range A := sup A - inf A >= L >= pi`, then SJ-IVT applies. Continuous `A` on a compact interval
attains its maximum at some `x_1` and its minimum at some `x_0` (extreme value theorem, B4), so
`A(x_1) - A(x_0) = range A >= L`. The consumer's word "spread" is this range; the two-point form
is the form actually proved, and B4 recovers the range form.

**What the rule does not claim.** Nothing about the sign of `A(x_1)-A(x_0)`, nothing outside
`[u,v]`, and nothing about uniqueness: an interval of length at least `pi` contains a
representative of every residue class, but possibly several. It does not prove continuity and it
does not prove the spread; those are the two inputs.

## 2. Consumer and the exact place

The task lists one consumer.

* **h4-k4-cnew-physical-per-circuit-impossible**. **Read in full this pass** (500 lines) and its
  program read for the two quarter-turn theorems and the `@main` report. The relevant passages:
  * section 1, part (iii): "On the band there is a slow point with `s = 0` and `A` a quarter
    turn, and there the both-signs conclusion holds from the slow drift at the saddle alone";
  * section 4, lines 235 to 256: `A = 2 pi/(p^3 sqrt(K) (1-e^2)^(3/2)) (1+O(p^2))` from
    J-KEPLER, `range(A) >= (2 pi/(p^3 sqrt(K))) c(d)(1-o(1)) = Theta(p^-3) >> pi`, and then the
    sentence "Since `A` is continuous in `e` (the slow data), `A mod pi` covers all of `[0,pi)`
    and attains `pi/2`." That sentence is the join closed here;
  * section 5, the saddle: `s = X Y1 = 0`, `phi in pi Z`, `v = 0`, `D0 v* = O(p^3)`.

The consumer's symbols are SJ-IVT's: its `A` is the circuit advance `lam_1 - lam_0`; its `e` is
`|A_ecc|` with `A_ecc = X f + Y1 g`; its band is `B(d,V)` of
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1; its `s` is `X Y1`; its slow field (5) is
`phi' = v`, `v' = Lambda X Y1`. The identification of note 183's eccentricity vector `A` with the
consumer's `e` is a renaming, not a step. No consumer statement is changed, no hypothesis is
added, no case is dropped: the join upgrades a read sentence into a proved implication.

## 3. Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full** this pass, all sections, the source list, the joins list and the checks. Its
  program: **read** the docstring, the theorem
  `the_kepler_period_spread_makes_the_advance_spread_exceed_pi` and the quarter-turn theorem
  `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing`.
* [h6-shared-join-35-h-j-ivt](h6-shared-join-35-h-j-ivt.md) and its program: **read in full**
  this pass. The previous attempt; section 0 records what this one corrects.
* [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md), sections 0, 3 and 4: **read**. The
  containment-versus-attainment distinction (J-ATTAIN) and the positive ordering of `c(d)`.
* [h6-shared-join-34-h-j-spread](h6-shared-join-34-h-j-spread.md), sections 0, "The shared
  statement" (E1), (E2), (S), "Consumers" and section D: **read**. The endpoint difference and
  the sign correction; its H-BAND is the attainment premise this leaf keeps explicit.
* [h6-shared-join-19-h-t-continuity](h6-shared-join-19-h-t-continuity.md), header and analysis
  base F: **read**, for the convention that a continuity shared join rests on a stated analytic
  base and is not strictly closed.
* [Note 183](../notes/183-b-polar-torque.md), sections 1 and 2: **read**. Section 1: the compact
  band, `0 < |A| < 1`, the normal form (1) and "Smooth dependence through one revolution"; "in
  time `p^3` times physical time the slow equations ... their limit is the outer Kepler
  equation". Section 2: the frame, `A = X f + Y1 g`, `phi = arg(X + i Y1)`, `W`, the section
  `theta = 0 mod 2 pi`, and the slow field (5) `phi' = v`, `v' = Lambda X Y1` with `Lambda > 0`.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md), section 1: **read** the domain `B(d,V)`, its
  `d <= |A| <= 1-d` and `|v_new| <= V` constraints, and its status `reduced`.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule and the second-agent requirement.
* Chemlean's [language specification](../../../chemlean/docs/specs/language.md): **read**, to
  confirm that the checker has no continuity, completeness or real-interval rule, so the IVT
  cannot be machine-checked and only exact ordered-field arithmetic can be checked.
* No outside paper or textbook is quoted. The IVT, the ceiling step and the extreme value step
  are proved or stated in sections A and E. No float run.

## 4. The IVT rule (the proof)

### 4.1 The sign-change lemma

**Lemma A.1.** Let `F : [u,v] -> R` be continuous and `F(u) <= 0 <= F(v)`. Then some `x` in
`[u,v]` has `F(x) = 0`. The same holds with the signs reversed.

*Proof.* If `F(u) = 0` or `F(v) = 0`, done. Assume `F(u) < 0 < F(v)`. Put

    S = { x in [u,v] : F(x) < 0 }.

`S` is nonempty (`u` is in it) and bounded above (`v`), so `x_* := sup S` exists in `[u,v]` by
the least-upper-bound property (B0). There is a sequence `s_n` in `S` with `s_n -> x_*`; each
`F(s_n) < 0`, so sequential continuity (B3) gives `F(x_*) <= 0`. If `x_* = v` then
`F(x_*) = F(v) > 0`, a contradiction, so `x_* < v`. Take a sequence `t_n` with
`x_* < t_n <= v` and `t_n -> x_*`. Each `t_n` exceeds `sup S`, so `t_n` is not in `S`, hence
`F(t_n) >= 0`; continuity gives `F(x_*) >= 0`. Therefore `F(x_*) = 0`. For the reversed signs
apply the result to `-F`. `[]`

This is the only place completeness of `R` is used. No derivative, no mean value theorem, and no
connectedness of an image is assumed.

### 4.2 Every residue is attained

**Lemma A.2 (SJ-IVT).** Let `A : [u,v] -> R` be continuous and `A(x_1) - A(x_0) >= L >= pi > 0`
for some `x_0, x_1` in `[u,v]`. Then for every real `r` there are `x` in `[u,v]` and an integer
`k` with `A(x) = r + k pi`.

*Proof.* Interchanging `x_0, x_1` if needed, write `a = A(x_0) <= b = A(x_1)`, so `b - a >= L`.
Fix `r`. By the ceiling property of the integers (B1) applied to `c = (a-r)/pi`, there is an
integer `k` with

    k - 1 < (a - r)/pi <= k .

Multiplying by `pi > 0`,

    (k - 1) pi < a - r <= k pi ,     i.e.     r + (k-1) pi < a <= r + k pi .

Put `t = r + k pi`. The right inequality gives `a <= t`. The strict left inequality gives
`t = r + k pi < a + pi <= a + L <= b`. Hence `t` lies in `[a,b]`. Apply Lemma A.1 to
`F = A - t` on `[x_0,x_1]`: `F(x_0) = a - t <= 0 <= b - t = F(x_1)`, so some `x` has
`A(x) = t = r + k pi`. `[]`

Taking `r = pi/2` gives a quarter turn. Since `r` is arbitrary, `A mod pi` is onto `[0,pi)`,
which is the consumer's stronger sentence "covers all of `[0,pi)`".

### 4.3 The arithmetic the proof feeds on

Three ordered-field facts, checked by the program:

* **Spread.** From `c0 > 0`, `p > 0`, `PI > 3` and `p^3 (2 PI) <= c0`, the spread `c0/p^3` is at
  least `2 PI` and at least `PI`, and positive
  (`the_spread_exceeds_two_pi_and_pi`); and `2 PI > PI > 0`
  (`two_pi_exceeds_pi_and_pi_is_positive`).
* **Ceiling placement.** `(k-1) PI < a - r <= k PI` and `PI > 0` give
  `a <= r + k PI < a + PI` (`the_ceiling_choice_places_the_target`), the multiplication form of
  the ceiling step in A.2.
* **Interval placement.** `a <= t`, `t < a + PI`, `a + PI <= b` give `a <= t < b`
  (`the_target_lies_inside_the_spread`): the target lies strictly between the two values of `A`,
  which is exactly what A.1 consumes. Consecutive targets are `PI` apart
  (`consecutive_residue_targets_are_pi_apart`), so every window of length `PI` meets each residue.
* **Quarter-turn value.** At `A = PI/2 + k PI`, `cos(2A) = -1`, spot-checked at exact rational
  turns with `turn` (`a_quarter_turn_advance_has_double_cosine_minus_one`). The identity for every
  integer `k` is the addition formula for the exponential; the consumer's section 3 already
  proves the downstream sign consequence.

## 5. The instance on the band

### 5.1 H-CONT: the advance is continuous in `e`

The advance between consecutive sections is `A = lam_1 - lam_0 = int_0^T n(z(s)) ds`, where `T`
is the return time to the transverse section `theta = 0 mod 2 pi` and `z` the true orbit. In the
coordinates of note 183 (1) the normal form is a finite composition of time-one maps of smooth
generators on a fixed tube; note 183 section 1 states "Smooth dependence through one revolution".
By the analysis base B2 (a `C^1` flow depends continuously on its initial point; the return time
and return map of a transverse section with a positive transversality margin are continuous),
`T` and `A` are continuous on the compact band. Restricting to a segment on which
`e = |A_ecc|` runs over a closed interval at fixed remaining slow entries, the composite
`e |-> A(e)` is continuous. This is hypothesis **H-CONT**; it is stated, not proved, and its
source is B2 plus note 183 section 1.

### 5.2 H-SPREAD: the spread is at least `c0/p^3`

Hypothesis **H-SPREAD**: on the segment of 5.1 the advance's spread satisfies

    spread(A) >= c0 / p^3 ,      p^3 (2 pi) <= c0 ,      c0 > 0 .                        (5.1)

This is exactly the task's hypothesis. Where it comes from in the consumer: J-KEPLER gives
`A(e) = C_p f(e)(1 + eta(e))`, `C_p = 2 pi/(p^3 sqrt K)`, `f(e) = (1-e^2)^(-3/2)`,
`|eta| = o(1)`; `f` is strictly increasing on `[d,1-d]`. If the band realizes eccentricities
`e_- < e_+` whose `f`-spread is a fixed positive number `f(e_+) - f(e_-) >= c0'`, then the endpoint
difference of `A` is at least `C_p c0' (1-o(1))`, and `p` small makes this `>= c0/p^3 >= 2 pi`.
The existence of such a realized subinterval is **J-ATTAIN** of
[h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md) section 3. The constraint
`d <= e <= 1-d` does **not** supply it: for a subinterval `[e_-,e_+]` of the window,
`f(e_+) - f(e_-) <= f(1-d) - f(d) = c(d)`, so the window value `c(d)` is an **upper** bound on
the realized spread, not a lower bound, and containment alone permits a band on which `e` is
constant (zero spread). **This leaf does not prove J-ATTAIN and does not derive the spread from
containment.** It takes (5.1) as the statement's hypothesis, as the task does; the consumer still
owes J-ATTAIN.

### 5.3 The quarter turn

Apply SJ-IVT (Lemma A.2) on the closed segment of 5.1, with `[u,v]` the eccentricity interval,
`A` the continuous advance of 5.1, `L = c0/p^3 >= 2 pi > pi` from (5.1) and section 4.3, and
`r = pi/2`. There is a point `e_*` of the segment and an integer `k` with

    A(e_*) = pi/2 + k pi .                                                              (5.2)

This is the consumer's "`A mod pi` covers all of `[0,pi)` and attains `pi/2`", with no step
hidden: continuity is H-CONT, the spread is H-SPREAD, and the passage from those to (5.2) is
Lemma A.2 plus the exact arithmetic of section 4.3.

## 6. The saddle point

The consumer applies (5.2) at a point with `s = X Y1 = 0` and `phi in pi Z`, the saddle of the
slow field (5). On the segment of 5.1 fix the direction `phi_0 = 0`, i.e. `Y1 = 0` and
`X = e > 0`. At the quarter-turn point `e_*`:

    s = X Y1 = 0 ,     phi = arg(X + i Y1) = 0 in pi Z ,     v = 0 (fixed on the segment).

The slow field (5) `phi' = v`, `v' = Lambda X Y1` then has `phi' = 0` and `v' = 0`: this is its
fixed point, the saddle of the consumer's section 5, where `D0 v* = O(p^3)` by note 183 (5). The
choice of direction `phi_0 = 0` is free; it makes `Y1 = 0` identically, so `s = 0` at every point
of the segment, in particular at `e_*`. Nothing in this step uses the dynamics beyond the
definition `s = X Y1` and `phi = arg(X + i Y1)`.

## 7. What is covered, and what is not claimed

**Covered.** The consumer's section 4 sentence is now a proved implication: a continuous advance
on a closed interval with spread at least `2 pi > pi` attains a quarter turn (Lemma A.2, section
4), and at `phi = 0` the attained point is the slow-field saddle with `s = 0` (section 6). The
instance matches the consumer's symbols exactly: its advance `A`, its `e = |A_ecc|`, its band
`B(d,V)`, its `s = X Y1`, its slow field (5). No consumer claim is weakened.

**Not claimed.**

1. **H-CONT is not proved.** Continuity of `A` in `e` is B2 plus note 183 section 1's smooth
   dependence. Chemlean cannot check it.
2. **H-SPREAD is not proved.** It rests on the consumer's J-KEPLER and on **J-ATTAIN**, which
   [h7-shared-3-h-j-band-a3](h7-shared-3-h-j-band-a3.md) records as open. In particular this leaf
   does **not** infer the spread from `d <= e <= 1-d`; that inference is the error of the previous
   attempt (section 0).
3. **This is not strict closure.** The analysis base (section E) is not machine-checkable, and no
   independent second agent has re-read this leaf. By [H-CLOSURE](H-CLOSURE.md) that is the
   remaining bar, as for every sibling shared-join leaf.
4. Nothing is claimed about the number of quarter-turn points, about `A` outside the segment, or
   about the sign of the spread.

## 8. Analysis base

* **B0.** Every nonempty subset of `R` bounded above has a least upper bound. Used in A.1.
* **B1.** For every real `c` there is a unique integer `k` with `k - 1 < c <= k` (the ceiling
  property), and `pi > 0`. Used in A.2 for the target `t = r + k pi`.
* **B2.** A `C^1` vector field on an open set has a `C^1` local flow that depends continuously on
  the initial point and the time; the return time and return map of a transverse section are
  continuous on a compact set of initial data with a positive transversality margin. Used for
  H-CONT in 5.1.
* **B3.** Sequential continuity: a continuous `F` maps a convergent sequence to a convergent
  sequence with the limit `F` of the limit. Used in A.1.
* **B4.** Extreme value theorem: a continuous real function on a nonempty compact interval attains
  its maximum and minimum. Used only to pass from the range form to the two-point form of SJ-IVT.

None of B0 to B4 is a statement of this tree; each is standard analysis. They are stated so the
bar to strict closure is visible and not hidden. The IVT rule itself introduces no read join:
B0, B1, B3 and B4 are the proof's own base, and B2 is owed only by the continuity hypothesis
H-CONT.

## 9. Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
uv run chemlean three_bodies/leaves/h7-shared-5-h-j-ivt-a1.chem.py
# ok (7 theorems; resting 5 on assumptions), exit 0
uv run chemlean --sorries three_bodies/leaves/h7-shared-5-h-j-ivt-a1.chem.py
# ok (7 theorems; resting 5 on assumptions), exit 0; no sorry listed
uv run ruff check three_bodies/leaves/h7-shared-5-h-j-ivt-a1.chem.py
# All checks passed!, exit 0
uv run ruff format --check three_bodies/leaves/h7-shared-5-h-j-ivt-a1.chem.py
# 1 file already formatted, exit 0
```

The five "resting on assumptions" are the `with given` proofs of the scalar facts; none is a
`sorry`, and no theorem rests on a sorry. The full pytest suite and
`general_theorem.chem.py --sorries` were not run: this leaf imports nothing and edits no file
that program imports. Only the two owned files were written; no other file was edited, and
nothing was committed.
