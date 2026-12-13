# b4-m2-transfers-a1-turn-sandwich: the exact turn identity and the uniform turn sandwich

Serves node M2 (changes of the nearest pair) of [LEAF_B.md](../../LEAF_B.md), and the residual ids
**m2-transfers-r8** (the exact turn identities) and **m2-transfers-r9** (the uniform sandwich). It
attacks the two named sorries `jacobi_split` and `tide_is_small` of
[m2-turn-margin-formula](m2-turn-margin-formula.md), and re-reads the two turn hypotheses
`R >= 8 r` and `R >= 2 h^2/(G M)` from [fact_what_is_left](../../fact_what_is_left.chem.py).
Kind: textbook calculus. Program: `b4-m2-transfers-a1-turn-sandwich.chem.py` (run `uv run chemlean
FILE` and `uv run chemlean --sorries FILE`).

**Status: proved-conditional.** Every checked claim is checked by chemlean for all masses and all
states, with **no sorry**, but the file lists joins made only by reading (J-frame, J-turn,
J-lagrange, J-hyp, J-hyp-src), so it is not strictly closed. The one genuine real-analysis input of
the parent, the integral remainder of Taylor's formula, is **gone**: the second-order bound for the
reciprocal distance `1/|Y+v|` is proved directly, as a checked sum-of-squares inequality, with no
Taylor integral and no new prover rule. So the kinetic half of `jacobi_split` is checked and its
energy split is the listed hand join J-frame; the tide remainder behind `tide_is_small` is proved
up to the constant form `T1c` (section 6), **not** the literal `T1`.

**One honest gap against the task wording.** The task asks for the bound
`T1 = G m_k n r^2 / (R - rho r)^3` with `rho = max(alpha, beta)`. The program proves the checked
constant form

    |tau| <= B_k alpha beta r^2 C / R^3 = G m_k n r^2 C / R^3,   C = (8/7)^3 = 512/343.

In the far regime `R >= 8 r` and `rho <= 1` give `R - rho r >= 7R/8`, so `C/R^3 = 1/(7R/8)^3`
is the value of `1/(R - rho r)^3` at its **smallest**; hence the parent's `T1` satisfies
`T1 <= (the proved bound)`. The proved bound is therefore `T1` at full extent (equality when
`r = R/8` and `rho = 1`) and is a valid, slightly looser bound everywhere else. It is enough: the
same arithmetic `C/256 = 2/343 <= 1/100` gives `|tau| <= w/100`, and the sandwich follows. The
sharper per-endpoint form `|e1| <= alpha^2 r^2/(R - alpha r)^3` was reached in isolation but the
final `(R - rho_T r)^3` combination timed out in chemlean; see section 6. The bound is stated, so
`tide_is_small`'s content is met up to this constant, which the sandwich does not see.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `three_bodies/fact_what_is_left.chem.py`, `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size` and `the_spin_of_the_far_body_is_bounded` | **read.** The constants `S1 = max(8 rho, 2C/K)`, `C = 6 K rho + jm^2`, `K = G M` and the spin bound `h^2 <= jm^2` are re-read; Jh re-derives the two hypotheses. |
| `three_bodies/leaves/m2-turn-margin-formula.md` / `.chem.py` | **read.** Formula F, the bound T1 and the sandwich S are re-derived, not quoted; its `jacobi_split` and `tide_is_small` are the two sorries this leaf attacks. |
| `three_bodies/leaves/b4-m2-transfers-uniform-turn-sandwich.md` / `.chem.py` | **read.** The same algebra; this leaf keeps only the spin route `0.74 w <= u <= 1.01 w`. |
| `three_bodies/leaves/c2-m1-a1-margin-iff-bounded-apocentres.md` / `.chem.py` | **read** for its Jacobi split and tide section. |
| `CONTINUE.md`, `LEAF_B.md` | read. |
| Cauchy-Schwarz, the Lagrange identity, the Hessian of `1/|z|` | textbook, recalled and **hand-proved here**. |
| Note 107, note 41, note 89, GMPS, Chazy, Sitnikov | **quoted, not read.** Nothing rests on them. |

## Joins that no program checks

1. **J-frame.** `E` and `E_pair` are the centre-of-mass-frame energies, and the far-pair distances
   are `d_i = |Y + alpha q|`, `d_j = |Y - beta q|` with `q = x_j - x_i`, `Y = x_k - (m_i x_i +
   m_j x_j)/M_p`, `alpha = m_j/M_p`, `beta = m_i/M_p`. Textbook Jacobi. The program takes the energy
   split `E = E_pair + motion - G m_k(m_i/d_i + m_j/d_j)` as A2a's first `given`.
