# Boundedness and computation in the Newtonian three-body problem

## Draft for technical review

### Abstract

We study whether the future of three point masses can be decided from their
initial data. The answer depends on how those data are represented. A certified
decision procedure handles nonnegative energy, collisions, and escape with speed
to spare. The unresolved exact-rational cases include bounded motion, oscillation,
and parabolic escape. For data supplied by approximation programs, a return-code
construction gives a stronger result. On a promise of global collision-free
motion and repeated returns, boundedness is Sigma_2-complete and oscillation is
Pi_2-complete. The reduction prescribes every excursion maximum in geometric
bands and computes the launch data by validated finite-time searches. Two
independent adversarial reviews found no fatal gap in the handwritten argument.
The theorem is not machine-certified, and it does not apply to exact fractions.
We also record explicit computer-assisted examples and obstructions to simple
proofs by conserved quantities or finite-order averaging.

**Evidence labels.** *Machine-checked* means a chemlean certificate covers the
displayed claim. *Computer-assisted* means exact numerical enclosures support a
handwritten mathematical argument. *Hand proof* means the argument is written in
the notes but has no complete certificate. *Joined by reading* marks a physical
or software identification not checked by the prover. Floating-point simulations
are only exploratory and prove nothing.

## 1. The decision problem

Take three positive point masses under Newtonian gravity in at most three spatial
dimensions. Initial positions are distinct. A global motion is one with no
collision. Its size is the largest mutual distance. At negative energy, Chazy's
classification divides global forward motions into bounded, hyperbolic or
parabolic escape, and oscillatory types. We ask whether boundedness can be
decided uniformly from the initial data.

There are three materially different input models.

1. A **fraction** is a finite list of integers. Equality and rational polynomial
   signs are exactly computable.
2. An **approximation program** returns rational approximations with a requested
   error. It need not reveal whether the represented point is rational.
3. An **arbitrary real oracle** supplies digits or approximations without a
   promise of computability beyond the oracle interface.

Continuity already rules out a nontrivial total decision procedure on a connected
set of arbitrary real inputs. This says little about fractions. Note 27 addresses
the second model. The first remains open.

The repository's general theorem describes a certified search procedure. It ends
by any prescribed finite time and reports collision, escape, all-part motion, or
continued confinement. It recognizes escape with speed to spare and the usual
certified bounded families. At zero energy or below, an unending search leaves
the difficult global cases. The detailed proof tree is still open; no claim here
treats that implementation as a solution of the rational-start problem.

## 2. What the certified decision tool settles

### 2.1 Nonnegative energy

For total energy E and positive potential U, the Lagrange–Jacobi identity gives

    I'' = 4E + 2U.

At E >= 0, convexity prevents bounded global motion. This is a hand proof joined
to the exact implementation by reading. The program can decide the sign of the
energy of rational data because that sign is a polynomial sign in masses,
positions, and velocities. The nonzero-distance denominators are positive.

At positive energy, the escape analysis certifies either all-part motion or the
departure of one body, subject to collision tracking. The general-theorem notes
state the exceptional parabolic-collision case explicitly rather than hiding it.

### 2.2 Collisions and robust escape

Finite-time validated enclosures detect a reported collision threshold. A strict
escape certificate is also semidecidable. Once a body has speed to spare and the
remaining pair has a certified binding margin, comparison estimates propagate
the escape and the pair floor. Exact rational inequalities, not a floating-point
forecast, decide acceptance.

This gives a useful asymmetry. Escape with speed to spare can always be found
when the certificate theory applies. A total rational boundedness algorithm
requires a complementary treatment of bounded, oscillatory, and zero-speed
escape motions. No such universal complementary certificate is known here.

**Verification status.** The scalar rules and many component theorems have
chemlean certificates. The mapping from those formulas to Cartesian Newtonian
motion, the numerical enclosure implementations, and several continuation
arguments are joined by reading. The whole decision tool is therefore not one
machine-certified theorem.

## 3. Explicit starts and finite excursions

### 3.1 A mirror start bounded for all time

