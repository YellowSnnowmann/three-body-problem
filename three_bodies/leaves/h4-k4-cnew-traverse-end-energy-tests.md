# h4-k4-cnew-traverse-end-energy-tests

Leaf `h4-k4-cnew-traverse-end-energy-tests`, core k4-cnew. Kind: computation. **Third** attempt
(escalation). Program: [h4-k4-cnew-traverse-end-energy-tests.chem.py](h4-k4-cnew-traverse-end-energy-tests.chem.py).

`uv run chemlean` on it: "not finished (22 theorems; resting 4 on sorry, 18 on assumptions)". `--sorries`
lists exactly **E-identity, J-far, J-traverse, J-conj**, and nothing else. The 18 "on assumptions" are
the `with given` proofs of the scalar claims (every case, one `example` each). `uv run ruff format
--check` passes on the program (its `ruff check` profile is the repo idiom: E501 in docstrings, SIM300
Yoda conditions, E741 for `I`, I001; the final judge runs the full-repo checks).

This is the exact, case-by-case computation behind sections 2 and 3 of
[r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md). In H4 and H5 the physical orbit enters at one
place only, the two ends of the traverse. The link there is the **energy identity** of note 185 (2),
not `||Phi - id||`; the two-end tests turn the physical data into the changed-coordinate values
`t >= 5d` and `t <= 2d`.

## Verdict

