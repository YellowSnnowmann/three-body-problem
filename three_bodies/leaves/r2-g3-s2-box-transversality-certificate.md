# R2 / G3 / S2: a box transversality certificate with explicit constants

Serves `g3-s2`, kind computation. Program:
`three_bodies/leaves/r2-g3-s2-box-transversality-certificate.chem.py` (runs; 10 theorems, 9 rest on
one `sorry`; the tenth is the scalar identity for `J`).

**Status: proved-conditional, after corrections.** The corrected lemma (section 3) is proved by hand
from textbook calculus. One worked box (section 5) is checked by the program in exact rational
interval arithmetic, with interval Newton for the exit time. The one unshown step is the enclosure
step (Picard, Gronwall form), kept as the named `sorry`
`validated_flow_and_variational_enclosure`. The statement as given needed seven corrections
(section 1). The example is a toy: it is NOT a launch at large S (section 6).

## Joins made by reading, and sources

- Hand join (textbook, not read, recalled): the three-body field is real analytic off collisions, so
  the flow `Phi` is real analytic on an open set containing the enclosed window. The enclosure
  shows all gaps positive on the window, so this applies.
- Hand join (textbook, not read): analytic implicit function theorem, intermediate value theorem,
  mean value theorem and mean value inequality on a convex set.
- Hand join (textbook, not read): Picard-Lindelof a priori enclosure and its variational form.
  This is the `sorry`. Gronwall is its quantitative form. The repo's own
  `s2-validated-segment-floor.md` holds the same step as a sorry.
- Moore, interval analysis: not read. The interval operations are written out in the program
  (outward rounding to a grid of `2^-40`, exact Fractions). Their soundness is elementary.
- `s2-transversal-exit-section.md`: headers and Parts A to D read (it is the source of the
  derivative formula and of the gap this lemma fills). Its hypotheses H-lab, H-simple and H-jump are
  about the far-body label. They do not occur here (section 1, item 6).
- `s2-validated-segment-floor.md` (headers read) and `s2-exit-margin-lipschitz.md` (headers read, the
  Jacobi formulas used). Nothing else rests on them.
- The Jacobi form of the field is the one of `s2-validated-segment-floor.chem.py` (read). The
  program does not recheck it from Cartesian form. Hand join. Its Jacobian is written by hand and
  its first-order sanity is not tested by a finite difference run here. A wrong Jacobian would make
  the variational enclosure wrong. The float run in section 5 agrees with the output, which is
  evidence and not proof.
- The reference orbit table `NODES` comes from a float RK4 run. It only chooses the data. It is not
  trusted: the defect of the polynomial through it is bounded inside the program.
- Float runs: that table, and a 40-point random check (section 5). Evidence only.

## 1. The statement as given: what is wrong or missing

1. **E and L enclosures do not enter.** The proof uses only the flow enclosure and the functions
   `I` and `J`. They matter only to say that the start lies in the repo's launch family.
2. **"At most N crossings, N computable" needs `Jmax`.** N comes from the largest `|J|` on the band,
   and from the band half-width delta. The formula is in section 3. Without a bound on `|J|` there is
   no N from the sign test alone.
3. **"Fixed sign pattern" is the alternating pattern** up, down, up, ... Both signs can occur on one
   orbit. What is fixed is that J has one sign near each crossing and the crossings alternate.
4. **The condition must be stated cell by cell** on a cover of `[0,T] x K` by enclosures. "The
   enclosure of `I` leaves the band otherwise" must be on the closed band `[S-delta, S+delta]`. A cell
   that meets the band must have a sign-definite `J`.
5. **(ii) needs existence hypotheses.** An exit time exists only if every orbit of K starts below the
   band and the enclosure at time T is above the band. Without them `tau` may be undefined on part of
   K. "Exit" is then the first crossing, and it is an upward one.
