# c2 GMPS U and upper LS: interface closure candidate

**Status: fully shown mathematical closure candidate, for independent recheck;
`strict_closed=false`.** This note supplies the four interfaces left by the independent review of
`c2-gmps-u-ls-attack.md`: the inner-pair conclusion, the orbit/leg decomposition, the physical
turn identification, and the strip endpoint indexing. It does not alter that reviewed attack.
It claims no result for equal inner masses.

## Sources and joins

Read here: GMPS arXiv:2207.14351v1, local PDF/text under `sources/gmps/`, especially (51)--(67),
Theorem 5.2 and (54)--(55), Theorem 5.4, Theorem 6.1, Proposition 6.4, and Lemma 12.2 through
(253). Also read: `CORE-c2-m1.md`, `c2-m1-a2-gmps-dictionary.md`,
`c2-m1-a1-margin-iff-bounded-apocentres.md`, and the two existing programs
`b4-m1-margin-b1-gmps-uniform-control-u.chem.py` and
`b4-m1-margin-b2-gmps-symbol-size-ls-and-sec.chem.py`. Works merely cited by GMPS were not read;
nothing here uses them directly.

The following are still **hand joins, not chemlean certificates**:

1. **J-source.** GMPS's stated coordinate changes, flow estimates, and return-map construction are
   read from the paper. Their proofs are not formalized here.
2. **J-ODE.** Smooth finite-time dependence, the bootstrap/Gronwall estimate in the attack, and
   the elementary one-variable turn argument in section 3 are analytical hand proofs.
3. **J-coordinates.** The physical/GMPS/McGehee dictionaries below are checked by reading and by
   the displayed algebra, not by a chemlean coordinate object.

There is no longer an undeclared inference from a section point to a whole orbit: section 2 gives
that inference explicitly. No `.chem.py` file is added. The exact inner-pair and mass-conversion
arithmetic is already checked in the first existing program; the genuinely new work here is ODE
and return-map analysis for which existing chemlean rules supply no additional check.

Throughout `m0 != m1`, `m2>0`, `L0 in [1/2,2]`, and `Theta` is large enough. Write

    mu = mu1*m0*m1,       kappa = mu2*m2*(m0+m1),
    rho~ = mu*|q0-q1|,    r~ = kappa*|Q|.

The section size is `a=a0/Theta`, with `a0` and `delta/a` sufficiently small, as in the reviewed
attack. Constants are uniform over the two channels, the fixed compact center rectangle, all
orbits of `X`, and all returns.

## 1. U includes the inner pair, not only the outer floor

The reviewed attack proves `r~(t) >= c Theta^2` on every local and global leg. Its slow-subsystem
estimate also controls `L` and `eta*xi` on global legs. On local legs GMPS section 5.1 and Theorem
5.4 give `L=L0+O(a^2+delta^2)` and still smaller center-variable drift. After shrinking the free
parameters, uniformly for every orbit and every real time,

    3/4 L0 <= L <= 5/4 L0,                 0 <= e <= 1/4.                         (1)

GMPS (11) is `rho~=L^2(1-e cos E)`. Therefore

    27/64 L0^2 <= L^2(1-e) <= rho~ <= L^2(1+e) <= 125/64 L0^2.                      (2)

In physical units this is exactly the required pair sandwich

    c1 L0^2 <= |q0-q1| <= c2 L0^2,
    c1 = 27/(64 mu),             c2 = 125/(64 mu).                                  (3)

For the outer inequality write the reviewed uniform floor as `r~ >= c_out*Theta^2`. Then

    |Q| = r~/kappa >= c_out*Theta^2/kappa
         >= 2*(125/64) L0^2/mu >= 2*|q0-q1|                                        (4)

provided

    Theta^2 >= (125/2)*kappa*L0^2/(mu*c_out).                                       (5)

In the special normalization `c_out=1/16`, this sufficient threshold is `1000*kappa*L0^2/mu`,
which is 16 times the still-sufficient existing check `threshold_is_explicit`. Raise `Theta_U` to
satisfy (5) as well as the GMPS and tube smallness
conditions. Thus the exact
(U) statement in `CORE-c2-m1` follows for all real `t`, with no separate case at pericentre.

