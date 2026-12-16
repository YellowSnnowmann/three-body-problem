# 19. Cited theorems, checked against their sources

**Two places are wrong as written.** Leaf B3b of [`b_oneenergy`](../b_oneenergy.totum.py) says more
than Sundman's theorem does, and is false. A step in [`b_planar`](../b_planar.totum.py) draws from
dimension theory what that theorem does not give. Smaller faults follow. The KAM constants of
[`for_ever_fence_kam`](../for_ever_fence_kam.totum.py) agree with the paper.

This note changes no claim and no proof. It says what each source says, and whether our use of it
agrees.

## How to read this

Each source has one mark.

- **read in part**: I opened the text and read the statement and what is around it.
- **abstract only**: I read the abstract.
- **search excerpt**: I saw passages that a search engine returned. Nothing should rest on it.
- **not obtained**: I have not seen the text.

No source was read from end to end. Old scans were read through a text layer with errors in it, so a
long formula taken from one should be checked by eye. "Mine" marks a step of my own, in words, that
nobody else has checked. The sources were fetched on 2026-12-11 and 2026-12-12.

## 1. Mismatches

### 1.1 Leaf B3b is false as stated

**What we say.** `b3b_three_within_a_small_size_need_no_spin`: "if the spin c is not 0, the three are
never all within a size that depends on c, G and the masses". It is marked assumed, "textbook:
Sundman 1912".

**What Sundman says** ([Acta Math. 36 (1912) 105-179][sundman], read in part):

> Si les constantes des aires ne sont pas nulles toutes les trois, on peut, les circonstances
> initiales étant données, indiquer une limite positive au dessous de laquelle les deux plus grandes
> des distances entre les corps ne descendent jamais.

So the floor is found **once the start is given**. In the body of the paper `R > L`, where `L` is
made of `R` and `dR/dt` at the start, the energy and the spin. The two largest distances stay above
a third of it.

**Why our form is false** (mine). Take `G = 1`, masses 1, 1, 1, and a pair released from rest at
distance 1/100000. Put the third body 1/1000 from the middle of the pair, on the line of the pair,
and give it a speed of 300 across that line, as seen from the middle of the pair. Keep the centre
of mass at rest. Then the spin is
`(2/3) (1/1000) 300 = 1/5`. The energy is below 0, because the pair's `-1/r = -100000` is far larger
than `(1/2) (2/3) 300^2 = 30000`. All three are within 2/1000. The same build works for any spin,
any energy below 0 and any small size: make the speed `c / (n D)` and the pair tight enough.

The same is in print. [Moeckel 2026][moeckel26] (read in part), Theorem 1, builds motions of negative
energy with `U >= K` for all time, for any `K`, with spin not 0. In his proof the size `sqrt(I)` has
a least value `r0` that may be taken as small as one likes. [Chenciner's notes][ravello] (read in
part), section 7, give the right form:

> For given values of the total energy H < 0 and angular momentum C != 0 [...] there exists a lower
> bound rmin of the size of any bounded motion: as soon as the size of the system becomes smaller,
> one of the bodies at least escapes to infinity.

He credits it to Marchal and Saari. The word **bounded** cannot be left out.

**What it touches.** The leaf is used to say that with `c > 0`, only the pair that Hill keeps can
hit. That is part of NOHIT for the 6 open one-energy starts. It does not follow from the leaf as
written.

**Two ways to mend it** (neither is done here).

1. For each start, work out Sundman's `L` from the start itself, and check that `2 d < L / 3`.
2. Use the Marchal and Saari form for motions that stay, with `r_min(E, c)` written out. Moeckel's
   inequality (7) points at one: with `h < 0` and spin `w`, a least value `r0` of `sqrt(I)` with
   `r0^2 < w^2 / (2 |h|)` is followed by a rise to at least `w^2 / (2 |h| r0)`.

The other use of Sundman, in `tree_who_can_leave` (no hit of all three if the spin is not 0), agrees
with the paper.

### 1.2 Dimension theory does not say that the tori leave the rest connected

**What we say** ([`b_planar`](../b_planar.totum.py), [note 14](14-b-planar.md) section 3): a closed set
of dimension at most `n - 2` divides no connected `n`-manifold, "so with 3 degrees of freedom the
complement of the tori is connected".

**What the book says** (Hurewicz and Wallman, *Dimension Theory*, [scan][hw], read in part):

> Theorem IV 4. E_n cannot be disconnected by a subset of dimension <= n - 2.
> Corollary 1. S_n, and more generally, any n-dimensional manifold, cannot be disconnected by a
> subset of dimension <= n - 2.

