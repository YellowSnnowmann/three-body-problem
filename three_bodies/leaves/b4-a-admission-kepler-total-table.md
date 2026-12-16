# b4-a-admission-kepler-total-table: the total exact start table of node A

Serves node A (admission), residual **a-admission-r5** (the a5 Kepler table and the critical
speed). Kind: integration (tractability 4/5). Program:
[b4-a-admission-kepler-total-table.totum.py](b4-a-admission-kepler-total-table.totum.py)
(24 theorems; `--sorries` lists one, the v\* call).

**Status: proved-conditional.** Every scalar read by the four certificate families S, R, M, P
of the start is placed in a named algebraic field with an explicit sign routine; the
centre-of-mass reduction is proved complete; the degenerate branches (Y = 0, h2 = 0, eps = 0,
unbound, no-value) are decided; eps >= 0 is decided; and v\* is **not** a table entry but a call
to the global P2 decider. The leaf rests on the sign procedures a1/a2/a4 (the tower signs), on
the reader-set completeness join J4, and on the v\* call J5. It supersedes the reading of
[a5-kepler-state-table](a5-kepler-state-table.md), which left its list open and put v\* in the
table (its "category error", section 0).

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `what_could_be_kept_map.py`, functions `energy`, `_state`, `_row` (fields `pair energy`, `spin2`, `u`, `v`, `R`, `r`, `lean`) | read for those functions |
| [a5-kepler-state-table.md](a5-kepler-state-table.md) and its `.totum.py` | read in full |
| [CORE-c3-p2.md](CORE-c3-p2.md) (core c3, the P2 equality core) | read in full |
| [b4-a-admission-global-p2-separation.totum.py](b4-a-admission-global-p2-separation.totum.py) (the global P2 decider) | read the program |
| `LEAF_B.md`, rows A, S1, S2, R, M0-M2, P1-P3 | read |
| [b_radical_sign.py](../b_radical_sign.py) (`radical_sign`), [a2-radical-sign-sound.md](a2-radical-sign-sound.md), [a4-sign-tower.md](a4-sign-tower.md) | read as files; not re-proved |
| [t2-finite-checkability-of-witnesses.md](t2-finite-checkability-of-witnesses.md) (head), [r2-g9-t3-effective-thresholds.md](r2-g9-t3-effective-thresholds.md) (section 1) | read in part |
| [leaves/README.md](README.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) | read |
| note 16 (`notes/16-b-radial-graph.md`), GMPS, BFM, McGehee, Pila-Wilkie | **quoted only, not read.** Nothing here rests on them; v\* is left to the P2 decider under a named `sorry`. |
| `b_anypair*`, `negative_energy_tree.totum.py`, `the_end_state.totum.py` | **not read** for this leaf. |

Joins no program checks:

* **J1.** Centre-frame energy. `what_could_be_kept_map.energy` uses the centre frame; the program
  checks the Jacobi algebra for all masses and all states
  (`the_kinetic_energy_splits`, `the_angular_momentum_splits`). That this is the energy the repo
  means is the read of `energy` and `_state`.
* **J2.** Kepler facts: eps = |u|^2/2 - K/r; the apsides solve 2 eps rho^2 + 2 K rho - h^2 = 0;
  e is the length of the Laplace-Runge-Lenz vector. Textbook, not looked up.
* **J3.** The sign procedures a1 (sqrt independence), a2 (linear radical sign), a4 (tower sign).
  Used as stated in their files; never re-proved here. This is where a9 of a5 sat.
* **J4.** The reader set. Nodes S, R, M, P are the four certificate families of `LEAF_B.md` (S1/S2
  floor, R return, M0-M2 margin, P1-P3 parabolic). The scalar list of section 4 is the union of the
  scalars their statements and the row of `what_could_be_kept_map.py` name. That the union is
  complete is a **hand join** (section 5), not proved by program.
* **J5.** The critical speed v\* is the limit of the flow of note 16; its value is decided by the
  global P2 decider, not by this table. Named `sorry` in the program.

## 1. Setup, for one choice of far body k, inner pair {i, j}

