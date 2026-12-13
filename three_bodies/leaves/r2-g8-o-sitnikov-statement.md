# r2-g8-o-sitnikov-statement: the exact statement of Theorem T

Serves g8-o (kind textbook). A reading task, not a new proof.
Status: **reduced**. The statement is fixed from secondary texts that quote
Moser and Alekseev. The primary sources were not read as text. Nothing here is a
proof of T. Two claims in o3's memory version are corrected (symbol relation,
range of e). One needs a hand refinement that no source states.

## Joins made by reading, and sources

Read status, honestly. "Read" below means I fetched the text and read the passage.

| Source | Status |
|---|---|
| Sitnikov, Dokl. Akad. Nauk SSSR 133 (1960) | NOT read. Not even quoted by page. |
| Alekseev, Math. USSR Sb. 5-7 (1968-69), "Quasirandom dynamical systems I-III" | NOT read. Scholarpedia gives vol. 5 p. 73-128 for part I; that is a quoted reference, not a read page. |
| Moser, *Stable and Random Motions* (1973) | Table of contents READ (publisher preview). Body text NOT read. Its theorem is read only through the exposition in Gil Rams (UPC thesis 2021), Sect. 5.1, Thm 5.21, which follows Moser Ch. III-IV, and through Guardia's lecture slides. |
| McGehee, J. Diff. Eq. 14 (1973) | NOT read. |
| Llibre-Simo (1980) | NOT read. See H1 note: it is about the planar restricted problem, not Sitnikov. |
| Scholarpedia "Sitnikov problem" (Dvorak, Lhotka) | READ. Secondary. |
| Vasiliev-Pavlov, arXiv 1704.08762 (J. Math. Sci. 224 (2017)), Thm 2 | READ. Secondary. |
| Gil Rams, UPC thesis, hdl 2117/348771, Sect. 5.1 | READ, search excerpt of Sect. 5.1.4 only. Secondary. |
| Guardia, Lecture 4 (Engelberg 2017) slides | READ in full. Secondary. |
| Robinson, "Uniform subharmonic orbits for Sitnikov", AIMS (2008) | READ in full. Secondary. It gives page numbers of Moser's lemmas. |
| Knill, Harvard Math 118 handout "Restricted 3 body problems" | READ (excerpt). Secondary. |

Joins that no program checks:

- J1. The theorem, in the form of Section 2, is read from the secondary texts
  above. Sorry `moser_shift_small_e`.
- J2. The range "0 < e < 1 up to a discrete set" is quoted from Scholarpedia and
  Knill, who word it differently. Sorry `alekseev_all_e`.
- J3. Alekseev's extension to a small positive third mass is quoted from three
  secondary texts. Sorry `alekseev_positive_mass`.
- J4. The refined error claim in Section 4 is my hand argument. No source states
  it. Sorry `gap_error_refinement`.
- J5. Page numbers for Moser's lemmas (Section 3) come from Robinson, not from
  Moser's text. The chapter and section page numbers come from Moser's table of
  contents, which I did read.

## 1. The equation and the normalisation (matches o3)

z'' = -z / (z^2 + r(t)^2)^(3/2), r(t) = (1 - e cos E)/2, E - e sin E = t.

- Moser's normalisation as quoted by Guardia (slide "The Sitnikov problem"):
  primaries of mass 1/2, period 2 pi, r(t) = (1/2)(1 - e cos t) + O(e^2).
  Gil Rams writes a = 1/2 and r = (1 - e^2) a / (1 + e cos nu) with nu the true
  anomaly. The exact form with the eccentric anomaly E is the same r, and its
  first-order term is the quoted one. Same as o3, no change.
- Vasiliev-Pavlov write z'' = -2 mu z / (z^2 + r^2)^(3/2) with mu the mass of
  each primary. With mu = 1/2 the coefficient is 1, as in o3.
- The time unit is such that the primary period P is 2 pi. Scholarpedia says the
  same (total mass 1, n = 1, T = 2 pi).
- Robinson uses period 1 (cos(2 pi t)). Same system after rescaling time. Take
  care when quoting his numbers.

## 2. Theorem T, as the sources state it

Moser's form (Gil Rams Thm 5.21; Scholarpedia; Knill; same words in all three):

> Given a sufficiently small eccentricity e > 0 there is an integer m = m(e)
> such that any sequence s = (..., s_{-1}, s_0, s_1, ...) with s_k >= m
> corresponds to a solution of the equation. Here, if t_k < t_{k+1} are the
> consecutive zeros of z, then s_k = [(t_{k+1} - t_k) / 2 pi], the integer part.

