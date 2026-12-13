# b4-m2-transfers-exact-tail-floor-or-exit: floor-or-exit on the compact tail

Group m2-transfers, residual ids **m2-transfers-r27** (tail invariant) and **m2-transfers-r33**
(spin floor). Serves node S2/M2 of [LEAF_B.md](../../LEAF_B.md): the change of the nearest pair,
and the infinite compact tail that M2 hands to S2. Kind: reduction, with exact checks.
Program: [b4-m2-transfers-exact-tail-floor-or-exit.chem.py](b4-m2-transfers-exact-tail-floor-or-exit.chem.py)
(run `uv run chemlean FILE`, then `--sorries`).

**Status: reduced.** The task's stated content is a decision procedure for the tail. Two of its
parts are shown here exactly and reduce the tail to one question; the rest is cut into three named
certificate alternatives and one existence question, all open. Nothing is closed.

* **Proved (exact, §2).** The **spin-to-gap-floor formula**: a spin floor `|ell_P| >= sigma_0` on
  the kept pair at every time is equivalent (up to the explicit constant `2 mu K h`) to the gap
  floor `gmin >= d`. On the tail case (iii), where no launch occurs so `R <= S_star` already holds,
  `NB(d, S1)` is therefore exactly the spin floor for all time (chem A1, A2, A4, A5).
* **Proved (exact, §3).** The **gate-free turn dichotomy** (the B4/B5 observation the task names):
  at turns beyond `S1` the switch label drops out, and bounded turn radii `R_n <= Sigma` give the
  turn-margin floor `u_n >= c B_min / Sigma > 0` (chem C1), while unbounded turn radii force
  `inf_n u_n = 0`, the kind-O alternative (chem C2). So the transfer margin needs no gate; it is
  exactly "bounded turn radii" versus "kind O", and an O verdict **is** a decision of the fate
  question.
* **Reduced (§4).** The robust form is impossible: no strict barrier set exists
  (`s2-tail-sufficient-invariant`, Theorem 2). Its textbook joins are set out and, where possible,
  proved (§4.2). Hence the certificate must be **non-robust (exact)**.
* **Reduced (§5).** The tail case (iii) is one of three exact-certificate alternatives — invariant
  torus through the rational point, invariant wall, or empty-interior-plus-rational-decision — each
  open, and each only needed off the homographic starts (conditional on C3\*).
* **Stated (§6).** The liminf-zero-gap existence question (claim N2) is decided over the reals only
  by quoted, unread literature; it reaches no rational start.

No node closes. The one genuinely open core is the spin floor for all time, equivalently `NB(d, S1)`
for a rational non-homographic start.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md) / `.chem.py` | **read in full.** Its Lemma 2 (gap floor from spin), Corollary 3, N1, N2 and the open spin floor are the starting point; re-derived here. |
| [s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md) / `.chem.py` | **read in full.** Theorem 2 (no strict barrier) and its joins J1 to J5; §4 completes them. |
| [c5-s2tail-C4-class-K-certificates-force-a-classical-family](c5-s2tail-C4-class-K-certificates-force-a-classical-family.md) | **read in full.** The class-K limitation: under C3\*, class K certifies exactly the homographic starts (§5.4). |
| [CORE-c5-s2tail](CORE-c5-s2tail.md) | **read in full.** The three open pieces (T, Q_II, Sw) and Statement P. |
| [b4-m2-transfers-orbit-level-carry](b4-m2-transfers-orbit-level-carry.md) / `.chem.py` | **read in full.** The orbit-level carry and the level-uniform equivalence; the transfer half of this node. |
| [b4-m2-transfers-uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.md) | **read in full.** The turn sandwich E1/E2 (`c = 275/686`, `C = 345/343`); quoted as S2. |
| [b4-m2-transfers-exact-compact-switch-carry](b4-m2-transfers-exact-compact-switch-carry.md) | **read in full.** The launch/hit/tail trichotomy (§3) and the switch routing. |
| [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md), [m2-turn-margin-formula](m2-turn-margin-formula.md), [m2-band-transfer](m2-band-transfer.md) | **read in full.** Case I/II, the exact turn formula (F), the state identity (X). |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [README](README.md), [ROUND2](ROUND2.md), [B-NONH-AUDIT](B-NONH-AUDIT.md) | **read.** Node S2/M2 rows, the residual index. |
| chemlean `docs/specs/language.md` | **read in full.** |
| notes 107, 108, 92, 180, 183, 184 | **not read.** Quoted only through the leaves above; nothing here rests on them except through a named `sorry`. |
| GMPS (arXiv:2207.14351), Zhao (CPAM), Fejoz 2002, Herman (ICM 1998) | **quoted, not read.** Lead sources for §6; nothing rests on them. |
| Painleve, Lojasiewicz, Moulton, Liouville, Tarski-Seidenberg | textbook, **not read.** Named `sorry`s where load-bearing. |

