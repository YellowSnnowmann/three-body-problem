# b4-o-oscillatory-real-parabolic-manifolds: the parabolic invariant manifold of the slow-fast field

Serves the O group of `LEAF_B.md` (rows O1, O2, O3) and node P2; residual id
`o-oscillatory-r41`. Kind: source plus new mathematical algebra. Program:
[`b4-o-oscillatory-real-parabolic-manifolds.chem.py`](b4-o-oscillatory-real-parabolic-manifolds.chem.py)
(16 theorems; the exact algebra of lemmas 1 to 11 is checked, 4 named `sorry`s carry the open
obligations). `uv run chemlean` on it prints `not finished (16 theorems; resting 5 on sorry,
5 on assumptions)`; `--sorries` lists exactly four: the boundary graph transform (GT), the
convergence of the normal-form series (CK, analyticity), `C^3` of `v*` (CK), and the global
reading (GL).

**Status: reduced.** The four obligations of [`r2-g8-o`](r2-g8-o-parabolic-manifolds-3body.md)
section 6 (BFM_FIT, PI_C1, CK, GL) are attacked directly. Existence and `C^1` of `W^s_loc` are
shown to be already delivered, conditional on H16 and the joins J5 to J9 of
[`p2`](p2-equality-is-stable-manifold.md); the boundary regularity is reduced to a contractive
graph transform (GT, not written out); PI_C1 is reduced to H16, Sublemma V and an integrability
count (all shown here); CK and GL are genuinely open. Nothing new is quoted as a proof. The
formal-invariant-graph recursion (lemmas 4 to 7) is new exact algebra and sharpens the guess in
`r2-g8-o` section 5 ("not analytic at N in general") into a computed formal series.

## 0. The four obligations, exactly stated

Fix the setting of `r2-g8-o` section 2: planar three bodies, positive masses, `G = 1`, centre of
mass removed, `E < 0`, `L` fixed, a fixed Jacobi decomposition (pair `ij` inside, body `k`
outside), `x = R^(-1/2)`, `y = R^(1/2) R'`, slow data `(s, A, h, e)` and the inner phase
`theta`. `N = {x = 0, y = sqrt(2K)}` is a 3-manifold of periodic orbits (a family of phase
circles with state-dependent frequency `nu(eps)`), not a manifold of fixed points.

* **BFM_FIT.** For the t-time field there is a parabolic invariant-manifold theorem: `W^s_loc(N)`
  exists, is a `C^1` embedded submanifold with boundary of dimension 4 in the 5-dimensional
  reduced level (dimension 3 in the 4-dimensional section), and has a definite regularity at the
  boundary `N`.
* **PI_C1.** The asymptotic-data map `Pi: W^s_loc(N) -> N`, `p -> (h_inf, s_inf, A_inf,
  theta_inf)`, is `C^1`, and its phase fibres are `C^1` curves.
* **CK.** Off the boundary (`x > 0`) the hypersurface `{Delta = 0}` (equivalently `v*`) is `C^k`
  for `k >= 3`, or analytic, or a counterexample exists.
* **GL.** The global stable set equals the saturation of the local one.

The verdict table:

| Obligation | Verdict here | Where the open piece lives |
| --- | --- | --- |
| BFM_FIT: existence, `C^1`, saturation | proved-conditional on H16 + J5-J9 | r1 Theorem B, p2 Theorem C1 and section 3(c), read |
| BFM_FIT: boundary regularity | reduced to GT (named `sorry`) | lemma 12 `bfm_fit_boundary_graph_transform` |
| BFM_FIT: fit to BFM/McGehee | **refuted as a direct citation** (section 4.3) | needs phase averaging |
| PI_C1 | proved-conditional on H16 + Sublemma V | p2 sections 5.2-5.3, read; exponents checked (lemma 8) |
| CK: analyticity | open; formal series computed (lemmas 4-7) | lemma 13 `the_parabolic_normal_form_series_converges` |
| CK: `C^k`, `k >= 3` | open; read-out stops at `C^2` (lemma 9) | lemma 14 `v_star_is_c_three_on_the_section` |
| GL | open; reduced to preimage non-emptiness (lemma 10) | lemma 15 `a_returning_crossing_can_later_escape_parabolically` |

## 1. Sources, read status, joins

Read in this worktree (nothing here rests on anything else):

* [`r2-g8-o-parabolic-manifolds-3body.md`](r2-g8-o-parabolic-manifolds-3body.md) all sections.
  The source of the four obligations and of the corrected Theorem M.
