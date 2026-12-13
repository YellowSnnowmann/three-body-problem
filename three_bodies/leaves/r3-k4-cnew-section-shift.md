# r3-k4-cnew-section-shift

Round 3 leaf, k4-cnew. Kind: computation. Serves hand step R1 (i) to (iii) of the
[source ledger](r2-g5-source-ledger.md), section 6.
Program: [r3-k4-cnew-section-shift.chem.py](r3-k4-cnew-section-shift.chem.py).
`uv run chemlean` on it says "not finished (19 theorems; resting 5 on sorry)". `--sorries` lists
S-torque, S-ripple, S-other, S-spin, S-cross, and nothing else.

## Joins made by reading, and sources

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 3. **Read** this attempt: the frame (section 2),
  the equation `D0 C` and the rate `dC/dtheta = -2 a0 p^3 W x y + O(p^5)` (section 3), and `dH/dt = d_theta <Psi> / rho`.
  The scale `P0` is read off its (3), not rederived.
- [r2-g5-source-ledger](r2-g5-source-ledger.md), sections 5 to 8. **Read.** Its S7b and R1 are the source of this leaf.
- [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md) section 6. **Read.** Gives `delta C = O(p^6)`.
- Newtonian quadrupole `Psi_2 = gamma a^2 P2(q.N) / R^3`. **From memory**, used only as a check of `P0`, not as a premise.
- No outside paper is used.

Joins that no program checks (each is a named `sorry` in the program):

1. **S-torque.** `dH/dt = d_theta Psi / rho` for the instantaneous `Psi`, not only for the mean. Note 183 states
   it for the mean. Here it is argued from the invariance of `Psi` under a common rotation and the exact conservation of `L`.
2. **S-ripple.** `C_old - C_new` is the zero-mean (in the inner longitude) primitive of the oscillating part of `dC/dt`,
   up to `O(p^12)`. This is what the generator of note 183 (1) means. The slow terms of the integration by parts cost `O(p^9)`.
3. **S-other.** The other parts of the ripple at the section are `O(p^8)` or smaller. Sizes only, constants not carried.
4. **S-spin.** `theta_old - theta_new` at one point equals the `g` component of the spin-direction ripple over `l`, up to `O(p^8)`.
5. **S-cross.** `dC_new/dtheta = -2 a0 p^3 W x y + O(p^5)` uniformly on the graph region. Note 183 states it.
6. The graph region has `|A| <= A_max < 1`, so `W` is bounded above and below. The band as written has `|A| < 1` only.

## Verdict

**proved-conditional, with one part corrected.** (a), (c), (d) hold, with explicit leading terms, given joins 1 to 4 and 6.
(b) is false as written for the physical `C_old` (its slope at `y = 0` is `p^4`, not `p^5`). It is true for `C_new`, and the
bridge only needs it for `C_new`. The corrected statement is in section 5. Nothing is weakened: the size `O(p^7)` of
the crossing and `O(p^5)` in `v` stand.

Notation: `lam` is the inner longitude from `i` toward `g`, `n = I^-3 = 1 + O(p^2)`, `W = 1 + X x + Y1 y`
(at the section `W = 1 + X`), `K = 1 + gamma`, `a0 = 3 gamma / (4 sqrt K)`, `sigma = nu sqrt K / (2 gamma)`,
`c = k.m = sigma p (1 + O(p))`, `thetadot = sqrt K p^3 W^2 (1 + O(p))`.

## 1. Frame and orientation

From note 183 section 2: `f = (k - c m)/l`, `g = m x f`, `i = (m - c k)/l`, `N = x f + y g`. The program checks
at twelve exact rational points of the circle, and by the Gram algebra in general (`(k-cm).(m-ck) = -c(1-c^2)`):

    f.i = -c,  g.i = 0,  f.k = l,  i.k = 0,  k x i = -g,  k x g = i,  i x g = -k.

So `N.i = -c x`, `N.g = y`, `N.k = l x`. At the section `x = 1`, `y = 0`: `N = f`, `N.i = -c`, `N.g = 0`.