All inputs are rational: masses m, G, positions x, velocities v in Q^3 (three dimensions, nothing
planar is used). Write

    Mp = m_i + m_j,  M = Mp + m_k,  n = m_i m_j / Mp,  f = m_k Mp / M   (rational)
    al = m_j / Mp,   be = m_i / Mp,  K = G Mp                            (rational)
    q = x_j - x_i,   u = v_j - v_i                                      (rational vectors)
    Y = x_k - (m_i x_i + m_j x_j)/Mp,  V = v_k - (m_i v_i + m_j v_j)/Mp  (rational vectors)

Swapping i and j sends q to -q and u to -u; every square and every dot product of q with u below
is unchanged. So the labelling of the inner pair is immaterial. The three choices of k permute the
three gaps.

## 2. The centre-of-mass reduction is complete

The certificates are stated in the centre frame (E is centre-frame energy; the input velocities
need not sum to zero momentum). The reduction `(x, v) -> (X, V_cm, q, u, Y, V)` must lose
nothing. The program checks, for all masses and all states:

* `the_jacobi_state_reproduces_the_lab_state` (componentwise): the inverse map
  x_i = X - (m_k/M) Y - (m_j/Mp) q, x_j = X - (m_k/M) Y + (m_i/Mp) q, x_k = X + (Mp/M) Y
  returns the lab positions. So the map is a bijection, and the centre of mass at rest
  (V_cm = 0) is no loss.
* `the_three_gaps_read_only_q_and_Y`: r_ij^2 = |q|^2, r_ik^2 = |Y + al q|^2,
  r_jk^2 = |Y - be q|^2. So the potential, and hence E, is a function of the Jacobi state.
* `the_kinetic_energy_splits`: with V_cm = 0, sum m_a |v_a|^2/2 = (n/2)|u|^2 + (f/2)|V|^2.
* `the_angular_momentum_splits`: sum m_a (x_a - X) x (v_a - V_cm) = n (q x u) + f (Y x V).

Together: **every lab scalar the certificates read is a function of the Jacobi state (q, u, Y, V)
and the rational masses**, and the Jacobi state is a bijection with the lab state at rest. This
closes a5's fault 1 (it asserted the centre frame but never proved the reduction complete).

## 3. eps >= 0 is decided

Per unit reduced mass, eps = |u|^2/2 - K/r, r = |q|. It is an element of Q(r): a depth-1 linear
radical sum. Its sign is decided by the linear-radical sign (a2/J3). The program also checks the
**no-squaring** rational form: with r > 0, r^2 = s, |u|^2 >= 0, K > 0,

    eps >= 0   iff   |u|^2 r >= 2K   iff   (|u|^2)^2 s >= 4 K^2

(`eps_sign_forwards`, `eps_sign_backwards`). So the bound branch (eps < 0) and the unbound branch
(eps >= 0) are both exact; nothing is left to an interval routine. This closes a5's review gap 6a.

## 4. The total table

Field codes: **Q** rational; **L1** depth-1 linear radical sum (a2) in Q(r) or Q(\|Y\|); **T2**
depth-2 tower (a4); **NONALG** a limit of the flow, decided by the global P2 decider.
"readers" names the certificate families that read the scalar.

