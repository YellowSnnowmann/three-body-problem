# h16-action-coordinate-identity: tie the action t to the physical binding

Leaf of H1 in [LEAF_B.md](../../LEAF_B.md), kind reduction. It makes precise
the last display of [note 184](../notes/184-b-polar-band.md), section 1.

**Verdict: proved-conditional (after review fixes).** Every step after the black boxes is shown.
The black boxes are the error estimates of H21 (note 183, section 1), which
the repo marks as hand. Nothing here checks them. Since 2026-12-17 the program
does not name them as a sorry of its own: it calls the theorems of the two
H21 leaves, which state them and rest on their own named sorries. One wording in note 184
needs a correction (section 5). The statement is otherwise true.

## Joins made by reading (no program checks these)

- **J1 (H21 black box).** For every fixed n, on the wider band
  `d/2 <= f <= 12d`, f the physical variable (taken inside a domain on which note 183 (1) holds,
  after shrinking, see section 5), there is a rotation-equivariant canonical
  change, O(p^6) in the inner variables and O(p^7) in the scaled outer
  variables, with derivative estimates, after which

      E = -1/(2 I^2) + rho B - <Psi> + p^12 D + R_n,     R_n = O(p^n).   (1)

  Here I, B, Psi are the transformed variables. The remainder R_n is
  O(p^n) together with its first derivative. D and <Psi> do not depend on the
  inner mean longitude lambda. This is note 183 (1) as written, not rechecked.
  Since 2026-12-17 the program takes it from the H21 leaves
  ([h21-equivariant-normal-form](h21-equivariant-normal-form.md) and
  [h21-return-map-differentiated](h21-return-map-differentiated.md)), which
  state (1) on any compact band 0 < b0 <= -B/p^2 <= b1 < K/2 of note 183,
  with constants that depend on the band. Read: [d/4, 24d] is such a band,
  b0 = d/(4 rho), b1 = 24d/rho < K/2 for 48d < rho K (checked:
  `the_wider_band_is_a_band_of_note_183`), so the constants depend on d,
  as the O_d of (A) allows. This answers the "Unknown" of section 5, item 2.
- **J2 (tide).** Psi = O(p^6) on the band. Note 184 section 1 says so. It is
  the quadrupole size q^2/R^3 with R of order p^-2. Not rechecked.
- **J3 (Hamilton equations).** I is conjugate to lambda, up to a fixed
  positive mass factor m0. So dI/dt = -(1/m0) dE/d lambda. The units of note
  95 are assumed to give this. Not rechecked.
- **J4 (period).** One outer revolution takes O(p^-3) physical time on the
  band (note 183 section 1). Not rechecked.
- **J5 (domain).** While f = -rho B_phys/p^2 lies in [d,6d] the orbit stays
  in the domain of the change, and t is continuous along it. Hand.
- **J6 (Lipschitz).** On the band the scaled outer energy B_s = B/p^2 has
  bounded gradient in scaled outer variables. This holds since -rho B_s >= d/2
  keeps the scaled radius bounded (note 184 section 1) and bounded away from 0.

## Sources

- Note 183 section 1 and note 184 section 1: read, in this worktree.
- Notes 95 for the definitions of B and Psi: read (lines 36 to 60).
- No outside source. Nothing quoted. No paper rests on this leaf.

## 1. Statement

Write f = -rho B_phys/p^2, with B_phys = |V|^2/2 - K/R of note 95, evaluated
at the physical point. Write t = (I-1)/p^2 with I the transformed action of
(1). Fix d > 0 small and take p small for that d. Then, uniformly on the wider
band,

    (A)  f = t - (E+1/2)/p^2 + O_d(p^2).

Let Z = (E+1/2)/p^2 (a constant of motion). Then:

    (B)  If |Z| <= d/4 and f traverses [d,6d] from above, then t traverses
         [2d,5d] from above, and stays in [d/2, 13d/2] meanwhile.
    (C)  For every fixed N, there is n such that t changes by O_d(p^N) over
         one outer revolution, or any part of one.

(A) is the displayed identity. (B) is its use in H3 and H4. (C) is the last
sentence of note 184 section 1.