The number IV 4 was right. The manifold form is its Corollary 1.

**The gap.** It is about **one** set of dimension at most `n - 2`. One torus (dimension 2 in 4) is such
a set, so one torus divides nothing. The tori of KAM together are uncountably many, with positive
volume. Their union need not have dimension 2, and nothing in the theorem bounds it. So "the
complement of the tori is connected" does not follow from this book. It needs the geometry of the
KAM tori, which is what [note 9 on the 195](9-kam-for-the-195.md) takes from Cheng and Xue. The claim
that "a torus is no wall" stands.

### 1.3 Bruns is about space, not the plane

**What we say.** [Note 14](14-b-planar.md), in a section on the plane: "the only algebraic kept numbers
of three bodies are the classical ten".

**What is so.** Bruns' theorem of 1887 is for three bodies in space. The plane has 6 classical
integrals, not 10. The plane needs [Julliard-Tosel, Celest. Mech. 76 (2000) 241-281][jt] (**abstract
only**):

> In the Newtonian (n+1)-body problem in R^p with n >= 2 and 1 <= p <= n+1, every first integral
> which is algebraic with respect to positions, linear momenta and time, is an algebraic function of
> the classical first integrals [...]

Her abstract also says the old proofs had mistakes. Two limits for our use: it is about algebraic
functions **of** the classical integrals, and about integrals on the whole phase space. It says
nothing of a set that is kept at one energy and spin only. Note 14 already says it does not rule out
a set that is not algebraic.

### 1.4 The KAM theorem has another number in print

We cite "Found. Comput. Math. 17 (2017), Theorem 2.5". Theorem 2.5 is the number in
[arXiv:1601.00084v1][fhlax]. In the [published text][fhlpub] (the authors' copy at the University of
Barcelona, read in part) it is **Theorem 2.6**, and the step lemma 2.8 is 2.9.

The printed version also adds one strict bound to H3, on `N0^T (Ω∘K) N0`, keeps it under control
through the steps, and gives it an entry in (71) and (109). The arXiv version did not control it
again after a step. For `n = 1` that matrix is 0, and the paper says of this case that "the third
element in (109) is removed". So our numbers do not change. The citation should say which version
it means.

### 1.5 Small points

- **The map's domain.** The theorem asks for `F : A -> A`, exact symplectic, homotopic to the
  identity, on an annulus `A`. Our `P` takes a thin ring into a slightly larger one (mine: the proof
  only applies `P` near the curve, but that is not said in the paper). For exactness, the argument
  from the return map of a flow (Poincaré and Cartan) fits a ring. An argument through the fixed
  point in the middle needs `P` on the whole disc, which the Taylor models of B2 do not cover.
- **Saari and collisions.** `tree_collisions` cites "measure 0 (Saari, 1971)". Saari's second paper of
  1973 says, by a search excerpt, that the first had an error for some multiple collisions. Cite
  both. Fleischer and Knauf (section 2) give a proof that was read.
- **Collinear motions.** `rare_starts` says that on a line every start leads to a collision. That
  holds if a collision in the past counts. With energy at least 0, three bodies that fly apart need
  not meet again (mine).

## 2. What agrees

In order of how much rests on it.

### 2.1 Figueras, Haro and Luque: the KAM theorem

The fences that show a start never leaves rest on it. **Read in part**: the hypotheses H1 to H5, the
conditions, section 5.6 with all constants, in both versions.

- The frequency condition is `|k ω - m| >= γ |k|^(-τ)` with `τ >= n`. Ours is `γ = 1/4`, `τ = 1`.
- The result is a curve if `C1 ||E|| / (γ^4 ρ^(4τ)) < 1`, with a second condition (24) that keeps it
  inside the region.
- I worked out again, by hand, each constant of `what_the_kam_theorem_asks` for `n = τ = 1`, against
  section 5.6: the constants c1 to c15, the hats, the betas, σ*, the four terms of C1 and the second
  condition. **All agree.** Where the text of the proof has a factor 1 and section 5.6 has 2, we use
  2, which is the safer.

### 2.2 Rüssmann's constant

The paper, equation (96):

> c_R <= sqrt(2^(n-3) ζ(2, 2^τ) (2π)^(-2τ) Γ(2τ+1))

With `n = τ = 1` and `ζ(2, 2) = π^2/6 - 1` this is `sqrt(ζ / (8 π^2)) = 0.09038...`, below our
`0.0905`. It agrees. A float check, mine: for our frequency the sum that the lemma bounds stays at
or below 0.0221 for widths from 1/10000 to 1.

