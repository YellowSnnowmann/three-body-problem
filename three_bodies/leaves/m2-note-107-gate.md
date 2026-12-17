# Note 107 sections 1 and 2 for every state

Program: [m2-note-107-gate.totum.py](m2-note-107-gate.totum.py) (48 theorems, no `sorry`, 41
resting on `given` assumptions). Written 2026-12-17 from round 2's scratch program (its sections A
to C, reused) and note 107 (read in full). It serves the M2 leaves `m2-gate-exact-decision`,
`m2-band-transfer`, `m2-frozen-reduces-to-M1` and the S2 leaf `s2-switch-certificate-carry`,
which call its last four theorems of section D.

## What it shows

G = 1, masses mi, mj, mk > 0, the state in Jacobi arrows q = xk - xj, Y = xi - (mj xj + mk xk)/m
and their velocities, in space. Notation as in note 107: A = mj mk, B = mi m, n = A/m, f = B/M,
K = 2 W M |L|^2, p = min(rij, rik), y = rjk/p, F(s) = (A/s + B)^2 (A s^2 + B h^2). With
0 < t < 1, h >= 1, W > 0, the band max(rij, rik) <= h p, and K > F(t), K > F(1 + h):

1. `the_gate_excludes_the_band`: y < t.
2. `the_gap_is_at_most_G0`: K > B^2 D and l W (K - B^2 D) <= A K, that is l <= G0.
3. `the_gate_binds_the_third_pair`: (1 - y) E_jk <= -eta W, with z = min(t, M/(2 mi)),
   C = B h^2 + n (M z - mi z^2), eta = 1 - (A + B)^2 C / K. So E_jk <= -eta W / (1 - y).
4. `with_eta_above_zero_the_third_pair_is_bound`: if also eta > 0, E_jk < -eta W.

These are note 107's statements, with `<=` where the note has `<=`.

## How

- Section B, in numbers: 4 T W <= U^2, Sundman, the band bounds J <= B h^2 p^2 + A l^2 and
  U <= B/p + A/l give K <= F(y); F is convex (an exact chord identity), so F < K on [t, 1 + h];
  the gap bound minimises over 1/p; the binding bound charges only y T1 to the spin.
- Section C: Cauchy's inequality for the two spins with a weight w, and the triangle with named
  sizes.
- Section D, every state: Sundman |L|^2 <= 2 T I (weight 1), the weighted bound with w = y,
  M I = J (the pair sum), l <= rij + rik <= (1 + h) p, T1, T2 >= 0, M X = J + M n l (p - l).
- Section E: in the centre frame the arrows give the bodies' L, 2 T and I, and the sides.

## Joins by reading

- J1. The theorems of section D are about note 107's state: the arrows are the Jacobi arrows of
  the centre frame (section E checks T, L, I and the sides for every such state).
- J2. Unknowns fixed by an equation: the sides (m^2 rij^2 = |m Y + mk q|^2, ...), T1, T2, T, L2,
  I, U, W, X, the weight w (w p = l), p = min(rij, rik) (p <= rij, p <= rik,
  (rij - p)(rik - p) = 0) and z = min(t, M/(2 mi)) (z <= t, 2 mi z <= M,
  (t - z)(M - 2 mi z) = 0). Each has one value.
- J3. Each claim of section D's last four theorems is a conjunction of checked theorems: a section B
  theorem about numbers, the section D theorems that show its givens that are not hypotheses of
  note 107, and three small lemmas with unknowns of their own. That the section B theorem then
  holds at the state is modus ponens, by reading; for the three lemmas, after putting the state's
  values in (y = l/p, Q = (A + B)^2 C, E = T1 - A/l). A version of claim 1 with this step
  checked inside one `show` passed totum 0.6.0 but took about three minutes, so it is not kept.

## Check

`totum --sorries m2-note-107-gate.totum.py`: `ok (48 theorems; resting 41 on assumptions)`, about
80 s on the shared machine. The slowest theorem is `the_gate_binds_the_third_pair_in_numbers`
(about 25 s).
