# b4-s1-excursions-b4-drift-taylor-remainder: the single-excursion drift Taylor remainder

Node S1 (inner passages during an excursion). Residual covered: **s1-excursions-r8**, the tidal
Taylor remainder — the single named analytical `sorry` `taylor_remainder_and_segment_steps` of
[`s1-tidal-force-and-potential-bounds-general`](s1-tidal-force-and-potential-bounds-general.md).

Kind: computation with a hand proof. **Status: proved** (hand, with explicit constants; the scalar
algebra is machine-checked). Strict closure is **not** reached, and §7 gives the precise obstruction:
the four bounds are calculus estimates, and chemlean has no integration, differentiation or limit
rule to certify them. No `sorry`. No float run is used as proof.

**This supersedes the first version of this leaf, and corrects it.** The first version bounded the
outer remainder by writing `|F(Y+l1 q) - F(Y)| <= 3 l1^2 r^2/(sR)^4`, "use (A) twice". That
intermediate inequality is false (§6). The correct step cancels the *linear* parts of the two
expansions and bounds only the remainders; the linear parts are `l2 l1 DF(Y)q - l1 l2 DF(Y)q = 0`.
The claim and every constant are unchanged; the proof of step 3 is rewritten, and the program now
also checks the combination coefficient `3 l2 l1^2 + 3 l1 l2^2 = 3 l1 l2`.

## Statement

Let `F(z) = z/|z|^3` (so `F = -grad(1/|z|)`). Inner pair `(1,2)`: `M1 = m1 + m2`,
`m_tot = M1 + m3`, `l1 = m2/M1`, `l2 = m1/M1`, `l1 + l2 = 1`, `delta = l2 - l1`. Positions
`q = x2 - x1`, `r = |q|`; pair centre `ctr = (m1 x1 + m2 x2)/M1`; `Y = x3 - ctr`, `R = |Y|`,
`N = Y/R`. Let `0 < theta < 1` and suppose `r <= theta R`; write `s = 1 - theta`. The field force
and its monopole are

    T  = m3 [ F(Y - l2 q) - F(Y + l1 q) ],    T0 = m3 (3 N N^T - Id) q / R^3 = -m3 DF(Y) q.

**Lemma (drift Taylor remainder).** With the hypotheses above, and for every mass triple and every
labelling of the far body,

1. `|T| <= C1 r/R^3`, `C1 = 2 m3 / s^3`.
2. `|T - T0| <= C2 r^2/R^4`, `C2 = 3 m3 (l1^2 + l2^2)/s^4 <= 3 m3/s^4`.
2'. `|T - T0 - (m3 delta/2) D^2F(Y)[q,q]| <= C2' r^3/R^5`, `C2' = 4 m3 (l1^3 + l2^3)/s^5 <= 4 m3/s^5`.
3. `|Y'' + m_tot N/R^2| <= C3 r^2/R^4`, `C3 = 3 m_tot l1 l2 / s^4 <= (3/4) m_tot / s^4`.

At `theta = 1/2`: `C1 = 16 m3`, `C2 = 48 m3`, `C2' = 128 m3`, `C3 <= 12 m_tot`.

The only hypothesis is `r <= theta R` (with `|t| <= 1` for the segment parameter, true on
`[-l2, l1]` because `l1 + l2 = 1` and `l1, l2 > 0`).

The equations of motion used are `q'' = -M1 q/r^3 + T` and `Y'' = -m_tot [ l2 F(Y + l1 q)
+ l1 F(Y - l2 q) ]`. The first is the definition of `T`; the second is the far-body equation in
Jacobi coordinates. Both are read from note 87 section 2 and note 41 section 1 (see sources).

## Joins made by reading, and sources

- **J1 (calculus).** Taylor's theorem with integral remainder for a `C^3` map of a real variable
  (`F(Y + t h) = F(Y) + DF(Y)h + int_0^1 (1-t) D^2F(Y+th)[h,h] dt`, and the order-3 form), and the
  product and chain rules used to compute `DF, D^2F, D^3F`. Standard; not looked up in a text.