## Joins made by reading (no program checks these)

* **J1.** Jacobi split of the energy and of the angular momentum: `E = E_pair + K_out + U_int` and
  `L = ell_P + f (Y x Y')`. Hand; the angular-momentum half is re-checked (chem A3). The energy
  half is read from `m2-turn-margin-formula` (F) and `b4-m2-transfers-uniform-turn-sandwich` (§1).
* **J2.** The turn hypotheses `R >= 8 r` and `R >= 2 h^2/(G M)` beyond `S1`. Quoted from
  `fact_what_is_left` through the sandwich leaf's J-hyp; not re-read. Feeds S2.
* **J3.** The step from a pointwise turn sandwich to `sup`, `inf`, `liminf`, `limsup` over the turn
  sequence (including empty and finite sequences). Hand (§3).
* **J4.** The reduction of a certified barrier to a first-order statement over the real closed field
  (Tarski-Seidenberg), quoted from `a6-parametric-family-qe`; unread.
* **J5.** Painleve: a finite-time three-body singularity is a collision. Textbook, unread (S1).

No float run is used in any claim. The grid checks in the program are exact rational arithmetic and
are evidence for the underlying identities, which are proved by expanding.

## 1. The statement, and what it asks

`G = 1`, planar, exact rational masses `m_1, m_2, m_3 > 0`, exact rational start `x_0`, total energy
`E = -W < 0`, angular momentum `L`, the fixed hit distance `d` of `general_theorem.chem.py`, and a
section `S1`. The **kept pair** `P` is chosen by the hysteresis rule of
`s2-hysteresis-dwell-time`; `gmin(t)` is the least of the three gaps. Write
`Y = x_k - (m_i x_i + m_j x_j)/M_p` for the far-body coordinate of pair `P = {i, j}` (third body
k), `R = |Y|`, `M_p = m_i + m_j`, `mu = m_i m_j/M_p`, `kappa = m_i m_j`, `B_k = m_k M_p`.

`NB(d, S1)(y)` is the `Pi_1` statement: for all `t >= 0`, `gmin(t) >= d` and `R(t) <= S1`.

The lemma asks: **for every rational compact-tail candidate `y`, decide `NB(d, S1)`**, by producing
either (a) an exact forward-invariant set through the orbit with a positive spin floor
`|ell_P| >= sigma_0`, or (b) a validated hit or a next outward launch. It also asks for the
finite-time Painleve join, the pair-energy-cap join, the spin-to-gap-floor formula, the completion
of the no-strict-barrier theorem's joins, and a decision of the three certificate alternatives and
of the existence of a bounded collisionless orbit with `liminf gmin = 0`.

## 2. The spin-to-gap-floor formula (proved)

**Lemma 2.1 (spin floor gives the gap floor).** Let `P = {i, j}` be the kept pair and suppose
`g_P <= h gmin` at time `t` (the hysteresis rule, factor `h > 1`). Put
`K = kappa + m_k (m_i + m_j) h`. Then

    g_P(t) >= ell_P(t)^2 / (2 mu K),   equivalently   ell_P(t)^2 <= 2 mu K g_P(t).