* [`p2-equality-is-stable-manifold.md`](p2-equality-is-stable-manifold.md) all sections. Its
  Theorem A, B, C1, Sublemma V (section 5.3), Proposition D and Proposition E (section 8) are
  used; its joins J5 to J9 are the averaging and bootstrap steps.
* [`r1-parabolic-asymptotics.md`](r1-parabolic-asymptotics.md) sections 3, 4, 6.
* [`b4-o-oscillatory-cycle-calculus.md`](b4-o-oscillatory-cycle-calculus.md) and its program:
  the visit estimate `-2/R^2 <= R'' <= -1/(2R^2)` and the join J-force.
* [`o3-sitnikov-prototype-model.md`](o3-sitnikov-prototype-model.md) all sections.
* [`notes/16-b-radial-graph.md`](../notes/16-b-radial-graph.md) (H16), sections 1 to 4, 6, 9.
* [`notes/41-b-matched-limits.md`](../notes/41-b-matched-limits.md) sections 1 to 3.
* [`notes/142-b-safe-matches.md`](../notes/142-b-safe-matches.md) and
  [`notes/143-b-infinite-matches.md`](../notes/143-b-infinite-matches.md), first sections.

Not read (named only; nothing rests on them):

* Baldoma-Fontich-Martin, *Invariant manifolds of parabolic fixed points I* (arXiv 1603.02533) and
  arXiv 1702.05961: **abstracts and quoted statements only** (via `r2-g8-o`). The full proofs,
  which would decide the fit of section 4.3, were not read.
* Baldoma-Haro (Gevrey one-dimensional): **abstract only.** McGehee, J. Diff. Eq. 14 (1973):
  **title only.** Guardia-Martin-Paradela-Seara (arXiv 2207.14351): **abstract only.** Chazy,
  Alekseev, Marchal-Saari, Fenichel, Robinson-Saari: **not read, named only.**

Joins made by reading, no program checks them:

* **J-BFM.** Existence of `W^s_loc` as a set, its `C^1` structure and its flow saturation are r1
  Theorem B and p2 Theorem C1 and section 3(c) (all conditional on H16 and J5-J9). Taken as read.
* **J-GT.** The boundary `C^1` regularity is reduced to a contractive graph transform (GT); the
  contraction is not written out here. This is the named `sorry`.
* **J-EXP.** The four balances `3 mu a1 = 0`, `4 mu a2 + 2 h^2 = 0`, `5 mu a3 = 0`,
  `6 mu a4 + 3 a2^2 + 2 c = 0` (the last two after `a1 = 0`) are read off the expansion `P` of
  lemma 7. The expansion itself is exact in the program; only the reading "the graph forces
  `P = 0` order by order" is hand.
* **J-PI.** PI_C1 uses p2 Sublemma V (sections 5.2-5.3, joins J5 to J7) and dominated convergence.
* **J-H16.** H16 is note 16's hand proof; section 3 below records its clause ledger and flags the
  one clause note 16 itself calls open.

## 2. The field in two time gauges

`r2-g8-o` section 2 gives the t-time field (program lemma 2):

    x' = -x^4 y / 2,    y' = x^3 (y^2/2 - K + h^2 x^2 + ...),
    (s, A, h)' = O(x^6),   e' = O(x^4),   theta' = nu(eps) + O(x^6).

Every first derivative of the `(x, y)` part vanishes at `x = 0`: `N` is normally **degenerate**
(parabolic), not normally hyperbolic.

In the time gauge `ds = x^{-3} dt` (program lemma 3, and p2 section 3) the normal block is

    dx/ds = -x y / 2,    dy/ds = y^2/2 - K + h^2 x^2 + ...

with linearisation at `(0, sqrt(2K))` equal to `diag(-sqrt(2K)/2, +sqrt(2K))`. So in s-time the
normal block is a genuine saddle, and the ratio of the unstable rate to the stable magnitude is
exactly 2 (`mu = 2 lam`). But in s-time the phase rate `nu x^{-3}` blows up, so the slow variables
are frozen at `x = 0` and the phase is infinitely fast. This dichotomy (t-time smooth but
parabolic, s-time hyperbolic in `(x, y)` but singular in the phase) is the mechanism of the whole
lemma.

## 3. H16 verified, not quoted silently

H16, as restated by p2 section 1, has clauses (a) to (f). Clause by clause:

| Clause | Content | Status |
| --- | --- | --- |
| (a) | on an unresolved ascent the inner state stays in a fixed compact family, `r <= a`, `|h| <= H`, and `-2/R^2 <= R'' <= -1/(2R^2)` | the R'' sandwich is re-derived in `b4-o-oscillatory-cycle-calculus` part 1 (checked there); the compact-family part is note 16 section 6 |
| (b) | strict turn and fast escape are open in `v`; speed 0 turns, speed `3/sqrt(S)` escapes | note 16 sections 1-2, elementary continuity |
| (c) | two distinct speeds are never both unresolved forever | note 16 sections 3-4; the scalar inequality `w0^3 t <= 288` is checked in note 16's own program |
| (d) | an unresolved-forever shot has `R -> infinity`, `R' -> 0`, `R'^2 >= 1/R` | note 16 section 2 |
| (e) | the unique `v*(d; S)` is continuous | note 16 sections 4-5 |
| (f) | `|Delta v*| <= N d0 + 10 p0` (Lipschitz, aligned) | note 16 section 9; the margin `1 - N c S^(-1/2) > 0` is re-checked here (program lemma 11) |

**The verification.** Three of the six clauses (a), (e), (f) are load-bearing for this lemma, and
one of them is not fully proved in the repo. Clause (a)'s uniform compact family, independent of
`S`, is exactly note 16 section 6, whose own header says "The uniform gap over all later crossings
in section 6 is still open." The infimum over crossings that note 16 section 6 seeks is not
supplied; p2 section 1 flags the same clause as "part of H16, not shown here." So **H16 is not a
free-standing lemma: it contains an open uniformity question.** Every use of `W^s_loc` in the O
picture (r1, p2, r2-g8-o) is conditional on it. The two clauses whose algebra is self-contained,
(a)'s R'' sandwich and (f)'s margin, are re-derived in the two programs named in the table. No
error was found in the algebra of note 16; the gap is exactly the uniformity flag.

## 4. BFM_FIT

### 4.1 What is already delivered

Existence of `W^s_loc(N)` as a set, its identification with `{Delta = 0}`, its `C^1` hypersurface
structure in the section, and its flow saturation as a `C^1` embedded submanifold with boundary,
are Theorems B and C1 and the proof of (c) in `r2-g8-o` section 3, taken from r1 Theorem B and p2
Theorems A, B, C1 and section 3(c). Read (J-BFM). Conditional on H16 and J5 to J9. The dimension
count is program lemma 1: `N` has dimension 3, `W^s_loc` has dimension 4 in the level (normal
bundle rank 2, one stable and one unstable direction, `W^s` codimension 1). So the "existence and
`C^1`" part of BFM_FIT is done.

### 4.2 The boundary regularity: the normal-form computation

The genuinely new content is the regularity at the boundary `N`. Here the s-time normal block is a
saddle with rates `-lam` and `mu = 2 lam` (program lemma 3), and the stable manifold is the graph
`Y = y - sqrt(2K) = phi(x)`. Write `phi(x) = a1 x + a2 x^2 + a3 x^3 + a4 x^4 + ...`. The graph
condition, cleared of denominators, is

    P(x) := Yx * x (mu + Y) + 2 (mu Y + Y^2/2 + h^2 x^2 + c x^4) = 0,   Yx = dY/dx,

where `c` collects the `x^4` tidal remainder of the `y`-equation.

**Lemma 4 (only even powers).** The order-`x` balance is `3 mu a1 = 0` and the order-`x^3`
balance is `5 mu a3 + 5 a1 a2 = 0`. Since `mu > 0`, the first gives `a1 = 0`, and then the
second gives `a3 = 0`. The graph carries only even powers of `x`.

**Lemma 5 (leading coefficient).** The order-`x^2` balance is `4 mu a2 + 2 h^2 = 0`, so

    a2 = -h^2 / (2 mu) = -h^2 / (2 sqrt(2K)),

which is **nonzero** when `h != 0`. So the manifold is a genuine nontrivial graph, tangent to
`y = sqrt(2K)` to order two, not flat.

**Lemma 6 (next coefficient).** The order-`x^4` balance is `6 mu a4 + 3 a2^2 + 2 c = 0`, so
`a4 = -(3 a2^2 + 2 c)/(6 mu)`.

**Lemma 7 (the expansion is exact).** For the ansatz `Y = a1 x + a2 x^2 + a3 x^3 + a4 x^4` the
program simplifies `P` exactly:

    P = (3 mu a1) x + (4 mu a2 + 2 a1^2 + 2 h^2) x^2 + (5 mu a3 + 5 a1 a2) x^3
      + (6 mu a4 + 6 a1 a3 + 3 a2^2 + 2 c) x^4 + (7 a1 a4 + 7 a2 a3) x^5
      + (8 a2 a4 + 4 a3^2) x^6 + 9 a3 a4 x^7 + 5 a4^2 x^8.

