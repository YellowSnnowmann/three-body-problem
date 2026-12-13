# h5-mech-k3-k7-n08-linear: the linear amplitude bound, and k >= 1 - e0

Serves **K7-N08** of [K7-MICRO-LEDGER](K7-MICRO-LEDGER.md), the row the source leaf
[h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md) marked
"none (already checked)". It was not checked. Its program checked only the square

    (a c + b s)^2 <= e0^2                                     (amplitude_lower_bound_is_minus_e0)

while the docstring named the linear consequence `a c + b s >= -e0`, and the clock proof
(section 9 there) uses the further consequence `k = 1 + a c + b s >= 1 - e0`. This leaf proves
those two claims, exactly, with no new hypothesis and no `sorry`.

**Status: proved.** All four claims are machine-checked for every case by
[h5-mech-k3-k7-n08-linear.chem.py](h5-mech-k3-k7-n08-linear.chem.py); `--sorries` lists
nothing. There is no hand join, no float, and no reduction. The hypotheses below are the
obligation's own hypotheses; the square bound is in addition re-derived from the two
sum-of-squares identities, so this leaf does not even need the earlier square check as an
input.

**Joins by reading: none.** Every symbol is a real number; every inference is chemlean's own
arithmetic or its `if` sign case, whose trust is the certificate rule of
[the cases spec](../../../chemlean/docs/specs/cases.md) and not a hand step.

## 1. Statement

Let `a, b, e0, c, s` be reals with

    e0 > 0,     a^2 + b^2 = e0^2,     c^2 + s^2 = 1,     (a c + b s)^2 <= e0^2.

Put `x = a c + b s` and `k = 1 + x`. Then

    (i)   (a c + b s)^2 <= e0^2;                (the square, re-derived)
    (ii)  a c + b s >= -e0;
    (iii) k >= 1 - e0;
    (iv)  k >= 1 when x >= 0.

Claims (ii) and (iii) are the two the old docstring named but did not show. Claim (i) records
that the square is not an extra assumption: it follows from the two circular identities.

The symbols are the source leaf's: `a = r0 - 1`, `b = y0`, `e0 = sqrt(1 - |s0|^2)`,
`c = cos tau`, `s = sin tau`. Nothing in this leaf uses that provenance; the five numbers are
arbitrary reals meeting the four hypotheses.

## 2. The square bound follows from the two identities (i)

The Lagrange identity in two dimensions gives the exact polynomial identity

    (a^2 + b^2)(c^2 + s^2) - (a c + b s)^2 = (a s - b c)^2.

The right side is a square, hence `>= 0`. Substituting `a^2 + b^2 = e0^2` and
`c^2 + s^2 = 1` gives `e0^2 - (a c + b s)^2 >= 0`, which is (i). This is
`cauchy_square_bound`; the program is given the two identities and the hint `a s - b c`,
which is the square the search must complete.

## 3. From the square to the linear bound (ii)

The passage from `x^2 <= e0^2` to `x >= -e0` needs `e0 > 0`; without it the claim is false
(`e0 = 0`, `x = 0` is still fine, but `e0 < 0`, `x = 0` has `x^2 <= e0^2` and `x < -e0`).
The proof takes the sign of `x`, as [cases](../../../chemlean/docs/specs/cases.md) describes.
The claim is written before the `if`, so the same claim is shown on both paths and kept with
neither side assumed.

**Case x >= 0.** Then `-e0 < 0 <= x` because `e0 > 0`. So `x >= -e0`.

**Case x < 0.** We show `e0 + x >= 0`. Suppose not, i.e. `D = -(e0 + x) > 0`. Since `x < 0`
also `-x > 0`, and `e0 > 0`. The three strict facts `e0 > 0`, `-x > 0`, `D > 0` multiply, and
the identity

    (e0^2 - x^2) + e0 D + (-x) D = 0

holds as a polynomial identity:

    (e0^2 - x^2) + e0 (-(e0 + x)) + (-x) (-(e0 + x))
      = e0^2 - x^2 - e0^2 - e0 x + x e0 + x^2 = 0.

The first term `e0^2 - x^2` is `>= 0` by hypothesis; the other two are products of strict
positives, hence `> 0`. A sum of a nonnegative term and positive terms cannot be `0`. This
contradiction rules out `D > 0`, so `e0 + x >= 0`, i.e. `x >= -e0`.

