# b4-m2-transfers-b4-caseii-diameter: Q_II, the Case II bounded-diameter step of M2

Group `m2-transfers`, residual id **m2-transfers-r7** (the same open statement as `q2_rat` /
`o-oscillatory-r51`). Serves node **M2** of [LEAF_B.md](../../LEAF_B.md) and the S2 / M2 interface.
Kind: obstruction (a new attack). Program:
[b4-m2-transfers-b4-caseii-diameter.chem.py](b4-m2-transfers-b4-caseii-diameter.chem.py)
(24 theorems; `--sorries` lists exactly the seven named steps J1, J2, J3, J4, J_rev, S_A1, S_QII).

**This revision supersedes the earlier reduction of the same leaf and does not repeat it.** The
earlier revision reduced M2 to `Q_II` by the equivalence `MAC <=> BR <=> BD`; that equivalence is
now owned by the sibling leaves [b4-m2-transfers-b3-trichotomy](b4-m2-transfers-b3-trichotomy.md),
[b4-m2-transfers-b1-carry-iff-diameter](b4-m2-transfers-b1-carry-iff-diameter.md),
[b4-r-return-q-ii-case-two](b4-r-return-q-ii-case-two.md) and
[b4-m2-transfers-case-two-exchange-decision](b4-m2-transfers-case-two-exchange-decision.md), and is
cited here, not re-derived. This file attacks `Q_II` itself with two new pieces and then names the
one remaining gap.

**Status: reduced, and the leaf is not closed.** The honest result is:

* **New (Part 1).** The **far-passage theorem.** At every far turn the outer body's osculating
  Kepler orbit is **bound** (`E_out = -u_n < 0`) and its perihelion is at least the explicit data
  constant `R_peri := (|L| - mr b V)^2 / (2 nu^2 M)`. For the exact Case II datum at `L = 1` the
  program checks `R_peri > 300 b`: the far body's closest approach to the pair is over 300 times
  the pair's own extent `b`. So the "compact passage" that earlier leaves posited is **not** a
  head-on passage; it is a passage of the outer orbit at distance `>= R_peri`. This does **not**
  bound `R_n`; it relocates the question from "what happens when the far body plunges into the
  pair" to "how does the tide at distance `>= R_peri` drift the outer binding".
* **New (Part 2).** The **no-even-state-function-certificate theorem.** Time reversal reverses the
  turn map and keeps `u`. Hence any velocity-even function of the turn state that is non-increasing
  along every step is a first integral of the turn map, so no even state function can be a
  Lyapunov certificate for boundedness. The velocity-even Lyapunov route to `Q_II` is closed. A
  non-even Lyapunov certificate is **not** excluded by this, and none is constructed or ruled out
  here.
* **Part 3.** The exact equivalent form: `Q_II-rat` is "no exact rational Case II start lies on the
  outer problem's kind-O set `Sigma`". Membership in `Sigma` is `Pi-2` over the start and no finite
  computation certifies it; a prescription piece `Omega(P)` of `Sigma` is expected Cantor-type
  (under the coding `o7` W1) and so not semialgebraic; and (A2, conditional on the literature
  statement A1) no proof from the data and the flow alone can decide a start's kind. These are
  three independent obstructions, all named.
* **`Q_II` is not proved and no rational kind-O start is exhibited.** Neither branch is closed.
  The one per-orbit input the assembly does not supply is the exchange over the far passage
  (`Q_exch`), the same open statement.

`status = proved` and `strict_closed = true` require every step shown, with no `sorry`, no
read-only join and no open reduction. That is false here: `Q_II` is open and J1, J2, J3, J4,
J_rev, S_A1 are named hand/literature steps. `strict_closed = false`.

## 1. The claim, stated exactly

`G = 1`. Masses `m_i, m_j, m_k > 0` rational, centre of mass at rest, energy `E = -W < 0`. Let
`{i,j}` be the nearest pair with far body `k`, `q = x_j - x_i`, `r = |q|`,
`Q = x_k - (m_i x_i + m_j x_j)/(m_i + m_j)`, `R = |Q|`, `mu = m_i + m_j`, `M = m_i + m_j + m_k`,
`nu = mu m_k / M`, `mr = m_i m_j / mu`, `c = m_k mu = m_k (m_i + m_j)`, `a_W = m_i m_j/(2W)`, and
`u = E_pair(i,j) - E` with `E_pair` the Kepler energy of the pair.

