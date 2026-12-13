# h4-k4-cnew-map-h4-two-ends

Round 3 leaf, serves core k4-cnew. Kind: reduction (H4's transport role). First attempt by this agent.
Program: [h4-k4-cnew-map-h4-two-ends.chem.py](h4-k4-cnew-map-h4-two-ends.chem.py).
`uv run chemlean` on it says "not finished (27 theorems; resting 9 on sorry, 11 on assumptions)".
`--sorries` lists J-xi, J-multipole, J-conj, J-far, NF_SIZES, R1, CLASSIFICATION, IVT and Jordan,
and nothing else.

## Verdict

**reduced.** The lemma is the pullback half of H4, restated in the section chart Chi_P. What is
*proved* here, as hand proof or program:

* the exact energy identity `D(t) = -rho B_phys/p^2 + rho beta/p^2 + <Psi>/p^2 - (O(p^12 xi^3)+F)/p^2`
  (section 4), an exact rearrangement of the normal form note 185 (1);
* the **exterior mean-tide bound** `|<Psi>| <= C_Psi p^6 xi^3` (section 5), by hand, from the standard
  multipole expansion and `r = O(1)` on the safe prefix;
* the size bound `|D - (-rho B_phys/p^2)| <= A xi^3`, `A = C p^4` (section 6), given J-xi;
* the two **endpoint tests**: `t <= 2d` at a remote point with `rho K xi_ph <= d`, and `t >= 5d` at the
  start with `-rho B_phys >= rho b0 p^2` (section 7). Both hold for every `0 < d <= d0` once `p` is below
  a threshold **free of `d`**;
* the traverse selection, in both time orders (section 3, IVT);
* the prohibition of any physical comparison with the `p^M` tube (section 9).

What is **not** proved here, and is a named `sorry` or join:

* **J-conj.** That H41 to H44 and the H5 contradiction hold for the image orbit in Chi_P. The four
  ingredients (exact graph, `p^M` tube, zero-threshold shadow, invariant circle) are statements about
  the section chart by construction (notes 184 sections 3 to 5, 185 sections 4 to 5), and I relocate
  them there without re-deriving them. This is H64 and G6c, not the pullback.
* **J-xi.** The `xi`-weighted sizes of the exterior-chart change (note 185 (1), (2)). Quoted; the
  leading powers are cross-checked here (section 4), not derived.
* **J-far.** The existence of the remote physical point. A hypothesis of the refutation, not a cost.
* **J-multipole.** The standard Newtonian multipole expansion (textbook, named).
* **NF_SIZES, R1, CLASSIFICATION** for the class-A/B/C audit (section 9); the audit is a reading.

Nothing is weakened. The pullback adds no condition linking `d` and `p`; the two-end tests put no
ceiling on `s = log d / log p`. This closes only k4's transport role. H41 to H43 existence and the
other open H cores stay open and are not reported as proved.

## Joins made by reading, and sources

Status words: **read** = I opened the named lines this session; **quoted** = I repeat what another
file says and nothing rests on it beyond the join.

* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 6. **Read.** The centred `t = (I-I_inf)/p^2`,
  `D(t) = t g` with `g = (I+I_inf)/(2 I^2 I_inf^2)` (sec 1); the normal form `E = -1/(2I^2) + rho B + U + F`,
  `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)` (sec 2, (1)); the exterior chart and the sizes
  `dN, dzeta = O(p^7 xi^4)`, `dxi = O(p^7 xi^5)` (sec 2); `D = -rho B_phys/p^2 + O(p^4 xi^3)` (sec 2, (2));
  the pocket `R >= const p^-2`, `r = O(1)` (sec 2); the width choice `a(B+J+10) < b0` (sec 5); H65 (sec 6).
* [Note 184](../notes/184-b-polar-band.md) sections 1, 3, 5. **Read in part** as needed for section 2:
  the traverse set-up (start `-rho B_phys >= rho b0 p^2`, points with `R p^2 -> oo`), the exact return
  `x' = F(x,y)`, `y' = D(T) y + r(x,y)` with gaps `kappa p^5`, the invariant graph and the circle.
* [h44-tube-entry-growth](h44-tube-entry-growth.md) sections 1 to 6 and [h44-shadow-and-crossing](h44-shadow-and-crossing.md)
  sections 2 to 6. **Read.** The tube radius `theta = 2 p^M`, `M > 12`, in the weighted normal norm;
  the zero-threshold shadow `delta <= (2c/kappa) p^4 theta` in `(lambda,T)`; the crossing.
* [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) sections 1 to 5. **Read.** Z1 to Z6,
  P1 to P5, Claim T (traverse selection), the circle barrier, the conversion.
* [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) sections 1 to 6. **Read.** Route B, the two-end
  pullback. My lemma is the same reduction stated in the section chart; I re-derive the parts the task
  asks for and prove the mean-tide bound rather than quoting it.
* [r3-k4-cnew-audit-uses](r3-k4-cnew-audit-uses.md) sections 1 to 6. **Read.** The class A/B/C table.
* [r3-k4-cnew-definition](r3-k4-cnew-definition.md) head and [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md)
  head. **Read.** `C_new = C* + R`, `C*` the formula `C` in the coordinates of note 183 (1).
* [ROUND3.md](ROUND3.md) and [H-ROUND3.md](H-ROUND3.md), sections k4. **Read by grep.** "H3 and H4 must use `C_new`."
* Note 183. **Not read in full**; only its use in 184, 185 and the audit is quoted.
* No outside paper. No float run.

## 1. The section chart Chi_P

Fix the energy `E` and the angular momentum magnitude `|L|`, and quotient by the rotation about `L`.
Let `Sigma` be the near-periapsis section (the return section of note 184 section 3). The **section
chart** Chi_P is the chart

    z = (x, y),   x = (lambda, T),   T = t / p^12,    y in R^4,

where `lambda` is the inner mean longitude, `t = (I - I_inf)/p^2` is the centred outer action of note
185 section 1, and `y` is the normal displacement from the invariant graph `z_*(t)`, in the weighted
eigenbasis. This is exactly the chart of note 183 (1) / note 184 section 3, the chart in which `C_new`
is the formula `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` (r3-k4-cnew-definition, read). The first-return
map on `Sigma` in these coordinates is the map whose graph, tube, shadow and circle the tree already
studies.

The physical state is a point `x_phys` of the full phase space. The chart is the inverse of a smooth
canonical map `Phi_phys` from a neighbourhood of the normal-form surface to the physical surface
(note 185 section 2, read). Because `Phi_phys` is canonical, the **image orbit** `z(t) = Phi_phys^-1(x(t))`
of the true orbit `x(t)` is an **exact** orbit of the transformed Hamiltonian — not an approximate one.
So applying the section map to `z(t)` is exact, and every bound stated for the section map holds for
`z(t)` with no approximation. This is the content of J-conj.

## 2. The four H4/H5 ingredients live in Chi_P

The task asks that the exact graph, the `p^M` tube, the zero-threshold shadow and the invariant-circle
contradiction be expressed in Chi_P and verified for the image orbit. They already are. Reading the
leaves:

* **Exact graph (h44 S3, note 184 sec 3).** `h : cylinder -> |y| <= p^M` is `C^1` with `|Dh| <= p^M`,
  exactly invariant: `D(T) h(x) + r(x,h(x)) = h(F(x, h(x)))`. It is the fixed point of the graph
  iteration in the coordinates `(x,y)` of Chi_P.
* **`p^M` tube (h44 section 1, lemma).** Under A1 to A5 the nodes with `L < j < n-L`,
  `L <= 1 + 4 M ln(1/p)/(kappa p^5)`, have `m_j = |y_j|_inf <= p^M`, `M > 12`. The radius `theta = 2 p^M`
  is a radius in the **weighted normal norm** of Chi_P; the neighbourhood radius `rho` of A1 is in the
  same norm (h44 section 5). So the tube is a Chi_P object.
* **Zero-threshold shadow (h44 sec 2 to 4, h5 Z1/Z3).** With the rows `u_{j+1} >= (1+a) u_j - b m_j`,
  `s_{j+1} <= (1-a) s_j + b m_j`, `a = kappa p^5 > b = c' p^9`, the envelope is
  `m_j <= theta (1+g)^(-min(j,n-j))`, and the base shadow obeys `delta_j <= (2c/kappa) p^4 theta` in
  `(lambda, T)`. Both are statements about the Chi_P nodes.
* **Invariant circle (h5 Z4/step 4, note 184 sec 4).** The base map `f(x) = F(x, h(x))` extends to an
  end-preserving homeomorphism of the cylinder with an invariant essential circle; a graph orbit in Chi_P
  that starts above 3.7 and ends below 3.3 cannot exist.

Each is a statement about the image orbit `z(t)` because `z(t)` is an exact orbit of the section map
(section 1). No pullback of the tube is needed: **the tube lives in Chi_P**, and the physical orbit
enters H4/H5 at one place only, the two ends of the traverse (section 3). This relocation is the join
**J-conj** (the same content as H64/G6c); it is not re-derived here.

## 3. The traverse, in both time orders

The centred action `t` is continuous along the image orbit: Chi_P is defined on the whole safe prefix
(note 185 section 2: `R >= const p^-2`, so the chart is regular), and `t` is a smooth function on it
(note 185 section 2, read; h5 F6). So the map `t : prefix -> R` is continuous.

**Claim T (traverse selection).** If `t(s_0) >= 5d` at some time and `t(s_1) <= 2d` at another, then
there are two times between them with `t = 5d` at the first and `t = 2d` at the second, and
`2d < t < 5d` strictly in between — in either time order.

*Proof.* Take `s_0 < s_1`. The set `S = {s in [s_0,s_1] : t(s) <= 2d}` is closed and non-empty; let
`s* = min S`, so `t(s*) = 2d`. The set `S' = {s in [s_0,s*] : t(s) >= 5d}` is closed and contains
`s_0`; let `s' = max S'`, so `t(s') >= 5d`. Since `t(s*) = 2d < 5d`, `s' < s*` and `t < 5d` on
`(s',s*]`; continuity at `s'` gives `t(s') = 5d`. Then `2d < t < 5d` on `(s',s*)`. If `s_1 < s_0`,
apply the same to the reversed order. ∎

Only the intermediate value theorem is used (program `IVT`, proved in words here). The traverse is a
segment of the safe prefix; each of its points has at least 40 units of safe time in one direction when
the prefix has length at least 80 (h5 sections 2 and 7, F5), which is the hypothesis note 185 section 1
needs.

## 4. The energy identity (exact)

Write the energy in the new coordinates as note 185 (1) (read):

    E = -1/(2 I^2) + rho B + U + F,   U = -<Psi> + O(p^12 xi^3),   F = O(exp(-b0/p^3) xi^3).

Here `I`, `B`, `Psi` are functions of `z`; `B` is the outer Kepler energy in the new coordinates. Write
`B_phys = B(Phi_phys(z)) = B(z) + beta`. Put `D = [-1/(2 I^2) - E]/p^2`. Substituting and rearranging
exactly (`energy_identity_is_exact`):

    D = -rho B_phys/p^2 + rho beta/p^2 + <Psi>/p^2 - (O(p^12 xi^3) + F)/p^2.          (4.1)

With the centred action `t = (I - I_inf)/p^2`, `I_inf = (-2E)^(-1/2)`, one has exactly
(`centred_D_is_t_times_a_factor_near_one`)

    D = g t,   g = (I + I_inf)/(2 I^2 I_inf^2),   3/4 <= g <= 5/4   when |I-1|, |I_inf-1| <= 1/20.

(`the_factor_is_within_a_quarter_of_one`, checked on the corners; `g` is decreasing in each variable on
`(0,oo)`, so the corners bound it. `I = 1 + O(p^2)` by note 183.) No `||Phi_phys - id||` enters, only
`beta`, the shift of the **outer** energy.

**Size of `beta` (J-xi).** In the exterior chart `B = p^2 (|zeta|^2/2 - K xi)`
(`outer_energy_in_the_exterior_chart`). So `beta/p^2 = zeta.dzeta + |dzeta|^2/2 - K dxi`, bounded by
`|zeta| a + a/2 + K b` when `|dzeta| <= a <= 1`, `|dxi| <= b` (`shift_of_B_from_shifts_of_zeta_and_xi`).
With note 185 (2), `a = O(p^7 xi^4)`, `b = O(p^7 xi^5)`, so `rho beta/p^2 = O(p^7 xi^4)`. The leading
powers are cross-checked in `the_powers_of_xi_in_every_term` (the leading generator `G_6` has `p^6 xi^3`;
its bracket with `rho B` and the Kepler rate `sqrt(K q0) p^3 xi^2` give `p^9 xi^4`, so `rho beta/p^2`
has `p^7 xi^4`). The rest of the Lie series is J-xi.

## 5. The exterior mean-tide bound (proved)

**Claim.** `|<Psi>| <= C_Psi p^6 xi^3` on the safe prefix, with `C_Psi` from the masses.

*Proof.* `Psi` is the third-body tidal potential on the binary, a smooth function of the inner
separation `r` and the outer position `R`. Its standard Newtonian multipole expansion (join
J-multipole, textbook) is

    Psi = sum_{n>=2} c_n r^n / R^{n+1}  (the n = 0, 1 terms are removed by the barycentre choice),

with `|c_n| <= c_2 C^{n-2}` for a fixed `C`, and the leading term the quadrupole `c_2 r^2/R^3`. Write
`1/R = p^2 xi`, so `r^n/R^{n+1} = r^n (p^2 xi)^{n+1} = (r^2 p^6 xi^3)(r p^2 xi)^{n-2}`. On the safe
prefix `r = O(1)` (note 185 section 2, read). Put `rho_R = r p^2 xi`. By `the_multipole_ratio_is_below_a_half`,
`rho_R <= 1/2` for `p <= p_m`, a bound free of `d`. So

    |Psi| <= sum_{n>=2} c_2 C^{n-2} r^{n-2} (r^2 p^6 xi^3) (p^2 xi)^{n-2}
          <= c_2 r_max^2 p^6 xi^3 sum_{k>=0} (C r_max p^2 xi)^k
          <= 2 c_2 r_max^2 p^6 xi^3 =: C_Psi p^6 xi^3,

the geometric tail being at most twice its first term (`the_geometric_sum_is_at_most_twice_the_first_term`,
checked for five terms; the general tail is the same with a larger ratio bounded by `C r_max p^2 xi <= 1/2`
after absorbing `C` into the threshold `p_m`). Finally `<Psi>` is the mean of `Psi` over the exact inner
Kepler circle action on the section (the periodic action of note 185 section 2), so
`|<Psi>| <= sup |Psi| <= C_Psi p^6 xi^3`. ∎

The bound uses only: the multipole expansion (J-multipole), `r = O(1)` (note 185 section 2), and `xi <= xi_max`.
It is a bound on a known polynomial times `1/R^3`, hence a program step in principle; here its algebraic
core (the ratio and the geometric domination) is checked, and the expansion is named.

## 6. From the identity to the size bound

For `0 < p, xi <= 1`, each term of (4.1) beyond `-rho B_phys/p^2` is at most `C p^4 xi^3`
(`all_errors_are_below_C_p4_xi3`, `from_the_identity_to_A_p4_xi3`):

* `rho beta/p^2 = O(p^7 xi^4) <= C p^4 xi^3` (J-xi; `p^7 <= p^4`, `xi^4 <= xi^3`);
* `<Psi>/p^2 = O(p^4 xi^3)` (section 5);
* `O(p^12 xi^3)/p^2 = O(p^10 xi^3) <= C p^4 xi^3`;
* `F/p^2 = O(exp(-b0/p^3) p^-2 xi^3) <= C p^4 xi^3` once `exp(-b0/p^3) <= p^6`, i.e. `p <= p_F`
  (`the_F_term_is_below_p4_xi3_once_p_is_small`).

So, for `0 < p <= p_A := min(1, p_F, p_m)` (a threshold depending on the masses and `b0` only, **not on
`d`**):

    |D - (-rho B_phys/p^2)| <= A xi^3,     A = C p^4.                                  (6.1)

The largest term is the **mean tide**, not `Phi_phys - id`. It is present for any choice of coordinates
in which `t` is a normal-form action, and it is small against `D` wherever `xi` is small — that is where
the low end is tested.

## 7. The two endpoint tests

**(L) The low end, at a remote point.** Take a physical point with `rho K xi_ph <= d`, `xi_ph = 1/(p^2 R_phys)`
(J-far). There `-rho B_phys/p^2 <= rho K xi_ph <= d` (because `B_phys >= -K/R_phys = -K xi_ph p^2`). The
new `xi` obeys `xi <= 2 xi_ph` (J-xi: `dxi = O(p^7 xi^5)`, so `xi = xi_ph (1 + O(p^7 xi_ph^4))`). If
`A xi^2 <= rho K/4` — that is, `C p^4 xi_max^2 <= rho K/4`, a bound on `p` **free of `d`** — then
`A xi^3 <= (rho K/4) xi <= (rho K/4)(2 xi_ph) = rho K xi_ph/2 <= d/2`, so `D <= 3d/2` and, with
`D = g t`, `g >= 3/4`, `t <= 2d` (`low_end_hit_test_at_a_remote_point`). The error there is `p^4 xi^3`
against a size `xi`: relative `p^4 xi^2`, with no `d` in it (`relative_low_end_error_is_free_of_d`).

**(H) The high end, at the start.** Note 184's hypothesis is `-rho B_phys >= rho b0 p^2` at the start,
with `b0` fixed. If `A xi_max^3 <= rho b0/2` (again free of `d`) and `14 d <= rho b0` (that is,
`d <= d0 = rho b0/14`), then `D >= rho b0/2 >= 7d` and, with `D = g t`, `g <= 5/4`,
`t >= (7d)/(5/4) = 28d/5 >= 5d` (`high_end_hit_test_at_the_start`).

**Consequence.** The traverse of section 3 exists for every `d` in `(0, d0]` and every `p <= p_1`, with
`p_1 = min(p_A, p_m, p_L)` (the largest `p` for which both `A xi_max^3 <= rho b0/2` and `A xi_max^2 <= rho K/4`
hold) from the masses and `b0` only. For `d = p^s` this is every `s > 0` (`no_ceiling_from_the_weighted_pullback`).
With note 185's `F` exponentially small, also every `d >= exp(-a/p^3)`.

**Corrected statement.** Assume J-xi, J-multipole, J-far. Let a safe prefix start with
`-rho B_phys >= rho b0 p^2` and later reach a physical point with `p^2 R_phys >= rho K/d`. Then for
`p <= p_1` (masses and `b0`) and every `d` in `(0, d0]`, `d0 = rho b0/14`, the image orbit of the prefix
traverses `[2d, 5d]` in the centred `t` of Chi_P. Applying J-conj, H44 with H5 excludes it. Hence such
a prefix does not exist, whenever J-conj holds at that `d`. The pullback adds no condition linking `d`
and `p`.

## 8. Why the errors carry `xi^3`, and why `n` does not matter

The error in (6.1) decays with `xi`, and `xi -> 0` at the low end. The shadow sum of section 2 is
geometric in the distance to the nearer end, so the comparison error does not depend on the number `n`
of nodes (h44 section 6). The per-circuit drift of `t` is `O(p^-5 exp(-b0/p^3))` (note 185 section 3),
below `0.1 d` by the width choice `a(B+J+10) < b0` (note 185 section 5, read), so a continuous traverse
in `t` becomes a node list of H44 (J-conj).

## 9. Class-A/B/C audit, and the prohibition on the `p^M` tube

The audit of r3-k4-cnew-audit-uses (read) classifies each H3 to H6 use of `C` and `v`:

* **Class A** (`|D0 C| <= M p^4`, `|D0 phi - (C - sigma p)| <= M' p^3`, or a bound/limit of `v`): h331,
  h332, h64 S3/L4, h41-section-chart, r2-g2-family-constants, r2-g6c-h63-F-perturbation. Each is a proof
  **in the coordinates of note 183 (1)**; for `C_new = C*` it holds as it stands, and the conclusion is
  carried to the physical side as a pointwise bound or window increment. Only the generic shift
  `C_old - C_new = O(p^6)` (so `O(p^4)` in `v`) is used, from NF_SIZES.
* **Class B** (the refined row `D0 C = p^4 [Lambda X Y1 + O(p)]`, the slow pair `+-p^2 sqrt(Lambda) e`,
  or the gap `kappa p^5`): h24 both, r2-g6c-h62-return-rows, r2-g6c-h63-twist Claim B, r2-g2-corrected-interface,
  r2-g2-p0-ledger, r2-g2-graph-transform, r2-g2-joint-regime, and the `kappa` hypothesis of h41-averaged,
  h41-graph-transform, h44 both, h5 three, h64-width-exponent. Each derives its rows from the
  inner-orbit-averaged potential `<Psi>`, i.e. in the coordinates of note 183 (1). The rewrite is a label:
  the rows, multipliers and gaps are those of the map in Chi_P. No computation changes.
* **Class C** (a pointwise value of the state as physical data): h5-graph-crossing Z1 and Z2, and the two
  traverse ends here. Z1, Z2 must read "the actual base orbit" as the **true orbit written in Chi_P**, not
  as physical coordinates. A physical comparison with the `p^M` tube is **prohibited**: the change moves the
  scaled outer variables by at least `p^5` (in `v` units; `p^7` in the scaled outer variables), while the
  tube radius is `p^M` with `M > 12`, so `p^M <= p^13 < p^5` for `0 < p < 1`
  (`the_pM_tube_is_below_any_shift`, `class_C_uses_must_read_the_orbit_in_the_section_chart`). No shift
  closes a tube of radius `p^M`, `M > 12`, and the tube must stay in Chi_P (r3-k4-cnew-h4-pullback section 5;
  r3-k4-cnew-audit-uses section 4).

The one required physical transfer is the pointwise one: `v_old = v_new + O(p^4)` (`O(p^5)` at sections
under R1), used by h331, h64 L4 and r2-g6c-d1-d3. The audit is a reading (CLASSIFICATION); a missed use
would change a row's label, not the method.

## 10. What remains (strictly smaller statements)

1. **J-xi.** Prove note 185 (2) for the exterior-chart change: `dzeta = O(p^7 xi^4)`, `dxi = O(p^7 xi^5)`,
   constants free of `d`, on `xi` in `[0, xi_max]`. The leading term is checked here; the rest is the Lie
   series with `xi`-weighted majorants.
2. **J-multipole.** Write the multipole expansion and the constant bound `|c_n| <= c_2 C^{n-2}`; the
   mean-tide bound (section 5) then becomes a program.
3. **J-conj.** H41 to H44 and the H5 contradiction for the image orbit in Chi_P, with `d = p^s` (H64/G6c).
   This is the largest open piece and is not reduced here.
4. **J-far** is a hypothesis of the refutation, not a smaller statement.

The alternative reading (the section-only Poincare normalisation of the task) would normalise the
first-return map directly and produce a section barrier `C_P` with no `D0R` derivative loss; `C_P` could
be identified with `C*` a posteriori by uniqueness. This leaf reduces the pullback inside the existing
(normal-form) construction, which is the same two-end structure; the identification and the direct
`C^k` estimates of `C_P` are not attempted here.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-map-h4-two-ends.chem.py`: 27 theorems, 9 `sorry`
(J-xi, J-multipole, J-conj, J-far, NF_SIZES, R1, CLASSIFICATION, IVT, Jordan). `--sorries` lists exactly
these nine and nothing else. `general_theorem.chem.py --sorries` was not run: this leaf edits no file
that program imports. Ruff and the test suite were not run, as instructed. No float run is used; every
number here is exact rational arithmetic in the program or a bound in the prose.