Vasiliev-Pavlov's form (Thm 2, attributed to Alexeyev, with Moser's proof said
to be simpler): for e > 0 small enough there is m(e) such that for every doubly
infinite sequence (s_n) with s_n >= m there is a solution with
floor((tau_{k+1} - tau_k) / P) = s_k for all k in Z.

Extensions in the same texts (each also quoted):

- Finite and half-infinite sequences, with the symbol infinity, give escape
  (s ends in infinity: parabolic or hyperbolic escape) and capture orbits
  (Vasiliev-Pavlov "excluding finite and semi-infinite"; Guardia slides 22-24;
  Gil Rams items 2 and 3).
- Alekseev's version for a small positive third mass (Vasiliev-Pavlov, Knill,
  Scholarpedia).
- Alekseev's range of e (J2): see Section 3, item 2.

## 3. The four questions of the task

### Q1. Value or form of e0

No text read gives a number. All say "sufficiently small". Robinson (Thm 1.2 and
Sect. 1) writes "there is an e*_sub > 0" and does not compute it either.
Moser's proof is a perturbation argument around e = 0. Scholarpedia and Knill
say Alekseev's theorem reaches further than small e (item 2 of Q3). So:

- e0 is an unspecified positive constant. No explicit value is known to me from
  any source. o3's "e0 not explicit" is right.
- m(e) is also not given. Robinson, Sect. 1, says the minimal period of the
  horseshoe orbits goes to infinity as e goes to 0. Gil Rams says m depends on e
  "in a hidden way" through the rectangle size delta. So m(e) is expected to
  grow without bound as e goes to 0 (read as expectation, not as a theorem I saw
  stated for m itself).

### Q2. Symbol convention: whole periods or half periods

Whole primary periods, by integer part. All six secondary texts agree:
s_k = floor((t_{k+1} - t_k) / 2 pi). Not half periods. The symbol is the integer
part, not a nearest integer and not a count of half periods.
Guardia gives the proof-side form: for a point in the strip U_k the return time
is t_1 - t_0 = 2 pi (k + c + nu), with c a fixed constant (depends on the
rectangle) and nu in (0,1). Gil Rams: 2 pi (a_1 + c + theta), 0 <= theta < 1,
and s_k = a_k + [c].

**Difference from o3.** o3 section 3 says "the time between successive zeros of
z is close to 2 pi n_i" and the task says "zero spacing = 2 pi n_i + o(1)".
That is not the statement in any source I read. The theorem fixes
the integer part only. By itself it gives

    2 pi s_k <= t_{k+1} - t_k < 2 pi (s_k + 1),

an error of up to one whole period, not o(1). (Not a flaw of the theorem; only
the integer part is claimed.)

### Q3. Uniform error as n_i goes to infinity

Two parts.

1. As stated by the sources the error is the fractional part of the gap over
   2 pi, which lies in [0, 1). It does not go to 0 in the stated theorem. The
   relative error (gap over 2 pi n) minus 1 is O(1/n) trivially. So
   "2 pi n_i + o(1)" in the sense of relative error is true and empty. In the
   sense of absolute error it is not claimed.
2. A hand argument for a refinement (J4, conjecture, not read anywhere).
   Guardia slide "The return map for e > 0" says the curves boundary(D0) and
   boundary(D1) meet transversally at t_0 = 0. Knill says t = 0 is the moment
   the primaries are closest to the axis. So the homoclinic point P of the
   return map sits at phase 0 mod 2 pi, and Moser's rectangle R sits around P.
   An orbit of the shift set has every zero in R, so every zero has phase within
   the width w of R of 0 mod 2 pi. Then each gap is 2 pi K + eta with K an
   integer and |eta| <= 2 w. That is "2 pi n + O(w)" with n = round of the
   gap over 2 pi, and n is s_k or s_k + 1 (floor versus nearest, checked in the
   program: `floor_symbol_versus_nearest_multiple`). To get o(1) one needs R
   shrunk to a neighbourhood of P of width w -> 0, and a horseshoe in it with
   symbols >= N(e, w). This is plausible by the same lambda-lemma estimates
   (the strips V_n accumulate on the unstable manifold near P) but I did not see
   it written, and Moser's constants (the rectangle size delta, the
   C^1 estimates of his Lemmas 4 and 5) are what would have to be redone.
   The refined statement is

   T': for e in (0, e0) and every eta > 0 there is N(e, eta) such that every
   double sequence of integers n_i >= N is realised by a solution whose zeros
   satisfy |t_{i+1} - t_i - 2 pi n_i| < eta.

   Status of T': conjecture, sorry `gap_error_refinement`. Do not use "o(1)"
   in any g8-o argument until T' or its inputs are read in Moser Ch. VI
   (Lemmas 4, 5, pp 167-181 by the table of contents).

   Observation from the same reading that supports T': a symmetric orbit with
   z(0) = 0 and z'(pi n) = 0 has gap exactly 2 pi n by the symmetry z(pi n + s)
   = z(pi n - s) (r is even and 2 pi periodic). Existence of such orbits for
   every n >= m0 and all small e is Robinson's Thm 1.2(b), uniform in n. So the
   error is exactly 0 for the constant sequence. That shows the value 2 pi n is
   attained, not that mixed sequences have small error.

   Note also item J1 of o3's C1: the height estimate "2 n^(2/3)" uses the gap
   up to a constant factor, so the O(1) error in the gap does not harm it: a gap
   of 2 pi (n + O(1)) gives height 2 (n + O(1))^(2/3) = 2 n^(2/3) (1 + O(1/n)).
   Hand check, not run: (n+c)^(2/3)/n^(2/3) -> 1.

