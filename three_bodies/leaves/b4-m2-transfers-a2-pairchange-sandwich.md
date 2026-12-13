# b4-m2-transfers-a2-pairchange-sandwich: the indexed pair-change sandwich, and K3's two
# directions, switch included

Group `m2-transfers`. Residual ids **m2-transfers-r38** (the pair-change sandwich with turn indices
and `B_min`/`B_max`) and **m2-transfers-r37** (K3 margin-iff-diameter, including the switch
end-state). Kind: integration. Program:
[b4-m2-transfers-a2-pairchange-sandwich.chem.py](b4-m2-transfers-a2-pairchange-sandwich.chem.py)
(run `uv run chemlean FILE` and `--sorries`).

**Status: proved-conditional.** The program is **sorry-free**: 36 theorems, 29 resting on the stated
`given`s, 7 closed identities; `--sorries` lists nothing. This is the change from the first version
of this leaf, which took the pointwise far-turn sandwich `(275/686, 345/343)` from the sibling
`b4-m2-transfers-uniform-turn-sandwich` and so inherited its two calculus `sorry`s. Here the
pointwise sandwich is derived on the spot, in two independent forms.

* **Elementary, no Taylor and no mean value.** At a far turn `R >= 8 r`, the exact radial equation and
  the direct force bound `-Y.F_k <= B_k R/(R-r)^2` give `(104/441) B_k <= u R <= (8/7) B_k`. Both
  sides are the triangle inequality and Cauchy-Schwarz on the exact force; no Taylor, no mean value.
  This form uses no external leaf. It is not calculus-free: it still rests on the hand joins
  `J-split` (the Jacobi energy split, not machine-checked here) and `J-rad` (differentiating
  `R^2 = Y.Y` twice).
* **Sharp, the stated constants.** The sharper `(275/686) B_k <= u R <= (345/343) B_k` needs two
  textbook facts of real analysis, hand-proved in section 3: the integral remainder of Taylor's
  formula (the tide bound) and the mean-value inequality for a vector field (the outer-acceleration
  push bound). Chemlean, an exact real-algebraic prover, has no rule for either, so they enter the
  program as the explicit `given`s of `A4` and `A5`, never as a `sorry`; every algebraic step around
  them is checked (`A1` to `A6`, `D3`, `D4`, `S1` to `S5`).

The indexing (three-valued `B_n`, `c B_min <= u_n R_n <= C B_max` for any `c, C > 0`) and K3's two
directions with the switch exclusion are elementary and self-contained. An independent soundness
check has run and found no mathematical error. What remains conditional is: the Newtonian model (an
assumption, section 2), the two hand-proved calculus facts `C1`/`C2` (section 3, which chemlean cannot
machine-check), and the node hypotheses RETURN and H (section 6). `strict_closed` is **false**.

## 1. Sources, and whether they were read

