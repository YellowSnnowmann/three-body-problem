# Independent review of the GMPS U/LS closure candidate

- **U: SOUND.**
- **Upper LS: SOUND.**
- **strict_closed: false.** J-source, J-ODE, and J-coordinates remain explicit hand/source joins.
  They are not hidden counterexamples or new open mathematical reductions, but they do not satisfy
  the requested no-join standard.

I independently read `c2-gmps-u-ls-closure.md`, the exact obligations in `CORE-c2-m1` section 6,
the reviewed attack, and the corresponding GMPS passages. In particular I rechecked (51)--(67),
Theorem 5.2 and (54)--(55), Theorem 5.4/Lemma 11.1, Theorem 6.1, Proposition 6.4, and Lemma 12.2
through (253), on GMPS pp.24--31, 69--77, and 87--91. The physical turn definition in
`c2-m1-a1-margin-iff-bounded-apocentres.md` is `R'=0,R''<=0`; strict `R''<0` is stronger and is
therefore sufficient. Works cited inside GMPS were not independently read. No float argument is
used here.

Joins made by reading: the GMPS source statements, the smooth ODE arguments, and the coordinate
dictionaries identified in the closure. This note is a mathematical review, not a chemlean
certificate.

## 1. U and the two-sided flow decomposition

### 1.1 The inner-pair arithmetic is correct

The closure's bounds

```
3/4 L0 <= L <= 5/4 L0,             0 <= e <= 1/4
```

follow from the reviewed attack's uniform slow-subsystem control on global legs and GMPS section
5.1/Theorem 5.4 on local legs. GMPS (11), p.15, then gives

```
rho~ = L^2(1-e cos E),
(3/4)^2(3/4)L0^2 <= rho~ <= (5/4)^2(5/4)L0^2.
```

These are exactly `27/64` and `125/64`. Since `rho~=mu |q0-q1|`, the physical constants in the
closure's (3) are correct.

With `r~>=c_out Theta^2` and `r~=kappa |Q|`, a sufficient threshold is

```
c_out Theta^2/kappa >= 2(125/64)L0^2/mu.
```

Clearing denominators actually gives the weaker sufficient threshold `125/(32 c_out)`; the closure's
`125/(2 c_out)` is 16 times more conservative and therefore valid. One parenthetical is numerically
wrong: at `c_out=1/16`, the closure gives `1000 kappa L0^2/mu`, whereas the existing
`threshold_is_explicit` condition in `b4-m1-margin-b1-gmps-uniform-control-u.chem.py` lines 194--203
is `125/2 kappa L0^2/mu`. Both are sufficient, and the closure's larger threshold still depends only
on the masses and `L0`; only the claimed equality needs correction. Raising `Theta_U` is legitimate.
Thus the complete U obligation, including `|Q|>=2|q0-q1|`, follows for unequal inner masses. Nothing
here covers `m0=m1`.

### 1.2 The leg decomposition covers every real time

GMPS (64)--(67), pp.29--30, define each `Psi_{i,j}` as one global flow leg followed by one local
flow leg, and `F` as a composition of `M+1` such factors. Hence one high return has exactly `M+1`
global and `M+1` local legs. Theorem 6.1, p.31, supplies all forward and backward iterates on `X`.
These are actual flow legs; the argument does not place an arbitrary point of `X` on an invariant
manifold.

One point deserves to be explicit when asserting that the return times cofinal in both directions
give a unique interval `(t_j,t_{j+1})`: infinitely many returns must not accumulate at finite time.
GMPS already rules this out. Every high return contains a local passage with entry `0<q_entry<delta`
and `p=a`. Theorem 5.4(1), p.27, gives

```
t_exit-t_entry >= C~_1 q_entry^(-3(1-Ca)/2)
               >= C~_1 delta^(-3(1-Ca)/2) > 0.
```

The bounded positive `lambda`-to-physical-time conversion preserves this uniform lower bound up to a
fixed factor. Thus consecutive high-return times increase by a uniform positive amount, so `t_j->+/-infinity`
as `j->+/-infinity`. Together with the section ordering in (6), this proves the closure's (7),
including both signs of time and intermediate section instants. This is a supplied source estimate,
not a remaining join or Zeno gap.

The uniform tube/Gronwall argument reviewed in the attack applies on every global arc, and the
McGehee/local estimates apply on every local arc. Finiteness of the fixed composition and the fixed
compact center rectangle give uniformity over all `j`.

**U verdict: SOUND.** The added inner-pair conclusion and `2(M+1)`-leg covering close the exact U
obligation mathematically, subject only to the declared source/ODE/coordinate joins.

## 2. Exact local-passage turn identification

The closure correctly avoids equating the exact physical turn with the approximate normal-form dip
`q=p`. I checked the calculation directly from GMPS (54), p.26.

After the `K0^(1/3)` scaling,

```
r~=2 K0^(2/3)/x^2,
xdot=-x^3 y H,               ydot=-x^4 D.
```