**proved-conditional. The third attempt does not repeat the second's reduction: it *resolves* J-far.**
The second attempt left `J-far` as an a-priori-scale hypothesis — at a window `d = p^s` fixed *before*
the far point is seen, it needs `R p^2 >= rho K p^{-s}`, "stronger than `R p^2 -> oo`", and called that
the residual. That is an artifact of fixing `d` in advance. The low-end test does not need a fixed `d`:
read at the far point's **own** scale `v = rho K xi_ph` it gives `t <= 2 v` with no free `d` and no
inequality linking `d` to a power of `p`. So the pullback produces the traverse at `d := v`, and J-far
reduces to the **fixed** threshold `R p^2 >= rho K/d0` — the truncation of `R p^2 -> oo`, which the
counterexample supplies. What the previous attempt placed in the pullback belongs to the **exclusion**
(note 185 section 5's cutoff `v >= h_* = exp(-a/p^3)`).

The four named inputs stay four, but one is rewritten: **J-far** is now
`J_far_far_point_at_a_fixed_threshold`, a fixed-threshold statement, not the a-priori `p^{-s}` scale.
Three program-checked theorems are added (`low_end_test_at_the_natural_scale`,
`the_far_point_threshold_is_fixed`, `the_traverse_holds_at_the_far_point_scale`), the second attempt's
illustrative float is removed from `the_task_test_d_above_kpp_p4_has_the_wrong_units` (exact rationals
only), and the header and print line are corrected to the third attempt.

Kept from the second attempt and not weakened: the sharp `d0`; `d`-uniformity from `xi_max` bounded;
Claim T; the refutation of the task's `d >= K'' p^4`. Nothing is weakened, no case is dropped, no float
is used as proof.

Strict closure: **no.** Four shared read steps are now carried by independently strict join leaves:
the factor bound `3/4 <= g <= 5/4` (join 20), the corrected `xi^4 <= xi^3` row (join 21), the
physical energy lower bound `B_phys >= -K/R_phys` (join 17), and the start energy band (join 24).
Those remove reads, not obligations: `E-identity` is still a sorry resting on the sibling leaves
(themselves conditional); `J-far` is a hypothesis; `J-traverse` is the intermediate value theorem;
`J-conj` is H64/G6c, an open reduction. None of the eight shared joins is one of these four
blockers, so the leaf is not promoted. Conditional progress is not closure.

## Statement of the lemma

Let `xi = 1/(p^2 R)`, `t = (I - I_inf)/p^2`, `D(t) = [-1/(2 I^2) - E]/p^2 = g t`, `B_phys = B(Phi(z))`.
Assume the **energy identity**

    D(t) = -rho B_phys/p^2 + e,     |e| <= A xi^3,     A = C p^4,     C free of d.                (E)

Then, with `p` below a bound `p1` free of `d`:

- **(L) low end, at a remote point** with `rho K xi_ph <= d` and new `xi <= 2 xi_ph`:
  `D <= 3d/2` and `t <= 2d`. This is the task's test at a window `d` chosen in advance.
- **(L') low end, at the far point's own scale** `v = rho K xi_ph`: `D <= 3v/2` and `t <= 2v`, with
  **no free `d` and no hypothesis** beyond the small-`p` condition. (Same computation, `d := v`.)
- **(H) high end, at the start**, with `-rho B_phys >= rho b0 p^2`: `D >= 7d` and `t >= 5d` for every
  `d` in `(0, d0]`, `d0 = rho b0/14`; and `t >= 5d` for every `d` in `(0, 2 rho b0/25]`.
- **Traverse.** At a far point with `v = rho K xi_ph <= d0`: the image orbit traverses `[2 v, 5 v]` in
  the centred `t` (high end at the start, low end at the far point, Claim T). It also traverses `[2d, 5d]`
  for every `d` in `[v, d0]`; this does **not** follow from `[2 v, 5 v]` alone but by re-running (H) and
  (L) at that `d` (`v <= d` makes `(L)` apply at the same far point, and `d <= d0` makes `(H)` apply),
  as section 4 records.
- **No link.** The pullback imposes on `d` no inequality of the form `d >= K'' p^k`; it fixes `d` to the
  far point's own scale `v`, which is a power of `p` iff `R p^2` is (`d = p^s` iff `R p^2 ~ p^{-s}`).

This refutes the task's `d >= K'' p^4` (section 6) and shows the pullback closes every `s > 0` **as a
statement about the pullback**: for the far point at `R p^2 ~ p^{-s}` the band is `d = p^s`. Whether the
*exclusion* applies at that band is J-conj with its cutoff `v >= h_*` (section 4), a different question.

## Sources, with read status

- [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 7. **Read in full** this pass. The centred
  `t = (I - I_inf)/p^2`, `D(t) = g t`, `g = (I + I_inf)/(2 I^2 I_inf^2)` (sec 1); the normal form
  `E = -1/(2I^2) + rho B + U + F`, `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)` and the sizes
  `dN, dzeta = O(p^7 xi^4)`, `dxi = O(p^7 xi^5)`, `D(t) = -rho B_physical/p^2 + O(p^4 xi^3)` (sec 2);
  the pocket `R >= const p^-2`, `r = O(1)`, hence `xi_max = O(1)` (sec 2); the exclusion width
  `exp(-a/p^3) <= d <= d0` and the excluded traverse `t = 5d` to `t = 2d` (sec 1, 5); **H65** (sec 6),
  which already pins the window to the far point's own scale by setting `d = min(d0, t_turn/5)`
  (quoted exactly), and `t >= c1 xi_ph`;
  **H66** and the open exponential region `-h_* < t < 5 h_*` (sec 7). Section 6 is the same idea as
  section 4 here, read directly.
- [Note 184](../notes/184-b-polar-band.md) sections 1 to 5. **Read in full** this pass. The traverse
  set-up: a counterexample has `p -> 0`, `E+1/2 = o(p^2)`, and points with `R p^2 -> oo`, so
  `-rho B/p^2 <= rho K/(R p^2) -> 0`, and `-rho B/p^2` traverses `[d, 6d]`; the central portion
  `[2d, 5d]` in `t`; the fixed-`d` exclusion H44/H5; "each fixed `d` gives a compact outer ellipse range".
- [Note 183](../notes/183-b-polar-torque.md) sections 1 to 4. **Read** (sec 1, 2 fully; 3, 4 for the
  rows). `E = -1/(2I^2) + rho B - <Psi>`, `I = 1 + O(p^2)`, the fixed band `0 < b0 <= -B/p^2 <= b1 < K/2`,
  the bracket factor `p/rho`, and the fast/slow rows (2), (5) with `Lambda = (15 - 35 nu + w^2)/32`.
- [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) sections 1 to 7. **Read in full.** Route B and the
  two-end pullback; the source of the refutation of the task's `d >= K'' p^4`.
- [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md) (**J-xi**) and
  [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md) (**J-tide**). **Read in full** this pass.
  The two sibling leaves that carry the analytic inputs of (E); section 2 assembles them. The third
  attempt does **not** re-derive them.
- [CORE-H-k4-cnew](CORE-H-k4-cnew.md) and [H-ROUND3.md](H-ROUND3.md) section k4, and
  [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7 **in full**, and [H-README.md](H-README.md) head.
  **Read.** "H3 and H4 must use `C_new`"; the H6/H64 open reduction; the `d-uniform` exterior-chart route.
- The language spec [language.md](../../../chemlean/docs/specs/language.md) and its `every-case.md`.
  **Read**, to write the program. No outside paper. No float run (the second attempt's float is removed).

## 1. The exact energy identity (program)

Write the energy in the new coordinates as in note 185 (1): `E = Em + rho B + U + F` with
`Em = -1/(2I^2)`, `U = -<Psi> + R12` (`R12 = O(p^12 xi^3)`), and `B_phys = B + beta`. Put
`D = (Em - E)/p^2`. Substituting and rearranging **exactly** (`energy_identity_is_exact`):

    D = -rho B_phys/p^2 + (rho beta + <Psi> - R12 - F)/p^2.                                          (1)

With the centred action `t = (I - I_inf)/p^2`, `Em = -1/(2I^2)`, `E = -1/(2 I_inf^2)`
(`centred_D_is_t_times_g`):

    D = g t,     g = (I + I_inf)/(2 I^2 I_inf^2).                                                    (2)

For `|I - 1|, |I_inf - 1| <= 1/20`, `g` lies in `[3/4, 5/4]` (`the_factor_is_within_a_quarter_of_one`):
`g` is decreasing in each variable on `(0, oo)`, so the four corners of the square bound it. Both
partial derivatives, the exact difference-quotient factorisation that gives the two monotonicities,
the corner chain and the four corner values are proved for every case in the independently strict
shared join [h6-shared-join-20-h-monotonicity-g](h6-shared-join-20-h-monotonicity-g.md); this leaf
cites it and no longer reads the monotonicity from a sample derivative. `I = 1 + O(p^2)` by note 183
(read). No `||Phi - id||` enters, only `beta`, the shift of the **outer** energy.

## 2. The size bound (E), assembled from the sibling leaves

In the exterior chart `B = p^2(|zeta|^2/2 - K xi)` (`outer_energy_in_the_exterior_chart`), so
`beta/p^2 = zeta.dzeta + |dzeta|^2/2 - K dxi`, bounded by `|zeta| a + a/2 + K b` when `|dzeta| <= a <= 1`,
`|dxi| <= b` (`beta_over_p2_is_a_shift_of_zeta_and_xi`). The four terms of (1) beyond
`-rho B_phys/p^2` are, by note 185 (2):

| term | size | source | at most |
|---|---|---|---|
| `rho beta/p^2` | `O(p^7 xi^4)` | J-xi: **h4-k4-cnew-xi-weighted-lie-series** | `C_b X p^4 xi^3` (shared join 21: `p^7 xi^4 <= X p^4 xi^3` for `xi <= X`, `0 < p <= 1`) |
| `<Psi>/p^2` | `O(p^4 xi^3)` | J-tide: **h4-k4-cnew-mean-tide-bound** | `C_p p^4 xi^3` |
| `R12/p^2` | `O(p^10 xi^3)` | note 185 (1) | `C_r p^4 xi^3` (since `p^10 <= p^4`) |
| `F/p^2` | `O(exp(-b0/p^3) p^-2 xi^3)` | note 185 (1) | `C_f p^4 xi^3` once `exp(-b0/p^3) <= p^6` |

`each_error_term_is_below_C_p4_xi3` checks the `p^10` row (`p^6 (p^4 xi^3) <= p^4 xi^3`) and the
`xi <= 1` subcase of the `p^7` row. The literal `xi^4 <= xi^3` however needs `xi <= 1`, which the
tree does not supply: it has only `xi <= xi_max <= X`, with `X` a fixed bound that need not be at
most one. The independently strict shared join
[h6-shared-join-21-h-xi4-le-xi3-correction](h6-shared-join-21-h-xi4-le-xi3-correction.md) proves
the corrected row `p^7 xi^4 <= (p^3 xi)(p^4 xi^3) <= X p^4 xi^3` for `0 < p <= 1`, `0 < xi <= X`
(`X` is the fixed bound on `xi` from section 5),
so the first constant is `C_b X`; `X` is free of `d`, hence so is `C_b X`. The two remaining bounds
are the sibling leaves (`the_two_sibling_bounds_assemble_the_link_error` names the sum `C = C_b X +
C_p + C_r + C_f`); `error_in_the_link_is_at_most_A_xi3` adds the four `C p^4 xi^3` bounds (written
multiplied by `p^2` to avoid division) to get exactly (E):

    |D - (-rho B_phys/p^2)| <= A xi^3,     A = C p^4,     C = C_b X + C_p + C_r + C_f,              (3)

for `0 < p <= p_A`, a threshold from the masses and `b0` only, **not on `d`**. The largest term is the
**mean tide** (`<Psi>/p^2` has `p^4 xi^3`), not `Phi - id`.

**What this discharges.** `J-xi` and `J-tide` are carried by the two sibling leaves:
[h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md) (`proved-conditional`, reduced
to note 52) and [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md) (`proved-conditional`). This
leaf takes their conclusion (E) as its single analytic input `E-identity`.

## 3. The two tests (shown for every case, given (E))

**(L) The task's test at a window `d`** (`low_end_test_at_a_remote_point`). Take a physical point with
`rho K xi_ph <= d` (`xi_ph = 1/(p^2 R_phys)`). There `-rho B_phys/p^2 <= rho K xi_ph <= d` since
`B_phys >= -K/R_phys = -K xi_ph p^2`, now derived in the independently strict shared join
[h6-shared-join-17-h-physical-energy-lower-bound](h6-shared-join-17-h-physical-energy-lower-bound.md)
(no longer read from note 185 section 2). The new `xi` obeys `xi <= 2 xi_ph` (J-xi:
`xi = xi_ph(1 + O(p^7 xi_ph^4))`). If `A xi_max^2 <= rho K/4` (a bound on `p`, free of `d`), then
`A xi^3 = (A xi^2) xi <= (rho K/4)(2 xi_ph) = rho K xi_ph/2 <= d/2`, so `D <= rho K xi_ph + d/2 <= 3d/2`,
and with `D = g t`, `g >= 3/4`, `t <= 2d`.

**The sharpened `d0`** (`the_sharp_d0_is_two_rho_b0_over_25`). The traverse needs only `t >= 5d`. **(H)
The high end** (`high_end_test_at_the_start`): with `-rho B_phys/p^2 >= rho b0` and `A xi_max^3 <= rho b0/2`
(free of `d`), `D >= rho b0/2`; with `g <= 5/4`, `t >= 2 rho b0/5`, so `t >= 5d` whenever
`25 d <= 2 rho b0`, i.e. `d <= 2 rho b0/25`. The band hypothesis `-rho B_phys/p^2 >= rho b0` is now
derived from the counterexample's initial condition, by exact algebra, in the independently strict
shared join [h6-shared-join-24-h-start-energy-band](h6-shared-join-24-h-start-energy-band.md); it is
no longer a read step (note 184's hypothesis is its premise, not this leaf's). Since `2/25 > 1/14`, this window is **wider** than the
task's; the task's exact `D >= 7d, t >= 5d` claim at `d0 = rho b0/14` is also proved and not weakened.

**(L') The far point's own scale** (`low_end_test_at_the_natural_scale`, new). Set `v = rho K xi_ph`.
The task's last inequality `rho K xi_ph <= d` **is** `v <= d`; taking `d := v` it disappears, and the
same computation gives `D <= 3 v/2` and `t <= 2 v`, with only the small-`p` conditions `x <= 2 xp` and
`A x^2 <= rho K/4` (both free of `d`). This is the theorem whose statement has no free `d` at all, and it
is what the pullback actually produces (section 4).

## 4. J-far is resolved: the window is the far point's own scale

The second attempt's residual #2 was correct for what it assumed but the assumption is not needed.

**What the pullback produces.** At the far point, `(L')` gives `t <= 2 v` with `v = rho K xi_ph` its own
scale; at the start, `(H)` gives `t >= 5 d` for **every** `d <= d0`, in particular for `d = v` once
`v <= d0`. Claim T then traverses `[2 v, 5 v]` (`the_traverse_holds_at_the_far_point_scale`). So the band
width is `v`, fixed by the far point itself, and the pullback imposes **no** free `d` and **no** inequality
`d >= K'' p^k`.

**The remaining content of J-far is a fixed threshold** (`the_far_point_threshold_is_fixed`): with
`q = p^2 R_phys` and `v = rho K/q`, `v <= d0` iff `q >= rho K/d0`. So the far point the leaf needs is one
with `R_phys p^2 >= rho K/d0` — a **constant** threshold, which a counterexample's `R p^2 -> oo` supplies
(note 184 section 1). It is **not** `R p^2 >= rho K p^{-s}`.

**Where `R p^2 >= rho K p^{-s}` comes from, and why it is not needed.** That inequality is what one gets
by *fixing the window* `d = p^s` before the far point is seen and then demanding `v <= d`:
`rho K/(p^2 R) <= p^s` iff `p^2 R >= rho K p^{-s}`. The two-end tests never fix `d` in advance; `(L')`
reads the far point's own `v`. The band `d = p^s` is then *realized* by the far point with `R p^2 ~ p^{-s}`
(a power of `p` iff the radius is), not *assumed* of every far point. This is the same move note 185
section 6 (H65) makes when it sets `d = min(d0, t_turn/5)` from the observed turn (read).

**The one condition that does link the band to `p` is the exclusion's, not the pullback's.** The barrier
argument (H44/H5, `J-conj`) excludes a traverse on a band of width `d` only for `d >= h_* = exp(-a/p^3)`
(note 185 section 1 and 5), because the exponentially small remainder `F` must be absorbed. At the
natural band `d = v` this reads `v >= h_*`, i.e. `R p^2 <= (rho K)/h_* = rho K exp(a/p^3)`: the "far
point below the exponential cutoff". This is exactly the open region of note 185 section 7 (H66: "every
radial maximum would have to be at least a constant times `p^{-2} exp(a/p^3)`"). It is a property of the
**exclusion** applied to the band the pullback produced; the pullback itself has already closed.

**Two honest readings, both consistent.** (a) *Fixed `d = d0`*: pick the window `d0` (a constant). The
traverse of `[2 d0, 5 d0]` exists whenever `v <= d0`, i.e. `R p^2 >= rho K/d0` (fixed threshold, supplied
by `R p^2 -> oo`); note 184 section 5 excludes it "for each fixed `d`", and small `p` for that fixed `d`.
(b) *Natural `d = v`*: the window is the far point's scale, and the exclusion needs the cutoff
`v >= h_*`. Reading (a) shows J-far is a fixed, not a `p^{-s}`, threshold; reading (b) shows the only
`d`-`p` link for the band is the exclusion's exponential cutoff. Neither is a pullback condition, and in
neither does `d >= K'' p^4` appear.

## 5. The two scales decouple: `d`-uniformity follows from `xi_max` bounded

The smallness conditions are `A xi_max^2 <= rho K/4` and `A xi_max^3 <= rho b0/2`, with `A = C p^4`. Each
reads `C p^4 <= (rho K/4)/xi_max^2` resp. `C p^4 <= (rho b0/2)/xi_max^3`: a condition on **`p`** whose
right-hand side is free of `d` **when `xi_max` is bounded**. `d_uniformity_holds_when_xi_max_is_bounded`
proves the direction the pullback uses: if `xi_max <= X` (a fixed bound), the two conditions follow from
the `d`-free `C p^4 X^2 <= rho K/4`, `C p^4 X^3 <= rho b0/2`. This is sufficient, not necessary: what the
pullback needs is the two products `p^4 xi_max^2` and `p^4 xi_max^3` bounded as `p -> 0`. For power growth
`xi_max ~ p^{-k}` they behave as `p^(4-2k)` and `p^(4-3k)`, bounded iff `k <= 4/3`. Note 185 section 2
supplies the sufficient bound `R >= const p^-2`, so `xi <= const`. This is why the second attempt's
`s < 4` ceiling (an unweighted `p^6` at `xi ~ 1`) is a choice of place, not a cost of `Phi`.

## 6. The traverse (Claim T)

`t` is continuous along the image orbit: the chart is defined on the whole safe prefix (note 185 section 2,
`R >= const p^-2`), and `t` is smooth on it.

**Claim T.** If `t(s_0) >= 5d` at some time and `t(s_1) <= 2d` at another, then there are two times
between them with `t = 5d` at the first and `t = 2d` at the second, and `2d <= t <= 5d` between.

*Proof.* Take `s_0 < s_1`. The set `S = {s in [s_0,s_1] : t(s) <= 2d}` is closed and non-empty; let
`s* = min S`, so `t(s*) = 2d`. The set `S' = {s in [s_0,s*] : t(s) >= 5d}` is closed and contains `s_0`;
let `s' = max S'`, so `t(s') >= 5d`. Since `t(s*) = 2d < 5d`, `s' < s*`, and continuity at `s'` gives
`t(s') = 5d`; for `s` in `(s', s*]`, `t(s) < 5d` (else `s > s'` would be in `S'`), and for `s` in
`[s', s*)`, `t(s) > 2d` (else `s < s*` would be in `S`). So `2d <= t <= 5d` on `[s',s*]`. If `s_1 < s_0`,
apply the same to the reversed order. ∎

Only the intermediate value theorem is used (J-traverse). `the_two_end_tests_straddle_the_band` checks
`2d <= 5d`, `2d < 5d`; `the_traverse_holds_at_the_far_point_scale` checks the natural-scale straddle
`2v < 5v`.

## 7. The answer to the question as posed, and the refutation of `d >= K'' p^4`

- **Which route:** route B. Run H41–H44 and H5 in the new coordinates; pull back only the two ends of the
  traverse through (1). Do not pull back a tube.
- **Largest `s`:** the pullback step closes every `s > 0` (for the far point at `R p^2 ~ p^{-s}` the band
  is `d = p^s`), and imposes no `d >= K'' p^k`. The step `d >= K'' p^4` is not needed, and its arithmetic
  is wrong: in `v = (C - sigma p)/p^2` a shift `p^7` in `C` is `p^5` in `v`, a tube `d p^2` in `C` is `d`
  in `v`, so the pullback test would be `p^5 <= d` (`s < 5`), not `s < 4`; read literally (`p^5` against
  the radius `d p^2`) it needs `d >= p^3`. Neither `p^3` nor `p^4` occurs in the derived route-B
  conditions, which carry no `p` on the `d` side at all
  (`the_task_test_d_above_kpp_p4_has_the_wrong_units`, now exact rationals only).
- **What H64 still needs for `d = p^s`** is J-conj, with the exclusion's cutoff `d >= h_*` (note 185
  section 5); the ceilings already in the tree are `s <= 6/5` given CH, AVG, CMP-k; `s < 4` adding
  MOD-est; every `s` adding CHART-centering (quoted). The pullback never lowers these.
- **What the refutation of physical `C` costs H4:** nothing at the pullback. The cost is that H3 must
  deliver A1 in the new coordinates, and that the change used must be the `xi`-weighted one of note 185.

## 8. What remains (strictly smaller statements)

1. **E-identity.** (E) with `A = C p^4`, `C = C_b X + C_p + C_r + C_f` free of `d`. Discharged by
   the two sibling leaves ([xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md), reduced to
   note 52; [mean-tide-bound](h4-k4-cnew-mean-tide-bound.md), proved with hand steps), with the
   `xi^4` row supplied by shared join 21. This leaf assembles them; their own inputs stay open at
   their own level.
2. **J-far.** Now the **fixed** threshold `R_phys p^2 >= rho K/d0` (`J_far_far_point_at_a_fixed_threshold`),
   supplied by a counterexample's `R p^2 -> oo`. The second attempt's `R p^2 >= rho K p^{-s}` is retired:
   it belongs to fixing `d = p^s` in advance, which the two-end tests do not do. The counterexample's
   `t = 2d` node is still **not** the far point (its image has `xi_ph ~ 2d/(rho K)`); the far point is at
   `R p^2 >= rho K/d0`, further out.
3. **J-traverse.** Claim T (section 6); the intermediate value theorem.
4. **J-conj.** H41–H44 and H5 for the image orbit in the new coordinates on `[2d, 5d]`, with the
   exclusion's cutoff `d >= h_* = exp(-a/p^3)` (note 185 section 5). Not reduced here; the largest open
   piece. The cutoff is the only `d`-`p` link on the band (section 4), and it is the exclusion's, not the
   pullback's; the open region is note 185 section 7 (super-exponentially large far points).
5. **Second-agent check** of the whole argument (not performed in this pass). Required for strict closure.

## Shared joins now strictly proved (were read steps here)

Four of the eight independently strict shared joins named in
[SHARED-JOIN-AUDIT.md](SHARED-JOIN-AUDIT.md) carry read steps this leaf used to make. Each is now a
citation, not a read; none of them is one of the four sorries below.

- **Join 20, [h6-shared-join-20-h-monotonicity-g](h6-shared-join-20-h-monotonicity-g.md).** Proves
  both partial derivatives, the exact difference-quotient factorisation, both monotonicities, the
  corner chain and the four corner values of `g` on the square `|x - 1|, |y - 1| <= 1/20`, hence
  `3/4 <= g <= 5/4`. It closes the section 1 hand step in `the_factor_is_within_a_quarter_of_one`.
- **Join 21, [h6-shared-join-21-h-xi4-le-xi3-correction](h6-shared-join-21-h-xi4-le-xi3-correction.md).**
  Proves `p^7 xi^4 = (p^3 xi)(p^4 xi^3) <= X p^4 xi^3` for `0 < p <= 1`, `0 < xi <= X`, hence
  `C_b p^7 xi^4 <= (C_b X) p^4 xi^3`. It replaces the unsound literal `xi^4 <= xi^3` (which needs
  `xi <= 1`) in the section 2 table and fixes the first constant at `C_b X`; `X` is free of `d`.
- **Join 17, [h6-shared-join-17-h-physical-energy-lower-bound](h6-shared-join-17-h-physical-energy-lower-bound.md).**
  Derives `B_phys = p^2(|zeta_ph|^2/2 - K xi_ph)`, the lower bound `B_phys >= -K/R_phys` and the
  weighted form `-rho B_phys/p^2 <= rho K xi_ph` from the definitions plus `|zeta|^2 >= 0`. It
  closes the section 3 (L) read used by `low_end_test_at_a_remote_point` and
  `low_end_test_at_the_natural_scale`.
- **Join 24, [h6-shared-join-24-h-start-energy-band](h6-shared-join-24-h-start-energy-band.md).**
  Derives `-rho B_phys/p^2 >= rho b0` from the counterexample's fixed initial band by exact algebra.
  The band is its J-source premise; it closes the section 3 (H) read in
  `high_end_test_at_the_start`.

The other four strict joins (0, 38, 39, 40) belong to different consumers and change nothing here.
The four sorries (E-identity, J-far, J-traverse, J-conj) remain; the audit records that this
consumer still retains four sorries, so it is not promoted.

## Joins made by reading (no program checks these)

- **E-identity size bound (E):** `|D - (-rho B_phys/p^2)| <= C p^4 xi^3`, with
  `C = C_b X + C_p + C_r + C_f` free of `d`, assembled from J-xi (`rho beta/p^2 = O(p^7 xi^4)`, its
  row corrected by shared join 21) and J-tide (`|<Psi>| <= C_Psi p^6 xi^3`), plus `R12/p^2 =
  O(p^10 xi^3)` and `F/p^2 = O(exp(-b0/p^3) p^-2 xi^3)` from note 185 (1). Read/conditional; the
  sibling leaves remain conditional.
- **`xi_max = O(1)`:** note 185 section 2, `R >= const p^-2` on the safe prefix, so `xi = 1/(p^2 R) <=
  const`. Read; this is what makes the two small-`p` conditions free of `d`, and what supplies the
  fixed `X` of shared join 21.
- **`xi <= 2 xi_ph`** and the sizes `dzeta = O(p^7 xi^4)`, `dxi = O(p^7 xi^5)`: note 185 section 2 rows of
  the exterior-chart change. Read (J-xi).
- **Claim T (the traverse of `[2d,5d]`):** min/max-of-a-closed-set argument, proved in words in section 6;
  the only textbook fact used is the intermediate value theorem.
- **Continuity of `t` along the image orbit** on the whole prefix (`Phi` a diffeomorphism on its chart,
  note 185 section 2). Read (J-xi).
- **The far point at the fixed threshold:** `R_phys p^2 -> oo` gives a point with `R_phys p^2 >= rho K/d0`
  (note 184 section 1). Read.
- **The exclusion's cutoff `d >= h_*`:** note 185 section 5 (H64), the width `exp(-a/p^3) <= d <= d0`.
  Read; it is part of J-conj.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-traverse-end-energy-tests.chem.py`: **22 theorems**,
resting 4 on sorry (E-identity, J-far, J-traverse, J-conj) and 18 on assumptions (the `with given` cases).
`uv run chemlean --sorries` on the same file lists exactly those four, and nothing else. `uv run ruff
format --check` passes on the program. `--sorries` on `general_theorem.chem.py` was **not** run: this leaf
edits no file that program imports. Ruff `check` on the file reports line length (E501), the chemlean idiom
(SIM300/E741) and an import-format note (I001), the same profile as the sibling `r3-k4-cnew-*.chem.py`
programs; the final judge runs the full-repo checks. Only this file and its program were edited in this
pass, and only to cite shared joins 17, 20, 21 and 24; no round-1, round-2 or round-3 leaf was edited.
