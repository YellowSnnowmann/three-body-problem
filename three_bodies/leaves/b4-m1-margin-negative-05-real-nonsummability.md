# b4-m1-margin-negative-05: real non-summability of the tidal work

Node M1 outside H, residual `m1-margin-r23` ("divergent class realisability") of
`B-NONH-AUDIT.md` section 6. Serves hard cores c1 (`CORE-c1-drift.md`) and c2
(`CORE-c2-m1.md`).

Program: `b4-m1-margin-negative-05-real-nonsummability.chem.py`.

**Status: proved-conditional.** The main theorem (real orbits have divergent absolute
tidal work, with a quantitative per-excursion lower bound) is proved except for one deep
analytic input, the per-ascent oscillation witness of note 108 section 4, held as the
named `sorry` `per_ascent_oscillation_witness`. Everything else is shown by hand and the
algebra by the program. The consequence for c1 is the exact dichotomy of section 5, which
uses K6 Theorem S (named `sorry` `far_apocentre_sandwich`) and one GMPS statement for the
concrete real orbit (named `sorry` `gmps_large_symbol_orbit_yields_unbounded_returns`).
No step is proved by float; the program uses exact fractions only.

## What was asked, and what is delivered

The task. For actual fixed-pair unbounded-return orbits, prove from the exact
tidal-work identity that `W(S)`, the total absolute work over all excursions, is
infinite with a quantitative lower bound; or exhibit a real orbit for which it is
finite and derive the resulting summable-loss margin. If a real orbit is claimed to
realise the abstract divergent class `A` of `m1o-no-summable-shortcut`, verify both its
upper and lower step bounds rather than using K1's refuted `c R_n^-p` law. Combine with
GMPS LS for a concrete real divergent member, and state the exact consequence for c1.

Delivered.

1. `W(S) = infinity` on every M1 orbit with unbounded returns, with a quantitative
   lower bound `W(S) >= eta(S) * N` (sections 3 and 4). The per-excursion loss is a
   **fixed positive constant** `eta(S)`, not the refuted decaying lower bound.
2. The realisation of the abstract class is stated **only in its absolute form**: the
   sum of absolute per-excursion losses diverges. The class `A`'s *net* divergent member
   (sections 2 and 4 of `m1o-no-summable-shortcut`) is **not** realised; K6 Theorem N
   refutes it. Both K1 upper-bound checks are carried: the true excursion upper bound is
   `C S^-3`, constant in the trip (section 7), and the true per-excursion **absolute**
   lower bound is `eta(S) > 0` (section 4), which replaces the false `c R_n^-p`.
3. Combination with GMPS LS gives a concrete real divergent member (section 6).
4. Exact consequence for c1: the dichotomy of section 5,
   `common margin  <=>  sup_n R_n < infinity  <=>  W(S) < infinity`. On the negative
   side `W(S) = infinity`; on the positive side `W(S) < infinity` and the summable-loss
   margin `u_0 - W(S)` applies. So c1 is **equivalent** to the growth-rate estimate
   `W(S) < infinity`, not reduced by it.

What is *not* claimed: no statement about a **rational** start. The orbit of section 6
is real. No float run.

## Joins by reading, and sources

Read in full for this note: `m1o-no-summable-shortcut.md`,
`r2-g4-ledger-K1-per-trip-margin-loss-true-flow.md`,
`r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.md`,
`notes/108-b-tail-work.md` (the source of the `W(S)` claim, re-derived here),
`CORE-c1-drift.md`, `CORE-c2-m1.md`, `LEAF_B.md`, `CONTINUE.md`,
`leaves/README.md`. The programs of the three cited leaves were read.