## 2. Coordinate dictionary and finite flow decomposition

Let `Phi^t` be the three-body flow and let `x in X` lie on `Sigma2`. GMPS's set `X` is invariant
under the high return map `F=Psi~`, not under each single local or global factor. Equations
(64)--(67) define

    Psi_{i,j} = Psi_loc,i,j o Psi_glob,i,
    F = Psi_{1,2} o (Psi_{1,1})^{M-1} o Psi_{2,1}.                                  (6)

Each `Psi_glob,i` is by definition the **actual flow** from a point of `Sigma2` near channel `i` to
`Sigma1`; each `Psi_loc,i,j` is the actual flow from `Sigma1` to `Sigma2` through the common normal
form neighborhood. There are exactly `M+1` global legs and `M+1` local legs in one application of
`F`, in the order displayed by (6). This is the source of the statement that a high-return period
has `M+1` local passages; only the last one carries the new strip symbol.

For `j in Z`, put `x_j=F^j(x)` and let `t_j` be its physical time, with `t_0=0`. Theorem 6.1 gives
`F|_X` as a homeomorphism conjugate to the two-sided shift. Thus every `x_j` exists in `X`, in both
time directions, and its symbol satisfies `omega(x_j)=sigma^j(omega(x))`.

Now take any real `t`. If `t=t_j`, it is a section endpoint. Otherwise there is a unique `j` with
`t_j<t<t_{j+1}`: forward iterates construct every later return and inverse iterates every earlier
one. Along `(t_j,t_{j+1})`, follow the finite factors in (6). The open subarc between its entry
section and the next section lies either

* strictly inside one `Psi_glob,i` leg, or
* strictly inside one `Psi_loc,i,j` leg.

If it reaches an intermediate section, assign that instant to either adjacent closed leg. There
can be no other subarc: a further section crossing would complete one of the printed factors, and
a further `Sigma2` return would complete the whole composition (6), contradicting the choice of
`j`. Hence

    orbit_R(x) = union_{j in Z} [the 2(M+1) closed legs from x_j to x_{j+1}],       (7)

with overlaps only at section times. This covers both signs of time and every intermediate time,
without assuming that an actual point lies on an invariant manifold. It licenses applying the
reviewed local floor to each local arc and the reviewed tube/Gronwall proof to each global arc.
Uniformity over `j` follows because the finitely many maps and compact center rectangle are fixed.

The strip relation is also exact. Proposition 6.4 gives `F(V_n)=H_n`, and Theorem 6.1 makes a
point's return labels agree with its shift symbols. Consequently, after the conventional indexing
of the initial section, `F^k(x) in H_{omega_k}`; a shift of the initial section by one return shifts
both indices together and does not change LS.

## 3. The local-passage apocentre is the repo's physical turn

This identification is made in the original McGehee variables, **not** by pretending that the
approximate normal-form identity `q=p` is exactly the physical stationary radius.

After the `K0^(1/3)` scaling in GMPS (54), the scaled McGehee coordinates obey

    r~ = 2*K0^(2/3)/x^2,
    xdot = -x^3*y*H,       H = 1+B*x^2-B*y^2+R1,
    ydot = -x^4*D,         D = 1+(B-4A)*x^2-B*y^2+R2.                               (8)

Here `A=Theta^2/8+O(1)` and `R1,R2=O2(x^2,y^2)`. On the local passage `x,y=O(a)`. Since
`Theta*a=a0` is small, both `A*x^2` and every other correction in `H,D` are small. Thus uniformly

    H >= 1/2,                         D >= 1/2.                                     (9)

The time used in (54) is `lambda`, with `lambda'=nu/L^3+O(x^4)>0`, so its positive time
reparameterization preserves the signs of both physical radial derivatives.