Note 22 studies masses 1, 1, and 1/10 with mirror symmetry. For the exact start
B2, a computer-assisted invariant-torus argument gives

    121/280 < every mutual distance < 242/35

for all time. The same argument covers a disk on a return section and a narrow
energy interval. A Taylor-model integrator encloses the return map. An exactness
identity reduces the correction equation, and a convergent iteration constructs
an invariant curve. The resulting two-dimensional torus separates the
three-dimensional mirror energy manifold.

This is not merely numerical trapping. The numerical enclosures are inputs to a
handwritten analytic proof. The Newtonian identifications, complex continuation,
convergence, and separation argument remain hand joins. Mirror symmetry is
essential: the same dimension count does not confine a general three-body start.

### 3.2 Explicit finite return counts

Note 21 gives a rational family with masses 1, 3, and 2 and an integer N at least
10^6. A sign computed from the initial direction selects escape or repeated
return. On the returning branch, at least

    P = floor(|c| N^2 / (6 * 10^7))

complete returns occur when this quantity is positive. The argument uses an
angle whose derivative stays positive through both radial turning points, an
explicit corrected energy, and bounds on its accumulated error.

Along the x axis at N = 10^8, the formula gives 34,899,376 full returns. Along
the y axis it gives escape. These are exact-rational bounds, not samples of a
simulation. Each example chooses a new N. No single start is proved to have
infinitely many returns by this result.

### 3.3 Enclosed long trips

Note 37 encloses seven distant excursions from validated outgoing boxes. For
start 1181, one return is enclosed between times 72142 and 72173. Other rows
give a turn, re-entry time, and positive pair-energy margin. These are individual
trips. They do not show that later outward legs pass the same test.

The note also records an exact margin drop by a factor between 87.889 and 89.529
on consecutive distant turns of draw 554. This refutes a small relative-loss
heuristic at that section. It does not disprove a uniform positive margin over
infinitely many turns. Two misleading floating-point “escape” records fall
inside longer exact excursions and are not events of the exact motion.

## 4. Prescribed return codes

### 4.1 Statement for approximation programs

The main proposed theorem uses one fixed rational physical system and a rational
launch curve. After a setup trip, every sequence of nonnegative integers n_k can
be prescribed. There is a fixed rational R_0 such that trip k has maximum Jacobi
radius strictly between

    4^(n_k) R_0   and   2 * 4^(n_k) R_0.

Every excursion returns. All mutual distances remain above 1/1000. A program for
the symbol sequence yields, uniformly, approximation programs for the launch
velocities. The masses, positions, energy, angular momentum, and all fixed system
constants are rational.

The code can be bounded or unbounded. Bounded symbols give a bounded trajectory.
Unbounded symbols give unbounded excursions with arbitrarily late returns to a
fixed bounded region. Hence the unbounded case is oscillatory, not permanent
escape.

The proof uses the exterior matching charts of notes 23–26. The critical point
is uniformity as the maximum grows. Absolute errors in the slow coordinates are
allowed to be much larger than the tiny binding parameter. The phase equation
has a nondegenerate derivative after its natural rescaling. No relative-error
estimate in that parameter is needed.

### 4.2 One excursion

Write D = 4^n, u = beta/D, and a = us with s in a fixed interval away from zero.
The turning relation puts the maximum in the requested band with relative slack
independent of n. Incoming and outgoing phases must agree modulo 2 pi. After
rescaling, their difference has the form

    Q(s,psi) = 2P(s) + o(1),
    Q_s = 2P'(s) + o(1),

and Q_psi has two-sided bounds of order (epsilon u)^(3/2). Integer phase choices
give many disjoint parent intervals. The corresponding launch-parameter scales
are bounded above and below by constant multiples of

    epsilon^(3/2) u^(5/2).

A close passage recovers the graph needed for the next excursion. Its two
oppositely signed steering fields preserve the allowed transverse region. The
inverse map contracts by at most one half uniformly in n. Nested intervals thus
define one launch parameter for every infinite code.

The finite-time alternative is equally important. After any finite code, one can
choose a further interval leading to permanent escape with positive speed. This
produces exact rational endpoints for every finite word. It does not produce a
rational point in the infinite intersection.