On the local passage `x>0`. Since `A*x^2=O((Theta*a)^2)` and all other corrections are small,
the closure's uniform bounds `H,D>=1/2` are justified. At entry, the linear part of Theorem 5.2 is
`q=(x-y)/2+O2`, `p=(x+y)/2+O2`; small `q_entry` and `p=a` give `y>0`. At exit, `q=a` and small
`p_exit` give `y<0`. The stated further smallness of `delta/a` includes the precise sufficient
condition `2 delta^(1-Ca)<a`, so the exit inequality is valid even though the raw section bound is
`p_exit<delta^(1-Ca)`.

Because `ydot<0` throughout, `y` has exactly one zero. Differentiation without dropping the
correction factors gives

```
dr~/dlambda = 4 K0^(2/3) y H,
```

and at that zero,

```
d^2r~/dlambda^2 = 4 K0^(2/3) H ydot
                = -4 K0^(2/3) H x^4 D < 0.
```

GMPS's `lambda'=nu/L^3+O(x^4)>0` makes this a positive reparameterization of physical time, and
`R=r~/kappa` only multiplies by a positive constant. Consequently the unique local maximum has
exactly `R'=0,R''<0`. It is the repo's apocentre turn and the local-passage maximum used in LS.
Changing from the `q=p` dip scale to this exact nearby maximum only alters the uniform constants in
the already established power law, not its exponent or positivity.

Only the last local passage of the high return receives the new strip symbol. No whole-return
apocentre bound is claimed. The turn argument is fully displayed as a hand proof under J-ODE and
J-coordinates; it is not an unread inference.

## 3. Upper LS and the adjacent-surface convention

The reviewed attack establishes, uniformly after the final base reparameterization,

```
h~_1(T,Z1) >= c0 T^(-b/alpha),
alpha=3/2-Ca>0, b=1+Ca, c0>0.
```

Lemma 12.2, GMPS p.91, restricts this output surface to all `T in [n,n+delta]`, not to the single
left endpoint. Since the right side decreases in `T`,

```
inf h~_{n,1} >= c0 (n+delta)^(-b/alpha)>0,
```

where the infimum is over the whole time interval and open strip base. The closure's (15) is correct.

There are two safe labelings for a rectangle bounded by successive output surfaces:

1. If `h^-_{1,n}=h~_{n,1}`, use `N+delta` in `r_+(N)`.
2. If `h^-_{1,n}=h~_{n+1,1}`, the same estimate at index `n+1` gives
   `h^-_{1,n}>=c0(n+1+delta)^(-b/alpha)`, so use `N+1+delta`.

In the second case, for `F^k(x) in H_n`,

```
p_k >= c0(n+1+delta)^(-b/alpha)
```

and `A_k<=kappa c_+ p_k^(-theta_+)` yields exactly the closure's adjacent-surface majorant with
exponent `b theta_+/alpha>0`. Choosing `N+1+delta` in the first case as well only enlarges the
majorant, because `N+1+delta>N+delta`. The convention-free choice is therefore finite, safe, and
strictly increasing on `N>=1`. The last `z1=zhat_{M+1}(T,Z1)` inversion in (253) changes no
`p`-coordinate and introduces no boundary infimum problem.

**Upper-LS verdict: SOUND.** The whole-interval/right-endpoint treatment and the `N+1+delta`
alternative close the exact finite-increasing-local-passage upper bound. The lower half and its
tail-infimum monotonization are unchanged. Bounded and unbounded symbol sequences are both covered;
equal inner masses remain excluded.

## 4. What remains open or merely unformalized

There is no remaining mathematical reduction in the four added interfaces:

- **J-source** is reliance on GMPS's stated and read coordinate changes, return construction, and
  estimates. It remains a source join, not an independently formalized proof.
- **J-ODE** includes smooth finite-time dependence, the reviewed bootstrap/Gronwall proof, and the
  exact turn calculation. Their mathematical steps are displayed, but they remain hand analysis.
- **J-coordinates** includes the physical/GMPS/McGehee dictionaries. The load-bearing algebra has
  been checked here, but not represented as a chemlean coordinate certificate.

Accordingly `strict_closed=false` is mandatory under the requested criterion. This classification
does not reopen U or upper LS as mathematical claims, and it does not assert anything for equal
inner masses.

## 5. Independent general-theorem `--sorries` run

I ran, from this worktree,

```sh
uv run chemlean --sorries three_bodies/general_theorem.chem.py
```

It exited with code 0 and printed exactly:

```text
three_bodies/general_theorem.chem.py: not finished (10 theorems; resting 1 on sorry, 9 on assumptions)
  three_bodies/general_theorem.chem.py:328: theorem 'what_is_left_is_open'
    to show: open: a finite calculation that tells, for every exact start with energy of 0 or below, whether the three stay within some size, or one leaves with no speed to spare, or one swings out for ever
```

Thus the claim that no sorries were printed is **false**. The sole listed sorry is the known open
`what_is_left_is_open`; no U or LS sorry is added to `general_theorem.chem.py` by this markdown
closure. This independent result does not change the verdicts above or the declared
`strict_closed=false` status.

Only this review file was written. No proof was edited and no commit was made.