## 2. Proof of (A)

Let x = p^2 t, so I = 1 + x. The band of J1 is a band of the physical
variable f, not of t. Defining it by t would be circular, since (B) uses (A)
to place t in the band. A priori, note 183 section 1 gives I = 1 + O(p^2) on
the f-band, and the transformed I differs by O(p^6), so |x| <= C_d p^2 with
no sign assumed. (A) is proved from that bound alone.

**Expansion of the Kepler term.** For x >= 0, and then for -1/2 <= x <= 0,

    (1+x)^2 (1-2x)      = 1 - 3x^2 - 2x^3          <= 1,
    (1+x)^2 (1-2x+3x^2) = 1 + 4x^3 + 3x^4          >= 1.

So 1-2x <= I^-2 <= 1-2x+3x^2 and

    -1/(2 I^2) = -1/2 + x + e1,        -3x^2/2 <= e1 <= 0.

Both product identities are checked in the chem file. For -1/2 <= x <= 0
the lower side holds as well (it needs only x >= -3/2) and
(1+x)^2 (1-2x+12x^2) = 1 + x^2 (9+22x+12x^2) >= 1, so 1-2x <= I^-2 <=
1-2x+12x^2 and |e1| <= 6x^2. Both facts are checked in the chem file. In all
cases |e1| <= 6 x^2 <= 6 C_d^2 p^4 = O_d(p^4).

**Solve (1) for B.** Move terms:

    rho B = E + 1/(2 I^2) + <Psi> - p^12 D - R_n
          = (E + 1/2) - x - e1 + <Psi> - p^12 D - R_n.

Here x = p^2 t. Divide by p^2 and change sign:

    -rho B/p^2 = t - Z + e1/p^2 - <Psi>/p^2 + p^10 D + R_n/p^2.

The error terms are:

| term              | size            | reason                          |
|-------------------|-----------------|---------------------------------|
| e1/p^2            | O_d(p^2)        | above                           |
| <Psi>/p^2         | O(p^4)          | J2 and 0 < p <= 1               |
| p^10 D            | O(p^10)         | D bounded on the band (J1)      |
| R_n/p^2           | O(p^(n-2))      | n >= 4 gives at most p^2        |

So with the transformed B the error is O_d(p^2). The largest term is e1/p^2.

**From transformed B to physical B.** B = p^2 B_s and the change moves the
scaled outer variables by O(p^7) (J1). By J6, |B_s' - B_s| <= Lip p^7. So

    |B'-B_phys|/p^2 = O(p^7).

Hence (A), with error O_d(p^2). The scalar steps are in the chem file
(`tide_over_p_squared_is_p_fourth`, `outer_shift_gives_p_seventh`).

**What the note asks and what is needed.** Note 184 says "O_d(p^6) change in
the inner entries". Only an O(p^4) move of B_phys is needed, since it is
divided by p^2 and the target is O(p^2). The stated O(p^7) in scaled outer
variables gives O(p^9) in B, so there is room to spare. The silent step the
task flags is true, and it needs only J1 and J6.

## 3. Proof of (B)

Let f at the start of the traverse be 6d and at the end be d, and
d <= f <= 6d between. The point is in the f-band of J1, so (A) applies
there, and t = f + Z + e with |e| = O_d(p^2). Assume
|Z| <= d/4 and take p so small that |e| <= d/4. Then |t - f| <= d/2, and:

- at the start, t >= 6d - d/2 > 5d;
- at the end, t <= d + d/2 < 2d;
- between, d/2 <= t <= 13d/2, inside the wider band [d/2,12d].

Since t is continuous along the orbit (J5) the intermediate value theorem
gives a sub-interval where t goes from above 5d to below 2d. Take the last
time before the end with t >= 5d and the first time after it with t <= 2d.
This is a traverse of [2d,5d]. The arithmetic is in the chem file
(`top_endpoint_lands_above_five_d`, `bottom_endpoint_lands_below_two_d`).

