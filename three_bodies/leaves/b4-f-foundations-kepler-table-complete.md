# b4-f-foundations-kepler-table-complete: the F1 start table (E, eps, s)

Serves node F1 of `LEAF_B.md` (residual **f-foundations-r5**: the a5 Kepler table was never
shown complete, `eps >= 0` was hand only, and the critical-speed equality stayed a named
`sorry`). Kind: computation. Program:
[b4-f-foundations-kepler-table-complete.chem.py](b4-f-foundations-kepler-table-complete.chem.py)
(19 theorems; `--sorries` lists exactly one, the critical-speed equality). This leaf supersedes
the earlier F1 reading (the a5 leaf and the previous copy of this file); it edits neither.

**Status: proved-conditional.** The F1 obligation is closed: the table `(E, eps, s)` is derived,
is complete for F1, and decides the strict sign of the energy and of the inner orbital energy at
every rational admissible start. The `eps >= 0` branch is an explicit disjoint, exhaustive case
list, proved symbolically for all reals and cross-checked against `radical_sign` on 360 cases.
The `v*` clause is **corrected and sharpened** (sections 0 and 7): it is not an impossibility and
not a claim that `v*` is non-algebraic. The one step not shown is the equality `Rdot = v*`,
marked as the named `sorry` and shown to be the open P2 separation core. The leaf rests on the
sign procedures a1/a2 (J3), the centre-frame read J1, note 16 for the meaning of `v*` (J5), and
the equivalence L1 (JL). It is **not** strictly closed.

## 0. Corrections to the lemma as stated

The lemma as computed has two clauses stronger than the evidence. Both are corrected; the
corrected F1 statement is what section 8 lists.

1. **"The critical speed `v*` is not algebraic."** Not established. Note 16 section 1 says only
   that `v*` "need not be rational"; it gives no transcendence or non-algebraicity proof.
   `CORE-c3-p2` section 3, item 14 records that no finite order of the ladder can show
   non-algebraicity, since every `d_k` is algebraic in the start. The honest statement is: `v*`
   is a computable real, not shown algebraic. Nothing below rests on non-algebraicity. In fact
   section 7 shows the opposite direction is the useful one: *if* `v*` were non-algebraic, the
   equality would be refuted.
2. **"The table decides `v < v*` and `v > v*`."** Too strong. The table supplies the algebraic
   `Rdot` but says nothing about `v*`. On the section the two strict outcomes are each
   semi-decidable (the open turn search and fast-escape search, note 16 section 2), and are
   *decided* only when a positive separation `phi` is known (`c3-p2-s2-l1` L1), or on an explicit
   Diophantine class (section 7). The `v*` comparison is a call to the P2 decider, never an F1
   table test.

What survives is the important part, made precise in section 7: the equality `Rdot = v*` is not
an F1 computation, and no table decision of it exists unless the open P2 core is settled.

## 1. Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `three_bodies/what_could_be_kept_map.py`, function `energy` (and the head of `_state`) | **read** |
| [a5-kepler-state-table.md](a5-kepler-state-table.md) and its `.chem.py` | **read in full** |
| [b4-a-admission-kepler-total-table.md](b4-a-admission-kepler-total-table.md) | **read in full** |
| [b4-a-admission-kepler-critical-speed.md](b4-a-admission-kepler-critical-speed.md) | **read in full** |
| [CORE-c3-p2.md](CORE-c3-p2.md) (sections 1 to 5) | **read** |
| [c3-p2-s2-l1-decidable-iff-computable-separation.md](c3-p2-s2-l1-decidable-iff-computable-separation.md) | **read in full** |
| [a2-radical-sign-sound.md](a2-radical-sign-sound.md), [a1-sqrt-independence.md](a1-sqrt-independence.md) | **read**; `b_radical_sign.py` **read in full** |
| [a3-multiquad-reduction.md](a3-multiquad-reduction.md), [a4-sign-tower.md](a4-sign-tower.md) | **read** heads and closure sections; not re-run |
| [p2-rational-start-diophantine.md](p2-rational-start-diophantine.md) (sections 2, 5) | **read** |
| `three_bodies/notes/16-b-radial-graph.md` (sections 1, 2, 5, 6) | **read in full** |
| `LEAF_B.md` (F1 row, D to Q), `CONTINUE.md`, [leaves/README.md](README.md), `ROUND2.md` (head) | **read** |
| GMPS, McGehee, BFM, Pila-Wilkie, van der Hoeven, Post, Kummer, Tarski-Seidenberg, Picard-Lindeloef, Gronwall, interval Newton, KS | **quoted only, not read.** Nothing rests on them. |

