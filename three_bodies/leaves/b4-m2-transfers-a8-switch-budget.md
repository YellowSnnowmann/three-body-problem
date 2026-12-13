# b4-m2-transfers-a8-switch-budget

Group m2-transfers. Residual ids **m2-transfers-r17** (the per-switch margin loss on a finite
segment) and **m2-transfers-r16** (the switch count versus turns/density). Serves node M2 of
[LEAF_B.md](../../LEAF_B.md), in the mechanical-sandwich strategy. Program:
`b4-m2-transfers-a8-switch-budget.chem.py` (29 theorems, 2 named `sorry`, 26 resting on `given`
assumptions).

**Status: reduced.** The lemma is a conjunction, and the two halves land differently.

1. **r17, the per-switch loss.** It is constructed explicitly, uniformly and gate-free in two
   forms. The **crude** loss is `c_crude = 2 Sigma/d` (A1–A3), from the state bound
   `|E_pair| <= Sigma/d`. The **sharp** loss is a function of the switch's OWN nearest gap `p`,
   `c(p) = (B_j + B_k + Sigma)/p` with `B_f = m_f (M - m_f)` (A4a–A5), from the exact identity
   `B1`/`X` and the switch energy bound `U <= Sigma/p`, `T_far <= Sigma/p`. No `A(x)` appears in
   either. **New fence.** The switch gap obeys `p <= b0 = Sigma/W` (A6), so the natural uniform
   loss `c_seg` on a segment is at least `(B_j + B_k + Sigma)/b0`; and the far-turn launch margin
   obeys `e <= c_{k_0}/(7 b0)` (the gate-free turn margin of `a6`, J-turn). The polynomial mass
   inequality `7 (B_j + B_k + Sigma) >= c_{k_0}` for **every** choice of the launch far body
   (A7, nonnegative coefficients) then gives
   `c_seg >= (B_j + B_k + Sigma)/b0 >= c_{k_0}/(7 b0) >= e` (A8). So the additive finite-segment
   budget `r2-g3-s2` certifies **no positive time** for the natural loss: it is **vacuous**, and
   the same argument fences the crude loss (C2c). The sharpest statement is: the natural loss is
   at least the margin; whether a *smaller* valid loss exists is the **J-attain** step (a named
   `sorry`), not decided by state bounds. This is sharper than the prior attempt on this file,
   which compared the crude `2 Sigma/d` with itself; here the loss and the margin come from
   **different** sharp bounds and still cross. A9 adds that a switch is a **compact** event
   (diameter `<= (h+1) b0`), which is why the loss lives on the compact scale.
2. **r16, switches versus turns.** The switch count is linear in time, `N c <= T` (D1). The
   proved count hypotheses (dwell gap `>= c`, count `<= T/c`) **do not imply DENS**: the sparse
   itinerary `s_k = (2^k - 1) c` meets them with density `(m+1)/2^m -> 0` (D2, D3). A bounded
   inter-switch gap `M` gives positive density `>= 1/M` (E1), so `R-TIME => DENS`, but `DENS`
   does not imply `R-TIME`. Infinitely many switches give `|B| = infinity` and not density (E2).
   The realisation of the sparse itinerary by a real rational orbit is the second named `sorry`.