### 2.3 Moser's twist theorem

`for_ever_fence.a_twist_makes_fences` asks: keeps area, analytic, the eigenvalue of size 1 with no
power 1, 2, 3 or 4 equal to 1, first Birkhoff number not 0. [Chenciner, *Perturbing a planar
rotation*][rot] (read in part) states Theorem 3 (Moser 1962): with `λ^q != 1` for `q` from 1 to 4 the
normal form is `z exp(2πi (ω + b1 |z|^2))`, and circles with a Diophantine rotation close to `ω` give
invariant curves. `b1 != 0` is what makes the angles differ. It agrees. Siegel and Moser's book and
Moser's paper of 1962 were **not obtained**.

### 2.4 Chazy's final motions

[Chazy, Ann. ENS 39 (1922)][chazy] (read in part: the introduction, the end of chapter III, the start
of chapter IV). Below zero energy, a motion with growing size is hyperbolic-elliptic or
parabolic-elliptic, and otherwise the size stays bounded or is large again and again. At zero energy:
hyperbolic-elliptic or, in exceptional cases, parabolic. This is what `general_theorem` and
`fact_what_is_left` use. The list of classes is restated in [Guardia, Martín, Paradela and
Seara][gmps] (read in part), Theorem 1.1.

### 2.5 Marchal and Saari, as `fact_steady_speeds` quotes them

[Maderna and Venturelli][mv] (read in part) quote: "Either R(t)/t → +∞ and r(t) → 0, or there is a
configuration a such that x(t) = ta + O(t^(2/3))." They state it for any motion of `N` bodies with no
sign of the energy. We quote it for three bodies with `E > 0`, which is a case of it. The paper of
1976 was **not obtained**.

### 2.6 Collisions have measure zero, and the oscillating motions

- [Fleischer and Knauf][fk] (read in part), Theorem 2.5: for all `n`, all `d >= 2` and all `E`, the
  starts that end in a collision have Liouville measure zero, for admissible pulls. In one dimension
  their Theorem 7.1 covers only collisions of more than two. It agrees with `rare_starts`.
- [Guardia et al][gmps], Question 1.2: whether the oscillating motions have positive measure. They say
  Alekseev conjectured zero and gave it to Kolmogorov, and that it "remains wide open". Their Theorem
  1.3 gives oscillating motions in the planar problem at negative energy for `m0 != m1`. It agrees.

### 2.7 Central configurations: `j_hill`

[Moeckel, *Lectures on central configurations*][cc] (read in part). Proposition 18, Moulton's theorem:
"there is a unique normalized collinear central configuration for each ordering of the masses along
the line". Proposition 19: each is nondegenerate with index `(d - 1)(n - 2)`, which is 1 for three
bodies in the plane, so a saddle. The quintic (51) has one change of sign. All agree with `j_hill`.

The step "pair (i, j) is cut off when K is above the values at i and at j" I did not find stated.
The reason is short (mine): the saddle with body i between is the pass from the collision (i, j) to
the collision (i, k). It stays **not read**.

### 2.8 Marsden and Weinstein: the count in `b_planar`

[Marsden and Weinstein, Rep. Math. Phys. 5 (1974) 121][mw] (read in part), Theorem 1: if `G_μ` acts
freely and properly on the level of a weakly regular value `μ`, the quotient is symplectic. "If ψ is
a submersion, then dim P_μ = dim P - dim G - dim G_μ." It agrees. The turns act freely when the spin
is not 0 and the circle is compact, so the conditions hold (mine). This gives 8 - 1 - 1 = 6 in the
plane and 12 - 3 - 1 = 8 in space.

### 2.9 Flips in the plane

[Li, Naoz, Kocsis and Loeb, ApJ 785 (2014) 116](https://arxiv.org/abs/1310.6044) (abstract and
introduction read): an almost coplanar triple with both orbits eccentric can reach very high
eccentricity and flip by about 180 degrees, from the octupole term. It agrees with note 14. It is a
result of averaged equations, not of the full problem.

## 3. Where else a source is cited unread

Found with `grep` for "memory", "not read", "textbook". Ranked by what rests on them.

