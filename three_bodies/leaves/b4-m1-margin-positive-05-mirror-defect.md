# b4-m1-margin-positive-05-mirror-defect: the dressed-margin coboundary and the compact-phase mirror defect

Serves node M1 outside H (group m1-margin) and the inventory residual ids **m1-margin-r32**
(planar twist / radial mirror) and **m1-margin-r38** (the mirror defect). Kind: new-math.
Program: `b4-m1-margin-positive-05-mirror-defect.chem.py` (14 theorems, 3 named `sorry`).

**Status: proved-conditional.** Two statements are proved outright with all steps shown: the
**telescoping equivalence** (the leg residual sums to a uniformly bounded amount over all trips if
and only if it is the boundary difference of a bounded order-2 dressing), and the **exact
conservation of total angular momentum**, which eliminates the wall branch of the lemma as a model of
the true compact phase. The reduced pendulum is re-derived and its first integral is checked exactly.
The lemma is then reduced to two named `sorry`: (S1) the order-2 dressing exists on the true arc;
(S2) the true compact phase is the radial mirror up to summable errors (node S2). Neither is closure.
No uniform positive floor for the parent M1 claim is reached: the conditional result is **bounded
variation** of the spin and the margin, `O(S^-1/2)`, not a floor, and the amplitude-versus-margin
comparison is left open (section 6).

The lemma this file answers: *for the corrected dressed quantity `I - g`, is the first-order `S^-3`
drift the coboundary `g_E - g_L`, is the `O(S^-9/2)` residual a boundary difference that telescopes
over all trips, and is the compact phase a radial mirror giving a pendulum bound on the spin?*

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `r2-g2-m1-energy-adiabatic-defect.md` sections 1 to 9 | **read in full** (Theorem 1, the sign/boundary/bracket corrections F1 to F5, the corrected telescoping, section 7) |
| `r2-g2-m1-reversibility-sign-cancellation.md` sections 1 to 11 | **read in full** (rho = MT, Theorem 1, the wall Prop 9, the radial mirror Prop 10) |
| `m1o-reentry-same-pair-gap-floor.md` (Thm A, Thm B, Lemma L, Lemma AV, Lemma PC) | **read in full** |
| `r2-g2-m1-planar-slow-reduction.md` section 6 (the S-uniform Lie order count) | **read** |
| `r2-g2-m1-leg-is-secular-flow.md` (header, C1, C3) | **read** |
| `b4-m1-margin-local-05-uniform-dr.md` (Prop H, C, A, DR, S, Z) | **read** |
| `LEAF_B.md` top, `leaves/README.md`, `leaves/ROUND2.md`, `CORE-c1-drift.md`, `CORE-c2-m1.md`, `B-NONH-AUDIT.md` section 6 | **read** |
| `chemlean/docs/specs/language.md`, `sorry.md` | **read** |
| GMPS, FHL, Herman, Kozai, Lidov, Meyer-Marsden-Hall, Neishtadt | **not read.** Nothing here rests on them. |

Hand joins, none checked by a program:

- **J-eq.** The Newtonian equations in Jacobi variables; `J = mu_in s + mu_out h` is exactly
  conserved. (Textbook; the program checks the scalar split, not the flow.)
- **J-AV.** Lemma AV of `m1o-reentry` (Kepler averaging) for the tide series `k = 2, 3`; constants by
  compactness, not computed. This is Theorem 1's second-piece input.
- **J-OC.** The Lie order count of `planar-slow-reduction` section 6: each averaging step gains the
  adiabatic factor `S^(-3/2)`. It is stated there for the autonomous slow variables, not for the
  time-dependent form `I' = dW2/dt - grad_Y W2 . Y'`; that passage is part of S1 below.
- **J-LEG.** The assembly of Theorem 1 from the four bounds of `energy-adiabatic-defect` section 3.
- **J-RED.** The lift of the reduced pendulum on `(s, h, psi)` to the true 4-D return map on `{R = S}`
  (leg turning angle `psi = 2 phi = B h`, `leg-is-secular-flow` C1, read).
- **J-SAND.** The turn sandwich `(275/686) B <= u R <= (345/343) B` (`b4-m1-margin-local-05`, read),
  used only in section 6 to relate the margin floor to bounded diameter.

