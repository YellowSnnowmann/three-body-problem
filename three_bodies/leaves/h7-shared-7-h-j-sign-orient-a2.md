# h7-shared-7-h-j-sign-orient-a2: the ripple sign is fixed by the orientation and is a quarter-turn relabeling

Shared join **H-J-SIGN-ORIENT**, of type **J-source**. The source is
[r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) section 1 (the frame and the orientation
that fix `eps = -1`, and with it the sign `+` of the section ripple (3.2)/(5.1)). The consumer is
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
whose section 2 carries the sign and whose section 11 repeats the agreement of two routes. The
exact statement, as the task gives it:

    The torque route fixes the sign + of the cos 2 lam ripple by the orientation eps = -1;
    nothing depends on the sign because B carries both signs.

Program: [h7-shared-7-h-j-sign-orient-a2.chem.py](h7-shared-7-h-j-sign-orient-a2.chem.py).
`uv run chemlean` says `ok (15 theorems; resting 13 on assumptions)`; `--sorries` lists nothing;
`uv run ruff check` and `uv run ruff format --check` both pass.

**Status: proved; `strict_closed = false`.** The proof is complete for every case, with no
`sorry`, no open reduction and no missing case. It is not strictly closed because two read inputs
remain. (1) The prograde identification that selects `eps = -1` is the source's convention, read
through `r3-k4-cnew-section-shift` section 1, which in turn reads note 183; it is recorded here,
not re-derived. (2) The quarter-turn negation `cos(x + pi) = -cos x`, `sin(x + pi) = -sin x` is
the consumer's trig join J-TRIG; the sibling
[h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md) proves that cluster from power
series, but it is itself not strictly closed because the real-analysis base is unproved. This
file neither cites nor edits it and adds no new read join: the trig input is the consumer's
existing one. The two read inputs are exactly the ones the independent review of the prior
attempt recorded; what changes here is the route and the removal of that attempt's minor gaps.

This attempt is independent of, and different from,
[h6-shared-join-31-h-j-sign-orient](h6-shared-join-31-h-j-sign-orient.md), whose independent
review I read in the shared-join workflow journal. That review returned `sound` but
`strict_closed = false`, with three non-falsifying notes: (a) its region theorem checked only the
deterministic increments and omitted the consumer's residual; (b) its docstring claim "does not
rest on a read frame" was overstated; (c) its spin-alignment theorem checked only the sign
opposition of `eps` and the `k`-component, leaving the prograde premise (`k`-component `> 0`) as
the read convention. This file carries the residual explicitly in the region and saddle steps,
makes no claim about a "read frame", and states the prograde premise as a read convention. It
also removes a notation defect of the prior attempt: that file wrote `s` for the ripple sign,
while the consumer writes `s := X Y1` for its slow variable. Here the ripple sign is `kappa` and
the slow variable is `S = X Y1`.

## The shared statement

Write `lam` for the inner longitude, `n = 1 + O(p^2) > 0`, and let `eps in {+1, -1}` be its rate,
`dlam/dt = eps n`. Let `P0 = gamma p^6 W^3 > 0`, `c = sigma p > 0`, and
`K0 = (3/4) P0 c = (3 nu sqrt(K)/8) W^3 p^7` at `n = 1`.

**(S) The torque sign.** The source's frame gives `q x dq/dlam = i x g = -k`; the inner spin is
along `+k`, so the prograde orbit has `q x qdot` along `+k`; hence `eps = -1`. The zero-mean
primitive is `C_old - C_new = -(3 P0 c/(4 eps n)) cos 2 lam + (slow)`, so at the section

    C_old - C_new = +(3/4) P0 c cos 2 lam + O(p^8) = +K0 cos 2 lam + O(p^8).          (S)

Writing `kappa = -eps`, the coefficient is `kappa K0`, so `eps = -1` is exactly `kappa = +1`.

**(I) The inessentiality.** Let `kappa in {+1, -1}` be the sign of the ripple coefficient. The
consumer's per-circuit object is `J = kappa C0 B`, `C0 = (nu K/(4 pi gamma)) W^3 > 0`, and
`B(lam_0) = cos 2(lam_0 + A) - cos 2 lam_0`. Then for every `lam_0`

    B(lam_0 + pi/2) = -B(lam_0),     hence     J_{-kappa}(lam_0) = J_{+kappa}(lam_0 + pi/2).  (E)

