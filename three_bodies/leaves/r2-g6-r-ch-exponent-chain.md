# r2-g6-r-ch-exponent-chain

Status: **refuted as posed, reduced for the rest** (adversarial check: main result stands modulo H1-H3; the explicit C_a slope was corrected from 93 to 101). The slope of C(H) in the chain of notes 125,
131, 132 is **at least 2**, so `alpha - 1 >= 1 > 0`. Hypothesis (CH) of r3 (`C(H) < H` for some H)
is false for every C that this chain can give. An upper bound `C(H) <= alpha H + beta` cannot be
read from the notes at all, because the clock order `p` of note 125 is not effective. The statement
asked for is ill-posed on that side. The corrected statement is in the last section.

Files: this note and `r2-g6-r-ch-exponent-chain.chem.py` (`uv run chemlean` says "not finished,
15 theorems, 6 resting on sorry, 8 on assumptions"; the five sorries are named in section 7).

## Joins by reading, and sources

- J1. Notes 125, 131, 132 and also 122 were **read in full** for this lemma. Notes 125 and 131 had
  not been read by r2 or r3. I read 122 because J_p and error_p are defined there. Note 123
  section 4 (the conjugate bounds behind (4) of note 125) was **not** read; I use Liouville instead.
- J2. "C > p + 3 planar, C > p + 4 space": note 132 section 3, read. "error_p >= c0 R^(-(p-2)/2)"
  and "|J_p| > 2 error_p": note 132 section 3. error_p = 4 C0 s0^(p-2) / (d min(1,K) rho^(p+1)) is
  note 122 (4), read; with s0 = R^(-1/2) this is of size R^(-(p-2)/2).
- J3. Leading term of the clock, `s^2 (A/m)(z^2/2 - K)`: note 122 (2), read. The degree of the
  order-j coefficient is at most 2j - 1: note 122 section 2, read.
- J4. Order p >= 5: note 125 section 1 ("for each fixed p >= 5") and note 131 section 3 (orders from 5).
- J5. The reconstruction (V2 from L, V1 from E) and its error: note 132 section 2 and r3 section 5, read.
- J6. Liouville's inequality, the Weil height rules and `M(P) <= sqrt(d+1) H(P)`: Bombieri and
  Gubler, *Heights in Diophantine Geometry*, ch. 1. **Quoted from memory, not read.** Used only in
  section 4, which does not enter the main result (sections 2 and 3).
- J7. The two steps "J_p has a zero in the family" and "J_p is Lipschitz of order 1 in X" are by
  hand here (sections 3 and 5). They are named sorries in the chemlean file.
- J8. Nothing here was run on floats.

## 1. What the chain is

Note 132 section 3 takes the reconstruction X' of an algebraic four-tuple, of degree at most D and
height at most R^H. It uses note 125 (with note 131 section 2) to get a fixed order p and a constant
c0 > 0 with

    |J_p(X')| > 2 error_p >= 2 c0 R^(-(p-2)/2)        (A)

for every such X' in the compact family, for all large R. Then it takes X' within R^(-C) of the true
X and gets `|J_p(X')| = O(R^(1-C))`. It needs `C > p + 3` (planar) or `C > p + 4` (space) to make
this smaller than the right side of (A). So

    C(H) = p(H) + 4 (planar),      p(H) + 5 (space) at the least.

All of the H-dependence of C is the H-dependence of the order p in (A). Two questions follow. How
small can p be? How large must it be? Sections 2 and 3 answer the first (it cannot be small).
Section 6 answers the second (nothing is known).

## 2. Main result: (A) forces p >= 2H + 2

**Proposition.** Suppose (A) holds for the family of algebraic four-tuples of height at most R^H, for
all large integer R, with some p and c0 > 0. Then `p >= 2H + 2`. Consequently

    C(H) > p + 3 >= 2H + 5 (planar),      C(H) > 2H + 6 (space),

and `C(H) > H` for every H > 0. In particular `alpha >= 2` for any affine bound, and (CH) fails.

**Proof (by hand, from the joins named).** If `H <= 8` there is nothing to show: `p >= 5` gives
`C > 8 >= H` (theorem `small_height_exponents_exceed_h_with_no_grid_argument`). Take `H > 8`.

(a) *A point of the family with J_p = 0.* The family is nonempty (it is the family of the visits
under study; otherwise note 132 is empty). At an integer R, take an inner Kepler state with inner
energy exactly E, inside the family with the margins of note 125 (1) and note 132 (2). Reconstruct
with the formulas of section 2 of note 132. Then `z^2 = R (2/f) c sum m_i / a_i` with `a_i = R(1 + O(1/R))`,
so `z^2 = 2K (1 + O(1/R))`. Here `c m / f = K` was used. Move the inner energy by `+- eps/R`: this
changes `z^2/2 - K` by `-+ eps/f` (hand, J7). By the leading term `s^2 (A/m)(z^2/2 - K)` of J_p
(note 122 (2)) and the bound `A >= d/2 > 0` the quantity `J_p` has the sign of `z^2/2 - K` once
`|z^2/2 - K|` is above `C' /R`. So J_p takes both signs on a segment of X-space. By continuity it has
a zero X0 in the family. This is the named sorry `j_p_has_a_zero_in_the_family`.

(b) *Grid point near X0.* Let B bound the entries of X0. Put `Q = floor(R^H / (B+1))` and round each
entry of X0 to a multiple of 1/Q: this is r3 section 1. The rational point `X' = p/Q` has degree 1
<= D and height at most `(B + 1/2) Q <= R^H` (r3 section 2). Its distance to X0 is at most
`delta = 1/(2Q) <= (B+1) R^(-H)` (up to a factor 2 when R^H/(B+1) is not an integer; harmless).

(c) *The reconstruction is defined and J_p is nearly zero.* For `H > 1` we have `delta << 1/R`, so
the radicand `Xi'` stays positive (r3 section 5 (d): needs `Lambda delta < xi0 = K'/R`). The error
of the reconstructed `V1` is `|V1' - V1| <= Lambda delta sqrt(R) / sqrt(K')` (r3 section 5 (d)). The scaled
velocity `z = sqrt(R) V` then has error `O(R delta)`. The dependence of J_p on the leading term is
`(A/(mR)) z dz`, so

    |J_p(X') - J_p(X0)| = O(delta) = O(R^(-H)).

Direct dependence of J_p on `q, u` gives `O(delta / R)`, smaller. This is the named sorry
`j_p_is_lipschitz_with_constant_order_one_in_x`. Since `J_p(X0) = 0`, `|J_p(X')| <= c1 R^(-H)`.

(d) *Compare with (A).* (A) says `2 c0 R^(-(p-2)/2) < c1 R^(-H)` for all large R. Put `a = (p-2)/2`,
`x = log R`, `g = H - a`. The inequality reads `g x < N` with `N = log(c1/(2 c0))`. If `g > 0`, then
`g x >= N` as soon as `x >= N/g`, and the inequality fails (theorem
`a_positive_gap_fails_at_a_large_radius`). So `g <= 0`, that is `a >= H`, `p >= 2H + 2` (theorem
`hence_the_clock_order_is_at_least_two_h_plus_two`). QED.

Then `C > p + 3 >= 2H + 5` and `C - H > H + 5`: theorems `planar_exponent_is_more_than_two_h_plus_five`
and `spatial_exponent_is_more_than_two_h_plus_six`.

**Slope.** If `C(H) <= alpha H + beta` for all `H > 0`, then `(alpha - 2) H + (beta - 5) > 0` for all
H, so `alpha >= 2` (theorem `an_affine_bound_must_have_slope_at_least_two`, checked for `alpha < 2`).
**The sign of alpha - 1 is positive, and by at least 1.**

## 3. What this means for r3

r3 section 3 proves: (H132) and (CH) together make a visit impossible. (CH) asks `C(H) < H`. Here
`C(H) > 2H + 5`. So the contradiction never fires through note 132's own mechanism. This agrees with
r3's heuristic (it feared `C(H) > H`), and gives the number: **the slope is 2, not just at least 1.**

Why 2 and not 1: a rational point of height R^H sits within R^(-H) of the zero set of J_p, but J_p is
only compared at scale R^(-(p-2)/2). Matching scales needs `(p-2)/2 >= H`.

It does not follow that note 132 is false. (H132) with `C > 2H + 5` is a consistent statement. In it
the algebraic approximants of X have distance greater than R^(-C), which is *smaller* than the grid
distance R^(-H). The grid argument then gives no contradiction: a rational point of height R^H
is within R^(-H) of X, which is far *outside* R^(-C). Node R at later crossings must not use r3
section 3. It needs an argument that does not go through grid approximation of the four free numbers.

## 4. The arithmetic lower bound, with explicit constants

This section is not needed for section 2. It makes explicit the constant that note 125 (4) and note
132 section 2 leave as "C, independent of C" and "R^(-O(l))".

Let `alpha_1, ..., alpha_N` be the coordinates in which J_p is a polynomial `P` of total degree `l`
(note 122 gives `l <= 2p - 1` for the order-p part, counting `s` as a variable). They are: the
entries of `q`, `u` (4), `|q|`, `v1`, `v2` (the inverse distances of note 125 (3)), the two
components of `z`, `s = R^(-1/2)`, `g` and `1/g`. Let `K0` be the field they generate with `F = Q(E,L)`.

**Degree.** `F` has degree `d_F`. The four entries have degree at most D each, so they generate a field
of degree at most `D^4`. Over it, the new generators are `|q|`, `v1`, `v2`, `V1`, `s` and `sqrt(lambda)`
from the normalization of note 122 section 3: six square roots. So

    delta = [K0 : Q] <= 2^6 D^4 d_F.            (J-count by reading notes 122, 125, 132; not machine-checked)

**Height of each coordinate.** Put `rho = log R`. For an entry of degree d and height at most `R^H`,
`h <= (1/d)(H rho + (1/2) log(d+1)) <= H rho + (1/2) log(D+1) =: T` (J6: `h = (1/d) log M(P)`,
`M(P) <= sqrt(d+1) H(P)`). Use the table of r3 section 4 with `T` in place of its T; the numbers
below are slopes in T of the bound on h, by that table's rules (sums add, products add, inverse and
square root as in r3):

| coordinate | slope of h in T |
| --- | --- |
| `q1, q2` | 2 |
| `u1, u2` | 2 |
| `|q|` | 2 |
| `v1, v2` | 4 |
| `z1 = sqrt(R) V1` | 9 |
| `z2 = sqrt(R) V2` | 4 |
| `g` | 35 |
| `1/g` | 35 |

Each row is counted once per coordinate (q1,q2; u1,u2; v1,v2 are two coordinates each), so the sum is 2\*2+2\*2+2+4\*2+9+4+35+35 = 101 (theorem `slope_sum_is_one_hundred_one`; an earlier version of this note counted each row once and got 93, an undercount, corrected by the adversarial check). The slopes of `g` are crude (I counted `(r-A)^2 + D^2`
and `e.(q-C)` by the sum rule only and did not try to tighten). The slope in `rho` outside T:
`s` gives 1/2, `v1, v2` give 2 each, `z1` gives 5/2, `z2` gives 3/2: about 9 in all. So

    S := h(1 : alpha_1 : ... : alpha_N) <= sum h(alpha_i) <= 101 H rho + 9 rho + O(1).

**Liouville.** For a nonzero `beta = P(alpha)` in a field of degree `delta`, `|beta| >= exp(-delta h(beta))`
and `h(beta) <= l S + log ||P||_1 + log #monomials`. The last two terms are fixed constants. So

    |P(alpha)| >= R^(-delta l (101 H + 9) - o(1)) = s^(C_a l),
    C_a = 2 delta (101 H + 9) + eps <= 2^7 D^4 d_F (101 H + 9) + eps.

That is the lower bound of note 125 (4) with the exponent written out. The constant is **affine in H
with slope `2^7 * 101 * D^4 * d_F >= 12928` and intercept `2^7 * 9 * D^4 * d_F`**. For D = 2, d_F = 2
the bound is `delta <= 2048`, so `C_a = 4096 (101 H + 9)` (the sample in the chemlean file).
Any `delta >= 1`, `H > 0` gives `C_a > 18` (theorem `arithmetic_exponent_exceeds_eighteen`).

Remark. `C_a` is a bound for a *polynomial of degree l*. The comparison it would give in (A) is
`C_a l < p - 2` with `l` at most `2p - 1`. That needs `C_a (2p-1) < p - 2`, false for `C_a >= 18`. So
(A) cannot come from Liouville alone. This is why note 125 uses a descent. It does not prove the
descent fails; it shows the arithmetic exponent `C_a` is not the exponent in `C(H)`.

## 5. How C_a enters note 125, and where it stops

In note 125 section 6 the arithmetic exponent is used as `k = floor((C_a + 1) l) + 1`. The number of
independent remainders is `O(l^(d0 - 1))` and the number of free coefficients is of order `l^(d0)`, so
a nonzero P exists for `l` above a threshold `l0` that depends on the fixed constants of the
Groebner and dimension counts. Then P is `O(s^k)` but at least `s^(C_a l)` in size: contradiction. The
constant `C_a` fixes `k` and no relation to `p`. The outer logic of note 125 section 1 is a
**diagonal sequence**: if the conclusion fails for every p, take a sequence with p increasing and
`F_<k = O_k(s^k)` for each fixed k. The contradiction is with this sequence and not with any one p.

## 6. Upper bound: not extractable

Note 125 says in section 1 and again in its summary: "No effective p or R0 is obtained by the
descent." The same word is in note 131 section 2 ("one order eventually works", "unknown threshold").
Therefore:

- `p(H)` is defined as the least order for which (A) holds. It is **nondecreasing** in H. If (A) holds
  for height exponent H' > H it holds for H. That is all that is known from above.
- No bound `p(H) <= a H + b` follows. `p(H)` could be finite for every H and still grow faster than
  any affine function, or not be bounded by any computable function of `(D, d_F, masses, eta)`.
- Section 4 gives `C_a` but it controls `k` and `l0`, not `p`. A bound on `p` in terms of `C_a` would
  need an effective version of the descent (sections 2 to 6 of note 125). That would be a new
  argument, not an extraction.

So `alpha` and `beta` of the task **do not exist as explicit numbers** from the notes. What exists is
the lower bound of section 2 and the explicit `C_a` of section 4.

## 7. What is shown and what is not

Shown by hand (modulo the joins):

- (A) forces `p >= 2H + 2`, hence `C(H) > 2H + 5` planar and `> 2H + 6` spatial, hence `C(H) > H`
  always and `alpha >= 2`.
- The arithmetic exponent `C_a = 2 delta (101 H + 9)` with `delta <= 2^6 D^4 d_F`: crude, explicit.

Checked in chemlean: the exponent bookkeeping (sections 2, 4 and the constants).

Named sorries (`uv run chemlean --sorries`: five, and the summary theorem that uses three of them):

- `j_p_has_a_zero_in_the_family`: the IVT step (section 2 (a)).
- `j_p_is_lipschitz_with_constant_order_one_in_x`: section 2 (c), with r3 section 5.
- `clock_order_is_not_effective_in_note_125`: quoted from note 125, read. This is a statement that
  something is missing, not a proof step.
- `liouville_and_weil_height_rules_quoted`: J6, not read.
- `square_root_count_in_the_reconstruction`: the count `2^6`, read from notes 122, 125, 132.
- The summary theorem `exponent_chain_summary` is the sixth line that rests on sorry; it adds none.

Hand joins to name for later work:

- H1. In (a): the margins of (1) of note 125 and (2) of note 132 hold at the chosen inner state.
- H2. In (c): `J_p` depends on X only through `z` at leading order with the stated constants.
- H3. In (A): the claim of note 132 section 2 that note 125's descent applies to algebraic data of
  bounded degree and height `R^H` "with constants independent of C". Note 125 states the descent
  for rational input of height at most `R^B`. The extension is note 132's, not checked here. If the
  extension is false, note 132 section 3 has no proof and the question of its exponent is moot.

## 8. The corrected statement

**Ill-posed:** "extract an explicit affine bound `C(H) <= alpha H + beta` with `alpha` depending only
on `(D, d_F, masses, eta)`." The order p is not effective in note 125.

**Corrected, proved (by hand, with H1 and H2):** any C for which note 132's conclusion is proved by
the chain of section 1 satisfies `C(H) > 2H + 5` (planar) and `C(H) > 2H + 6` (space), for all `H > 0`.
So (CH) of r3 fails, and r3 section 3 yields no contradiction.

**Open, precise (the reduction):**

- (E) *Effective clock order.* There is a computable `p_eff(H, D, d_F, masses, eta)` with (A) holding at
  `p = p_eff`. Without (E) the exponent `C(H)` of note 132 is not a function that can be computed.
- (E') Slightly weaker and enough for non-vacuity checks: `p(H) <= 2H + b` for some `b`. This would make
  the lower bound of section 2 sharp (`C(H) = 2H + O(1)`). It is a guess. I have no evidence for it
  beyond the grid argument, which gives only a lower bound.

**For node R at later crossings.** The grid argument of r3 is the wrong test for (H132): it supplies
a point of height `R^H` at distance `R^(-H)` from X, and (H132) permits it, since `C > H`. A
contradiction needs the exclusion at *grid-scale* distance `R^(-H)` with `H` as the height exponent, that is
`C(H) < H`, and section 2 shows the clock chain cannot give that. Another mechanism is needed. Candidates
(not tried): use the lower-dimensional set of reconstructed tuples with fixed `(E, L)` and exploit
that the tuple of the true orbit lies on an algebraic variety through the constraint, or bound the
height of the grid point by a function that grows slower than the precision.

## Checks run

- `uv run chemlean three_bodies/leaves/r2-g6-r-ch-exponent-chain.chem.py`: "not finished (15 theorems;
  resting 6 on sorry, 8 on assumptions)". No error.
- `--sorries` lists the sorries named in section 7.
- No float run. No full test suite or ruff, by instruction.