At `Sigma1`, `(q,p)=(q_entry,a)` with `q_entry<delta<a/2`; at `Sigma2`,
`(q,p)=(a,p_exit)` with `p_exit<a/2`. Theorem 5.2's linear part is
`q=(x-y)/2+O2`, `p=(x+y)/2+O2`. Hence, after shrinking `a`, `y>0` at entry and `y<0` at exit.
Since `ydot<0` throughout the local leg by (8)--(9), there is exactly one intermediate time `t*`
with `y(t*)=0`. Differentiating the radius in (8) gives

    dr~/dlambda = 4*K0^(2/3)*y*H,                                                   (10)

so this is the unique maximum of `r~` on the local passage. At that time `xdot=0`, and therefore

    d^2r~/dlambda^2 = 4*K0^(2/3)*H*ydot
                    = -4*K0^(2/3)*H*x^4*D < 0.                                     (11)

Multiplication by the positive constants `kappa^-1` and `(dlambda/dt)^2` yields

    R'(t*)=0,                         R''(t*)<0.                                    (12)

This is precisely the repo's apocentre turn `R'=0,R''<=0`, with strict concavity as an additional
consequence. It is also the maximum `A_k` used by GMPS's local-passage power law. The `q=p` dip is
only its leading-order location; the LS upper and lower majorants remain valid whether written in
terms of that dip scale or the exact unique maximum.

Only the **last local passage** in (6) is indexed by the free symbol `omega_k`. This is the local
turn whose upper bound is proved below. A maximum over a whole high-return arc is not being
substituted: on invariant-channel boundary excursions that quantity can be infinite.

## 4. LS uses the whole time interval and an exact safe index shift

Retain

    alpha = 3/2-Ca > 0,             b = 1+Ca,
    c0 = (nu_*/2)^b*C^(b/alpha) > 0.                                                (13)

The reviewed attack proves, pointwise in the base parameters,

    h~_1(T,z1) >= c0*T^(-b/alpha).                                                  (14)

The last inversion `z1=zhat_{M+1}(T,Z1)` only reparameterizes the base, so (14) is uniform in
`Z1`. Lemma 12.2 defines `h~_n` by restricting to **all** `T in [n,n+delta]`. Because the right
side of (14) decreases in `T`, its infimum is attained at the right endpoint:

    inf_{T in [n,n+delta],Z1} h~_{n,1}(T,Z1)
        >= c0*(n+delta)^(-b/alpha) > 0.                                             (15)

Now make the edge convention explicit. If `h^-_{1,n}=h~_{n,1}`, use (15) directly. If the lower
rectangle edge is instead the adjacent output surface `h~_{n+1,1}`, then

    h^-_{1,n} >= c0*(n+1+delta)^(-b/alpha).                                         (16)

There is no unexamined off-by-one convention. A single majorant valid under either labeling is
obtained by always using the smaller right-hand side in (16).

For a return in `H_n`, `p_k>=h^-_{1,n}`. Together with the local-turn estimate

    A_k <= kappa*c_+*p_k^(-theta_+),             theta_+>0,                         (17)

this gives in the first convention

    r_+(N) = kappa*c_+*c0^(-theta_+)
                 *(N+delta)^(b*theta_+/alpha),                                      (18)

and in the adjacent-surface convention replace `N+delta` by `N+1+delta`. For a convention-free
choice, use `N+1+delta` in both cases. Each is finite and increasing on `N>=1`.

The lower half is unchanged: uniform `h^+_{1,n}->0` gives `r_-(n)->infinity`, and tail infima make
`r_-` increasing. Thus literal local-passage LS holds with finite `r_+(N)`, for bounded and
unbounded symbol sequences alike.

## 5. Exact remaining status

Mathematically, (2)--(5), (7), (10)--(12), and (15)--(18) close the interfaces requested by the
review. The exact remaining strict joins are **J-source, J-ODE, and J-coordinates** in the source
section, plus the already reviewed attack's GMPS analytic estimates. No new hand join is hidden
in the orbit decomposition or the turn argument. Independent recheck is still required before any
node can be marked strictly closed.
