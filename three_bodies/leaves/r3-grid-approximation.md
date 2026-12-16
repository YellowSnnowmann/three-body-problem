# r3-grid-approximation

Status: **proved-conditional.** The grid step and the contradiction step are proved.
The height bound for the reconstruction is proved by hand from standard facts on the Weil height,
which are quoted and not read. Parts of the statement as given are corrected below.
The use in node R rests on a hypothesis that note 132 does not settle: `C(H) < H` for some `H`.

Files: this note and `r3-grid-approximation.totum.py`
(`uv run totum --sorries` lists 3 named sorries: the floor and two quoted
Weil-height facts. The sums of the height table of section 4 are checked by the program, from
the quoted facts used term by term; that each line uses the facts for its own term is read, J8.)

## Joins made by reading, and sources

- J1. The formulas for V2 and V1^2 are copied from `three_bodies/notes/132-b-integer-crossings.md`
  section 2. Read. Whether they are physically right is note 132's claim and is not checked here.
- J2. The conclusion of note 132 (distance greater than `R^-C` from algebraic four-tuples of
  entry degrees at most D and heights at most `R^H`). Read. Used as a hypothesis here.
- J3. Height definitions: note 123 and note 132 use the largest absolute coefficient of the
  primitive minimal polynomial over the integers. Note 132 read in full. Note 123 read only in
  its first 80 lines; its height definition is the one restated in note 132.
- J4. Weil height facts (section 4). Source: Bombieri and Gubler, *Heights in Diophantine
  Geometry*, section 1.5; Waldschmidt, *Diophantine Approximation on Linear Algebraic Groups*,
  section 3. **Quoted from memory, not read.** The one place they are used is section 4.
  They are standard, and the proof of two of them is two lines (given there).
- J5. Cassels, *Introduction to Diophantine Approximation*: not needed, not read.
- J6. The constants in section 4 are by hand. A sample check with `sympy` (three masses
  1, 2, 3, rational stand-ins for E and L, `R` = 40 and 100, `Q` = 3, 4, 5) gave heights of V1
  with 85 to 103 digits against a bound of 300 to 330 digits, and heights of V2 with 4 digits against
  a bound of 8. That run is exact algebra on a few cases. It is a sanity check, not a proof,
  and is not kept in the repository.
- J7. The Lipschitz constants use `|q| >= q0 > 0` on the family, a box `|entries| <= B`, and a
  positive lower bound on the true radicand. These come from note 132 sections 1 and 2. Read.
- J8. The table of section 4 is section 6 of the program (its joins J4 and J5): one unknown `h of X` for the height of
  each term X, and one `given` for each use of facts 1 to 4 or for the bound of an atom. The
  program checks the sums. Read, and checked by no program: that each `given` is the fact for the
  term it names, in the formulas above (a difference uses `h(-b) = h(b)`; the bracket of four
  terms uses `+ log 4 = 2 log 2`, which the program shows; `h(1/a) = h(a)` only for a term that is
  not 0, as (D) gives); and that the givens of `the_V1_rows` on rows 2, 4, 5 and 7 are what the
  other four theorems of section 6 show (they are split so that each proof is quick).

## What the statement says, and what is wrong with it

The statement has two parts.

1. Rounding. For `x` in `[-B,B]^k` and `Q >= 1` there is an integer vector `p` with
   `|x_i - p_i/Q| <= 1/(2Q)`, and `p/Q` has ordinary height at most `(2B+1)Q`.
2. The reconstruction map applied to `p/Q` has outputs of height at most `c Q^c'`, and the
   error is Lipschitz in the grid error.

Five corrections (A to E).

- **A. The outputs are not rational.** V1 is a square root, and `|q|`, `|Y + b_i q|` are square
  roots as well. So the reconstructed data are algebraic of degree up to `16 d_F`, not rational.
  Here `d_F` is the degree of the field `Q(E, L)`. Height means the note 123 height of
  the minimal polynomial. The corrected statement is in section 4.
- **B. The heights also depend on R.** The formulas contain `Y = (R, 0)`. A bound `c Q^c'` with no
  `R` is false. The bound is `c (Q^9 R^2)^(16 d_F)` for V1 and `c (Q^4 R)^(d_F)` for V2.
