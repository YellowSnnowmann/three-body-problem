# r2-g6c H64. The no-crossing exclusion without a bare compactness step

Leaf of H64 in [LEAF_B.md](../../LEAF_B.md), round 2. Kind: new-math.
Program: [r2-g6c-h64-no-crossing-exclusion.chem.py](r2-g6c-h64-no-crossing-exclusion.chem.py)
(six theorems, three named `sorry` in the last one, none else).

**Status: reduced.** Not proved. The statement is well posed and not false as far
as I can tell. What I show:

1. The contradiction in note 185 section 5 is used **only** to localise a traverse
   in a fixed neighbourhood. The step after that (the crossing) is a direct
   implication and has no sequence in it. So the compactness is not spread
   through the proof (section 2).
2. The localisation is a chain of four estimates. For each, a quantitative
   version exists in this tree or follows from one, so the contradiction can be
   replaced by explicit thresholds, as soon as the `O(.)` constants of the notes
   are given names (section 3).
3. One real small correction and one new explicit threshold (sections 3 and 4).
4. What stays open, as strictly smaller statements (section 6).

## Joins made by reading, and sources

No float is used anywhere in this leaf.

* **Note 185** sections 1 to 5: **read in full** (the task text names 1 and 5).
  Its estimates (1) to (6) are used as given. I did not rederive them.
* **Note 184** sections 1, 2, 5: **read.** Section 2 is the localisation.
* **Note 100** sections 1 to 5: **read.** Not rechecked.
* **Note 183**: only the lines quoted by 184 and by leaf h331 (rates for `D0 C`,
  `D0 phi`, `u = b/p^2`). **Quoted, not read in full.** Nothing rests on more.
* **Note 184 section 5, leaf h5-graph-crossing-contradiction** (Z1 to Z6, P1 to P5):
  headers and joins **read**. Used as the hypothesis EXCL below.
* **Leaves h321 and h331**: statements and joins **read.** Used as stated, with
  their own joins inherited (frozen model; rates of 183 (2)).
* **Leaf r2-g2-joint-regime-d-equals-p-to-s**, section 0: **read.** It records
  that the graph constants of note 184 are `O_d`, and that H6 contains
  `d = exp(-a/p^3)`. I rely on that remark and on nothing else in it.
* Textbook, not looked up: `exp(y) >= y^4/24` for `y >= 0`.

Joins that **no program here checks**:

* **J1.** The four localisation estimates as hand arguments in the notes, with
  `O(.)` constants kept as symbols (section 3).
* **J2.** The orbit-to-frozen-model step in h321 (errors in `m`, `A`, rotation
  rate, residual). Inherited.
* **J3.** EXCL (section 2). It is the uniformity of the graph construction for
  `exp(-a/p^3) <= d <= d0`. This is the weakest point and I do not touch it.
* **J4.** Drift of `j = t/d` per circuit, `s <= C p^-5 exp(-(b0-a)/p^3)`
  (note 185 section 3 and (6)).

## 1. The statement, as I read it

Notation of note 185. `t` is the centred action coordinate, `j = t/d`,
`h* = exp(-a/p^3)`.

**H64.** There exist `a, d0, eta, p0 > 0` such that for `0 < p < p0`,
`|E + 1/2| <= eta p^2` and `h* <= d <= d0`, no safe segment goes from
`t = 5d` to `t = 2d` or the reverse.

Reading it as a statement about prefixes of length at least 40 (note 185
section 1) is what H65 already does. I keep that reading.

**All hypotheses are monotone.** If H64 holds with `(a, d0, eta, p0)`, it holds
with any smaller `d0, eta, p0` (and the same `a`). Chemlean:
`hypotheses_are_monotone_so_thresholds_may_be_shrunk`. This matters because a
proof may take a minimum of finitely many thresholds, each from one step.
The number `a` is monotone the other way: `h* = exp(-a/p^3)` grows as `a` falls, so
the range of `d` shrinks. H64 for `a` implies H64 for any smaller `a`. A *large*
`a` is the hard case, and the proof needs `a (B + J + 10) < b0`, an upper bound.

