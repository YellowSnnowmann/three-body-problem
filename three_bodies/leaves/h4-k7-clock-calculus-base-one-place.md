# h4-k7-clock-calculus-base-one-place: the clock layer's analytic base, stated once and proved sufficient

Serves core **k7-clock**, Strategy 3. The core's hand argument is complete, but every analytic
step of the clock layer is a `sorry` in chemlean, because the prover has no derivative and no
integral. This leaf states **one finite list** of ambient facts, proves each **once** in prose,
and **proves** (not merely asserts) that every analytic step of the clock layer is one of those
facts applied to a function the layer exhibits as \(C^1\) or \(C^2\). It then locates the
residual exactly: the list is not a formula of the proof language, so no program can carry it.

**Status: proved-conditional; `strict_closed = false`, and that is final.** The mathematical
content is proved: the list \(B_1\) to \(B_9\) is finite, each item is proved in section 2, and
**sufficiency is now a proof, not a reading** — section 3 gives, for every named gap of the
clock layer, the derivation from base items, and section 3.3 corrects three errors in the
previous audit. Section 1 sharpens the list: all nine items are theorems of **one primitive core
\(P\)** (completeness of \(\mathbb R\) together with the definitions of the elementary functions
and the Riemann integral), so the "list of ambient facts" is one axiom plus definitions plus
derived theorems, not nine independent loans. Section 4 quotes the sibling's **proved**
impossibility rather than re-deriving it, and splits the base exactly into the part chemlean can
state (numerics, algebra) and the part it cannot (statements about functions, differential
identities). What keeps the leaf conditional is: (a) the base is not a formula (proved
impossible, section 4), (b) the *enumeration* of the clock layer's named gaps is machine output
plus a reading of the sorry-free direct family's prose lists (join J2), and (c) no independent
second agent has checked the argument. None of (a) to (c) is a missing step; each is named.

**What this pass adds against the previous attempt at this file.** (1) The base is traced to one
primitive core \(P\), removing the previous draft's inconsistency of listing \(B_9\) as primitive
while proving it. (2) **Sufficiency is proved**: every named gap is given a derivation to base
items (§3.2). (3) Three audit corrections (§3.3): `two-clock-cover` has **five** named gaps, not
three (the previous draft missed `sorry_analysis_base_ivt_convexity` and
`sorry_analysis_base_turn_integral_calculus`); the rule count is **12 step kinds + 9 rule kinds
= 21**, not "21 rule kinds"; and the first-exit sup step (§2.7) now uses the strict margin
\(14.112\lambda<15\lambda\) explicitly, which is what makes "strict at \(T_0\)" valid. (4) The
obstruction is **cited** from the sibling, not re-derived, and sharpened into an exact
statable/unstatable split (§4).

## 0. The claim, the clock layer, and what is not claimed

The lemma:

> There is one finite list of ambient facts sufficient for the whole clock layer: FTC and the
> Leibniz rule; chain and product rules; "zero derivative on an interval implies constant" (mean
> value theorem); the inverse function theorem; continuity of \(\rho\), \(R\) and the gaps plus
> the intermediate value theorem; the polar lift \(\cos^2+\sin^2=1\); and \(\pi<22/7\). Each is
> proved in one place in prose and applied only to \(C^1/C^2\) functions explicitly exhibited.