6. **`I` is a different section from the far-body distance `R`.** `I` has no label, so there is no
   jump at a hysteresis switch. H-jump and H-simple of `s2-transversal-exit-section.md` do not
   occur. But `I = S` is not `R = S`. Lower bounds on `R` do not follow from `I = S` (only
   `R <= sqrt(S/MY)`, where `MY` is the reduced mass of body 3 against the pair). The bridge from this
   section to the launch condition of S2 is a hand join, not shown here.
7. **The exit box (iii) lies on a hypersurface.** `P(K)` lies in `{I = S}`, which has dimension 7 (shown
   in section 3). A box that encloses it is a box in 8 dimensions. The next launch must be made on
   the 7-dimensional section, or use the full box.

"Analytic on K" is read as: `tau` is the restriction to K of a real analytic function near each
point of K. That is the most the argument gives on a closed box.

## 2. Setting

Planar or spatial state `z = (q, Y, u, V)` in Jacobi variables of the pair (1,2) and body 3, centre of
mass at rest. `Phi(t, y)` is the flow, `f` the field, `K` a convex box of launch states (it is
a box in `z` at time 0). Masses `m_i`, `G = 1`.

    I(z) = sum m_i |x_i|^2 = MQ |q|^2 + MY |Y|^2,  MQ = m1 m2/kappa,  MY = kappa m3/M
    J(z) = I'(z) = grad I . f = 2 MQ q.u + 2 MY Y.V   (= 2 sum m_i x_i . v_i)

The program checks the scalar identity `2 sum m_i x_i v_i = 2 MQ q u + 2 MY Y V` for masses 1,1,1.
`I` is the mass-weighted norm of the positions, and it is the same in every Jacobi labelling
(`s2-jacobi-change-map`).

**Cell data.** Take times `0 = t_0 < ... < t_n = T` and boxes `X_k` with
`Phi([t_k, t_{k+1}] x K) subset X_k`, and a box `Z_k` with `D_y Phi(t, y) subset Z_k` there.
(These come from the enclosure, the sorry.) Fix `S`, `delta > 0`, `eps > 0`.

* **(C) cell test.** For each k, either `I(X_k)` is disjoint from `[S-delta, S+delta]` (type A), or
  `J(X_k) subset [eps, inf)` (type B+), or `J(X_k) subset (-inf, -eps]` (type B-).
* **(X0)** `I(Phi(0,y)) < S - delta` for all y in K. **(X1)** `I(Phi(T,y)) > S + delta` for all y in K.
* `Jmax := max over type B cells of sup |J(X_k)|`.

## 3. The corrected lemma and its proof

**Lemma.** Assume (C). Then:

**(i)** Every orbit from K has crossings of `{I = S}` in `[0,T]` that are all transversal
(`|J| >= eps` there), their signs alternate, and their number is at most
`N = 1 + floor(T Jmax / (2 delta))`. If every band cell is B+ and (X0) holds, there is at most one
crossing, and it is upward.

Assume also (X0), (X1) (and the cells of (C) cover `[0,T]`). Then for every y in K the first zero
`tau(y)` of `I(Phi(t,y)) - S` exists, is an upward crossing, `J >= eps` there, and:

**(ii)** `tau` is real analytic near each point of K. With `X_tau` any interval with `tau(K) subset X_tau`,
`epsX = inf J` on the enclosure over `X_tau`, `G >= sup |D_y Phi^T grad I|` and `Lam >= sup ||D_y Phi||`
and `Fmax >= sup |f|` over `X_tau x K`:

    |tau(y) - tau(y')| <= (G / epsX) |y - y'|  <=  (sup|grad I| Lam / epsX) |y - y'|,
    |P(y) - P(y')|  <=  (Lam + Fmax G / epsX) |y - y'|,

where `P(y) = Phi(tau(y), y)`. Also `D P = (Id - f grad I^T / J) D_y Phi`, so `grad I . DP = 0`.

**(iii)** `P(K)` lies in the box enclosure of `Phi(X_tau x K)`. `tau(K)` lies in the interval Newton
enclosure `N(X) = m - (I(Phi(m,K)) - S) / J(X)` intersected with X, for any m in X.

**Proof.** Let C be the closed band `[S-delta, S+delta]`.

*Step 1 (sign on the band).* Let `(t,y)` have `I(t,y)` in C. The point lies in some `X_k`, and
`I(X_k)` meets C, so the cell is type B. So `|J(t,y)| >= eps`. If t is a node shared by two cells, both
enclosures contain `J(t,y)`; one cannot be in `[eps,inf)` and the other in `(-inf,-eps]`. So the
sign `sigma(t,y)` is well defined, and by continuity of J it is constant on a connected set of
times with `I` in C. Hence every zero of `I - S` is transversal, and so isolated and finite in `[0,T]`.

*Step 2 (alternation).* Let `c < c'` be consecutive zeros of `I - S`. By the intermediate value theorem
`I - S` has one sign on `(c,c')`, say positive. Then `J(c) >= 0`, `J(c') <= 0`, so by Step 1
`J(c) > 0 > J(c')`. So the crossings alternate up and down.

*Step 3 (excursion, the count).* In the same situation `J` has a zero `t*` in `(c,c')`, by continuity.
There `I(t*) > S`, and `I(t*)` is not in C (Step 1, J = 0 is excluded in C). So `I(t*) > S + delta`.
Let `t1` be the first time after c with `I = S + delta`, and `t2` the last time before c' with
that value. Then `t1 <= t* <= t2`. On `[c, t1]` the value `I` lies in `[S, S+delta]`, so inside C and
`|I'| <= Jmax` (those times lie in type B cells). So `t1 - c >= delta / Jmax`. The same on
`[t2, c']`. So `c' - c >= 2 delta / Jmax`. The negative case is the same with `S - delta`.
For crossings `c_1 < ... < c_m` in `[0,T]`: `T >= c_m - c_1 >= (m-1) 2 delta / Jmax`, so
`m <= 1 + T Jmax / (2 delta)`. If all band cells are B+, no zero of `I - S` has `J < 0`, so no downward
crossing; with (X0) the first crossing is upward, and a second would need a downward one between.
This proves (i).

*Step 4 (first crossing).* Under (X0), (X1) a zero exists by the intermediate value theorem. Before
the first zero `I < S`, so `J(tau) >= 0`, so `J(tau) >= eps` by Step 1.

*Step 5 (analyticity).* Let `F(t,y) = I(Phi(t,y)) - S`. It is real analytic near `[0,T] x K` and
`F_t = J`. Fix `y0` in K, `tau0 = tau(y0)`. Since `F_t(tau0,y0) >= eps > 0` the analytic implicit function
theorem gives an analytic `tau~` near `y0` with `F(tau~(y),y) = 0`, `tau~(y0) = tau0`. We show
`tau = tau~` on K near `y0`. Choose `eta > 0` so that `tau0 -+ eta` lie in `(0,T)` and
`I(t,y0)` is in the interior of C for `|t - tau0| <= eta` (possible since `I(tau0,y0) = S`). On `[0, tau0 - eta]` the value `I(.,y0) < S`, so
by compactness `I(.,y0) <= S - nu` for some `nu > 0`, and by continuity of the flow `I(.,y) < S` there
for y near `y0`. On `[tau0 - eta, tau0 + eta]` the values stay in C for y in K near `y0`, so
`F_t >= eps` (Step 1), `F(.,y)` is strictly increasing, with `F(tau0 - eta, y) < 0 < F(tau0 + eta, y)`
for y near `y0`. So there is exactly one zero in that interval, and it is the first zero of `F(.,y)`
and it equals `tau~(y)`. So `tau = tau~` near `y0` on K.

*Step 6 (Lipschitz).* Differentiating `F(tau(y), y) = 0`:
`d tau = - (grad I . D_y Phi) / J`, evaluated at `(tau(y), y)`. So `|d tau| <= G / epsX`. K is convex, so
for y, y' in K the map `s -> tau(y + s(y' - y))` is `C^1` on `[0,1]` with that derivative bound. This gives
the first inequality. Next `P(y) = Phi(tau(y), y)` gives
`D P = D_y Phi + f(Phi) d tau`, and `||DP|| <= Lam + Fmax |d tau|`. The same segment argument gives
the second. Since `grad I . f = J` we get `grad I^T DP = grad I^T D_y Phi - J d tau = 0`.

*Step 7 (Newton and exit box).* For y in K and `m` in `X` with `tau(y)` in `X`: the mean value theorem on
`t -> I(t,y)` gives `tau(y) - m = (S - I(m,y)) / J(xi,y)` for some `xi` between them, and `J(xi,y)` lies
in `J(X)`, positive. So `tau(y)` lies in `m - F(m,K)/J(X)`. Start from `X = [t_k, t_{k+1}]` and iterate,
intersecting. (iii) is the definition of the enclosure over `X_tau`. QED.

**What the lemma does give that was missing.** The part C formula of `s2-transversal-exit-section.md`
gives analyticity and `d tau = - dR/R'`. Here the constants are explicit: `eps` is a lower bound of
`J` from the enclosure, and `Lip tau`, `Lip P` are the formulas above. They depend on the enclosure
only.