**Orientation.** The inner orbit is `q = cos lam i + sin lam g`, so `q x dq/dlam = i x g = -k`. The inner spin
`s` is along `+k`, so `q x qdot` is along `+k`. Hence `dlam/dt = eps n` with `eps = -1`. The sign of `eps` decides the sign of
the cosine term below. It does not change any size.

## 2. The ripple of the quadrupole

For the circular inner orbit, `(q.N)^2 = (N_i^2 + N_g^2)/2 + (A0 cos 2lam + B0 sin 2lam)/2`, with
`A0 = c^2 x^2 - y^2`, `B0 = -2 c x y`. With `Psi_2 = P0 P2(q.N)`:

    Psi_2 = const + (3/4) P0 (k.N)^2 * (-1) + (3/4) P0 (A0 cos 2lam + B0 sin 2lam).

The program checks (theta derivatives, `x' = -y`, `y' = x`, `c` held):

    A0' = -2 (1 + c^2) x y,     B0' = 2 c (y^2 - x^2),
    section:  A0' = 0,  B0' = -2 c,   A0'' = -2 (1 + c^2).

**The scale.** Matching the mean part `-(3/4) P0 (k.N)^2` to note 183 (3), `dC/dtheta = -2 a0 p^3 W x y`, through
`dC/dtheta = -(1 + C/(rho H)) d_theta Psi / thetadot`, gives `P0 = (4/3) a0 p^3 W thetadot / l^2`.
With `thetadot = sqrt K p^3 W^2` and `a0 sqrt K = 3 gamma/4` this is

    P0 = gamma p^6 W^3 (1 + O(p^2)).                                                  (2.1)

This agrees with the Newtonian quadrupole `gamma a^2 / R^3` with `R = 1/(p^2 W)`. The program checks the agreement.
So the scale is confirmed by a second route (join: normalisation of note 95, from memory, not a premise).

## 3. Hand proof of (c): the ripple of C

By S-torque, `dC/dt = -(1 + C/(rho H)) d_theta Psi`, with `C/(rho H) = O(p^2)`. The oscillating part is

    (dC/dt)_osc = -(3/4) P0 (1 + O(p^2)) [A0' cos 2lam + B0' sin 2lam].

Its zero-mean primitive in `t`, with `dlam/dt = eps n`, is, by `d/dlam [(A sin 2lam - B cos 2lam)/2] = A cos 2lam + B sin 2lam`
(checked), plus slow terms,

    C_old - C_new = -(3/(8 eps n)) P0 (1 + O(p^2)) [A0' sin 2lam - B0' cos 2lam] + (slow).      (3.1)

The slow terms come from the time derivative of `A0', B0', P0`. The largest is `A0''` times `thetadot/n` times `P0`:
size `P0 * p^3 = O(p^9)`. This is the join S-ripple (ii).

**At the section.** `A0' = 0`, `B0' = -2c`, `eps = -1`, `n = 1`, so

    C_old - C_new = (3/4) P0 c cos 2lam + O(p^9)
                  = (3/4) gamma W^3 p^6 c cos 2lam (1 + O(p^2))                          (3.2)
                  = a0 sqrt K W^3 p^6 c cos 2lam (1 + O(p^2)).

This is the ledger's formula, with `W = 1 + X` at the section, and its sign `+` is now fixed by section 1 (the ledger
left the sign open). With `c = sigma p (1 + O(p))` the relative error is `O(p)`. The constant is

    (3/4) gamma sigma = (3/8) nu sqrt K,       so    C_old - C_new = (3 nu sqrt K / 8) W^3 p^7 cos 2lam (1 + O(p)).   (3.3)

(The program checks `(3/4) gamma sigma * 2 gamma = (3/8) nu sqrt K * 2 gamma`, since it may not divide by `gamma`.)

**Other parts, at the section.** The octupole oscillation is `P0' (3/2) sin lam` with `P0' = gamma' a^3/R^4 = O(p^8)`;
the eccentric corrections to the quadrupole keep the factor `q.N = q_i N_i`, because `b` lies in the plane `(i,g)`, so they carry `c` or
`|b|`, giving `p^9`; `G'` is `p^9`; the second order terms are `p^12`. Total `O(p^8)`. These are the sizes of
the ledger step R1 (i); they are asserted, not shown (S-other).