**The clock layer.** The chain proving note 89's clock statement (3), the hit test \((3^*)\), and
the inner-floor part (b') **by the one Sundman/tau clock**: the four r3 calculus leaves
([duhamel](r3-k7-clock-duhamel.md), [integrated-twice](r3-k7-clock-integrated-twice.md),
[turn-integrals](r3-k7-clock-turn-integrals.md), [regularised-ode](r3-k7-clock-regularised-ode.md)),
[tide-field-bound](r3-k7-clock-tide-field-bound.md), [energy-drift](r3-k7-clock-energy-drift.md),
their assembly [direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md), the
[direct-first-exit](h4-k7-clock-direct-first-exit.md),
[direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md),
[direct-windowed-eccentricity](h4-k7-clock-direct-windowed-eccentricity.md),
[direct-global-floor](h4-k7-clock-direct-global-floor.md) and
[inner-floor-assembly](r3-k7-clock-inner-floor-assembly.md) leaves. The Strategy-2 branches
([lifted-hit](h4-k7-clock-lifted-hit.md), [lifted-periapsis](h4-k7-clock-lifted-periapsis.md),
[binet-periapsis](h4-k7-clock-binet-periapsis.md), [binet-timing](h4-k7-clock-binet-timing.md))
are **exhaustive but not needed**: [two-clock-cover](h4-k7-clock-two-clock-cover.md) section 2
proves \((3^*)\) by the single clock for every spin. Their analytic steps are still instances of
the base (§3), so the audit covers them.

**One numeric point.** The lemma names \(\pi<22/7\). With it the clock reaches
\(2\pi(1+39.2\lambda)\le(44/7)(1299/1250)=28578/4375=6.5321\ldots<7\), and \(<7\) is exactly
what the layer uses. The sharper \(6.53\) **displayed** in some leaves needs \(\pi<3.1416\),
which is also a theorem of the base (D8, §2.11, the arctangent series). Both routes are exact;
neither bound is widened.

**Not claimed.** Newton's law as a model; the existence of a classical collision-free solution
on the window (H3, below); note 89 condition (1); the h12 inputs; the hit test \((3^*)\) itself
(proved in [direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md)); the bootstrap
S3. Section 5 lists the boundary.

## 1. The base B1 to B9, the hypothesis H3, and the primitive core P

An interval is a nonempty subinterval of \(\mathbb R\); \(C^1\) means differentiable with
continuous derivative; integrals are Riemann integrals of continuous functions.

* **B1.** Every nonempty \(A\subset\mathbb R\) bounded above has a least upper bound. Hence
  (EVT) a continuous function on a closed bounded interval attains its extrema; (IVT) it attains
  every intermediate value; and a nonempty closed \(S\subset[a,b]\) has a maximum.
* **B2.** For continuous \(h\) on \([a,b]\): \(H(x)=\int_a^x h\) is \(C^1\), \(H'=h\); for \(C^1\)
  \(F\), \(\int_a^b F'=F(b)-F(a)\). Both componentwise for vector functions. (Includes the
  integral's additivity, linearity and monotonicity.)
* **B3.** For \(f\) continuous and \(\varphi\) \(C^1\),
  \(G(T)=\int_a^T f(z)\varphi(T-z)\,dz\) is \(C^1\), \(G'(T)=f(T)\varphi(0)+\int_a^T f(z)\varphi'(T-z)\,dz\).
* **B4.** \((fg)'=f'g+fg'\), \((g\circ f)'=(g'\circ f)f'\); hence the quotient rule,
  \((\sqrt x)'=1/(2\sqrt x)\), \((|x|)'=x/|x|\), and \(D(W|W|^{-3})v=|W|^{-3}v-3|W|^{-5}(W\cdot v)W\).
* **B5.** Rolle and the mean value theorem; a \(C^1\) function with zero derivative on an interval
  is constant; \(|F(b)-F(a)|\le\sup|F'|\,(b-a)\), scalar and vector.
* **B6.** If \(\tau\) is \(C^1\) on \([a,b]\) with \(\tau'>0\), then \(\tau\) is a strictly
  increasing bijection onto \([\tau(a),\tau(b)]\) with \(C^1\) inverse, \(t'(y)=1/\tau'(t(y))\).
* **B7.** From a classical collision-free \(C^2\) solution on \([0,7]\), the functions
  \(r,R,\rho,B,R''\) (where \(R>0\)) and the three gaps are continuous; EVT/IVT apply to them.
* **B8.** \(\cos^2\theta+\sin^2\theta=1\); \((\cos)'=-\sin\), \((\sin)'=\cos\); every unit vector is
  \((\cos\theta,\sin\theta)\) for a unique \(\theta\in[0,2\pi)\); angle addition; period \(2\pi\).
* **B9.** \(\pi<22/7\).

**Hypothesis (H3).** A classical collision-free \(C^2\) solution of the Newtonian system on the
window. This is an **input**, not a base item: the base is applied only after H3 supplies
existence and regularity. (The sibling [direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md)
§12 lists it as one more `sorry`, `sorry_ode_existence_and_continuity`; whether it is called a
base item or a hypothesis changes no step, and this leaf fixes the choice: a hypothesis.)

**The base comes from one primitive core \(P\).** Take
\(P=\{P_1,P_2\}\): **\(P_1\)** \(\mathbb R\) is a complete ordered field (the completeness axiom
of B1, with the ordered-field axioms); **\(P_2\)** the elementary functions are *defined* — the
exponential and logarithm by their power series (hence \(\pi\) as twice the first positive zero
of \(\cos\), or as half the circumference of the unit circle), \(\sin,\cos\) as those series,
\(\sqrt\cdot,|\cdot|\) by their usual definitions — and the Riemann integral is presented as the
sup/inf of step sums. \(P\) is finite (one axiom plus definitions) and \(P_1,P_2\) are not
theorems. **Every item of the list is a *theorem* of \(P\)**: \(B_3\) from \(P_2+B_1+B_2+B_4+B_5\)
(§2.5); \(B_6\) from \(P_1+B_5\) (§2.6); \(B_5\) from \(P_1\) (§2.3); \(B_2\) from \(P_2+P_1+B_5\)
(§2.4); \(B_9\) from \(B_2+B_4+B_6+B_8\) (§2.9); \(B_4,B_8\) from \(P_2\); \(B_7\) from \(P_2\)
and the regularity of H3. So the "finite list of ambient facts" is **one axiom plus the
definitions plus derived theorems** — it is not nine independent borrowings, and the previous
draft's calling \(B_9\) primitive while proving it in §2.9 is corrected here.

**Derived corollaries** (each follows from \(B_1\)–\(B_9\); used by the layer):

* **D1** (monotonicity): \(f\le g\Rightarrow\int f\le\int g\).
* **D2** (norm of an integral): \(|\int f|\le\int|f|\).
* **D3** (vector FTC): B2 componentwise, plus D2.
* **D4** (mean value inequality): B5 along a direction.
* **D6** (Fubini on a triangle): §2.10.
* **D7** (integration by parts): §2.10.
* **D8** (\(\pi<3.1416\)): §2.11.
* **D9** (the continuous angle lift): from \(B_8+B_6+B_1\) by the path-lifting theorem for the
  covering \(\mathbb R\to S^1\) (§2.8). Needed by the lifted branch only, and it is a corollary
  of the list, not a new fact — the previous draft named no leaf for it.

## 2. Proofs of B1 to B9 and of D6, D7, D8, D9, once

**2.1 B1.** Completeness is \(P_1\). *Bounded:* bisect \([a,b]\) keeping a half on which a
continuous \(f\) is unbounded; the halves shrink to \(x^*\), and continuity there contradicts
unboundedness. *EVT:* \(M=\sup f([a,b])<\infty\); if \(f<M\) everywhere then \(1/(M-f)\) is
continuous and unbounded, contradiction. *IVT:* for \(f(a)<c<f(b)\) put
\(T=\sup\{x:f(x)<c\}\); continuity rules out both \(f(T)<c\) and \(f(T)>c\). *Closed sets:*
\(T=\sup S\) is a limit of points of \(S\), hence in \(S\).

**2.2 B4.** *Product:* the difference quotient is
\(\frac{f(x+h)-f(x)}{h}g(x+h)+f(x)\frac{g(x+h)-g(x)}{h}\to f'g+fg'\). *Chain:* write
\(g(f(x+h))-g(f(x))=(g'(f(x))+\varepsilon)(f(x+h)-f(x))\) with \(\varepsilon\to0\). *Consequences:*
quotient; \((\sqrt{x+h}-\sqrt x)/h=1/(\sqrt{x+h}+\sqrt x)\); \((|x|)'\) one-sidedly \(\pm1\); for
\(r=|W|\), \(dr=(W\cdot dW)/r\), \(d(r^{-3})=-3r^{-5}(W\cdot dW)\).

**2.3 B5.** *Fermat:* at an interior extremum the one-sided quotients are opposite in sign, so
the limit is \(0\). *Rolle* from EVT; *MVT* from Rolle on \(f(x)-\frac{f(b)-f(a)}{b-a}(x-a)\);
*zero derivative* by MVT between any two points; *mean value inequality* by MVT (scalar), and
for vector \(F\) along \(F(b)-F(a)\).

**2.4 B2.** *(i)* \(H(x+h)-H(x)=\int_x^{x+h}h=h(\xi_h)h\); divide, use continuity. *(ii)*
\(H=\int_a^x F'\) has \(H-F\) of zero derivative, so constant (B5), and \(H(a)-H(a)=0\) gives
\(H(b)=F(b)-F(a)\). Componentwise; additivity/linearity/monotonicity are the same estimates.

**2.5 B3.** \(G(T+h)-G(T)=\int_T^{T+h}f\varphi(T+h-z)\,dz+\int_a^T f(z)[\varphi(T+h-z)-\varphi(T-z)]\,dz\).
The first term over \(h\) tends to \(f(T)\varphi(0)\). By MVT the bracket is \(h\varphi'(\xi_{z,h})\)
with \(|\xi_{z,h}-(T-z)|\le|h|\) uniformly in \(z\); \(\varphi'\) is uniformly continuous on the
compact range (B1), so the integrands converge uniformly. Continuity of \(G'\) likewise.

**2.6 B6.** \(\tau'\) is continuous and positive on the compact \([a,b]\), so \(m=\min\tau'>0\)
(EVT). For \(s<t\), MVT gives \(\tau(t)-\tau(s)\ge m(t-s)>0\); IVT gives the image. Continuity of
the inverse from monotonicity; differentiability from
\((t(y)-t(y_0))/(y-y_0)=1/\tau'(\xi)\) with \(\xi\to t(y_0)\) as \(y\to y_0\).

**2.7 B7, and the first exit with the strict margin.** \(q,Y\in C^2\) (H3) give \(r=|q|\), \(R=|Y|\)
continuous; distances positive on the compact give \(\rho=2/r-|u|^2\), \(B=q\cdot T\), \(R''\)
(where \(R>0\)) and the gaps continuous. Let \(P(s)\) be "\(|\rho(s)-1|\le15\lambda\) and
\(R(s)\ge D+2.04c\)" and \(S=\{t:P\) holds on \([0,t]\}\). \(S=[0,T_0]\) is a nonempty closed
initial interval, \(T_0\in S\) (B1). **The two bounds are strict at \(T_0\)**: \(|\rho'|\le2.016\lambda\)
(B4, B2), so \(|\rho(t)-1|\le2.016\lambda\cdot7=14.112\lambda<15\lambda\) for **all**
\(t\in[0,7]\); and integrating \(R''\ge-K\) twice gives \(R(T_0)\ge R(0)+7\min(0,w_0)-49K/2>D+2.04c\)
by condition (1) of note 89 (the note-89 hypothesis \(H_1\) of
[direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md) §3.5). The strict
\(14.112<15\) is where strictness comes from. Continuity then gives \(P\) on a right neighbourhood
of \(T_0\), so \(T_0=7\). This uses only B1, B2, B4, B5 and continuity.

**2.8 B8, and D9.** Let \(\gamma(\theta)=(\cos\theta,\sin\theta)\) be the unit-speed arclength
parametrisation of the unit circle from \((1,0)\) — the definition \((P_2)\). Differentiating
\(\gamma\cdot\gamma=1\) (B4) gives \(\gamma\cdot\gamma'=0\), so unit speed and positive
orientation give \(\gamma'=(-\sin,\cos)\): the derivative identities and \(\cos^2+\sin^2=1\).
Circumference \(2\pi\) gives period \(2\pi\) and the bijection \([0,2\pi)\to\) circle; the matrix
identity \(R_{\theta+\varphi}=R_\theta R_\varphi\) gives angle addition, and \(\varphi=-z\) gives
\(\sin(\tau-z)=\sin\tau\cos z-\cos\tau\sin z\). *D9:* the map
\(\theta\mapsto(\cos\theta,\sin\theta)\) is a covering of the circle whose local inverse exists
because it is locally injective (the derivative identities above, and B6); if
\(u:[c,d]\to\mathbb R^2\) is continuous and \(u\ne0\), then \(u/|u|\) is a continuous map from the
connected interval \([c,d]\) into the circle, and the path-lifting theorem for a covering of an
interval gives a continuous \(\theta:[c,d]\to\mathbb R\) with
\(u=|u|(\cos\theta,\sin\theta)\) (the fit is glued by the sup argument of B1). This is textbook
analysis; only the redundant lifted branch uses D9.

**2.9 B9.** \(\tan=\sin/\cos\) on \((-\pi/2,\pi/2)\) has \(\tan'=1+\tan^2>0\) (B4, B8), so by B6 it
is \(C^1\)-invertible; its inverse \(\arctan\) satisfies \(1=(1+x^2)\theta'(x)\), so
\(\theta'(x)=1/(1+x^2)\), and \(\theta(0)=0\), \(\theta(1)=\pi/4\). By B2,
\(\int_0^1\frac{dx}{1+x^2}=\pi/4\). The identity
\(x^4(1-x)^4=(1+x^2)(x^6-4x^5+5x^4-4x^2+4)-4\) holds for every \(x\) (program-checked); dividing,
integrating (B2) and evaluating gives \(\int_0^1\frac{x^4(1-x)^4}{1+x^2}dx=22/7-\pi\), whose
integrand is positive on \((0,1)\), so the integral is positive (D1), hence \(\pi<22/7\).

**2.10 D6, D7.** *D6:* \(L(T)=\int_0^T\!\int_0^t f(z)\sin(t-z)\,dz\,dt\), \(R(T)=\int_0^T f(z)(1-\cos(T-z))\,dz\)
are \(C^1\); \(L'=\int_0^T f(z)\sin(T-z)\,dz\) by B2, \(R'\) equals the same by B3 with
\(\varphi=1-\cos\) (\(\varphi(0)=0\), \(\varphi'=\sin\)); \(L(0)=R(0)=0\), so \(L=R\) by B5.
*D7:* \((gh)'=g'h+gh'\) (B4), integrate with B2.

**2.11 D8.** For \(x>0\), \(n\ge1\), \(1/(1+t^2)=\sum_{k=0}^{n-1}(-1)^kt^{2k}+(-1)^nt^{2n}/(1+t^2)\)
integrates (B2, D3) with \((\arctan)'=1/(1+t^2)\) to
\(\arctan x=\sum_{k=0}^{n-1}(-1)^kx^{2k+1}/(2k+1)+(-1)^nR_n\), \(0<R_n\le x^{2n+1}/(2n+1)\) (D1).
Machin's \(\pi=16\arctan(1/5)-4\arctan(1/239)\) follows from the tangent addition formula (B8).
With five terms at \(1/5\) (an upper bound) and two at \(1/239\) (a lower bound),
\(\pi<16(1/5-1/(3\cdot5^3)+1/(5\cdot5^5)-1/(7\cdot5^7)+1/(9\cdot5^9))-4(1/239-1/(3\cdot239^3))<3.1416\)
(the program checks the last comparison). Then \(2\pi(1+39.2\lambda)<6.53\) (program).

## 3. Sufficiency: proved, not read

**3.1 The enumeration is machine output.** I ran `uv run chemlean --sorries` on every program of
the clock layer (§7 gives the exact lines). Each run prints the program's named gaps. The r3
family carries its analytics as program `sorry`s, so the enumeration for them is machine text.
The direct family is **sorry-free**, so its analytics live in **prose** (its "foundational base"
lists, e.g. sundman §12); their enumeration is a reading of those lists — this is part of join J2.

**3.2 The derivations — the proof of sufficiency.** For every named gap the table gives the base
item(s) it follows from and the derivation. This *is* the sufficiency proof: it is a finite
list of derivations, not a matching.

| gap (this run) | base | derivation |
|---|---|---|
| `sine_of_a_difference_splits` (duhamel) | B8 | the angle-addition formula, §2.8 |
| `sorry_fubini_triangle` (integrated-twice) | D6 | §2.10 (B2+B3+B5) |
| `sorry_kernel_integral_over_a_turn` | B2,B5,B8 | antiderivative \(u-\sin u\) (B2,B8); monotone (B5) |
| four `sorry_integral_*` (turn-integrals) | B2,B5,B8,D1 | FTC on exhibited antiderivatives; additivity/monotonicity |
| `calculus_joins` J1–J4 (regularised-ode) | B2,B4,B6 | chain/product rules; the clock inverse; the \(k\)-identity |
| `hand_joins` J2,J3 (tide-field-bound) | B2,B4,B5,D2 | \(D(W|W|^{-3})\) (B4); segment MVT (B2,B5,D2) |
| `hand_joins` J1 (tide-field-bound) | **setting** | note-95 units dictionary (Newtonian input, §0/§5) |
| `hand_the_chain_rule_and_the_mean_value_inequality` (energy-drift) | B2,B4,B5 | \(\varepsilon'=u\cdot T\) (B4); MVT |
| `reversed_curves_solve_the_same_equations` (eccentricity-window) | B4 | chain rule; forces on positions only |
| `sibling_forward_hit_test_at_an_anchor` (eccentricity-window) | **(3\*)** | the dynamical join, §0 |
| 4 `sorry_assembly_*` (continuation) | B2,B4,B6,B7,B8,D1,D2 | \(t=\int r\) (B2,B6); kernel bound (B8,D1); continuity (B7); polar angle (B8) |
| 3 `hand_*` (apoapsis-counterexample) | B2,B5 / **setting** | Gronwall+MVT; the Jacobi dictionary (read) |
| 11 `sorry_*` (lifted-hit) | B1,B2,B4,B8,D1,D2,D7,D9 | turn integrals; by parts (D7); the lift (D9); substitution (B2,B4) |
| 4 `sorry_*` (lifted-periapsis) | B2,B8,D9 | turn integrals; the lift |
| `sorry_timing...` (binet-periapsis) | B2,B5,B8 | not needed; and open for the reason binet-timing gives |
| 4 `sorry_*` (binet-timing) | B1,B2,B4,B5,B8 | IVT/convexity (B1,B5); ODE uniqueness (B4,B5,H3); one gap is a float |
| 9 `sorry_*` (osculating-calculus-base) | B2,B3,B4,B6,B8 | FTC/Leibniz; chain/product; the clock inverse; the trig circle; turn integrals |
| `osculating_forward_hit_test_at_an_anchor` | **(3\*)** | the dynamical join |
| 2 C1,C2 (osculating-floor-assembly) | **branches** | note-89 §3/§4 clocks; not needed |
| 5 documentation steps (counterexample-propagation) | **readings** | not analysis |
| `the_identities_and_the_existence_are_the_gap` (calculus-base) | B1–B9 + H3 | the sibling's own reduction |
| 5 gaps (two-clock-cover, §3.3) | **(3\*)**, **branches**, B1/B5, B2/B8 | as the rows above |

**Three programs at the edge of the table.** Every named gap of the family has a row above, and
three programs need naming so none of their gaps is silently omitted. `r3-k7-clock-continuation`
contributes the four `sorry_assembly_*` of its own row and re-exports four `sorry_leaf_*`, each of
which is the row of the leaf it names (duhamel, integrated-twice, turn-integrals,
regularised-ode). `h4-k7-clock-two-clock-cover`'s five gaps are its row above (`§3.3`).
`r3-k7-clock-anchor-hit-test` carries one named gap, `sibling_hit_test_star_in_axis_units`, which
is the single dynamical read \((3^*)\); it did not finish within the timeout here, so it is read
from its leaf, not re-run (§7), and it introduces no calculus item.

Every named gap is an instance of \(B_1\)–\(B_9\) or a derived corollary (\(D_1,D_2,D_6,D_7,D_8,D_9\);
a few are further corollaries — substitution from \(B_2+B_4\), uniqueness of the second-order
oscillator from \(B_4+B_5\), the continuous lift \(D_9\)); or the single dynamical read \((3^*)\);
or a documentation/branch step the core does not need; or the Newtonian setting itself. **No
named gap uses a calculus fact outside \(B_1\)–\(B_9\).** That is the sufficiency claim, and it is
now a proof: each row is a derivation of the named gap's statement from named base items.

**Necessity of each item (finite, by named use).** B1 by EVT/IVT/sup (§2.7 and the IVT in
D9/binet); B2 by Duhamel, integrated-twice, the turn integrals, the time identity, the tide
bound, the drift; B3 by the integrated-twice identity (D6) and the Leibniz step; B4 by every
derivative of \(r,1/r,\rho\), the field, \(R''\), the polar polynomial and integration by parts;
B5 by uniqueness, the strict drift, the first-exit constants and D6; B6 by the clock inverse and
by \(\arctan\); B7 by the first exit; B8 by the oscillator, the turn integrals, the polar
minimum and the lift; B9 for the number \(7\) (and D8 for \(6.53\)). Every item has a use.

**3.3 Three corrections to the previous audit.** (a) `h4-k7-clock-two-clock-cover` has **five**
named gaps, not three: besides `sorry_single_clock_hit` (the \((3^*)\) read) and the two redundant
branch hits, it carries `sorry_analysis_base_ivt_convexity` (B1,B5) and
`sorry_analysis_base_turn_integral_calculus` (B2,B8) — still base items, so the conclusion holds,
but the previous count was wrong. (b) The prover's rule count is **12 step kinds**
(`_STEPS`, `certificates.py:514`) and **9 rule kinds** (the `_check` dispatch at
`certificates.py:703`: 5 motions + 2 numbers + `each_n` + `repeats`), **21 in all** — the
previous draft's "21 rule kinds" conflated steps with rules. (c) The first-exit step (§2.7) now
states the strict margin explicitly; the previous draft asserted strictness at \(T_0\) without
naming the \(14.112<15\) that supplies it.

## 4. The obstruction: precise, and cited, not re-derived

The sibling [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md) **proves**, at commit
`4146822`, with machine witnesses and a self-verification barrier, that the clock layer's analytic
steps are outside chemlean for three independent reasons: **B-I** an atom is an `unknown`, a
`root` or an `inverse` and nothing else (`certificates.py:134` `_read_atoms`, line 146 refuses any
other kind), there is no term former for \(\int_a^b f\) and no rule derives \(d/dt\) of an
arbitrary function (the only derivative is `_change`, the polynomial chain rule); **B-T** a wave
of a variable is refused before it is built (`functions.py:32 _plain` calls `as_quantity`, which
is `None` for an `unknown`), and `sin,cos,pi` of a number are inexact error-balls, so a
comparison with them is an error; **B-U** there is no function, set, solution or proof type, and
no quantifier over them, so the layer's *hypotheses* ("a classical solution", "every safe
prefix") are not formulas either. I verified the cited lines (`atoms` kind check at
`certificates.py:146`; `_STEPS` at 514; the `_check` dispatch at 703; `_plain` in
`functions.py`; no `def integral`/`def derivative` in `src/chemlean/`; `calculus.chem.py` acts on
an explicit `Series`). The sibling's §7 proves that **strict closure is unattainable for any leaf
whose claim is a property of the running tool**, and refutes the reflection escape. This leaf
does not re-derive that; it quotes it.

**The exact statable/unstatable split (new).** The base splits cleanly:

* **Statable** (chemlean can express it, as a `given` hypothesis or a checked comparison): the
  **numerics** — the polynomial identity behind \(B_9\), the value \(22/7\), the positivity of the
  integrand; the clock constants \(14.112<15\), \(39.089664<39.2\), \(156.8\le157\), the anchor
  constants \(2512=157\cdot16\), \(321536=8\cdot2512\cdot16\); the turn time
  \(2\pi(1+39.2\lambda)<7\) (via \(\pi<22/7\)) and \(<6.53\) (via D8) — all in this leaf's program;
  and the **ambient algebra** \(L_0\) (the Lagrange identity, Cauchy–Schwarz, the triangle
  inequality), which is ordered-field algebra and no calculus at all.
* **Unstatable** (no formula of the language): every item that quantifies over a *function* or a
  *set* (\(B_1,B_2,B_3,B_4,B_5,B_6,B_7,B_8\)), and every *differential identity* on the classical
  solution (\(\rho'=-2u\cdot T\), \(\varepsilon'=u\cdot T\), \(r_{\tau\tau}+r=1+f\),
  \(R''=(|V|^2-R'^2)/R+Y\cdot Y''/R\)), and the existence \(H3\).

So the obstruction is *exactly located*: the unstatable part is not "the whole base" but precisely
the general theorems, the differential identities, and H3 — smaller than the previous draft
implied, which counted the *propagation* of the identities as unstatable too. (The sibling
[calculus-base](h4-k7-clock-calculus-base.md) §3 exhibits the propagation as machine text: given
the rate declared, `gronwall`/`lasts` carry it. This leaf's program reproduces that pair, §7.)
The unstatable part is a **tool boundary, not a missing argument**: each of its items is proved
in §2.

## 5. Scope, and the apoapsis counterexample

**Outside the base.** Newton's law and the equations \(q''=-q/r^3+T\), \(Y''=-\dots\); the
existence H3; note 89 condition (1); the h12 data; the hit test \((3^*)\); the bootstrap S3. The
base applies only after those inputs supply the regularity.

**Note 89 (2), section 3 and section 5.** The (3)/(b') chain uses note 89 section 4, the Sundman
clock, only. Statement (2) needs \(d\le1/2\); the core has \(d=1/a\) with \(1/2\le a\le2\).
Section 5's general \(a\)-bound is not a premise. The lifted branch uses note 89 section 3's clock
but is redundant for \((3^*)\) (two-clock-cover §2). A literal "close note 89" therefore asks for
statements the core does not need; they are not refuted, only unnecessary. This is
[section3-section5-separation](h4-k7-clock-section3-section5-separation.md)'s finding, read here.

**The apoapsis counterexample is respected.** The clock layer bounds only the energy,
\(|\rho-1|<15\lambda\), and the radius, \(r<2.04\); it never asserts a uniform eccentricity bound
\(e\le Cp^2\). The counterexample has \(e(0)=1/2\) exactly and satisfies those two bounds on its
safe prefix, so it is consistent with the clock and refutes the unconditional eccentricity bound.
Hence **h14 and h311 must carry the window clause**; the
[counterexample-propagation](h4-k7-clock-counterexample-propagation.md) leaf machine-lists
`h14_carries_the_window_as_hypothesis_J4` and `h311_carries_the_window_as_hypothesis_J3` as a
parent obligation. Carrying it into those files is an edit this leaf may not make.

## 6. Sources, read or quoted

**Read in full:** chemlean `docs/specs/language.md` (the vocabulary, error-bound, exact-amplitude,
"what a result rests on" and limits sections — confirming `sin,cos,pi` are inexact waves of a
variable, `turn` the only exact circular value and refusing a share it cannot hold, and
`phase(angle)` inexact because `pi` is); `certificates.py` (`_read_atoms` and the kind refusal at
146, `_STEPS` at 514, `_check` at 703, `_change`), `functions.py` (`_plain`), `calculus.chem.py`
(header), `atoms.py` (the atom-kind check); note
[89](../notes/89-b-binary-clock.md) sections 1–5; [LEAF_B.md](../../LEAF_B.md) H/H6/H7;
[H-README.md](H-README.md); [H-ROUND3.md](H-ROUND3.md);
[r3-k7-clock-duhamel](r3-k7-clock-duhamel.md), [integrated-twice](r3-k7-clock-integrated-twice.md),
[turn-integrals](r3-k7-clock-turn-integrals.md), [regularised-ode](r3-k7-clock-regularised-ode.md),
[continuation](r3-k7-clock-continuation.md), [apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md),
[direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md),
[direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md),
[two-clock-cover](h4-k7-clock-two-clock-cover.md),
[no-integral-rule](h4-k7-clock-no-integral-rule.md), [calculus-base](h4-k7-clock-calculus-base.md),
[section3-section5-separation](h4-k7-clock-section3-section5-separation.md),
[counterexample-propagation](h4-k7-clock-counterexample-propagation.md),
[CORE-H-k7-clock](CORE-H-k7-clock.md), [H-CLOSURE.md](H-CLOSURE.md).

**Read in part** (headers, statements, joins, base lists): the remaining `r3-k7-clock-*` and
`h4-k7-clock-*` leaves named in §3; [H-ROUND2.md](H-ROUND2.md).

**Quoted, not read:** none used. Hartman's *Ordinary Differential Equations*, Stiefel–Scheifele,
Rudin, Niven, Archimedes: cited by siblings, **not read here**, and nothing rests on them. No
float run is used: every number is exact (the binet-timing float is evidence and is said so).

**Joins made only by reading.** **J2** (the audit): the *enumeration* of the direct family's
prose base lists, and the finite matching of each row of §3.2 to the leaf that states the gap.
The r3 enumeration is machine output; the direct-family enumeration is a reading. **The
reduction of each row to base items is a derivation (§3.2), not a reading.** **J3** (the
obstruction of §4) is quoted from the sibling, which proves it; the cited source lines are
verified here. **The \((3^*)\) read** is dynamical, not calculus: the anchor hit test is proved in
[direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md) and read here by the table's
hit-test rows, and no program here checks it. **§5's scope reading** is the sibling's. No note,
paper or sibling leaf is a premise of any \(B\)-item: \(B_1\)–\(B_9\) are proved from \(P\) alone.

## 7. Checks run, exact results

```
uv run chemlean three_bodies/leaves/h4-k7-clock-calculus-base-one-place.chem.py
 -> B1 to B9 are named sorries; the algebra, the numbers and the propagation are checked
 -> ...: not finished (34 theorems; resting 9 on sorry, 8 on assumptions)   [exit 0]
uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-calculus-base-one-place.chem.py
 -> the same line and exactly the nine named sorries B1..B9 (lines 74,82,90,98,105,113,121,
    129,137) and nothing else   [exit 0]
uv run ruff check ...            -> All checks passed!
uv run ruff format --check ...   -> 1 file already formatted
```

The program states \(B_1\)–\(B_9\) as named sorries (the base, in one place), checks the exact
numbers and the algebraic shadows, **and** carries the two propagation theorems that show the
identities' *propagation* is machine text (a `gronwall` with \(K=0\) and a `lasts`), so the leaf
itself witnesses the statable side of §4's split. Audit, this run (exact `--sorries` names):
`r3-k7-clock-duhamel` 1; `integrated-twice` 2; `turn-integrals` 4; `regularised-ode` 4 in one
group (`calculus_joins`); `tide-field-bound` 3 in one group (`hand_joins`); `energy-drift` 1;
`eccentricity-window` 2 named (5 theorems resting); `apoapsis-counterexample` 3;
`continuation` 4 assembly plus imported; `h4-k7-clock-lifted-hit` 11; `lifted-periapsis` 4;
`binet-periapsis` 1; `binet-timing` 4; `osculating-calculus-base` 9; `osculating-window-closure`
1; `osculating-floor-assembly` 2; `counterexample-propagation` 5; `calculus-base` 1;
`two-clock-cover` 5; `no-integral-rule` ok (20); `section3-section5-separation` ok;
`sundman-oscillator`, `element-tube`, `drift-floor`, `windowed-eccentricity`, `inner-floor-assembly`,
`first-exit-gapfree`, `direct-first-exit`, `direct-input-packet`, `direct-global-floor` ok
(sorry-free). `r3-k7-clock-anchor-hit-test` and `h4-k7-clock-direct-anchor-conversion` did not
finish in a 120 s timeout here and are **read, not re-run**, consistent with their leaves'
reports. Full `pytest`, repo-wide `ruff`, and `--sorries` on `general_theorem.chem.py` belong to
the final judge.

## 8. What a second agent must check, and the honest status

1. That \(B_1\)–\(B_9\) and the corollaries are the only analytic facts the clock layer uses —
   the derivations of §3.2 and the machine `--sorries` lists (§7).
2. That each proof in §2 is sound, in particular B3 (2.5), B6 (2.6), the strict-margin first exit
   (2.7), D6/D7 (2.10), D8 (2.11) and D9 (2.8).
3. That the primitive reduction of §1 is right: each of \(B_1\)–\(B_9\) is a theorem of \(P\).
4. That §4's statable/unstatable split matches the prover's sources at the pinned commit, and
   that the obstruction is the sibling's (proved), not a gap here.
5. That the counterexample is respected and the window clause is correctly imposed on h14/h311
   (§5).

Until that check the leaf is **proved-conditional**. The mathematical content — the base, the
primitive reduction, and the sufficiency — is proved by hand, with no open reduction in it. What
remains is structural and named: the base is not a formula (proved impossible, §4), the
enumeration of the direct family's prose gaps is a reading (J2), and no second agent has checked.
`strict_closed = true` is **unattainable** for this leaf: it asserts a property of the running
tool, and no leaf of that kind can be strictly closed (§4, the sibling's barrier). The parent core
therefore remains "hand-proved modulo this one named base plus the second-agent check" — as
Strategy 3 intends — and cannot be machine-closed with the current prover.
