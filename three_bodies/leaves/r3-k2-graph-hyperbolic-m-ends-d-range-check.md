# r3-k2-graph-hyperbolic-m-ends-d-range-check. The corrected chart through its consumers, for the whole d range

Round 3 leaf, kind reduction. It serves k2-graph. Program:
[r3-k2-graph-hyperbolic-m-ends-d-range-check.chem.py](r3-k2-graph-hyperbolic-m-ends-d-range-check.chem.py)
(24 theorems; 5 `sorry`, of which 2 are textbook and 3 are E1, E2, E3 of a sibling leaf).

**Verdict: reduced, and sharper than the first attempt.** For every `d` in `[exp(-a/p^3), d0]`,
S4 takes from the shear chart only (a) to (d) of the corrected lemma, at four places. These need
one statement R about the error `e = (e1, e2)` of the graph map. This pass goes further in three ways:

1. **The exponent drops from 48a to 6a.** The first attempt used `M_tw^32` in claim (d). The
   sibling leaf [r3-k2-graph-faa-di-bruno-exponent-improvement](r3-k2-graph-faa-di-bruno-exponent-improvement.md)
   proves (by hand) `||phi||_C4 <= C4 M_tw^4 ||e||_C5`. With it, R needs only
   `||e||_C5 <= K exp(-beta/p^3)` with **`beta > 6a`**, not `beta > 48a` (section 3).
2. **R is no longer a primitive.** It follows from E1, E2, E3 of
   [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md) when
   **`a < 2 c0/29`** (`c0` the d-free rate of E1). That leaf left this C^4 case "not worked out".
   The H6 cutoff `a = c0/(B+J+11)` meets it with no condition on `B`, `J` beyond `J >= 7`, which
   the sources already give. The old demand `B + J > 38` is gone (section 5).
3. **The lift from U to B needs no covering-space theory.** It is built by hand, from uniform
   continuity and a telescoping sum (section 4.3). The lifting criterion (a `sorry` before) is
   replaced by Heine-Cantor, a smaller textbook step.

Two corrections to the task text stand (from the first attempt, re-checked here):

- **"r strictly monotone in j gives the lift" is not right.** Monotonicity gives injectivity, the
  graph form `j = c(lambda)` and the location. The lift comes from C^0 smallness of `e1` mod 1.
- **The bound is not `M ||e2||_C4`.** It is `M_tw N` for (c) and `M_tw^4 ||e||_C5` for (d), and
  `e1` counts, not only `e2`. The letters `M, J, B` of note 184 (fixed integers) are not the twist
  size. Below: `M_tw` is the twist size; `M_184`, `J_184`, `B` are the note's integers.

## Joins by reading, and sources

| Source | Status |
|---|---|
| ROUND2.md, G3 section | **read** |
| r3-k2-graph-shear-chart-relative-c1.md ((a) to (c), (H1) to (H4)) | **read in full** (first attempt); its summary in section 1 re-checked |
| r3-k2-graph-decision-relative-hypothesis.md (Lemma D, claim (d)) | **read in full** (first attempt) |
| r3-k2-graph-faa-di-bruno-exponent-improvement.md (q = 4) | **read**: sections 0 to 8. Its 3 program sorries are hand proofs there, which I followed but did not redo |
| r3-k2-graph-exp-small-drift-in-nf-chart.md (E1, E2, E3, loss 17/2) | **read in full** |
| r3-k2-graph-exp-threshold-arithmetic.md (cutoff, B + J > 38, variant d^-B) | **read**: header, sections 1, 2, 4, 5, 6 |
| r3-k2-graph-twist-size-five-derivatives.md (M_tw) | **read**: header and joins only |
| r3-k2-graph-obstruction-d-below-exp-threshold.md | **read**: header and section 1 only. Nothing rests on it |
| r2-g3-graph-map-embeds-band.md (step 5) | **read in full** (first attempt) |
| r2-g3-barrier-from-extension.md (S, location) | **read in full** (first attempt) |
| r2-g3-circle-location-and-graph-form.md | **read in part** (header, joins, section 1) |
| r2-g6c-h64-no-crossing-exclusion.md (EXCL, S4) | **read**: sections 1, 2, 6, 7 (first attempt) |
| r2-g4-stokes-intersection.md | **read**: sections 1 and 2 (start) |
| r2-g4-embedding-injective.md, r2-g4-c4-composition-bound.md | **searched only** (`grep` for chart uses), not read in full |
| r2-g4-herman-statement-read.md, r2-g4-threshold-float-sanity.md | **header only**: Herman's threshold is a small fixed constant |
| Note 184 sections 3, 4 | **read** (first attempt). Note 184 section 5, notes 185 to 187: **not re-read** |
| Any paper | **none used**. Herman's theorem enters only through the G4 leaves, as there |