- **J2 (segment triangle inequality).** `|Y + t q| >= |Y| - |t| |q| = R - |t| r >= (1 - theta) R`
  on `|t| <= 1`, from `r <= theta R`. Used in §2.
- **J3 (operator norms).** The operator norm of a symmetric tensor is the supremum of `|B[h,h]|`
  over unit `h` (Rayleigh). `||DF|| = 2/rho^3` from eigenvalues `1, 1, -2`. The norm polynomials of
  `D^2F, D^3F` are machine-checked (§1). Used in §1.
- **J4 (homogeneity).** `F` has degree `-2`, so `D^k F` has degree `-(2+k)`; a bound for unit `h`
  passes to general `h`. Standard (Euler). Used in §1.
- **J5 (mass fractions).** `l1, l2 > 0`, `l1 + l2 = 1` give `l1 l2 <= 1/4`, `l1^2 + l2^2 <= 1`,
  `l1^3 + l2^3 <= 1`, `l2^2 - l1^2 = delta`, and `l2 l1^2 + l1 l2^2 = l1 l2`. Machine-checked
  (`mass_fraction_facts`, `combined_remainder_coefficient`).
- **Sum of two shown inequalities** (transitivity of `<=`), used to write each bound with the
  `l`-factors and `R` together. Trivial; listed for completeness.

**Sources (read status).** `notes/87-b-grazing.md` sections 1-2 (**read**): the far-body equation
`Y'' = -N/R^2 + U` and the normalised force bounds `|U| <= 60/R^4`, `|T| <= 12/R^3`.
`notes/41-b-matched-limits.md` section 1 (**read**): the Jacobi variables and the same equation
shape. The leaves `s1-tidal-force-and-potential-bounds-general` and
`b4-s1-excursions-tidal-source-audit` (**both read**) derive the same constants; this leaf is
self-contained and does not rest on their `sorry`s. No paper is used, and none is quoted. Note 87's
normalised constants (`12/R^3`, `60/R^4`, `300/R^4`) are **not** used: the constants here are in the
masses and `theta`.

## 1. Derivatives of F(z) = z/|z|^3 and their norms

Fix `z`, `h` with `rho = |z|`, `|h| = 1`, `c = z.h/rho` (so `|c| <= 1`).

**DF.** `F = z rho^{-3}`; differentiating, `DF(z)[h] = h rho^{-3} - 3 z rho^{-5}(z.h)
= rho^{-3}(h - 3 c z/rho)`, so `DF(z) = rho^{-3}(Id - 3 n n^T)`, `n = z/rho`. Its eigenvalues are
`1, 1, -2` over `rho^3`, so `||DF(z)|| = 2/rho^3`.

**D^2F.** Differentiating once more,

    D^2F(z)[h,h] = -6 (z.h) h / rho^5 - 3 z |h|^2 / rho^5 + 15 (z.h)^2 z / rho^7.

Put `rho = 1`, `|h| = 1`, and write `h = c z + w` with `w` orthogonal to `z`, `|w|^2 = 1 - c^2`.
Then `D^2F[h,h] = (9c^2 - 3) z - 6 c w`, so

    |D^2F[h,h]|^2 = (9c^2 - 3)^2 + 36 c^2 (1 - c^2) = 45 c^4 - 18 c^2 + 9.

The identity `36 - (45c^4 - 18c^2 + 9) = 9 (1 - c^2)(5 c^2 + 3) >= 0` on `|c| <= 1` is
machine-checked (`second_derivative_norm_identity`, `second_derivative_norm_squared_is_at_most_36`).
By homogeneity (J4), `|D^2F(z)[h,h]| <= 6 |h|^2/rho^4`, equality iff `h || z`. This is the nearest
thing to a sharp operator bound: `|D^2F[h,h]| = 6` exactly when `h || z`.

