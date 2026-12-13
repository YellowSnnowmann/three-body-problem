# r3-k5: an exact finite check of the tie on Sigma (add or cancel)

Status: **gap (downgraded by adversarial review).** What holds: the exact table
is reproduced, and "add" follows from the reflection plus join H1 by an
identity. What does not hold: (a) the row split (row 1, row 2, radial) exists
only in model B, which is read from note 181 and not computed from the Legendre
sum, so model C (first principles) never separates the rows; (b) the p-th power
prefactor in model B "full" is the author's addition, not a quoted formula;
(c) the weight H1 is a model, not derived from notes 124/126, and the verdict
"add" is equivalent to H1 given the reflection (t_- = t_+ follows from
Psi_-(T) = Psi_+(-T) and the weight alone; conjugation is not needed); (d) the
radial row is open (section 5); (e) no F_p arithmetic was run, only Q(i).
The text below, written before review, is kept; read it with this line. The finite

oracle is exact and has no float. The result:

* Under the weights that note 127 (1) writes (real-time derivative, explicit
  division by sigma i), the two conjugate halves **add** on Sigma, for every
  row, every order j, and every prime tested. None cancels.
* Under the other reading (each derivative also carries a factor sigma, "time
  replaced by sigma times time" read as a chain rule), the halves **cancel at
  odd total derivative order**. The two readings differ in exactly that way.
* So "add or cancel" is not a property of the Legendre sum. It is the choice
  of weight for the m-th outer derivative. Section 3 derives that weight by
  hand from the homological equation: it is `(sigma i)^(-m)` with the real
  derivative. That moves the gap in the Sigma leaf toward **doubling** (not settled),
  conditional on join H1.
* The oracle does not derive the row scalars of note 181. It shows that
  their sign is the only other thing that can turn "add" into "cancel"
  (section 5). It is evidence for p in {5, 7, 11, 13}, not a proof for large p.

Check file: `r3-k5-tie-exact-finite-model-check.chem.py`. `chemlean` prints
"ok (11 assertions, 6 theorems; resting 2 on assumptions)". `--sorries` lists
nothing. The program runs in two seconds and prints the tables of section 4.

## Joins by reading and sources

Joins that no program here checks:

* H1. **The weight.** The m-th outer derivative comes with `(sigma i)^(-m)`
  and the real-time operator B0, with no sigma inside B0. Section 3 derives it
  from a model of the normal form step (a bracket with the outer generator Z2
  acts as -A B0; each division is by the frequency i sigma p). Note 127 (1)
  and note 177 (1) write it so. It rests on that model, which I did not
  rederive from notes 124 and 126.
* H2. **The data on Sigma:** A = C, D = -J, N2 = 0, and J, D conjugate.
  From note 187 sec 2 and the leaf `r2-g6b-sigma-symmetric-set-classification`
  (read). The program does not use A = C as an input. It builds the real
  orbit and checks the symmetry of the series it gets.
* H3. **The formulas.** Model A is formula (1) and (2) of note 127 as
  written, for equal masses. Model B is the table in note 181 sec 2 (three
  functions, and "one extra derivative" for rows two and three). I did not
  rederive either. The scalars in front of each row (nonzero, "independent of
  j") are not computed here.
* H4. **Truncation in model C.** Only l up to p+5 is summed. Each l is a
  separate reflection-symmetric real term, so the verdict is the same term by
  term. The tail is not summed, and convergence is not shown.
* H5. **The inner orbit.** Model A takes an exact Kepler orbit with a = mu = 1,
  at periapsis or apoapsis, so that h_sigma = (r - 1)/2 and
  g_sigma = (1, -sigma i s, 0)/2, s = sqrt(1 - eps^2). The identity
  a.a = 1 for a = g/h is asserted exactly in the program. The normalisation
  A = mu = 1 matches h^2 = g^2 from note 127 sec 4 ("g^2 = h^2").

Sources:

* Notes 127 (all), 181 (sections 1 to 5), 187 (sections 1 to 3), 129 (the lines
  on (3), (4)), 177 (section 1): **read**.
* Leaf `r2-g6b-sigma-symmetric-set-classification` sections 5 and 6: **read**.
  Leaf `r3-k5-tie-pole-comparison-on-G-eq-F`: not read beyond its docstring.
* Notes 122, 124, 126, 128 (parabolic chart): **only quoted** through 127,
  181, 187. Nothing rests on them beyond H1, H3.
* No outside source. No float anywhere.

## 1. What is computed

The task asks for the order-p coupling "without labelling harmonics by
sigma". Three models were run. Each splits a **real** quantity into the two
halves that are complex conjugates of each other, and compares them as numbers.

Common setting. The outer flow is the exact central flow of note 128 and 187
with K = 2: `Y(u) = (1 - u^2) N + 2 u P`, `R = 1 + u^2`, `T = u + u^3/3`,
`V = dY/dT = Y_u / R`, so Y.V = 0 at T = 0 and `z = 2P`, `z^2 = 4 = 2K`. All
arithmetic is in Q(i), as exact fractions. Taylor series in T are kept through
T^9 (reversion of T(u), exact). Derivatives at T = 0 are `m! * coefficient`.

Launches (all rational):

* Sigma_l: N = (3/5, 0, 4/5) or (5/13, 0, 12/13), P = e2. Here l = 0,
  N2 = 0, Y.V = 0.
* Sigma_n: N = e1, P = (0, 3/5, 4/5) or (0, 5/13, 12/13). Here n = 0.
* p in {5, 7, 11, 13}. Orders j = 0 to 6.

### Model A: the literal residue of note 127 (1), equal masses

For sigma = +-1 take `Q_sigma = -m S(x)/R + 3 (a.V)^2 / 2`, `x = a.Y/R`,
with S(x) from note 127 (b_k = binom(2k,k)/4^k, d = (p-1)/2). The residue is

    t_sigma(j) = (sigma i)^(-j) h^p (B0^j Q_sigma)(e, z),   j! * [T^j] Q_sigma.

Inner orbit: eps in {3/5, 5/13}, periapsis or apoapsis (H5), m = 1, c = 1.
The common real factor `-4cm(-A)^j/(fm)` is left out. It is the same for both
signs. 48 runs.

### Model B: the three row functions of note 181

With the circular frame `g_sigma = (1, -sigma i, 0)/2` and `G_sigma = Y.g_sigma`:

* row 1: `R^2 / G_sigma^3`, j derivatives;
* row 2: `R / G_sigma`, j+1 derivatives (the "extra derivative");
* radial: `1/R`, j+1 derivatives.

Each is run bare and with the p-th power prefactor `G_sigma^p R^(-2p)`
differentiated honestly (so the factor p that the first derivative of a p-th
power gains is not discarded).

### Model C: from first principles

The real function is `U(theta, T) = sum_l M_l R^(-l-1) P_l(c)`,
`c = (Y1 cos(theta) + Y2 sin(theta))/R`: the Legendre sum over a circular
inner orbit, tide l = p to p+5. Put z = e^(i theta). With
`G_+ = (Y1 - i Y2)/2`, `G_- = (Y1 + i Y2)/2`, `c = (G_+ z + G_- / z)/R`.
The coefficient of z^p and of z^(-p) is read off the exact binomial expansion
of each `c^k`. Nothing is labelled: the two coefficients are the two halves of
the real function. Masses: equal (M_l = 2^(-l), even l) and 1:2
(M_l = a1 a2^l + a2 (-a1)^l, a1 = 1/3, a2 = 2/3).

## 2. Results (exact; all asserted in the program)

Letters per order j: a = the two halves **add** (t_+ = t_-), c = they
**cancel** (t_+ = -t_-), z = both are zero. Left: weights `(sigma i)^(-m)` with
the real derivative (H1). Right: the signed reading (extra sigma^m).

| Model | rows or case | real-time (left) | signed (right) | runs |
|---|---|---|---|---|
| A | all Sigma_l, Sigma_n, 3 inner orbits, 4 primes | aaaaaaa | acacaca | 48 |
| B | row 1, bare and full | aaaaaa | acacac | 32 |
| B | row 2, bare and full | aaaaaa | cacaca | 32 |
| B | radial, full | aaaaaa | cacaca | 16 |
| B | radial, bare | zazaza | zazaza | 16 |
| C | unequal masses 1:2, tides p..p+5 | aaaaaaa | acacaca | 16 |
| C | equal masses | zzzzzzz | zzzzzzz | 16 |

Orders j = 0..6 for A and C, 0..5 for B. The pattern is the same for every
launch, every prime in {5, 7, 11, 13} and both branches. Per prime it is the
same, so the full table (row, p, launch) is the table above repeated.

Checks that hold in every run (asserted):

* `Y.g_-` as a series is the plus series at reversed time:
  `Psi_-(T) = Psi_+(-T)`, coefficient by coefficient.
* `Psi_-` is the complex conjugate of `Psi_+` (the real-sum fact).
* Therefore each coefficient c_m of Psi_+ is real for even m and imaginary for
  odd m, and `i^(-m) c_m` is real for all m.

Two readings of the zeros:

* Radial, bare: the function 1/R is even in T, so its odd derivatives vanish
  at T = 0. With the extra derivative, j even gives an odd derivative: zero.
  This is an artefact of dropping the p-th power, not a cancellation.
* Equal masses in model C: only even l are present. A frequency-p harmonic
  with p odd needs odd l (P_l(c) has the parity of l in c). So the circular
  p-th harmonic is exactly zero, as the notes say ("the odd moment vanishes";
  the equal-mass residue starts only through the eccentric corrections of
  model A).

Sample exact numbers (Sigma_l, N = (3/5, 0, 4/5), bare rows, any p; both
halves are equal real numbers at each j):

| j | row 1 `(sigma i)^(-j) (R^2/G^3)^(j)` | row 2, m = j+1 | radial, m = j+1 |
|---|---|---|---|
| 0 | 1000/27 | 100/9 | 0 |
| 1 | 10000/27 | 1640/27 | 2 |
| 2 | 370000/81 | 15200/27 | 0 |

(Each cell is t_+ = t_-. The sum of the pair is twice the cell.)

Mod p (NOT run: the program does only Q(i) arithmetic; the statements in this
paragraph on vanishing mod p for p = 11, 13 are unchecked and rest on nothing).
The values have denominators that are powers of 2, 3, 5, 13. For
p = 7, 11 they reduce, and the two halves agree mod p, because they are equal
in Q(i). A residue can vanish mod p (it does at some j for p = 11, 13); then
"add" and "cancel" cannot be told apart mod p. The exact verdict is the
verdict over Q(i), and it does not depend on p.

## 3. The weight, by hand (join H1)

Take a real Hamiltonian that is a sum of inner-phase harmonics,
`H = sum_sigma e^(i sigma p theta) Psi_sigma(T)` with `Psi_- = conj(Psi_+)`.
Let theta advance at a constant rate (the inner mean motion, set to 1) and let
the outer variables move by the real flow with generator B0. The first normal
form step solves

    d_theta chi + ... = H,   chi_sigma = Psi_sigma / (i sigma p).

Each further order has the bracket of the previous generator with the outer
generator Z2, which acts on outer functions as the real operator -A B0. The
only sigma in each such step is the division by the frequency
`i sigma p`, because `d_theta e^(i sigma p theta) = i sigma p e^(i sigma p theta)`.
Hence the m-th term of harmonic sigma is

    (-A B0 / (i sigma p))^m  Psi_sigma / (i sigma p),

with B0 the same real operator for both signs. This is the weight
`(sigma i)^(-m)` of note 127 (1). There is no way for B0 to pick up sigma:
the outer flow does not depend on which inner harmonic is being solved. A
signed derivative would mean running the outer time backwards for the minus
harmonic. That is not in the model.

What note 181 sec 2 calls "time replaced by sigma times time" describes the
**function** `Phi_sigma`, not an extra derivative sign. The program shows what
the extra sign would do (right column): odd orders cancel. A leaf that uses
both the function reflection `Phi_-(T) = Phi_+(-T)` and a signed derivative
counts the sign twice. That is the mix-up the round 2 review found in section
6 of the Sigma leaf.

## 4. The general argument (for every p and j), proved from the symmetry

Fix the weights of H1. Suppose, for one row, that

1. `Psi_-(T) = Psi_+(-T)` (outer reflection), and
2. `Psi_-(T) = conj(Psi_+(T))` (real data, real sum).

Then with `c_m` the Taylor coefficients of `Psi_+`: `(-1)^m c_m = conj(c_m)`,
so c_m is real for even m and imaginary for odd m. Hence `i^(-m) c_m` is real.
The plus term is `t_+ = i^(-m) c_m m!` times the real scalar of the row. The
minus term is its conjugate, so it equals t_+ when the scalar is real.
**The halves add at every order, for every p.** (Theorem
`plus_term_is_real_when_coefficients_alternate_in_phase`, `conjugate_pair_adds_iff_the_plus_term_is_real`,
`weights_flip_with_reflection_so_halves_are_equal`.) The reflection (1) is
proved on Sigma from `F = G` in the theorem
`the_two_quadratics_are_reflections_of_each_other_on_sigma` and from the
oddness of T(u). The conjugation (2) is that J, D are conjugate (H2).

Under signed weights the same data give `t_- = (-1)^m t_+`: odd total order
cancels, as the right-hand column shows
(`signed_derivative_weights_cancel_odd_orders`).

What is **not** covered: this needs the row scalar to be real. It is the next
point.

## 5. What would still turn "add" into "cancel"

Everything above fixes the functions. The row scalar `kappa_sigma` multiplies
each. For a real sum it satisfies `kappa_- = conj(kappa_+)`. So:

* if kappa_+ is real, the halves add (Section 4);
* if kappa_+ is purely imaginary, the halves cancel at every order;
* otherwise they neither add nor cancel (the sum is 2 Re of the plus term).

The Sigma leaf and K1 assert that kappa is real and the same for both signs.
The oracle supports it for the **leading-order** scalars it can compute:
in model C the plus coefficient has a real constant (the Legendre coefficients
`(l-m)!/(l+m)! P_l^m(0) P_l^m(n)` are real), and model A uses the real
polynomial S. It does **not** compute the radial scalar of round 2,
`c_+ - c_- = -i c (M_p/p) N_1(t^p)`. That difference is purely imaginary
(a nonzero i times a real number) unless N1 = 0 or p is a Wieferich-type prime of
the mass ratio (ROUND2.md and r2-g6b-cplus-minus-nonzero-A-a-B1.md; not rechecked here). By the rule above, that part of the radial scalar would
**cancel** the two halves in the radial row. This is not a contradiction with
the table: the table fixes the scalar at 1, and the cancellation from that
part comes from the scalar and not from the function. The radial row on Sigma
therefore **cannot** be called "added" until that scalar's phase is
rederived. The first two rows have real scalars at the orders where they start
(nothing in the notes says otherwise).

I did not derive that scalar. It needs the note 177 sums with the moment
M_p / p, which the oracle's truncated l-sum (H4) does not reach, since it keeps
M_p as a rational number and not as a p-adic quantity.

## 6. Verdict per row

| Row | Weight rule (H1) | Verdict, exact (p = 5, 7, 11, 13) | Condition |
|---|---|---|---|
| row 1, `R^2/G^3` | `(sigma i)^(-j)` | add, all j | scalar real |
| row 2, `B0(R/G)` | `(sigma i)^(-(j+1))` | add, all j | scalar real |
| radial, `B0(1/R)` | `(sigma i)^(-(j+1))` | add, all j (full), zero at even j (bare) | scalar phase **open** |
| signed reading (not derived) | extra `sigma^m` | cancel at odd m | refuted by H1 |

## 7. What this means for the Sigma leaf

* The gap in section 6 of `r2-g6b-sigma-symmetric-set-classification` is
  closed in favour of doubling, **conditional on H1**, for rows one and two.
  The leaf's remark that "double against cancel is the parity of the
  constant" is right, and the oracle shows the parity of the function is not
  the issue: functions alone always double (section 4).
* The leaf's K1 should add one line: the scalar of the radial row must be
  checked for a factor i (section 5), since a purely imaginary scalar there
  would cancel that row. The pole comparison of note 187 (one quadratic) needs
  rows one and two only, plus the order-three pole at +-i from the radial
  function. If the radial scalar cancels, the comparison still has rows one
  and two, so the contradiction is not lost, but the leaf's last step (c3 = 0
  from the pole at +-i) must be redone. This is a pointer, not a proof.

## 8. Reduced statements

No open step of this leaf is a `sorry`. The statements left outside it:

* R1. Rederive H1 from notes 124 and 126, as a bracket calculation (the
  homological step above is a model of it, not a copy).
* R2. Compute the phase of the three scalars of note 181 from note 177 (the
  sums with M_p/p), at least for the radial row.
* R3. Run model A with unequal masses (needs the row structure of note 181
  rather than the single Q_sigma of note 127).
* R4. Extend the finite check to p = 17, 19 and to launches that are not
  rational points of a conic (the code is exact, so only run time matters).
* R5. Show the sum over l in model C converges; I summed to l = p + 5.

I did not run the full tests, ruff, or `--sorries` on `general_theorem.chem.py`,
as the task instructed.