### 4.3 Effective choice without an infinite-time map

The launch program does not evaluate an infinite-time section map. At each stage
it enumerates rational intervals and checks strict finite-time conditions:
transverse first events, a first maximum in the prescribed band, re-entry, the
next outward crossing, graph slopes, distance floors, and elapsed time.

Validated flow and first-variation enclosures certify a successful interval.
Strict inequalities persist on a slight extension. Among at least two disjoint
children, one has at most half the parent's length, so an extended rational child
can retain geometric shrinkage. Dovetailing terminates without knowing a modulus
for the asymptotic error estimates. Evaluating the fixed rational launch formulas
on successively smaller intervals computes the velocities.

The constants of the construction are existential. Once one successful rational
system and its constants are fixed, they form part of one finite algorithm. This
nonconstructive existence step is compatible with a uniform many-one reduction.

### 4.4 Arithmetic-hierarchy consequence

Let a Sigma_2 predicate be written as

    exists n, for all t, R(i,n,t),

with R decidable. At stage j choose the least n <= j passing all tests t <= j,
or j+1 if none exists. If a witness exists, the least witness is eventually
selected permanently. If none exists, every finite candidate set is eventually
rejected, so the code is unbounded.

Thus the coded trajectory is bounded exactly when the Sigma_2 predicate holds.
Complementing gives Pi_2 hardness of oscillation on the same repeated-return
promise.

For the upper bound, fix an integer N. Strict witnesses that some distance
exceeds N at a nonnegative rational time are computably enumerable by finite-time
enclosures. Continuity makes rational times sufficient for a strict exceedance.
Boundedness says that some N has no such witness, a Sigma_2 condition. On the
repeated-return promise, oscillation is its complement.

**Theorem status.** This is a hand proof with computer-assisted dependencies.
Reviews A and B independently checked the reduction, both steering passages,
the uniform derivative estimates, thresholds, and promise-problem encoding.
Neither found a fatal gap. No infinite-code orbit has been machine-certified.

## 5. Exact signs and the rational-input boundary

The construction can additionally compute the exact sign, including equality, of
every rational polynomial in the initial data. At successive stages it chooses
blocks of children avoiding the roots of each nonzero polynomial in the launch
parameter. A degree-m polynomial has at most m roots, while the construction
supplies more than m+1 disjoint descendants. Strict signs persist on an interval.

This makes the limiting launch parameter transcendental. It also explains why
the stronger representation cannot prove the fraction case. The launch parameter
can be recovered rationally from the initial data. An algorithm promised a
fraction could enumerate fractions and test equality. No analogous enumeration
of the transcendental inputs exists.

For exact rational starts, the Sigma_2 upper-bound argument still applies on the
global-collision-free promise. Hardness is open. So is decidability. Note 28's
many small-denominator launches for a single long excursion sharpen the finite
picture but do not remove the infinite-intersection obstruction.

A honest statement of the boundary is therefore:

> Note 27 classifies boundedness and oscillation for approximation-program starts
> on its promise. It does not decide or classify the corresponding problems for
> exact rational starts.

## 6. Barriers to a simple global proof

### 6.1 Kept quantities and invariant regions

Notes 8 and 13 test candidate invariants at returns. Pair energy, pair spin,
outer radius, simple linear combinations, and averaging bands all fail on named
examples. A region carried strictly into itself would also conflict with the
Liouville volume constraint. A useful invariant region must have a boundary made
of whole motions.

Neighbour experiments in note 10 give quantitative obstructions. Among 94 starts
in that study, 42 had a certified neighbour within 10^-3 that escaped or hit, and
24 had one within 10^-9. A box-based invariant-region proof around those starts
must be narrower than the corresponding bound. This does not show that the
original start escapes, and it does not rule out a thin invariant surface.

The exact `j_trip` identities decompose the pair margin into far-body binding
and an oscillating tidal term. They reduce the induction to control of partial
sums of signed changes, not sums of absolute changes. Floating-point hierarchical
runs have absolute changes much larger than their net drift. Those runs are only
exploratory, but they refute the idea that one can simply sum a generic per-trip
loss bound.

