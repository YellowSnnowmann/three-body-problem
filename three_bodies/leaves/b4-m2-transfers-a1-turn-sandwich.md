# b4-m2-transfers-a1-turn-sandwich: the exact turn identity and the uniform turn sandwich

Serves node M2 (changes of the nearest pair) of [LEAF_B.md](../../LEAF_B.md), and the residual ids
**m2-transfers-r8** (the exact turn identities) and **m2-transfers-r9** (the uniform sandwich). It
attacks the two named sorries `jacobi_split` and `tide_is_small` of
[m2-turn-margin-formula](m2-turn-margin-formula.md), and re-reads the two turn hypotheses
`R >= 8 r` and `R >= 2 h^2/(G M)` from [fact_what_is_left](../../fact_what_is_left.chem.py).
Kind: textbook calculus. Program: `b4-m2-transfers-a1-turn-sandwich.chem.py` (run `uv run chemlean
FILE` and `uv run chemlean --sorries FILE`).

**Status: proved-conditional.** Every checked claim is checked by chemlean for all masses and all
states, with **no sorry**, and the literal parent bound `T1` is now proved (it was not in the
previous round; see section 6). It is not strictly closed: the file lists joins made only by
reading (`J-frame`, `J-turn`, `J-lagrange`, `J-hyp`, `J-hyp-src`, `J-max`, `J-compose`). The one
genuine real-analysis input of the parent, the integral remainder of Taylor's formula, is **gone**:
the second-order bound for `1/|Y+v|` is proved directly as a checked sum-of-squares inequality,
with no Taylor integral and no new prover rule.

## The exact claim, and what the leaf proves

The parent's `tide_is_small` is

    |tau| <= T1 = G m_k n r^2 / (R - rho r)^3,    n = m_i m_j / (m_i + m_j),  rho = max(alpha, beta).

This leaf proves that bound (theorems `T1_the_literal_tide_bound`, `T1_mass_ratio...`,
`T1_literal_in_G_m_k_n`): from the two sharp per-endpoint remainders over the single cube
`(R - rho r)^3`, with `B_k alpha beta = G m_k n`. The coarser constant form
`T1c = B_k alpha beta r^2 C/R^3`, `C = (8/7)^3`, is a consequence (`T_c`), and `D` gives
`|tau| <= w/100`. So the parent sorry is discharged as stated, not widened.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `three_bodies/fact_what_is_left.chem.py`, `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size` and `the_spin_of_the_far_body_is_bounded` | **read.** The constants `S1 = max(8 rho_fw, 2C/K)`, `C = 6 K rho_fw + jm^2`, `K = G M` and the spin bound `h^2 <= jm^2` are re-read; Jh re-derives the two hypotheses. |
| `three_bodies/leaves/m2-turn-margin-formula.md` / `.chem.py` | **read.** Formula F, the bound T1 and the sandwich S are re-derived, not quoted; its `jacobi_split` and `tide_is_small` are the two sorries this leaf attacks. |
| `three_bodies/leaves/b4-m2-transfers-uniform-turn-sandwich.md` / `.chem.py` | **read.** The same algebra; this leaf keeps the spin route `0.74 w <= u <= 1.01 w`. |
| `three_bodies/leaves/c2-m1-a1-margin-iff-bounded-apocentres.md` / `.chem.py` | **read** for its Jacobi split and tide section. |
| `CONTINUE.md`, `LEAF_B.md` | read. |
| Cauchy-Schwarz, the Lagrange identity, cube monotonicity | textbook, recalled, and **hand-checked here** as exact algebra. |
| Note 107, note 41, note 89, GMPS, Chazy, Sitnikov | **quoted, not read.** Nothing rests on them. |

## Joins that no program checks