## 4. Remarks on the statement

* **A family S (the D2 gap of the earlier note).** If (C) holds on K for one S, that S is transversal for
  every y in K at once. That is a quantitative answer to "no single S for a family" on a box. It
  need not hold on every box. A fold of `I(Phi(t,y))` inside the band makes (C) fail. Then the box is
  split, or S changed, and nothing says that finitely many boxes suffice for a launch set.
* **Hypotheses are monotone in the enclosure.** Refining the cover only helps (C). The cost of
  the enclosure is not bounded here.
* **The Lipschitz constant is a bound.** In the example it is about three times the observed
  one (section 5). It is explicit but not sharp.

## 5. The worked box

All numbers are from the program, in exact rational arithmetic. Floats appear only in printing
and in the evidence run. Masses `m = (1,1,1)`, `G = 1`, plane.

* Start (centre of K), Jacobi variables: `q = (1,0)`, `Y = (5,0)`, `u = (0,4/3)`, `V = (1/2,0)`.
  The inner pair is bound (`|u|^2 = 16/9 < 2 kappa/|q| = 4`, with `kappa = m1 + m2 = 2`, so the pair energy is negative). Body 3 is outside and moving out. The
  energy is about `-0.876` (a float; the exact sign of E is not used by the lemma).
* K: half-width `1/1000` in each of the 8 coordinates (box radius `0.00283` in the Euclidean norm).
* Section: `S = 18`, band half-width `delta = 1/2`, so the band is `[17.5, 18.5]`. At the start
  `I = 103/6 = 17.1667`.
* Window `T = 9/16`, 18 cells of length `h = 1/32`.

**Enclosure (the `sorry` stands for its truth).** Per cell: a reference orbit (quintic Hermite
polynomial through the table `NODES`); a bound of its defect `A(P(s)) - P''(s)` by 256 sub-intervals;
the deviation `delta(t,y)` enclosed by a Picard step in mean value form (`D = delta_0 + [0,h](DF . D + defect)`,
checked strictly inside) with `DF` over the reference range plus `D`; the variational flow enclosed
the same way (`ZD = Id + [0,h] DF . ZD`, strictly inside) and chained by products. All gaps stay positive
(`the_start_box_is_below_the_band` checks it on every cell box).

**Results (program output).**

| Item | Value |
| --- | --- |
| cell kinds, k = 0..17 | `AAABBBBBBBBBBBAAAA` (all B cells are B+) |
| `I` at t = 0 over K | `[17.159, 17.1743]` (below 17.5) |
| `I` at t = T over K | `[18.912, 18.9494]` (above 18.5) |
| `eps` (all band cells) | `2.929` |
| `Jmax` | `3.350` |
| N by the formula | `1 + floor(9/16 * 3.35 / 1) = 2` |
| N, all band cells B+ | exactly one crossing, upward |
| bracket cell | `k = 8`, `t_8 = 1/4` |
| `tau(K)` after interval Newton | `1/4 + [0.0031989, 0.0106998]` (width 0.0075), fixed after 3 steps |
| `epsX` on that cell piece | `3.112` |
| `Lam` (Frobenius bound of `D_y Phi`) | `4.534` |
| `G` (bound of `|D_y Phi^T grad I|`) | `7.735` |
| `Fmax` | `2.520` |
| `Lip tau` = G/epsX | `2.485` |
| `Lip P` = Lam + Fmax Lip tau | `10.80` |
| exit box widths (8 coordinates) | between `0.003` and `0.025` |