### Q4. Lower bound only, or also an upper bound

Lower bound only. The sequences are arbitrary integers s_k >= m(e), no upper
bound. Scholarpedia: "the s_k can be chosen completely independently!" and an
unbounded sequence gives an unbounded solution with infinitely many zeros.
Gil Rams item 1: unbounded s gives an orbit unbounded with infinitely many
zeros. Guardia slide 23: s_k going to infinity gives the class OS+
(oscillatory). Knill and the AMS feature column allow the value infinity.
So o3's "n_i >= N(e), no upper bound" is right. The symbol space in the
topology of Gil Rams (Def. 5.8) is made compact by adding the symbol infinity.

The constant sequence is not forced either: any s_k >= m, including periodic.

## 4. Hypotheses H1 to H4 as in o3

For each: the statement as the sources give it, a citation, and whether it
differs from o3.

**H1. Parabolic infinity has stable and unstable manifolds.**
- Sources: Guardia slides 3, 6, 7 ("Infinity is a parabolic periodic orbit ...
  It has invariant manifolds"; "McGehee coordinates send infinity to the
  origin... a parabolic fixed point (linearization equal to the identity)").
  Robinson Sect. 3 ("non-hyperbolic saddle periodic orbit at infinity", "saddle-
  like due to higher order terms"). Moser Ch. VI Sect. 2 "Behavior near
  infinity", pp 154-160 (table of contents, read).
- Differs from o3? No in content. Note o3 said "eigenvalues are zero". Guardia
  says the linearisation is the identity (and the local form q' = -(1/4)(q+p)^3
  ... in his slide 17 is cubic). Eigenvalue 0 versus identity depends on the
  coordinates and on flow versus map. I did not decide this. Treat "degenerate,
  parabolic" as the safe wording and drop "eigenvalues zero".
- Llibre-Simo (1980) in o3's list: Guardia says only that the same symbolic
  dynamics is built for the restricted planar circular three-body problem
  (his slides 25, 27). Regina Martinez 1981 (Publ. Mat. 24) quotes Moser pp
  171-181 for the lemma in the Sitnikov problem and says it carries over to her
  planar case. So "their Sitnikov paper" in o3 is doubtful: I believe Llibre-
  Simo treat the planar restricted problem. That is from memory of the title of
  Math. Ann. 248, not read.

**H2. At e = 0 the manifolds coincide; for e > 0 they split.**
- Sources: Guardia slide 5 (e = 0: parabolic motions H = 0 cross z = 0 at
  |z'| = 2; they are the common stable and unstable manifold; orbits with
  |z'| < 2 cross z = 0 infinitely often, with |z'| > 2 once). Check of 2:
  z'^2/2 = 1/sqrt(0 + 1/4) = 2 gives z'^2 = 4, |z'| = 2. Matches o3's
  z'^2 = 2/sqrt(z^2 + 1/4) at z = 0.
- Differs? No. One refinement. The relevant section is the first return map to
  z = 0 in coordinates (v = |z'|, t mod 2 pi), not o3's "time 2 pi map". The
  conjugacy is for this return map phi (Gil Rams Def. 5.1), defined on a region
  D0 and mapping into D1 = reflection of D0. phi preserves the area form
  v dv dt. The boundary of D0 is the stable manifold meeting z = 0 and the
  boundary of D1 the unstable one. They are closed curves close to the circle
  v = 2.

**H3. Transversality by a Melnikov argument.**
- Sources: Guardia slide 6 ("classical Melnikov theory ... transversally") and
  slide 9 (boundaries meet transversally at t_0 = 0). Robinson Sect. 3: Moser's
  proof of Lemma 3, pp 163-165, shows the homoclinic Melnikov function has a
  nondegenerate zero at tau = 0 (that zero is forced by the symmetry
  (v, t) to (v, -t); nondegeneracy is the content). Gil Rams Lemma 5.4.
- Differs? Slight. o3 says "Moser gets it by direct estimates, Llibre-Simo use
  Melnikov". Robinson and Guardia present Moser's Lemma 3 itself as a
  Melnikov-type computation. Read as: Melnikov is how nondegeneracy is shown in
  Moser too. Still second hand.

**H4. Shift construction with infinitely many symbols.**
- Sources: Moser Ch. III Sect. 5 (p 83), Sect. 6 (p 99), Ch. VI Sects. 4, 5, 6
  (Lemmas 3, 4, 5 on pp 163, 167, 171; table of contents). Robinson gives the
  roles: Lemma 4 (pp 167-171) the return time of the spiral goes to infinity
  and phi(sigma) spirals toward the unstable manifold; Lemma 5 C^1 control of
  the curve; existence of fixed intersection points by the argument on p 98.
  Guardia slides 11-21: a lambda lemma for parabolic points, and the shift with
  infinitely many symbols as a subsystem (phi(R) meets R in infinitely many
  components V_1, V_2, ..., all but finitely many crossing R). Gil Rams
  Thm 5.20: phi on D0 has the shift on D(sigma) as a subsystem, and there is a
  hyperbolic invariant set homeomorphic to the symbol space on which phi is
  conjugate to the shift.
- Differs? No. o3 said "strips near infinity, the symbol is the number of
  periods spent outside the strip". The sources say the symbol is the return
  time over 2 pi (integer part), through the strips V_k of phi(R). Minor
  rewording only.

## 5. The corrected statement to use in g8-o

Use this, with the sorries kept.

**Theorem T (as read; not shown here).** Let z'' = -z / (z^2 + r(t)^2)^(3/2),
r(t) = (1 - e cos E)/2, E - e sin E = t, so the primary period is 2 pi.
There is e0 > 0 (no value known) such that for every 0 < e < e0 there is an
integer m(e) with this property. For every double sequence of integers
s_k >= m(e) (no upper bound; the value infinity gives escape and capture orbits)
there is a solution z with infinitely many zeros t_k < t_{k+1} (k in Z) and

    floor((t_{k+1} - t_k) / (2 pi)) = s_k for all k.

The statement is for the whole primary period 2 pi, with the integer part of the
gap as symbol. It does not say gap = 2 pi s_k + o(1). The extension to larger e
(Alekseev, "all of (0,1) up to a discrete set") and to a small positive third
mass are quoted, in secondary texts only.

What g8-o may use (all conditional on T):
- Oscillatory orbits exist: take s_k going to infinity. Then limsup |z| =
  infinity and z has zeros at all times t_k (so liminf |z| = 0).
- Peaks of size about n^(2/3) with gap in [2 pi n, 2 pi (n+1)): the o3 size
  law has relative error O(1/n), enough for C1 to C4 of o3.

What g8-o must not use until a source is read: an absolute error o(1) in the
zero spacing (T'), an explicit e0 or m(e), a range of e beyond small e.

## 6. Status and what is left

Result: **reduced**. The statement is fixed from reading secondary texts.
Differences from o3's memory version:

1. Symbol relation: o3 and the task say gap close to 2 pi n_i; sources say
   integer part of the gap over 2 pi. Corrected (Q2, Q3).
2. Range of e: o3 says only small e, no theorem for large e. Two secondary texts
   say Alekseev goes to all of (0,1) with exceptions. Open; quoted (Q1).
3. Positive third mass: o3 item 1 of Section 5 says "not checked". Three
   secondary texts say Alekseev covers a small positive third mass. Quoted.
4. Llibre-Simo is for the planar restricted problem, not for Sitnikov (doubtful
   in o3).
5. The conjugacy is for the first return map to z = 0, not the time 2 pi map.

Smaller precise statements left, each a reading or proof task:

1. Read Moser Ch. III Sect. 5 and the statement of his Theorem (the book, p 83
   onward), to confirm Section 2 word for word, and read Ch. VI pp 167-181.
2. T': show or find the o(1) absolute error in the gap, from the shrinking of R
   (Section 3, Q3, part 2).
3. Read Alekseev I-III for the range of e and the third mass case, and say
   whether "discrete set of exceptions" is for e or for the masses.
4. Read McGehee 1973 for H1 and decide "eigenvalues zero" versus "identity".
5. Check whether any source gives an explicit e0 or m(e). I found none.
