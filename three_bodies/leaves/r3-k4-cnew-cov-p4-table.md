# r3-k4-cnew-cov-p4-table

Status: **proved-conditional**. The statement about the potential (c_n, U_n, each term
(n, j) of the table, all n) is **proved** below. The step to the means m2, m3, m4, T, Lambda and
to the Hamilton rows is **reduced** to the label-covariance of the rest of the h24 pipeline,
which this note does not redo (join J3). Program:
[r3-k4-cnew-cov-p4-table.chem.py](r3-k4-cnew-cov-p4-table.chem.py). `uv run chemlean` on it
runs with no failure and `--sorries` lists two items, J1 and J3.

## Sources, and joins made by reading

- [r2-g5-multipole-parity-table](r2-g5-multipole-parity-table.md), sections 1 to 4. **Read.**
  Definition of U_n, the Theorem (U_n polynomial in b, j <= n, j = n mod 2), the p^4 table.
- [h24](h24-slow-row-correction-terms.md), section 2. **Read.** c_2, c_3, c_4 and the offsets.
- Legendre parity P_n(-t) = (-1)^n P_n(t). Textbook (Jackson ch. 3). **Quoted, not read this
  session.** The program checks it through Bonnet's recurrence for n <= 10.
- [Note 105](../notes/105-b-trip-impulse.md). **Not read.** Nothing rests on it. The general
  c_n below is derived from the offsets quoted in h24, not read from note 105.

Joins that no program checks:

- **J1.** The all-n proof (sections 2 and 3). The program does n = 2..10.
- **J2.** The step "the pair with labels swapped is the same pair with q reversed" is an
  identity of positions, written out in section 1. It is not a program theorem except through
  the moment identity in the program's first theorem.
- **J3.** Everything after the potential (section 6): the means m2, m3, m4, T, Lambda and the
  Hamilton rows. Covariance of those needs the frame, the W-weights, the H21 canonical change
  and the finite-circuit averages to be covariant. Not shown here.

## 0. Two corrections to the task text

1. **The form of c_n.** From the offsets (mass beta at -alpha q, mass alpha at +beta q,
   alpha + beta = 1, nu = alpha beta), the n-th moment about the centre is

       beta (-alpha)^n + alpha beta^n  =  nu ( beta^(n-1) + (-1)^n alpha^(n-1) ),

   because the Legendre term of the body at -alpha q is `alpha^n |q|^n P_n(-qhat.N)` and
   P_n(-t) = (-1)^n P_n(t). So

       c_n = nu ( beta^(n-1) + (-1)^n alpha^(n-1) ).

   This gives c_2 = nu, c_3 = nu(beta^2 - alpha^2) = -nu(alpha - beta) and
   c_4 = nu(alpha^3 + beta^3), as in h24. (The form with alpha and beta exchanged, which the
   program of r2-g5-multipole-parity-table uses in one docstring, has the wrong sign of c_3.
   That docstring is not used by any theorem there; it is a typo, left as is since I may not
   edit that file.)
2. **"Parity (-1)^(n+j)".** `P_{n,j}` is homogeneous of degree j in b, so
   `P_{n,j}(-b) = (-1)^j P_{n,j}(b)` holds for any j. The content of the Theorem is that
   only j = n mod 2 occur. So for the allowed terms `(-1)^(n+j) = +1`. The term (n, j) of
   `c_n U_n` changes by (-1)^n (swap) times (-1)^j (flip of b), which is +1. That is the
   correct reading of "paired with the factor that flips u".

## 1. The swap is q -> -q

After alpha <-> beta the pair has mass alpha at -beta q and mass beta at +alpha q. That
is the old pair with q replaced by q' = -q. The vector q' = -q is the old orbit turned by pi
in the orbit plane (in a plane, -I is the quarter turn twice). It is a Kepler orbit of the same
a, the same mean anomaly at each time, and eccentricity vector b' = -b. The outer
direction N, R, and the time are unchanged. The frame statement "(b -> -b, u -> -u, i, g
fixed)" is the same map written in the coordinates of the h24 frame, where b = p^2 u.

## 2. The theorem for all n >= 2

**Claim A.** `c_n(beta, alpha) = (-1)^n c_n(alpha, beta)`.
Proof. Put alpha <-> beta in the formula: `nu(alpha^(n-1) + (-1)^n beta^(n-1))`. Multiply
the original by (-1)^n: `nu((-1)^n beta^(n-1) + alpha^(n-1))`. These are equal. QED.
(Program: polynomial identity in alpha, n = 2..10.)

**Claim B.** `U_n(-b; N) = (-1)^n U_n(b; N)`.
Proof, without any change of the integration variable. By definition
`U_n(b; N) = mean over the mean anomaly M of G_n(q(M; b), N)`, with G_n(q, N) = |q|^n P_n(qhat.N)
(Lemma A of r2-g5). By section 1, `q(M; -b) = -q(M; b)` for every M. Then
`G_n(-q, N) = |q|^n P_n(-qhat.N) = (-1)^n G_n(q, N)` by Legendre parity. Average over M. QED.
(This is the same as step 4 of r2-g5 section 3, where it is done by F -> F + pi. Either
proof uses P_n(-t) = (-1)^n P_n(t) and nothing else. Program: the recurrence parity
`G_n(-T, r^2) = (-1)^n G_n(T, r^2)` for n <= 10, and `U_n(-b) = (-1)^n U_n(b)` for n <= 10 by
the independent Kepler average, not by the parity proof.)