Named `sorry` (see the program's `--sorries`):

1. `S1_order_two_dressing_exists`.
2. `S2_compact_phase_is_a_radial_mirror_up_to_small_errors`.
3. `S3_reduced_pendulum_lifts_to_the_true_return_map`.

No float run is used anywhere in this file. Every number is an exact fraction or an exact exponent.

## 1. Setting and the two exact identities

`G = 1`. Inner pair `(i, j)`, third body `k`. `kappa = m_i + m_j`, `mu = m_k`,
`M0 = kappa + mu`, `m_red = m_i m_j/kappa`, `mu_in = m_red`, `mu_o = kappa mu/M0`. Jacobi variables
`q = x_j - x_i`, `u = q'`, `r = |q|`, `s = q x u` (signed spin, planar), `I = |u|^2/2 - kappa/r`
(pair energy); outer `Y = x_k -` (pair centre), `R = |Y|`, `N = Y/R`, `h = Y x Y'`.

**Total angular momentum.** `J = mu_in s + mu_o h` is an exact first integral of the flow (J-eq).
This one fact drives section 4.

**Tide.** `W = mu [1/(beta |Y - beta q|) + 1/(alpha |Y + alpha q|)]`, `F = grad_q W`,
`W2 = W - W(0, Y)`, and `I' = u.F = dW2/dt - grad_Y W2 . Y'` (exact chain rule;
`energy-adiabatic-defect` eq. (1), read).

**Dressing.** `<.>` is the mean over the mean anomaly of the osculating pair orbit. Put
`g := W2(q, Y) - <W2>(z; Y)` and `Ibar := I - g`. On a leg `|g| <= G := C S^-3`
(`energy-adiabatic-defect` Theorem 1).

**Exponent dictionary.** `eps = S^-3` (tide), `delta = S^(-3/2)` (adiabatic ratio `|R'|/(R n)`),
`T = S^(3/2)` (leg time). Then `eps T = delta` and `eps delta = eps^2 T = S^(-9/2)`. Checked exactly
(T1).

## 2. Part I. The first-order drift is the coboundary `g_E - g_L` (Theorem 1, re-derived)

**Theorem 1** (of `energy-adiabatic-defect`, read; assembled here in its own notation). Under the
box of `m1o-reentry` Theorem A there is `C_Z` with

    |Ibar(E) - Ibar(L)| <= C_Z S^(-9/2),     equivalently   I(E) - I(L) = g_E - g_L + O(S^(-9/2)).

*Proof sketch (the four bounds, J-LEG).* Split `grad_Y W2 . Y' = sum_k w_k [q^(k)]`.
(a) Tail `k >= 4`: absolute exponent `>= 5 > 9/2`. (b) `k = 2, 3`: average, `w_k f_k = w_k fbar_k +
w_k (f_k - fbar_k)`; the first piece is `d<W_k>/dt - D_z<W_k>.F` (integrates to `S^(-k+1) L`, `k=2`
gives `S^(-9/2)`); the second is Lemma AV (J-AV), boundary `S^(-9/2)`, bulk `S^(-9/2)`. (c) Sum:
`int grad_Y W2 . Y' = [<W2>]_L^E + O(S^(-9/2))`, so `I(E) - I(L) = [g]_L^E + O(S^(-9/2))`. QED

So the **first-order `S^-3` drift of `I` per leg is exactly the coboundary `g_E - g_L`**; there is no
first-order outer-leg secular drift.

**Remark (why `k = 3` does not spoil it).** The octupole `W_3` would give an absolute drift `S^-4`,
larger than `S^-9/2`; it is removed only because it is *averaged* (it vanishes for equal inner masses,
but the proof does not use that). In any form that leaves `k = 3` unaveraged the claim fails at
`S^-4`. This is the sharp fix flagged as F1 to F3 of the source.

## 3. Part II. The residual: telescoping equivalence (new)

The per-leg residual `r_n := Ibar(E_n) - Ibar(L_n)` is `O(S^-9/2)` per leg, but the source's section 7
shows it is **not** summable by this bound alone: `N` legs give `N C S^-9/2`, and `9/2 > 0` makes the
threshold grow with `S` (checked exactly, T3). The task asks: is the residual a boundary difference
that telescopes over all trips? The following makes that an exact equivalence.

**Theorem 2 (telescoping equivalence).** Let `r_n`, `n = 0, 1, 2, ...`, be the leg residuals at the
re-entries `E_n` of an orbit that returns to `R = S` infinitely often, and suppose the sequence
`E_n` is infinite. Then

    sup_N |sum_{n=0}^{N-1} r_n| < infinity

**if and only if** there is a bounded function `g2` on the re-entry section with

    r_n = g2(E_{n+1}) - g2(E_n)    for every n.

*Proof.* (`<=`) The sum telescopes: `sum_{n<N} r_n = g2(E_N) - g2(E_0)`, bounded by `2 sup |g2|`.
(`=>`) Suppose `|sum_{n<N} r_n| <= B` for all `N`. Define `g2(E_0) := 0` and, for `n >= 0`,
`g2(E_{n+1}) := -sum_{k=0}^{n} r_k`. Then `|g2| <= B` on the orbit, and
`g2(E_{n+1}) - g2(E_n) = -sum_{k<=n} r_k + sum_{k<=n-1} r_k = -r_n`, so `r_n` is the boundary
difference of `g2`. QED (The construction is explicit; the forward direction is checked on a
concrete chain, T4.)

**Consequence.** The summability of the residual is *exactly* the statement that the order-2 averaged
quantity `g2` exists on the true arc. The `planar-slow-reduction` order count (J-OC) says each
averaging step gains `S^(-3/2)`, so the order-2 dressing has size `eps delta = S^(-9/2)`, matching the
residual. But J-OC is stated for the autonomous slow variables, and the true equation is the
time-dependent `I' = dW2/dt - grad_Y W2 . Y'`; exporting the order count to that form is the open
input:

**Sorry `S1_order_two_dressing_exists`.** There is `C_2` and an order-2 dressing `g2` on the
re-entry section, `|g2| <= C_2 S^(-9/2)`, with `r_n = g2(E_{n+1}) - g2(E_n) + O(S^-(3(N+1)/2+3/2))`
for a Lie series of order `N` (so the residual is a boundary difference to every order). Then by
Theorem 2 the residual telescopes, to `O(S^-9/2)` in aggregate. This is the strengthening proposed in
`energy-adiabatic-defect` section 7.

## 4. Part III. The compact phase: J conservation eliminates the wall (new)

The source `reversibility-sign-cancellation` poses two reversible compact-phase models: the **wall**
(`Y' -> -Y'`, one-signed drift to `e = 1`) and the **radial mirror** (`Y' -> Y' - 2 (Y'.n) n`,
pendulum libration). This section shows the wall is **not realizable by the true flow**.

**Theorem 3 (the wall breaks an exact first integral).** `J = mu_in s + mu_o h` is exactly conserved
by the flow. The wall maps a re-entry state `(q, u, Y, Y')` to `(q, u, Y, -Y')`: it keeps `s` and
flips `h`. Hence `Delta J_wall = mu_o (h(+Y') - h(-Y')) = -2 mu_o h`, nonzero whenever `h != 0`
(checked exactly, T5).

**Corollary.** No orbit of the true flow realizes the wall as its compact phase. The one-signed drift
of the wall is driven by `Delta J != 0` per trip, which the flow forbids. So the **wall branch of the
lemma's dichotomy is empty for the true flow**, and the counterexample it would supply must come from
a `J`-conserving mechanism instead — the Chazy `OS+` / GMPS route of node O/P (`c1-c1`, `c2-m1-a3`),
not from a broken first integral.

**Theorem 4 (the radial mirror keeps `J` and the split).** The radial mirror keeps `R`, the speed
`|Y'|` and `h = Y x Y'`; hence `J` is kept. Since `Delta J = 0` exactly for the flow, the spin and
outer angular momentum obey the exact split `Delta s = -(mu_o/mu_in) Delta h` over any phase (checked
exactly, T6).

**Consequence (the defect is `J`-blind).** Write the true compact phase as mirror `+` defect. Because
the flow keeps `J` identically, the defect's action on `(s, h)` obeys `mu_in Delta s_defect +
mu_o Delta h_defect = 0` (T10). So the defect cannot produce a one-signed spin drift without a
compensating `h`-drift; the only surviving question is how the `J`-conserving defect redistributes
the *axis* `psi` and the *magnitude* `h`.

## 5. Part IV. The reduced pendulum on `(s, h, psi)` (re-derived)

The source's Prop 10 (read): per trip, `ds/dn = K e^2 sin 2 psi` and `d psi/dn = B h`, with
`K = (15/4) mu a^2 L ~ S^(-3/2)`, `B = 2 sqrt(2(1-rho_)/(gamma S)) ~ S^(-1/2)`, `e^2 = 1 -
s^2/(kappa a)`, and `h = (J - mu_in s)/mu_o` from Theorem 4.

**Proposition 5 (exact first integral).** The reduced flow keeps

    E = (B/K) integral^s h(x)/e(x)^2 dx + (1/2) cos 2 psi.

*Proof.* `dE/dn = (B/K)(h/e^2)(ds/dn) + (1/2)(-2 sin 2 psi)(d psi/dn) = (B/K)(h/e^2)(K e^2 sin 2 psi)
- sin 2 psi (B h) = B h sin 2 psi - B h sin 2 psi = 0`. Checked exactly (T7). QED

**Proposition 6 (amplitude and period).** With `D = (mu_in/mu_o) K e^2`, small oscillations are the
pendulum `d psi/dn = B h`, `dh/dn = -D sin 2 psi`, and

    h_max^2 = 2 (D/B) sin^2 psi_0,    period = 2 pi / sqrt(2 B D).

Since `D/B ~ S^-1`, `h_max ~ S^(-1/2)`; since `B D ~ S^-2`, the period `~ S`. Hence
`|s_n - s_0| <= (mu_o/mu_in) h_max = O(S^(-1/2))` **for every `n`** (re-derived; exponents checked
exactly, T8; the source's float runs are evidence only and are not premises).

The reduced model therefore **confines the spin**: a per-trip loss `S^(-3/2)` is real, but over a
period it cancels, and the total never exceeds `O(S^-1/2)`.

**Sorry `S2_compact_phase_is_a_radial_mirror_up_to_small_errors`.** The true compact phase transports
`(s, h, psi)` like the radial mirror up to errors whose sum over `S` trips is `o(S^-1/2)` in `s` and
`o(1)` in `psi` (the source's statement, read; node S2). The source is explicit that this is **hard**:
with `h = O(S^-1/2)`, the third body's free Kepler pericentre is `O(S^-1)`, far inside the pair, so
the real compact phase is a close three-body encounter, not a mirror.

**Sorry `S3_reduced_pendulum_lifts_to_the_true_return_map`.** The lift of Prop 5-6 to the true 4-D
return map (joins J-RED and J-LEG).

## 6. Part V. The conditional statement, and what it does not give

**Conditional Theorem 7.** Fix the M1 setting: one pair `(i, j)`, infinitely many launches `L_n` at
`R = S`, same pair nearest, NOHIT(`d`), and the box of `m1o-reentry` Theorem A. Assume (R1) the leg
residual is a bounded boundary difference (`S1`, so `|sum_{k<n} r_k| <= C_2 S^(-9/2)` for all `n` by
Theorem 2), and (R2) the compact phase is the radial mirror up to summable errors (`S2`). Then the
dressed margin telescopes,

    u_N - u_0 = (g_N - g_0) + sum_{n=1}^{N} r_n + sum_{n=0}^{N-1} kappa_n,

with `|g_N - g_0| <= 2G`, `|sum r_n| <= C_2 S^(-9/2)`, and `|sum kappa_n| <= C_psi S^(-1/2)` (the
pendulum amplitude of Prop 6). Hence for every `n`

    |u_n - u_0| <= 2G + C_2 S^(-9/2) + C_psi S^(-1/2) = O(S^(-1/2)),

and the spin, eccentricity and semi-latus rectum vary by `O(S^-1/2)` for all trips. The exponent
`-1/2` dominates (T11). This is **bounded variation**, not a floor.

**What is missing for a floor (honest).** A uniform positive floor `u_n >= m > 0` — the parent M1
claim — needs one of:

1. **Amplitude versus margin.** `u_0 = O(S^-1)` at height `S` for a bound outer orbit, while the
   variation is `O(S^-1/2)`, so bounded variation alone does not force `m > 0`. A floor follows only
   if `C_psi S^(-1/2) < u_0`, i.e. if the pendulum amplitude is dominated by the launch margin. That
   comparison is not made here.
2. **The compactness route.** By `b4-m1-margin-local-05` (J-SAND) and `c2-m1-a1`, a margin floor at
   every turn is equivalent to bounded diameter `sup_n R_n < infinity`. Theorem 7 gives bounded
   *variation* of the spin, which is not bounded diameter. The two are bridged by `c2-m1-a1`'s
   equivalent form (`u_n R_n/B` pinned), and that bridge is where M1's open core sits.

So the lemma is **not** closed in either direction: it neither confines (no floor) nor refutes (no
orbit with `liminf u_n = 0`). The wall branch is eliminated (Theorem 3), the residual is reduced to
the order-2 dressing (Theorem 2 + `S1`), and the compact-phase question is reduced to `S2`.

## 7. The wall alternative: routing to the counterexample strategy

The lemma asks: if wall-like behaviour occurs, exhibit the drift and route it to the counterexample
strategy. Theorem 3 shows the *literal* wall is not the true flow. The **wall-like** behaviour that
can occur is the encounter scrambling `h` (source section 10). Because the flow keeps `J` (Theorem 4),
a scrambling encounter redistributes between `s` and `h`: `Delta s = -(mu_o/mu_in) Delta h`, so a
scrambled `h` in `[-h_MAX, h_MAX]` gives a spin in `[(J - mu_o h_MAX)/mu_in, (J + mu_o h_MAX)/mu_in]`.
A one-signed drift to `e = 1` (the wall's signature, Prop 9) therefore requires `Delta J != 0` and is
**not** available; a drifting orbit, if it exists, must be the `J`-conserving `OS+` route. This is the
routing: any counterexample to M1 from the compact phase must be a `J`-conserving fixed-pair
oscillatory orbit (node O/P), i.e. `c2-m1-a3` / `c1-c1`, not a wall. Prop 9's wall model is retained
only as a check that reversibility alone gives nothing (its `F = e^2(1 + 5 cos 2 psi)` is constant and
it has no equilibrium with `0 < e < 1`; checked exactly, T9).

## 8. Sorries and joins, collected

Named `sorry` (3): `S1_order_two_dressing_exists`, `S2_compact_phase_is_a_radial_mirror_up_to_small_errors`,
`S3_reduced_pendulum_lifts_to_the_true_return_map`.

Joins by reading, no program checks them: J-eq, J-AV, J-OC, J-LEG, J-RED, J-SAND (section header).
Theorem 1 is the source's, with its own two joins (J-AV, J-LEG); Theorem 2, Theorem 3, Theorem 4,
Prop 5, Prop 6 and Corollary 7 are proved here (Prop 6's exponents and the pendulum integral are
checked exactly; the flow statements are J-eq).

## 9. Program results

```
uv run chemlean three_bodies/leaves/b4-m1-margin-positive-05-mirror-defect.chem.py
  coboundary, telescoping equivalence, J conservation and pendulum arithmetic checked
  not finished (14 theorems; resting 3 on sorry, 1 on assumptions)
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-05-mirror-defect.chem.py
  S1_order_two_dressing_exists
  S2_compact_phase_is_a_radial_mirror_up_to_small_errors
  S3_reduced_pendulum_lifts_to_the_true_return_map
```

The one assumption is T3's `given` (the threshold `N >= m S^(9/2)/C`). Every numeric fact checked
exactly: `-3 + -3/2 = -9/2 = -6 + 3/2`; `eps T = delta` (`-3 + 3/2 = -3/2`); the dressed telescoping
bound `2G`; the finite boundary-difference chain; `J_wall - J = -2 mu_o h`; the split
`Delta s = -(mu_o/mu_in) Delta h`; the pendulum integral `dE/dn = 0`; the exponents `-1`, `-1/2`,
`-2`; the wall's `1 + 5 cos 2 psi in {6, -4}`; `-1/2 > -3 > -9/2`. No float is used.

## 10. Verdict

- **Theorem 2 (new):** the leg residual telescopes over all trips **iff** it is the boundary
  difference of a bounded order-2 dressing. This turns "bound the non-telescoping sum" into "exhibit
  the order-2 dressing", the clean form of the open `S1`.
- **Theorem 3-4 (new):** total angular momentum is exactly conserved, so the wall compact-phase
  model (one-signed drift to `e = 1`) is **not realizable**; the true compact phase is `J`-conserving,
  and any counterexample must be the `OS+` route. This is the routing the lemma asked for.
- **Prop 5-6 (re-derived):** the reduced pendulum has the exact first integral and confines the spin
  to `O(S^-1/2)` for all trips, conditional on `S2`.
- **Corollary 7 (conditional):** bounded variation `O(S^-1/2)` of the margin and spin, given `S1`,
  `S2`, `S3`. **No floor**: M1 is neither confined nor refuted. The parent claim stays open; the
  remaining inputs `S1` (order-2 averaging on the true arc) and `S2` (the radial mirror, node S2) are
  the two hard pieces, and the amplitude-versus-margin comparison of section 6 is the third.
