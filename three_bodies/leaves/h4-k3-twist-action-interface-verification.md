# h4-k3-twist-action-interface-verification

Lemma `h4-k3-twist-action-interface-verification`. Serves the k3-twist core and the
Hamilton–Jacobi (return-action) route to it, kind **reduction**. Checks:
[h4-k3-twist-action-interface-verification.chem.py](h4-k3-twist-action-interface-verification.chem.py).

**Status: reduced.** This leaf does two things and no more.

1. It fixes the **interface** between the action route and the corrected centred interface
   of round 2 and round 3 (`r2-g2-corrected-interface-contract`, `h41-section-chart-uniform`,
   `r2-g2-p0-ledger-h41-h43`, `r3-k3-twist-chart-split`, `r2-g6c-h64-width-exponent-choice`).
   It writes, variable by variable, which chart each downstream statement lives in, and it
   records the places where a `t_B` (= `-rho B_phys/p^2`) expression must **not** be reused in
   the centred chart `t`.
2. It re-derives, from the existing leaves, the four scalar items the task names: the centred
   **h41 (B)** bound, **REM_C8**, the two **grade-zero ledger entries**, and the two **h64
   exponent inequalities**. Each is exact algebra or a one-line order count; each is gated by
   the named sorries below.

It does **not** construct the action. The action route is written down here only as an
interface: the two-point action on the energy shell, its first variation (return time and
longitude increment) and its Legendre transform (the twist). The action leaf itself does not
exist in this tree, so **its two-point boundary terms and its energy/Legendre signs cannot be
checked against a written object**. Section 9 audits them and records each as open. That is
why the status is **reduced** and not `proved`: an open reduction (a proposed object whose own
leaves are unwritten) remains, together with eight read joins.

Under the strict closure rule this leaf is **not closed**: no second agent checked it, the
eight joins are reads, and the action route is unwritten.

## 1. Sources, and whether read

**Read in full in this pass.**

* [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md): the chart dichotomy and the exact
  shift `D_B = D(t) + p^4 Theta`, `p^6 Theta = U + rho (B - B_phys) + F` (its (Theta-exact)).
* [r3-k3-twist-band-recentering](r3-k3-twist-band-recentering.md): the corrected statement,
  the `p^7` part of the shift, the section dependence, and the "below the floor" band.
* [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md): (CS1), (CS1'),
  (CS2), (CS3); REM_C8 with `a_R = 4`, `B_R = 19/2`; the h43 sign condition; the two width
  inequalities.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md) and
  [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md): the two note-185 sorries,
  their statement and their remaining reads.
* [r3-k3-twist-leaf-edit-list](r3-k3-twist-leaf-edit-list.md): the line list, and its section 3
  proof of the centred h41 (B) bound.
* [h41-section-chart-uniform](h41-section-chart-uniform.md): (B) as first proved (the `t_B`
  form, `2 C_B p^4 <= d`), the force bounds, transversality `|Omega| <= C_Omega p^3`, and the
  drift `rho |B - B_0| <= C_B p^6`.
* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md): H41' clauses
  (A)–(D); (C0) `p^3 T = 2 pi Omega_0(t_B) + Rem`, `|Rem| <= C Omega_0 (p^3 d^(-1/2) + p^4/d)`;
  the five sorries S4a, NF_slow, NF_freq, KAPPA_o1, REM_C8.
* [r2-g2-p0-ledger-h41-h43](r2-g2-p0-ledger-h41-h43.md): entries (i), (ii-a) to (vii); the
  answer `p0(d) = c d^(1/4)`; the five sorries S-cart, CL-fixed, TWIST-ERR, K-unif, P-free.
* [r2-g6c-h64-width-exponent-choice](r2-g6c-h64-width-exponent-choice.md): the width choice and
  the conditions `a(B+J+10) < b_0`, `J_0 >= k+6`.