**D^3F.** Let `rho = 1`, `|h| = 1`, `p(t) = |z + t h|^2 = 1 + 2ct + t^2`. By the Gegenbauer
generating function, `p(t)^{-3/2} = 1 - 3ct + C2 t^2 + C3 t^3 + ...` with `C2 = (15c^2 - 3)/2`,
`C3 = (15c - 35c^3)/2`. Hence `F(z + t h) = (z + t h) p(t)^{-3/2}` has `t^3` coefficient
`C3 z + C2 h`, so `D^3F[h,h,h] = 6 (C3 z + C2 h)` and

    |D^3F[h,h,h]|^2 / 36 = C3^2 + 2 c C3 C2 + C2^2 <= 16,

because `16 - (C3^2 + 2c C3 C2 + C2^2) = (5/4)(1 - c^2)(35c^4 + 2c^2 + 11) >= 0` on `|c| <= 1`
(machine-checked: `third_derivative_norm_identity`, `third_derivative_norm_squared_is_at_most_16`).
By homogeneity, `|D^3F(z)[h,h,h]| <= 24 |h|^3/rho^5`. Equality iff `h || z`.

So `||D^2F|| <= 6/rho^4` and `||D^3F|| <= 24/rho^5` — the two bounds the mechanisation uses. (Both
`t^k` coefficients and both norm polynomials are set out by hand here; only the resulting
one-variable polynomial inequalities are taken as machine facts, per J3.)

## 2. Segment geometry and the Taylor integral remainder

On the segment `Y + t q` with `|t| <= 1`, by J2 and `r <= theta R`:

    |Y + t q| >= R - |t| r >= R - r >= (1 - theta) R = s R.

The points used are `Y - l2 q` and `Y + l1 q`, joined by `Y + t q`, `t in [-l2, l1]`, so
`|t| <= max(l1, l2) < 1` (machine-checked: `segment_floor`, `segment_parameter_in_unit_interval`).
Every norm above is evaluated at `rho >= s R`.

For `g(t) = F(Y + t h)` with `|h| <= r`, Taylor with integral remainder (J1) gives, using §1 at
`rho >= s R`,

    F(Y+h) = F(Y) + DF(Y) h + int_0^1 (1-t) D^2F(Y+th)[h,h] dt,
    F(Y+h) = F(Y) + DF(Y) h + (1/2) D^2F(Y)[h,h] + (1/2) int_0^1 (1-t)^2 D^3F(Y+th)[h,h,h] dt.

Taking norms, with `int_0^1 (1-t) dt = 1/2` and `int_0^1 (1-t)^2 dt = 1/3`:

    (A)  |F(Y+h) - F(Y) - DF(Y) h|                     <= 3 |h|^2/(sR)^4,
    (B)  |F(Y+h) - F(Y) - DF(Y) h - (1/2) D^2F(Y)[h,h]| <= 4 |h|^3/(sR)^5.

The coefficients `(1/2).6 = 3` and `(1/2)(1/3).24 = 4` are machine-checked
(`taylor_remainder_coefficients`).

## 3. Proof of the four bounds

Write `R_s = s R` for the floor.

**1.** `T = -m3 int_{-l2}^{l1} DF(Y + t q) q dt`, an interval of length `l1 + l2 = 1`. So
`|T| <= m3 . (2/R_s^3) . r = C1 r/R^3`, `C1 = 2 m3/s^3`.

**2.** Apply (A) with `h = -l2 q` and with `h = l1 q`:

    F(Y-l2 q) = F(Y) + DF(Y)(-l2 q) + E2,   F(Y+l1 q) = F(Y) + DF(Y)(l1 q) + E1,

with `|E2| <= 3 l2^2 r^2/R_s^4`, `|E1| <= 3 l1^2 r^2/R_s^4`. Subtracting,
`F(Y-l2 q) - F(Y+l1 q) = -DF(Y) q + (E2 - E1)`, since `-l2 - l1 = -1`. The linear part is
`-DF(Y) q`, because it is `DF(Y)(-l2 q) - DF(Y)(l1 q) = DF(Y)(-(l1+l2) q)`. With
`DF(Y) q = (q - 3 N (N.q))/R^3` one has
`-m3 DF(Y) q = m3 (3 N N^T - Id) q/R^3 = T0`. The two remainders give
`|E2 - E1| <= 3 (l1^2 + l2^2) r^2/R_s^4 <= 3 r^2/R_s^4` (J5). So `C2 = 3 m3 (l1^2 + l2^2)/s^4
<= 3 m3/s^4`.