- **C. Note 132 section 2 has no clipping step.** The map is: V2 from L, V1 from E, positive
  root. If "clipping" means replacing a negative radicand by 0, it is never used, because the
  grid error is small enough to keep the radicand positive (section 5).
- **D. The reconstruction is not needed for the contradiction.** The conclusion of note 132 is a
  statement about the four numbers X of its formula (1), and p/Q is a four-tuple of
  degree 1. So the contradiction in section 3 uses only part 1. Part 2 is useful only inside a
  proof of note 132 (to compare the approximation with the true motion), where
  note 132 already has its own estimates.
- **E. Height scale.** "Within `R^-H` of rational tuples of height about `R^H`" is true only if
  "about" means `R^H` times a constant. The tuple has height up to `(B + 1/2) R^H`, which is
  *above* `R^H`. To stay under `R^{H1}` one needs `H1 > H`. Section 3 handles this.

## 1. Rounding (proved)

Let `x` be in `[-B,B]^k`, `Q >= 1` an integer. For each i let `p_i` be an integer nearest to
`Q x_i`, for example `p_i = floor(Q x_i + 1/2)`. Then `|Q x_i - p_i| <= 1/2`, so

    |x_i - p_i/Q| <= 1/(2Q).

The totum file shows the step from `|Q e| <= 1/2` to `2Q e` in `[-1, 1]` (theorem
`grid_error_from_rounding`) and checks an exact example (`exact_grid_example`). That an integer
within `1/2` exists is the named sorry `nearest_integer_exists`. It is the definition of the floor.

Because `|Q x_i| <= Q B`, we get `|p_i| <= Q B + 1/2`. Clamping `p_i` to `[-floor(QB), floor(QB)]`
does not work: the error can then exceed 1/2. So keep `|p_i| <= Q B + 1/2`.

## 2. Height of the grid point (proved)

The entry `p_i/Q` is a rational. Its reduced form `a/b` has minimal polynomial `b X - a`, so its
height is `max(|a|, b) <= max(|p_i|, Q)`. By section 1,

    height(p_i/Q) <= max(Q B + 1/2, Q) <= (B + 1/2) Q <= (2B + 1) Q      (B >= 0, Q >= 1).

(Theorem `grid_height_bound`.) The degree is 1. The entry 0 has polynomial `X` and height 1.
This proves the first part as stated.

**Weil height of an entry.** Put `T = log((B+1) Q)`. Then `h(p_i/Q) <= log max(|p_i|, Q) <= T`.

## 3. The contradiction step (proved, with one hypothesis)

Hypothesis **(H132)**. Fix `H > 0` and `D >= 1`. Note 132 gives `C = C(H) > 1` and `R0` such
that, on every visit with `R >= R0`, `M >= R^C` and the spin condition (2) of note 132, the
four-tuple X(R) of an integer radius `R` has distance greater than `R^-C` (max norm) from every
real algebraic four-tuple of entry degrees at most D and heights at most `R^H`.

Hypothesis **(CH)**. There is `H` for which `C(H) < H`.

**Claim.** If (H132) holds for this H and (CH) holds, then no visit meets the conditions
`R >= R0`, `M >= R^C`, spin condition (2), for any integer `R` large enough. In particular,
for a parabolic departure with a noncircular limiting binary (so `M = infinity`) the conditions
hold for every large integer `R`, and the situation is impossible.

**Proof.** Let `B` bound `|q|` and `|u|` on the compact family, so X(R) lies in `[-B,B]^4`
(`|q . e| <= |q|`, and so on). Put `Q = ceil(R^C)`. By section 1 there is a rational four-tuple
`p/Q` with max-norm distance to X at most `1/(2Q) <= 1/(2 R^C) < R^-C`
(theorem `closer_than_r_to_minus_c`, for `R^C >= 2`). By section 2 its entries have degree 1
and height at most `(B + 1/2) Q <= (B + 1/2)(R^C + 1)`. Since `H > C`, for `R` large enough
`R^H >= 2(B+1) R^C`, so the height is at most `R^H` (theorem `ceiling_height_below_r_to_h`).
The degree is `1 <= D`. So `p/Q` is an algebraic four-tuple allowed by (H132) at distance
less than `R^-C`. This contradicts (H132). QED.