* [note 183](../notes/183-b-polar-torque.md) sections 1 and 2, [note 184](../notes/184-b-polar-band.md)
  section 3, [note 185](../notes/185-b-shrinking-band.md) sections 1 to 6: **read**, as the
  r3-k3 leaves quote them. I did not re-derive their hand arguments.

**Not read.** Notes 52, 89, 95, 100, 186, 187; the h43, h42, h44 leaves; the r2-g6c graph
leaves beyond what the six sources above quote. Nothing here rests on a paper. No float run was
made. The program proves no dynamics.

## 2. Joins made by reading (no program checks them)

Each is a named `sorry` in the program.

* **N185-3.** With `F` omitted the slow flow at fixed `psi` is `C^8` in the section data
  `(t, z)`, bounds free of `p` and `d`; `q_0 - q_f = O(p^4)`. Read from
  `r3-k3-twist-N185-3-smooth-slow-flow`; that leaf rests on U-A, CHART, RATES, KIN, FLOW,
  FRAME-LON.
* **N185-4.** `e = e_0 + p^4 W^3 g`, `W = W_0 (1 + p^4 W_0^2 h)`, with `g, h` `C^8` and bounds
  free of `p, d`. Read from `r3-k3-twist-N185-4-all-orders`; that leaf rests on U-A, CHART,
  IFT, FLOW.
* **U-A.** Note 185 (1): `U = p^6 xi^3 u`, `u` smooth, `C^10` bounds free of `p, d`, through
  `xi = 0`. Read from note 185 (1) and note 52's tube, through the N185-4 leaf.
* **CHG.** Note 185 section 2: the chart changes of `N, zeta, xi` are `O(p^7 xi^4)`,
  `O(p^7 xi^4)`, `O(p^7 xi^5)`, with derivatives. Read.
* **CS2-exact.** With `F` omitted, `I` and `t` are exactly constant, so the F-free circuit map
  is the skew product `(lambda, t, z) -> (lambda + omega(t,z), t, Z(t,z))`. Read from the
  C8-centred leaf, section 2; that proof is from CANON (note 185 (1)).
* **B-kepler.** In the transformed centred variables the outer binding obeys `-B <= K/R`.
  Note 185 section 2 uses this for the **physical** `B`; that the same `B` is the same Kepler
  function of the changed coordinates is my reading, not a derivation.
* **F-drift.** Note 185 (6): one circuit moves `t` by at most `C p^-5 exp(-b_0/p^3)`. Read,
  quoted; its Gronwall induction is not redone.
* **H41-rest.** The mass-only part of h41 (B) (inner drifts `O(p^3)`, transverse return,
  `|Omega| <= C_Omega p^3`), and the outer-binding drift `rho |B - B_0| <= C_B p^6`, carry over
  to the centred chart. **Not written out in any leaf** (leaf-edit-list section 4, section 3
  last paragraph). This is the weakest join of the leaf.

## 3. The action interface: the dictionary into the corrected variables

The action route works at **fixed energy** `E` (and fixed `L`, hence fixed `p`). Its objects and
the corrected interface's objects must be matched variable by variable. The route's natural
coordinate is the **centred** action variable

    t = (I - I_inf)/p^2,   I_inf = (-2E)^(-1/2),   p^2 D(t) = -1/(2 I^2) - E,

which is note 185 section 1's `t` and `D`. The corrected contract of round 2 also states its
return-time clause (C0) in the **physical** chart `t_B = -rho B_phys/p^2`. The two are related
**exactly** (chart-split (Theta-exact)):

    D_B := -rho B_phys/p^2 = D(t) + p^4 Theta(t, z; p),   p^6 Theta = U + rho(B - B_phys) + F,

and at the section `Theta = (gamma/2) W_0^3 (1 + O(p^2))`, `C^8` in `(t, z)` with norms free of
`d` (chart-split sections 2, 3). The shift is **absolute** (`p^4` with `Theta` of order one),
so on a variable of size `d` it is a relative shift `p^4/d`, which is where the whole `t_B`
versus `t` dichotomy comes from.