*Proof.* The other gaps satisfy `r_ik, r_jk >= gmin >= g_P/h`. In Jacobi coordinates (J1)
`E = (1/2) mu |v|^2 - kappa/g_P + K_out + U_int` with `K_out = (1/2) f |V|^2 >= 0` and
`U_int = -m_k (m_i/r_ik + m_j/r_jk)`, so `|U_int| <= m_k (m_i + m_j) h / g_P`. Hence

    (1/2) mu |v|^2 = E + kappa/g_P - K_out - U_int <= kappa/g_P + |U_int|
                   <= (kappa + m_k (m_i + m_j) h) / g_P = K / g_P,

using `E < 0` and `K_out >= 0`. Multiply by `g_P > 0`: `(1/2) mu |v|^2 g_P <= K`, that is
`mu |v|^2 g_P <= 2 K`. The Lagrange identity (chem A1)
`ell_P^2 = mu^2 (q x v)^2 <= mu^2 g_P^2 |v|^2 = mu g_P^2 (mu |v|^2) <= 2 mu K g_P` finishes. `[]`

The two steps are chem **A2** (the cap `mu |v|^2 g_P <= 2 K` and Lagrange give
`ell_P^2 <= 2 mu K g_P`, no float) and chem **A1** (the Lagrange identity on a rational grid). The
Jacobi split is J1. This is Lemma 2 of `r2-g3-s2-tail-floor-invariant`, re-derived with the same
constant.

**Corollary 2.2 (the two directions).**

* (a) A spin floor `ell_P^2 >= sigma_0^2 > 0` at all times gives the gap floor
  `gmin >= g_P / h >= sigma_0^2 / (2 mu K h) =: d_sigma > 0` (chem A4). So `sigma_0` bounds the
  diameter side too, once `R <= S1`.
* (b) A failure of the gap floor, `g_P < d`, forces a failure of the spin floor:
  `ell_P^2 < 2 mu K d` (chem A5).

So on the fixed-pair tail (`r2-g3` Lemma 4: finitely many switches, then `P` fixed),
**`NB(d, S1)` is equivalent to a spin floor `|ell_P| >= sigma_0 > 0` for all `t >= T_0`.** The task's
"spin-to-gap-floor formula" is this equivalence; the constant is `sigma_0^2 = 2 mu K d_sigma`.

**Remark 2.3 (why this is not a sign statement).** By J1, `L = ell_P + f (Y x Y')` (chem A3,
re-checked exactly). The spin floor is therefore an *exchange* statement between the pair spin and
the outer spin: `ell_P = L - f (Y x Y')`, and the outer spin is not sign-definite. This is the
precise reason a *robust* floor cannot exist (§4), and it is where the difficulty sits. No new
integral appears.

## 3. Floor-or-exit: the trichotomy and the gate-free dichotomy

### 3.1 The trichotomy (the "exit" side)

An admitted compact-tail candidate `y` falls in exactly one of three cases (the trichotomy of
`b4-m2-transfers-exact-compact-switch-carry` §4, re-stated, its cases 1 to 3):

1. **Hit.** Some gap reaches `d` at an exactly checkable time; the gap floor fails.
2. **Next outward launch.** An outward crossing of `S_star > S1` with an admitted next pair and a
   positive turn-radius ceiling; `NB` is refuted, and the orbit continues as a new excursion.
3. **Infinite compact tail.** No outward crossing beyond `S_star` for all later time and no hit;
   this is case (iii), the object of the lemma.

Cases 2 and 3 split on whether an outward crossing exists; cases 1 and 3 split on whether a gap
reaches `d`. A gap is `< d` or `>= d` with no third case, so the three are exhaustive and
(by the parenthetical conditions) mutually exclusive. On the tail, by §2, case 3 is the spin floor.

### 3.2 The gate-free turn dichotomy (the B4/B5 observation)

**Lemma 3.1 (dichotomy).** At every turn beyond `S1` the turn sandwich holds (S2, quoted from
`b4-m2-transfers-uniform-turn-sandwich` E1/E2, on the hypotheses J2):

    c B_k <= u_n R_n <= C B_k,   c = 275/686,  C = 345/343,

