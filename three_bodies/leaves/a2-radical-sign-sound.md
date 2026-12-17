# A2: `radical_sign` is sound

Status: **proved-conditional**. Everything is shown except Lemma a1, which is a named
hand join and a named `sorry`.

## Joins made by reading, and sources

- **J1 (Lemma a1).** If x_1..x_k are positive rationals, no two with a rational square
  ratio, then sqrt(x_1)..sqrt(x_k) are linearly independent over Q. Not proved here.
  Named source: Besicovitch, "On the linear independence of fractional powers of
  integers" (1940). **Quoted by name only, not read.** Nothing rests on its text; the
  classical proof (Galois group of Q(sqrt p_1, .., sqrt p_m) is (Z/2)^m, sign characters
  separate the square-free classes) is the one in `LEAF_B.md`, node D to Q.
- **J2.** `math.isqrt(n)` is floor(sqrt(n)) for integer n >= 0. Python docs, read.
- Sources read: `three_bodies/b_radical_sign.py` (read in full), `_rational_sqrt` in
  `three_bodies/b_critical_energy.py` (read). `b_high_binding.py` was not read in detail
  and nothing here depends on it.

## What the code does

`radical_sign(terms)` takes pairs (a, x). Pairs with a = 0 or x = 0 are dropped.
For each remaining pair it scans the representatives found so far. If
`_rational_sqrt(x / rep)` is a rational r, it adds a*r to the coefficient of rep.
Otherwise x becomes a new representative. Pairs whose merged coefficient is 0 are dropped.
If none are left it returns 0. Else it loops with b = 16, 32, 64, ...:

    S_b = sum a_i * isqrt(floor(x_i * 4^b)),   stop when |S_b| > sum |a_i|, return sign(S_b).

(The code uses `(x.numerator << 2b) // x.denominator`, which is floor(x * 4^b).)

## Preconditions (stated claim, made precise)

- Each a_i is a `Fraction` or int; each x_i is a **`Fraction`**, x_i > 0 (x_i = 0 is
  tolerated and dropped). If x_i is a plain `int` the division `x / rep` is a float and
  `_rational_sqrt` fails on it. So "x_i positive rational" means `Fraction`. This is the
  one correction to the statement as given; every caller in the repo passes `Fraction`.
- "Returns 0 exactly when every merged coefficient is 0" is a statement about the code and
  is true by reading: the only `return 0` is the empty list after dropping zero merged
  coefficients. The link to the true value being 0 needs a1 (below).

## Theorem

Let V = sum a_i sqrt(x_i) (the true real value). Then:

1. (merge) Let r_ij = sqrt(x_i / x_j). If it is rational, sqrt(x_i) = r_ij sqrt(x_j), so
   replacing (a_i, x_i) by (a_i r_ij, x_j) leaves V unchanged. After the merge pass, the
   representatives are pairwise not in rational square ratio.
2. (value zero) Assuming a1: V = 0 iff all merged coefficients are 0. The code returns 0
   iff all merged coefficients are 0.
3. (stop test) If the loop returns at b, the result is sign(V).
4. (termination) Assuming a1: if some merged coefficient is nonzero the loop returns.

## Proof

**Merge.** `_rational_sqrt(v)` returns the exact rational sqrt of v >= 0, or None: it takes
isqrt of numerator and denominator of the lowest-terms Fraction, and accepts only if both
are exact squares. v = p/q in lowest terms is a rational square iff p and q are both
squares (p, q coprime; if p/q = (m/n)^2 in lowest terms then p = m^2, q = n^2). So the
test is exact. "x/y is a square of a rational" is an equivalence relation on positive
rationals (reflexive 1, symmetric by inverse, transitive by product). The scan puts x in
the class of the first representative it matches. Since representatives are pairwise
inequivalent, a match, if any, is unique, so the scan order does not matter. The key rep
is a Fraction, so an equal x hits factor 1 on the first test. The coefficient moved is
a * sqrt(x/rep), because sqrt(x) = sqrt(x/rep) sqrt(rep). Hence V is preserved. Dropping
pairs with zero coefficient or x = 0 also preserves V. This proves 1.

**Bracket.** Fix x = p/q > 0, b >= 0, N = x * 4^b, n = floor(N) (this is exactly the
integer the code computes), s = isqrt(n). Then s^2 <= n <= N. Also n < (s+1)^2 since
isqrt is the floor, and N < n + 1 <= (s+1)^2 because n < (s+1)^2 is an integer
inequality. So s^2 <= N < (s+1)^2. Taking roots, with sqrt(N) = sqrt(x) 2^b:

    0 <= sqrt(x) 2^b - s < 1.

