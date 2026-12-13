# b4-m2-transfers-b5-spin-floor: the spin floor on the compact tail (state-level equivalence false; orbit-level open), and the sharp re-entry floor

Group `m2-transfers`, residual ids **m2-transfers-r33** (spin floor) and **m2-transfers-r35**
(the re-entry floor and the transfer to the next launch). Serves nodes M2 and S2 of
[LEAF_B.md](../../LEAF_B.md) through the B5 interface. Program:
[b4-m2-transfers-b5-spin-floor.chem.py](b4-m2-transfers-b5-spin-floor.chem.py)
(`uv run chemlean FILE`, then `--sorries`).

**Status: reduced, `strict_closed = false`.** The lemma asks to *prove* the spin floor and to call it
*equivalent to `NB(d, S1)`*, so that a barrier follows. This file shows that the **state predicate**
"the compact-tail data (`gmin >= d`, `R <= S1`, `E < 0`, fixed masses and `L`) forces a nonzero
kept-pair spin" is **false** (W1): an exact rational state on the safe compact set has zero spin on
its **nearest** pair. It also proves the sound direction — spin floor gives the gap floor. The
**orbit-level** equivalence is **not** refuted here: `NB(d, S1)` is a statement about a whole orbit,
and a single state cannot refute "`NB` implies the spin floor", so the word "equivalent" is false
only at the level of states and stays open at the level of orbits (cf. the mirror-orbit-existence
residual of [b4-s2-tail-spin-floor-all-time](b4-s2-tail-spin-floor-all-time.md) §4). Over the reals
the spin floor is false (literature, quoted); for a rational start it is open, and the certificate
half is the open core T of [CORE-c5-s2tail](CORE-c5-s2tail.md). Nothing closes.

This file **replaces the earlier draft of the same name** (superseded in place; no other leaf is
edited). The change from that draft: (i) the state-level equivalence is refuted by a single exact
state that is **parabolic** (`I_P = 0`), **on the nearest pair**, and has `L != 0` — sharper than the
earlier zero-spin witness, which had `I_P < 0` and so is a collision-bound state; (ii) the failure
set is now **characterised** (a zero of the spin forces the osculating eccentricity `e = 1`, and at
`sigma = 0` the identity `e^2 = 1 + 2 eps sigma/M_p^2` reads `1 = 1` for every `I_P`, so the failure
set is `{ell_P = 0, I_P >= 0}`), so the obstruction is named, not merely exhibited; (iii) the
far-regime energy bound is shown to need **no gap floor**, which shows the far regime has no
independent content.

## 1. Setting and the two claims