for the far body `k` of turn `n`, with `u_n = E_pair(t_n) - E` the turn margin. Since
`B_k in [B_min, B_max]`, `c B_min <= u_n R_n <= C B_max` at every turn of every far body, so the
switch label enters only through the two numbers `c B_min` and `C B_max` and otherwise drops out.

*Proof of the two consequences.*

* (bounded radii) `R_n <= Sigma` and `u_n R_n >= c B_min` give `u_n Sigma >= c B_min`, i.e.
  `u_n >= c B_min / Sigma > 0` (chem **C1**): a single margin floor for the whole stretch, free of
  labels.
* (unbounded radii) `R_n >= N` and `u_n R_n <= C B_max` give `u_n N <= C B_max`, i.e.
  `u_n <= C B_max / N` (chem **C2**); along a subsequence `R_{n_j} -> infinity` the margins tend to
  `0`, so `inf_n u_n = 0`, the kind-O alternative. `[]`

**Consequence 3.2 (what the dichotomy gives, and what it does not).** Lemma 3.1 decides the *turn
margin* across changes of pair, with no gate: either the turn radii are bounded
(`sup_n R_n = Sigma < infinity`) and every turn carries the margin `c B_min / Sigma`, or the radii
are unbounded and `inf_n u_n = 0`, the kind-O alternative. By the tree's equivalence (R and M
together are equivalent to bounded diameter), a bounded-radius verdict is the bounded-diameter
(M-side) answer, and an O verdict is the oscillatory answer, which is itself a decision of the fate
question. What Lemma 3.1 does **not** decide is the gap floor itself (the S-side / no-hit
condition): the turn margin `u_n = E_pair - E` is a different quantity from the pair spin `ell_P`,
and the gap floor is the spin floor of §2. On the tail case (iii) no launch occurs, so `R <= S_star`
already holds, and `NB` reduces to the spin floor alone. This leaf's open core is that spin floor
(§2, S4); the transfer margin is the subject of `b4-m2-transfers-orbit-level-carry`.

**Remark 3.3 (why no gate is needed).** `m2-band-transfer` §4, C3 and `b4-m2-transfers-orbit-level-carry`
§7 give the same fact: a level-uniform margin floor `psi` is equivalent to a **uniform** radius
ceiling, and the floor is built from the radius, not the margin, so it is not circular. The gate of
note 107 only fixes the label order; Lemma 3.1 never reads the label history (J-label). This is the
strategy-gate observation: switches disappear from the far-turn margin problem.

## 4. The robust form is impossible; the joins

### 4.1 The no-strict-barrier theorem

A **barrier set** is `A = {x in M : p_a(x) >= 0, a = 1..m}` with `p_a` smooth, `A` compact, and at
every `x in A` with some `p_a(x) = 0` the derivative of `p_a` along the flow is `> 0`. This is the
finite check of `r2-g3-s2-tail-floor-invariant` Proposition 5.

**Theorem 4.1** (s2-tail-sufficient-invariant, Theorem 2). *For `E_0 < 0`, planar, on a regular level
`M = {E = E_0, L = L_0, centre of mass at rest}`, no non-empty barrier set exists.*

The proof is six steps: (1) `A` forward invariant; (2) `A = cl int A`; (3) `A` invariant both ways
by Liouville; (4) no `p_a` vanishes on `A`; (5) `A` is open and closed in `M`; (6) no component of
`M` is compact off collisions. Steps 5 and 6 contradict. **Consequence:** the robust finite check
certifies no start. The tail certificate must be **non-robust** (exact). This is why the task says
"not a robust strict barrier".

### 4.2 Completing the joins

The theorem rests on `s2-tail-sufficient-invariant`'s joins J1 to J5 (labelled **L1 to L5** here to
avoid a clash with this leaf's J1 to J5 above). All five are re-stated; L1, L4, L5 are proved here,
L2 is proved modulo Moulton's uniqueness, and L3 (Lojasiewicz) stays textbook.