The exit box has the widths of the start box times a factor of order ten. That factor is the
enclosure wrapping, not the true growth.

The theorems `every_cell_leaves_the_band_or_has_a_definite_sign`,
`the_exit_time_is_enclosed_on_the_whole_box`, `the_lipschitz_constants_are_explicit` and
`the_exit_state_lies_in_a_small_box` check these numbers. All of them rest on the one sorry.

**Interval Newton.** It is real, in exact rationals: the base point m is the midpoint of X, `I(Phi(m,K))`
comes from the point-time enclosure on the cell, and `J(X)` from the sub-interval box. The first step
narrows `[0, 1/32]` to width 0.0081, and the next two narrow it to 0.0075.

**Float evidence (not proof).** A float RK4 run from 40 random points of K (perturbations up to
`1e-3`): every `tau - 1/4` lies in `[0.0031989, 0.0106998]`. The largest observed ratio
`|dtau| / |dy|` was `1.37` (bound `2.49`), and `|dP| / |dy|` was `3.76` (bound `10.80`). The
bounds hold on this sample, as they must.

## 6. What is not shown, and the limits of the example

1. **The sorry.** `validated_flow_and_variational_enclosure`: that the enclosures are true. The
   strict containment tests are run, and the Picard argument turns them into truth. That argument is
   textbook and not read here.
2. **The Jacobian and field by hand.** The Jacobi form and the 8 x 8 Jacobian in the program are
   hand-derived. The program does not recompute them from Cartesian form. A float agreement test
   exists only through the section 5 run. Hand join.
3. **Not a launch at large S.** `S = 18` is small. The compact family of the notes (spin slack,
   velocity box, height bound, `S >= R0`) is not used and not checked. The start only has the family's
   shape: equal masses, bound inner pair, third body outside and leaving, E negative. Nothing here shows
   a start of the notes' family, or of the S2 launch set.
4. **Cost.** The window is `T = 9/16`, short, and the box is small. The wrapping of boxes grows
   exponentially in T. For a launch at large S the window is many inner periods, and this method
   (boxes, no parallelepipeds or Taylor models) would need a much finer cover. No cost bound is given.
5. **`I = S` versus `R = S`** (item 6 of section 1). The bridge is a hand join.
6. **`P(K)` lies on a 7-dimensional hypersurface** (Step 6). Using the exit box as a launch box
   loses a dimension of room. The `Lip P` bound is still for the map on K.
7. **Next launch.** The lemma gives the exit box and `Lip P`. To certify that the exit state is
   a valid next launch one still needs the admission test (L) of the t1 ledger on that box. That
   is not done here, and nothing here controls the sum of losses over many trips (M1).
8. **Grazing.** If `J` changes sign inside the band, (C) fails. The lemma is silent there. This is
   the grazing band of `s1-compact-launch-set-interval-validation`.

## 7. Sorries and hand joins (summary)

`chemlean --sorries` lists exactly one:

    validated_flow_and_variational_enclosure   (waiting: 8 theorems)

Hand joins: Steps 1 to 7 (calculus, no program); analytic flow and analytic IFT; the Jacobi
field and Jacobian by hand; the float-chosen `NODES`; the vector form of `J = grad I . f`.

Corrected statement, in one line: under the cell test (C) with (X0) and (X1), the first crossing of
`I = S` is an analytic, upward, transversal exit on K, with `Lip tau <= G/epsX` and
`Lip P <= Lam + Fmax G/epsX` computed from the enclosure; every orbit has at most
`1 + floor(T Jmax / (2 delta))` crossings, alternating in sign.