## 2. Where the sequence is used

Negating H64 for a fixed `a`: for every `n` there are `p_n, eta_n, d_n` and a
safe segment with `p_n < 1/n`, `|E+1/2| <= p_n^2 / n`, `h*(p_n) <= d_n <= 1/n`
that goes from `5 d_n` to `2 d_n` or back. (Take `eta = d0 = p0 = 1/n`.)
Hence `p_n, eta_n, d_n -> 0`, as in note 185.

**Order of constants.** The proof has two parts.

* **EXCL (delta).** There are `a, p1 > 0` (and constants of the graph
  construction `kappa, M, J, B, b0`) such that: for `p < p1`,
  `h* <= d <= d0*` and a safe segment whose points with `j in [5/2, 9/2]` all lie
  in the `delta`-neighbourhood `N_delta` of the two points
  `u1 = u2 = v = 0, phi = 0 or pi` (note 184 (1), `u = b/p^2`), the
  segment cannot go from `j = 5` to `j = 2` or back. No sequence appears.
  This is note 185 section 5 from "In the fixed neighborhood" and
  [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md).
* **LOC (delta).** For this `delta` there are `eta, d0, p0 > 0` such that every
  traverse as in H64 has all its points with `j in [5/2, 9/2]` in `N_delta`.

H64 is EXCL(delta) with LOC(delta), for one `delta = delta_0`, where `delta_0`
depends on the graph construction only and **not** on `p, d, eta`.
The order is: `delta_0` and the graph constants, then `a` (from
`a (B + J + 10) < b0`), then LOC. There is no circularity as long as the
constants of EXCL do not use `d0, eta, p0`. By monotonicity (section 1), EXCL
holds for any smaller `d0`, so this is only a matter of bookkeeping.

So the contradiction in note 185 section 5 proves LOC, and nothing else.

## 3. LOC without a sequence

LOC is the chain below. Each link is an implication
"`x_i` small `=>` `x_{i+1}` small". I give for each link what I read, the explicit
modulus if one exists, and what is missing.

**L1. Binding and eccentricity.** `|b|/p^2 <= mu` and `|A| >= 1 - nu`, with
`mu, nu` small if `eta, d0` are small.

* Correction to note 184 section 1. It says `|b| <= C d p^2`. With
  `E + 1/2 = o(p^2)` the inner action is `I = I_inf + p^2 t` with
  `I_inf = 1 + p^2 iota`, `|iota| <= eta`. So `|I - 1|/p^2 <= eta + 6 d0`
  (chemlean: `binding_scale_uses_eta_and_d`). The honest bound is
  `|b| <= C (eta + d) p^2`, not `C d p^2`. For H64 only `b/p^2 -> 0` is used, and
  that is what note 185 section 5 writes. So the argument is not affected.
  But with `h* <= d` one has `d` much smaller than `eta` possible, and the
  estimate with `d` alone would be false.
* The inner periapsis floor term `O(R^-3)` (note 89 (3)) is `O(p^6 xi^3)`. It is
  below `p^2 eta` when `p` small. This is a hand join. For `|A|`: note 185 (3)
  gives `e^2 = 1 - 2 q0 D(t)/(rho K) - O(p^4)`, so `1 - e = O(d + p^4)`.
  **Remark:** `p^4` may exceed `d`. This is fine for `e -> 1` but means the
  small parameter for `|A| -> 1` is `max(d, p^4)`, not `d`.