1. **J-frame.** `E, E_pair, T, V` are the centre-of-mass-frame energies and potentials, and the
   far-pair distances are `d_i = |Y + alpha q|`, `d_j = |Y - beta q|` with `q = x_j - x_i`,
   `Y = x_k - (m_i x_i + m_j x_j)/M_p`, `alpha = m_j/M_p`, `beta = m_i/M_p`. **A2a now assembles
   the energy split `E = E_pair + motion - G m_k(m_i/d_i + m_j/d_j)` from the definitions of
   `E = T + V`, `T = T_pair + motion`, `V = V_pair - G m_k(m_i/d_i + m_j/d_j)`,
   `E_pair = T_pair + V_pair`, `V_pair = -G m_i m_j/r`.** The kinetic identity `T = T_pair + motion`
   is the Jacobi split whose polynomial identity is **A1**. The one remaining step is naming the
   physical quantities; the algebra is checked.
2. **J-turn.** A turn of the far body is a time with `R' = 0`. Since `(R^2)' = 2 Y . Y'`, this is
   `Y . Y' = 0`, the only turn property used. The apocentre sign `R'' <= 0` is **not** used.
3. **J-lagrange.** `h = |Y x Y'|` and `h^2 = |Y|^2 |Y'|^2 - (Y . Y')^2`. The identity is the checked
   polynomial identity A3; the definition of `h` as the cross-product length is read.
4. **J-hyp / J-hyp-src.** Beyond `S1` of `fact_what_is_left` the two turn hypotheses hold; this is
   re-read and re-derived in Jh. Nothing in the program re-proves the pull law.
5. **J-max.** `rho = max(alpha, beta)` satisfies `alpha <= rho`, `beta <= rho`, `rho <= 1`. T1 is
   proved for any `rho` with those properties (the cube denominators only decrease as `rho` grows),
   and the two inequalities are the definition of the max.
6. **J-compose.** Theorem G takes the pointwise bounds `motion <= w/4` and `|tau| <= w/100` as its
   last step. They are the conclusions of E1s and D (D standing on the literal T1); the link from
   "every turn beyond S1" to them through Jh, E1s, D is a read-only composition. A fully machine-
   chained version that passed `where` through the whole tide chain was checked during this round
   (it proves, with no sorry), but it re-solves the chain in each final goal and runs about four
   times slower; the tractable form kept here makes the composition explicit rather than hidden.

## 1. Setup and the exact turn identity

Fix masses `m1, m2, m3 > 0`, `G > 0`, and a far body `k` with pair `{i, j}` the other two. Put
`M_p = m_i + m_j`, `n = m_i m_j/M_p`, `f = m_k M_p/M`, `alpha = m_j/M_p`, `beta = m_i/M_p`,
`q = x_j - x_i`, `r = |q|`, `Y`, `R = |Y|`, `h = |Y x Y'|`, `B_k = G m_k M_p`, and
`motion = (f/2)|Y'|^2`, `u = E_pair - E`. With `w = B_k/R` and
`tau = B_k[beta(1/d_i - 1/R) + alpha(1/d_j - 1/R)]`, the program proves

    u = w - motion + tau,                                                     (I)
    h^2 = R^2 |Y'|^2   at a turn (Y . Y' = 0),   hence   motion = f h^2/(2 R^2),  (II)
    u = B_k/R - f h^2/(2 R^2) + tau    at every turn.                         (F)

**A1** checks the kinetic Jacobi split as a polynomial identity. **A2a** assembles (I) from the
definitions of the energy and potential pieces (checked algebra); **A2b** rewrites the tide in the
mass ratios; **A2** composes. **A3** checks the Lagrange identity, **A4** gives (II), and **A5**
composes (F). So `jacobi_split` is gone: its energy half is A2a, its kinetic identity A1, and
(F) is A5.

## 2. The sharp second-order bound for `1/|Y+v|` (replaces the Taylor remainder)

For `d = |Y + v|`, `m = (v.Y)/R`, `rho_v = |v|`, the parent used a Taylor integral and
`|Hess 1/|z|| <= 2/|z|^3`. This leaf proves the **sharp** second-order bound directly:

    | 1/d - 1/R + (v.Y)/R^3 | <= rho_v^2 / (R - rho_v)^3,   for rho_v <= R/8 and m^2 <= rho_v^2.