**The interface contract.** The action route must deliver the following, and this is where each
one lands downstream. No `t_B` expression is reused in the centred chart; the column "chart"
names the coordinate the statement is phrased in.

| Action-route output | Corrected-interface target | Chart | Leaf |
| --- | --- | --- | --- |
| first variation in `E` = full circuit time `T(t,z)` | (CS1) `p^3 T = 2 pi K (rho/(2D(t)))^(3/2)(1+R)`, `\|\|R\|\|_8 <= C p^4` | centred `t` | C8-centred §1 |
| first variation in `I` = longitude increment `omega(t,z)` | (CS1') `p^3 omega = (K/I^3)(rho/(2D(t)))^(3/2)(1+r)`; note 185 (5) | centred `t` | C8-centred §1 |
| second variation / Legendre dual in `t` = twist `d omega/dj` | h43 twist input `Omega_0'(t)` and the sign `\|Rem'\| <= m_d/4` | centred `t`, `j=t/d` | C8-centred §6 |
| Legendre transform pair `(T, omega)` vs `(D, I)` | contract (C0) `p^3 T = 2 pi Omega_0(t_B) + Rem` | physical `t_B` | contract §1, §3 |
| same `omega` read against `Omega_0(t_B)` | TWIST-ERR `C(p + p^4/d)` for `d >= 4C_B p^4`; if `t_B` is used the ceiling `s<4` returns | physical `t_B` | ledger §2, band-recentering C2 |
| width exponent from the F-perturbation | `a(B+J+10) < b_0` | chart-free | note 185 §5, h64 §3.4 |
| width exponent against the twist scale | `a(B-3/2) < b_0` | chart-free | C8-centred §5 |

**The three traps the task names, resolved:**

1. **No silent `t_B` reuse.** The action's `T` and `omega` are functions of the centred `t`.
   The contract's (C0) is a `t_B` statement. The translation between them is the exact shift
   above, not an identity: the `p^4/d` of (C0) is the `x = p^4 Theta/D` factor. A leaf that
   writes `Omega_0(t)` where the contract wrote `Omega_0(t_B)` (or the reverse) changes the
   answer by a relative `p^4/d`, which is **not** small in the H6 range `exp(-a/p^3) <= d`.
   The dictionary above is the fix: every downstream statement carries its chart.
2. **Frame/chart terms.** `D_B - D = p^4 Theta` folds the mean quadrupole `U`, the outer change
   `rho(B - B_phys)` (of size `O(p^9 xi^4)`, i.e. `O(p^3)` after division by `p^6`) and `F`
   into one absolute shift. The `O(p^3)` outer piece is `C^8` by CHG; `F/p^6` is exponentially
   small; `U/p^6 = W^3 u/q_0^3` is smooth through `t = 0` by U-A and N185-4. So no frame term
   appears at order `p^3` in the centred chart (N185-3 section 8).
3. **`F` restored.** Note 185 (6) compares the F-free and F-restored circuit maps **in the same
   coordinates**, so its `C eps^(-B) exp(-b_0/p^3)` loss is chart-free (C8-centred §5, 7 item 5).
   The chart question does not arise for the `F` comparison.

## 4. The centred h41 (B) bound

**Statement (CENTRED-B).** Fix the masses with `alpha != beta`, `24 d <= rho K`, `0 < d <= d_0`,
`|E+1/2| <= eta p^2`. In the centred chart on the band `d <= t <= 6d`, with `F` omitted, a bound
outer orbit satisfies `R <= 4 rho K/(p^2 d)`. The constants are free of `d`.

**Proof, given CS2-exact, U-size, B-kepler.** Let `x = 1/R`.

1. *The binding identity.* With `F` omitted, `E = -1/(2 I^2) + rho B + U` (note 185 (1)) and
   `p^2 D = -1/(2 I^2) - E` (note 185 section 1), so `-rho B = p^2 D + U` exactly.
   Program: `the_binding_identity_in_the_centred_chart`.
2. *No drift in `D`.* By CS2-exact, `t`, hence `D`, is constant along the circuit. By H-DPRIME
   (`D' in [1/2,2]`) and `D(0) = 0`, `D(t) >= t/2 >= d/2` on the band. There is no drift term.
   (H-DPRIME is a hand join of chart-split section 0, P; it is standard and not re-checked
   here.)
3. *The quadratic bound.* `x = 1/R`, so `xi = 1/(p^2 R) = x/p^2` and `U = p^6 xi^3 u = x^3 u`;
   U-size gives `U >= -C_U x^3`. B-kepler gives `-rho B <= rho K x`. Hence
   `rho K x + C_U x^3 >= -rho B + C_U x^3 >= p^2 D + U + C_U x^3 >= p^2 D`.
4. *Scaling.* Put `x = y x_*`, `x_* = p^2 D/(2 rho K)`, and `k = C_U (p^2 D)^2/(8 (rho K)^3)`,
   so `C_U x_*^3 = p^2 D k`. Then `rho K x + C_U x^3 = p^2 D (y/2 + k y^3)`. With
   `p^2 D > 0`, step 3 gives `y/2 + k y^3 >= 1`. Program:
   `the_outer_bound_scales_exactly_to_y_over_two_plus_k_y_cubed`,
   `the_definition_of_k_matches_the_substitution`.
5. *The `d`-free smallness.* `k <= 1/2` reads `C_U p^4 D^2 <= 4 (rho K)^3`. On the band
   `D <= 7`, so `D^2 <= 49`, and `49 C_U p^4 <= 4 (rho K)^3` suffices: a condition on `p` and
   the masses only. Program: `the_condition_on_k_is_free_of_d_on_the_band`. With `k <= 1/2`
   and `y >= 0`, `y/2 + k y^3 >= 1` forces `y >= 1` (if `y < 1` then
   `y/2 + k y^3 < y/2 + y^3/2 = (y+y^3)/2 < 1`). Program:
   `a_bound_orbit_needs_only_a_d_free_smallness`,
   `the_half_of_y_plus_three_halves_is_strictly_below_one_when_y_is`.
6. *Conclusion.* `x = y x_* >= x_* = p^2 D/(2 rho K) >= p^2 d/(4 rho K)`, so
   `R <= 4 rho K/(p^2 d)`. No power of `d` was imposed except the band itself.

**Why this differs from the `t_B` proof.** In `t_B`, h41 (B) closes the orbit over one arc from
`-rho B >= d p^2 - C_B p^6 >= d p^2/2`, hence `2 C_B p^4 <= d`. That is a **power** of `d`. In
the centred chart step 2 removes the drift entirely, and the smallness step 5 is a power of `p`
only. The difference is exactly the `p^4` absolute shift: the `t_B` argument charges the
periapsis size of the drift against the apocentre margin, which the centred argument does not
have to do.

**With `F` restored — open.** With `F` in step 1 the identity becomes
`-rho B = p^2 D + U + F`. The `F` term is `O(exp(-b_0/p^3) x^3)` and "joins `C_U` for small
`p`", i.e. it is absorbed into the cubic term, and F-drift moves `t`, hence `D`, by at most
`G = C p^-5 exp(-b_0/p^3)` per circuit, which is `<= d/2` for `d >= exp(-a/p^3)`, `a < b_0`,
small `p` (edit-list section 3, step 6). This is a **per-circuit** statement. Turning it into
the all-time bound over arbitrarily many circuits is the h64 machinery (S4(EXCL), the graph
construction), not a one-line step. I record the F-restored bound as **conditional on F-drift
and on h64's S4(EXCL)**, and I do not claim it. (This is precisely the point of the action
route: to sidestep the per-circuit drift by a single scalar generating function. That object is
unwritten; see section 9.)