| rank | what | where | now |
| --- | --- | --- | --- |
| 1 | KAM theorem, Rüssmann | `for_ever_fence_kam`, `for_ever_staying`, note 9 | 2.1, 2.2 |
| 2 | Moser's twist theorem | `for_ever_fence` | 2.3 |
| 3 | Sundman | `b_oneenergy` B3b, `tree_who_can_leave` | **1.1** |
| 4 | Chazy, Marchal and Saari | `general_theorem`, `fact_*` | 2.4, 2.5 |
| 5 | one motion per start, it keeps volume, Brouwer | `settled_by`, `what_staying_*`, note 12 | standard, not checked |
| 6 | Legendre bound, virial, series | `b_nested`, `j_monotone`, `tree_what_is_left` | standard, not checked |
| 7 | Hurewicz and Wallman, Marsden and Weinstein | `b_planar` | **1.2**, 2.8 |
| 8 | Bruns, Poincaré | notes 8 and 14 | **1.3** |
| 9 | Moulton, Morse | `j_hill`, note 13 | 2.7 |
| 10 | secular theory: Kozai, Lidov, quadrupole | `j_secular`, `j_nohit`, `j_data` | not read |
| 11 | Nekhoroshev, Niederman | notes 7, 13, 14 | not read beyond note 9 |
| 12 | Alekseev, Sitnikov, Painlevé, Szebehely | notes 7, 11 | not read |
| 13 | cones of Capiński and Zgliczyński | note 12 | not read |

Ranks 10 to 13 only say what to try, or why something was not tried. No claim that is marked proved
was found to rest on them. Note 15 uses no outside paper.

## 4. Not obtained

- Marchal and Saari, J. Differential Equations 20 (1976): the site did not answer.
- Saari's papers on collisions (1971, 1973): the site refused. Search excerpts only.
- Siegel and Moser, *Lectures on Celestial Mechanics*; Moser 1962.
- Bruns 1887; the full text of Julliard-Tosel.
- McGehee 1973: **abstract only**. It proves the parabolic orbits form a manifold in three cases:
  restricted, Sitnikov and collinear. It does not cover the planar problem of three masses.
- Painlevé; Szebehely; Marchal and Bozis 1982; Lidov 1962; Kozai 1962; Alekseev 1968.

## 5. Recent work near the open question

**I found no paper that decides, for a given start with E < 0, whether it stays for ever.** A search
is not a proof that there is none.

- [Moeckel 2026][moeckel26] (read in part). See 1.1. A large `U` for all time does not mean bounded:
  in his motions the third body leaves both ways.
- [Figueras and Haro 2024][sjs], Sun, Jupiter and Saturn in the plane (abstract and part of the
  introduction read). Numerics that "a KAM theorem can be applied" to give a torus. The authors call
  it evidence, not a proof. It is the closest to our B for a start without symmetry. Note that a
  torus in this problem walls in nothing around it (note 9 on the 195).
- [Guardia et al][gmps] (read in part). Motions that combine all final motions, `m0 != m1`, negative
  energy, large spin. So near parabolic infinity, "stays" and "leaves" are mixed very finely.
- [Guardia and Paradela 2025](https://arxiv.org/abs/2512.02133) (search excerpt): orbits dense in an
  open part of parabolic infinity.
- [Baldomá, Fontich and Martín 2024](https://doi.org/10.1007/s00205-024-01995-9) (search excerpt):
  invariant manifolds of parabolic motions. [Note 16](16-b-radial-graph.md) has a unique speed of
  escape at zero speed. That looks like one side of such a manifold, so look here before calling it
  new. I did not compare the statements.

[sundman]: https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5229-11511_2006_Article_BF02422379.pdf
[moeckel26]: https://arxiv.org/abs/2603.08833v1
[ravello]: https://perso.imcce.fr/alain-chenciner/1997Ravello.pdf
[hw]: https://archive.org/details/in.ernet.dli.2015.84609
[jt]: https://doi.org/10.1023/a:1008346516349
[fhlax]: https://arxiv.org/abs/1601.00084v1
[fhlpub]: https://diposit.ub.edu/dspace/handle/2445/192693
[rot]: https://perso.imcce.fr/alain-chenciner/Rotations.pdf
[chazy]: https://www.numdam.org/item/10.24033/asens.739.pdf
[gmps]: https://arxiv.org/abs/2207.14351
[mv]: https://arxiv.org/abs/1908.09252
[fk]: https://arxiv.org/abs/1802.08564
[cc]: https://www-users.cse.umn.edu/~rmoeckel/notes/CentralConfigurations.pdf
[mw]: http://www.cds.caltech.edu/~marsden/bib/1974/01-MaWe1974/MaWe1974.pdf
[sjs]: https://link.springer.com/article/10.1007/s00332-024-10109-4