`G = 1`, planar, exact rational masses `m_1, m_2, m_3 > 0`, exact rational start, total energy
`E = -W < 0`, total angular momentum `L`. For a pair `P = {i, j}` with third body `k`:
`q = x_i - x_j`, `v = q'`, `r = |q|`, `M_p = m_i + m_j` (the pair's gravitational parameter),
`mu = m_i m_j/M_p` (reduced mass), `kappa = mu M_p = m_i m_j` (the product the energy cap of §2
uses), pair spin `ell_P = mu (q x v)`, pair Kepler energy `I_P = (1/2) mu |v|^2 - kappa/r`,
specific pair energy `eps = I_P/mu = |v|^2/2 - M_p/r`. Osculating quantities: `s = q x v`,
`sigma = |s|^2 = ell_P^2/mu^2`, Laplace vector `A = v x s/M_p - q/r` (**the sum `M_p`, not the
product `kappa`**, as in `m1o` §1, whose `kappa` is also `m_i + m_j`), and `e = |A|` the
eccentricity. Exact identities `e^2 = 1 + 2 eps sigma/M_p^2` and `sigma = M_p (r + A.q)`, hence
`M_p r (1 - e) <= sigma <= M_p r (1 + e)`.
Hysteresis keeps a pair while `g_P <= h gmin`; `gmin` is the least gap. `NB(d, S1)` is the `Pi_1`
statement `gmin(t) >= d` and `R(t) <= S1` for all `t >= 0`.

The lemma asks for (r33) the all-time spin floor `|ell_P(t)| >= sigma_0 > 0` on the compact tail,
"equivalent to `NB(d, S1)`, so a barrier follows", and (r35) the sharp same-pair re-entry floor
`d - C S^{-3/2}` (not `S^{-2}`) with the transfer to the next launch as an S2 obligation (ID).

## 2. The sound direction: the spin floor gives the gap floor (proved, exact)

**Lemma 2.** Let `P = {i, j}` be the kept pair with `g_P <= h gmin`, and put
`K = kappa + m_k (m_i + m_j) h`. Then `g_P(t) >= ell_P(t)^2 / (2 mu K)`.

*Proof.* The other gaps satisfy `r_ik, r_jk >= gmin >= g_P/h`, so with the Jacobi split (J1)
`E = (1/2) mu |v|^2 - kappa/g_P + K_out + U_int`, `K_out >= 0`,
`U_int = -m_k(m_i/r_ik + m_j/r_jk)`, we get `|U_int| <= m_k(m_i + m_j) h / g_P`. Hence
`(1/2) mu |v|^2 <= (kappa + m_k(m_i+m_j)h)/g_P = K/g_P` using `E < 0`. Lagrange
`ell_P^2 <= mu^2 g_P^2 |v|^2 <= 2 mu K g_P` finishes. Program `R1` (Lagrange, grid), `R2` (cap +
Lagrange), `R3` (the floor formula). `[]`

**Corollary 2.1.** A spin floor `ell_P^2 >= sigma_0^2` on the compact tail gives
`gmin >= sigma_0^2/(2 mu K h) > 0`, and with `R <= S1` this is `NB(d, S1)`. So the spin floor is a
**sufficient** certificate. This is the whole sound part of the lemma. Program `R3`. `[]`

## 3. The state-level equivalence is false, and the witness is parabolic (refutation)

The lemma's word "equivalent" and the whole route rest on the reverse implication
`NB(d, S1) =>` spin floor. As an **orbit-level** implication this is **not refuted here**: `NB(d, S1)`
is a statement about a whole orbit, so no single state can refute it, and this leaf supplies no
orbit. What the leaf does refute is the **state predicate** that the compact-tail data forces a
nonzero spin. The earlier draft exhibited `(1,1,1)` with a zero-spin pair, but that pair had
`I_P < 0`, so by §4 it is a **collision-bound** state and cannot be an orbit-closure point. The
witness here is strictly sharper: it is exactly on the parabolic boundary `I_P = 0`, it is the
**nearest** pair, and `L != 0`.

**Proposition W1 (exact, rational).** Masses `(1, 1, 2)`. Positions
`x_1 = (1/2, -15/32)`, `x_2 = (-1/2, -15/32)`, `x_3 = (0, 15/32)`; velocities
`v_1 = (3/2, -1/2)`, `v_2 = (-1/2, -1/2)`, `v_3 = (-1/2, 1/2)`. Then, checked exactly in the
program (`W1`):

* centre of mass and total momentum are `0`;
* `r_12^2 = 1`, `r_13^2 = r_23^2 = 289/256`, so the gaps are `1, 17/16, 17/16`, all `>= 1 = d`;
  the nearest pair is `{1, 2}`;
* `q_12 = (1, 0)`, `v_12 = (2, 0)`, so `q_12 x v_12 = 0` and `ell_12 = 0` exactly;
* `I_12 = (1/2)(1/2)(4) - 1 = 0` exactly (**parabolic**);
* the third body is at `R = 15/16 <= 1` from the pair centre;
* `T = 2`, `U = -81/17`, `E = -47/17 < 0`; and `L = 15/16 != 0`.

So `NB`-type data (`gmin >= d`, `R <= S1`, `E < 0`) hold at a state whose **nearest** pair has zero
spin, and the pair is parabolic, not bound. Membership in the safe compact set does not force a
spin: the missing direction is a genuine dynamical statement. This corrects the sentences "the
all-time gap floor is equivalent to a spin floor" in
[r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md) §4 and
[b4-m2-transfers-exact-tail-floor-or-exit](b4-m2-transfers-exact-tail-floor-or-exit.md) §2, and it
sharpens the state witnesses of
[b4-s2-tail-spin-floor-all-time](b4-s2-tail-spin-floor-all-time.md) §3,
[b4-r-return-spin-floor-nb](b4-r-return-spin-floor-nb.md) and
[b4-s2-tail-b4-analytic-spin-omega-and-w](b4-s2-tail-b4-analytic-spin-omega-and-w.md) §4: those
states have `I_P < 0`, whereas here the pair is parabolic. Program `W1`. `[]`

## 4. The precise obstruction: every failure point is zero-spin and unbound

Two exact facts say *why* W1 is the obstruction and not a curiosity. Write the osculating identity
`sigma = M_p (r + A.q)`, with `|A.q| <= e r` (m1o §1, quoted in the sum convention; the two-sided
identity `sigma = M_p(r + x)`, `-e r <= x <= e r`).

**Lemma 4.1 (two-sided osculating bound).** `M_p r (1 - e) <= sigma <= M_p r (1 + e)`.
Program `R12a`, `R12b`. `[]`

**Lemma 4.2 (a zero of the spin is unbound).** At `ell_P = 0` we have `sigma = 0`, and Lemma 4.1
gives `M_p r (1 - e) <= 0`, so with `M_p, r > 0`, **`e >= 1`**. A zero of the spin is never a
bound (`e < 1`) pair state: the osculating pair orbit is the degenerate radial conic `e = 1`.
Program `R16`. `[]`

**Lemma 4.3 (a zero-spin bound pair falls).** `ell_P = 0` kills the transverse share exactly
(`Lam := r^2|u'|^2 = ell_P^2/(mu^2 r^2) = 0`, program `R13`), so `|v|^2 = w^2` with `w = r'`. If
`I_P < 0` then `(1/2) mu w^2 r < kappa`, i.e. the radial speed is below escape and the pair is in
free fall (program `R14`); the free fall reaches collision, because the scalar core
`E_r <= -c`, `4 c r <= M`, `2 C^2 r^6 <= M` gives `w^2 >= M/r` and finite infall time
(program `R11`; the hand step is J3). `[]`

**Consequence (the obstruction, exact).** On a **no-hit** orbit, the spin floor can fail only at a
point where `ell_P = 0`. By Lemma 4.3 such a point with `I_P < 0` reaches a collision, contradicting
no-hit. By Lemma 4.2 a zero of the spin has `e = 1` (the osculating conic is the degenerate radial
one). But at `sigma = 0` the exact identity `e^2 = 1 + 2 eps sigma/M_p^2`, with the specific pair
energy `eps = I_P/mu`, reads `1 = 1` for **every** `I_P`, so `e = 1` does **not** force `I_P = 0`:
the zero-spin failure points are
`{ell_P = 0, I_P >= 0}` — the parabolic (`I_P = 0`) **and** the hyperbolic-radial (`I_P > 0`)
osculating pair. So:

> the all-time spin floor fails **iff** the orbit closure meets the set
> `{ell_P = 0, I_P >= 0}` — a **zero-spin, unbound** osculating pair.

W1 is the parabolic member (`I_P = 0`) of this set; it shows the set is non-empty on the safe compact
set, so the obstruction is not vacuous. (The earlier witnesses were bound members, `I_P < 0`, which
Lemma 4.3 excludes on a no-hit orbit.) The spin floor is therefore **not** an angular-momentum fact:
it is exactly the statement that the kept pair never passes through a zero-spin (parabolic or
hyperbolic-radial) state, which is the same open core as the floor itself (T / M1 / Statement P). `[]`

**The far regime has no independent content (sharpening of the previous draft).** In the far regime
the pair energy is uniformly negative **without** assuming the gap floor. Each term of the potential
is at most `m_a m_b/gmin`, so `U <= P_m/gmin` and `U >= W` give `gmin <= P_m/W` with no floor
hypothesis (program `R8`); with `R >= R_0` and `r <= R_0/2` the far gaps are `>= R_0/2` (program
`R9`); and then `I_P = E - K_out + m_k m_i/r_ik + m_k m_j/r_jk <= E + 2 m_k(m_i+m_j)/R_0 <= -W/2 < 0`
(program `R10`). So in the far regime the pair is **uniformly bound**, and the spin floor there is
**exactly** the gap floor (Lemma 2 one way, the infall argument the other). The far regime adds no
new obstruction; the failure W1 sits at `R = 15/16`, far below any such `R_0`. `[]`

## 5. The sharp re-entry floor (r35) and why it does not transfer

**Theorem A (imported, read).** From [m1o-reentry-same-pair-gap-floor](m1o-reentry-same-pair-gap-floor.md)
(read in full, join J2): a launch of pair `(i, j)` at `R = S`, `R' > 0`, with data `B` and
`S >= S_0(B)`, keeps, at every time of the trip, `|I - I_0| <= DI`, `|e - e_0| <= De` and pair gap

    r >= d' := kappa (1 - e_0 - De)/(2(|I_0| + DI)),    p_0 - d' <= a_0 De + 2 a_0^2 DI/kappa.

**Convention note (kappa clash, repaired).** `m1o` writes `kappa = m_i + m_j` and its `I` is the
*specific* energy; this leaf (like `b4-m2-transfers-exact-tail-floor-or-exit`) writes
`kappa = mu M_p = m_i m_j` (the product) and `I_P` is the *mass-weighted* energy, `I_P = mu eps`.
The two forms of Theorem A above agree because the display is invariant under
`(kappa, I, DI) -> mu (kappa, I, DI)`: then `a_0 = kappa/(2|I_0|)` and both `d'` and the bound are
unchanged. So the formula is correct in either convention **provided `DI` is the energy bound in the
same one**; reading it with the product `kappa` but the specific `DI` would be a scaling error. No
numeric constant is affected.

The loss identity and the exponent are re-checked exactly here (`R5`, `R6`): with
`|I_0| = kappa/(2 a_0)`, `p_0 = a_0 (1 - e_0)`,

    p_0 - d' = a_0 ((1 - e_0) DI + De |I_0|)/(|I_0| + DI) <= a_0 De + 2 a_0^2 DI/kappa.

Since `De` is order `S^{-3/2}` and `DI` order `S^{-3}`, the re-entry loss is of order `S^{-3/2}`
(`R7`: for every `C, K > 0` there is `S` with `K S^{-3/2} > C S^{-2}`), so no `d - C' S^{-2}` holds
for all large `S`. The old `S^{-2}` form is refuted by Theorem B of the same source. So r35's floor
is correct, sharp, and its algebra is checked here.

**What the floor does not give.** It is a *per-trip* statement about the same pair. Its loss has no
definite sign (`m1o` §6: the sign of `Delta s` is the sign of `(P.N_0)(Q.N_0)`), so an adversary
picks every sign positive and `N` trips lose at least `N` times the per-trip floor, which exceeds any
bound (program `R15`, a finite model). And the inbound crossing is not a launch: between it and the
next outward crossing the third body is inside `S`, the tide is not small, and the pair can change
(`m1o` §8). Hence the floor supplies the incoming state of one trip and does **not** carry a margin,
and the transfer is exactly the obligation:

> **ID (next launch).** The nearest pair at the next outward crossing of `R = S` after the compact
> phase is a definite pair `p*`; the map from the re-entry box of §5 to `p*` is well-defined.

This is `next_launch_pair_is_the_s2_all_time_conclusion` (`r2-g4-ledger-L4`), the same ID that
[b4-m2-transfers-b5-interface-completion](b4-m2-transfers-b5-interface-completion.md) §5 places as
the next-launch lemma (read in full). It is open. Program: sorry `S_ID`. `[]`

## 6. What the two routes can and cannot give (the deliverable)

* **The spin-floor route (r33).** Gives the gap floor (Lemma 2, Corollary 2.1) and nothing more.
  It cannot be closed from the compact-tail data, because the state-level equivalence is false (§3)
  and the only failure points are the zero-spin ones (§4), where the pair is unbound (parabolic or
  hyperbolic-radial). In the far regime the route collapses to the gap floor itself (§4), and the
  interacting regime is exactly Case II / `Q_II`. Over the reals the spin floor is false
  (literature, §7); for a rational start it is open. So r33 is not a separate summability or
  angular-momentum problem: it is the floor statement, Statement P of `CORE-c5-s2tail`.
* **The re-entry route (r35).** Gives the sharp per-trip floor `d - C S^{-3/2}` (Theorem A,
  re-checked), refutes the `S^{-2}` form, and nothing more: the per-trip losses do not telescope and
  the transfer is ID. So it supplies one incoming state and no common margin. This locates c1
  ("drift and one margin for all trips") exactly.

**To M2 and S2.** The margin across changes is the B5 dichotomy `MG <=> BR <=>` bounded diameter
(`b4-m2-transfers-b5-interface-completion` Theorem 4.1, read in full; its gate supplies only Case I
`2 W d > m_i m_j`). W1 is a Case I state (`2 W d = 94/17 > 1 = m_i m_j`), so the gate's bounded
diameter case does **not** remove the parabolic zero-spin failure point. The spin floor is a
different quantity (angular momentum, and by §4 not independent of the floor); the re-entry floor
supplies one incoming state and no margin. Neither route closes M2. **No node closes;
`strict_closed = false`.**

## 7. Sources, and joins made by reading

| Source | Read status |
| --- | --- |
| [r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md) and `.chem.py` | **read in full.** Lemma 2, Corollary 3, N1, the open spin floor; the "equivalently" is corrected in §3. |
| [m1o-reentry-same-pair-gap-floor](m1o-reentry-same-pair-gap-floor.md) | **read in full.** Theorem A, Theorem B, §1 the osculating identity and two-sided bound, §6 the free sign, §8 the transfer. Its `kappa` is the **sum** `m_i+m_j`; §5 records the reconciliation with this leaf's product `kappa`. |
| [CORE-c5-s2tail](CORE-c5-s2tail.md) | **read in full.** The three open pieces (T, `Q_II`, Sw), Statement P, "the core did not move toward a proof". |
| [b4-s2-tail-spin-floor-all-time](b4-s2-tail-spin-floor-all-time.md) | **read in full.** The same floor; its state witness and its Statement P / KAM reduction. |
| [b4-m2-transfers-b5-interface-completion](b4-m2-transfers-b5-interface-completion.md) | **read in full.** Theorem 4.1, the placement of NB and ID. |
| [b4-s2-tail-b4-analytic-spin-omega-and-w](b4-s2-tail-b4-analytic-spin-omega-and-w.md) | **read in full.** The one-directional relation and the safe zero-spin state; sharpened in §3. |
| [b4-m2-transfers-exact-tail-floor-or-exit](b4-m2-transfers-exact-tail-floor-or-exit.md) | **read in full.** Its §2 equivalence is corrected in §3. |
| [b4-r-return-spin-floor-nb](b4-r-return-spin-floor-nb.md) | **read.** The same correction with a different witness. |
| [b4-m2-transfers-b2-frozen-split](b4-m2-transfers-b2-frozen-split.md) (head) | **read at head level.** Case I / Case II and `2 W d <= m_i m_j`. |
| `LEAF_B.md`, `CONTINUE.md`, `README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` | **read.** The tree, the hard-core verdict, residual ids r33, r35. |
| chemlean `docs/specs/language.md`, `every-case.md` | **read.** |
| note 107, GMPS (arXiv:2207.14351), Zhao (CPAM), Fejoz 2002, Herman (ICM 1998) | **quoted only, not read.** Nothing here rests on them. |
| Painleve, Lagrange, Lojasiewicz | textbook, **not read.** Named where used. |

Joins that no program checks (hand proofs in the sections named):

1. **J1. Jacobi split** of `E = I_P + K_out + U_int` and of `L`. Hand; the angular-momentum half was
   re-checked in the earlier draft. Read from `m1o` §1 and `b4-m2-transfers-b5-interface-completion`
   §3. **Reading join.**
2. **J2. Theorem A of `m1o`** (the `S^{-3/2}` floor) and its own hand joins, including the two-sided
   osculating identity used in Lemma 4.1. Read in full; the loss identity, the loss bound, the
   exponent and the two osculating halves are re-checked (`R5`-`R7`, `R12`); the rest is a reading
   join.
3. **J3. The infall lemma** (Lemma 4.3's free fall) and the compactness of the orbit closure. Hand
   calculus; the scalar core is checked (`R11`, `R13`, `R14`).
4. **J4. The hysteresis rule** `g_P <= h gmin` and `r2-g3` Lemma 4 (finitely many switches, fixed
   pair after `T_0`). Read from `r2-g3` and `b4-m2-transfers-b2-frozen-split`.
5. **J5. The ID obligation** read from `r2-g4-ledger-L4` through
   `b4-m2-transfers-b5-interface-completion` §5. **Reading join.**

No float run is used in any claim. Every number the program checks is exact rational.

## 8. Sorries, and the exact checks

**Proved (checked by chemlean, no `sorry`):** `R1` Lagrange identity (grid); `R2` the spin cap gives
the floor formula; `R3` the spin floor gives the gap floor; `R12a`/`R12b` the two-sided osculating
bound; `R16` a zero of the spin forces `e >= 1`; `R13` a zero of the spin kills the transverse
share; `R14` a zero-spin bound pair is in free fall; `W1` the exact parabolic zero-spin nearest
pair; `R5` the loss identity; `R6` the loss bound; `R7` the exponent separation; `R15` the per-trip
losses do not telescope; `R8` `gmin <= P_m/W` without a gap floor; `R9` the far gaps; `R10` the far
pair energy; `R11` the infall speed floor.

**Named `sorry` (each one precise open statement):**

| Name | Statement | Where |
| --- | --- | --- |
| `S_spin_floor_for_all_time` | the all-time spin floor `|ell_P| >= sigma_0 > 0` (= `NB(d, S1)` in the sufficient direction) | §2, §3, §4 |
| `S_N2` | a rational bounded collisionless orbit with `liminf gmin = 0` (claim N2) | §6 |
| `S_ID` | the pair identity at the next launch (node ID) | §5 |
| `S_QII` | kind O empty in Case II (`is_kind_O_empty_in_case_II`) | §4, §6 |

**Hand joins:** J1 to J5 above. **Reading-level joins:** J2 (Theorem A of `m1o`), J1, J5.

**Checks run**, in `/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves`:

```sh
uv run chemlean three_bodies/leaves/b4-m2-transfers-b5-spin-floor.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b5-spin-floor.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-b5-spin-floor.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-b5-spin-floor.chem.py
```

Results, recorded exactly. The first command prints the `@main` line and reports
`not finished (21 theorems; resting 4 on sorry, 11 on assumptions)`; exit status `0`, no error.
`--sorries` lists exactly the four above: `S_spin_floor_for_all_time`,
`S_N2_a_rational_liminf_zero_gap_orbit`, `S_ID_the_pair_identity_at_the_next_launch`,
`S_QII_kind_O_empty_in_case_II`. `ruff check` reports `All checks passed!`; `ruff format --check`
reports `1 file already formatted`. The witness W1's arithmetic was also checked independently with
`python3 -I` on `Fraction`s. The full test suite and `--sorries` on `general_theorem.chem.py` are the
final judge's job and were not run here. No other file was edited. **`status = reduced`,
`strict_closed = false`.**

## 9. Verdict

The lemma is **not** refuted at the level it is stated: "equivalent to `NB(d, S1)`" is false only at
the level of **states** (§3), the spin floor is not implied by the compact-tail **data**, and the
only failure points are the zero-spin unbound pair states (§4), parabolic or hyperbolic-radial, which
are non-vacuous (W1) and which the far regime cannot reach (§4). The orbit-level equivalence stays
open. The sound direction (Lemma 2) is kept. On r35 the sharp `S^{-3/2}` re-entry floor is confirmed
and its algebra re-checked, the old `S^{-2}` form is refuted, and the transfer is exactly the open ID
obligation (§5). No node closes and no rational start is decided. The remaining open pieces are the
spin floor itself (`S_spin_floor_for_all_time`), `Q_II`, the next-launch pair identity (ID) and N2.
