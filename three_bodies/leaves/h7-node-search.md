# H7 node search: the local-to-global certificate

Serves H7, blocker B2 of `h7-effective-tree-descent.md`.
Result: **the local-to-global part is reduced to an exact, checkable certificate
at each minimal prime over `(s)`, and the passage from those certificates to
one global `(b,d_1,h)` is proved.** The existence of the local certificates is
not proved here. This does not close B2, NS, or H7.

**Micro-obligation B2-G, `strict_closed = false`:** the independently reviewed conditional hand
proof below shows that local unithood at all the relevant minimal primes is equivalent to finite
polynomial certificates, and combines those certificates into the global identity and dimension
drop in note 125 (N). It is **not strict**: no chemlean program checks the commutative algebra, and
the note-125 local structural facts remain read joins. The local existence problem B2-L remains open.

## Joins made by reading (no program checks these)

1. The local structural facts about `R_p` and its `s`-adic completion are the
   ones stated in note 125 section 3. I checked their use in the certificate
   equivalence, but did not reprove Noether normalization or the finite-module
   construction.
2. Existence of a local unit is still conditional on the no-algebraic-arc input
   B1. Nothing here proves the physical or clock no-arc assertion.
3. Primary decomposition, ideal membership, and prime avoidance over `Q` are
   used as exact rational algorithms. No chemlean implementation is assumed.
4. The dimension formulas used are for finitely generated domains over `Q`.
   They are standard commutative algebra, not chemlean facts.
5. No real-family estimate, height bound, boundedness assumption, or subpower
   assumption enters B2-G. Those belong to B4 and are not supplied here.

## Sources actually read

* `h7-effective-tree-descent.md`, its independent review, and its recheck, all
  in full.
* `h7-effective-threshold-or-impossibility.md` and its chemlean file, in full.
* Note 125, all sections; note 126 section 4; note 129 section 5; note 186
  sections 3 and 4. Note 125 sections 3 to 5 are the source of the proposed
  local-unit and common-`b` argument.
* Guardia, Martin, Paradela and Seara, *Hyperbolic dynamics and oscillatory
  motions in the 3 body problem*, arXiv:2207.14351v1, the abstract and section
  1 through Theorems 1.3 and 1.4, from the repository's PDF text. This is the
  GMPS material relevant to separating the dynamical source family from the
  algebraic certificate. It contains no prime-ideal, Puiseux-arc, or
  local-to-global descent statement, and no assertion from GMPS is used in the
  proof below.
* The Stacks lemmas cited by note 125 were not opened. Their statements are
  quoted only through note 125. No other external source was used.

## 1. Exact restatement of B2

Let `W` be the finitely presented adjoined `Q`-variety for one fixed series,
and let

    F = sum_(j>=0) s^j J_j,       J_j in Q[W].

For **every** `Q`-irreducible closed node `A` of the proposed tree, put
`R=Q[A]`, a finitely generated domain, and `d=dim R`. The nontrivial case is
`d>=1` and `s` nonzero, nonconstant, and nonunit in `R`. The cases `s=0`,
constant `s`, zero-dimensional `A`, and unit `s` are separate node-search cases;
B2 is not allowed to assume them away.

Let

    Min_R(s) = {p : p is minimal among primes of R containing s}.

This set is finite. For every `p in Min_R(s)`, `dim R/p=d-1`. Write
`O=R_p` and `B` for the `s`-adic completion of `O`. The local order of `F` at
`p` is

    b_p = min { b>=0 : s^b in F B },

with `b_p=infinity` if no such `b` exists. Since `s` is inverted, finiteness of
`b_p` is exactly the assertion that `F` is a unit in `B[1/s]`.

The proposed no-arc route to finiteness quantifies over **every** maximal ideal
of `B[1/s]` containing `F`. The residue field is finite over `k((s))`, where
`k` is the coefficient field constructed in note 125 section 3. After embedding
`k` in `C`, the lifted coordinates become convergent Puiseux series with a
common substitution

    s = t^a,        a a positive integer,

with no negative powers of `t`, and `F` vanishes to **all** orders. Coefficient
specialization must then produce an arc over a number field satisfying all the
adjoined identities. Thus the needed no-arc hypothesis is for complex algebraic
Puiseux arcs, with their reciprocal/nonvanishing conditions. A statement only
about real arcs is insufficient. The real lifted family `X cap A(R)` enters
only later, through the truncation and height estimates.