Hypotheses: **NOHIT(d)** (the forward solution exists for all `t >= 0` and every pair gap is
`>= d > 0`); **NFD** (`liminf_t R(t) < infinity`); the **note-107 gate** (which freezes the order
`r_ij < r_ik` and gives `r_ij <= b = B/(W - A/d)`, `A = m_j m_k`, `B = m_i(m_j+m_k)`, `d > G0`);
and **Case II**: `2 W d <= m_i m_j`, i.e. `d <= a_W` (the gate then forces `m_i > 2 m_k`).

A **far turn** `t_n` is a time with `Rmax(t_n) > S` that is a local maximum of `Rmax = max` over
pairs of the Jacobi distance, `S = max(S1, 6 b0, 2 b0/delta)`; `R_n = Rmax(t_n)`, `u_n` the margin
of the nearest pair.

> **Q_II (the lemma).** For every exact rational Case II start with NOHIT(d) and NFD, is
> `sup_n R_n < infinity`? Equivalently: is kind O empty in Case II?

The task asks for one of: a proof of bounded turn radii (hence bounded diameter) for every such
start, **or** one exact rational start of kind O (`R_n -> infinity`, `u_n R_n -> c`). Neither is
produced. The new content is why each is blocked, precisely.

## 2. Sources, and whether they were read

"Read in full" means opened and read on this branch this run. No outside paper is used for any
proved statement; no float run appears, and every number is an exact rational or a symbolic bound.

| Source | Status |
| --- | --- |
| [r2-g3-s2-caseII-restated-trichotomy.md](r2-g3-s2-caseII-restated-trichotomy.md) | **read in full** (the `.chem.py` not read). Theorem T, A, V; the two-sided turn bounds; sections 8.3-8.5. |
| [c5-s2tail-A2-q2-is-false-over-the-reals.md](c5-s2tail-A2-q2-is-false-over-the-reals.md) | **read in full.** The conditional real refutation, the data-and-flow no-go (section 4). |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | **read in full.** The hard-core verdict; `Q_II` open for rational starts. |
| [b4-r-return-q-ii-case-two.md](b4-r-return-q-ii-case-two.md) | **read in full.** Q_II = margin form; the carrier theorem; the measure no-go; the asymptotic-Kepler shape. |
| [b4-o-oscillatory-c10-caseii-interface.md](b4-o-oscillatory-c10-caseii-interface.md) | **read in full.** The O-side statement of `Q_II-rat`, A1, Case I closed, the pinch. |
| [r2-g3-s2-caseII-trip-energy-exchange.md](r2-g3-s2-caseII-trip-energy-exchange.md) | **read in full.** The step = definition; no step-local sign (J-rev); the coboundary Theorem C; `Q_exch`. |
| [o7-rational-start-on-the-infinite-orbit.md](o7-rational-start-on-the-infinite-orbit.md) | **read in full.** Membership `Pi-2`; measure/dimension blind; the flawed Liouville test. |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [leaves/README.md](README.md) | **read in full.** |
| [b4-m2-transfers-b3-trichotomy](b4-m2-transfers-b3-trichotomy.md), [-b1-carry-iff-diameter](b4-m2-transfers-b1-carry-iff-diameter.md), [-case-two-exchange-decision](b4-m2-transfers-case-two-exchange-decision.md), [-b5-interface-completion](b4-m2-transfers-b5-interface-completion.md) | **heads read** (sections and status). Cited for the established reduction; not re-derived. |
| [m2-frozen-reduces-to-M1.md](m2-frozen-reduces-to-M1.md) | **read** (sections 1-5). Gate constants `G0`, `b`; L1; the escaping Case II start. |
| chemlean `docs/specs/language.md` | **read in full.** |
| GMPS (arXiv:2207.14351) | **read in outline only**, through A2. The named literature join S_A1 is the only place it enters; nothing else rests on it. |
| Sitnikov, Alekseev, Chazy, Moeckel, Zhao, Fejoz, Herman, Arnold diffusion | **quoted only** (from A2 and the CORE notes). Nothing rests on them. |

**Joins made only by reading** (also named `sorry` in the program): the definitions of turn,
`Rmax`, `R_n`, `u_n`, `b0`, `delta`, `S` (from b1, b3); "final departure = R -> infinity"
(r2-g3 J4, b4-r-return); the gate constants `G0`, `b` (note 107, through m2-frozen); the pinching
constants `2/21`, `104/441` (b3, B5).

## 3. Part 1 (new): the far-passage theorem and the outer perihelion floor