| Source | Status |
| --- | --- |
| note 108 sections 1 to 8 | read in full this task. Section 5's `W(S) = infinity` is re-derived in sections 3 and 4. Sections 1 to 3 (no constant pair energy on a departure) are the analytic core of the witness, used as a `sorry`, not re-proved. |
| `m1o-no-summable-shortcut.md` | read in full. Its class `A`, its divergent members (sections 2, 4) and its open gap `a_real_orbit_realises_a_divergent_member` (section 6). |
| `r2-g4-ledger-K1-*.md` | read in full. The true upper bound `C S^-3` (section 3), the reflection/K1-zero (section 5), the identity `I' = d/dt W2 - grad_Y W2 . Y'` (section 2), the compact-phase gap (section 7). |
| `r2-g4-ledger-K6-*.md` | read in full. Theorem S (sandwich), Theorem N, Corollary E. Its three textbook `sorry`s are used as named. |
| GMPS, arXiv:2207.14351 | **quoted, not read.** Statements U and LS are taken from `CORE-c2-m1.md` sections 1 and 5, which reports them from GMPS sections 1 to 4 and Appendix C. Nothing rests on the paper's wording. |
| note 41, note 90, note 92 | not read this task; they are the inputs of note 108 sections 1, 4. |

Joins that no program checks:

* **J-work.** The identity `eps' = u.F` follows from the Jacobi equations at the pair
  (derivation in section 2). The program checks the algebraic cancellation at rational
  points only.
* **J-witness.** Note 108 section 4, held as the named `sorry`
  `per_ascent_oscillation_witness`. This is the only deep analytic input.
* **J-K6.** Theorem S and Corollary E are used as read, conditional on K6's own three
  textbook `sorry`s.
* **J-GMPS.** U and LS are used as read from `CORE-c2-m1.md`.
* Sections 3 to 6 are hand proofs; the program checks their arithmetic.

## 1. Setting

`G = 1`. Fixed nearest pair `{i,j}`, far body `k`. Jacobi coordinates
`q = x_j - x_i`, `u = q'`, `r = |q|`, `Y = x_k - centre`, `R = |Y|`. Pair total mass
`kappa = m_i + m_j`, third mass `mu = m_k`. The pair's specific Kepler energy

    eps = |u|^2 / 2 - kappa / r,

and the margin of `LEAF_B.md`, at a far turn, is `u_n = eps(t_n) - E` with `E < 0` the
total energy (`E` is conserved; see K1 join 2). A **turn** is an apocentre `R' = 0`,
`R'' <= 0`. The orbit is **M1** if the nearest pair is `{i,j}` at every turn, and has
**unbounded returns** if the turn radii `R_n` satisfy `sup_n R_n = infinity`.

For a large `S`, the set `{t : R(t) > S}` is a disjoint union of maximal open intervals
(**visits**). On M1 with unbounded returns there are infinitely many visits, and (for `S`
above the initial diameter and the section size `S_0` of note 41) each visit contains
exactly one turn. Define the **total absolute tidal work**

    W(S) = sum over visits of  integral over the visit of |eps'(t)| dt,

using the nearest pair in each visit (which on M1 outside the section is `{i,j}`).

## 2. J-work: the exact tidal-work identity

Write the pair equation `q'' = -kappa q/r^3 + F`, where `F = grad_q W` is the tidal
acceleration (the part of `q''` beyond the Kepler term; K1 section 2). Then

    eps' = u . u' + kappa (q . u)/r^3 = u . (-kappa q/r^3 + F) + kappa (q . u)/r^3 = u . F.   (2.1)

The two Kepler terms cancel exactly. This is the same identity as K1's
`I' = d/dt W2 - grad_Y W2 . Y'`, written in the pair energy. The program
(`the_pair_energy_rate_is_the_tidal_work`) checks the cancellation on exact rational
data. Both forms are used only through (2.1).

## 3. The per-excursion lower bound

**Lemma 3.1 (FToC).** For any times `t_1 < t_2`,

    |eps(t_2) - eps(t_1)| = | integral of eps' from t_1 to t_2 |  <=  integral of |eps'|.

*Proof.* The fundamental theorem of calculus and the triangle inequality for the integral.
One line. (Checked in the finite form `absolute_work_bounds_the_net_drift`.) []