For the second consequence of note 132 (the interval `R0 <= R <= M^(1/C)` on returning visits)
the same argument gives a contradiction at every integer in that interval, so a return with a peak
`M` with `M^(1/C) >= R0` and spin condition (2) is impossible. This is the form node R uses.

**The hypothesis (CH) is the real content and is not proved here.** Remarks.

- The grid argument gives distance `<= 1/(2Q)` for height about `Q` for *every* X.
  So (H132) can only hold if `C(H) >= H` unless the hypotheses of note 132 are never met. The
  contradiction therefore is exactly the claim that `C(H) < H` is possible.
- In note 132, `C > p + 3`, where `p` is the clock order of note 131. Note 132 section 2 says
  the arithmetic lower bound `R^(-O(l))` of note 125 is "independent of C", but the bound depends on
  the height exponent H: a nonzero value of a degree `l` polynomial in algebraic numbers of
  height `R^H` can be as small as `R^(-O(l H))`. To beat `error_p ~ R^(-(p-2)/2)` one needs `p`
  of size at least `O(l H)`, so `C(H)` grows at least linearly in `H`. Whether the slope is
  below 1 is not visible from note 132 as written. **This is a hand join to r4, named: `C(H) < H`.**
  If the slope is at least 1, section 3 gives no contradiction, and node R needs another route.
  (This reading of note 132 is mine and is not checked by any program.)
  Adversarial note: note 132 section 2 clears denominators of degree-`l` polynomials in data of
  height `R^H`, and `l` is at least 2 for the reconstruction (squares and a square root). If the
  lower bound is `R^(-c l H)` with `c l >= 1/2`, then `p >= 2 c l H + 2` and `C > p + 3` give
  `C(H) > H`, so (CH) would fail and section 3 would give no contradiction. This is a
  heuristic reading, not a proof either way; (CH) stays an open join.
- Dirichlet (J5) is not needed. It would improve the distance for a given height only for
  typical X, not for all X, so it cannot replace the grid.

## 4. Reconstruction of the grid point: heights (proved, by hand)

Setting and formulas of note 132 section 2. Let `X' = p/Q = (q1, q2, u1, u2)`, `Y = (R, 0)`,
`R` a positive integer, masses `m1, m2, m3` positive rational, `m = m1 + m2`, `n = m1 m2 / m`,
`K = m + m3`, `f = m m3 / K`, `c = m3`, `b1 = m2/m`, `b2 = -m1/m`, `|b_i| < 1`. `E` and `L` are
fixed algebraic numbers. Then

    V2 = (L - n (q1 u2 - q2 u1)) / (f R),
    Xi = (2/f) [ E - n ((u1^2+u2^2)/2 - m/|q|) + c sum_i m_i / a_i ] - V2^2,
    V1 = sqrt(Xi),     a_i = sqrt((R + b_i q1)^2 + (b_i q2)^2),   |q| = sqrt(q1^2 + q2^2).

**Hypothesis (D).** `q != 0` and `Xi > 0` (true for the grid point under section 5).

**Standard facts (J4, quoted).** For nonzero algebraic numbers, with `h` the absolute logarithmic
Weil height:

1. `h(a+b) <= h(a) + h(b) + log 2`, and for k terms, `+ log k`.
2. `h(ab) <= h(a) + h(b)`.
3. `h(1/a) = h(a)`.
4. `h(a^2) = 2 h(a)`, so `h(sqrt a) = h(a)/2` for either root.
5. If `a` has degree `d` and the integer primitive minimal polynomial `P`, then
   `h(a) = (1/d) log M(P)`, where `M(P)` is the Mahler measure.
6. The coefficient of `X^(d-k)` in `P = a_d prod (X - a_j)` has size at most `C(d,k) M(P)`,
   because `C(d,k)` counts the products and each is at most `|a_d| prod max(1, |a_j|) = M(P)`.
   So `H(a) <= 2^d M(P) = 2^d e^(d h(a))`. (Proved here. Facts 1 to 5 are the quoted ones.)