Hand joins that no program checks:

- **J-cons.** S4 uses the chart at the four places of section 2 and nowhere else. Checked on the
  leaves read. Note 185 section 5 is not read, and the G4 leaves are read in part.
- **J-size.** `M_tw <= C0 p^-3 d^(-3/2)` for five derivatives (twist-size leaf, conditional there on J1).
- **J-q4.** `||phi||_C4 <= C4 M_tw^4 ||e||_C5` (Faa di Bruno leaf, hand proof there). It assumes
  `||e||_C5 <= 1/100`, `M_tw >= 11`, `|r_j| >= 10` on `U`.
- **J-loss.** The exponent `17/2` of E3 for both rows of `e` in C^5 (drift leaf, J-units and J-loss there).
- **J-mod1.** A C^5 comparison of two maps into `R/Z x R`, as in E3, bounds the small real
  representative of the difference of the first rows. This is what "differ by at most" means for an
  angle. A reading of E3.
- **J-cut.** The H6 cutoff is `a = c0/N_H`, `N_H = B + J + 11`, with `J > J_0 >= k + 6`, so `J >= 7`
  (quoted through the threshold and drift leaves; h64 width-exponent leaf not re-read).
- **J-int.** An integer nearest to a real number exists. Textbook.
- **Sorries (textbook):** Heine-Cantor; `exp(x) >= x^N/N!`. **Sorries (open):** E1, E2, E3.

## 1. Setting, and the corrected lemma

`U = S^1 x I0`, `I0 = |j - 7/2| <= 2/5`, `j = t/d`. The graph map in the chart is
`G(lambda, j) = (lambda + omega0(j) + e1, j + e2)`. `N = ||e1||_C1 + ||e2||_C1`.
`M_tw = max_{k<=5} sup |omega0^(k)|`, `|omega0'| >= 11`.

- **(a)** `Psi(lambda, j) = (lambda, r)`, `r = omega0 + e1 - n - gamma0`, is a C^5 diffeomorphism of
  `U` onto an open set holding `S^1 x {|r| <= 2}`. Its preimage lies in `|j - 7/2| <= 0.251`.
- **(b)** `G` maps that preimage into `U`, and `Psi G Psi^-1 = (lambda + gamma0 + r, r + phi)`.
- **(c)** `||phi||_C1 <= 2.1 M_tw N <= 1/4`.
- **(d)** (with J-q4) `||phi||_C4 <= C4 M_tw^4 ||e||_C5`.

Hypotheses: `N <= 1/100` and `M_tw N <= 1/12` for (a) to (c); `||e||_C5 <= 1/100` for (d); (H4),
`|r(lambda, 7/2)| <= 51/100`. None mentions `d`. `d` enters only through the size of `M_tw`.

## 2. The four places where S4 uses the chart

S4 (EXCL): the crossing is excluded on the whole range `h* <= d <= d0*`. The chain is h5, with Z4
(cylinder, barrier) and Herman. The chart enters at:

- **U1. Degree and lift** (r2-g3-graph-map-embeds-band, step 5). Needs a real lift of
  `mu - lambda` on `B`. Source: section 4 below (C^0 of `e1`, and (a) for the definition of `r`).
- **U2. Location and graph form** (location leaf, barrier leaf). Needs `r = 0` to be a graph
  `j = c(lambda)`, and Herman's circle to lie in `3.3 < j < 3.7`. Source: (a) and (H4). On `|r| <= 1`,
  `10 |j - 7/2| <= 1.51`, so `|j - 7/2| <= 0.151 < 1/5` (program).
