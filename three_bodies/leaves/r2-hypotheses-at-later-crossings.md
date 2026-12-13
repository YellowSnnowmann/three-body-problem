# r2. Do the hypotheses of notes 132 / 178 / 182 hold at later crossings?

Serves node R of `LEAF_B.md`. Kind: reduction. No chemlean file: every step
is a check of a hypothesis against a note, and none is a computation.

## Status

**proved-conditional.** Each hypothesis is checked below, by reading. The
result rests on notes 41, 132, 178 and 182, which are hand arguments that no
program checks. Two corrections to the statement as given (E is not rational;
C depends on the orbit's data). Equal inner masses in space go through note
179 (proposed, hand; only its statement and last section were read by the
auditor). The route through note 182 would need S2, which is not shown, but
nothing here rests on that route.

## Joins by reading, sources, status

Sources. All were read by me in this worktree, in full unless said.

| Source | Status |
| --- | --- |
| note 41, sections 1-3 and the start of 4 | read |
| note 132, all | read |
| note 178, all | read |
| note 182, sections 1-3 | read (section 3 closely) |
| LEAF_B.md node R, S table, D to Q | read |
| note 179 | opening statement and section 5 read by the auditor; its proof (sections 1 to 4) **not read**. Used only for what 178 and 179 say it gives: equal inner masses, any direction. |
| notes 125, 126, 131, 180, 181 | **not read.** Only their use as quoted inside 132, 178, 182. Nothing here rests on their content beyond what those notes say of them. |
| `r1` (the lemma that gives the zero-speed departure and e_inf) | not present in this worktree. I take its conclusions as hypotheses, as the task says. |

Joins made by reading, not checked by any program:

* J1. The tail variables Z=(e,h,s,A) of note 41 have limits on a
  zero-speed departure (note 41 says "each such leg satisfying (1)"; I show
  (1) holds here, in 2 below).
* J2. The constants of note 132 section 1 to 3 (R0, C, spin slack) are
  uniform over the departure leg. They come from note 132 as written.
* J3. NOHIT (no two bodies ever within the hit size d of the file) gives a
  positive floor for all time (see 4). This is the mathematical property of
  the true orbit, not a verdict of the program.
* J4. Notes 132, 178, 182 themselves are proposed hand proofs.

## The statement, corrected

Original. Rational start, E<0 rational, L rational, NOHIT, last outward leg
without return and without positive-speed escape. If e_inf>0, then for every
integer R>=R0 the record X(R) meets all hypotheses of 132/178, so it is at
distance >R^-C from every real algebraic tuple of degree <=D, height <=R^H,
with C=C(eta,H,D,masses).

Two corrections.

1. **E is not rational.** E = kinetic (rational) minus sum of m_i m_j / r_ij.
   Each r_ij is the square root of a rational. Example: masses 1,1,1, points
   (0,0),(1,0),(0,1), zero velocities: E = -(2 + 1/sqrt 2), irrational.
   In general E lies in a real multiquadratic field of degree <=8 over Q (three
   square roots). This is exactly the "square roots of positive rationals"
   of LEAF_B (F1 and F2). What the notes need is *algebraic* E, so the
   corrected hypothesis holds. L is rational in the plane. In space L is a
   rational vector and |L|^2 is rational, |L| is a square root of a rational.
   The sign E<0 is decided exactly by F1, as LEAF_B says.
2. **C is not a function of (eta,H,D,masses) alone.** It also depends on the
   fixed data of the orbit: E, L, the floor d (through S, the spin slack, the
   comparison floor, the clock order p of note 131 that C must exceed,
   C>p+3 in the plane and C>p+4 in space). These are fixed numbers for one
   start, so for r4 this is harmless. But r4 must use C=C(H,D,E,L,d,masses,eta)
   and not a universal C. I did not check how p depends on H and D. By
   132 section 2 and 3 it enters through the arithmetic bound, so I expect it
   grows with H. Flagged for r4.

The rest of the claim stands, with the proviso in 6 on equal masses in space.

## Setting

Assume (all from r1, taken as given): E<0, NOHIT, the last outward leg has
v=R' >0 for all later time, R tends to infinity, v tends to 0 (a zero-speed
departure), and the limiting binary has e_inf>0.

Notation of note 41 section 1: Jacobi q,u (inner pair, masses m1,m2, m=m1+m2),
Y,V (outer), R=|Y|, v=R', e=Y/R, s=q x u, h=Y x V, kappa=G m=m (G=1),
A = u x s - kappa q/r, so A/kappa = u x (q x u)/m - q/r, which is exactly the
vector inside condition (2) of note 132.