Nothing here proves bounded diameter, and it never calls H proved.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [`r2-g3-s2-finite-segment-switch-budget`](r2-g3-s2-finite-segment-switch-budget.md) | read in full. Its `per_switch_loss_c` sorry, its `N <= 1 + 2V tau/((h-1)d)`, and its Theorem 2 are the starting point. |
| [`m2-infinite-switches-time`](m2-infinite-switches-time.md) | read in full. Transit length `c`, the linear count, DENS, the switches-vs-turns sorry. |
| [`b4-m2-transfers-a6-b2-gatefree-margin`](b4-m2-transfers-a6-b2-gatefree-margin.md) | read in full. **J-turn**: the gate-free turn margin `u <= c_k/(R - b0)` at `R >= 6 b0`, `b0 = Sigma/W`, `c_k = m_k(M-m_k)`. The `a6` program is `ok` with **no** `sorry` (its two earlier calculus `sorry`s were resolved, `a6` section 0); it rests on its hand joins J1-J6. |
| [`b4-m2-transfers-a2-pairchange-sandwich`](b4-m2-transfers-a2-pairchange-sandwich.md) | read in full. **J-sec**: `S1 = 8 b0` and Lemma 5.1 ("no change of the nearest pair above `S1`", the triangle step `D <= 2g <= 2b0 < 8b0 < R <= D`). |
| [`b4-m2-transfers-exact-compact-switch-carry`](b4-m2-transfers-exact-compact-switch-carry.md) | read in full. Its exact jump `(X)`, its signed telescoping `(T)`, its segment floor `(F)`, and its "no data-function c" (corrected reading in section 1.6). |
| [`b4-m2-transfers-switch-density-and-accumulated-exchange`](b4-m2-transfers-switch-density-and-accumulated-exchange.md) | read in full. Its signed-partial-sum criterion and its sparse itinerary agree with D2/E1; its "DENS is exactly R-TIME" is corrected to `R-TIME => DENS` (section 2.3). |
| [`m2-turn-margin-formula`](m2-turn-margin-formula.md) | read in full. The far-body form `u = B_k/R - f h^2/(2R^2) + tau` and the sandwich; there the far-body form rests on the named `sorry` `jacobi_split` and the tide bound on `tide_is_small`, so J-jacobi is not free. |
| [`m2-band-transfer`](m2-band-transfer.md) | read in full. The state example (crossing jump about 1.10), the exact crossing identity, the gate bounds the *other* pair. |
| [`s2-exit-margin-lipschitz`](s2-exit-margin-lipschitz.md) | read in full. Its `A(x)` is undefined; it covers one launch; its loss is `Lip_j · w`, not the state jump used here. |
| [`s2-switch-certificate-carry`](s2-switch-certificate-carry.md) | read in full. Theorem A, faults (i)–(iii), the additive-loss failure, C1–C3. |
| [`s2-hysteresis-dwell-time`](s2-hysteresis-dwell-time.md) | read in full. The exact hysteresis rule (new pair a global minimum), the dwell `tau_h = (h-1)d/(2V)`. |
| [`b4-m2-transfers-b9-switch-carry`](b4-m2-transfers-b9-switch-carry.md) | read in part (headers). Consistent; not used. |
| [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md), section 7 | read. The m2-transfers residual index; "infinite switches alone give unbounded `|B|`". |
| [`LEAF_B.md`](../../LEAF_B.md), [`CONTINUE.md`](../../CONTINUE.md), [`README.md`](README.md), [`ROUND2.md`](ROUND2.md), [`CORE-c5-s2tail`](CORE-c5-s2tail.md) | read. |
| `notes/107-b-handover-gate.md` | **quoted only**, through the leaves above. Not read here. Nothing rests on it except the prose statement of GATE in E2. |
| notes 183, 184 (subtree H) | not read, not touched. |
| Outside papers | none used or quoted. |

No float decides anything; the only finite numerical checks are exact rationals.

## Joins made by reading (no program checks these)

* **J-measure.** `N` disjoint intervals of length `>= c` inside `[0,T]` give `N c <= T`.
  Elementary measure; the prover has no measure, so D1 takes `N c <= T` as the given.
* **J-jacobi.** The far-body form `u_P = U_far - T_far` of the energy split (textbook Jacobi
  variables), used in B1 and A5; from `m2-turn-margin-formula` section 1, where its derivation is
  the named `sorry` `jacobi_split` (so this join is not free).
* **J-turn (from `a6`).** The gate-free turn margin `u <= c_k/(R - b0)` at a far turn
  (`R > 6 b0`); the `a6` program has no `sorry` (its two earlier calculus `sorry`s were
  resolved) and rests on its hand joins J1-J6. The *upper* side of the bound uses no turn
  condition, so it holds at every time with the pair innermost and `R > 3 b0`; at `R = S1 = 8 b0`
  it gives `e <= c_{k_0}/(7 b0)`. Used in A8.