The required global conclusion is one triple `(b,d_1,h)`, with `b>=0` and
`d_1,h` polynomial representatives in `R`, such that

    d_1 F_<(b+1) = s^b h       in R,                         (N1)

    dim R/(s,h) <= d-2.                                       (N2)

Here `F_<(b+1)=sum_(j<=b)s^j J_j`, and negative dimension means the zero ring.
The same `b` must work at **all** primes in `Min_R(s)`. If `s` is a unit, the
list is empty and note 125 takes `b=0`, `d_1=h=0`; then `(s,h)=(1)`.

After this algebraic step, for `k>=1` and `h_i=d_1J_(b+i)`, a point bad through
order `b+k` is supposed to satisfy

    h + sum_(i=1)^(k-1) s^i h_i = O(s^k).                     (E)

The later Hilbert search uses `k=floor((C+1)l)+1` and, in the bounded
presentation, `K_A=b+k+3`. Those numerical orders are not part of B2-G.

**Bounded versus subpower.** B2 and B2-G are statements in `R` and its local
completions. Neither bounded lifted coordinates nor bounded real arcs are
assumed. Under subpower growth, (E) is expected only as
`O_epsilon(s^(k-epsilon))`; this changes B4, not (N1)-(N2). In particular, a
unit coordinate `s` still gives no positive lower bound on the real family, so
B2-G does not repair the unit case of subpower NS.

## 2. A finite certificate at one prime

For `p in Min_R(s)` and `b>=0`, define a **local certificate** `C(p,b)` to be a
pair `(d_p,h_p)` of elements of `R` such that

    d_p F_<(b+1) = s^b h_p in R,
    d_p != 0,                 h_p not in p.                  (C)

This is finite rational data. For polynomial representatives, both the ideal
identity and nonmembership in `p` are exact Groebner-basis tests.

### Lemma 1 (local equivalence)

With the local structure of note 125 section 3, for each fixed `b`, `b_p<=b` if and only if a
certificate `C(p,b)` exists. Taking the maximum of the finite local orders gives a common `b`.

**Proof: unit implies certificate.** If `b_p<=b`, there is `q in B` with
`s^b=Fq`. Since

    F-F_<(b+1) in s^(b+1) B,

we get

    s^b in (F_<(b+1),s^(b+1))B.

The completion `B` is faithfully flat over the Noetherian local ring `O`, and
extended ideals contract to themselves. Hence

    s^b in (F_<(b+1),s^(b+1))O.

Clearing a common denominator outside `p` gives `a,c,w in R`, `a not in p`,
with

    c F_<(b+1) = s^b(a-sw)       in O.

Choose `u not in p` clearing the remaining localization denominator, so this
identity holds in `R` after multiplication by `u`. Put

    d_p=uc,       h_p=u(a-sw).

Then `h_p mod p=ua mod p` is nonzero. Also `d_p!=0`: otherwise the identity
would give `s^b h_p=0` in the domain `R`, while `s!=0` and `h_p!=0`.

**Proof: certificate implies unit.** Work in `B[1/s]`. Note 125 section 3
shows that every nonzero element of `O` maps injectively and becomes a unit
after inversion of `s`: its minimal polynomial over `k(s)` has nonzero constant
term. Thus `d_p` is a unit in `B[1/s]`, and `h_p` is already a unit because
`h_p not in p`. Equation (C) therefore gives

    F_<(b+1) = s^b u_0

for a unit `u_0 in B[1/s]`. Moreover `F-F_<(b+1)=s^(b+1)G` for some `G` in the
image of `R[[s]]` in `B`. Consequently

    F = s^b u_0(1+sG_1)

for some `G_1 in B[1/s]`. The last factor is invertible by its geometric
series, whose coefficients lie in `B`. Hence `F` is `s^b` times a unit in
`B[1/s]`, as required. QED.

The exact obstruction is therefore not an existential statement about an
infinite inverse in a completion. At a fixed `p`, it is the search for one
finite tuple `(b,d_p,h_p)` satisfying (C).

## 3. B2-G: one global pair from the finite list

### Lemma 2 (combination and dimension drop)

Suppose `C(p,b)` exists for every `p in Min_R(s)`, with one common `b`. Then
there are rational coefficients and a global pair `(d_1,h)` satisfying (N1),
`h not in p` for every `p in Min_R(s)`, and (N2). Conversely, a global pair
with this prime-avoidance property restricts to a certificate at every `p`.