The earlier leaves speak of the exchange over a "compact passage": the part of the step where the
far body is at `R` of order the pair's extent. The first new result says that in the frozen Case II
the far body's passage is **not** compact: the outer orbit is bound and its perihelion is bounded
below by an explicit constant of the data.

At a far turn `R' = 0`, so `Q'` is tangential and `Lo = nu Q x Q'` has `|Lo| = nu R_n |Q'|`. By the
Lagrange identity `nu^2 R^2 |Q'|^2 = nu^2 R^2 R'^2 + |Lo|^2` (checked as the exact polynomial
identity `(Q x Q')^2 + (Q.Q')^2 = |Q|^2 |Q'|^2`), the outer kinetic energy is exactly

    K_out(t_n) = |Lo|^2 / (2 nu R_n^2).                                    (Lagrange)

The outer specific energy of the Q-motion (centre of mass fixed) is `eps_n = E_out/nu = -u_n/nu`.
Since `u_n > 0` at every turn (the lower half of the two-sided turn bound), `eps_n < 0`: the
osculating outer Kepler orbit (`GM = M`) is **elliptic**. Its specific angular momentum is
`h_n = |Lo|/nu`, its eccentricity `e_n = sqrt(1 + 2 eps_n h_n^2/M^2) <= 1`, and its perihelion is

    r_pi(n) = h_n^2 / (M (1 + e_n))  >=  h_n^2 / (2 M) = Lo_n^2 / (2 nu^2 M).   (Perihelion)

The outer angular momentum has a data bound below. With `L` the conserved total and
`Lp = mr q x q'` the pair angular momentum, `L = Lp + Lo` (planar scalars), and
`|Lp| <= mr |q| |q'| <= mr b V` with `V^2 = 2 (Um - W)/mr`, `Um = (m_i m_j + m_i m_k + m_j m_k)/d`.
So `Lo >= |L| - mr b V`. Writing `w = mr b V` and taking `|L| > w`,

> **Theorem FP (far passage).** In the frozen Case II setting, at every far turn the osculating
> outer Kepler orbit is elliptic and its perihelion is at least
> `R_peri := (|L| - mr b V)^2 / (2 nu^2 M)`, an explicit constant of the data
> (`masses, W, L, d`). The far body's closest approach to the pair barycentre on that orbit is
> `>= R_peri`, so the passage is a passage at distance `>= R_peri`, not a head-on one.
> (`the_far_body_perihelion_at_a_turn_has_the_data_floor`, resting on J4 and the three exact
> inequalities the program checks.)

**The exact datum.** For masses `(1, 1/2, 1/100)`, `W = 1`, `d = 1/8`, `L = 1` (which passes the
note-107 gate: `K = 3.02 > B^2 D = 0.1328`, `d = 1/8 > G0 = 0.00523`), one has
`nu = 3/302`, `M = 151/100`, `mr = 1/3`, `b = 17/32`, `V^2 = 468/25 < (22/5)^2`. Hence
`w = mr b V < 187/240`, `|L| - w > 53/240`, and

    R_peri > (53/240)^2 / (2 (3/302)^2 (151/100)) = 424159/2592 > 300 . (17/32) = 300 b.

(`the_exact_case_two_datum_outer_perihelion_floor_exceeds_three_hundred_b`.) So at `L = 1` the far
body's closest approach is over 300 times the pair's own size. The pair is a tiny, fast, nearly
circular binary; the far body is a bound outer orbit that never enters its neighbourhood.

**What FP does and does not say.** It does not bound `R_n`. It splits Case II by whether
`|L| > mr b V`:

* **Case II-far** (`|L| > mr b V`, so `R_peri > 0`): the far body's passage is an **annulus**
  `R_peri <= R <= S`, not a disk; the only place the pair touches the outer orbit is the tidal
  field at distance `>= R_peri`, a smooth perturbation of relative size `O((b/R_peri)^2)`. This is a
  regime where the earlier leaves' "compact passage" language is a misnomer, and where a
  finite-order averaging argument for `Q_exch` has a chance: the passage is close to a Kepler arc
  if `R_peri` is large (the exact datum at `L = 1` gives `R_peri > 300 b`).
* **Case II-near** (`|L| <= mr b V`): the floor `R_peri` is vacuous; nothing separates the passage
  from the pair.