## 5. H41-rest

**Statement (H41-REST).** The mass-only part of h41 (B) — the inner drifts `O(p^3)` of
`s, k, m, c, eps, b`, the outer-binding drift `rho |B - B_0| <= C_B p^6`, and the transverse
return with `dtheta/dchi in [1-C_Omega p^3, 1 + C_Omega p^3]` — is unchanged by the change to
the centred chart, with the same mass-only constants.

**Status: open join.** h41-section-chart-uniform proves these in the `t_B`/physical chart (its
sections 3 and 6). The centred chart is a `C^8` diffeomorphism of the physical one whose
`t`-shift is the absolute `p^4 Theta`; a `t`-derivative of a mass-only quantity therefore gains
no `d`, and the drift bounds are pointwise in `(t, z)`, so they should carry over verbatim. But
this is **not written out**, and it is not immediate: the inner drifts involve the section
`theta = theta_s`, which is fixed in both charts, and the transverse-return argument uses the
section transversality `dtheta/dchi >= 1/2`, which is chart-independent. I state H41-REST as a
join and mark it a `sorry`. It is the weakest link of section 4.

## 6. REM_C8

**Statement.** `Omega~(t) = K (rho/(2 D(t)))^(3/2)`; `Rem = p^3 T - 2 pi Omega~ = 2 pi Omega~ R`
with `||R||_{C^8(j,z)} <= C p^4` (CS1). Then `||Rem||_{C^8(t)} <= C p^4 d^(-19/2)`.