**Proof.** Write the finite list as `p_1,...,p_n`, and let `(d_i,h_i)` be its
certificates. For `lambda=(lambda_i) in Q^n`, define

    d(lambda)=sum_i lambda_i d_i,       h(lambda)=sum_i lambda_i h_i.

Linearity gives

    d(lambda) F_<(b+1)=s^b h(lambda).

For each fixed `p_j`, the set of `lambda` for which `h(lambda) in p_j` is a
proper `Q`-linear subspace: the vector with only `lambda_j=1` is excluded
because `h_j not in p_j`. A finite union of proper subspaces over infinite
`Q` is not all of `Q^n`. Choose `lambda` outside all these subspaces and set
`d_1=d(lambda)`, `h=h(lambda)`. Then `h not in p_j` for every `j`. As before,
`d_1!=0`, since otherwise `s^b h=0` in the domain `R`. This proves (N1).

For (N2), let `q` be any minimal prime over `(s,h)`. Choose `p in Min_R(s)`
with `p contained in q`. If `dim R/q>=d-1`, the dimension formula for the
finitely generated domain `R`, together with `dim R/p=d-1`, forces `p=q`; a
strict inclusion would lower the quotient dimension. But `h in q` while
`h not in p`, a contradiction. Therefore every component of `R/(s,h)` has
dimension at most `d-2`. The converse is immediate by taking `(d_p,h_p)=(d_1,h)`.
QED.

A common `b` is automatic if the local units exist: take the maximum of the
finitely many `b_p`, or simply enumerate one common `b` and all the certificate
pairs simultaneously. In the empty-list, unit-`s` case, `(b,d_1,h)=(0,0,0)`
gives (N1) and the zero ring in (N2).

### Algorithmic content

For each node, compute `Min_R(s)` exactly. Dovetail tuples
`(b,d_p,h_p)` over a common `b`. The tests in (C) are decidable over `Q`.
Lemma 1 proves that the search finds a tuple if all local units exist. Then
enumerate rational `lambda` until `h(lambda)` avoids every prime; Lemma 2 proves
that this second search halts and gives (N1)-(N2). No a priori bound on `b`, on
certificate size, or on the running time is claimed.

## 4. What remains open, and arguments tried

**Later reduction:** `h7-local-unit-existence.md` and its independent review give a sound conditional
hand proof of B2-L from the complex algebraic no-arc premise CNA. It is not strict. CNA and the
per-series presentation joins remain open; the original local obligation is:

> For every admissible irreducible node `A` and every `p in Min_R(s)`, prove
> that `F` is a unit in `B[1/s]`, equivalently produce finite data satisfying
> (C).

Note 125 sections 3 and 4 propose to prove B2-L by passing from a nonunit to a
maximal ideal, then to a convergent complex Puiseux arc, and finally specializing
all coefficients to a number field. The load-bearing checks are precisely:

1. injectivity and unithood of nonzero elements of `O` after completion and
   inversion of `s`;
2. convergence, integrality, and the common ramification order `a` of all
   coordinate series;
3. preservation of every adjoined reciprocal/nonvanishing identity;
4. finite generation and number-field specialization of **all** Puiseux
   coefficients, including the nonzero prepared-tail slopes;
5. application of B1 to that complex algebraic arc, not merely to a real arc.

This leaf does not close those five checks or B1. It also does not replace them
by a few examples.

I tried three alternative escapes and rejected them:

* **One prime at a time without combination.** Different `h_p` can vanish at
  other minimal primes, so a single local identity need not give (N2). The
  rational prime-avoidance combination is essential and is proved above.
* **Choosing arbitrary linear combinations.** Over a finite field the union
  argument can fail; over `Q` it succeeds. This is why rational, rather than
  modular, combination data are used.
* **Deriving a real small-`s` threshold from the algebraic certificate.** This
  is invalid without the real-family estimates. The curve `su=1` is the unit
  counterexample when only subpower coordinate growth is known.

No counterexample to B2-G was found; it is proved. No complete proof of B2-L is
claimed.

## 5. Consequence for the parent

The parent search can now be stated without an unexamined phrase "clear local
denominators": search for (C), combine by prime avoidance, and test (N2). This
is a total local-to-global procedure **conditional on B2-L**. It uses no pending
chemlean feature and no boundedness restriction.

It does not close the parent's
`descent_runs_on_every_irreducible_subvariety`: B2-L and B1 remain, and B3 still
covers the Hilbert/Bezout facts. Even a full NS would leave B4 (including the
subpower real estimates and unit case) and B5 (the separate series variants).
H7 is therefore not closed.