Cleared of the `1/d`, with `s = R - rho_v`, the two halves become polynomials that chemlean proves
on its own from the givens (hints `d >= R + m`, `d <= R + rho_v`):

* `Ered_up`:  `R^3 s^3 <= d ( s^3 (R^2 - m R) + rho_v^2 R^3 )`;
* `Ered_lo`:  `R^2 s^3 + d ( rho_v^2 R^2 - s^3 (R - m) ) >= 0`.

Each is proved **before** it is used, from the givens alone, so no step rests on the goal it serves.
The reduced polynomial forms are what chemlean checks exactly; the analytic remainder is gone.

## 3. The two remainders and the literal tide bound T1

**E1g, E2g.** The remainders are `e1 = 1/d_i - 1/R + alpha a/R^3` and
`e2 = 1/d_j - 1/R - beta a/R^3`, `a = Y.q`. Ered is instantiated at `v = alpha q` and `v = -beta q`,
giving the **sharp** per-endpoint bounds

    |e1| <= alpha^2 r^2/(R - alpha r)^3,     |e2| <= beta^2 r^2/(R - beta r)^3.

The overlap hypothesis `a^2 <= R^2 r^2` is **not assumed**: `CS` checks the Lagrange identity and
`CS_supplies_the_squared_overlap_bound` turns it into `(Y.q)^2 <= |Y|^2 |q|^2`; E1far and E2far
discharge E1g/E2g's overlap hypothesis with that checked bound before applying them.

**Monotonic substitution.** For `0 <= alpha, beta <= rho`, the cube `1/(R - x r)^3` is at most
`1/(R - rho r)^3`. It is written with the shift `delta = (rho - x) r >= 0`, so `R - x r = u + delta`
and `u = R - rho r`; `shift_cube` gives `u^3 <= (u+delta)^3`, `shift_recip` turns it into the
reciprocal inequality, and `mono_alpha_*`, `mono_beta_*` scale by `x^2 r^2`. Then E1far, E2far put
the two remainders over the single cube.

**T1.** Adding the two remainders, `tau = B_k(beta e1 + alpha e2)` and
`beta alpha^2 + alpha beta^2 = alpha beta (alpha + beta) = alpha beta` give

    |tau| <= B_k alpha beta r^2 / (R - rho r)^3.

With `B_k alpha beta = G m_k M_p (m_j/M_p)(m_i/M_p) = G m_k m_i m_j/M_p = G m_k n`
(`T1_mass_ratio...`), this is exactly the parent bound

    |tau| <= G m_k n r^2 / (R - rho r)^3.                                    (T1)

**T_c, D.** Since `R - rho r >= 7R/8` (for `rho <= 1`, `r <= R/8`), `T1 <= T1c` with
`T1c = B_k alpha beta r^2 C/R^3`, `C = (8/7)^3`; `T_c` derives it from T1. Then `D` uses
`alpha beta <= 1/4`, `r^2/R^2 <= 1/64`, `C/256 = 2/343 <= 1/100`:

    |tau| <= w/100   at every turn with R >= 8 r.                             (D)

## 4. The spin route and the uniform sandwich

**E1s.** At a turn `R >= 2 h^2/(G M)` gives `h^2 <= G M R/2`, so `motion = f h^2/(2 R^2)
<= f G M/(4 R) = B_k/(4 R) = w/4` (using `f G M = B_k`), and `motion >= 0`.

**E2** adds (F), `0 <= motion <= w/4` and `|tau| <= w/100`:

    u >= w - w/4 - w/100 = (74/100) w,    u <= w - 0 + w/100 = (101/100) w.    (S)

**E3** checks the arithmetic `1 - 1/4 - 1/100 = 74/100`, `1 + 1/100 = 101/100`, and
`C/256 = 2/343 <= 1/100`.

## 5. The two turn hypotheses beyond S1, and every turn