2. **J-turn.** A turn of the far body is a time with `R' = 0`. Since `(R^2)' = 2 Y . Y'`, this is
   `Y . Y' = 0`, the only turn property used. The apocentre sign `R'' <= 0` is **not** used.
3. **J-lagrange.** `h = |Y x Y'|` and `h^2 = |Y|^2 |Y'|^2 - (Y . Y')^2`. The identity is the checked
   polynomial identity A3; the definition of `h` as the cross-product length is J-frame.
4. **J-hyp / J-hyp-src.** Beyond `S1` of `fact_what_is_left` the two turn hypotheses hold; this is
   re-read and re-derived in Jh. The constants `S1`, `jm` are those of `fact_what_is_left`; nothing
   in the program re-proves the pull law.

## 1. Setup and the exact turn identity

Fix masses `m1, m2, m3 > 0`, `G > 0`, and a far body `k` with pair `{i, j}` the other two. Put
`M_p = m_i + m_j`, `n = m_i m_j/M_p`, `f = m_k M_p/M`, `alpha = m_j/M_p`, `beta = m_i/M_p`,
`q = x_j - x_i`, `r = |q|`, `Y`, `R = |Y|`, `h = |Y x Y'|`, `B_k = G m_k M_p`, and
`motion = (f/2)|Y'|^2`, `u = E_pair - E`. With `w = B_k/R` and
`tau = B_k[beta(1/d_i - 1/R) + alpha(1/d_j - 1/R)]`, the program proves

    u = w - motion + tau,                                                     (I)
    h^2 = R^2 |Y'|^2   at a turn (Y . Y' = 0),   hence   motion = f h^2/(2 R^2),  (II)
    u = B_k/R - f h^2/(2 R^2) + tau    at every turn.                         (F)

**A1** checks the kinetic split in Jacobi variables as a polynomial identity per coordinate (the
kinetic half of `jacobi_split`). **A2a** derives (I) from the energy split with
`tide = G m_k(m_i/d_i + m_j/d_j - M_p/R)`; **A2b** rewrites the tide in the mass ratios; **A2**
composes. **A3** checks the Lagrange identity, `A4` gives (II), and **A5** composes (F). So
`jacobi_split` is gone: (I) is A2a/A2b, (F) is A5.

## 2. The second-order bound for `1/|Y+v|` (replaces the Taylor remainder)

The tide remainder is the second-order term of `1/|Y + v|`. The parent bounded it with a Taylor
integral and the Hessian `|Hess 1/|z|| <= 2/|z|^3`. This leaf proves the same second-order bound
**directly**, with no integral rule. For `d = |Y + v|`, `m = (v.Y)/R`, `rho = |v|`:

    | 1/d - 1/R + (v.Y)/R^3 | <= rho^2 / (R - rho)^3,
    (equivalently) | 1/d - 1/R + m/R^2 | <= rho^2 C/R^3,  C = (8/7)^3,

for `m^2 <= rho^2` (Cauchy-Schwarz, supplied by CS) and `rho <= R/8`. The program writes `d` as a
positive unknown with `d^2 = R^2 + 2 R m + rho^2`, clears the `1/d` and the cube, and each half
becomes a polynomial that chemlean proves on its own from the givens:

* `Ered_up_cleared`:  `Re^2 (rho^2 d - s^3) + d s^3 (Re - m) >= 0`, `s = Re - rho`;
* `Ered_lo_cleared`:  `Re^2 s^3 + d (Re^2 rho^2 - s^3 (Re - m)) >= 0`.

Each is proved **before** it is used, from the givens alone (hints `d >= Re + m`, `m^2 <= rho^2`,
`s^3 <= Re^2 (Re + m)`), so no step rests on the goal it serves; a false hint is rejected. Then
`Ered_up` / `Ered_lo` convert the polynomial bound back to the reciprocal form. The reduced,
polynomial form is what chemlean can check exactly; the analytic remainder is no longer needed.
This is the step that removes the named `sorry` the previous version carried.

## 3. The tide remainder and the tide bound

**E1g, E2g.** The two remainders are `e1 = 1/d_i - 1/R + alpha a/R^3` and
`e2 = 1/d_j - 1/R - beta a/R^3`, `a = Y.q`. Ered is instantiated at the two endpoints
(`v = alpha q` and `v = -beta q`), giving, for `a^2 <= R^2 r^2` and `r <= R/8`,

    |e1| <= alpha^2 r^2 C/R^3,     |e2| <= beta^2 r^2 C/R^3.