**Between the sections.** Amplitude of (3.1) is `(3/8) P0 sqrt(A0'^2 + B0'^2) = (3/4) P0 sqrt((1+c^2)^2 x^2 y^2 + c^2 (x^2 - y^2)^2)`.
Using `x^2 y^2 <= 1/4`, `(x^2 - y^2)^2 <= 1` and `(1+c^2)/2 + c = (1+c)^2/2` (checked):

    |C_old - C_new| <= (3/8) gamma W^3 p^6 (1 + c)^2 (1 + O(p)) + O(p^8) = O(p^6).        (3.4)

Hence **(c)**: `O(p^7)` at the sections with the leading term (3.2), `O(p^6)` between, constants in `nu, K, gamma, a0` as above.

## 4. Hand proof of (a): the section moves by O(p^7)

Define `theta` as the angle of `N` in the frame `(f, g)`. `theta_old` and `theta_new` differ only by what the change
of variables does to `N`, `m` and `k`.

1. **`N` does not move at first order.** The generator `G` is a function of the outer position and of inner variables, and
   not of the outer momentum. Brackets with a function of `Y` alone vanish. (The position moves only through corrections
   with `V`-dependent generators, of size `p^9` or less.) Join S-spin.
2. **`m` moves by `O(p^8)`.** `L = s + rho h` is conserved exactly, so `delta h = -delta s / rho`. The out-of-plane torque
   carries the factor `c` (the derivative of `N.k = l x` is not involved), and `delta m = delta h_perp / H` with `H ~ 1/p`.
3. **`k` moves by the spin ripple.** `delta s` is the ripple of the torque. A rotation of the orbit about `g` by
   `phi` changes `N_i` by `s_g phi l x` (`s_g = +-1`) and fixes `N_g`. So at the section
   `dA0/dphi = 2 N_i s_g l x = -2 s_g c l` and `dB0/dphi = 2 s_g l x N_g = 0`. The same integration by parts as (3.1) gives

       |s_g ripple| = (3/8) P0 (2 c l) |sin 2lam| = (3/4) P0 c l |sin 2lam|.

   Rotations about `i` give `dA0/dphi = -2 N_g l x s = 0` and `dB0/dphi = O(c)`: they move `k` along `i`, which changes
   `c` and not `theta`. Rotation about `k` shifts `lam`. So only the `g` component moves `theta`.
4. **Convert to `theta`.** `f = (k - c m)/l`; a shift `epsilon g` of `k` turns `f` about `m` by `epsilon / l`. So

       theta_old - theta_new = +- (3/4) P0 c |sin 2lam| (1 + O(p)) = O(p^7).                    (4.1)

   The factor `l` cancels. With (2.1), `|theta_old - theta_new| = (3 nu sqrt K / 8) W^3 p^7 |sin 2lam| (1 + O(p))`.
   Contributions from `m` and from the other parts are `O(p^8)`.

The mechanism is the same as for `C`: at the section `q.N = -c cos lam` is small, so every torque component is `c` times the
off-section one. So **(a)** holds, and its leading size is (4.1). Constants: `P0 = gamma p^6 W^3`, `c = sigma p`.

## 5. (b) and the crossing shift

**(b) as written is false for `C_old`.** Along the true flow, `dC_old/dtheta = -(1 + C/(rho H)) d_theta Psi / thetadot` has the
oscillating part at the section

    -(3/4)(P0/thetadot) B0' sin 2lam = (3/2)(P0/thetadot) c sin 2lam = 2 a0 p^3 W c sin 2lam = (3 nu/4) W p^4 sin 2lam,

using `P0/thetadot = (4/3) a0 p^3 W`, `c = sigma p`, `a0 sigma = 3 nu/8` (all checked in the program). That is `p^4`, not `p^5`.
It is the `theta` derivative of the ripple (3.2). The program checks this consistency for either sign of `eps`, so it is a check of the
integration by parts and does not fix `eps`. The sign of `eps` rests on the orientation join of section 1 alone.

**Corrected (b), for `C_new`.** `dC_new/dtheta = -2 a0 p^3 W x y + O(p^5)` (S-cross, note 183 section 3). At `y = 0` it is `O(p^5)`.