**Proof.** `Omega~ <= C d^(-3/2)` on the band. One `t`-derivative is `d^-1` times a
`j`-derivative (`j = t/d`), and `R` has bounded `j`-derivatives, so eight `t`-derivatives cost
`d^(-8)` in addition to the `d^(-3/2)` of the prefactor: `d^(-3/2-8) = d^(-19/2)`. This is
REM_C8 with `a_R = 4`, `B_R = 19/2` (C8-centred section 6). Program: `the_rem_c8_exponent`.

**Status.** Conditional on N185-3 and N185-4 only (C8-centred section 6); its C^0 part is (C0),
proved by hand in the contract leaf, section 3. `B_R = 19/2` is crude; the contract asks only
for some `a_R > 0`, `B_R`. Replacing `Omega~` by `Omega_0(t) = K(rho/(2t))^(3/2)` multiplies by
`c(t) = I_inf^(3/2)(1 + p^2 t/(2 I_inf))^(-3/2)`, whose **value** is `1 + O(p^2(d+eta))` but
whose `j`-log-derivative is at most `(3/4) p^2 d/I_inf`, with **no** `eta` (C8-centred section 6).
The `p^2 eta` in the value is the `M1` correction of the edit list, not a `p^2 d`.

## 7. The two grade-zero ledger entries

The p0 ledger (r2-g2-p0-ledger-h41-h43) lists entries (i) and (ii-b) with exponent `1/4` in the
`t_B` chart. Re-based on the centred chart both drop to grade **0**.

**Entry (i), `2 C_B p^4 <= d`.** In the centred chart this is the h41 (B) condition of section 4,
which needs no power of `d`: its smallness step is `49 C_U p^4 <= 4 (rho K)^3`, a condition on
`p` and the masses. So entry (i) is grade 0 **given CS2-exact, U-size, B-kepler** (and H41-rest
and F-drift for the F-restored form). The ledger's own remark that (i) and the `p^4/d` of the
twist "have the same origin" (drift of the binding against a margin `d p^2`) is a `t_B`
statement: the margin is `d p^2` only after the absolute shift is read as a relative one.

**Entry (ii-b), `|a' + b_t - Omega_0'| <= m_d/4`.** By C8-centred section 6, `|Omega~'| <= 2 Q`,
`Omega~ <= 2 Q d`, `Q = K(rho/2)^(3/2) d^(-5/2)`, and `m_d = (3/2) Q 6^(-5/2) >= (3/2) Q/89`
(using `6^(5/2) <= 89`). If `|R|, |R_j| <= e_4 = C_R p^4`, then `|Rem'| <= 4 Q e_4 <= m_d/4`
once `C_R p^4 <= 3/2848`, an inequality with **no `d`**. Program:
`the_h43_sign_constant_is_free_of_d` (checks `4 * 3/2848 = (3/2)/89/4` and `6^5 <= 89^2`).
So entry (ii-b) is grade 0 **given REM_C8**.

