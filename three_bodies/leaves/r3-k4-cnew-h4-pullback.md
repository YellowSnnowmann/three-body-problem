# r3-k4-cnew-h4-pullback

Round 3 leaf, serves k4-cnew. Kind: reduction. Second attempt.
Program: [r3-k4-cnew-h4-pullback.chem.py](r3-k4-cnew-h4-pullback.chem.py). `uv run chemlean` on it says
"not finished (18 theorems; resting 4 on sorry, 8 on assumptions)". The 8 "on assumptions" are the
`with given` proofs for every case. `--sorries` lists J-xi, J-tide, J-conj, J-far, and nothing else.

## Verdict

**reduced. The claim as posed is false in its units, and its question has a sharper answer than the
first attempt gave.**

1. **Units (kept from the first attempt).** `v = (C - sigma p)/p^2`. A shift `p^7` in `C` is `p^5` in `v`.
   A tube `d p^2` in `C` is `d` in `v`. In one unit the test is `p^5 <= d`, so `s < 5`, not "`d >= K'' p^4`".
   Read literally (`p^5` against `d p^2`) it needs `d >= p^3`. Route A is also not what H44 does: H44 has no
   tube of radius `d p^2`, its tube is `2 p^M`, `M > 12`, in weighted `y` (h44, read).
2. **Route B closes the pullback for every `s`.** The new idea: the physical orbit enters H4 and H5 at one
   place only, the two ends of the traverse. The link there is not `||Phi - id||` but the **energy identity**
   (section 2), and each error in it carries `xi^3`, `xi = 1/(p^2 R)`. Test the low end at a remote point,
   where `xi` is of order `d`. Test the high end at the start, where the margin is the fixed `b0`. Both tests
   hold for every `d` in `(0, d0]` once `p` is below a bound **free of `d`** (section 3, shown for every case).
3. **The largest `s`: the pullback puts no ceiling on `s`.** Every `s > 0`, and with the exponentially accurate
   change of note 185 even every `d >= exp(-a/p^3)`. The first attempt's `s < 4` came from testing at a
   point where `xi` is of order one with an unweighted `p^6`. That is a choice of place, not a cost of `Phi`.
4. **What does cap `s` stays where it was**, in the dynamics in the new coordinates (J-conj): `s < 4` from
   line (B) of h41 without CHART-centering, `s <= 6/5` without MOD-est (r2-g2-joint-regime, quoted). Two
   readings of the change would add a ceiling, and both are avoidable (section 5): constants `C d^-k`
   instead of `xi`-weights (`s k < 4`), and the fixed band `-B/p^2 >= b0` of note 183, which excludes
   the band `[2d, 5d]` once `d < b0`. So for `d = p^s` the change must be the exterior-chart change of
   note 185 section 2, not note 183 (1) on its fixed band.

Nothing is weakened. The conditional parts are the four named sorries.

## Joins made by reading (no program checks them)

- **J-xi.** The sizes of the change, with `xi`-weights and constants free of `d`, are those of note 185 (1), (2):
  inner entries `O(p^6 xi^3)`, `N` and `zeta = V/p` by `O(p^7 xi^4)`, `xi` by `O(p^7 xi^5)`,
  `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`, on `xi` in `[0, xi_max]`. Quoted. The leading
  powers are cross-checked here (section 4), not derived.
- **J-tide.** `|<Psi>| <= C_Psi p^6 xi^3` on the safe prefix. By hand, section 4.
- **J-conj.** H41 to H44 and the H5 contradiction hold for the image orbit in the new coordinates on the band
  `[2d, 5d]` of the centred `t`, with `d = p^s`. That is H64 and G6c. Not done here.
- **J-far.** The contradiction hypothesis gives a physical point with `p^2 R_phys >= rho K / d`. Section 3.
- Hand step in `the_factor_is_within_a_quarter_of_one`: the program checks the corners and that the partial
  derivative in one variable is negative. That this bounds the factor on the square is read, by monotonicity
  in each variable (the function is symmetric).
- `B >= -K/R` for the outer Kepler energy `B = |V|^2/2 - K/R`. Read from note 185 sections 2 and 6.
- Continuity of `t` along the image orbit, so that the traverse can be chosen in `t` (section 3). `Phi` is a
  diffeomorphism on its domain (J-xi), so this is by reading.

## Sources, with read status