**Witness W (note 108 section 4).** For every `S >= S_0(B)` there are `B = B(S) > S` and
`eta = eta(S) > 0` such that **every** safe ascent (all gaps `>= d`, the pair `{i,j}`
nearest, `R` nondecreasing from `R = S` to `R = B`) contains two times `t_1 < t_2` in the
first unit of time after the outward crossing with

    |eps(t_2) - eps(t_1)| > eta(S).

Held as the named `sorry` `per_ascent_oscillation_witness`. Its proof is note 108
sections 1 to 4 (re-derived in outline in section 4 below). The constant `eta(S)` does
**not** depend on the excursion (the turn radius `M = R_n`), only on `S`, `d`, the masses
and `E`. This is the point: it is a fixed positive number, not a decaying `c R_n^-p`.

**Proposition 3.2.** Let the orbit be M1 with unbounded returns, and fix `S >= S_0(B)`.
Each visit of `R` to `(S, infinity)` that reaches `B(S)` contributes at least `eta(S)` to
`W(S)`.

*Proof.* Such a visit contains an ascent from `R = S` to `R = B` (the outward part up to
the first crossing of `B`, and `B > S`). On the safe prefix the ascent is safe; the pair
`{i,j}` is nearest (M1 and `R >= S >= S_0`). By W there are `t_1 < t_2` in the ascent
with `|eps(t_2) - eps(t_1)| > eta(S)`; the witness times lie in the first unit of time, so
they lie in `R in [S, S + V_0]` with `V_0` the speed bound of note 41, hence inside the
visit. By Lemma 3.1 the integral of `|eps'|` over the visit (which contains `[t_1,t_2]`)
is `> eta(S)`. [] (Per-excursion arithmetic: `a_uniform_per_excursion_loss_makes_the_work_diverge`.)

## 4. Main theorem: W(S) is infinite, quantitatively

**Theorem 4.1 (real non-summability).** Let the orbit be M1 with unbounded returns. For
every `S >= S_0(B)`,

    W(S)  >=  eta(S) * N  for the first N visits reaching B(S),     hence   W(S) = infinity,

with `eta(S) > 0` independent of the trip index. The divergence is at least linear in the
number of excursions.

*Proof.* `sup_n R_n = infinity` gives infinitely many turns with `R_n >= B(S)`, one per
visit, all distinct visits (disjoint in time). Proposition 3.2 bounds each such visit's
contribution from below by `eta(S)`. The visits are disjoint, so the integrals add, and
`W(S) >= eta(S) * N`. Letting `N -> infinity`, `W(S) = infinity`. [] (The set of
visits reaching `B` is infinite; the sum of `eta(S)` over it diverges.)

**Remark 4.2 (why this is the re-derivation of note 108 section 5).** Note 108 section 5
asserts `W(S) = infinity` for unbounded returns, resting on its section 4. The leaves
read note 108 section 5 only in part and did not recheck it (`m1o-no-summable-shortcut`
section "Joins", first bullet). Sections 3 and 4 above give the re-derivation: W is the
section 4 witness, Lemma 3.1 is FToC, and Theorem 4.1 is the summation. The omitted step
is W itself, note 108 sections 1 to 4, namely: **the pair energy is not constant on a
departure**, and the constancy is excluded uniformly on the compact set of admitted
launches. Note 108 proves this by: (i) section 1, constant `eps` on a final departure
forces a circular limiting limit seen from its pole; (ii) sections 2 and 3, the nonzero
and zero limiting outer spin are both impossible, so `eps` cannot be constant; (iii)
section 4, a finite-mesh compactness argument upgrades "not constant on the first unit of
time" to a uniform `eta = 2^-n` over all ascents from `S` to `B = S + 2^n`, the failure
for all `n` giving (by compactness on finite time intervals) a safe departure on which
`eps` is constant, contradicting (ii). Step (iii) is the only analytic gap here.

## 5. Exact consequence for c1: the dichotomy

**Theorem 5.1 (real dichotomy for a fixed pair).** Let the orbit be M1, `E < 0`,
`NOHIT(d)`, with turn radii `R_n` and margins `u_n`. Then the following are equivalent:

* (i) `sup_n R_n < infinity` (bounded turn radii, equivalently bounded diameter);
* (ii) `W(S) < infinity` for every large `S`;
* (iii) `inf_n u_n > 0` (a common positive turn margin `LEAF_B.md` node M asks for).

*Proof.* (i) `=>` (ii): if `S > sup_n R_n`, no visit lies outside `S`, so `W(S) = 0`.
(ii) `=>` (i): contrapositive is Theorem 4.1. (i) `<=> ` (iii): K6 Corollary E, i.e.
Theorem S (sandwich `(2325/4802) B/R_n <= u_n <= (345/343) B/R_n`) gives a common margin
iff the turn radii are bounded. Only the positivity of the two constants is used
(`the_far_apocentre_sandwich_forces_a_margin_from_a_radius_bound`). [] (Conditional on K6
Theorem S, named `far_apocentre_sandwich`.)

**Consequence 5.2 (what this says about c1).**

1. **Absolute summation is dynamically impossible.** On every M1 orbit with unbounded
   returns, `W(S) = infinity` (Theorem 4.1). The per-excursion *absolute* loss is a fixed
   `eta(S) > 0`, so the sum of absolute per-excursion losses diverges. Any proof of c1
   that bounds the total margin drift by summing absolute per-trip losses produces the
   bound `+ infinity`, which is vacuous. This is the statement `LEAF_B.md` node M makes
   ("A sum of independent absolute error bounds can diverge"), now a theorem about real
   orbits.
2. **The obstruction is real, not abstract.** `m1o-no-summable-shortcut` proved its
   counterexample only relative to an abstract lower bound `c R_n^-p`, which K1-zero
   refutes per trip. Theorem 4.1 replaces it: the divergence is a property of the actual
   work integral, and the lower bound is the true, constant `eta(S)`, not a decaying power.
3. **W(S) decides c1 exactly, and does not reduce it.** By Theorem 5.1, c1 for a fixed
   pair is equivalent to `W(S) < infinity`, which is equivalent to bounded turn radii
   (node R / node O). So "close c1 by showing the losses sum" is the same problem as
   "bound the returns". The work integral is a **criterion**, not a shortcut.
4. **The extra growth-rate estimate closes the positive side.** If one shows `W(S) <
   infinity` (equivalently `sup_n R_n < infinity`), then the total absolute drift is
   `<= W(S) < infinity`, the partial sums form an absolutely convergent series, and a
   common margin holds (the "summable-loss margin": `u_n >= u_0 - W(S)` over the finitely
   many turns beyond `S`, with `u_0 - W(S) > 0` in the bounded case; the arithmetic is
   `a_finite_total_absolute_drift_leaves_the_margin_positive`). That estimate *is* node R
   of `LEAF_B.md`, and no proof of it is supplied here.
5. **W(S) alone cannot tell the two mechanisms apart by size.** The net turn-to-turn
   drift may cancel even when the absolute work diverges (K1-zero; the toy
   `zero_net_drift_with_positive_work_is_possible`). So `W(S) = infinity` alone does not
   by itself give the sign of the net drift; the sign comes from Theorem 5.1's K6 leg,
   which ties the margin to the radius. This is exactly why the honest statement of the
   realisation is the **absolute** one (item 1), and not a realisation of the net
   divergent member of class `A` (which K6 Theorem N refutes).

## 6. A concrete real divergent member (GMPS LS)

GMPS LS (`CORE-c2-m1.md` section 5), quoted, not read: there are increasing
`r_-, r_+ : N -> (0, infinity)` with `r_-(w) -> infinity`, such that the far-body
apocentre on the `k`-th return of an orbit of the GMPS set `X` with symbol sequence
`omega` lies in `[r_-(omega_k), r_+(omega_k)]`.

**Corollary 6.1.** Take `omega_k -> infinity` (GMPS Theorem 1.3/1.4,
`CORE-c2-m1.md` section 2 strategy A, leaf `c2-m1-a3`). This is a real planar orbit with
`E < 0`, `NOHIT(d)`, the same nearest pair at every turn (M1), and apocentres
`R_k >= r_-(omega_k) -> infinity`. On it, by Theorem 4.1, `W(S) = infinity` for every
large `S`; by Theorem 5.1 (iii), `inf_n u_n = 0`. So this is a **concrete real orbit
realising the negative branch of c1**: a fixed-pair M1 orbit with no uniform margin, on
which the absolute tidal work diverges.