* **L1 (Liouville volume on `M`).** The flow keeps the Liouville measure; `E` and `L` are first
  integrals, so the induced measure on a regular level `M` is invariant. *Proof.* The flow is the
  Hamiltonian flow of `H`; it preserves `d^6 x`; it preserves `E` and `L`; the quotient measure
  `d^6x / |dE ^ dL|` is therefore invariant on `M`. Standard; hand. Feeds step 3.
* **L2 (no local maximum of `U_s` on the shape sphere).** The critical points of the potential
  `U_s` restricted to `I = 1` are the central configurations: the Lagrange equilateral triangle and
  the three Euler collinear points. `U_s` has **no local maximum**. *Proof.* (i) The Lagrange
  triangle is the global minimum: the tangent bound `1/r >= 3/(2 rho) - r^2/(2 rho^3)` from
  `(r - rho)^2 (r + 2 rho) >= 0`, summed with weights `m_a m_b`, gives `U_s >= sum w / rho` with
  equality iff the three distances are equal (chem-checked in `s2-tail-sufficient-invariant`,
  `equal_distances_minimise_the_potential_at_fixed_inertia`). (ii) A collinear critical point is a
  minimum of `U_s` along its arc: `U_s -> infinity` at both ends of the arc, so it has a minimum on
  the arc, and by the mirror symmetry (L5) the gradient at an arc point is tangent to the arc, so a
  critical point of the restriction is a critical point of `U_s`; by Moulton's uniqueness it is the
  Euler point, a strict minimum along its arc. So each critical point is a minimum in one direction
  and the Lagrange point is a global minimum; none is a local maximum. This is the argument of
  `s2-tail-sufficient-invariant` step 6, made self-contained except for **Moulton's uniqueness**
  (textbook, not read — a named `sorry`). `[]`
* **L3 (Lojasiewicz: a component of a sublevel set of an analytic function is path connected).**
  Textbook (Lojasiewicz), **not read.** Named `sorry`. Feeds step 6.
* **L4 (lifting a path of shapes to a path in the level).** A path of shapes in `{U_s >= c}` lifts
  to a path of phase points in `M`: at each configuration take the rigid rotation of spin `L_0` plus
  a zero-spin velocity of the length energy asks, in a direction chosen continuously along the path.
  *Proof.* The path is contractible, so a continuous unit section of the zero-spin velocity bundle
  exists (a choice of a continuous frame over a contractible base); the length is zero where `F = 0`.
  Hand; feeds step 6.
* **L5 (mirror symmetry of `U` on the shape sphere).** The potential is invariant under reflection
  of the plane, so `U_s` is even on the shape sphere about the collinear circle. One line. Feeds
  L2(ii) and L3.

So the theorem's only remaining textbook inputs are L3 (Lojasiewicz) and Moulton's uniqueness in L2.
Both are classical; neither is read here, and both are named. With these, Theorem 4.1 is complete.

**Remark 4.2.** The regular-value hypothesis is used only for the volume L1. For a relative
equilibrium (the rotating Lagrange triangle, the Euler line) the start is in `FAMILIES` and is off
this leaf. The spatial case is not treated here (the Hill step uses the planar `L`).

## 5. The three exact-certificate alternatives

By §4 no robust certificate exists, so the tail case (iii) needs an **exact** one. Three are known;
all are open. Each is only needed **off** the homographic starts, by the class-K limitation:

**5.4 (class-K limitation, conditional on C3\*).** By `c5-s2tail-C4`, under C3\* a class-K
certificate (a compact forward-invariant *semialgebraic* set in `Fl(d,S1)` plus a validated finite
flow) exists **iff** the start is homographic; for `L_0 != 0` the classical families reduce to the
homographic ones, and rational homographic starts are Euler with a rational ratio. So semialgebraic
(class K) certificates are limited, and the three alternatives below are for the non-homographic
rational starts. C3\* is open.

* **5.1 Exact analytic invariant torus through the rational point (Q-torus).** A proved invariant
  torus through `x_0`, with an a posteriori KAM theorem for the three-degree-of-freedom flow with
  checked constants, and a rational point on that torus. Both pieces are missing: the flow has three
  angles (a Diophantine condition on a *vector* and non-degeneracy of the frequency map), and
  positive measure does not put a rational point on a torus. Named `sorry` **S5**. This is the
  `s2-tail-sufficient-invariant` Q-torus.