- **U3. Intersection property** (r2-g4-stokes-intersection). It works in the coordinates
  `(lambda, r)` with a form `a dlambda dr`, `a` of one sign, exact, and `F` of shear form with
  `|phi| <= 1/2`. The chart pushes the invariant form `sigma dlambda dj` to `(sigma/r_j) dlambda dr`.
  Since `|r_j| >= 10` (from (a)), `a` keeps one sign (program,
  `the_pushed_area_density_keeps_one_sign`). Flux and exactness move with the diffeomorphism. The
  shear form is (b); `|phi| <= 1/2` is (c). The embedding leaf needs a C^1 bound on `phi` (`<= 1/4`
  for `|phi_lambda| + |phi_r|`), which is (c) up to a constant.
- **U4. Herman's input.** `phi` small in `W^{3,2}` on `|r| <= 1`, below a fixed constant `eps_H`
  (herman-statement-read and the float-sanity leaf give its value; header only read here, so
  only "a fixed constant free of `d` and `p`" is used). `W^{3,2}` is bounded by C^3,
  so by C^4. Source: (d).

**The first attempt missed U3.** It is still a use of (a) to (c) only, so the claim of the task
holds. It does add one thing to check: the sign of `r_j`, which (a) gives.

**Constant thresholds do not matter.** U3 and U4 ask for `phi` below fixed constants (`1/4`, `1/2`,
`eps_H`), not `d`-free in any other way. Since R makes `M_tw N` and `M_tw^4 ||e||_C5` exponentially
small with a strict margin, each constant is met for `p < p1`, with `p1` free of `d`. Only the
**norm** and the **power of `M_tw`** each consumer needs matter. The worst is U4: `M_tw^4 ||e||_C5`.

Not from the chart, so not changed here: the step bound S (`s <= 1/8`, Z5/Z6, a bound on the
`t`-drift on the edge circles `j = 2, 5`, outside `U`; the barrier needs only `s < 13/10`); the
join T; the first return lemma; the graph J5 and its exactness.

The G4 leaf r2-g4-c4-composition-bound gives a C^4 bound with constant `C(M, mu, d)`. That is the
fixed-`d` route, and it is **not** usable on the range. It is replaced by (d).

## 3. The graph-transform constants are used only through one inequality

Note 184 section 3 gives the invariant graph in `C^6` with norm `p^M_184`, contraction
`1 - kappa p^5`, error `O_d(p^J_184)`. The chart uses the graph only through `e`. So the only
question is what `e` must satisfy at each `d`. From section 1, with `M_tw <= C0 p^-3 d^(-3/2)`:

    C1 route:  N        <= p^3  d^(3/2) / (12 C0)
    C4 route:  ||e||_C5 <= c p^12 d^6,        c = eps_H' / (C4 C0^4)

1. **The requirement tightens as `d` falls** (right sides increase in `d`). The floor
   `d = exp(-a/p^3)` is the worst case.
2. **The `j` chart helps.** `d_j = d d_t`, `d <= 1`, so a bound in the `t` chart passes to the `j`
   chart with no loss (program). The twist grows like `d^(-3/2)` only through `M_tw`.
3. **No `d`-free constants are needed.** `||e||_C5 <= K exp(-beta/p^3)` with **`beta > 6a`** is
   enough. At the floor the net exponent of `M_tw^4 ||e||` is `beta - 4(3a/2) = beta - 6a`. A power
   of `1/p` is beaten by `exp((beta - 6a)/p^3)` (`exp(x) >= x^N/N!`). The C^1 route needs
   `beta > 3a/2`, which `beta > 6a` contains.
4. **The boundary is sharp for the method.** At `beta = 6a` the net exponent is 0, and `p^-12`
   times `p^-(power)` is not beaten.
5. **Compared with the first attempt.** With `M_tw^32` the bound was `beta > 48a`. Every `beta` that
   passes `48a` passes `6a`; `beta = 10a` passes `6a` and not `48a` (program).

So `kappa`, `M_184`, `J_184`, `B` need not be `d`-free. The `O_d(p^J_184)` of note 184 alone is
**not** enough: `O_d` allows a power of `1/d`, and a bound `K p^J` cannot work below `d = p^s`
(decision leaf, constant-drift model). What is needed is R, a statement about `e`.