Put `T = log((B+1)Q)`, `rho = log R`, `mu = max h` over the rationals `m1, m2, m3, m, n, f, c, b1, b2,
2, 1/2` and `l0 = max(h(E), h(L))`. Constants only depend on the masses, `E`, `L`.

Term by term (each line uses facts 1 to 4):

| Quantity | Bound on h |
| --- | --- |
| `q1 u2 - q2 u1` | `4T + log 2` |
| `V2` | `l0 + 2 mu + 4T + rho + 2 log 2` |
| `V2^2` | twice that |
| `(n/2)(u1^2 + u2^2)` | `4T + 2 mu + log 2` |
| `n m / |q|` | `2T + 2 mu + (1/2) log 2` |
| `s_i = (R + b_i q1)^2 + b_i^2 q2^2` | `2 rho + 4 mu + 4T + 3 log 2` |
| `m_i / a_i` | `rho + 3 mu + 2T + (3/2) log 2` |
| `c sum_i m_i / a_i` | `2 rho + 7 mu + 4T + 4 log 2` |
| bracket `[E - ... + ...]` (4 terms) | `l0 + 10 T + 2 rho + 11 mu + 7.5 log 2` |
| `(2/f) [ ... ]` | add `2 mu` |
| `Xi` | `3 l0 + 18 T + 4 rho + 17 mu + 12.5 log 2` |
| `V1 = sqrt(Xi)` | `1.5 l0 + 9 T + 2 rho + 8.5 mu + 6.25 log 2` |

The addition bounds add the heights of the summands. They are *not* a maximum, since the
summands live in different fields. This is why the exponents are 9 and 2, and not 4 and 1.

**Degree.** Let `F = Q(E, L)` of degree `d_F`. Then `V2` is in `F`. `|q|`, `a_1`, `a_2` are square
roots of rationals, and `V1` is a further square root. So `V1` has degree at most `16 d_F`.

**Theorem R3 (corrected statement, proved).** Let `B >= 0`, `Q >= 1` an integer, `R >= 1` an integer
and `X'` the grid point of any `x` in `[-B,B]^4`. Assume (D). Then

- the entries of `X'` have degree 1 and height at most `(2B+1) Q`;
- `V2` has degree at most `d_F` and height at most
  `H(V2) <= (8 e^(l0+2mu) (B+1)^4 Q^4 R)^(d_F)`;
- `V1` has degree at most `16 d_F` and
  `H(V1) <= ( 2^7.25 e^(1.5 l0 + 8.5 mu) (B+1)^9 Q^9 R^2 )^(16 d_F)`;
- so with `c_* = (2^7.25 e^(1.5 l0 + 8.5 mu) (B+1)^9)^(16 d_F)` and `c' = 16 d_F`,
  all reconstructed entries (`V2`, `V1`, `|q|`, `a_i`) have height at most
  `c_* (Q^9 R^2)^(c')`.

The `|q|` and `a_i` bounds are smaller and absorbed. For V2 the factor 8 is `2 * e^(2 log 2)`,
the `2 log 2` coming from the V2 row. Raising `c_*` is always allowed.

**Proof.** Facts 1 to 4 give the table. Fact 5 gives `M(P) = e^(d h)` with `d = deg a <= 16 d_F`,
and fact 6 gives `H(a) <= 2^d e^(d h) <= (2 e^h)^(16 d_F)` since `h >= 0`. Insert `e^T = (B+1) Q`
and `e^rho = R`. QED.

Sample check (J6): the bound held with margin on all cases tried (not a proof).

