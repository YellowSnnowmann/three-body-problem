# r3-k7-clock-regularised-ode: the inner equation in the clock tau (serves k7-clock, kind computation)

Status: **proved-conditional.** The statement is true as written, with f = (1 - rho) r + r B
and B = q.T (plus sign). The algebra is checked by
[the program](r3-k7-clock-regularised-ode.chem.py); the calculus (chain rule, product rule,
regularity, linear ODE) is by hand here and stands as four named sorries.

## Joins by reading, and sources

* **J1 (hand).** r^2 = q.q gives r r' = q.u, so r' = y/r and dr/dtau = r r' = y. Sorry in program.
* **J2 (hand).** y' = |u|^2 + q.u' = U - 1/r + B. Sorry in program.
* **J3 (hand).** Regularity of r in tau. Sorry in program.
* **J4 (hand).** Closed form of k and linearity. Sorry in program.
* **Sources.** `r2-g6a-clock-lemma.md` J2 and section 3: **read** (the claim is checked here,
  not assumed). `r2-g6a-kepler-identities.md`: its status was read, its proof **not audited**;
  nothing here rests on it. Note 89 section 4 **not re-read**. Stiefel-Scheifele (regularised
  Kepler problem): **not read**; nothing rests on it, the derivation below is self-contained.
* No float is used.

## Statement

Let q, u be C^1 with q' = u, u' = -q/|q|^3 + T, T continuous, r = |q| >= d > 0 on [0,7].
Put tau(t) = int_0^t ds/r(s), rho = 2/r - |u|^2, y = q.u, B = q.T, f = (1 - rho) r + r B.
Then (i) dr/dtau = y; (ii) r is C^2 in tau and r_tautau + r = 1 + f; (iii) with
k = 1 + (r0 - 1) cos tau + y0 sin tau, delta = r - k solves delta'' + delta = f,
delta(0) = delta'(0) = 0.

## Proof

**Clock.** 1/r is continuous and positive on [0,7], so tau is C^1 with tau' = 1/r > 0. It is a
strictly increasing bijection onto [0, T*], and its inverse t(tau) is C^1 with dt/dtau = r.
So d/dtau = r d/dt on C^1 functions.

**(i).** r is C^1 in t since r = sqrt(q.q) and q.q > 0. From r^2 = q.q, 2 r r' = 2 q.u, so
r' = y/r. Then dr/dtau = r r' = y.

**(ii).** y = q.u is C^1 in t: q' = u is C^1 and u' is continuous, so q.u has derivative
u.u + q.u'. With u' = -q/r^3 + T and q.q = r^2:

    y' = U - q.q / r^3 + q.T = U - 1/r + B,     U = |u|^2.

Now y(tau) = y(t(tau)) is C^1 in tau (composition of C^1), so r_tau = y is C^1 and r is C^2 in
tau, with

    r_tautau = dy/dtau = r y' = U r - 1 + r B.

Use rho = 2/r - U, so U r = 2 - rho r. Then r_tautau = 2 - rho r - 1 + r B = 1 - rho r + r B, and

    r_tautau + r = 1 + (1 - rho) r + r B = 1 + f.

The program checks this step as a polynomial identity (`second_derivative_in_the_clock`),
after multiplying by r: given r > 0, rho r = 2 - U r, y' r = U r - 1 + B r.

**Sign check.** The plus sign on r B is right, with B = q.T and the equation u' = -q/r^3 + T.
The force term T enters y' through q.u' = -1/r + q.T. If one wrote f with -r B, the two
versions differ by 2 r B, which is not zero for B != 0 (`sign_of_the_forcing_term`). So the
sign convention is part of the statement: a dictionary that defines the perturbation as
q'' = -q/r^3 - T' would have B' = q.T' = -B, and f = (1 - rho) r - r B'. With the stated
convention q'' = -q/r^3 + T, nothing needs correction.

**(iii).** k(tau) = 1 + (r0 - 1) cos tau + y0 sin tau has k'' = -(r0 - 1) cos tau - y0 sin tau,
so k'' + k = 1. k(0) = 1 + (r0 - 1) = r0, k'(0) = y0 (k' = -(r0-1) sin tau + y0 cos tau).
Since r(0) = r0 and r_tau(0) = y(0) = y0 by (i), delta = r - k has delta(0) = 0,
delta'(0) = y0 - y0 = 0, and delta'' + delta = (1 + f) - 1 = f. Linear, so subtraction is exact.

## Remarks

* rho0 = 1 is **not used** in (i) to (iii). It enters only in how small f is (via
  |rho - 1| < 15 lambda in the clock lemma), not in the ODE. The leaf's hypothesis "rho0 = 1"
  in (iii) is harmless but unneeded for the identities.
* rho is not constant when T != 0, so f carries (1 - rho) r as well as r B. For T = 0, rho is
  constant (energy), and f = (1 - rho) r.
* Only the equation of motion on [0,7] with r >= d is used. No bound on T, no bootstrap.
* The identity r_tautau + r = 1 + f is exact. No approximation is made anywhere.

## What the program shows, and what it does not

`uv run chemlean` says "not finished (6 theorems; resting 2 on sorry, 4 on assumptions)".
`--sorries` lists the four steps J1 to J4 under `calculus_joins`. Each is textbook calculus,
shown above by hand in this file; none is checked by a program. The polynomial identities
(second derivative, sign, closed form of k, delta equation) are checked.

## Result

Proved-conditional on the four hand calculus joins. The statement needs no correction. The
sign and normalisation of T and B match: f = (1 - rho) r + r B with B = q.T and
q'' = -q/r^3 + T.