(Exact grid check of s^2 <= N < (s+1)^2: `floor_root_brackets_the_root`.)

**Stop test (3).** Let D = sum |a_i| over the merged terms. Then
2^b V - S_b = sum a_i (sqrt(x_i) 2^b - s_i). Each bracket is in [0, 1), so
|2^b V - S_b| <= sum |a_i| * 1 = D. (The strict inequality would also hold when D > 0;
we only need <=.) If |S_b| > D then |S_b| - D > 0, so 2^b V = S_b + (error with abs <= D)
has the sign of S_b, and 2^b > 0. So sign(V) = sign(S_b). This holds for the merged
terms; by 1 it equals the sign of the original sum. This uses neither a1 nor the merge
having been complete. It is sound for any list. The code returns 1 if S_b > 0 else -1 and
|S_b| > D >= 0 rules out S_b = 0. This proves 3.

**Termination (4).** By a1 and 1 the merged sqrt(rep)s are independent, and some
coefficient is nonzero, so V != 0. Let m = |V| > 0. Choose b with 2^b m > 2D. Then
|S_b| >= 2^b m - D > D, so the test fires at that b. b doubles from 16, so it reaches
some b' >= that bound after finitely many steps, and the test is already true at any b
with 2^b m > 2D, so the loop halts at or before then. Note a1 is needed only here and for
the statement "V = 0 iff all merged coefficients 0" (part 2). Without a1, with all
merged coefficients zero the code still returns 0 correctly (V = 0 trivially), and every
returned nonzero sign is correct (part 3). The only thing a1 buys is that the loop does
not run forever on a nonzero-coefficient list with V = 0, and that is exactly what a1
rules out. That is part 2's "only if": if merged coefficients were not all zero but V = 0,
the loop would never halt, since |S_b| <= 2^b |V| + D = D.
This proves 4, and 2.

## What is not shown

- Lemma a1 itself (J1). Since 2026-12-17 it is no copy here:
  `a_nonzero_sum_halts_and_zero_returns_zero` calls a1's `sqrt_independence` (the
  statement of a1's md section 1, with its reduction to squarefree integers and its zero
  test), and `--sorries` lists only that one, at its place in a1. The termination of
  part 4 is checked: `a_stop_test_that_never_fires_leaves_the_value_zero` shows, with
  `for_each_n`, that |S_b| <= D and |2^b V - S_b| <= D at each b give V = 0. A variant
  without the bracket is refused.
- Running time. The bound on b is log2(2D / m); m can be tiny (root separation), so the
  loop may need many doublings. Nothing claims a bound. Termination only.
- The numbers the totum file checks are grids and named cases (see below). They are
  evidence and do not substitute for the proof above.

## Regression cases (in `a2-radical-sign-sound.totum.py`, all pass)

- sqrt 2 + sqrt 8 - 3 sqrt 2 = 0; sqrt 12 - 2 sqrt 3 = 0; sqrt(1/2) - sqrt(2)/2 = 0.
- 3 + sqrt 5 - 5 > 0 (sqrt 5 > 2).
- 3 sqrt 2 + 2 sqrt 3 - sqrt 30 > 0: the square of the first two is 30 + 12 sqrt 6 > 30.
- sqrt 2 + sqrt 3 - sqrt 5 > 0; the negation of the sqrt 30 case is < 0.
- Close calls: 99 sqrt 2 - 140 > 0 (19602 > 19600); 70 sqrt 2 - 99 < 0 (9800 < 9801).
- Two-radical grid against an independent oracle that compares a^2 x with b^2 y.

## Two things I did not do, because the brief says write only the two new files

- **Docstring.** `b_radical_sign.py` has two consecutive docstring lines in `radical_sign`.
  The first is a second string expression and does nothing. Proposed fix, no other
  change: delete the line `"""Compare a sum of rational multiples of nonnegative square roots with zero."""`
  and keep `"""Sign of a sum of coefficients times positive square roots."""`.
- **pytest file.** The cases above live in the chem file, which `uv run totum` runs.
  If a `tests/test_b_radical_sign.py` is wanted, copy the same lists. Not added.

Commands run: `uv run totum three_bodies/leaves/a2-radical-sign-sound.totum.py` (exit 0, no
theorem fails; it reports "not finished" because one theorem rests on the a1 sorry) and the same
with `--sorries` (one sorry, a1). In the chem file `F` is fluorine in
totum, so Fraction is imported as `Q`.