So the four balances of lemmas 4 to 6 are an exact polynomial simplification, not a guess; only
the reading of `P = 0` order by order is the hand step J-EXP.

The recursion determines a unique formal series `phi`. Its convergence is precisely CK (section 6).
The computation shows the boundary is the standard **parabolic** case: the formal series is the
only candidate Taylor series at `x = 0`, and it is not a polynomial. The boundary regularity is
therefore `C^1` at best through a graph transform; it is **not** analytic unless the formal series
happens to converge, which the parabolic model does not lead one to expect (the one-dimensional
model `x' = -x^2, y' = y`, named in `r2-g8-o` section 5, has a divergent formal series).

### 4.3 The fit to BFM and McGehee: refuted as a direct citation

`r2-g8-o` section 5 asks for a direct citation of Baldoma-Fontich-Martin. This is **not valid**, and
the reasons are structural:

1. BFM treat a parabolic **fixed point of a map**, or a parabolic **periodic orbit of a periodic
   vector field**. Here `N` is a 3-manifold of periodic orbits with a **state-dependent** frequency
   `nu(eps)`; there is no external period to be periodic in, and `N` is not one orbit. So the
   hypotheses do not literally hold.
2. The degeneracy order is `(4, 3)` in `(x, y)` and the slow variables move at `O(x^6)` or smaller
   (program lemma 2); the slow rates vanish at `x = 0`, so `N` is a **central** direction in the
   slow variables, not a hyperbolic one.

The valid reduction is: restrict the section family to a single slow slice and average over the
phase (p2 section 5.2, J5-J6), which freezes the slow data at leading order and turns the normal
block into a genuine map with a parabolic fixed point, to which a BFM-type theorem applies
**uniformly in the slow parameters**. The parameter-uniform version is not in the literature I
read. So BFM_FIT is **reduced**, not cited.

### 4.4 The residual

**GT (named `sorry`, program lemma 12).** The graph `Y = phi(x)` of lemmas 4 to 7 is the fixed
point of the graph transform `T phi(x) = ...` acting on graphs over `x in [0, x0]` in the sup norm;
`T` is a contraction for `x0` small (the standard McGehee 1973 parabolic invariant-manifold graph
transform). Writing the contraction out proves the boundary `C^1` and completes BFM_FIT. It is not
written out here, so BFM_FIT is not closed.

## 5. PI_C1

PI_C1 asks that `Pi: W^s_loc(N) -> N`, `p -> (h_inf, s_inf, A_inf, theta_inf)`, be `C^1` with
`C^1` phase fibres. `C^0` is r1 (b) and p2 Theorem B (rates `R^{-3/2}` for `s`, `A`). For `C^1`
one needs the first variation of the asymptotic data to exist and be continuous, i.e. the
derivative of `s_inf` is the limit of the first variations `ds(t)`.

**Reduction.** Write the slow drift as `dslow' = R^{-3} f(b, theta, e) + O(R^{-4})` (p2 section
5.2). The first variation of `s_inf` is `ds_inf = ds(0) + integral_0^infinity d(slow')`. The
phase-driven part is `(d/dtheta) R^{-3} f · dtheta`. By p2 Sublemma V (section 5.3) the phase
first variation obeys `|dtheta| <= C (1 + t)`, and `R ~ t^{2/3}` (r1 (4.1)), so the naive
integrand is `R^{-3} dtheta ~ t^{-2} t = t^{-1}`: a logarithm, divergent (program lemma 8). This is
exactly the failure p2 section 5.1 records. **One averaging step** (p2 section 5.2, J5-J6) pushes
the phase to order `R^{-4}`, and the integrand becomes `R^{-4} dtheta ~ t^{-8/3} t = t^{-5/3}`,
which is integrable (program lemma 8 checks `-1` is not below `-1`, and `-5/3` is). Domination then
gives convergence of `ds_inf`, uniformly on the compact family, hence `C^1`. The phase fibre
direction is the `dtheta != 0` direction, and the same count controls it.

So **PI_C1 is proved-conditional on H16 and p2 J5 to J7** (Sublemma V), with the integrability
count checked here. It is not closed, because Sublemma V is itself a hand join (J7) and H16 has
the section-3 flag.

## 6. CK

Two independent obstructions, both open in the sense of not being decided here.