**L2. Alignment.** The leaf [h321](h321-secular-alignment-algebra.md) gives, in the
frozen model, for a window of length `T`:
`S^2 >= kappa(T) d_k^2`, `kappa(T) = min(1/64, T^2/(160 pi^2))`, with `d_k` the
sine of the angle between `k` and the line of `A` and `|c| <= d_k`. This **is** an
explicit modulus. Here `S` is the sup of the scaled torque residual over the window.
In the orbit `S <= mu' + Ce p`, where `mu'` bounds `u = b/p^2` through the fast
rows of note 183 (2) and `Ce` is the rate-error constant.
Chemlean: `alignment_modulus_with_error_budget`. With `r = sqrt(kappa)`,
`mu', Ce p <= delta r / 2` imply `d_k <= delta`.
So the thresholds are `p <= delta r / (2 Ce)` and `eta + 6 d0 <= (delta r / 2 C_u)`.
The limit that note 184 takes ("`|c| -> 0`", "`k` approaches the line of `A`")
is thus a **named inequality**, not a compactness argument. Missing: values for
`Ce` and `C_u` (J1, J2).

**L3. `c = O(p)`.** Note 100 section 4. If `|c| >= K p`, the window of length
`1/|c|` in `s = p^2 tau` turns `k` by about one radian (h321 with `T ~ 1`),
and `c` and `A` change by `O(p / |c|)`. This contradicts L2 for `K` large. So the
contradiction is again an inequality in `K, Ce`. Missing: the value of `K`.
(Hand join, as in note 100.)

**L4. `v -> 0`.** Leaf [h331](h331-spin-mismatch-vanishes.md) gives `v` small
from `phi` within `eps` of `pi Z` on a window of fixed `s`-length, with
constants `M, c1, eps0` from the rates `D0 C = O(p^4)`, `D0 phi = C - sigma p + O(p^3)`.
Quantitative already, stated there.

**L5. Windows fit.** Each window above lies in `j in [5/2, 9/2]` plus buffer.
The window in L3 has `s`-length at most `1/(K p)`, that is at most
`Cw p^-6` circuits (circuit `Delta = 2 pi a0 p^3`, `s = p^2 tau`;
`Cw = 1/(2 pi K a0)`). The drift of `j` per circuit is
`s_c = Cs p^-5 exp(-(b0 - a)/p^3)` (J4). New explicit threshold, which note 185
section 5 leaves as "slightly smaller buffers":

> If `beta = b0 - a > 0` and `p <= beta^4 / (48 Cs Cw)`, then the window moves
> `j` by at most `1/2`.

Chemlean: `buffer_threshold_from_the_exponential` (`exp(y) >= y^4/24` as
hypothesis) and `window_stays_inside_the_buffer`. The sorry for the series is
named in the last theorem.

**What this gives.** With the `O(.)` constants renamed, LOC(delta) holds for
`p <= p_LOC(delta)`, `eta + 6 d0 <= m_LOC(delta)`, both explicit minima of
quantities in L1 to L5. Then `eta, d0, p0` in H64 are `m_LOC`, `m_LOC`, `min(p_LOC, p1)`.
The contradiction in 185 is not needed. It replaced these inequalities by "choose a
subsequence", which hides the dependence of thresholds on `delta`.

I do **not** claim LOC is proved. L1 to L4 rest on hand estimates in 100, 183,
184 and 185 with unnamed constants. The claim is that the *form* of the
argument is effective once those are named.

## 4. What "ineffective" really means here

There are three sources of ineffectiveness in H64, and the sequence argument is
not among them.

* **(i) `b0`.** The exponential rate in the averaging (note 185 (1), from
  note 52). `a` depends on `b0`, `B`, `J` by `a (B + J + 10) < b0`. If `b0` is not
  given, `a` is not given.
* **(ii) The graph constants** `kappa, M, J, B` and `delta_0` (note 184 section 3,
  the leaf r2-g2 family). These were `O_d` in note 184. Note 185 claims only
  powers of `1/eps`. That is the content of EXCL(delta) and J3.
* **(iii) The `O(.)` constants in L1 to L4.**