* **5.2 Invariant wall inside the floored set (Q-wall).** A compact invariant hypersurface of `M`
  inside `{gmin >= d}`, or a union of whole orbits with interior. With three degrees of freedom,
  invariant tori do not separate the five-dimensional reduced level, so this needs a genuine
  hypersurface. This is Herman's question for the floored set; open, not claimed either way. Named
  `sorry` **S6**.
* **5.3 Empty interior plus a rational-point decision.** Prove `int R(d, S1)` is empty and then
  decide, for the exact rational `x_0`, whether `x_0 in R(d, S1)`. **Empty interior alone does not
  decide it.** *Proof.* The floored set `R` is closed (Proposition 1 of
  `r2-g3-s2-tail-floor-invariant`: a floor and a diameter bound make the orbit closure compact in
  `P`). On the line, the closed sets `{0}` and `{sqrt 2}` are both non-empty, closed, of empty
  interior, and nowhere dense; one contains a rational, one contains none. So "closed with empty
  interior" is consistent with both verdicts for a rational point, and no such soft argument decides
  membership. A genuine decision needs the floored set to be definable in the real closed field,
  which involves the flow and is not known. By `r2-g9-t3-rational-points-on-thin-sets`, a zero-measure
  exceptional set can contain every rational point only if it is not open, so measure arguments fail
  too. Open.

**Remark 5.5 (which alternative could succeed).** 5.3 (if `R` were definable) would decide every
rational start; 5.1 and 5.2 would decide only the starts on the exhibited set. Under C3\* + 5.4, the
semialgebraic route can only reach homographic starts, so any success on a non-homographic rational
start must be 5.1 or 5.2 — a discovery about the true flow (a new invariant torus or wall), not a
computation. This is the sharper statement of `CORE-c5-s2tail` §5, Statement P.

## 6. The bounded collisionless orbit with liminf gmin = 0

**Question (claim N2).** Does there exist a bounded, collision-free orbit for all time on which
`liminf gmin = 0`? By Corollary 2.2 this is: does the kept-pair spin `ell_P` tend to `0` along a
sequence of times while the orbit stays bounded and collision-free?

**What can be said here.** Over the reals the literature lead (quoted, **not read**) is that such
orbits exist: `c5-s2tail-A2` shows `Q_II` is false over the reals *conditional on* GMPS
(arXiv:2207.14351, Propositions 6.4/6.5 unread), and `c5-s2tail-A3` cites Zhao (CPAM, spatial) for a
positive-measure set of bounded collisionless orbits with `liminf gmin = 0` on each negative level
(Fejoz for the planar case, read only in excerpts). These are quoted, not read; **nothing here rests
on them**.

**Status.** Open as a self-contained theorem. Two facts are firm: (i) if such orbits exist over the
reals, they are a **positive-measure** phenomenon and the constructions are **not shown to reach a
rational start**, so they decide no rational start; (ii) if no such orbit exists, then there is a
floor `c(E, L, masses)` after all (`N1` of `r2-g3` shows the floor cannot come from the integrals
alone, so this direction is not the likely one). Both directions are consistent with everything
proved here. This is exactly claim N2, now stated as a property of the spin.

## 7. Edge cases and interfaces

* **Equal masses, `m_i = 2 m_k`, Case II** (`m2-frozen-reduces-to-M1`): the diameter bound fails;
  Case II contains an exact safe escape. Those orbits are decided by F2 (positive speed) or P (zero
  speed), not by this tail lemma. The tail remainder is M1 for one fixed pair, which is Corollary
  2.2 applied to a fixed `P`.
* **Ties and grazing turns.** A tie `r_ij = r_ik` is not a turn (Lemma 3.1 is evaluated at turns,
  J-label); a grazing turn is still an apocentre (`R' = 0`, `R'' = 0 <= 0`), so both halves of the
  sandwich apply (`b4-m2-transfers-orbit-level-carry` §8).