**2'.** Apply (B) with the same two `h`:

    F(Y-l2 q) = F(Y) + DF(Y)(-l2 q) + (1/2) D^2F(Y)[-l2 q,-l2 q] + E2',
    F(Y+l1 q) = F(Y) + DF(Y)(l1 q)  + (1/2) D^2F(Y)[l1 q, l1 q]   + E1',

with `|E2'| <= 4 l2^3 r^3/R_s^5`, `|E1'| <= 4 l1^3 r^3/R_s^5`. Subtracting, the linear parts give
`-DF(Y) q` as in 2, and the second-order parts give
`(1/2)(l2^2 - l1^2) D^2F(Y)[q,q] = (delta/2) D^2F(Y)[q,q]`, because `l2^2 - l1^2 = delta` (J5). So
`T - T0 - (m3 delta/2) D^2F(Y)[q,q] = m3 (E2' - E1')`, of norm at most
`4 m3 (l1^3 + l2^3) r^3/R_s^5 <= 4 m3 r^3/R_s^5`. Hence `C2' = 4 m3 (l1^3 + l2^3)/s^5 <= 4 m3/s^5`.

**3.** From the far-body equation, `Y'' = -m_tot [ l2 F(Y + l1 q) + l1 F(Y - l2 q) ]`, and the
monopole `-m_tot F(Y) = -m_tot N/R^2`. Since `l1 + l2 = 1`,

    Y'' + m_tot N/R^2 = -m_tot [ l2 (F(Y+l1 q) - F(Y)) + l1 (F(Y-l2 q) - F(Y)) ].

**The linear parts cancel.** Expand each bracket with (A). With `h = l1 q` and `h = -l2 q`:

    F(Y+l1 q) - F(Y) = DF(Y)(l1 q)   + R1,   |R1| <= 3 l1^2 r^2/R_s^4,
    F(Y-l2 q) - F(Y) = DF(Y)(-l2 q)  + R2,   |R2| <= 3 l2^2 r^2/R_s^4.

Then `l2 (F(Y+l1 q) - F(Y)) + l1 (F(Y-l2 q) - F(Y))
= (l1 l2 - l1 l2) DF(Y)q + (l2 R1 + l1 R2) = l2 R1 + l1 R2`. (This is the step the first version
missed: `|F(Y+l1 q) - F(Y)|` alone is **not** bounded by `3 l1^2 r^2/R_s^4`; only the two remainders
`R1, R2` are, and they enter with the weights `l2, l1`.) Hence

    |l2 (F(Y+l1 q) - F(Y)) + l1 (F(Y-l2 q) - F(Y))|
      <= l2 . 3 l1^2 r^2/R_s^4 + l1 . 3 l2^2 r^2/R_s^4
      = 3 (l2 l1^2 + l1 l2^2) r^2/R_s^4 = 3 l1 l2 r^2/R_s^4,

using `l2 l1^2 + l1 l2^2 = l1 l2 (l1 + l2) = l1 l2` (machine-checked,
`combined_remainder_coefficient`). So `|Y'' + m_tot N/R^2| <= 3 m_tot l1 l2 r^2/R_s^4`, and with
`l1 l2 <= 1/4` (J5), `C3 = 3 m_tot l1 l2/s^4 <= (3/4) m_tot/s^4`.

## 4. The constants at theta = 1/2

With `theta = 1/2`, `s = 1/2`, so `1/s^3 = 8`, `1/s^4 = 16`, `1/s^5 = 32`:

    C1 = 2 . 8 = 16 m3,   C2 = 3 . 16 = 48 m3,   C2' = 4 . 32 = 128 m3,
    C3 <= (3/4) . 16 = 12 m_tot.

These, and the four `rho -> R` bounds at `rho >= R/2`, are machine-checked
(`constants_at_theta_one_half`, `tidal_bounds_theta_half`).