| Source | Status |
| --- | --- |
| `three_bodies/leaves/c2-m1-a1-margin-iff-bounded-apocentres.md` / `.chem.py` | **read in full.** Its pointwise sandwich and its pair-change extension remark (`B_n` takes at most three values) are re-derived here, and its dependence on the sibling is removed. Its three sorries are textbook; the spectral-theorem one is replaced by a polynomial identity (`A1` to `A3`). |
| `three_bodies/leaves/r2-g4-ledger-K3-margin-from-diameter-bound.md` | **read in full.** Directions A and B, join 3 (the kink, left to M2), join 4, and the section `S1 = 8P/e`. Its claim A gives `104/441`; its claim B gives `R <= P/e + B_max/u*`. |
| `three_bodies/leaves/b4-m2-transfers-uniform-turn-sandwich.md` / `.chem.py` | **read in full.** Its two calculus `sorry`s and its apocentre/spin routes; its Hessian algebra is re-derived as `A1` to `A3`, its far constants as `D3`, `D4`. Its pointwise sandwich is **not** taken as input (unlike the first version of this leaf). |
| `three_bodies/leaves/b4-m2-transfers-section-and-kink-repair.md` / `.chem.py` | **read in full.** It closes the same kink at the larger section `max(S1, 6b0, 2b0/delta)` with a `delta`-section and the Jacobi-radius strictness `R_{k'} > R_i, R_j`. Section 5.2 below shows `delta` is unnecessary for K3's literal `R`; the `delta` is needed only to identify `R` with `max_k R_k`. |
| `three_bodies/leaves/m2-turn-margin-formula.md` | **read in full.** Formula F, the tide bound T1, and the size/margin conversion. |
| `three_bodies/leaves/B-NONH-AUDIT.md`, group 7 (`m2-transfers`) | **read.** Fixes the ids r37, r38 and records that `c2-m1-a1`'s pair-change extension is "an unclaimed remark". |
| `three_bodies/leaves/CORE-c2-m1.md`, section 2 | **read.** Confirms the sandwich form and that nothing reaches a rational start. |
| `LEAF_B.md` (the tree; nodes M, R, M2; `u`, turns, `S1`) | **read** (the M/R/M2 rows and the B→encounter section). |
| `three_bodies/leaves/README.md`, `CONTINUE.md` | **read in full.** |
| `three_bodies/leaves/ROUND2.md` | **consulted** (grep) for the residual ids r37, r38. No claim rests on it. |
| Notes 107, 41, 89, 183, 184 | **quoted, not read.** Nothing here rests on them. |
| GMPS (arXiv:2207.14351), Chazy classes, Sitnikov | **quoted, not read.** Orientation only; nothing rests on them. |
| Taylor's formula, the mean-value inequality, the Hessian of `1/abs(z)` | textbook, recalled. The first two are hand-proved in section 3; the Hessian algebra is checked by `A1` to `A3`. |

## 2. The model, the exact formula, and the hand joins

Checks by program are named; every other step is a hand proof in this file, not a quoted claim.

**J-model.** Newton's law for three point masses, `m_1, m_2, m_3 > 0`, `G > 0`; the energy in the
centre-of-mass frame. This is the standing physical assumption of the whole tree; the program takes
it only through the algebra of `J-split`, `J-rad`, `J-acc`.

Let the nearest pair at a far turn be `{i, j}` and the far (third) body be `k`. With `M_p = m_i+m_j`,
`M = M_p + m_k`:

    q = x_j - x_i,  r = |q|,   c = (m_i x_i + m_j x_j)/M_p,   Y = x_k - c,   R = |Y|,
    n = m_i m_j / M_p,  f = m_k M_p / M,   alpha = m_j/M_p,  beta = m_i/M_p,  B_k = G m_k M_p,
    d_i = |x_k - x_i|,  d_j = |x_k - x_j|,  w = B_k / R,  Phi = G m_k (m_i/d_i + m_j/d_j),
    motion = (f/2) |Y'|^2,  u = E_pair(i,j) - E,  h = |Y x Y'|.

**J-def.** A **turn** of `k` is an apocentre of the far body: `R' = 0`, `R'' <= 0`, as in `LEAF_B.md`
and K6. `u` is the margin of `LEAF_B.md`.

**J-split (formula F, exact, all times).** Positions give `x_i = c - alpha q`, `x_j = c + beta q`,
`x_k - x_i = Y + alpha q = D1`, `x_k - x_j = Y - beta q = D2`. Jacobi coordinates split the kinetic
energy as `(n/2)|q'|^2 + (f/2)|Y'|^2` (the sibling checks the polynomial identity; the same identity
is standard), so

    E = E_pair + motion - Phi,        hence        u = Phi - motion.        (F)

With `tide = G m_k (m_i/d_i + m_j/d_j - M_p/R) = Phi - w` this is `u = w - motion + tide`.

**J-rad.** `R^2 = Y.Y` gives `R R' = Y.Y'` and, differentiating again, `R'^2 + R R'' = |Y'|^2 + Y.Y''`.
At a turn `R' = 0`, so `Y` is perpendicular to `Y'`, `h = R |Y'|`, and

    R R'' = |Y'|^2 + Y.Y''.                                                   (rad)