## 4. Degree one, uniformly in d

Wanted: `mu - lambda : B -> R/Z` has a real lift, where `mu` is the first coordinate of `G` and
`B = S^1 x [2, 5]`.

**4.1 (H4) is automatic.** `r(lambda, 7/2) = (omega0(7/2) - gamma0 - n) + e1`. Take `n` the integer
nearest to `omega0(7/2) - gamma0`. Then `|r(lambda, 7/2)| <= 1/2 + 1/100 = 51/100` for every `d`.

**4.2 The lift on U.** `omega0` is a real function of `j`. Put `f0 = mu - lambda - omega0` in `R/Z`.
Hypothesis (C0m): `f0` lies in the arc `|x| <= 1/100`. Then `f0` has exactly one real
representative `e1` with `|e1| <= 1/100` (two differ by an integer of size `<= 1/50`, so by 0). It is
continuous (the small representative is continuous on the open arc `|x| < 1/2`) and 1-periodic in
`lambda`. So `Delta = omega0 + e1` is a continuous real lift of `mu - lambda` on `U`. No topology.

**4.3 From U to B, by hand.** Let `f = mu - lambda : B -> R/Z`, continuous (band leaf, step 3).
Let `rho : (-1/2, 1/2) arc -> (-1/2, 1/2)` be the small representative; it is continuous.

1. `B` is compact, so `f` is uniformly continuous (Heine-Cantor, `sorry`, textbook): there is
   `delta > 0` with `dist(f(x), f(x')) < 1/4` in `R/Z` when `|x - x'| < delta`.
2. Fix an integer `K` with `(3/2)/K < delta`. For `(lambda, j)` in `B` put
   `s_k(j) = 7/2 + (j - 7/2) k/K`, `k = 0..K`. Consecutive points differ by `|j - 7/2|/K < delta`.
3. Define `F(lambda, j) = Delta(lambda, 7/2) + sum_{k<K} rho( f(lambda, s_(k+1)(j)) - f(lambda, s_k(j)) )`.
   Each difference lies within `1/4` of 0, inside the open half arc, so each term is a continuous
   function of `(lambda, j)` (program, `a_step_below_a_quarter_stays_inside_the_open_half_arc`).
4. Mod 1 the sum telescopes to `f(lambda, j) - f(lambda, 7/2)` (program), and `Delta(lambda, 7/2)` is
   `f(lambda, 7/2)` mod 1. So `F` is `f` mod 1: a continuous real lift on `B`.
5. Every piece is 1-periodic in `lambda`, so `F` is too. On `U` it agrees with `Delta` (both lift `f`,
   both continuous, they agree at `j = 7/2`, so their difference is an integer-valued continuous
   function on the connected `U`, hence 0).

This replaces step 5, items 1 and 2, of the band leaf. It uses uniform continuity and nothing from
covering spaces. The task's "no topology beyond the intermediate value theorem" is then true **up
to Heine-Cantor**, which is at the same level as the intermediate value theorem.

**4.4 What monotonicity gives.** `|r_j| >= 10` on `U` gives: `Psi` injective, `r = 0` a graph
`j = c(lambda)` (intermediate value plus implicit function), the location `|j - 7/2| <= 0.251` on
`|r| <= 2`, and the sign of the pushed area form (U3). It does not give the lift.

## 5. R, and R from E1, E2, E3

**R.** On `exp(-a/p^3) <= d <= d0`, in the chart `(lambda, j = t/d)` of the invariant graph:
(C0m) `e1` is small mod 1 in C^0 (at most `1/100`); and `||(e1, e2)||_C5 <= K exp(-beta/p^3)` with
`beta > 6a`.

Given R, J-size and J-q4: (a) to (d) hold for every `d` in range (sections 1, 3), and so does
everything S4 takes from the chart (section 2, J-cons).

**R from E1, E2, E3.** Take the drift leaf's statements (`y = p^-3`):
E1, remainder `<= C p^3 exp(-c0 y)`, `c0` free of `d`; E2, the normal-form map is
`(lambda + omega0(j), j)`; E3, the real and normal maps differ in C^5 by at most
`C p^-m d^(-17/2)` times the remainder.