### 6.2 Fixed-complexity averaging

Notes 110 and 111 give a different obstruction. Corrected binary energies of
bounded algebraic complexity cannot have uniformly superpolynomially small
instantaneous drift on an open exterior region, even when their coefficients
are fitted anew at every radius. On one fixed energy and angular-momentum level,
a degree-d polynomial correction has a quantitative lower bound of the form

    sup |D F| >= c S^(-32d-94)

when F approximates the binary energy sufficiently closely. Rational expressions
have a weaker, unspecified power bound.

These are hand proofs using algebraic first-integral classification. They concern
a supremum over an open box. They do not bound drift along one trajectory, and
they do not forbid cancellation over a complete passage. Increasing the
normal-form order as S grows remains compatible with the obstruction.

### 6.3 What these barriers do and do not say

The barrier results close naive routes, not the parent problem. They do not prove
that no invariant torus exists through a particular start. They do not exclude
an arithmetic decision procedure based on a new global principle. They also do
not transfer approximation-program hardness to rational starts. Their purpose is
to prevent repeated investment in claims already contradicted by exact examples
or fixed-complexity bounds.

## 7. Literature position

A targeted comparison found no earlier Sigma_2-completeness theorem for
boundedness of Newtonian three-body motion. This is candidate novelty, not a
priority claim.

Moore's generalized shifts simulate Turing machines in billiards and contrived
smooth potentials; the three-body problem is only suggested as a plausible home
for similar complexity. Tao constructs a Turing-complete coercive potential-well
system. Cardona, Miranda, Peralta-Salas, and collaborators prove Turing
completeness for Euler flows. These results concern different equations and
mostly reachability predicates.

Smith's large-N Newtonian construction codes infinite histories into finite-time
noncollision singularities. It is the closest Newtonian precursor but does not
classify global collision-free boundedness or oscillation. Vasiliev and Pavlov
prove nonpolynomial finite-time complexity using Sitnikov oscillations, which is
also different. Work on computable Julia sets and invariant measures supplies
computable-analysis context, not the present reduction.

Source access and remaining citation checks are itemized in
`three_bodies/leaves/note27-literature-comparison.md`. A publication version
needs a systematic citation-database search before claiming priority.

## 8. Verification ledger

| Argument | Present status |
| --- | --- |
| General decision tool | Scalar components partly machine-checked; physical and software joins remain. |
| B2 mirror confinement | Computer-assisted hand proof with exact Taylor-model enclosures. |
| Explicit finite return counts | Exact rational calculations joined to a hand dynamical proof. |
| Enclosed long trips | Computer-assisted finite-time proofs; no infinite induction. |
| Return-code dynamics | Hand proof using notes 23–26; two independent adversarial reviews. |
| Effective nested search | Hand proof based on strict validated finite-time tests. |
| Sigma_2/Pi_2 classification | Reviewed hand proof for approximation programs on the stated promise. |
| Exact rational starts | Open. Finite-word constructions do not settle infinite words. |
| Barrier examples | Mix of exact certificates, exact rational bounds, and explicitly labelled hand joins. |
| Floating-point tables | Exploratory only; never premises of a theorem. |

The strongest new claim should be read with its representation, promise, and
verification status attached. Removing any of them would overstate the result.

## 9. Conclusion

Validated computation settles substantial robust cases of the three-body
decision problem and gives detailed control of selected long excursions. The
return-code construction goes further for approximation-program inputs: it turns
the full two-quantifier boundedness distinction into a geometric coding theorem.
Its proof survives two independent adversarial readings as hand mathematics.

The central exact-rational question remains untouched. A finite denominator at
each stage is not a denominator for an infinite code. Future work must either
find a universal certificate for the remaining rational cases or introduce a
new arithmetic encoding that produces fractions directly.

## Primary local sources

Read for this draft: notes 5, 8, 10, 13 (`j-data` and `j-trip`), 21, 22, 27, 28,
37, 110, and 111; notes 23–26 through the two independent note-27 reviews;
`general_theorem.chem.py`; and the review and literature files for note 27.
External papers were compared through the access levels recorded in the
literature note. No result rests on an unread external source.