* **Empty / finite turn sets.** Vacuous or bounded (a finite set has a finite maximum radius), so
  Lemma 3.1 gives the turn-margin floor `c B_min / max R_n` (a common positive margin).
* **Handover gates.** The gate of note 107 (quoted through `m2-gate-exact-decision` and
  `b4-m2-transfers-exact-compact-switch-carry`) fixes the label order on 12 of 195 starts and
  reduces M2 to M1 on 7 fully gated levels. Lemma 3.1 does not use the gate, so its floor holds on
  gated and ungated levels alike.
* **Pair identity at the next launch (ID).** Which pair is nearest at the next launch after a
  compact segment is open (`r2-g4-ledger-L4`), named `sorry` **S8**. It is separate from the floor.
* **Interface with subtree H.** Item 7 of `CONTINUE.md` (Herman's theorem, an invariant circle and a
  barrier on the polar band) is alternative 5.2 restricted to the polar band. This leaf does not
  touch H; if H closes its invariant circle, it supplies 5.2 on the band only, not on a general
  rational start. No file under `h-*`, `r3-*`, `h4-*` or `CORE-H-*` is edited.

## 8. Sub-lemmas, status and checks

**Proved (checked by chemlean, no `sorry`):**

1. `A1_lagrange_identity_planar` — the Lagrange identity on a rational grid.
2. `A2_spin_cap_gives_the_exact_floor_formula` — cap + Lagrange give `ell^2 <= 2 mu K r`.
3. `A3_angular_momentum_splits_into_pair_and_outer_spin` — `L = ell_P + f (Y x Y')`.
4. `A4_a_spin_floor_gives_the_gap_floor` — spin floor gives `2 mu K r >= sigma_0^2`.
5. `A5_no_gap_floor_forces_small_spin` — the contrapositive.
6. `C0_the_turn_constants_are_ordered`, `C1_bounded_turn_radii_give_the_margin_floor`,
   `C2_unbounded_turn_radii_force_vanishing_margin` — the gate-free dichotomy.
7. `D1_a_strict_inward_boundary_leaves_the_set_behind` — the scalar first-exit toy.

**Named `sorry` (each one precise open statement):**

| Name | Statement | Where |
| --- | --- | --- |
| S1 | Painleve on a finite window | §2 (J5) |
| S2 | the turn sandwich E1/E2 | §3 (J2) |
| S3 | the no-strict-barrier theorem and its joins | §4 |
| S4 | the spin floor for all time (= `NB(d, S1)`) | §2 core |
| S5 | exact analytic invariant torus through the rational point | §5.1 |
| S6 | an invariant wall inside the floored set | §5.2 |
| S7 | a bounded collisionless orbit with `liminf gmin = 0` | §6 |
| S8 | the pair identity at the next launch | §7 |

**Hand joins:** J1 (Jacobi energy and angular momentum), J2 (turn hypotheses), J3 (sequences), J4
(Tarski-Seidenberg), J5 (Painleve). **Reading-level joins inside §4.2:** L3 (Lojasiewicz) and
Moulton's uniqueness stay textbook, unread. Everything else in §4.2 is proved.

**Verdict.** The task's "spin-to-gap-floor formula" and the gate-free turn dichotomy are exact. The
tail case (iii) reduces to one question: the spin floor for all time, equivalently `NB(d, S1)`. The
robust route is dead (§4). The tail needs a non-robust exact certificate, one of the three
alternatives of §5, each open. The liminf-zero-gap existence question (§6) is open as a
self-contained theorem and reaches no rational start. **Status: reduced. No node closes.**

**Checks run.**

```sh
uv run chemlean three_bodies/leaves/b4-m2-transfers-exact-tail-floor-or-exit.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-exact-tail-floor-or-exit.chem.py
```

The first reports `ok` with **17 theorems; resting 8 on sorry, 5 on assumptions**; `--sorries`
lists exactly `S1` to `S8` above. No float is used in any claim; there is no float run in this leaf.
The full test suite and `--sorries` on `general_theorem.chem.py` are the final judge's job and were
not run here.