**Explicit c, c' as asked.** `c' = 16 d_F` for the exponent, in the variable `Q^9 R^2`;
`c = c_*` above. For the R-free statement of the task, no R-free constants exist (correction B).
If `R <= Q^(1/C)` (as in the application, where `Q = R^C`), then `R^2 <= Q^(2/C) <= Q^2`,
so `H(V1) <= c_* Q^(11 c')`.

## 5. Error of the reconstruction (proved, by hand)

Let `x = X` be the true four-tuple, `X'` the grid point, `delta = 1/(2Q)` the grid error in max
norm. Assume as in note 132:

- (i) `|x_i| <= B`, `|q| >= q0 > 0` (true `q`);
- (ii) the true radicand `Xi >= xi0 > 0` (note 132 (3) gives `xi0 = K'/R`, with `K'` a positive
  constant, for large `R`);
- (iii) `R >= R_* := 2 sqrt(2) (B+1)` and `delta <= min(1, q0/(2 sqrt 2))`.

(a) `|q'| >= q0/2`, because `| |q| - |q'| | <= |q - q'| <= sqrt(2) delta`.

(b) `|V2' - V2| <= (n/(f R)) |q x u - q' x u'|`, and
`|q1 u2 - q1' u2'| <= |q1||u2 - u2'| + |u2'||q1 - q1'| <= delta (2B + delta)`
(theorem `product_difference`).
So `|V2' - V2| <= 2 n (2B + 1) delta / (f R)`.

(c) Error of each part of `Xi`, with `delta <= 1`:

| Part of Xi | Error at most |
| --- | --- |
| `(2/f)(n/2)(u1^2+u2^2)` | `2 n (2B+1) delta / f` (the step `|u_i^2 - u_i'^2| <= delta(2B+delta)` is theorem `square_difference`) |
| `(2/f) n m / |q|` | `(2 n m / f) (sqrt 2 delta)/(q0 q0/2) = 4 sqrt 2 n m delta / (f q0^2)` |
| `(2/f) c sum m_i / a_i` | `8 sqrt 2 c m delta / (f R^2)` (because `a_i, a_i' >= R - sqrt 2 (B+1) >= R/2` and `|b_i| < 1`) |
| `V2^2` | `|V2 - V2'| (|V2| + |V2'|) <= 4 n (2B+1)(|L| + 2n (B+1)^2) delta / (f^2 R^2)` |

Add them, with `R >= 1`:

    |Xi' - Xi| <= Lambda delta,
    Lambda = 2n(2B+1)/f + 4 sqrt 2 n m / (f q0^2) + 8 sqrt 2 c m / f
             + 4 n (2B+1)(|L| + 2n(B+1)^2) / f^2.

(d) If `Lambda delta < xi0`, then `Xi' > 0`, so `V1'` is real and positive, and

    |V1' - V1| = |Xi' - Xi| / (V1' + V1) <= Lambda delta / sqrt(xi0).

With `xi0 = K'/R` this is `|V1' - V1| <= Lambda sqrt(R) delta / sqrt(K')`, and for the scaled velocity
`sqrt(R) V1` the error is `Lambda R delta / sqrt(K')`. This matches note 132's `O(R^(1-C))` when
`delta = R^-C`. (The "clipping" in the task is not used, correction C.)

(e) So the Lipschitz constants are: `Lambda_V2 = 2n(2B+1)/(f R)` in `V2`, and `Lambda/sqrt(xi0)` in `V1`.
The conditions on `Q` are `delta = 1/(2Q) < xi0/Lambda` and
`delta <= q0/(2 sqrt 2)`, that is `Q > Lambda/(2 xi0)` and `Q >= sqrt 2 / q0`. With `xi0 = K'/R`
the first reads `Q > Lambda R/(2 K')`, which holds for `Q = ceil(R^C)` and `C > 1`, `R` large.

## What is shown, and what is not

Shown (by hand, with the pieces above checked in totum):
rounding, height of the grid point, the contradiction step given (H132) and (CH), the heights
of the reconstruction and the error constants.

Named hand joins and sorries:

- `nearest_integer_exists`: definition of the floor.
- `weil_sum_product_inverse_root` and `naive_height_from_weil`: standard height facts, quoted.
- `r3_reconstruction_height`: the table of section 4. Its sums are checked by the program; the
  quoted facts and the reading J8 are what it rests on.
- **(CH): `C(H) < H` for some H.** Not shown, and not visible from note 132. Without it, section 3
  does not prove a contradiction. It is the hypothesis `r4` must supply.
- (H132): note 132's own conclusion, itself conditional on first-leg results (note 132's text).

## Status

`proved-conditional`. Part 1 is proved as stated. Part 2 is corrected (A, B, C) and proved in
the corrected form. The use in node R is proved *given* (H132) and (CH), with correction D:
the reconstruction is not needed for it.