- [Note 185](../notes/185-b-shrinking-band.md) sections 1, 2, 3, 5, 6, 7. **Read.** Gives the centred
  `t = (I - I_inf)/p^2`, `D(t)`, (1), (2) with the `xi` powers, `W = q0 xi`, `dchi/dtime = sqrt(K q0) p^3 xi^2`,
  and section 6 (H65), which already uses (2) at a remote turn. That is the same idea as section 3 here.
- [Note 184](../notes/184-b-polar-band.md) sections 1 and 5. **Read.** The traverse set-up (start with
  `-rho B >= b0 p^2`, points with `R p^2 -> oo`) and the H44 and H5 steps.
- [Note 183](../notes/183-b-polar-torque.md) sections 1 and 2. **Read.** The energy form, the fixed band
  `0 < b0 <= -B/p^2`, and the unweighted `O(p^6)`, `O(p^7)` sizes of its change.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md). **Read in full.** `G_6 = (3/8) P0 (...)`,
  `P0 = gamma p^6 W^3 (1 + O(p^2))`, `sup |{C,G}| <= K p^6`, the unweighted norm. Its own sorries are not
  rechecked. It now exists in the tree (the first attempt did not find it).
- [h44-shadow-and-crossing](h44-shadow-and-crossing.md) and [h44-tube-entry-growth](h44-tube-entry-growth.md).
  The first attempt read these. This attempt reread tube-entry A1 and its weights section only.
- [h41-section-chart-uniform](h41-section-chart-uniform.md) section 1. **Read.** Line (B) and `|E+1/2| <= d p^2`.
- [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md) head and sections 7 to 10.
  **Read.** The ceilings `s <= 6/5`, `s < 4`, "every `s`" are quoted, not rechecked.
- [r2-g6c-h64-width-exponent-choice](r2-g6c-h64-width-exponent-choice.md) sections 1 to 3.1. **Read.**
- [ROUND2.md](ROUND2.md), lines with "C_new". **Read by grep.** "H3 and H4 must use `C_new`."
- r2-g5-source-ledger section 6: **not reread** this time. No outside paper. No float run.

## 1. Where the physical orbit enters H4 and H5

Read from note 184 sections 1 and 5 and from h44. In the new coordinates (route B) the steps are:
tube entry (A1 to A5, owed to H3), shadow, hit test C2 (`t_0 >= 4.9 d`, `t_n <= 2.1 d` at nodes), and the
topological contradiction. All are statements about the image orbit `z(t) = Phi^-1(x(t))`, which is an
exact orbit of the transformed Hamiltonian. `Phi` is canonical, so nothing is approximate here, and the
section shift is not used: the sections are those of the new flow.

- A1 (the fixed neighbourhood in the weighted norm) is a statement that **H3** proves in the new
  coordinates. ROUND2 already moves H3 to `C_new`. So the `v` shift `O(p^5)` is H3's business
  (r3-k4-cnew-h3-transfer), not H4's. In particular, the `p^5` against a tube never arises in H4.
- The physical orbit enters only through the **traverse**: the claim that `t` goes from above `5d` to below
  `2d`. Choose the traverse in `t` itself: the last time `t = 5d` before the first time `t = 2d`. `t` is
  continuous along the image orbit. So the nodes need no pullback. What needs a pullback is only:
  (H) at some early time `t > 5d`, and (L) at some later time `t < 2d`.

## 2. The energy identity (shown)

Write the energy in the new coordinates as in note 185 (1):
`E = -1/(2 I^2) + rho B + U + F`, `U = -<Psi> + O(p^12 xi^3)`. Here `I`, `B`, `Psi` are functions of `z`.
The physical outer energy at the same moment is `B_phys = B(Phi(z)) = B(z) + beta`. Put
`D = [-1/(2 I^2) - E]/p^2`. Then exactly (`energy_identity_links_new_t_and_physical_B`)

    D = -rho B_phys/p^2 + rho beta/p^2 + <Psi>/p^2 - (O(p^12 xi^3) + F)/p^2.         (2.1)

With the centred action `t = (I - I_inf)/p^2`, `I_inf = (-2E)^(-1/2)`, exactly
(`centred_D_is_t_times_a_factor_near_one`)

    D = g t,     g = (I + I_inf)/(2 I^2 I_inf^2),      3/4 <= g <= 5/4 when |I - 1|, |I_inf - 1| <= 1/20.