**(i) The read-out method stops at `C^2` (program lemma 9).** p2 section 6.4 reconstructs `v*` as
`lim_T v_T` with `v_T` analytic. To reach `C^k` one needs the `(k+1)`-st derivative of `F(T)` to be
`o(T^2)`. The dominant phase-to-the-`(k+1)` term grows like `tau^{-3 + k + 1} = tau^{k-2}`, whose
integral is `T^{k-1}`. That is `o(T^2)` iff `k - 1 < 2`, i.e. `k <= 2`. So the method gives `C^2`
and no more. This is a limit of the read-out, not evidence about `v*` itself.

**(ii) The formal normal-form series (lemmas 4 to 7).** The only candidate Taylor series for the
boundary manifold is the recursion of section 4.2, which is **not** a polynomial and is expected
to diverge (Gevrey type; the one-dimensional model diverges). So the boundary is not analytic
through this route.

**Verdict.** Analyticity is not available; `C^k`, `k >= 3`, is open. The two named `sorry`s are
program lemma 13 (does the formal series converge) and lemma 14 (`C^3` of `v*` at positive `x`).
I did **not** read BFM I/II, so I cannot import their Gevrey statement; I mark that as the source
to read before deciding CK.

## 7. GL

By p2 Proposition E (read), within the family the global stable set meets the section exactly in
the union over `k >= 0` of `P^{-k}({Delta = 0})`, where `P` is the return map of the section, and
never in `{Delta > 0}`. Each piece is a `C^1` hypersurface or empty (program lemma 10 checks the
countable-union bookkeeping). Hence

    GL  <=>  every P^{-k}({Delta = 0}), k >= 1, is empty,

i.e. no crossing that turns and returns can later leave parabolically. Physically this is expected
to **fail**, but it is not shown. The named `sorry` is program lemma 15. This is the same question
as p2's `GL` and the residual `r-return-r9`; nothing here closes it. The interface to the O side:
if GL fails, then O1's itinerary must avoid the preimages `P^{-k}({Delta = 0})`, a countable
`C^1`-null set — consistent with `o1-rational-peak-obstruction` and `o7`, which need the exact
rational start.

## 8. What is shown, and what is not

Shown (exact, in the program): the dimension count (lemma 1); the t-time degeneracy orders
(lemma 2); the s-time saddle and the ratio 2 (lemma 3); the even-power structure of the formal
invariant graph (lemma 4); its nonzero leading coefficient `a2 = -h^2/(2 sqrt(2K))` (lemma 5) and
next coefficient (lemma 6); the exact graph-transform expansion (lemma 7); the PI_C1 exponents
(lemma 8); the CK read-out exponent (lemma 9); the GL union bookkeeping (lemma 10); the
transversality margin (lemma 11).

Reduced, not closed: BFM_FIT's boundary `C^1` is the graph transform GT (lemma 12); CK's two
questions (lemmas 13, 14); GL (lemma 15). Proved-conditional: BFM_FIT existence/`C^1`/saturation
(on H16 + J5-J9); PI_C1 (on H16 + Sublemma V). Refuted: the direct citation of BFM for our `N`
(section 4.3). H16 itself is not closed: clause (a)'s uniform compact family is note 16 section 6's
open uniformity question.

**Interface to the parent.** O1, O2, O3 use: the existence of `W^s_loc(N)` as a set (BFM_FIT
existence, conditional on H16) — enough for the matched-limit reconstruction of notes 41, 142, 143;
and the PI_C1 regularity (conditional) — enough for the phase-fibre bookkeeping of `r2-g8-o`
section 4. They do **not** need the boundary `C^k` or GL. Where an O-side theorem needs `W^s` as a
`C^k` object (`k >= 2`) for a McGehee-Moser perturbation, it must first discharge GT and CK; those
are left open and the dependency is stated, not assumed.

## 9. Program result

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-real-parabolic-manifolds.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-real-parabolic-manifolds.chem.py
```

The first prints `not finished (16 theorems; resting 5 on sorry, 5 on assumptions)` and runs
`@main`. The second lists exactly four `sorry`s: `bfm_fit_boundary_graph_transform`,
`the_parabolic_normal_form_series_converges`, `v_star_is_c_three_on_the_section`,
`a_returning_crossing_can_later_escape_parabolically`. No float run is used; every constant above
is exact or a bound.

**Status: reduced.** `strict_closed = false`. The four open obligations are named; the pieces that
can be shown by exact algebra and by the read joins are shown; nothing is weakened to make it pass.