The exchange from turn to turn is the change of the outer binding `Delta_n = u_{n+1} - u_n` through
that passage; whether it drifts `u_n` to `0` is exactly `Q_exch` (Part 4). The exact datum lies in
Case II-far, which is the map's most tractable part, and even there `Q_exch` is not shown.

**Caveat (honest).** `r_pi(n)` is the perihelion of the **osculating monopole** Kepler orbit at the
turn; the exact outer potential carries a tidal part of relative size `O((b/R)^2)`, so `R_peri` is a
floor for the osculating orbit, exact within the monopole model, and a leading-order statement about
the true orbit. It is not claimed that `R(t) >= R_peri` for all `t`. Marked as part of join J4.

## 4. Part 2 (new): no even state function is a certificate

The earlier leaves list "a Lyapunov function" among the routes to try (CONTINUE.md, cores c1/c2).
The second new result closes the **velocity-even** part of that route.

The exact time reversal `rho` of the three-body flow (positions fixed, velocities negated) maps an
apocentre to an apocentre, keeps `E` and every even function of the turn state, and satisfies
`rho Phi rho = Phi^{-1}` on the turn section (`Phi` the turn map, **join J_rev**). Since
`u = E_pair - E` and both `E_pair` and `E` are even under `rho`, `u` is even under `rho`.

> **Theorem NC (no even state certificate).** Let `V` be any real function of the turn state that is
> (i) even under `rho` (`V(rho x) = V(x)`) and (ii) non-increasing along every step
> (`V(Phi x) <= V(x)`). Then `V(Phi x) = V(x)` for every `x`: `V` is a first integral of the turn
> map.

*Proof.* By (ii) at `x`, `V(Phi x) <= V(x)`. By (ii) at `rho x`,
`V(Phi rho x) <= V(rho x) = V(x)`. But `Phi rho = rho Phi^{-1}` (from `rho Phi rho = Phi^{-1}`),
and `V` is even, so `V(Phi rho x) = V(Phi^{-1} x)`. Hence `V(Phi^{-1} x) <= V(x)`; setting
`x = Phi w` gives `V(w) <= V(Phi w)`. Together with (ii) at `w`, `V(w) = V(Phi w)`. QED.

The only join is `J_rev`; the arithmetic of the last step is checked
(`an_even_monotone_state_function_is_constant_along_the_step`).