(`the_factor_is_within_a_quarter_of_one`; `I = 1 + O(p^2)` by note 183.) This is note 185 (2) with its error
written out. No `||Phi - id||` enters, only `beta`, the shift of the **outer** energy.

**Size of `beta`.** In the exterior chart `B = p^2 (|zeta|^2/2 - K xi)` (`outer_energy_in_the_exterior_chart`).
So `beta/p^2 = zeta.dzeta + |dzeta|^2/2 - K dxi`, bounded by `|zeta| a + a/2 + K b` when `|dzeta| <= a <= 1`,
`|dxi| <= b` (`shift_of_B_from_shifts_of_zeta_and_xi`). With J-xi, `a = O(p^7 xi^4)`, `b = O(p^7 xi^5)`, so
`rho beta/p^2 = O(p^7 xi^4)`.

Total, for `0 < p, xi <= 1` (`all_errors_are_below_C_p4_xi3`):

    | D - (-rho B_phys/p^2) | <= A xi^3,     A = C p^4,    C from the masses only.                (2.2)

## 3. The two hit tests (shown for every case, given (2.2))

**(L) The low end, at a remote point.** Take a physical point with `rho K xi_ph <= d`, `xi_ph = 1/(p^2 R_phys)`
(J-far). There `-rho B_phys/p^2 <= rho K xi_ph <= d`. The new `xi` obeys `xi <= 2 xi_ph` (J-xi: `dxi = O(p^7 xi^5)`).
If `A xi^2 <= rho K / 4`, which holds once `C p^4 xi_max^2 <= rho K/4`, a bound on `p` **free of `d`**, then
`A xi^3 <= d/2`, `D <= 3d/2` and `t <= 2d` (`low_end_hit_test_at_a_remote_point`).
The error there is `p^4 xi^3` against a size `xi`: relative `p^4 xi^2`, with no `d` in it
(`relative_error_is_free_of_d`).

**(H) The high end, at the start.** Note 184's hypothesis is `-rho B_phys >= rho b0 p^2` at the start, with
`b0` fixed. If `A xi_max^3 <= rho b0/2` (again free of `d`) and `14 d <= rho b0` (that is, `d <= d0`), then
`D >= 7d` and `t >= 5d` (`high_end_hit_test_at_the_start`).

So the traverse exists in `t` for every `d` in `(0, d0]` and every `p <= p1`, with `p1` from the masses only.
For `d = p^s` this is every `s > 0`. With note 185's `F` exponentially small, also every `d >= exp(-a/p^3)`.
This is the step note 185 section 6 takes at a remote turn (read); here it is written for the traverse ends.

**Corrected statement (route B).** Assume J-xi, J-tide, J-conj. Let a safe prefix start with
`-rho B_phys >= rho b0 p^2` and later reach a physical point with `p^2 R_phys >= rho K/d`. Then for
`p <= p1` (masses only) and every `d` in `(0, d0]`, `d0 = rho b0/14`, the image orbit traverses `[2d, 5d]` in
the centred `t`, and H44 with H5 exclude it. Hence such a prefix does not exist, whenever J-conj holds at
that `d`. The pullback adds no condition linking `d` and `p`.

## 4. Why the errors carry xi^3 (cross-check of J-xi at leading order)

From r3-k4-cnew-definition and note 185 section 3 (both read):

- `G_6 = (3/8) P0 (A0 sin 2 lam - B0 cos 2 lam)`, `P0 = gamma p^6 W^3`, `W = q0 xi`. So `G_6` has `p^6 xi^3`.
- `rho beta = {rho B, G} + ...` is `G` differentiated along the outer Kepler flow. The rate of `theta` is
  `sqrt(K q0) p^3 xi^2`. `d_theta (W^3 F) = 3 W^2 W' F + W^3 F'`, with `|W'| <= e <= 1`, so the lowest power
  is `xi^2`. Hence `rho beta` has `p^9 xi^4`, and `rho beta/p^2` has `p^7 xi^4`
  (`xi_powers_of_the_pullback_terms`). This matches note 185 (2). Higher weights and later generators are J-xi.
- **J-tide by hand.** `Psi` is the tidal potential. Its quadrupole is a fixed multiple of `r^2/R^3` times a
  bounded angular factor, with `r` bounded on the safe prefix (note 185 section 2). `1/R^3 = p^6 xi^3`. Each
  higher multipole has one more factor `r/R = r p^2 xi`. So `|<Psi>| <= C_Psi p^6 xi^3` and `<Psi>/p^2` has
  `p^4 xi^3`. This is the `O(p^4 xi^3)` of note 185 (2), and the largest of the terms in (2.2).