**J-acc.** The pair centre obeys `c'' = -F_k/M_p` (the internal forces cancel; the only force on the
pair is `-F_k` by Newton's third law) and `x_k'' = F_k/m_k`, so `Y'' = x_k'' - c'' = F_k/f`, where

    F_k = -G m_k [ m_i D1/d_i^3 + m_j D2/d_j^3 ].
    (F_k is the force on the far body from the two inner bodies.)

**J-force (Cauchy-Schwarz on the exact force, elementary).** `Y.D1 <= |Y| |D1| = R d_i` and similarly
for `D2`, and `d_i, d_j >= R - r`, so

    -Y.F_k = G m_k R [ m_i/d_i^2 + m_j/d_j^2 ] <= B_k R/(R-r)^2.             (force)

**J-tri.** `|Y + s q| >= R - |s| r` for `|s| <= 1` (triangle inequality), so `R - r <= d_i, d_j`, and
`d_i, d_j <= R + r`; and in a triangle the largest side is at most the sum of the other two.

**J-hyp (the turn hypotheses, derived).** The turn hypothesis is `R >= 8 r`. It is **not** quoted from
`fact_what_is_left` here; it follows from the section. Let `Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3`,
`W = -E > 0`, `b0 = Sigma/W`, `S1 = 8 b0`. By `J-gap` below the smallest gap obeys `g <= b0`, and the
pair is the nearest, so `r = g <= b0 = S1/8 < R/8` at any time with `R > S1`. Hence `R >= 8 r` at
every far turn (a turn with `R > S1`). The sharp apocentre route needs no further hypothesis (it uses
only `R'' <= 0` and `R >= 8 r`).

**J-gap (energy bound).** `K >= 0` and `E = -W` give `U = W + K >= W`; `U <= Sigma/g`; so
`g <= Sigma/W = b0`. Checked: `K2`. (K3 Lemma 4.2 / B1.)

**J-CS / J-Hess.** The Cauchy-Schwarz fact `(z.v)^2 <= |z|^2 |v|^2` is the Lagrange sum of squares
`A1`. The Hessian `Hess(1/|z|) = (3 z z^T - |z|^2 I)/|z|^5` has `|H(z) v| <= 2 |v| / |z|^3`: the
expansion `A2` and the bound `A3`, with no spectral theorem.

**J-smooth.** Under NOHIT there is no collision, so each `R_k` is analytic where it is the far
radius; an interior local maximum of a smooth function has `R' = 0`, `R'' <= 0`.

**J-cont.** A strict inequality between finitely many continuous gaps persists on a neighbourhood.

**J-seq.** The step from pointwise inequalities to `sup`, `inf`, `liminf`, `limsup` of the turn
sequence, including the empty and finite sequences (section 4.3).

**J-ret.** RETURN: every connected component of `{t : R(t) > S1}` is bounded, so `R` turns. A
hypothesis (node R), not proved here.

**J-H.** A diameter bound `D <= D_max` at the far turns, i.e. H. A hypothesis, not proved here.

## 3. The two calculus facts, hand-proved

No `sorry`; these are the only real-analysis inputs of the sharp route.

**C1 (Taylor's integral remainder).** For `f` of class `C^2` on `[0,1]`,
`f(1) - f(0) - f'(0) = int_0^1 (1-s) f''(s) ds`, so `|f(1) - f(0) - f'(0)| <= (1/2) sup |f''|`.

*Proof.* `f(1) - f(0) = int_0^1 f'(s) ds`. Integrate by parts: `int_0^1 f'(s) ds =
[s f'(s)]_0^1 - int_0^1 s f''(s) ds = f'(1) - int_0^1 s f''(s) ds`. Subtract `f'(0) = int_0^1 f''(s)ds`
(again the fundamental theorem): `f(1)-f(0)-f'(0) = int_0^1 (1-s) f''(s) ds`. Taking absolute values,
`|int_0^1 (1-s) f''(s) ds| <= sup|f''| int_0^1 (1-s) ds = sup|f''|/2`. `[]`

**C2 (vector mean-value inequality).** For `F` of class `C^1` on the segment `[Y, Y+v]`,
`F(Y+v) - F(Y) = int_0^1 DF(Y+sv) v ds`, so `|F(Y+v) - F(Y)| <= |v| sup_seg ||DF||`.

*Proof.* `H(s) = F(Y + s v)` is `C^1` with `H'(s) = DF(Y + s v) v`; the fundamental theorem of
calculus gives `H(1) - H(0) = int_0^1 H'(s) ds`. Take norms and bound the operator norm of `DF` on
the segment. `[]`

**The Hessian step.** `DF` for `F(z) = z/|z|^3` is `-Hess(1/|z|)`, with norm at most `2/|z|^3 <= 2K`
on the segment, `K = 1/(R - rho r)^3`, `rho = max(alpha, beta) <= 1` (`A3`). `C1` bounds the tide
remainders, `C2` the outer-acceleration difference. Everything between them is checked.

## 4. Part 1: the indexed pair-change sandwich (r38)

Fix a far turn. The far body is `k`, its pair the other two, `B_k = G m_k M_p`.

### 4.1 The elementary pointwise sandwich (no calculus)

The pull lower bound. `d_i, d_j <= R + r <= 9R/8`, so `1/d_i, 1/d_j >= 8/(9R)` and

    Phi = G m_k (m_i/d_i + m_j/d_j) >= (8/9) G m_k M_p / R = (8/9) w.       (pull)
    Checked: P2.

The motion upper bound. At a turn `R'' <= 0`, so (`rad`, `J-acc`) `|Y'|^2 <= -Y.Y'' = -Y.F_k/f`, and
by (`force`) `-Y.F_k <= B_k R/(R-r)^2 <= (64/49) B_k/R` (as `R - r >= 7R/8`). Hence
`|Y'|^2 <= 64 B_k/(49 R f)` and

    motion = (f/2)|Y'|^2 <= 32 B_k/(49 R) = (32/49) w.                      (push-direct)
    Checked: P3.

Sandwich. `u = Phi - motion` (`F`), so by (`pull`) and (`push-direct`)

    u >= (8/9 - 32/49) w = (104/441) w,        u <= Phi <= B_k/(R-r) <= (8/7) w.
    Checked: P4, P5, P6.                                                       (E)

(The upper side is `motion >= 0` and `d_i, d_j >= R - r`. No Taylor appears anywhere in (E).)

### 4.2 The sharp pointwise sandwich (the stated constants)

Split `Y'' = -G M Y/|Y|^3 + a_tide` (the outer Keplerian monopole plus the tide acceleration). Then
`Y.Y'' = -G M/R + Y.a_tide`, so (`rad`) at a turn gives `|Y'|^2 <= G M/R + R |a_tide|` and, since
`f G M = B_k`,

    motion <= w/2 + P,          P = (f/2) R |a_tide|.                        (push)

*Push bound.* `Y'' = -G M (beta F(D1) + alpha F(D2))` with `F(z) = z/|z|^3`, so
`a_tide = -G M [beta (F(D1) - F(Y)) + alpha (F(D2) - F(Y))]`. By `C2` and `J-Hess`,
`|F(D1) - F(Y)| <= 2 alpha r K`, `|F(D2) - F(Y)| <= 2 beta r K`, hence
`|a_tide| <= 4 G M alpha beta r K` (`A5`), and `P <= 2 B_k alpha beta r R K` (`A6`). Substituting
`K R^3 y^3 = 1` (`y = 1 - rho x`, `x = r/R`), `R - rho r = R y`, `r = x R` and `w R = B_k` gives
`P y^3 <= 2 w alpha beta x`; with `x <= 1/8`, `alpha beta <= 1/4`, `y >= 7/8`, `P <= 32w/343`.
Checked: `D4`. (The one-line substitution is hand algebra; the far-constant arithmetic is checked.)

*Tide bound.* `g(t) = 1/|Y + t q|`, so `1/d_i = g(alpha)`, `1/d_j = g(-beta)`, `1/R = g(0)`, and
`tide = B_k[beta g(alpha) + alpha g(-beta) - (beta + alpha) g(0)]`. The first-order terms cancel:
`tide = B_k (beta e1 + alpha e2)`, `e1 = g(alpha) - g(0) - alpha g'(0)`, `e2 = g(-beta) - g(0) +
beta g'(0)`. By `C1`, `|e1| <= alpha^2 r^2 K` and `|e2| <= beta^2 r^2 K` (`K = 1/(R-rho r)^3`), so
`|tide| <= B_k alpha beta r^2 K = T1` (`A4`), and with `x <= 1/8`, `alpha beta <= 1/4`, `y >= 7/8`,
`T1 <= 2w/343`. Checked: `D3`.

*Sandwich.* `u = w - motion + tide`, so

    u >= w - (w/2 + 32w/343) - 2w/343 = (275/686) w,   u <= w + 2w/343 = (345/343) w.
    Checked: S1, S2, S3, S4, S5.                                              (S)

### 4.3 The degraded superset and the indexing (r38)

Both (E) and (S) hold at **every** far turn, for every choice of far body. `B_k = G m_k (M - m_k)` is
one closed form per far body: **`B_n` takes at most three values** along a turn sequence
(`P1`). Let `B_min = min_k B_k`, `B_max = max_k B_k`, so `B_min <= B_k <= B_max`. Since `c > 0` and
`C > 0`, `c B_k <= u_n R_n <= C B_k` gives the index-free form

    c B_min  <=  u_n R_n  <=  C B_max             at every far turn.          (idx)

`I1` checks (idx) for **any** positive `(c, C)`, so it covers the elementary `(104/441, 8/7)`
(`I3`) and the sharp `(275/686, 345/343)` (`I2`) alike: the indexing step never uses which pair is
inner, only `B_min <= B_k <= B_max`. The four pointwise thresholds follow (`I4a` to `I4d`), and with
`u_n R_n >= c B_min > 0` and `R_n > 0` one gets `u_n > 0` at every far turn. Then (J-seq, by hand):

* **(i)** `u_n >= m > 0` for all `n` gives `R_n <= C B_max/m`: `sup R_n < infinity`. Conversely
  `R_n <= Sig` for all `n` gives `u_n >= c B_min/Sig > 0`: a common margin.
* **(ii)** `limsup R_n = infinity` gives a subsequence `R_{n_l} -> infinity`, so
  `u_{n_l} <= C B_max/R_{n_l} -> 0`, and with `u_n > 0` always, `liminf u_n = 0`. Conversely
  `liminf u_n = 0` gives `u_{n_l} -> 0`, `u_{n_l} > 0`, so `R_{n_l} >= c B_min/u_{n_l} -> infinity`
  and `limsup R_n = infinity`. Along the whole sequence, `u_n -> 0` iff `R_n -> infinity`.

Empty and finite turn sequences are vacuous or finite-sup cases (`I5a`, `I5b`). This is the
`c2-m1-a1` step with `B` replaced by the pair `(B_min, B_max)`, hence uniform over pair changes.

## 5. Part 2: K3's two directions, switch included (r37)

`G = 1`, `E = -W < 0`, `Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3`, `b0 = Sigma/W`, and the section
`S1 = 8 b0` (K3's `8 P/e`, checked `K1`). `D` is the largest of the three gaps.

### 5.1 The switch end-state: above S1 the nearest pair is unique (join 3 closed)

**Lemma 5.1.** Let `t` be a time at which the gap `r_{ij}` is minimal (it may be tied with another
gap), its third body `k`, and `R = R_{ij} > S1`. Then the minimum is attained by the **unique** pair
`{i, j}`; on a neighbourhood of `t` the nearest pair stays `{i, j}` and `R` is analytic there.
Consequently, if `t_0` is a local maximum of `R` with `R(t_0) > S1`, then `R'(t_0) = 0` and
`R''(t_0) <= 0`: `t_0` is a smooth turn of one fixed pair, not a switch.

*Proof.* `D >= R > S1 = 8 b0`: the pair centre `c` lies on the segment `[x_i, x_j]`, so the distance
`R = |x_k - c|` is at most `max(r_{ki}, r_{kj}) <= D` (`J-tri`). Suppose the smallest gap `g` were
attained by two distinct pairs. Then the third gap is the largest, `D`, and the triangle inequality
(`J-tri`) gives `D <= g + g = 2g`. With `g <= b0` (`J-gap`), `D <= 2 b0 < 8 b0 < R <= D`, a
contradiction (`K3a`, `K3b`). So `g` is attained by a unique pair: the nearest pair `{i, j}` is
unique. The other two gaps strictly exceed `g`; by continuity (`J-cont`) these strict inequalities
persist on a neighbourhood, so the nearest pair stays `{i, j}` there and `R = R_k` is analytic
(`J-smooth`). A local maximum of a smooth function at an interior point is a critical point with
non-positive second derivative. `[]`

This closes **join 3 of `r2-g4-ledger-K3`**: a maximum of `R` above `S1` cannot sit on a change of
the nearest pair, because there is no such change above `S1`. It also closes **join 4** ("`R` is
largest on a trip at a turn"): on each excursion of `R` above `S1` the nearest pair is fixed, `R` is
analytic, and its maximum is a smooth turn.

**Remark (why no `delta`).** `b4-m2-transfers-section-and-kink-repair` proves the stronger
`R_{k'} > R_i, R_j`, i.e. `R` is the maximum of the *three* Jacobi radii, above the larger section
`max(S1, 6b0, 2b0/delta)`; that is what makes `Rmax = max_k R_k` smooth. K3's own `R` is only the
far body's radius, and the uniqueness of the nearest pair above `S1` already makes *it* smooth. So
the `delta`-section is not needed for r37 as K3 states it; it is needed only for the `Rmax`
reformulation of the trichotomy leaf, a different object. This leaf proves the literal K3 statement
at `S1` and does not claim the `Rmax` form.

### 5.2 Direction A: a diameter bound gives a common margin

**Lemma 5.2 (Claim A).** At every far turn, with `c = 104/441`,

    u >= 104 B_k / (441 R) >= 104 B_min / (441 R) >= 104 B_min / (441 D).

If also `D <= D_max`, then `u >= u* := 104 B_min/(441 D_max) > 0` at every far turn.

*Proof.* The lower side of (E): `u >= (104/441) B_k/R`. `B_k >= B_min` and `R <= D` (`J-tri`) give
`u >= 104 B_min/(441 D)`. Checked: `K5`. This is pointwise at each far turn, so it needs no switch
argument. (The sharp lower side `275/686` also applies, giving a larger `u*`.) `[]`

### 5.3 Direction B: a common margin gives a diameter bound

**Hypothesis J-ret (RETURN).** Every connected component of `{t : R(t) > S1}` is bounded, so `R`
attains a maximum on it; by Lemma 5.1 that maximum is a smooth turn.

**Lemma 5.3 (Claim B).** Assume RETURN and `u_n >= u* > 0` at every far turn. Then at every far turn
`R_n <= b0 + B_max/u*`, at every time `R <= max(S1, R(0), b0 + B_max/u*)`, and the diameter obeys
`D <= max(S1, R(0), b0 + B_max/u*) + b0`.

*Proof.* At a far turn `u = Phi - motion <= Phi <= B_k/(R-r)` (drop the motion term; `d_i, d_j >=
R - r`). With `u >= u*`, `B_k <= B_max` and `r <= b0`: `u*(R - r) <= u(R - r) <= B_k <= B_max`, so
`R - r <= B_max/u*` and `R <= r + B_max/u* <= b0 + B_max/u*` (checked `K6`). Now let `t` be any
time. If `R(t) <= S1`, done. If `R(t) > S1`, then `t` lies in a component of `{R > S1}`; by Lemma 5.1
the nearest pair is fixed and `R` analytic on it, and by RETURN the component is bounded, so `R`
attains its interior maximum at a smooth turn, whose value is `<= b0 + B_max/u*`. A first component
touching `t = 0` is covered by `R(0)`. Hence `R <= max(S1, R(0), b0 + B_max/u*)` at all times.
Finally `D <= R + g <= R + b0` (`J-tri` and `g <= b0`; checked `K7`), giving the diameter bound. `[]`

Lemma 5.1 is essential here: without the switch exclusion a maximum of `R` on a trip could sit at a
change of nearest pair, where no turn margin `u_n` is defined, and direction B would leak.

## 6. What closes, and what is conditional

**Shown here.** The pointwise far-turn sandwich in both forms: elementary (no calculus, section 4.1)
and sharp (section 4.2, from the two hand-proved calculus facts). The three-valued `B_n` and the
indexing `c B_min <= u_n R_n <= C B_max` for any `c, C > 0` (section 4.3), hence the sequence
equivalences (i) and (ii) uniform over pair changes. K3's direction A (`104/441`, then `B_min`, then
`D`), direction B (per-turn radius, then the diameter), and the switch exclusion above `S1` (Lemma
5.1), closing joins 3 and 4 of `r2-g4-ledger-K3`. The program checks the algebra and arithmetic of
all of this (`A1` to `A6`, `D3`, `D4`, `P1` to `P6`, `S1` to `S5`, `I1` to `I5`, `K1` to `K7`); it
is **sorry-free**.

**Conditional on named inputs.** The sharp face (S) rests on the two textbook calculus facts `C1`
(Taylor integral remainder) and `C2` (vector mean-value inequality), hand-proved in section 3 and
entering the program as the `given`s of `A4` and `A5`; chemlean has no rule for either. The
elementary face (E) rests on **none** of this: it uses only the radial equation, the triangle
inequality and Cauchy-Schwarz on the exact force, with no Taylor and no mean value. It is
self-contained in the sense that it uses no external leaf, but it still rests on the hand joins
`J-split` and `J-rad` (section 2), which are not machine-checked.

**Hypotheses not proved here.** The Newtonian model (`J-model`); RETURN (node R); a diameter bound
H (`J-H`, direction A). Nothing here proves a diameter bound, decides a start, or closes node M2.

**Joins left by reading** (hand proofs above): J-model, J-def, J-split, J-rad, J-acc, J-force, J-tri,
J-hyp, J-gap, J-CS, J-Hess, J-smooth, J-cont, J-seq, J-ret, J-H. Each is written out, not quoted.

## 7. Residual ids

* **m2-transfers-r38** (indexed pair-change sandwich): the pointwise sandwich is derived here (both
  the elementary `(104/441, 8/7)` and the sharp `(275/686, 345/343)`), the three-valued `B_n` and the
  `B_min/B_max` indexing are checked, and the (i)/(ii) equivalence holds uniformly over pair changes.
  **Covered.** The sharp constants rest only on `C1`, `C2`.
* **m2-transfers-r37** (K3, switch included): directions A and B are proved, the switch end-state
  (no maximum of `R` above `S1` on a change of nearest pair) is proved by the triangle inequality,
  closing joins 3 and 4 of `r2-g4-ledger-K3`. **Covered** at `S1 = 8b0`; the `Rmax` reformulation
  still needs the `delta`-section leaf.

## 8. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-a2-pairchange-sandwich.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-a2-pairchange-sandwich.chem.py
```

Both report:

    three_bodies/leaves/b4-m2-transfers-a2-pairchange-sandwich.chem.py: ok (36 theorems; resting 29 on assumptions)

`--sorries` lists nothing: there is **no** `sorry` in this file; the 29 assumptions are the `given`
hypotheses of the theorems (the Newtonian model, the `C1`/`C2` outputs, the distance and energy
bounds), not missing steps. The 7 closed identities are `P1`, `P6`, `A1`, `A2`, `S5`, `I5a`, `K4`.
No float is used in any claim, and there is no float run in this leaf.