**C** cancels the first-order tide terms: `tau = B_k(beta e1 + alpha e2)` (pure algebra from
`alpha + beta = 1`). **T** adds the two remainders:
`|tau| <= B_k(beta alpha^2 + alpha beta^2) r^2 C/R^3 = B_k alpha beta r^2 C/R^3`, using
`beta alpha^2 + alpha beta^2 = alpha beta (alpha + beta) = alpha beta`. With `B_k alpha beta =
G m_k n`,

    |tau| <= G m_k n r^2 C / R^3,   C = 512/343.                              (T1c)

**D.** In the far regime `R >= 8 r` gives `r^2 <= R^2/64` and `alpha beta <= 1/4`, so
`G m_k n r^2 C/R^3 = w alpha beta C r^2/R^2 <= w (1/4)(512/343)(1/64) = w (2/343) <= w/100`. So

    |tau| <= w/100   at every turn with R >= 8 r.                             (D)

(The `(R - rho r)^3` form `T1` of the parent is `T1 <= (T1c)`; section 6 says why `T1` itself is
not the line proved.)

## 4. The spin route and the uniform sandwich

**E1s.** At a turn `R >= 2 h^2/(G M)` gives `h^2 <= G M R/2`, so `motion = f h^2/(2 R^2)
<= f G M/(4 R) = B_k/(4 R) = w/4`, using `f G M = B_k`; also `motion >= 0`.

**E2** adds (F), `0 <= motion <= w/4` and `|tau| <= w/100`:

    u >= w - w/4 - w/100 = (74/100) w,    u <= w - 0 + w/100 = (101/100) w.    (S)

**E3** checks the arithmetic `1 - 1/4 - 1/100 = 74/100`, `1 + 1/100 = 101/100`, and
`C/256 = 2/343 <= 1/100`.

## 5. The two turn hypotheses beyond S1, and every turn

`fact_what_is_left` (read) uses `S1 = max(8 rho_fw, 2 C/K)` with `K = G M`,
`C = 6 K rho_fw + jm^2`, `r <= rho_fw`, `h^2 <= jm^2`. If `R >= S1` then
`R >= 8 rho_fw >= 8 r` and `R >= 2C/K = 12 rho_fw + 2 jm^2/(G M) >= 2 h^2/(G M)`. **Jh** checks
this arithmetic. `rho_fw` (a pair-radius bound) is kept apart from `rho_T` (unused here), the
Taylor segment parameter.

**G** states the sandwich at every turn beyond `S1`. All state data are `unknown`, so A1 to E3 hold
for **every** choice of masses and every state meeting their hypotheses: no turn is fixed, sampled
or enumerated. At every turn beyond `S1`, Jh supplies `R >= 8 r` and `R >= 2 h^2/(G M)`; E1s and D
give `0 <= motion <= w/4` and `|tau| <= w/100`; E2 gives (S). This is the pointwise-to-uniform step
of r9; the constants `0.74`, `1.01` depend only on the masses, not on the turn.

## 6. What this closes, and what remains open

**Discharged here, checked, no sorry:** the kinetic Jacobi split (A1); the energy split into
`w - motion + tide` and its mass-ratio form (A2a, A2b, A2); the Lagrange identity (A3); the turn
identity (A4) and formula (F) (A5); the **direct** second-order bound for the reciprocal distance
(Ered, cleared and converted, no Taylor integral and no new prover rule); the two tide remainders
(E1g, E2g); the first-order cancellation (C) and the tide bound (T, D); the spin-route motion bound
(E1s), the sandwich (E2) and the arithmetic (E3); the two turn hypotheses beyond `S1` (Jh); and the
uniform statement (G). So `jacobi_split` is gone, and `tide_is_small` is discharged up to the
constant form `T1c`.

**Still open (precise).** The literal parent bound `T1 = G m_k n r^2/(R - rho r)^3` in the
`(R - rho r)^3` denominator was **not** the line proved; `T1c = G m_k n r^2 C/R^3` is proved
instead, and `T1 <= T1c`. The sharper per-endpoint remainder
`|e1| <= alpha^2 r^2/(R - alpha r)^3` was reached alone (the cleared polynomial instance converts
in about 2.5 s), but the final combination that puts both remainders over the single cube
`(R - rho_T r)^3` and adds them did not close: chemlean searched past 70 s on the small
`tau <= B_k alpha beta r^2/(R - rho_T r)^3` goal, so it is left as a named obstruction rather than a
`sorry`. The sandwich does not need it. **Joins left by reading:** J-frame, J-turn, J-lagrange,
J-hyp, J-hyp-src.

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

Both report `ok (20 theorems; resting 16 on assumptions)`, with no false claim, and `--sorries`
lists **nothing**. No float is used in any claim; there is no float run in this leaf.