This is a polynomial certificate, not a monotonicity rule. No square root is taken, no
`|x| = sqrt(x^2)` is used, and no order rule for roots is assumed. The proposed fallback of
isolating a missing sqrt/absolute-value comparison is therefore unnecessary: the search finds
the certificate above, and `_adds_up` multiplies it out and checks it. The program's `--evidence`
output lists both paths (`a c + b s >= 0` and `- a c - b s > 0`) as shown; neither is an empty
path.

## 4. The shifted bound (iii) and the nonnegative case (iv)

Claim (iii), `k = 1 + x >= 1 - e0`, is claim (ii) shifted by `1`: `1 + x >= 1 - e0` is exactly
`x >= -e0`. `k_lower_bound` proves it directly by the same sign case, so its proof does not
depend on the earlier theorem being instantiated. On the `x >= 0` path the stronger
`1 + x >= 1` holds, because `x >= 0`; this is `k_at_least_one_when_nonnegative`, and it is the
`k >= 1` step of the source leaf's section 10.

## 5. What this closes and what it does not

* **Closed.** K7-N08's linear consequence. The old gap -- a docstring naming
  `a cos + b sin >= -e0` and `k >= 1 - e0` while the program checked only the square -- is
  gone. Both are now theorems, exact, for every case, with no sorry.
* **Not in this leaf.** The source leaf's other inputs (the amplitude identity
  `(r0 - 1)^2 + y0^2 = 1 - s^2`, the forcing bound, the clock calculus) are unaffected and
  stay in their own leaves. This leaf takes only the four scalar hypotheses above.
* The constant `157` in the source's `r(tau_m) <= 1 - e0 + 157 lambda` is not touched; the only
  thing supplied here is `k >= 1 - e0` and `k >= 0`.
* Under the [H-README](H-README.md) strict rule, the leaf has no `sorry`, no hand join and no
  open reduction. Independent second-agent review is a separate workflow step and is not
  claimed by this file.

## 6. Sources, and whether they were read

* [h4-k7-clock-direct-sundman-oscillator.md](h4-k7-clock-direct-sundman-oscillator.md):
  **read**, sections 0 through 14. Section 10 is the gap; section 9 uses `k >= 0`.
* [h4-k7-clock-direct-sundman-oscillator.chem.py](h4-k7-clock-direct-sundman-oscillator.chem.py):
  **read**, its header and the section-5 theorems `amplitude_lower_bound_is_minus_e0` and
  `minimum_of_the_gap_is_attained`, which check only the square and the equality at the
  opposite phase.
* chemlean [docs/specs/language.md](../../../chemlean/docs/specs/language.md) and
  [docs/specs/cases.md](../../../chemlean/docs/specs/cases.md): **read**. They define
  `unknown`, `given`, `show`, `using`, and the `if` that takes cases.
* No paper, note, or sibling leaf is used as a premise. No float run is used. Every number is
  exact.

## 7. Checks run

    uv run chemlean three_bodies/leaves/h5-mech-k3-k7-n08-linear.chem.py
      ok (4 theorems; resting 4 on assumptions)
    uv run chemlean --sorries three_bodies/leaves/h5-mech-k3-k7-n08-linear.chem.py
      ok (4 theorems; resting 4 on assumptions)     -- lists no sorry
    uv run chemlean --evidence three_bodies/leaves/h5-mech-k3-k7-n08-linear.chem.py
      four theorems; amplitude_linear_lower_bound and k_lower_bound each list
      both paths 'a c + b s >= 0' and '- a c - b s > 0', both shown
    uv run ruff check three_bodies/leaves/h5-mech-k3-k7-n08-linear.chem.py
      All checks passed!
    uv run ruff format --check three_bodies/leaves/h5-mech-k3-k7-n08-linear.chem.py
      1 file already formatted

The "resting on assumptions" count is the four hypotheses `e0 > 0`, `a^2 + b^2 = e0^2`,
`c^2 + s^2 = 1`, `(a c + b s)^2 <= e0^2` (and, in the two support theorems, the narrower
givens named in their `--evidence` lines). These are exactly the obligation's hypotheses, not
extra assumptions.