**Consequence.** Any certificate for "this orbit is bounded" that is a velocity-even function of the
turn state and is exhausted by finite descent (the standard Lyapunov shape) is constant along the
orbit and so carries no information about the future. This matches the trip-exchange leaf's
one-step result (a one-signed law forces `Delta = 0`) and extends it from `u` to every even state
function. The certificates that remain are **global** ones, or state functions not even under
`rho`. A global certificate is a compact forward-invariant set that contains the orbit
(equivalently, by b4-r-return Theorem 2, the orbit's own closure), which is the conclusion of
`Q_II`, not a step toward it.

## 5. Part 3: the exact equivalent form, and the three obstructions

Let `Sigma` be the outer kind-O set: the set of section states whose forward orbit has NOHIT(d),
`liminf R < infinity` and `limsup R = infinity`. It is the stable set of the parabolic infinity of
the outer scattering map. A start that never reaches the section is kind B, and a start that does
reaches it at a well-defined section state; write `s(x)` for that state. Then

> **Q_II-rat  <=>  `s(x)` is not in `Sigma` for any exact rational Case II start `x`.**

This is the honestly sharpened form. The task's two alternatives are: prove `Sigma` misses every
rational Case II start (a statement about every rational orbit), or exhibit one. Three independent
obstructions bear on it, and the section states each with its source.

1. **No data-and-flow proof (A2, conditional on A1).** By [c5-s2tail-A2](c5-s2tail-A2-q2-is-false-over-the-reals.md)
   section 4 (join S_A1), if the GMPS A1 real oscillation exists then for a datum in its region
   there is a **real** kind-O start with the same `(masses, W, L, d)`. So any proof that a start is
   not kind-O must use a property that **fails at every O orbit with that datum** — i.e. the
   arithmetic of the specific start. Nothing available describes that property. This is conditional
   on the literature join S_A1, read only in outline.
2. **No finite certificate (o7).** "`x` in `Sigma`" is the conjunction over all trips of a
   semi-decidable condition (`o7` Lemma 2): it is `Pi-2` over the start, not semi-decidable. A
   finite computation can confirm any one trip and can never confirm all of them. So even if a
   rational `x` lay in `Sigma`, no enumeration of rational starts and finite integrations would
   produce a certificate of it; and symmetrically, no finite search can certify `x` is **not** in
   `Sigma`. This blocks the workflow's "finite check" reading of the leaf from either side.
3. **No semialgebraic certificate.** A prescription set `Omega(P)` inside `Sigma` is built (note
   143, `o7`) as an infinite intersection of boxes; under the symbolic construction it is expected
   to be Cantor-type and totally disconnected (`o7` W1 asserts the coding; it is a hand sketch
   there, not a theorem). **If** `Omega(P)` is such a set, it is not semialgebraic, since a
   semialgebraic set has finitely many connected components. By CORE-c5 C4, under `C3*` the
   semialgebraic certificates cover only the homographic starts; `Sigma` is not among them. And
   measure/dimension decide nothing (`o7` Lemma 1): punctured translates of a null Cantor set hit
   or miss `Q^n` at will. So the two natural "soft" tools are silent, conditional only on `W1`.

The three are different in kind: (1) is about proofs, (2) about finite computations, (3) about a
certificate class. None proves or refutes `Q_II`; together they say that no available method
touches it, and they say why.

## 6. Part 4: the two branches, and where each blocks

### Branch (a): prove bounded diameter for every rational Case II start

By Part 1 the passage is a far passage, and the whole difficulty is the **exchange** of the outer
binding over one turn-to-turn step. The step is a definition, not a law:
`u_{n+1} - u_n = Delta_n`, `E` conserved. From the turn hypotheses alone the only bound over a whole
step is `|Delta_n| < c/(S-b)`, the size of `u` itself; and no one-sided sign exists (time reversal,
join J_rev, Part 2). A cubic per-step loss `|Delta_n| <= C u_n^3` repeated gives only
`u_n >= (u_0^{-2} + 6 C n)^{-1/2}`, so the class has a member with `u_n -> 0`. The structure that
**would** close it is a state coboundary `u_{n+1} - u_n = G(x_{n+1}) - G(x_n)` with `|G| <= C u^3`,
which gives `u_n >= u_0/3` (Theorem C of the trip-exchange leaf):

> **Q_exch.** For the full step (outward leg, far passage, inward leg), is `u - G` invariant for a
> state function `G` with `|G| <= C u^3`?

`Q_exch` implies `Q_II` and is stronger than it. By Part 2 the function `G` cannot be even and
non-increasing; by Part 1 it must be the actual first-order drift of the far passage. The
first-order leg drift is such a coboundary (adiabatic-defect leaf, via the trip-exchange leaf). The
**concrete new target** is `Q_exch` in Case II-far, where the passage is an annulus at distance
`>= R_peri` and the perturbation parameter `(b/R_peri)^2` is small: there a finite-order averaging
may produce the coboundary `G`. Whether the far-passage remainder is a coboundary is not shown.
**Branch (a) is not closed.**

### Branch (b): exhibit one rational kind-O start

This needs a rational point on `Sigma`. By Part 3 `Sigma` is `Pi-2` over the start, and its
prescription pieces are expected measure-zero Cantor-type sets; the rationals are dense, so density
decides nothing, and "x is on the stable set" is not certifiable by any finite computation. No
construction reaches a rational point: the hierarchical oscillation is literature (GMPS), read only
in outline, and even the real statement is conditional (A1). NULLness and dimension cannot exclude a
rational point (`o7` Lemma 1). **Branch (b) is not closed.**

The residual, exactly: **is kind O empty in Case II (`2 W d <= m_i m_j`) for exact rational starts
with no hit and no final departure?** Equivalently, no rational Case II start lies on `Sigma`. Open;
not decided either way. A proof must use the arithmetic of the start (obstruction 1) and be global
(obstruction in Part 2); a refutation needs one exact rational kind-O start with an infinite O
certificate.

## 7. Transfer-out: every M2 history, and its edge cases

Reading J1 with the definitions, the histories are covered as follows; nothing here is new
mathematics, it is the exhaustive routing the parent assembly needs. Part 1 sharpens one row.

| History / edge case | What happens | Where it goes |
| --- | --- | --- |
| No far turn, or finitely many | `sup_n R_n < infinity`; every `m > 0` is a common margin | `B`, closed |
| Same nearest pair at every turn | the turn dichotomy applies unchanged | `B` or the fixed-pair `Q_II` (M1) |
| Pair changes at a return, beyond `S` | J1: a change cannot host a turn | same dichotomy; `Q_II` |
| Far body's passage | **Part 1: a passage at distance `>= R_peri`, not a head-on one** | the far-passage exchange `Q_exch` |
| Gate handover (`r_ij` vs `r_jk`) at large `R` | `r_jk < r_ij <= b` forces `R <= 2 b` | not a far turn; S2 / M1 re-entry |
| Grazing far turn (`R'' = 0`) | still `R' = 0`, `R'' <= 0`; both turn bounds apply | same dichotomy |
| Tie `r_ij = r_ik` beyond `S` | impossible (J1) | no tie at a far turn |
| `E = 0` (`W = 0`) | `b0 = Sigma/W` infinite | `F3`, not this branch |
| Final departure of `k` | NFD fails; `R(t) -> infinity` | `F2` (positive speed) or `P` (zero speed) |
| Compact encounter below `S` | not a turn; a gap event, not a far passage | S2 (`NB`) and M1 re-entry |

## 8. Interfaces (H left to the separate fleet)

* **M1 (fixed pair).** The fixed-pair margin obligation is exactly `BR`; where a theorem needs the
  fixed-pair bound with no final departure, the interface is `sup_n R_n < infinity` and the
  certificate `(2/21) c_min/sup_n R_n`. H is **not** used, renamed or edited here; equal inner
  masses and the general M1 problem stay open outside H.
* **S2 / Case II.** S2 receives an admitted inward crossing and must return a finite certificate of
  (a) every gap `>= d` until the next launch with the launch admitted, or (b) no later launch with
  every gap `>= d` for all time. The Case II content of (b) is `Q_II` on the tail (`Q_II-rat` of
  b4-o-oscillatory-c10). The compact-tail floor `T` and the 183 ungated levels are separate.
* **O.** A rational kind-O start would refute `Q_II` and supply node O's certificate. None is
  produced here.

## 9. Parent assembly, stated

The M2 node supplies, for every exact orbit with `E < 0`, NOHIT(d) and NFD, with pair changes and
no gate in the turn argument:

    M2.MARGIN_ACROSS_CHANGES  <=>  sup_n R_n < infinity  <=>  sup_t diam(t) < infinity,

with the common margin `u* = (2/21) c_min/sup_n R_n > 0` (sharp `104 c_min/(441 sup_n R_n)`). The
one per-orbit input this assembly does not supply is `Q_II` (Case II). No node closes. The exact
open residual, for the parent, is
`is_kind_O_empty_in_case_II` = `q2_rat` = `m2-transfers-r7`.

## 10. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-b4-caseii-diameter.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b4-caseii-diameter.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-b4-caseii-diameter.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-b4-caseii-diameter.chem.py
```

Results, recorded exactly (first command):

    b4-m2-transfers-b4-caseii-diameter: far-passage (outer perihelion floor) and
    no-state-certificate obstructions to Q_II; the exchange over the far passage (Q_exch) is the
    one open step; no rational start decided.
    ...: not finished (24 theorems; resting 9 on sorry, 12 on assumptions)

`--sorries` lists exactly seven sites: `J1_the_far_set_is_kink_free_beyond_the_section`,
`J2_the_turn_dichotomy_from_the_two_sided_bounds`,
`J3_bounded_turn_radii_give_bounded_diameter_under_NFD`,
`J4_the_outer_lagrange_identity_at_a_turn`,
`J_rev_the_turn_map_is_reversed_by_time_reversal`, `S_A1_no_data_and_flow_proof`, and
`S_QII_kind_O_is_empty_in_case_II`. The 9 "resting on sorry" are those seven plus the two theorems
that call them; the 12 "resting on assumptions" are the `with given` theorems, which rest on their
own hypotheses. Ruff: `All checks passed!` Format: `1 file already formatted`. No float run; every
number is an exact rational or a symbolic bound. Full checks (ruff on the whole tree, pytest,
`--sorries` on `general_theorem.chem.py`) belong to the final judge; no file there changed, no
other file was edited, nothing was committed.

## 11. Status

**reduced.** `Q_II` is not proved and not refuted. The leaf is attacked with two new results —
the far-passage theorem (Part 1) and the no-state-certificate theorem (Part 2) — and the residual
is stated as the exact equivalent form `Sigma` contains no rational Case II start, with three
independent obstructions (Part 3). The one per-orbit gap is the far-passage exchange `Q_exch`.
`strict_closed` is **false**: `Q_II` is open and the file carries seven named `sorry`s. No theorem
is weakened, no bound widened, no case dropped, and no refutation is treated as closure of the
parent.