**The ledger's `p0(d) = c d^(1/4)` is the `t_B` answer.** With (i) and (ii-b) both at grade 0
in the centred chart, and entries (ii-a) vacuous (`-1/2`), (v) of grade 0 in the `ell` chart
(ledger section 3), the centred exponent is `max(0, e_kappa, e_cmp, b_fix/(N-a_fix))`, which can
be made arbitrarily small by a large order `N` (ledger section 5). The `d^(1/4)` is not a bound
the centred argument needs; it is the `t_B` reading. This is the ledger re-basing the edit list
asks for, made explicit here. I do **not** apply the edit to the ledger (the task forbids
editing it); I record the corrected grade.

## 8. The two h64 exponent inequalities

h64 (r2-g6c-h64-width-exponent-choice) fixes one exponential width by choosing `a > 0` with

    a(B + J + 10) < b_0                                     (note 185 section 5)

and `J_0 >= k + 6` (h64 section 3.4, the drift repair). The C8-centred leaf adds a second
condition, against the twist scale `p^(-3) d^(-3/2)`:

    a(B - 3/2) < b_0.                                       (C8-centred section 5)

**Verification.** For `J >= 0`, `B + J + 10 > B - 3/2`, and `a >= 0`, so the first inequality
**implies** the second: the twist-scale condition adds no restriction. Program:
`the_h64_second_exponent_inequality_is_implied`. Likewise `B + k + 16 <= B + J + 10` once
`J >= k + 6`, so the drift condition is covered by the same `J`: program
`the_h64_drift_exponent_is_covered_by_the_same_J`. So all three inequalities
(`B+J+10`, `B-3/2`, `B+k+16`) are satisfied simultaneously by the h64 order of choice
(`n_D -> b_0 -> B, M_0 -> J_0 -> J -> a`), with `a` chosen last and small. Program:
`the_h64_first_exponent_inequality`. No new lower bound on `a`, and hence no ineffectivity, is
introduced. (The constants `b_0, B, J` themselves remain unextracted primitives, as h64
section 7 and ROUND2 record; this leaf does not extract them.)

## 9. Independent audit of the action route

This section is the required check. It is a **self-audit**: I am not a second agent, so under
the strict rule it does not close the leaf. It targets the five failure modes the task names.
For each, the honest verdict:

* **Two-point boundary terms.** The two-point action has endpoint contributions at the two
  section points; the first variation is a bulk term plus `[p dq]` at the endpoints. For the
  boundary terms to drop out one needs the section to be transverse with the flow crossing it
  once, `dtheta/dchi in [1/2,3/2]`. That is exactly h41 (B)'s transversality (h41-section-chart-uniform
  section 3, `dtheta/dchi = 1 - Omega`, `|Omega| <= C_Omega p^3`). So the boundary terms reduce
  to h41 (B) — but the action's own normalisation of the endpoint primitives is **not written
  down**, and the `p^7 Theta_1(lambda, ...)` part of the shift depends on `lambda`, which enters
  the composed map as `lambda + omega(s)` with `omega_s ~ p^(-3) d^(-3/2)` (band-recentering
  section 5, HERMAN-NORM). Whether the boundary terms stay `O(p^4)` after that composition is
  **open**. Verdict: **reduces to h41 (B) plus HERMAN-NORM; open.**