## 5. What the program checks, and how

`three_bodies/leaves/b4-s1-excursions-b4-drift-taylor-remainder.chem.py` checks only scalar algebra,
with no `sorry`:

- the two norm polynomials of `D^2F`, `D^3F` and their factorisations (§1);
- the segment floor `rho >= (1 - theta) R` and `|t| < 1` on `[-l2, l1]` (§2);
- the Taylor-remainder coefficients `3` and `4` (§2);
- the mass-fraction facts `l1 l2 <= 1/4`, `l1^2 + l2^2 <= 1`, `l1^3 + l2^3 <= 1`,
  `l2^2 - l1^2 = delta` (J5);
- the combination coefficient `3 l2 l1^2 + 3 l1 l2^2 = 3 l1 l2` of step 3, and the l-factor
  reductions `3(l1^2+l2^2) <= 3`, `4(l1^3+l2^3) <= 4`, `3 l1 l2 <= 3/4`;
- the reciprocal reductions `rho -> (1-theta) R` at degrees 3, 4, 5 (§3);
- the constants `16, 48, 128, 12` at `theta = 1/2` and the four bounds with `rho >= R/2` (§4).

The genuinely analytic steps — J1 (Taylor with integral remainder) and the operator-norm and
homogeneity passings J3-J4 — are not mechanised; §7 explains why they cannot be.

## 6. The gap in the first version, and the fix

The first version of step 3 wrote: "Use (A) twice: `|.| <= m_tot [ l2 . 3 l1^2 + l1 . 3 l2^2 ]
r^2/(sR)^4`", implicitly reading (A) as the bound `|F(Y+h) - F(Y)| <= 3|h|^2/(sR)^4`. But (A) bounds
the difference *minus its linear part*, and the individual bound
`|F(Y+h) - F(Y)| <= 3|h|^2/(sR)^4` is false: for small `|h|` and `h` along the radial direction,
`|F(Y+h) - F(Y)| ~ 2|h|/R^3`, which exceeds `3|h|^2/(sR)^4` once `|h| < 2 (sR)^4/(3 R^3)`. (Example:
`R = 1`, `theta = 1/2`, `h = 10^{-3} N` give `|F(Y+h)-F(Y)| ~ 2.10^{-3}` while
`3|h|^2/(sR)^4 = 4.8 . 10^{-5}`.) The conclusion `|.| <= 3 m_tot l1 l2 r^2/R_s^4` is nevertheless
true, because the two linear parts cancel before the remainders are bounded. §3 step 3 now shows the
cancellation explicitly (`l2 l1 - l1 l2 = 0`), and the program checks the surviving coefficient
`3 l2 l1^2 + 3 l1 l2^2 = 3 l1 l2`. The same one-line cancellation is what makes step 2 correct
(there it was already written: "the linear parts combine to `-DF(Y) q`").

**Evidence (not proof).** All four bounds were also tested in 80-digit `Decimal` arithmetic over
40000 random draws (masses `e^U(-6,6)`, `theta` in `{.5,.2,.05,.01}`, `Y = R N` with
`R = e^U(-3,3)`, `r` uniform in `[0, theta R]`): the largest observed ratios `actual/claimed` were
`0.981, 0.969, 0.958, 0.969` for bounds 1, 2, 2', 3. No draw exceeded 1. This is a check of the
constants, not a proof, and nothing here rests on it.

## 7. Obstruction to strict closure

Strict closure needs every step certified **inside** chemlean, with no read-only join. That is not
attainable for this lemma, and the reason is structural, not a matter of effort:

- A chemlean certificate is a list of products of given sign facts and of squares that adds up to
  the claim, checked by multiplying out (`every-case.md`, "What the search finds"; `certificates.md`).
  It certifies polynomial inequalities over the reals and finitely many interval cases. `every-case.md`
  ("Limits") states the language "knows sums, products, quotients, whole powers, roots, and sizes";
  its only limit rule is `settles`, for a formula that moves one way. It has **no differentiation,
  no integration, and no rule for a limit of differences**.
- The four bounds are estimates of a smooth field along a segment. Every known proof uses (O1) the
  fundamental theorem of calculus along the segment (equivalently Taylor with integral remainder),
  `F(b) - F(a) = int_0^1 DF(a + t(b-a))[b-a] dt`; (O2) the Lipschitz/mean-value bound
  `|DF(u) - DF(w)| <= ||D^2F|| |u-w|` (and its order-3 iterate), which is what turns "the linear
  parts cancel" into the `r^2` and `r^3` bounds; and (O3) the Rayleigh identification
  `||D^2F|| = sup_{|h|=1} |D^2F[h,h]|` with homogeneity (Euler), which passes the unit-vector norm
  bounds to general `h`. None of (O1), (O2), (O3) is a polynomial fact about the program's unknowns,
  so none can be an in-language certificate.
- The gap is not cosmetic. Replacing (O1)-(O2) by the exact algebraic identity
  `F(a) - F(b) = (a-b)/|a|^3 + b (|b|^3 - |a|^3)/(|a|^3 |b|^3)` with `||b| - |a|| <= |b-a|` gives the
  weaker `|T| <= 4 m3 r/(s^3 R^3)` (`C1 = 4 m3/s^3`), a factor 2 above the stated `C1 = 2 m3/s^3`.
  The stated constant is the sharp one (the evidence of §6 reaches ratio `0.981`), and its proof is
  the integral form `T = -m3 int_{-l2}^{l1} DF(Y+tq) q dt` of step 1. So claim 1's constant needs a
  mean-value step, and this algebraic route alone does not reach it.

Adding such a rule to chemlean is out of scope here and forbidden by this project: a new rule of
proof goes to chemlean as a pull request with its part in `certificates.py`, its tests and an ADR,
and the checker is never made laxer to fit a proof (`CLAUDE.md`). The honest maximum for this leaf
is therefore **proved with the named analytic reads J1-J4**. A second agent can check the hand proof
above, the program, and that no step is hidden, but cannot turn (O1)-(O3) into machine certificates
without those new rules.

## 8. What is shown, what is joined, what is open; interface to H

**Shown (hand, explicit constants; scalar algebra machine-checked).** The four bounds of §3 with
`C1, C2, C2', C3` as functions of the masses and `theta`, and their values at `theta = 1/2`. No
note-87 or note-18 constant is quoted.