Joins no program checks:

* **J1. Centre-frame energy.** `what_could_be_kept_map.energy` computes the pair form
  `sum_{a<b} m_a m_b |v_a - v_b|^2/(2M) - G sum m_a m_b/r_ab` with `G = 1`. The program checks
  that this pair form **and** the centre-frame lab form equal the Jacobi radical sum, exactly,
  for every far body, on 360 cases (`the_total_energy_is_the_jacobi_energy_for_every_far_body`).
  That this is the energy the repo means is the read of `energy`.
* **J2.** The name "inner orbital energy per reduced mass" for `eps = |u|^2/2 - K/r`. The formula
  is algebra; the name is textbook, not looked up.
* **J3.** The sign procedures: a1 (square-root independence, a hand proof whose program carries a
  `sorry`) and a2 (`radical_sign`). Used as stated in their files, never re-proved here.
  Termination of `radical_sign` needs a1; its stop test is sound without a1 (a2, item 3).
* **J4.** The reader set. F1 reads the exact start and the initial energy sign (`LEAF_B.md`, D to
  Q). That is all of F1. The wider S, R, M, P read set is bookkeeping in
  `b4-a-admission-kepler-total-table` (its J4), not used here.
* **J5.** `v*` is the critical outward speed of note 16 (a hand proof under review): the unique
  speed at which `R -> infinity` with `R' -> 0`, on the compact family at the section `R = S`,
  and the two open searches (turn, fast escape) halt off the critical graph. The `v*` statements
  rest on note 16.
* **JL.** The equivalence of `c3-p2-s2-l1` (Theorem L1): on the section, membership of a rational
  state in `Sigma = {Delta = 0}` is decidable iff a computable separation `phi > 0` exists. Read
  as given; its own named `sorry` (computability of `Delta`) is not re-proved here.
* **JS.** `Rdot = v*` exactly is the open P2 separation core. It is the named `sorry`.

## 2. Setting and the table