## 1. The tail is one visit with a fixed pair

Take S as in note 41 section 1 (larger than the initial diameter, 4a, 1, and
with H^2/S + C/S^2 < 1/2). The nearest gap is always below a (energy). Once
R>S the other two distances exceed R-a>a. So exactly one pair has gap <a, and
by continuity it is the same pair for as long as R>S. Since v>0 and v'<=
-1/(2R^2) (note 41 section 1), R is strictly increasing from the first time it
reaches S. So the tail from there is one "visit" in the sense of note 41, with
one fixed strictly nearest pair, and each integer R>=S is crossed exactly once.
The note 132 / 178 hypothesis "the visit has a fixed unequal pair" is the
pair-masses condition (6 below). It is not about identity.

## 2. M = infinity >= R^C, and the limits of Z

M=infinity gives M>=R^C for every C. Inequality (1) of note 41 on this leg:
v tends to 0 at infinity and v'>=-2/R^2, so d(v^2)/dR = 2v' >= -4/R^2 and
v^2(R) = -2 int_R^inf v' dR <= 4/R. This is note 41 (1) for an unending leg
(the note says (2) holds "on an unending leg satisfying (1)").

Then by note 41 (2) with B=R and the leg's end at infinity:

    |A(R) - A_inf| <= 256 a^2 V0 / R^(3/2),
    |s(R) - s_inf| <= 128 a^2 / R^(3/2),
    |e(R) - e_inf_vec| <= 8H / sqrt R,   |h(R)-h_inf| <= 8C/R^(3/2).