(i) to (iii) are the same kind: unwritten constants. A proof that writes all
of them gives an effective `a, d0, eta, p0`. H64 as stated is then effective,
and the "ineffective" remark in LEAF_B.md comes only from the notes, not from
a logical obstacle. I do not know whether (ii) can be made uniform in `d`.
It is the one place where the lower limit `exp(-a/p^3)` really matters, since
there the losses are powers of `1/d`, up to `exp(a/p^3)` times a polynomial in
`1/p`, and one must beat them by `exp(-b0/p^3)` from F.

## 5. Checks of the other joins of note 185 section 5

* "Both angular windows needed in note 184 section 2 exist at each point of
  `j in [5/2, 9/2]`": by L5, once the buffer is explicit.
* "The angular clocks in the two coordinate systems have ratio `1 + O(p^6)`":
  used only to transport alignment from one coordinate system to the other, and
  it needs only that the ratio tends to one. Not rechecked.
* "Places the entire central traverse in the fixed neighbourhood of a single
  sign": the sign of `phi in {0, pi}` is locally constant by continuity of `phi`
  on a connected portion. Between two points of `j in [5/2, 9/2]` the traverse
  is connected in `j` but the points of the orbit are discrete. Per-circuit
  changes of `phi` are `O(p)`, which is below the distance `pi` between the two
  signs, so the sign cannot jump. Hand argument, not rechecked in the notes.
* "The comparison orbit would cross the circle near 7/2": this is EXCL, not
  LOC. It needs the endpoints near `5d` and `2d` after discarding the ends
  (leaf h5-graph-crossing-contradiction, Z2, Z6).

## 6. Smaller precise statements that remain open

**S1 (L1).** With constants named: `|b|/p^2 <= C_b (eta + d)` and
`1 - |A| <= C_A (d + p^4)` on every safe prefix point with `j in [2, 5]`,
`p < p_1`. Sources: note 89 (3), note 185 (2) and (3).

**S2 (frozen-model error).** The orbit satisfies the h321 hypotheses with
residual error `Ce p` on every window of `s`-length `T <= 1/(K p)`, with `Ce, K`
named. Source: note 100 section 4 and note 183 (2).

**S3 (L4 rates).** `D0 C = O(p^4)` and `D0 phi = C - sigma p + O(p^3)` on
`j in [2, 5]` for `d >= h*`, with named constants. Source: note 183 (2).

**S4 (EXCL).** For `delta_0` fixed, there are `a, p1, d0*` with H64's crossing
excluded for orbits in `N_delta0`, `h* <= d <= d0*`, constants of the graph
(`kappa, M, J, B`) independent of `d` in that range up to powers of `1/eps`.
Sources: note 184 sections 3 to 5, note 185 sections 3 to 5. **This is the
statement on which H64 really depends.** It is open in the same sense as the
r2-g2 leaves.

**S5 (drift in j).** `s_c <= Cs p^-5 exp(-(b0 - a)/p^3)` per circuit, with
`Cs` named. Source: note 185 (6).

Then H64 follows with `p0 = min(p1, p_LOC)`, `eta`, `d0 = min(d0*, m_LOC)`. The
step from S1 to S5 to H64 is the argument of sections 2 and 3. Its only
non-explicit part is the dependence of `p_LOC` on `delta_0`, and that is made
explicit by L1 to L5.

## 7. Summary

* H64 is not refuted. Its quantifiers are fine, and monotone in
  `(eta, d0, p0)`.
* The contradiction proves LOC only. LOC can be written as an explicit chain,
  with moduli from h321 (alignment) and h331 (`v`), and one new scalar threshold
  (the buffer, L5).
* One slip found: note 184 section 1 writes `|b| <= C d p^2`; it should be
  `C (eta + d) p^2` (L1). It does not harm the argument.
* The remaining gap is S4 (uniformity of the graph construction in `d`), plus
  the naming of constants in S1 to S3 and S5. The proof is therefore **not**
  closed, and "reduced" is the status.