**On the hypothesis on Z.** In the contradiction sequence of note 184
section 1 we have E+1/2 = o(p^2), so Z -> 0, and |Z| <= d/4 holds for n large
at each fixed d. In the H1 statement as quantified, eta is fixed before d, so
one needs eta <= d/4. Take d <= b0/7 and use the contradiction sequence, as h15
does. Any split of the total offset d/2 between Z and e works. A hypothesis
|Z| <= d/2 alone does not suffice: with e added the total offset exceeds d/2
and t could leave [d/2,13d/2] (found in review; the statement (B) said d/2
and is corrected to d/4).

Note also that Z is a constant of motion. So t - f is constant up to
O_d(p^2). The shift of the band is rigid, not only bounded.

## 4. Proof of (C)

By J1 the only part of (1) that depends on lambda is R_n. By J3,

    dI/dt = -(1/m0) dR_n/d lambda = O(p^n)

(the derivative estimate in J1). By J4 one outer revolution takes time
O(p^-3). So over one revolution, or part of one,

    |Delta I| <= C p^n p^-3,      |Delta t| = |Delta I|/p^2 <= C p^(n-5).

Choose n = N + 5. The order n is fixed once, for the whole traverse, since the
change of (1) is built once for the band. Then |Delta t| = O_d(p^N). The
exponent count is in the chem file (`drift_per_revolution_exponent`).

Two remarks.

- The terms p^12 D, B and <Psi> do not change I at all, since each is
  independent of lambda. This is why a bound on R_n alone gives the drift.
- The constant in O_d depends on d and on n. For the traverse of arbitrary
  length one counts revolutions, and the number of revolutions is not bounded.
  The claim (C) is per revolution. A total drift over many revolutions is
  not covered. Note 184 section 1 says "per revolution or part of one", so it
  claims no more. But H4 must not read (C) as a total.

## 5. Corrections to note 184 and open points

1. **t is the transformed action.** The identity (A) holds with I from (1).
   The physical I = sqrt(a) differs from it by O(p^6), so physical t differs
   by O(p^4). This changes nothing in (A) since O(p^4) <= O(p^2). Note 184
   does not say which I. It should say transformed.
2. **The domain.** Note 183 says the estimates hold "on a smaller domain".
   The identity needs them on [d/2,12d] together with derivative estimates.
   So construct (1) on a domain strictly larger, for example [d/4,24d], and
   quote the result on [d/2,12d]. This is a hand join (J1). If H21 only
   gives (1) on a band of fixed size independent of d, nothing changes since
   d is small, but the band should then contain [d/2,12d] for each d in the
   diagonal sequence. Answered since 2026-12-17: H21 holds on any compact band (J1).
3. **"O_d(p^6)".** The O(p^6) move is of the inner variables, and the
   effect on B_phys is O(p^9). The note's text is true but not sharp.
4. **Smallness of d.** Note 183 needs -B/p^2 <= b1 < K/2, and f = -rho B/p^2,
   so the band top must satisfy 24d/rho < K/2 for [d/4,24d]. Note 184 states
   only 12d < rho K, which is not enough. Take d < rho K/48. Also the lower
   edge b0 of note 183 is then taken as d/(4 rho), depending on d, as the
   constants are allowed to. Hand join, not checked.
5. **No hypothesis on E is needed for (A).** (A) is an identity up to
   O_d(p^2) for any E. Only (B) needs |Z| small.

## 6. What this does not show

- It does not show (1). It does not show the H21 estimates. All of them
  are used as black boxes.
- It does not give an effective p0 or a size for the O_d constants.
- It does not control drift over many revolutions (section 4).
- It does not prove H1. It ties the band [2d,5d] used in H3 and H4 to the
  physical binding, and no more.

## 7. Checks

    uv run totum three_bodies/leaves/h16-action-coordinate-identity.totum.py
    uv run totum --sorries three_bodies/leaves/h16-action-coordinate-identity.totum.py

The first reports 13 theorems, 12 resting on assumptions and one on a
`sorry`. The `sorry` is `estimates_of_one_h21_remainder`. It stands for all of
J1: the estimate (1) with derivatives and the size of the canonical change
on the wider band. It is not a few cases of it. Since 2026-12-17 that theorem
calls the four theorems of the H21 leaves instead, so `--sorries` lists
their five named sorries (totum 0.6.0: 14 theorems, resting 1 on sorry).