Since `lam_0` is a free coordinate of the section at fixed slow data (the consumer's J-NFLAM),
changing `kappa` is exactly the relabeling `lam_0 -> lam_0 + pi/2`. Every consumer conclusion is
invariant, and only the displayed phase labels move.

## Adversarial counterexample search

Before proving, I looked for a consumer use that genuinely depends on `kappa`. The consumer's
uses, with the verdict:

| Consumer place | Sign-dependent? | Used as a conclusion? |
|---|---|---|
| (2.1) coefficient `+ (3 nu sqrt K/8) W^3 p^7 cos 2 lam` | yes: equals `kappa K0` | only to name the leading coefficient; the size is `K0` |
| Section 2 sentence "nothing below depends on it" | this is the claim under test | yes, and it is proved below |
| (3.1)-(3.2), `B(0) = cA - 1`, `B(pi/2) = 1 - cA` | **no**: `B` has no `kappa` | the values are J-TRIG; the conclusion is the sign structure |
| Section 3 part (i), `B` takes both signs iff `cA < 1` | **no** | yes; `J = kappa C0 B` then takes both signs for either `kappa` |
| Section 5 display `J(0) = -J0`, `J(pi/2) = +J0` | **yes**: labels swap | no: only the display; the conclusion is that both signs occur |
| Section 5 region `R_region = {J0 > M p + Lambda |S|}` | **no** | yes; proved for either `kappa` |
| Section 5 saddle `M p < 2 C0` | **no** | yes; proved for either `kappa` |
| Section 6 display at `lam_0 = 0`, `pi/2` | **yes**: labels swap | no: the conclusion is the oscillation size `2 A p^5` |
| Section 7 average `avg J = 0` | **no**: `kappa * 0 = 0` | yes |
| Section 8 telescoping and `O(p^5)` shift | **no**: `|kappa| = 1` | yes |
| Section 9 degenerate `A in pi Z`, `J = 0` | **no** | yes |
| Section 10 class-C consequences | **no**: sizes and intervals only | yes |
| Section 11 second route `{C,G} = (3/4) P0 c cos 2 lam` | agrees at `kappa = +1` | corroboration, not a premise |

Attempted counterexamples, and why each fails to break the exact statement:

* **C1. "At the fixed phase `lam_0 = 0` the value of `J` is negative."** This is genuinely
  sign-dependent: `J_{+1}(0) = C0(cA-1) < 0` but `J_{-1}(0) = -C0(cA-1) > 0` when `cA < 1`. The
  program checks both (`the_fixed_phase_labels_are_the_only_sign_dependent_items`). It is not a
  consumer conclusion: the consumer's (3.1)-(3.2) display exactly this labeling, and no later
  step uses which phase is the negative one. So the counterexample refutes a stronger reading
  ("every fixed-phase statement is sign-free") but not the exact statement.
* **C2. "The increment is negative at `lam_0 = 0`."** Same: the label is sign-dependent; the
  conclusion "the increment takes both signs at the same slow data" is not.
* **C3. A multi-circuit phase-locked statement.** A global flip `kappa -> -kappa` is a global
  shift `lam_0 -> lam_0 + pi/2` at every section. The slow trajectory is independent of `lam_0`
  (J-NFLAM), so the shift maps the whole orbit to another orbit with the same slow data. The
  telescoped shift is `kappa` times a `kappa`-independent ripple, and `|kappa| = 1`. No
  multi-circuit conclusion sees `kappa`.
* **C4. The region boundary.** `R_region` is defined by `J0 = C0(1-cA) > M p + Lambda|S|`, with
  no `kappa`. The pair of increments is negated and its two members exchanged; the set is
  unchanged.
* **C5. The degenerate locus.** `cA = 1` makes `B = 0` at both phases for either `kappa`, so
  `J = 0`. No sign dependence survives there.
* **C6. If the advance depended on `lam_0`.** Then (E) could fail, because shifting `lam_0`
  would also move `A`. This is not a counterexample to the join: `A` is independent of `lam_0`
  by the consumer's J-NFLAM, its own premise (its section 4, read from note 183 (1)). The file
  states this dependency; it does not assert J-NFLAM.
* **C7. The coefficient varying across a circuit.** `W = 1 + X > 0` is slow and positive, so the
  coefficient sign is the same `kappa` at both sections; its variation is inside the consumer's
  residual. This does not create a second sign.

No counterexample to the exact statement was found: every consumer conclusion is sign-free, and
the only sign-dependent items are fixed-phase labels that the consumer displays but never uses.

## The proof

### A. The torque sign, and what is read

The source's frame, from [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) section 1:

    k = l f + c m,  l^2 + c^2 = 1,  m unit,  g = m x f,  i = (m - c k)/l = -c f + l m,

with `(f, g, m)` orthonormal and right handed. In those coordinates
`k = (l, 0, c)`, `g = (0, 1, 0)`, `i = (-c, 0, l)`. That representation is read from the
source; this file does not re-derive that the frame is right handed and makes no sampled claim
about it.

For a general longitude `q = cos(lam) i + sin(lam) g`, `dq/dlam = -sin(lam) i + cos(lam) g`.
The program checks, inside those coordinates, with `co = cos(lam)`, `si = sin(lam)`,
`co^2 + si^2 = 1`, `l^2 + c^2 = 1`,

    q = (-co c, si, co l),   dq/dlam = (si c, co, -si l),
    q x dq/dlam = (-l, 0, -c) = -k.                                             (A1)

This is every longitude and every inclination, not a sample. Then
`q x qdot = (dlam/dt)(q x dq/dlam) = -(dlam/dt) k`, so the `k`-component of `q x qdot` is
`-eps n`. **Read convention:** the inner spin is along `+k` and the inner orbit is prograde, so
that component is positive; this selects `eps = -1`. The program checks only the algebra that
`eps` and the `k`-component have opposite signs, i.e. that `eps = +1` would put the orbital
angular momentum along `-k`; the prograde premise itself is the source's read convention, and is
not machine-checked. This is exactly the premise the prior review identified.

The source's zero-mean primitive at the section is, with `P0, c, n > 0`,

    C_old - C_new = -(3 P0 c/(4 eps n)) cos 2 lam + (slow).

This primitive is the source's S-torque/S-ripple input, inherited by the consumer through
S-SHIFT; this file uses it only to read off the sign relation and does not reprove it. For
either `eps`, put `kappa = -eps` and `K0 = 3 P0 c/(4 n) > 0`. The program checks, for both
`eps`, `kappa^2 = 1`, `K0 > 0`, and coefficient `= kappa K0`; so `eps = -1` is `kappa = +1` and
`eps = +1` is `kappa = -1`. It also checks the two signs directly:
`-(3 P0 c/(4 * -1 * n)) > 0` and `-(3 P0 c/(4 * 1 * n)) < 0`. With `n = 1`, `P0 = gamma p^6 W^3`,
`c = sigma p`, and `2 gamma sigma = nu sqrt(K)`, it checks
`(3/4) P0 c = (3 nu sqrt(K)/8) W^3 p^7`, the consumer's (2.1). So (S) is the source's (3.2)/(5.1),
with its sign fixed by the orientation and nothing else.

### B. The equivariance, for every phase

With `cA = cos 2A`, `sA = sin 2A`, `c0 = cos 2 lam_0`, `s0 = sin 2 lam_0`, the addition formula
gives

    B(lam_0) = (cA - 1) c0 - sA s0.

The quarter-turn shift `lam_0 -> lam_0 + pi/2` sends `(c0, s0) -> (-c0, -s0)` (the half-turn
negation of both cos and sin). The program checks the resulting identity for all `cA, sA, c0, s0`
with `cA^2 + sA^2 = 1`, `c0^2 + s0^2 = 1`:

    B(lam_0 + pi/2) = (cA - 1)(-c0) - sA(-s0) = -[(cA - 1)c0 - sA s0] = -B(lam_0).    (B1)

It also checks (B1) through `turn` at several exact rational phases and advances, and checks the
half-turn negation of cos and sin there. Then for `J_kappa = kappa C0 B`, with `C0 > 0`, the
program checks the identity that defines the whole argument:

    J_{-kappa}(lam_0) = -kappa C0 B(lam_0) = kappa C0 (-B(lam_0))
                      = kappa C0 B(lam_0 + pi/2) = J_{+kappa}(lam_0 + pi/2).            (B2)

Since `lam_0` is free at fixed slow data (J-NFLAM), (B2) is a relabeling of the section, not a
physical change. It holds for every `lam_0`, including all phases the consumer evaluates, and no
condition on `A` (in particular no `cA < 1`) is used.

### C. Every consumer conclusion, with the residual carried

At fixed slow data, the consumer's increment is

    D0 v_old(lam_0) = p^2 (Lambda S + J(lam_0)) + e(lam_0),     |e(lam_0)| <= M p^3,

with `S = X Y1`, `Lambda > 0`, and `J = kappa C0 B`. By (B2), the two sign choices give the same
function of `lam_0` up to the quarter-turn relabeling, and the uniform bound on `e` is invariant
under the relabeling. The program checks each consequence exactly.

1. **Two phases, opposite values (consumer part (i)).** With `B(0) = cA - 1` and
   `B(pi/2) = 1 - cA` (J-TRIG), the values `kappa C0(cA-1)` and `kappa C0(1-cA)` are negatives of
   each other, and their product is `-C0^2(cA-1)^2 < 0` when `cA < 1`, for either `kappa`. So J
   takes both signs for either sign of the coefficient.
2. **The region, residual included (consumer part (ii)); this fixes the prior review's point
   (a).** Put `J0 = C0(1-cA) > 0`. At `lam_0 = 0`, `J = -kappa J0`; at `lam_0 = pi/2`,
   `J = +kappa J0`. On `R_region`, `J0 > M p + Lambda|S|`, written as the two inequalities
   `J0 > Mp + Lambda S` and `J0 > Mp - Lambda S`; the residuals satisfy `|e_0|, |e_1| <= M p^3`.
   The program checks, for `kappa = +1`,

       p^2(Lambda S - J0) + e_0 <= p^2(Lambda S - J0 + M p) < 0,
       p^2(Lambda S + J0) + e_1 >= p^2(Lambda S + J0 - M p) > 0,

   and for `kappa = -1` the two are interchanged. The error is added, not omitted; the margin
   absorbs it because `p^2 * M p = M p^3`, and the error is sign-free.
3. **The quarter-turn saddle, residual included (consumer part (iii)).** At `cA = -1` the two
   values of `J` are `-2 kappa C0` and `+2 kappa C0`. With the combined error `d + e`,
   `|d + e| <= M p^3`, and `M p < 2 C0`, the program checks for `kappa = +1`

       d_0 - 2 C0 p^2 + e_0 <= -p^2(2 C0 - M p) < 0,
       d_1 + 2 C0 p^2 + e_1 >= +p^2(2 C0 - M p) > 0,

   and for `kappa = -1` the two are interchanged. No mass-ratio condition enters.
4. **The static oscillation (consumer part (iv)).** At a section
   `v_old - v* = kappa A p^5 cos 2 lam_0 + O(p^6)`, `A > 0`. At `lam_0 = 0` and `pi/2` the
   deterministic values are `kappa A p^5` and `-kappa A p^5`, the pair `{u, -u}` with
   `u = A p^5 > 0`. With error at most `M p^6` and `M p < A`, the phase carrying `+u` is at least
   `u - M p^6 > 0` and the one carrying `-u` at most `-u + M p^6 < 0`; their separation is
   `2A p^5 - 2M p^6 > 0`, independent of `kappa`. The program checks all four inequalities and
   `|kappa u| = u`, `(kappa u)(-kappa u) = -u^2`.
5. **The average (consumer section 7).** `avg_{lam_0} B = 0` is the consumer's H-J-AVG join, and
   `kappa C0 * 0 = 0` for either `kappa`. The average increment is `p^2 Lambda S + e_0` for either
   sign; the program checks `kappa C0 * 0 = 0` for both.
6. **The degenerate locus (consumer section 9).** At `cA = 1`, both `cA - 1` and `1 - cA` vanish,
   so `J = kappa C0 * 0 = 0` for either `kappa`; the increment is one-signed by the slow `S`.
   The program checks both products.
7. **Telescoping and the total shift (consumer part (v)).** The ripple at each section is
   `kappa` times a `kappa`-independent ripple; consecutive increments telescope to
   `kappa(delta_end - delta_start)`, and `|kappa x| = |x|`, `kappa^2 = 1`. The program checks the
   telescoping identity, `|kappa(d_1-d_0)| = |d_1-d_0|`, and the two-sided total-shift bound
   `|(kappa b - kappa a)/p^2| <= 2 K p^5` for `|a|, |b| <= K p^7`. The per-circuit `p^2 J` term
   cancels in the sum for either sign.

### D. What is genuinely sign-dependent

The only sign-dependent consumer items are the fixed-phase labels: which phase carries the
negative value. The program shows `J_{+1}(0) = C0(cA-1) < 0` and `J_{-1}(0) = -C0(cA-1) > 0` when
`cA < 1`, with product `-C0^2(cA-1)^2 < 0`. So a statement pinned to `lam_0 = 0` does depend on
`kappa`. The consumer displays such labels in (3.1)-(3.2), section 5, and section 6, but uses
none of them as a conclusion; the conclusions are the existence of both signs, the region, the
saddle crossing, the oscillation size, the average, and the telescoped bound, all sign-free. This
is precisely what the exact statement claims, and (B2) is why it is true for every phase at once.

## How the consumer's instance is covered

I read the consumer markdown in full and its program in full.

1. **Section 2, (2.1)-(2.3).** (2.1) is (S) with `kappa = +1`; (2.3) is the case `J = kappa C0 B`.
   The physical left-hand side is fixed by the dynamics; `kappa` enters only in how the ripple is
   named.
2. **Section 3, part (i).** `B`'s both-signs property is independent of `kappa`; multiplying by
   `kappa` negates and exchanges the two values.
3. **Section 5, parts (ii), (iii).** The region is step C2 with the residual carried; the saddle
   is step C3. The displayed assignment `J(0) = -J0`, `J(pi/2) = +J0` is the `kappa = +1`
   labeling; (B2) swaps it, and the conclusions are unchanged.
4. **Section 6, part (iv).** Step C4 gives the same size `2A p^5(1-o(1))` for either sign.
5. **Section 7 and section 8.** Steps C5 and C7; `avg B = 0` and the telescoping make the sign
   inert.
6. **Section 9 and section 10.** Step C6 for the degenerate locus; every class-C statement is a
   size or an interval, and section 10(d) itself says the sign structure of `J` never enters.
7. **Section 11.** The second, normal-form route gives `{C,G} = (3/4) P0 c cos 2 lam` at the
   section ([r3-k4-cnew-definition](r3-k4-cnew-definition.md) section 5), agreeing at
   `kappa = +1`. It is corroboration, not a premise: even a sign disagreement would leave every
   conclusion here unchanged.
8. **The consumer's program.** The orientation sign appears nowhere in it. Its `eps` is the
   residual error symbol, and its `s` is the slow variable `X Y1`. The sign-consequence theorems
   (`nondegenerate_advance_gives_both_signs_of_the_bracket`,
   `the_per_circuit_increment_of_v_old_takes_both_signs`,
   `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing`,
   `the_physical_v_at_a_section_is_not_a_function_of_the_slow_data`,
   `the_oscillation_of_v_old_at_fixed_slow_data_has_size_two_A_delta_p5`, the average theorem,
   the telescoping theorem and the total-shift theorem) each match one of steps C1-C7 and are
   already sign-free.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full** this pass, all sections, joins and checks. The relevant places are section 2
  (the sign sentence and (2.1)-(2.3)), section 3, section 5, section 6, sections 7-10, and
  section 11.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read in full** this pass, including the theorem docstrings at lines 104-330 and the
  `@main` report.
* [h6-shared-join-31-h-j-sign-orient.md](h6-shared-join-31-h-j-sign-orient.md) and its
  [program](h6-shared-join-31-h-j-sign-orient.chem.py): **read in full** this pass, and the
  independent review verdict recorded in the shared-join workflow journal (sound;
  `strict_closed = false`; notes (a), (b), (c) quoted above).
* [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md): **read** sections 1, 2, 3, 5 and 7,
  including the frame and orientation of section 1 and (3.1)-(3.4), (5.1), (6.1). Its five
  sorries S-torque, S-ripple, S-other, S-spin, S-cross are the source's, not this file's.
* [r3-k4-cnew-section-shift.chem.py](r3-k4-cnew-section-shift.chem.py): **read** the theorems
  `the_ripple_of_C_at_the_section_has_coefficient_three_quarters_P0_c` and
  `the_derivative_of_the_ripple_matches_the_torque_for_either_sign_of_eps`; the latter confirms
  that the integration by parts does not fix `eps`.
* [r3-k4-cnew-definition](r3-k4-cnew-definition.md): **read** section 5 for the second route's
  section value. The rest of that leaf is not a premise.
* [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md): **read** the head and status, to
  name the trig cluster as the consumer's read join and to record that its power-series proof is
  not strictly closed by the analysis base.
* [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md) and [H-CLOSURE](H-CLOSURE.md): **read**, for the
  strict-closure rule and for the fact that H-J-SIGN-ORIENT is not among the independently strict
  shared joins.
* chemlean's `docs/specs/language.md`: **read** before writing the program, for `turn`, exact
  rationals, `@theorem`, `@main`, and the float ban.
* Note 183 itself was **not read this pass**. The frame and orientation are quoted through the
  source leaf; nothing else here rests on it.

## Joins made by reading

* **The prograde convention.** The source's frame and the identification "inner spin along `+k`,
  orbit prograde" that selects `eps = -1`. Read from `r3-k4-cnew-section-shift` section 1, which
  reads note 183. Recorded once and shown inert: no consumer conclusion uses the value of
  `kappa`. This is the join being propagated; it is the first read input and the sole reason the
  sign itself is not proved here.
* **J-TRIG (the consumer's existing trig join).** The half-turn negation `cos(x+pi) = -cos x`,
  `sin(x+pi) = -sin x`, used to supply `B(lam_0+pi/2) = -B(lam_0)`. This file adds no new trig
  reading; the sibling h6-shared-join-30 proves the cluster from power series but is itself not
  strictly closed by the real-analysis base.
* **J-NFLAM (the consumer's premise).** The advance `A` and the slow data are independent of
  `lam_0`, so `lam_0` is a free phase. Used only to read (B2) as a relabeling of the same slow
  data; (B2) itself, as an identity in `lam_0`, does not need it.

No other join is made. `C1`-`C7` use only `C0 > 0`, `cA < 1`, `kappa^2 = 1`, `|kappa| = 1`, and
the stated inequalities.

## What is not claimed

* This file does not re-derive the source's convention from note 183. The prograde
  identification is a recorded reading; what is proved is the algebra from it and the
  inessentiality. Consequently `strict_closed = false`.
* The consumer's displayed phase assignments are **not** sign-free; they swap. Its conclusions
  are sign-free, and that is all this join claims.
* The consumer remains conditional on S-SHIFT, S-ROWS, J-NFLAM and J-KEPLER. This join removes
  only the sign as a dependency.
* The second route of section 11 is not reproved here and its own sorries are untouched.
* No second agent has rechecked this attempt; that recheck is owed by the tree.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-7-h-j-sign-orient-a2.chem.py
    # ok (15 theorems; resting 13 on assumptions), exit 0

    uv run chemlean --sorries three_bodies/leaves/h7-shared-7-h-j-sign-orient-a2.chem.py
    # ok (15 theorems; resting 13 on assumptions), exit 0; nothing listed

    uv run ruff check three_bodies/leaves/h7-shared-7-h-j-sign-orient-a2.chem.py
    # All checks passed!, exit 0

    uv run ruff format --check three_bodies/leaves/h7-shared-7-h-j-sign-orient-a2.chem.py
    # 1 file already formatted, exit 0

The thirteen "resting on assumptions" are the `with given` implications, each with an exact
`example` where the hypotheses might otherwise be vacuous; the two `turn` theorems rest on
nothing beyond their own exact numbers. The full pytest suite and `general_theorem.chem.py
--sorries` were not run: this leaf imports and edits nothing that either uses. Only the two owned
files were written; no other file was edited; nothing was committed.