(J1: the limits exist because the right sides are integrable in the variable
int dt/R^2 <= 8/sqrt B. This is note 41's own claim.)

## 3. Eccentricity condition (2) with eta = e_inf/2

e_inf := |A_inf|/m > 0 is the hypothesis. From the bound on |A-A_inf| above,
|A(R)|/m >= e_inf - c R^(-3/2) >= e_inf/2 for R>=R_e, with R_e depending only on
the constants in (2) of note 41 (a, V0, m, e_inf). So condition (2) of note 132
holds for **every** integer R>=R_e with eta=e_inf/2, as in 132 section 4
("on a parabolic end the same estimate uses the limit at infinity").
The same expression is the one in note 178. Condition (2) is a statement
on the true state, not on the approximant. Note 132 section 1 and note 178
reduce the approximant's eccentricity to this by halving eta.

## 4. Floor, inner spin slack, bounded outer angular momentum

* **Floor.** Note 132 asks for a positive floor respected for all future time.
  For a start with NOHIT, no two bodies ever come within the hit size d.
  The "give or take 1%" of `any_start.chem.py` is about what the program
  reports, and the program's silence is not NOHIT. As a hypothesis on the
  true orbit, NOHIT gives the floor d, and any positive floor serves
  note 132 (taking 0.99 d would be safe if the 1% were read into the
  definition). (J3, by reading.) The tail is covered by
  the same floor; no separate tail floor is needed. This is why P3 (floor on
  the tail) is *not* a hypothesis of this lemma, only of P.
* **Bounded |Y x V|.** Note 41 section 1: |h|<H when the pair is nearest.
  Holds on the tail by 1.
* **Inner spin bounded away from zero, smaller rational floor.** This is
  note 132 section 1, proved there by compactness for R tending to infinity
  along any sequence of crossings of the *same* kind with a floor, fixed E, L.
  For the departure: take R_k to infinity on the single leg, limit the inner
  data (compact), tide tends to zero on each bounded time window because V
  tends to zero... (J2: this is the argument of note 132 section 1, which is
  stated for returning visits and for zero-speed departures; I paraphrase it.) Positive slack for a
  smaller rational floor follows since lambda=-2E/n is fixed and positive.
  I did not redo it; I checked it applies to a one-sided infinite leg (no
  reversal needed on the outward half: the forward windows exist).
* **A normalised to m.** 132 section 1 gets A to m from the energy relation and
  (3), valid for M>=R^2; here M=infinity.

## 5. Which statement does the repo need: plane or space?

`general_theorem.chem.py` takes "any velocities, in up to three directions".
So the input is **spatial**. A planar start stays planar, and note 178
covers that too (its frame reduces to the plane). So the statement the repo
needs is note 178 (six components), not note 132 (four). Note 132 is a special
case, and is enough only for starts that are planar *and* have unequal inner
masses.

Hypotheses of 178 beyond those of 132, checked:

* algebraic E and total L (vector). E: algebraic, point 1 above. L: rational
  vector, |L| and a=sqrt(max(0,|L|^2-n^2 S3^2)) are algebraic. ✓.
* positive rational masses, G=1, floor, "visits with unequal inner pair":
  ✓ for unequal; see 6 for equal.
* "no restriction on inclination", frame from the projection of L; pole
  allowed (any first axis). ✓. 178 states its constants are uniform in the
  frame even at the pole.
* eta-condition: same as 3.

## 6. Equal inner masses

Note 132 and note 178 as written need unequal inner masses. Note 178 says
note 179 "gives an argument to include equal masses". Note 179 states that
its first-leg result holds for equal inner masses, in the plane and in
space, with no restriction on direction, and that "in particular the
arithmetic obstruction on later crossings in note 178 applies to every
choice of pair". It adds that variable masses tending to equality are not
treated. I read that statement and its section 5, not its proof. So equal
masses, planar or spatial, are covered by 178 with 179, as a proposed hand
result (J4). The note 182 route below is a second route, not needed.

Second route. Note 182 allows *any* positive rational masses, equal or not. Its hypotheses:

* in the plane: eccentricity >= R^(-1/2-delta). Our e_inf/2 is a constant, which
  is bigger for all large R. ✓ So **planar equal-mass tail: covered by 182.**
* in space: also |Proj e| >= eta, with Proj the projection onto the instantaneous
  binary plane. This is **not** supplied by e_inf>0. Using the limits of
  section 2, |Proj e(R)|^2 = 1-(e(R).s(R)/|s(R)|)^2 tends to
  1-(e_inf_vec . s_inf/|s_inf|)^2. So the condition holds for large R iff the
  outgoing direction e_inf_vec is not parallel to the limiting binary axis
  s_inf. Nothing in r1(c) or in the integrals excludes the parallel case (an
  outer body leaving along the axis of the binary, with h perpendicular to e and
  so allowed). Also s_inf≠0: it is the binary spin, nonzero by 4.

So the 182 route in space with equal masses has one extra input, S2 below.
The 179 route does not use it, and unequal masses or planar starts never do.

## Result

Let the start be exact, E<0 (algebraic, in a multiquadratic field of degree
<=8), L rational, NOHIT, with a zero-speed departure and e_inf>0.

(a) Unequal inner masses, any dimension: for every integer R>=R0 the hypotheses
of note 178 (note 132 if planar) hold with eta=e_inf/2 and M=infinity.
Hence for every H, D there are C>1, R0 with X(R) at distance >R^-C from every
real algebraic tuple of degree <=D, height <=R^H. Conditional on J1 to J4.

(b) Equal inner masses, planar: the same, through note 182.

(c) Equal inner masses, spatial: the same, through notes 178 and 179 (proposed
hand results; 179's proof not read). Through 182 instead it would need S2,
which is not shown.

## What this says about node R

The "missing height and eccentricity hypotheses at later crossings" in LEAF_B
node R split into three different things.

* Eccentricity: supplied by r1(c)'s e_inf>0, as shown in 3. Not missing.
  For e_inf=0 (circular limit) nothing here applies; note 182 shows only
  the weaker R^(-1/2-delta) is needed, and note 41 allows R^(-3/2), so it is
  not closed. That is another leaf.
* Floor, spin, bounded L, pair identity: supplied by NOHIT and the checks in 1 and 4.
* Height: **not a hypothesis.** The statements say the record is far from
  *low-height* algebraic points. The conclusion "no such leg" needs a
  second input that the true X(R) is near such a point, and that is r4. Here
  note that an exact algebraic record of degree <=D and height <=R^H is
  excluded outright for any H (distance 0 <= R^-C), so r4 does not need C>H
  for that case. What r4 needs is a source of *approximate* low-height
  records at some integer R: the notes give none ("no guarantee").

## Open sub-lemmas

* **S1 (hand join).** Note 132 section 1 compactness argument (spin slack) for
  a one-sided infinite leg, checked again line by line. I read that it is
  stated for departures; I did not re-derive it.
* **S2 (only for the 182 route, spatial, equal inner masses).** Show
  |Proj e_inf| > 0, i.e. e_inf_vec is not parallel to s_inf. Not shown, and
  it may be false: the outer body may leave on the binary axis. Not needed
  if note 179 is accepted. Audit of 179's proof is a separate open item (S5).
* **S5.** Read and audit note 179 sections 1 to 4 (the equal-mass route).
* **S3.** Dependence of C and p on H, D, E, L, d, eta made explicit (for r4).
* **S4.** Join NOHIT as a property of the true orbit to the program's reported
  `hit` answer (the 1% slack), where the start comes from a program run.