* **J-launch.** The launch margin `e` is read at the launch, an outward crossing of the section
  `S1 = 8 b0` (`R = S1`) with the current pair innermost. This is the framework's launch
  (`m2-band-transfer`, section 1: "the excursion ... starts later, at an outward crossing of
  `S1`, after a compact stretch"); it is not proved in this leaf, and J-turn's upper side applies
  there.
* **J-sec (from `a2`).** `S1 = 8 b0`, and no change of the nearest pair above `S1`
  (Lemma 5.1 of `a2`, the triangle contradiction). Used in section 2.5, not in any checked step.
* **J-attain.** That a safe segment realises a switch whose ACTUAL loss is close to the state
  bound `c(p)` of A5 — the named `sorry`, the J-orbit step. A8 does not assume it.
* **J-sparse / J-real.** D2 is a pattern of switch times, not an orbit. Whether a safe rational
  orbit realises it is the second named `sorry`.
* **J-dens.** Only `R-TIME => DENS` is shown; `DENS => R-TIME` is false in general and not used.

## 1. Part r17: the per-switch loss on a finite segment

### 1.1 The state bound and the crude loss (A0–A3)

On a safe prefix all three gaps are `>= d > 0` and `E = -W < 0`. For any pair `ab` the
two-body energy is `E_P = T_pair - U_pair`, with `T_pair <= T_total <= U <= Sigma/d` (Jacobi
split, `E < 0`, every gap `>= d`) and `U_pair <= m_a m_b/d <= Sigma/d`. Hence
`|E_P| <= Sigma/d` (A1). At one state two pair energies differ by at most `2 Sigma/d` (A2), so
the exact jump of the margin `u = E_P - E` across a switch is at most `c_crude = 2 Sigma/d` (A3),
uniformly and gate-free. This resolves the *existence* half of the sorry `per_switch_loss_c`.

### 1.2 The sharp loss in the switch's own gap (A4, A5)

At a hysteresis switch the new pair is a global minimum (`s2-hysteresis-dwell-time`): with the
nearest gap `p = r_ik`, `r_ij = h p` and `r_jk >= p`, **every** gap is `>= p`. So the total
potential obeys `U <= Sigma/p` (A4a), the total kinetic `T_total = U - W <= Sigma/p` (A4b), and
each far-body kinetic `T_far <= Sigma/p` (A4c). The exact switch identity (B1, below)

    u_P - u_Q = m_i (m_k - m_j/h)/p + (T_j - T_k)

then gives, since `h > 1` and `T_j, T_k in [0, Sigma/p]`,

    u_P - u_Q <= m_i m_k/p + T_j <= (B_k + Sigma)/p,
    u_Q - u_P <= m_i m_j/(h p) + T_k <= (B_j + Sigma)/p,

with `B_f = m_f (M - m_f)`. So

    |u_P - u_Q| <= (B_j + B_k + Sigma)/p =: c(p).                              (A5)

This is the SHARP uniform loss: it depends on the segment's **own** switch gap, not the global
floor `d` (the prior attempt used `2 Sigma/d`). No `A(x)`, no gate, no enclosure term.

### 1.3 Switches are compact, and the switch gap is at most `b0` (A6, A9)

The nearest gap `p` at a switch is the global minimum, and the energy bound gives it at most
`b0 = Sigma/W`: `U <= Sigma/p` and `U >= W` give `p <= Sigma/W` (A6). Consequently the whole
configuration at a switch is compact: the largest gap obeys `D <= r_ij + r_ik = (h+1) p <=
(h+1) b0` (A9, triangle inequality). With J-sec this also says no switch of the nearest pair
happens above the section `S1 = 8 b0`.

### 1.4 The fence: the natural loss is at least the launch margin (A7, A8)

Two facts, on opposite sides of the transfer, put the loss and the margin on the same scale.

* **Loss side.** Every switch has gap `p <= b0` (A6), so the natural uniform loss on a segment,
  `c_seg = sup_switch c(p_switch)`, obeys `c_seg >= (B_j + B_k + Sigma)/b0`.
* **Margin side.** The launch margin `e` is read at the launch, an outward crossing of
  `S1 = 8 b0` (J-launch); the upper side of J-turn at `R >= S1 = 8 b0` gives
  `e <= c_{k_0}/(7 b0)` with `c_{k_0} = m_{k_0}(M - m_{k_0})`.

**The mass inequality (A7).** `B_j + B_k + Sigma` expands to `2 m_i m_j + 2 m_i m_k + 3 m_j m_k`,
so `7 (B_j + B_k + Sigma) = 14 m_i m_j + 14 m_i m_k + 21 m_j m_k`, and each `c_{k_0}` is
`m_i m_j + m_i m_k` (`k_0 = i`), `m_i m_j + m_j m_k` (`k_0 = j`), or `m_i m_k + m_j m_k`
(`k_0 = k`); the three differences are `13 m_i m_j + 13 m_i m_k + 21 m_j m_k`,
`13 m_i m_j + 14 m_i m_k + 20 m_j m_k`, `14 m_i m_j + 13 m_i m_k + 20 m_j m_k`, all with
nonnegative coefficients. Hence `7 (B_j + B_k + Sigma) >= c_{k_0}` for every `k_0` (A7).

Dividing by `7 b0 > 0` gives `(B_j + B_k + Sigma)/b0 >= c_{k_0}/(7 b0)`, and so

    c_seg >= (B_j + B_k + Sigma)/b0 >= c_{k_0}/(7 b0) >= e.                      (A8)

The additive finite-segment budget of `r2-g3-s2` is `tau* > 0` iff `e > c` (C3, C3b), with
`tau* = ((e/c - 1)(h-1)d)/(2V)`. With `c = c_seg`, `e <= c_seg`, so `tau* <= 0`: the budget
certifies **no positive time**. The crude loss is vacuous too (C2c, `e <= 2 Sigma/d = c_crude`).
This is the honest **obstruction** to the additive per-switch route, and it is robust: the loss
and the margin come from two different sharp bounds and still cross.

### 1.5 The exact criterion, and the one residual step

The additive budget is useful exactly when `e > c_*` where `c_* = sup_switch loss_switch` is the
true (parameter-free) uniform loss. A8 fences the **natural** loss `c_seg`, which is a valid upper
bound on every loss and is `>= e`. A **smaller** c is valid only if the orbit's ACTUAL losses at
every switch are below the state bound `c(p)`. Whether a safe segment realises switches whose
actual losses are close to `c(p)` — so that no `c < e` works — is the **J-attain** step, the named
`sorry` `a_safe_segment_realises_a_switch_loss_near_the_state_bound`. The state example of
`m2-band-transfer` has a crossing jump of about 1.10 (bigger than its margin 1.08), but it is a
state, not shown to lie on a safe orbit with a far-turn launch margin below it. Nothing in this
leaf assumes it. So the honest statement of r17 is: **the natural loss is vacuous (shown); the
additive route is closed for the natural loss and its status for a smaller loss is orbit-level
and open.** The carry that survives in fact is not a sum of absolute losses but the **signed**
telescoping sum `u_N - u_0 = sum (drift_k + jump_k)` of `b4-m2-transfers-exact-compact-switch-carry`
section 2, with the direct segment floor `(F)`; this leaf explains why the additive form is not
the one to use.

### 1.6 Corrections kept from the prior attempt

* The sibling `b4-m2-transfers-exact-compact-switch-carry` says "no function
  `c(masses, E, L, d, gate)` bounds the jump". Read as **no positive lower bound on the new
  margin** (`u_new >= c > 0`) it is correct (its exact gate state has `u_ik < 0 < u_ij`). Read as
  **no upper bound on the loss** (`u_old - u_new <= c`) it is false: A5 gives the upper bound
  `(B_j + B_k + Sigma)/p`. The two statements differ; only the positivity reading is refuted.
* The sibling `b4-m2-transfers-switch-density-and-accumulated-exchange` says "DENS is exactly
  R-TIME". Corrected: only `R-TIME => DENS` holds (E1); the converse fails (section 2.3).

## 2. Part r16: the infinite case, switches versus turns

### 2.1 The exact count bound (D1)

The transit argument of `m2-infinite-switches-time` gives `N` disjoint switch intervals of length
`>= c` in `[0,T]`, so `N c <= T` (J-measure) and `N <= T/c`. The dwell gives the other linear
bound `N <= 1 + 2VT/((h-1)d)`. Both are upper bounds on the count; neither is a lower bound.

### 2.2 DENS is not implied; a zero-density itinerary (D2, D3)

The proved hypotheses are gaps `>= c` and a linear count `<= T/c`. Both are met by the sparse
itinerary `s_k = (2^k - 1) c`: its gaps `2^k c` are `>= c`, and at `T = 2^m c` the count is
`m + 1`, with density `(m + 1)/2^m`. Checked exactly for `m = 21` (`22 · 1000 < 2^21`) and
`m = 100` (`101 · 1000 < 2^100`). The uniform
itinerary `s_k = k c` meets the same hypotheses with density `1/c > 0` (D3). A hypothesis set
satisfied by two itineraries of different densities does not decide the density:

    DENS (liminf N(T)/T > 0)  is NOT a consequence of the dwell and count bounds.

### 2.3 `R-TIME => DENS`, but not conversely (E1)

If the switch times obey `s_{k+1} - s_k <= M < infinity` (**R-TIME**), then `s_k <= s_0 + kM`, so
`N(T) >= (T - s_0)/M - 1` and `N(T)/T >= 1/M - (s_0 + M)/(M T) -> 1/M > 0` (E1). So
`R-TIME => DENS`, with density floor `1/M`. The converse fails in general (dense clusters with
rare huge gaps), so DENS is strictly weaker than R-TIME. R-TIME is an extra return-time
hypothesis, not one of the proved bounds (which are lower bounds on the gaps); it is node B.

### 2.4 What infinitely many switches give (E2)

Under GATE each switch interval `J_k` lies in the band and has length `>= c`; the `J_k` are
disjoint. For every `N` the first `N` have total length `>= N c`, so `|B| = infinity` (E2). No
lower bound on the density follows, and no bound on the gaps `T_{k+1} - T_k`. So the task's
phrasing "infinitely many switches give a bounded `|B|` and not merely `|B| = infinity`" is not
attainable from the proved hypotheses. Read as "positive-density / bounded-gap `|B|`" it is
exactly **R-TIME**, an extra hypothesis. Read literally, `|B|` is a time-measure and cannot be
bounded while the switches are infinitely many; the unconditional statement is `|B| = infinity`.

### 2.5 Switches versus turns past `S1` (A9 + J-sec)

A turn beyond `S1` is an instant `R' = 0`; a switch is a compact event with all gaps `<= (h+1) b0`
(A9). By J-sec (Lemma 5.1 of `a2`) no change of the nearest pair happens above `S1 = 8 b0`, so
switches live in the compact region and far turns live above `S1`. The gate gives neither an upper
nor a lower bound relating them, so the two are incomparable without a diameter bound: the orbit
can dwell arbitrarily long in the compact region between excursions, which is exactly why R-TIME
fails in general and DENS is not implied. The only unconditional relation is temporal:
`N(T) c <= |B(T)| <= T` (2.1, 2.4).

## 3. What this delivers to M2, and what it does not

* **r17.** The per-switch loss is explicit and uniform in two forms: crude `2 Sigma/d` (A3) and
  sharp `c(p) = (B_j + B_k + Sigma)/p` in the switch's own gap (A5), with no `A(x)` and no gate.
  The **fence** (A8) shows the natural loss `>=` the far-turn margin, so the additive budget is
  vacuous. The residual is the orbit-level J-attain step (named `sorry`). The additive per-switch
  route is therefore closed for the natural loss; the honest carry is the signed telescoping sum
  plus the direct segment floor `(F)`, not `N c`.
* **r16.** DENS is decided **against** for the proved hypotheses (D2, D3); `R-TIME => DENS` is
  proved (E1); infinitely many switches give `|B| = infinity`, not density (E2). The remaining
  question is whether a real rational orbit with infinitely many switches has positive switch
  density, reduced to R-TIME / node B, with the realisation `sorry`.
* **Consequence for M2.** M2 does not reduce to the per-switch budget. What M2 needs is bounded
  diameter (`sup_t R < infinity`), equivalently (up to a factor, `m2-turn-margin-formula`) a
  uniform turn-margin floor. This leaf does not prove it.

## 4. Interface to H (left to the H fleet)

This leaf touches no H file and assumes no H result. The exact interface, if the H fleet supplies
one: an all-time diameter bound `sup_t R <= D_H` on its polar-band family gives, through
`m2-turn-margin-formula` section 4, a uniform turn-margin floor `e_H = 0.64 B/D_H > 0` and hence
`R-TIME` with `M = c` along that family, so DENS and the compact-tail pass hold there. That is an
H input; it is not proved, quoted, or used here.

## 5. The named `sorry`s, and the checks

Two named `sorry`s:

* `a_safe_segment_realises_a_switch_loss_near_the_state_bound` (J-attain, r17): a safe segment
  realising a switch whose actual loss is close to the state bound `c(p)` is not exhibited, so
  whether a uniform loss below the margin exists is left open. A8 (the fence) does not assume it.
* `a_real_orbit_realises_the_sparse_itinerary` (J-real, r16): a safe rational orbit at `E < 0`
  whose switches have gaps growing like `2^k c` (zero density) is not exhibited. Nothing assumes
  it.

```sh
uv run chemlean three_bodies/leaves/b4-m2-transfers-a8-switch-budget.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-a8-switch-budget.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-a8-switch-budget.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-a8-switch-budget.chem.py
```

Result. `chemlean`: `not finished (29 theorems; resting 2 on sorry, 26 on assumptions)`. The 26
"on assumptions" are the `given`-based exact-algebra theorems (A0a, A0b, A1–A9, B1–B2, C1–C3b,
D1, D3, E1, E2); their steps are the stated linear or polynomial inequalities. `--sorries` lists
exactly the two above (lines 697 and 709). `ruff check`: all checks passed; `ruff format --check`:
already formatted. No float run is used. Full tests and `general_theorem.chem.py --sorries` were
not run (the final judge's job).

**Strict closure: not reached.** Status **reduced**: r17 resolves the loss explicitly and fences
the natural loss as vacuous, leaving only the orbit-level J-attain step; r16 is decided against
for the proved hypotheses and reduced to R-TIME / node B.