**The crossing.** Let `z` be the point of the true trajectory with `theta_old(z) = 0`, and `z'` the point with `theta_new(z') = 0`.
Then `theta_new(z) = Delta theta = O(p^7)` by (4.1), and

    C_old(z) - C_new(z') = [C_old(z) - C_new(z)] + [C_new(z) - C_new(z')].

The first bracket is the ripple (3.2), evaluated at `x = cos(Delta theta)`, `y = sin(Delta theta)`: `A0' = O(p^7)`
gives an extra `O(p^6 * p^7) = O(p^13)`. The second bracket is `(dC_new/dtheta) Delta theta = O(p^5 * p^7) = O(p^12)`.
So the crossing shift costs `O(p^12)`, as the ledger says, and it is shown on `C_new`, not on `C_old`.

Therefore, at the sections of the true flow,

    C_old - C_new = (3 nu sqrt K/8) W^3 p^7 cos 2lam (1 + O(p)) + O(p^8).                   (5.1)

## 6. (d): in v

`v = (C - sigma p)/p^2`, so from (5.1)

    v_old - v_new = (3 nu sqrt K / 8) (1 + X)^3 p^5 cos 2lam (1 + O(p)) + O(p^6).            (6.1)

So `|v_old - v_new| <= M p^5` at the sections with, for small `p`,
`M = (3 nu sqrt K / 8) (1 + |X|)^3 (1 + o(1))`, and with `nu <= 1/4`, `|X| <= A_max`:
`M <= (3 sqrt K / 32)(1 + A_max)^3 (1 + o(1))`. It is `O(p^6)` in `v` for the part that is not at the section.
Between sections, from (3.4): `|v_old - v_new| <= (3/8) gamma W_max^3 p^4 (1 + c)^2 (1 + O(p))`, order `p^4`.

## 7. What this says about the barrier

- The barrier of H3, H4 lives in `v_new` (`C_new`). The final hit test sees `v_old`, at the sections.
- At sections the two differ by at most `M p^5`. The pullback is inside a tube of width `d` if `d >= 2 M p^5`.
  For `d >= p^s` this holds for small `p` **exactly when `s < 5`**. If `s = 5`, it needs `p^5 >= 2 M p^5`, which is a constant
  condition, not automatic: `1 >= 2 M`, false for `K` large. For `s > 5` it fails in general.
- Between sections the gap is `p^4` in `v`. So no statement may use `v_old` off the sections.
- The size `p^5` is attained: `cos 2lam` takes the value `1` at some circuit, and `|J|` of the ledger (6.2) is its telescoped form.
  The sign of `J` in the ledger is now `+(nu K/(4 pi gamma))(1 + X)^3 [cos 2lam_1 - cos 2lam_0]`, conditional on section 1.

Per circuit the physical `v` still is not monotone: the difference of the increments of `v_old` and `v_new`
between two sections is `(3 nu sqrt K / 8) W^3 p^5 [cos 2lam_1 - cos 2lam_0]`, which is of the size `p^5` and
has no sign. Only the sum over many circuits telescopes to `O(p^5)`.

## 8. What remains

Strictly smaller statements, all hand estimates:

1. **S-torque.** The instantaneous `dH/dt` identity, from rotation invariance of `Psi`.
2. **S-ripple (ii).** The `p^3`-relative slow terms of the integration by parts, with a constant.
3. **S-other.** The constants of the octupole, eccentricity, `G'` and second-order parts, to make `O(p^8)` explicit.
4. **S-spin.** That the position is not moved at first order, and the size of the tilt of `m`.
5. **S-cross.** The `O(p^5)` slope of `C_new` at `y = 0`, with the remainder uniform on the graph region.
6. `A_max < 1` must be a stated assumption of the band.

Does this close R1 (i) to (iii)? (i) and (ii): yes as hand arguments, with the joins above. (iii) the phase-advance argument
(band points with a quarter turn) is not part of this leaf.

## Checks

`uv run chemlean three_bodies/leaves/r3-k4-cnew-section-shift.chem.py`: 19 theorems, 5 `sorry`. `--sorries`
lists exactly those five. Ruff, the test suite and `--sorries` on `general_theorem.chem.py` were not run, as instructed:
this leaf edits no file that is imported.