* **Energy/Legendre signs.** The energy identity `-rho B = p^2 D + U` (section 4 step 1) and the
  sign `U > 0` at the section (the averaged quadrupole is repulsive relative to the monopole, so
  `D_B > D`, `t_B > t`, and the physical chart sees the **smaller** twist `Omega_0(D_B) <
  Omega_0(D)`; chart-split section 3, sign) are the two signs. The Legendre transform's
  convexity is what makes the twist a scalar generating function's second derivative. The sign
  of `U` is checked in chart-split (`the_theta_is_bounded_below_near_periapsis`); the Legendre
  transform itself is **not written**. Verdict: **the two energy signs are read/checked; the
  Legendre transform is open.**

* **Opposition section.** At `theta = pi` (`phi` near `pi`) the section factor is
  `k.N = l x` with `x = -1`; since `x^2 = 1`, `(k.N)^2 = l^2` and `a^2(2 - 3 c^2)` is the same
  as at alignment. Program: `the_section_factor_is_the_same_at_alignment_and_opposition`. So
  the opposition section is covered by the same algebra; note 185 section 3 says its added
  primitive constants multiply zero means and the circle means are unchanged. Verdict:
  **checked for the scalar factor; the primitive lower limits are read, not recomputed.**

* **Small negative `t` in the chart comparison.** The centred band is `t in [d, 6d] > 0`, but
  the chart comparison `S-SPLIT` holds on a fixed domain `|t| <= t_1` that includes small
  `t < 0`. N185-4 section 5 covers this: for `t >= 0` the root is used only where `W >= 0`; for
  small `t < 0`, `W_0 >= x >= -2|t|/t_1` and `|x| = O(|t|)`, so the point stays in the U-A
  tube and analytic continuation gives the same Cauchy bounds. The band-recentering leaf
  (its (ii')) adds that **below the floor** `d < p^4 theta_m/12` the physical band maps to
  centred `t < 0`, so no statement about H6 (which is `t > 0`) can be read off a `t_B`
  statement in that range. Verdict: **the `t<0` extension is a read (N185-4 U-A); the "below
  the floor" separation is proved in band-recentering (ii').**

* **`F`-restored map.** Note 185 (6)/(CS3): the F-perturbed circuit map is `P_0 + E` with
  `||E||_{C^8(lambda,j,z)} <= C eps^(-B) exp(-b_0/p^3)`, compared **in the same coordinates**,
  so the chart is irrelevant to this step. Its residual open part is exactly the `1/W`-pole
  question of k3-ROUND3: if a correction in N185-3, N185-4 or ETA_SMOOTH carried a negative
  power of `xi`, the centred error would lose `1/d` and the dichotomy would change. Note 185
  section 3 asserts there is none; this is **not rederived here**. Verdict: **open (the `1/W`
  pole).**

## 10. Sorries and what each stands for

The program's `--sorries` lists exactly eight: **N185-3, N185-4, U-A, CHG, CS2-exact, B-kepler,
F-drift, H41-rest** (section 2). In addition, this leaf leaves open:

* the **action route itself** (two-point action, its normalisation, its Legendre transform) —
  an open reduction, not a `sorry`, because no proof file for it exists to point to;
* **HERMAN-NORM** (band-recentering section 8 item 5): whether h43's smallness norm is
  twist-weighted, which decides the `p^7/d` term of section 9;
* **S4(EXCL)** of h64, which the F-restored centred (B) bound needs (section 4);
* the **`1/W` pole** of k3-ROUND3 sections k3 summary and obligations.

## 11. Checks run

    uv run chemlean three_bodies/leaves/h4-k3-twist-action-interface-verification.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-action-interface-verification.chem.py

The first prints "not finished (13 theorems; resting 1 on sorry, 10 on assumptions)". No theorem
failed. The second lists exactly the eight joins of section 2. The program checks scalar algebra
and interface identities only; it proves no dynamics. No float run was made. No test suite,
`ruff`, or `--sorries` on `general_theorem.chem.py` was run, as the task says the full-repo
checks belong to the final judge. Only this file and its program were written; no round-1,
round-2 or round-3 leaf was edited, and no other worktree or checkout was touched.