1. By E2 the normal map has no error. By E3 and E1, `||e||_C5 <= C p^(3-m) d^(-17/2) exp(-c0 y)`,
   for both rows (J-loss). For `e1` this is a bound on the small representative (J-mod1).
2. `d >= exp(-a y)` gives `d^(-17/2) <= exp(17 a y/2)` (program, in logs).
3. So `||e||_C5 <= C p^(3-m) exp(-(c0 - 17a/2) y)`. Put `beta = c0 - 17a/2`. A positive power of
   `1/p` is absorbed by any positive margin left in the exponent (textbook `exp` bound).
4. `beta > 6a` **iff `c0 > 29a/2`**, that is `a < 2 c0/29` (program, both directions).
5. The same condition gives `beta > 3a/2` (C^1 route, `c0 > 10a`) and `beta > 0` (C0m) (program).

So **R holds for `a < 2 c0/29`, given E1, E2, E3.** With the old `M_tw^32` it would need
`a < 2 c0/113`. In general, with loss exponent `q` in E3 and power `M_tw^k`, the condition is
`c0 > (3k/2 + q) a`.

**The H6 cutoff.** `a = c0/N_H`, `N_H = B + J + 11 >= 18` (J-cut). Then `29a < 2 c0` (program). No
condition on `B` or `J` beyond `J >= 7`. If the drift also carries `d^-B` (the variant of the
threshold leaf, section 5), the condition is `c0 > (6 + 17/2 + B) a`, and `N_H` leaves
`(J - 7/2) a > 0` (program). Also automatic. The threshold leaf's `B + J > 38` and `J > 38` came
only from the exponent 32. (If the cutoff is read with `b0 < c0` in place of `c0`, `a` is smaller
and the condition is easier.)

Two warnings, unchanged:

- If the real drift is only a power of `p` times a power of `d`, R fails, and the chart route stops
  below `d = p^s` (decision leaf). E2 carries this: area preservation alone allows a constant drift
  (drift leaf, section 4).
- (C0m) is about `e1`. A bound on `e2` alone does not give it. E3 gives both rows.

## 6. Check against the task text

| Task claim | Result |
|---|---|
| S4 uses the chart only through (a) to (d) | **Holds** on the leaves read, at four places (U1 to U4). U3 was missed before; it uses (a) to (c) only |
| `kappa, M, J, B` of note 184 need not be `d`-free | **Holds** (letters renamed). Needed: one inequality on `e` |
| the bound is `M ||e2||_C4`, `M ~ p^-3 d^(-3/2)` | **Corrected**: `M_tw N` for (c), `M_tw^4 ||e||_C5` for (d), with `e1` included |
| degree one follows from the chart for every `d` | **Holds with a correction**: from C^0 smallness of `e1` mod 1, then the hand lift of 4.3. Not from monotonicity |
| "no topology beyond the intermediate value theorem" | **Holds up to Heine-Cantor** (4.3). No covering-space theory |
| S4 on the range reduces to the exp-small drift | **Holds**: to R, and R to E1, E2, E3 when `a < 2 c0/29`, which the H6 cutoff meets |

## 7. What is not shown

- E1, E2, E3 (open in the drift leaf; E1 and E3 rest on CH, AVG, MOD-est, CMP-k of r2-g2; E2 is
  NF-ham or J-flux). These are `sorry`.
- J-cons beyond the leaves read (note 185 section 5; G4 leaves read in part). J-size, J-q4,
  J-loss, J-mod1, J-cut: joins by reading.
- Textbook, `sorry`: Heine-Cantor, `exp(x) >= x^N/N!`. Textbook, no `sorry`: continuity of the small
  representative on the open arc, J-int.
- The program checks scalar and exponent arithmetic. The topology of 4.3 and the analytic bounds
  are by hand.
- Not claimed: `proved`.

Run: `uv run chemlean three_bodies/leaves/r3-k2-graph-hyperbolic-m-ends-d-range-check.chem.py` prints
"not finished (24 theorems; resting 6 on sorry, 16 on assumptions)". `--sorries` lists the five
sorries: Heine-Cantor, the `exp` bound, E1, E2, E3 (R rests on the last four through its calls).
No test suite and no ruff were run, as instructed.