All inputs are rational: masses `m_a > 0`, `G > 0`, positions `x_a`, velocities `v_a` in `Q^3`
(space; nothing planar is used). The start is **admissible** when all three gaps are at least the
hit distance `d > 0` (node A's floor); then every `r_ab > 0`, in particular the inner distance is
nonzero. Fix one far body `k`; the inner pair is `{i, j}`. Write

    Mp = m_i + m_j,  M = Mp + m_k,  n = m_i m_j / Mp,  f = m_k Mp / M
    K  = G Mp                                                          (all rational)
    q = x_j - x_i,  u = v_j - v_i
    Y = x_k - (m_i x_i + m_j x_j)/Mp,  V = v_k - (m_i v_i + m_j v_j)/Mp  (rational vectors)
    s_ab = |x_a - x_b|^2,  r_ab = sqrt(s_ab)                            (s_ab > 0 rational)

Then `x_k - x_i = Y + al q` and `x_k - x_j = Y - be q`, with `al = m_j/Mp`, `be = m_i/Mp`.
Swapping `i, j` sends `q, u -> -q, -u`; every square and dot product below is unchanged, so the
inner labelling is immaterial. The three choices of `k` permute the three gaps.

The three named scalars are

    E   = (n/2)|u|^2 + (f/2)|V|^2 - G( m_i m_j/r_ij + m_k m_i/r_ik + m_k m_j/r_jk )
    eps = |u|^2/2 - K/r_ij
    s   = q x u                                                         (inner specific spin)

and `s` is the vector that `p3-limit-binary-exists` calls `s`; the actual inner angular momentum
is `L_in = n s`. Field codes: **Q** rational, **L1** a linear radical sum, **T2** a depth-2
tower, **NONALG** a limit of the flow.

## 3. E is the centre-frame (pair) energy and a linear radical sum

The centre-frame kinetic energy of three bodies is the Jacobi sum. With `V_cm = 0`,

    sum_a m_a |v_a|^2 / 2 = (n/2)|u|^2 + (f/2)|V|^2
                          = sum_{a<b} m_a m_b |v_a - v_b|^2 / (2M),

the standard reduced-mass decomposition (the second form is the repo's pair form). The potential
is `G(m_i m_j/r_ij + m_k m_i/r_ik + m_k m_j/r_jk)`. Hence the displayed `E`. The program checks,
exactly and for all three far bodies, that the pair form and the centre-frame lab form both equal
the centre-frame lab energy `sum_a m_a |v_a - V_cm|^2/2 - sum_{a<b} G m_a m_b/r_ab` (360 cases;
`radical_sign` of each difference is zero).

Each `1/r_ab = r_ab/s_ab = (1/s_ab) sqrt(s_ab)` is a rational multiple of one square root. So

    E = T - (G m_i m_j/s_ij) sqrt(s_ij) - (G m_k m_i/s_ik) sqrt(s_ik)
          - (G m_k m_j/s_jk) sqrt(s_jk),   T rational,

a linear combination of `1, sqrt(s_ij), sqrt(s_ik), sqrt(s_jk)` with rational coefficients. It
lies in the multiquadratic field `Q(sqrt(s_ij), sqrt(s_ik), sqrt(s_jk))` (a3), of degree
`2^rank <= 8`. `E` is the same number for all three choices of `k`; only the split changes.

## 4. eps and the spin s

Divide `E_in = (n/2)|u|^2 - G m_i m_j/r_ij` by `n`:

    eps = |u|^2/2 - (G m_i m_j/n)/r_ij = |u|^2/2 - K/r_ij,

because `G m_i m_j/n = G Mp = K`. Program `the_orbital_energy_is_the_inner_energy_per_reduced_mass`
proves this symbolically for all positive masses. With `1/r_ij = (1/s_ij) sqrt(s_ij)`,

    eps = |u|^2/2 - (K/s_ij) sqrt(s_ij)  in  Q + Q sqrt(s_ij) = Q(r_ij).

The spin `s = q x u` is a rational vector. Its square is the rational Lagrange combination
`h^2 = |s|^2 = |q|^2 |u|^2 - (q.u)^2`; `L_in^2 = n^2 h^2` is rational. Program
`the_inner_spin_is_a_rational_vector` checks both exactly (360 cases).

The margin `u_E = E_in - E` drops the inner gap:

    u_E = -(f/2)|V|^2 + G m_k (m_i/r_ik + m_j/r_jk)   in  Q + Q r_ik + Q r_jk.

Program `the_margin_u_drops_the_inner_gap` checks the cancellation exactly (360 cases). This is
why the inner gap `r_ij` does not enter `u_E`, even though it enters `eps`.

## 5. The eps >= 0 branch is an explicit case list

Put `A = |u|^2 >= 0`, `s = s_ij > 0`, `r = sqrt(s) > 0`, `K > 0`. Then `eps = A/2 - K/r`.
Multiplying `eps >= 0` by `2r > 0` and using `A r >= 0`:

    eps >= 0  iff  A r >= 2K  iff  (A r)^2 >= (2K)^2  iff  A^2 s >= 4 K^2,

because both `A r` and `2K` are nonnegative, so squaring is an equivalence. The same line with
strict signs gives `eps > 0 iff A^2 s > 4K^2`, and `eps = 0 iff A^2 s = 4K^2` (for `A > 0`).
When `A = 0`, `eps = -K/r < 0` and `A^2 s = 0 < 4K^2`, consistently. This is a **radical-free
rational test**: `A^2 s - 4K^2` is a rational number.

The program proves the three equivalences **symbolically for all reals**: the theorems
`eps_ge_zero_is_the_rational_inequality`, `eps_gt_zero_is_the_rational_inequality`, and
`eps_zero_is_the_rational_equality` each prove forward and backward from `r > 0, r^2 = s,
A >= 0, K > 0`. The three rational tests are the trichotomy of `A^2 s - 4K^2`, hence disjoint
and exhaustive (`the_eps_cases_are_disjoint_and_exhaustive`, 360 cases). The rational test and
the exact `Q(r)` sign by `radical_sign` agree on all 360 cases
(`the_sign_of_eps_is_decided_by_radical_sign_and_by_the_rational_test`).

This closes the `eps >= 0` clause of residual f-foundations-r5: the `eps >= 0` branch is now
explicit cases and the sign of `eps` is a radical-free rational test (a5 left it to a single
`radical_sign` call). It is two explicit cases, `eps > 0` and `eps = 0`, each a rational
comparison, plus the bound case `eps < 0`. (a5's own gap 6a, the *periapse* test for `eps >= 0`,
is a separate matter, decided in [b4-a-admission-kepler-critical-speed](b4-a-admission-kepler-critical-speed.md)
section 3.)

## 6. The strict sign of E and eps is decided

`eps` lies in `Q + Q sqrt(s_ij)` and `E` lies in `Q(sqrt(s_ij), sqrt(s_ik), sqrt(s_jk))`. Both
are linear radical sums with rational coefficients. By a2, `radical_sign` decides the zero and
the sign of such a sum: it merges terms in the same rational square class and terminates with the
exact sign, once a1 holds. So

    E < 0, E = 0, E > 0   and   eps < 0, eps = 0, eps > 0

are each decided by a finite exact procedure on the rational start. This is exactly F1's demand:
"clear squares and group by square-free parts ... equality is decidable first, then rational
intervals settle either strict sign" (`LEAF_B.md`, D to Q). Here "rational intervals" is the
exact doubling bracket of `radical_sign`; no float is used.

`the_strict_energy_sign_is_decided` and `the_sign_of_the_critical_value_is_decided_by_radical_sign`
compare `radical_sign(E)` with the 60-digit Decimal value on all cases with `|E| > 1e-40`
(evidence for the representation; the decision for all inputs is a2's soundness, J3).

The depth-1 field `Q + Q sqrt(s)` is closed under the operations F1 forms:
`the_depth_one_field_is_closed_under_the_f1_operations` proves symbolically that the product of
two elements is again `(ac + bd s) + (ad + bc) sqrt(s)`, and that the inverse is the conjugate
over the norm (nonzero norm). So no sign test on an F1 scalar leaves the field.

## 7. The critical speed and the equality: a precise obstruction

This is the sharp form of the `v*` clause. It replaces the previous leaf's hand-waved
"impossibility" by an equivalence, and it turns the equality into a single comparison.

**Setup.** At an outward section state `R = |Y| = S` (`S` rational, `Y.Y = S^2 > 0`) the radial
speed is `Rdot = (Y.V)/R`, an element of `Q(sqrt(Y.Y))`. The critical speed `v*` of note 16 is the
unique speed, on the compact family, at which `R -> infinity` with `R' -> 0`. Put
`Delta = Rdot - v*` and `Sigma = {Delta = 0}`.

**(a) The equality forces `v*` to be a square root of a table rational.** Let
`rho = (Y.V)^2/(Y.Y)`. This is the rational `Rdot^2 = (Y.V)^2/(Y.Y)`, and it is a row of the F1
table (J1, section 3 of the total table). Program
`the_equality_forces_the_critical_speed_square_to_be_the_table_rational` proves symbolically, from
`r^2 = Y.Y`, `r > 0`, `v* = (Y.V) r/(Y.Y)`, that `v*^2 = rho`. Program
`equal_nonnegative_speeds_have_equal_squares_and_conversely` proves the converse: if `Rdot >= 0`,
`v* > 0` and `Rdot^2 = v*^2 = rho`, then `Rdot = v*`. Together:

    Rdot = v*   iff   v*^2 = rho,      rho = (Y.V)^2/(Y.Y) in Q.        (*)

`the_equality_of_the_critical_speed_is_a_rational_comparison_on_the_table` checks on >200 section
states that `rho` is a `Fraction` and that `(Y.V/Y.Y)^2 * Y.Y = rho`. So the equality is **the
single comparison of the computable real `v*^2` with the table's rational `rho`** — a van der
Hoeven zero test, not a finite algebraic identity on the start. Three consequences:

1. **Equality implies `v* = sqrt(rho)`**, algebraic of degree at most 2 over `Q` (root of
   `X^2 - rho`). So *a proof that `v*` is non-algebraic would REFUTE the equality.* That premise
   is unproved (section 0, item 1), so the equality stays open — but the lemma's "not algebraic"
   clause, if it held, would refute the very equality it was invoked to explain.
2. **The equality is not "decided by the table".** The table gives `Rdot` and `rho`; it gives
   nothing about `v*^2`. By (*) the equality is a comparison of a computable real with a rational,
   which is the shape a decidable equality if and only if a computable gap separates the two sides.
3. **Strict comparisons off the equality.** If `|Rdot - A| <= phi/3`, `|v* - B| <= phi/3` and
   `|Rdot - v*| >= phi` then `sign(A - B) = sign(Rdot - v*)`. Programs
   `the_separation_decides_the_strict_comparison` and `..._below` prove both directions
   symbolically. Hence the strict comparisons are decided whenever the separation `phi` is known;
   they are the previous leaf's positive result, kept.

**(b) The equality is the open P2 core, not an impossibility.** On the section the two strict
outcomes `U_+ = {Delta > 0}` (fast escape with speed to spare) and `U_- = {Delta < 0}` (turn) are
each **semi-decidable** (`Sigma^0_1`): both are witnessed in finite time by the open searches of
note 16 section 2 (J5). So `{Delta != 0} = U_+ union U_-` is open, `Sigma = {Delta = 0}` is its
closed boundary, and `Sigma` has empty interior (it is the graph of the `C^1` function `v*`).
Consequently **no open (finitely-witnessed) test accepts a point of `Sigma`**: at a P2 start
neither search ever halts. This is the no-open-certificate fact (s2-l6 Theorem R, read in
`CORE-c3-p2`).

Whether `Sigma` is nevertheless decidable is exactly the separation question. By Theorem L1
(JL): membership of a rational section state in `Sigma` is decidable iff a computable separation
`phi > 0` with `Delta != 0 => |Delta| >= phi` exists. A **table-only decider** of the equality
would be a Turing machine deciding `Sigma` from the rational start; by L1's direction `=>` it
would produce such a `phi`, i.e. it would settle the open P2 core. So:

> **The equality `Rdot = v*` is not an F1 computation** in the precise sense: a decision of it
> from the F1 table would settle the open P2 separation, and no open test ever certifies it. It
> is *not* shown impossible: if a computable separation exists, the equality is decidable (L1,
> direction `<=`), though not by the table alone but by the flow's enclosures.

**(c) A rigorous alternative where the comparison is decided.** Off the equality the comparison
is decided on an explicit Diophantine class. At a rational section state with outer speed
squared `w = Rdot^2 + |b|^2/S^2` rational, put `F = S w - 2 K_M` (`K_M = G M`). On a critical
shot `|F| <= C_F/S^2` with explicit `C_F` (Prop. W). Writing `2K_M = a2/b2`, `S = n/d`, `w = p/q`,
the integer `N = b2 n p - a2 d q` gives `F = N/(b2 d q)` and `|F| >= 1/(b2 d q)` when `N != 0`.
If `N != 0` and `S^2 > C_F b2 d q` then `Delta != 0`: the equality is **refuted** and the side is
found by the finite open witness. `b4-a-admission-kepler-critical-speed` (Theorem D, read) proves
this and gives a nonempty class (e.g. masses `1, 3, 2`, `S` an integer square: `2 K_M S = 12 S`
is never a rational square). This is the route that decides a class outright; its residual — the
square locus `N = 0` and later crossings — is again exactly the P2 core.

`CORE-c3-p2` section 4 records that no rational start has been shown to escape parabolically and
none has been excluded at the first section. This leaf does not change that.

## 8. What is proved, conditional, and not shown

**Proved by the program, exactly and (for the `eps` branch and the new algebraic identities)
symbolically for all reals:** the table identity `E = T - sum G m_a m_b/r_ab` in its Jacobi
radical form, against both the repo pair form and the centre-frame lab form, for all three far
bodies; the spin `s = q x u` rational with `h^2` rational; `E_in/n = eps`; the three `eps` cases
as a radical-free rational test, forward and backward; the depth-1 field closed under product and
inverse; the separation arithmetic both ways; `Rdot^2 = rho` rational; and the new reduction
`Rdot = v* iff v*^2 = rho`.

**Conditional on** (all named): J1 the centre-frame read of `energy`; J2 the textbook name of
`eps`; J3 the sign procedures a1/a2 (a1's own `sorry`, a2 on a1); J5 note 16 for `v*`; JL the
equivalence L1 of `c3-p2-s2-l1`; JS the P2 equality (the named `sorry`). The 9 theorems "resting
on assumptions" are the symbolic `given` theorems; their hypotheses are the stated real-variable
relations, not extra axioms.

**Not shown:** the equality `Rdot = v*` (the named `sorry`, the P2 core; it is *not* shown
impossible, and the table alone cannot decide it unless the P2 separation is settled); that `v*`
is non-algebraic (open; the lemma clause is corrected, and it would in fact refute the equality);
that the table alone decides the strict comparisons (corrected: they are semi-decidable, decided
given `phi` or on the Diophantine class); the wider S/R/M/P reader-set completeness (out of scope,
`b4-a-admission-kepler-total-table`). No float run is used for any claim.

**Corrected F1 statement (what this leaf proves).** The table `(E, eps, s)` is complete for F1:
it contains every scalar F1 reads, and the strict sign of the energy and of the inner orbital
energy at a rational admissible start is a finite exact algebraic decision (a2/J3). The `eps >= 0`
branch is an explicit disjoint exhaustive case list. The `v*` clause is corrected: the equality is
the open P2 separation core, a computable-real-vs-rational comparison `v*^2 = rho`, not an F1
computation and not a proven impossibility.

## 9. Run

    uv run chemlean three_bodies/leaves/b4-f-foundations-kepler-table-complete.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-f-foundations-kepler-table-complete.chem.py

The first reports `not finished (19 theorems; resting 1 on sorry, 9 on assumptions)` and exits 0.
The second lists exactly one `sorry`,
`the_critical_speed_equality_is_the_open_p2_separation_core`, with the text quoted in section 7.
The nine assumptions are the `given` hypotheses of the symbolic theorems. The program uses seeded
random rational data, so it is repeatable; `ruff check` and `ruff format --check` pass.