`fact_what_is_left` (read) uses `S1 = max(8 rho_fw, 2 C/K)` with `K = G M`,
`C = 6 K rho_fw + jm^2`, `r <= rho_fw`, `h^2 <= jm^2`. If `R >= S1` then
`R >= 8 rho_fw >= 8 r` and `R >= 2C/K >= 2 h^2/(G M)`. **Jh** checks this arithmetic. `rho_fw` (a
pair-radius bound) is kept apart from `rho_T = max(alpha, beta)`.

**G** states the sandwich at every turn beyond `S1`. All state data are `unknown`, so A1 to E3 hold
for **every** choice of masses and every state meeting their hypotheses: no turn is fixed, sampled
or enumerated. Jh supplies the two turn hypotheses; E1s and D (hence the literal T1 and the whole
tide chain) supply the pointwise bounds; E2 gives (S). This is the pointwise-to-uniform step of
r9; the constants `0.74`, `1.01` depend only on the masses, not on the turn. As noted in J-compose,
that last composition is made by reading (a fully chained form also proves but is about four times
slower).

## 6. What this closes, and what remains open

**Discharged here, checked, no sorry:** the kinetic Jacobi split (A1); the energy split assembled
from the definitions (A2a), its mass-ratio form (A2b) and the margin identity (A2); the Lagrange
identity (A3); the turn identity (A4) and formula F (A5); the **direct sharp** second-order bound
for the reciprocal distance (Ered, cleared and converted, no Taylor integral, no new prover rule);
CS and the checked squared-overlap bound; the two sharp tide remainders (E1g, E2g) and their
transfer to the single cube by cube monotonicity (shift, mono, E1far, E2far); **the literal parent
tide bound T1** and its `G m_k n` form; the coarse form T1c (T_c) and the far value D; the
spin-route motion bound (E1s), the sandwich (E2) and the arithmetic (E3); the two turn hypotheses
beyond `S1` (Jh); and the uniform statement (G). So `jacobi_split` is gone, and `tide_is_small` is
discharged as stated.

**The previous round's gap, now closed.** The earlier version proved only the coarser
`T1c = B_k alpha beta r^2 C/R^3` and could say only `T1 <= T1c`, so it did not discharge `T1` as
stated. The sharp per-endpoint remainder and the cube-monotonic transfer above close that gap: the
proved bound is now `T1` itself, with no widening.

**Still open (precise).** The read-only joins J-frame, J-turn, J-lagrange, J-hyp, J-hyp-src,
J-max and J-compose keep `strict_closed` false. J-compose is the pointwise-to-uniform step of G;
J-frame is the naming of the physical energies (its algebra is A2a and its kinetic identity A1);
J-max is the definition of `max`. None of these is a numerical gap; each is a step that no single
chemlean goal checks. A later independent recheck is required before the node can close.

**Not addressed (other leaves):** the apocentre route (`275/686`, `345/343`) of the companion leaf
[b4-m2-transfers-uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.md); the turn
existence (nodes R, M0); the note 107 transfer gate; the carry of the margin across a change of
pair. This leaf is the static turn calculation only; it does not decide whether `sup R_n < infinity`
and does not call M2 or H closed.

## 7. Checks

~~~sh
uv run chemlean three_bodies/leaves/b4-m2-transfers-a1-turn-sandwich.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-a1-turn-sandwich.chem.py
~~~

Both report `ok (33 theorems; resting 29 on assumptions)` in about 45 s, with no false claim, and
`--sorries` lists **nothing** (the file has no `sorry`). Ruff on the file reports `E501` and
`SIM300` only (56 errors, 46 long lines and 10 yoda conditions), the same pre-existing pattern as
the sibling `b4-m2-transfers-a2-pairchange-sandwich.chem.py` (37 errors); `ruff format --check`
would reformat the file, as it also would for that sibling, so the repository's `.chem.py` style is
unchanged here. No float is used in any claim; there is no float run in this leaf.