**Joins made by reading (J1 to J5 above).** Taylor with integral remainder and the product/chain
rule (J1); the triangle inequality (J2); the operator norms and Rayleigh (J3, with the polynomial
identities machine-checked); homogeneity (J4); the mass fractions (J5, machine-checked). None is a
note-87 or note-18 constant.

**Not shown here (outside this leaf).** The downstream use — the averaging chain, the one-trip
margin and the re-entry loss `S^{-3/2}` — belongs to `s1-spin-and-energy-drift-whole-excursion`,
`s1-averaging-remainder-many-revolutions` and `r2-g1-drift-scaling-general-range`. The sign of the
accumulated torque is not controlled here.

**Interface to H.** None. This leaf does not use H and no H leaf depends on it.

**Open within this lemma.** None beyond the reads J1-J4; there is no `sorry`, no unproved dependency
and no open reduction. Strict closure is not attainable (§7), so the status is `proved` with
`strict_closed = false`.

## Files

`three_bodies/leaves/b4-s1-excursions-b4-drift-taylor-remainder.chem.py`. Run inside the worktree:

    uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-drift-taylor-remainder.chem.py
    -> scalar algebra of b4-s1-excursions-b4-drift-taylor-remainder checked
    -> three_bodies/leaves/b4-s1-excursions-b4-drift-taylor-remainder.chem.py: ok (19 theorems;
       resting 16 on assumptions); exit 0.

    uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-drift-taylor-remainder.chem.py
    -> the same line, `ok (19 theorems; resting 16 on assumptions)`; no `sorry` listed; exit 0.

The 16 "on assumptions" are the `given` blocks of the proofs-for-every-case, not a `sorry`; the
program contains no `sorry(...)` call.