Conditional on GMPS statements U and LS (`gmps_large_symbol_orbit_yields_unbounded_returns`)
and on `c2-m1-a3`. The masses are unequal; the equal-mass case is `CORE-c2-m1.md`
section 2 strategy B, still open.

## 7. Verification of both step bounds of the realisation

To realise the abstract class `A` of `m1o-no-summable-shortcut` one must supply both step
bounds at a real orbit, and K1's `c R_n^-p` lower law is refuted (K1-zero). What the real
orbit gives, on the excursions and uniformly in `n`:

* **Upper bound.** K1-up: on `J_rho = {R >= rho}`, `|eps(t) - eps(t')| <= 2 DI(rho) =
  O(rho^-3)`; at `rho = S` this is `C S^-3`, **constant in the turn radius `R_n`** (K1
  section 3). Summed over `N` excursions the bound is `N C S^-3 -> infinity`
  (`the_excursion_upper_bound_is_constant_in_the_trip`; also `m1o-no-summable-shortcut`
  section 6). So there is no decay to sum.
* **Lower bound.** The true per-excursion **absolute** lower bound is `eta(S) > 0`, a
  constant (Witness W / Proposition 3.2), **not** `c R_n^-p`. The refuted law is not used.

So the realisation is: `m1o-no-summable-shortcut`'s conclusion ("error control cannot
close M1") holds for real orbits, with the absolute per-trip loss bounded below by a
constant `eta(S)` and above by the constant-in-`n` bound `C S^-3`, and the divergence of
the summed loss in both cases is arithmetic (the program). What is not realised is the
*net* divergent member (K6 Theorem N): its steps reach `u_n <= 0`, excluded on every true
far sequence.

## 8. What is shown, and what is not

**Shown by hand, arithmetic in the program:** the identity J-work (2.1); FToC (Lemma
3.1); Proposition 3.2 and Theorem 4.1 conditional on Witness W; the dichotomy Theorem
5.1 conditional on K6 Theorem S; the consequence 5.2; Corollary 6.1 conditional on GMPS
U, LS.

**Named sorries (from the program):**

1. `per_ascent_oscillation_witness` (Witness W, note 108 section 4; its proof note 108
   sections 1 to 4, section 4 above). The single deep analytic input.
2. `far_apocentre_sandwich` (K6 Theorem S; the three textbook sorries of K6 section 2).
3. `gmps_large_symbol_orbit_yields_unbounded_returns` (GMPS U, LS; quoted, unread).

**Not shown, open elsewhere:**

* Any statement about a **rational** start. `CORE-c1-drift.md` section 4.2: no asymmetric
  rational start is decided either way. This lemma does not change that.
* A proof of `W(S) < infinity` (equivalently `sup_n R_n < infinity`) for any start: node R
  of `LEAF_B.md`, open.
* The compact phase of the full trip map (K1 section 7, `S2`): the identification of the
  excursion with the trip beyond `S` is by hand. `W(S)` is defined on the excursions
  outside `S`, which is the form note 108 uses.
* The equal-mass (N) case (GMPS N3 = 0 degeneracy, `CORE-c2-m1.md` section 2 strategy B).

## 9. Checks

```
uv run chemlean three_bodies/leaves/b4-m1-margin-negative-05-real-nonsummability.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-negative-05-real-nonsummability.chem.py
```

Both report: `not finished (10 theorems; resting 3 on sorry)`. `--sorries` lists the three
named sorries of section 8 (`per_ascent_oscillation_witness`, `far_apocentre_sandwich`,
`gmps_large_symbol_orbit_yields_unbounded_returns`). The other seven theorems are checked
by exact arithmetic. No float literal appears. Nothing here modifies `general_theorem.chem.py`
or chemlean.