**Claim C.** The product `c_n U_n(b; N)` is invariant: the swap multiplies c_n by (-1)^n and
flips b, which multiplies U_n by (-1)^n. The squares of the signs are 1. QED.

**Claim D, the terms.** By the Theorem of r2-g5, `U_n = sum_j P_{n,j}`, over j <= n with
j = n mod 2, each `P_{n,j}` homogeneous of degree j in b, so `P_{n,j}(-b) = (-1)^j P_{n,j}(b)`.
Claim B is then the statement `(-1)^j = (-1)^n` for the allowed j, which the Theorem
supplies. Term by term: under swap and flip the term `c_n P_{n,j}` is multiplied by
`(-1)^n (-1)^j = +1`. Applying Claim B to the term and not to the sum is legitimate because
a polynomial in b of fixed degree j is determined by its restriction to rays, and the
homogeneous parts of both sides of Claim B are compared degree by degree.
(Program: for n = 2..10, every degree present has `P_{n,j}(-b) = (-1)^j P_{n,j}(b)` and
`(-1)^(n+j) = +1`, and the four table terms (2,0), (2,2), (3,1), (4,0) are nonzero and each
invariant.)

**The p^4 table.** The pairs (2,0), (2,2), (3,1), (4,0) are the only terms of relative
order at most p^4 (r2-g5, section 4). Claims C and D cover them and, since they are proved for
every n, every row of the table at every order p^(4k), with no case check: (3,3), (4,2), (5,1),
(6,0) at p^8, and so on. The signs seen for n = 2, 3, 4 are the cases of (-1)^n in Claim A:
c_2 and c_4 fixed (ratio c_4/c_2 fixed), c_3 reversed (kappa = c_3/c_2 reverses). The
program confirms these three, with `c_n` as a polynomial identity.

## 3. What the consequence for the potential says

The averaged potential of the outer body, `sum_n c_n U_n(b; N) / R^(n+1)`, is unchanged by the
swap-and-flip, termwise, for every n, and so is the sum (given absolute convergence for
R > 1 + e, which r2-g5 section 5 shows up to O(p^10)). This is the statement "potential
invariant". The tail estimate needs nothing new, since each term is invariant before summing.

## 4. The Hamilton rows

Rows 1 and 2 are the Hamilton equations of the averaged potential in coordinates in which b
(or u) is a canonical coordinate. The flip `(b, u) -> (-b, -u)` (and its conjugate momentum
likewise) is a linear map with matrix -I on each canonical pair, which is **symplectic**. It
fixes time. If a Hamiltonian is invariant under a symplectic map, its Hamilton equations are
covariant under that map. So, for the potential part, Claim C gives covariance of the rows for
every n. This uses that the conjugate coordinate to u is also flipped; for the h24
coordinates (u, v with v conjugate to u) the identification of v is **not shown in this note**
and is part of J3.

## 5. Refutation check

Nothing in sections 1 to 4 is false. The only way the statement could fail is the form of
c_n (section 0, point 1), and for that the h24 values c_2, c_3, c_4 fix the form. The program
checks the form against those three.

## 6. What is left (J3)

The task asks to conclude covariance of m2, m3, m4, T and Lambda at every order p^(4k). Those
are not functions of the potential alone. They also use the frame, the W-weights,
the canonical change (H21), the second-order averaging, and the finite-circuit averages, in
which labels may enter (through nu only, or through c_3 and kappa). What this note proves:

- every potential term c_n P_{n,j} / R^(n+1) is invariant, so **the multipole input to each
  mean is label-covariant**, for all n and all orders;
- `kappa = c_3/c_2` reverses and `c_4/c_2` and nu are fixed, **for all n** in the sense of
  Claim A.

What it does not prove: that the maps from the potential to the means (h24 section 3, the W
weights, Q-powers) commute with the flip. The W weights depend on the outer geometry only,
which the swap does not touch, so they should; this is **not shown** (H1 and H3 of h24, and
the items (a) to (d) of r2-g5 section 7).

So the correct form of the lemma is: *the potential, term by term for all n, is covariant
(invariant); the multipole contribution to m2, m3, m4, T, Lambda is therefore covariant at
every order p^(4k) provided the downstream pipeline is.* The last clause is the sorry J3.

## 7. Check list (what the program shows)

1. Offsets give `beta(-alpha)^n + alpha beta^n = nu (beta^(n-1) + (-1)^n alpha^(n-1))` for n = 2..10, polynomial in alpha.
2. `c_n(beta) = (-1)^n c_n(alpha)` for n = 2..10, as a polynomial identity.
3. c_2, c_3, c_4 equal the h24 values.
4. `G_n(-T, r^2) = (-1)^n G_n(T, r^2)`, n = 2..10, through Bonnet's recurrence.
5. `U_n(-b) = (-1)^n U_n(b)`, n = 2..10, exact rational arithmetic on the Kepler average.
6. The two ways of writing the flip agree (every monomial has j = i mod 2).
7. The product `c_n U_n` is invariant, n = 2..10.
8. Every degree j present has `P_{n,j}(-b) = (-1)^j P_{n,j}(b)` and `(-1)^(n+j) = 1`.
9. The four terms of the p^4 table are nonzero and each invariant.
10. kappa reverses, c_4/c_2 and c_2 are fixed.
