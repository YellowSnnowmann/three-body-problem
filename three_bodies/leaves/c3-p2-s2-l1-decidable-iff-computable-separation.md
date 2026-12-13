# C3-P2-S2-L1. Equality is decidable iff a computable separation function exists

Serves hard core "exact equality in P2" (strategy S2, part (i)). Kind: reduction.
Status: **proved-conditional.** Every step below is shown, but the whole statement
sits on one named sorry (computability of Delta, section 2) and, for the global
version, a second (J6). Not "proved".
Program: [the program](c3-p2-s2-l1-decidable-iff-computable-separation.chem.py)
(8 theorems, 5 checked under assumptions, 3 named sorries).

## Joins by reading, and sources

- [r2-g5-p2-open-searches-halt-off-sigma](r2-g5-p2-open-searches-halt-off-sigma.md)
  sections 0 to 6: **read** (the task said header; I read the whole body).
  Its H16(a+), H16(c), J1, J3 and the v = 0 correction of its section 1a are used as given.
  Note 16 itself: **not read.** Everything is conditional on H16 as that leaf states it.
- [p2-no-algebraic-certificate](p2-no-algebraic-certificate.md) N1 and N4: **read**
  (N4: `Delta != 0` is Sigma^0_1 per instance).
- van der Hoeven, witness / zero-test notes: **excerpt only, quoted.** Nothing rests on it.
  The recursion theory used (Post's theorem, computable reals) is textbook and
  was not looked up.
- Hand joins no program checks:
  - (J-a) Post's theorem, and the dovetailing in section 2 (textbook);
  - (J-b) the passage from "Delta computable" to the program's arithmetic is
    by reading (the program checks only the inequalities of section 3);
  - (J-c) J1, J3, J5, H16(a+), H16(c) inherited from the open-searches leaf;
  - (J6) new, global version only: `v*` is continuous in `d` with a computable
    modulus (H16(e), (f) with a computable constant). The open-searches leaf does
    not use them.
    Also assumed here (stated by the adversarial review, not in the first draft): rational
    points are dense in K, and a computable real point of K is a limit of rational points
    of K at a computable rate, so the extension in section 5 stays inside K.
- No float run. No outside source was read.

## 0. Setting and the exact statement

Fix S >= S0 rational and the compact family K as in the P2 leaf. Take

    D_sec = { x = (d, v) : d in K with rational coordinates, v rational, 0 < v <= vmax }.

v = 0 is left out: Delta < 0 there, so it is not in Z, and the open-searches leaf
(1a) shows that neither certificate exists there. Write

    Delta(x) = v - v*(d; S),   Z_sec = { x in D_sec : Delta(x) = 0 }.

"Decidable" means a Turing machine that halts on every x in D_sec and answers
correctly. A **separation function** is a computable phi on D_sec with values in
positive rationals such that Delta(x) != 0 implies |Delta(x)| >= phi(x).
phi is pointwise. It may tend to 0 along a sequence of states. Its values on Z_sec
are arbitrary.

**Theorem L1 (corrected form of the lemma).** Assume H16(a+), H16(c), J1, J3, J5
(so the open searches halt off Sigma, and T = (0, v*), F = (v*, vmax]). Then

    Z_sec is decidable  <=>  there is a computable separation function phi.

A promise form holds too: for any set P of states (not assumed decidable), there is
a machine that halts on P and decides Z_sec on P, iff there is a machine that halts
on P and returns a valid phi on P. The proof is the same word for word.

No correction to the lemma is needed beyond two points that the lemma left out:

1. It needs **Delta computable**, not only "open searches halt". The searches give
   Delta != 0 as Sigma^0_1. The proof of section 2 upgrades this to a computable
   real. That upgrade uses H16(c) (one speed v*) and J5 (T is nonempty).
2. It is an equivalence of **existence**. It does not say which side holds, and it
   gives no way to build one side without the other (section 6).

## 1. What "a finite certificate of equality" means

A *certificate scheme for Z* is a computable relation Cert(x, c), c a finite
object, such that:

- (sound) Cert(x, c) implies x in Z_sec;
- (complete) every x in Z_sec has some c with Cert(x, c).

**Corollary C1.** A certificate scheme for Z_sec exists iff Z_sec is decidable iff
a computable separation function exists.

Proof. (scheme => decidable) Z_sec is c.e.: search c. Its complement in D_sec is
c.e.: search the finite witness of Delta != 0 (section 2, step A). Both c.e., so
decidable by Post (J-a). (decidable => scheme) Take c = empty, Cert(x, c) iff the
decision machine says yes. Then L1 gives phi. QED

So **any complete finite structural certificate for equality is, by itself, a
computable separation function in disguise.** It is a scheme whose completeness is
exactly the decision of section 2. McGehee coordinates, a parametrization method
or analytic continuation can enter only as a way to build such a Cert, or to build
phi directly. If they produce only enclosures of the state, N1 of the leaf
[p2-no-algebraic-certificate](p2-no-algebraic-certificate.md) says no rule that
reads a finite enclosure concludes `Delta = 0`. So the enclosure must come with
a phi: a quantitative gap proved from outside the enclosure. This is the
"useless unless it supplies phi" of the task. Precisely, it is a consequence of C1 and N1, not
a new theorem about McGehee coordinates, which I have not analysed.

## 2. Step A: Delta is a computable real

For x = (d, v) in D_sec run, for every rational p in (0, vmax], the two searches TURN_s
and FAST_s of the open-searches leaf, dovetailed. By that leaf (section 5):

- p in T = (0, v*) iff TURN_s(d, p) halts; p in F = (v*, vmax] iff FAST_s(d, p) halts;
  p = v* halts in neither.
- T is nonempty (J5), F contains vmax (FAST_s at t = 0 there). Both are open.

To get a rational approximation of v*(d) to 2^-n: dovetail over all pairs of rationals
(p, q) with 0 < p < q <= vmax, q - p < 2^-n, and stop when TURN_s(d, p) and
FAST_s(d, q) both halted. Such a pair exists: T and F are open, and v* lies between
them, so rationals p < v* < q arbitrarily close to v* exist, in T and F. Then p < v*
< q, so v* lies in [p, q]. This is a computable real, uniformly in d (the
machine takes d as a rational input). Hence

    Delta(x) = v - v*(d) is a computable real, uniformly in x in D_sec.   (*)

Write A_n(x) for the rational midpoint-based approximation with |Delta - A_n| <= 2^-n.
This (*) is the one named sorry `delta_is_a_computable_real_on_rational_section_states`.
Its hypotheses are the sorries of the open-searches leaf, nothing new.

(*) is needed. Without it, "Delta != 0 has a finite witness" would say only that
the sign is c.e., and the passage to a magnitude, which phi measures, fails.
Note what (*) does not give: a decision at Sigma. A_n(x) never settles Delta = 0.

## 3. Step B: separation => decidable (direction <=)

Let phi be computable, positive, valid. Given x:

1. Compute phi(x) in Q_{>0}. Pick n with 2^-n <= phi(x)/3 (exact rational test).
2. Compute A = A_n(x), so |Delta - A| <= phi/3.
3. Answer "x in Z" iff |A| < phi(x)/2.

Correctness (program theorems 3 and 4, plus the symmetric case Delta <= -phi):

- If Delta = 0 then |A| <= phi/3 < phi/2. The answer is "yes". Correct.
- If Delta != 0 then |Delta| >= phi, so |A| >= |Delta| - phi/3 >= 2phi/3 > phi/2.
  The answer is "no". Correct.

The machine halts on every x. This is the van der Hoeven shape: a computable
lower bound on a nonzero value gives a zero test. Nothing here needs Sigma^0_1.

## 4. Step C: decidable => separation (direction =>)

Let a machine M decide Z_sec. Define phi(x):

- if M(x) says "in Z": phi(x) = 1 (vacuous: the premise Delta != 0 is false);
- if M(x) says "not in Z": search n = 0, 1, 2, ... for the first n with
  |A_n(x)| > 2^-n, and set phi(x) = |A_n(x)| - 2^-n.

The search halts: Delta != 0, so for large n, |A_n| >= |Delta| - 2^-n > 2^-n once
2^-n < |Delta|/2. Then phi(x) > 0, rational, and phi(x) <= |Delta(x)|, by program
theorem 5 (and its mirror for A < 0): `Delta >= A - e = phi` with e = 2^-n. So phi
is computable, positive, valid. QED

Note that M is used only to choose the branch. Nothing is needed about how M works.

## 5. The global version for W with the crossing index k

**Setting.** For x0 a rational start (a rational point of the three-body phase
space whose first outward crossing of the section R = S is defined), the k-th
outward crossing state is x_k(x0) = (d_k, v_k). Put

    D_glob = { (x0, k) : the first k outward crossings exist and x_1,...,x_k lie
               in K, with v_j in (0, vmax] }         (a promise, not assumed decidable)

    Delta_k(x0) = v_k - v*(d_k),   Z_glob = { (x0, k) in D_glob : Delta_k(x0) = 0 }.

(W is the set of orbits whose outward crossings stay in the family and end in
a parabolic escape. The leaf [LEAF_B.md] uses W for the zero set across all
crossings. This leaf takes the zero set at a given k.) "Stay in the family" is the promise on which the
orbit is noncollision and compact, so a validated integrator runs.

**Theorem L1-glob.** Assume the hypotheses of L1, the sorry J6
(v* continuous in d with a computable modulus on K, e.g. H16(f) with a computable
Lipschitz constant), and that the integrator of a7 (J3) computes x_k(x0) to any
precision on D_glob. Then, on the promise D_glob,

    Z_glob is decidable  <=>  there is a computable phi(x0, k) > 0 on D_glob
                              with Delta_k(x0) != 0 implying |Delta_k(x0)| >= phi(x0, k).

*Proof.* The proof is Steps A to C once Delta_k is a computable real on D_glob.

- x_k is a computable point of K, uniformly in (x0, k): it is the k-th crossing of
  a noncollision orbit inside the compact family, and J3 applies on each leg.
- v*(d) is computable on the rational d (Step A) and continuous with a computable
  modulus (J6). A function that is computable at rationals of K and has a computable
  modulus of continuity extends to a computable function on computable reals of K.
  So v*(d_k) is a computable real, and Delta_k = v_k - v*(d_k) is a computable
  real, uniformly on D_glob. This is the sorry
  `global_delta_at_the_k_th_crossing_is_computable_on_the_promise`.
- Steps B and C use only that Delta_k is computable on the domain. They are unchanged,
  with "halts on every input" read as "halts on D_glob" (the promise form). QED

**Why J6 is needed, and what happens without it.** The searches for the global
orbit need no continuity: the TURN_s search continued from x_k is just the
continuation of the integrator of x0, so the sign of Delta_k is c.e. in x0. But a
magnitude needs v*(d_k) at a *real* d_k, and the cut-bisection of Step A tests
rational speeds at a fixed d. Without a modulus for v* in d, one cannot evaluate
the cut at the real point d_k. Then Delta_k is only a left/right-c.e. sign test
(a semi-decision both ways off zero). Then **the equivalence of L1-glob fails to
be proved**, in both directions: Step B needs A_n(x), and Step C needs A_n(x) for the
bound. This is a gap in what is known, not a counterexample.

An alternative without J6: define the separation not for Delta_k but for the
orbit-wise quantity "time to resolve" (the halting time of the first search to stop)
vs distance. That is a different statement and is not claimed here.

## 6. What the equivalence does not say

1. **It is an equivalence of existence, and classically trivial in one case.** If
   Z_sec is empty on the rationals, then Z_sec is decidable (constant "no"), and
   L1 says a computable phi exists. It is the Step C phi, built from the
   searches. So "a computable phi exists" does not by itself say that Sigma
   meets the rationals, nor that it does not. The lemma only moves
   the question: to *know* the decision procedure is correct on Z, one must prove
   something about the actual v*.
2. **The correctness of a given phi is a Pi^0_1 sentence.** The set of bad states
   B_phi = { x : 0 < |Delta(x)| < phi(x) } is c.e. (open condition on a computable real,
   Step A). "phi is valid" is the sentence "B_phi is empty": Pi^0_1. A finite run never
   proves it, and it is not refuted by any finite run either unless a bad state
   exists. So a proof of validity must be a proof about all rational starts at
   once. This is exactly the content that no enclosure computation has (N1, N4).
3. **The decision machine of Step B halts at x in Z_sec, and does so by the
   promise phi.** It does not produce a certificate that the individual orbit
   escapes parabolically. The certificate is the pair (phi, proof that phi is valid),
   with the finite computation `|A_n| < phi/2`.
4. **Nothing says Z_sec is nonempty.** A rational start on Sigma is neither shown
   nor excluded (hard core 3). This leaf does not change that.
5. **Uniformity.** phi is pointwise. A *uniform* positive lower bound on |Delta|
   over a region would be a stronger statement and is false near Sigma whenever
   Sigma meets the closure of the region and Delta is continuous (|Delta| -> 0).
   (Hand argument: continuity of v* in d, H16(e); not shown here.)

## 7. The honest D' (part (iii) of S2, the share this leaf supports)

Combine L1 with the open searches:

- **D' (decide every rational start outside Z, diverge on Z).** The union of the
  two searches halts exactly off Z and runs forever on Z. This is already the
  open-searches leaf (sections 4 to 6), and it is the machine of C1's complement
  half.
- **D (decide every rational start).** By L1, D exists iff a computable phi exists.
  So D is *exactly* as hard as the separation problem; it is not weaker.

The relativization barrier (ii) of S2 is a different leaf. Nothing here proves it.

## 8. Sorries (program, `--sorries`)

`uv run chemlean --sorries three_bodies/leaves/c3-p2-s2-l1-decidable-iff-computable-separation.chem.py`:
8 theorems, 3 resting on sorry, 5 on assumptions:

- `delta_is_a_computable_real_on_rational_section_states` (H16(a+), H16(c), J1, J3, J5);
- `post_theorem_c_e_and_co_c_e_is_decidable` (textbook);
- `global_delta_at_the_k_th_crossing_is_computable_on_the_promise` (J6 and a7 enclosures).

Not run: ruff, pytest, the full `general_theorem.chem.py --sorries` (the task said not to).

## 9. What is left

1. Review that step A (the dovetail for v*) really uses only the open-searches
   leaf, and that J5 (a small v > 0 is TURN_s) is proved.
2. J6: a computable modulus for v* in d. Without it the global version is open.
3. The actual hard core: a proof that some phi is valid on rational states. This
   is a statement about the Newtonian algebraic form (strategy S1), since a
   structure-only argument is the part of the task that S2 (ii) aims to rule out.
4. Whether the first step of Step C can be strengthened to a *uniform* phi on
   K x (0, vmax] (no: see 6.5), or to a bound of the form phi(x) >= g(complexity of x),
   which is the van der Hoeven separation shape that arithmetic would need.