So the largest error is the **mean tide**, not `Phi - id`. It is there for any choice of coordinates in which
`t` is a normal-form action. It is small against `D` wherever `xi` is small, and that is where (L) is tested.

## 5. Where a ceiling would come from, and why none applies

| Reading | Test at | Condition | Ceiling for `d = p^s` |
|---|---|---|---|
| unweighted `O(p^6)` in `E` or `B` (first attempt) | `xi ~ 1` | `p^4 <= d/10` | `s < 4` |
| `xi`-weighted (J-xi), this leaf | (H) at start, (L) remote | `p` small, free of `d` | **none** |
| constants `C d^-k`, no `xi` weight | start | `C d^-k p^4` small | `s k < 4` |
| note 183 (1), fixed order `n`, remainder `O(p^n)` unweighted | anywhere | `p^(n-2) <= d/8` | `s < n - 2`; `n` chosen after `s`: none |
| note 183 change on its band `-B/p^2 >= b0` | | band `[2d,5d]` outside the domain once `d < b0` | not defined |
| uncentred `t = (I - 1)/p^2` (note 184) | | constant offset `(I_inf - 1)/p^2`, needs `|E+1/2| <= d p^2/8` | a hypothesis on `eta`, not a ceiling |

(`ceiling_if_the_shift_is_unweighted_p6_in_E_or_B`, `ceiling_if_constants_grow_like_d_to_the_minus_k`,
`finite_order_change_needs_n_above_s_plus_2`.) The last row: the offset is constant along the orbit, because
`E` is conserved. It shifts the band. It is harmless only if `eta <= d/8`. h41 section 1 item 2 makes the same point with `eta <= d`. With
the centred `t` of note 185 it is zero. This is the "CHART-centering" of r2-g2-joint-regime, seen from the
pullback side.

## 6. Answer to the question as posed

- **Which route:** route B. Run H41 to H44 and H5 in the new coordinates. Pull back only the two ends of the
  traverse, through the energy identity (2.1). Do not pull back a tube, and do not read `v_old` in H4.
- **Largest `s`:** the pullback step closes every `s > 0` (indeed down to `exp(-a/p^3)`), given J-xi and
  J-tide. The step `d >= K'' p^4` of the task is not needed, and its arithmetic is wrong.
- **What H64 still needs for `d = p^s`** is J-conj, with the ceilings already in the tree (quoted):
  `s <= 6/5` given CH, AVG, CMP-k; `s < 4` adding MOD-est; every `s` adding CHART-centering.
  The pullback never lowers these.
- **What the refutation of physical `C` costs H4:** nothing, at the level of the pullback. The cost is that H3
  must deliver A1 in the new coordinates (r3-k4-cnew-h3-transfer), and that the change used must be the
  `xi`-weighted one of note 185, not note 183 (1) on its fixed band.

## 7. What remains (strictly smaller statements)

1. **J-xi.** Prove note 185 (2) for the exterior-chart change: `dzeta = O(p^7 xi^4)`, `dxi = O(p^7 xi^5)`,
   constants free of `d`, on `xi` in `[0, xi_max]`. The leading term is checked here. The rest is the Lie
   series with `xi`-weighted majorants.
2. **J-tide.** Write the multipole bound `|<Psi>| <= C_Psi p^6 xi^3` as a program (it is a bound on a known
   polynomial times `1/R^3`).
3. **Identify `C_new` with note 185's coordinates.** r3-k4-cnew-definition builds `C_new` from note 183 (1)
   with unweighted norms. H4 for `d = p^s` needs the same function in the exterior chart, with `xi`-weights.
   Its `G` already has the factor `W^3 = q0^3 xi^3`, so this should be a change of norm, not of object.
4. **J-conj** is H64 itself and is not reduced here.

## Checks

`uv run chemlean three_bodies/leaves/r3-k4-cnew-h4-pullback.chem.py`: 18 theorems, 4 sorries
(J-xi, J-tide, J-conj, J-far). `--sorries` on `general_theorem.chem.py` was not run: this leaf edits no file
that program imports. Ruff and the test suite were not run, as instructed.