| Scalar | Exact formula | Field | Routine | readers |
| --- | --- | --- | --- | --- |
| r_ij^2, r_ik^2, r_jk^2 | section 1 | Q | rational | S M |
| floor r_ab^2 >= d^2 | rational compare | Q | rational (section 6 of a5) | S |
| Jacobi dots q.q, q.u, u.u, Y.Y, Y.V, V.V, q.Y, q.V, u.Y, u.V | section 1 | Q | rational | R M P |
| h2 = \|q x u\|^2 | (q.q)(u.u) - (q.u)^2 | Q | rational (Lagrange identity) | M P |
| L_in^2 = n^2 h2 | n^2 h2 | Q | rational | M P |
| L = n (q x u) + f (Y x V) | section 2 | Q (vector) | rational | M |
| h_out^2 = \|Y x V\|^2 | (Y.Y)(V.V) - (Y.V)^2 | Q | rational | R M |
| T = (n/2)u.u + (f/2)V.V | section 2 | Q | rational | R M P |
| sign Rdot | sign(Y.V), needs Y.Y > 0 | Q | rational sign | R P |
| Rdot | (Y.V) sqrt(Y.Y)/(Y.Y) | Q(\|Y\|) | radical_sign (a2) | R P |
| Rdot^2 | (Y.V)^2/(Y.Y) | Q | rational | R P |
| E_in = (n/2)u.u - G m_i m_j/r | linear in 1, r | Q + Q r | radical_sign (a2) | R M P |
| E = T - sum G m_a m_b/r_ab | linear in 1, r, r_ik, r_jk | Q + Q r + Q r_ik + Q r_jk | radical_sign (a2) | R M P |
| u = E_in - E | -(f/2)V.V + G m_k(m_i/r_ik + m_j/r_jk) | Q + Q r_ik + Q r_jk | radical_sign (a2) | R M P |
| w = -E | -E | L1 | radical_sign (a2) | R M P |
| u_norm = u/w | (E_in - E)/w, w != 0 | L1 | compare as linear (a2) | M |
| v_norm = 2 w L_in^2/(n(G m_i m_j)^2) - 1 | section 4 of a5 | L1 | radical_sign (a2) | M |
| eps = u.u/2 - K/r | section 3 | Q(r) | radical_sign (a2) | R M P |
| e^2 = 1 + 2 eps h2/K^2 | linear in 1, r | Q(r) | radical_sign (a2) | R P |
| a = -K/(2 eps), eps != 0 | Q(r) field inverse | Q(r) | radical_sign (a2) | R P |
| e = sqrt(e^2), e^2 >= 0 | one nested root | Q(r)(e) | tower sign (a4/J3) | R P |
| periapse = a(1 - e) | depth 2 | T2 | tower sign (a4/J3) | R P |
| apoapse = a(1 + e) | depth 2 | T2 | tower sign (a4/J3) | R P |
| periapse floor test | section 6 reduction | L1 | radical_sign (a2) | R P |
| v\* critical speed | not a start scalar | NONALG | global P2 decider (J5) | R P |

No transcendental quantity appears at t = 0. The only non-algebraic branch is v\*. The table is
closed under the operations the readers use (sum, product, quotient in a field, and one square
root of a proven non-negative element): Q + Q, Q*Q, Q/Q stay in Q; Q*sqrt lands in L1; L1 + L1,
L1*L1, L1/L1 stay in L1 (the field inverse of Q(r) is the conjugate; a4 handles the quotient
value only for `u_norm`, whose tests never need it); sqrt(L1 >= 0) lands in T2.

## 5. The completeness scan: no reader is omitted

The four certificate families are the node rows of `LEAF_B.md`:

* **S** (S1/S2, the distance floor): reads the three squared gaps and the floor test r_ab^2 >= d^2.
* **R** (return, exclude a last outward leg): reads q, u, Y, V, R = |Y|, Rdot and its sign, the
  total spin L, E, u = E_in - E, eps, e^2, a, the apsides.
* **M** (M0-M2, a common turn margin): reads u = E_pair - E (normalised), the pair spin (v_norm),
  h2, L_in^2, R.
* **P** (P1-P3, parabolic escape): reads Rdot, eps, e^2, the apsides, and compares Rdot with v\*.

The program `every_reader_is_covered_by_the_table` checks the finite bookkeeping: every family
S, R, M, P appears in the table's reader column and every row carries a valid field code. A family
with no scalar, or a scalar with no family, fails the check. `the_reader_scalar_set_is_finite_and_closed`
checks finiteness, no repeated name, and that exactly one row is NONALG.

**What the scan is and is not.** It is a finite check of the bookkeeping. The assignment of each
scalar to a family is the hand join J4, read off the node statements of `LEAF_B.md` and the row of
`what_could_be_kept_map.py`; a program cannot read a prose node statement. If a node statement is
later found to read a further scalar, it is added and put in a field by the same method (the table
is closed under the operations above, so this is mechanical). a5 left exactly this gap open
("not shown that the list is the complete reading of S, R, M, P"); here the reading is exhibited.

## 6. The branch decisions

The program decides every degenerate branch explicitly:

| Branch | Test | Value |
| --- | --- | --- |
| **Y = 0** | Y.Y = 0 (rational) | R = 0, Rdot undefined: **no far body**. All of S, R, M, P must return "no far body", not a number. This is a5's fault 2, now explicit. |
| **h2 = 0** | h2 = 0 (rational) | q and u parallel; e^2 = 1 (radial/collision orbit); apsis equation rho(2 eps rho + 2K) = 0, roots 0 and -K/eps. |
| **eps = 0** | eps = 0 (linear-radical) | a = -K/(2 eps) undefined; the apsis equation is the line 2 K rho - h^2 = 0; periapse = h^2/(2K); floor test h^2 >= 2 K d (rational). |
| **eps > 0** | eps > 0 (linear-radical) | Unbound: a < 0, no apoapse, one positive periapse rho_+; floor "periapse >= d" is q(d) <= 0 in Q(r). |
| **eps < 0** | eps < 0 (linear-radical) | Bound: two apsides rho_- <= rho_+, vertex a; floor "periapse >= d" is d <= a and q(d) <= 0 (a5 section 6). |
| **no-value** | any of the above undefined branches | A branch is entered whose value-field is undefined; the certificate reports no value, not a number. |

`the_degenerate_branches_form_a_finite_partition` checks the partition: (Y.Y = 0 or Y.Y > 0) x
(h2 = 0 or h2 > 0) x (eps < 0 or eps = 0 or eps > 0) is 2 x 2 x 3 = 12 cells, exhaustive and
disjoint.

## 7. v\* is a call to the global P2 decider, not a table entry

a5 put v\* in the same table as the algebraic scalars. That is the category error: v\* is the
critical outward speed of note 16, defined as a limit of the flow on the compact family, not a
scalar of the start and not shown algebraic. Here the start table supplies exactly Rdot (section 4)
and **nothing else**: the test "Rdot = v\*" is a call to the global P2 decider
[b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.totum.py), which shows the
equality is a separation problem on the section, decidable iff a computable separation phi exists,
and never decided by an open (interval) test. This is the named `sorry` of the program.

**v\* is the only non-finite-algebraic branch.** Every other row of section 4 lies in a
multiquadratic field Q(r_1, ..., r_m) of finite degree (at most 8), checked row by row:
`the_reader_scalar_set_is_finite_and_closed` verifies that exactly one row has code NONALG. The
rows with code T2 (e, the two apsides) are finite towers (a4/J3), not limits; every Q and L1 row
is a finite radical sum (a2/J3). So the table separates the ordinary algebraic elements from the
one infinite-time critical speed, without dropping v\*.

## 8. What is proved, conditional, and not shown

**Proved by the program (exact, no float):** the Jacobi map is a bijection and every lab scalar is
a function of it; the kinetic-energy and angular-momentum splits; the three gaps read only q, Y;
the cross-square/Lagrange identity; the floor test forwards and backwards; Rdot^2 rational; u has
no inner distance; the e^2 ingredients; eps >= 0 forwarded and backward; the five branch decisions
and the 12-cell partition; the reader-table finiteness, closure and coverage.

**Conditional on** (all named): J1 the read of `energy`/`_state`; J2 the Kepler facts (textbook);
J3 the sign procedures a1/a2/a4 (the tower induction is a `sorry` in a4, not re-proved here);
J4 the reader-set completeness (hand join, section 5); J5 the v\* call to the global P2 decider.

**Not shown:** that the node statements of `LEAF_B.md` read no scalar beyond the list (J4 is read,
not proved); the value of v\* (J5); that v\* is irrational or transcendental (only that it is not
an entry of this finite-algebraic table; the P2 decider is where its equality is settled). No float
run is used anywhere.

## 9. Run

    uv run totum three_bodies/leaves/b4-a-admission-kepler-total-table.totum.py
    uv run totum --sorries three_bodies/leaves/b4-a-admission-kepler-total-table.totum.py

The first reports 24 theorems; the second lists the one `sorry`, the v\* call. No other step is
open, but most theorems rest on the given hypotheses of J1-J4 (the report says "resting 17 on
assumptions"), which are the domain and algebra hypotheses of the checks, not extra axioms.
