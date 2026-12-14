# Note 27: literature and novelty comparison

## Scope and provisional conclusion

This compares the claim in `notes/27-b-return-codes.md` with primary sources found
in a targeted literature search on 2026-12-14. The claim is for **three positive
point masses under Newtonian gravity, global collision-free forward motion, and
initial data supplied by approximation programs**. It locates boundedness at
Sigma_2 and oscillation at Pi_2, with a repeated-return promise. Exact rational
starts are explicitly excluded.

No earlier statement of that Sigma_2/Pi_2 completeness theorem was found. The
nearest literature establishes different results: universal computation in
contrived smooth potentials or Euler flows, finite-time noncollision-singularity
coding for large Newtonian N, nonpolynomial finite-time three-body simulation, or
speculation about Newtonian stability. This supports **candidate novelty, not a
priority claim**. The search was targeted rather than a systematic review, and
the dynamical result still depends on its separate adversarial reviews.

The rational-start problem remains open. The exact-sign strengthening in note 27
section 6 deliberately produces transcendental launch parameters and therefore
does not settle it.

## Comparison with the closest sources

| Source and access actually obtained | What the source says | Distinction from note 27 |
| --- | --- | --- |
| Cristopher Moore, *Unpredictability and undecidability in dynamical systems*, PRL 64 (1990), [primary PDF read through search extraction](https://sites.santafe.edu/~moore/gs-prl.pdf). | Generalized shifts simulate Turing machines. They embed in billiards and smooth three-dimensional potential systems. | The paper only says it is plausible that similar complexity occurs in the three-body problem. It does not prove Newtonian boundedness undecidable, prescribe return radii, or locate a Newtonian predicate at Sigma_2. |
| Cristopher Moore, *Generalized shifts*, Nonlinearity 4 (1991), [primary PDF read in part](https://sites.santafe.edu/~moore/nonlinearity-gs.pdf). | Undecidable reachability, periodicity and other properties of generalized shifts; suspension in smooth maps and flows. | The systems are not Newtonian point-mass dynamics. No Sigma_2-completeness of global Newtonian boundedness is stated. |
| Warren D. Smith, *Church's thesis meets the N-body problem*, Applied Mathematics and Computation (2006), [full primary text read through search extraction](https://www.rangevoting.org/WarrenSmithPages/homepage/church.pdf). | Modifies Gerver's finite-time noncollision-singularity construction for sufficiently large planar N. Computable infinite trajectory codes yield infinite finite-time histories and a claimed halting-problem encoding. | This is the closest Newtonian precursor, but concerns finite-time singular behavior and finite-time simulation, not global collision-free boundedness or oscillation. Its halting coding is Sigma_1-type and does not give note 27's Sigma_2/Pi_2 classification. Note 27 fixes three bodies and has every trip return with a global positive collision floor. |
| Terence Tao, *On the universality of potential well dynamics*, DPDE 14 (2017), [primary abstract and theorem statements read](https://arxiv.org/abs/1707.02389). | An explicitly constructible coercive smooth potential has bounded computable starts whose entry into an open set encodes halting. | The potential is chosen for the computation and is not the Newtonian three-body potential. Reachability is Sigma_1 in this formulation, not Sigma_2 boundedness. |
| Cardona, Miranda, Peralta-Salas and Presas, *Constructing Turing complete Euler flows in dimension 3*, PNAS 118 (2021), [full primary article read in relevant part](https://pmc.ncbi.nlm.nih.gov/articles/PMC8126859/). | A stationary Euler flow on a Riemannian three-sphere is Turing complete; halting with a prescribed output is equivalent to orbit entry into an open set. | Different equations and predicate. Its reference to undecidable N-body stability cites Moore 1990, which itself only suggests three-body complexity. The citation is not an independent Newtonian boundedness theorem. |
| Vasiliev and Pavlov, *The computational complexity of the initial value problem for the three body problem* (2017), [primary abstract and relevant excerpts read](https://arxiv.org/abs/1704.08762). | Uses Sitnikov oscillations to prove that finite-time IVP computational complexity is not polynomially bounded. | Computational cost at finite time is not undecidability or arithmetic-hierarchy hardness of a global predicate. |
| Galatolo, Hoyrup and Rojas, *Dynamical systems, simulation, abstract computation* (2011), [primary abstract and introduction read](https://arxiv.org/abs/1101.0833). | Surveys computable simulation, invariant measures and invariant sets. | General computable-analysis background, not a Newtonian boundedness hardness theorem. |
| Braverman and Yampolsky, *Computability of Julia sets* (2008), [primary abstract and relevant theorem read](https://arxiv.org/abs/math/0610340). | Quadratic Julia sets can be noncomputable, but every polynomial filled Julia set is computable uniformly from coefficient oracles. | A useful warning against inferring undecidability from complicated bounded-orbit sets. It concerns discrete complex dynamics, not Newtonian flows, and does not supply either direction of note 27. |
| Matthew W. Parker, *Undecidability in R^n* (2003), [primary article text read through search extraction](https://doi.org/10.1086/375472). | Introduces measure-based decidability and proves nondecidability for suitable riddled sets and KAM-torus unions. | The article expressly says undecidability of the full solar-system stability set remains open and depends on unknown facts. Its measure-based notion is not approximation-program Sigma_2 membership. |
| Cardona, Miranda and Peralta-Salas, *Towards a Fluid Computer* (2025), [primary introduction and abstract read](https://link.springer.com/article/10.1007/s10208-025-09699-6). | Reviews Turing-complete Euler flows and lists open universality problems. | A contemporary indication that fluid computation, rather than Newtonian three-body boundedness, is the established result in this line. It does not anticipate note 27. |
| Miranda and Ramos, *Two-dimensional billiards are Turing complete* (2026), [primary abstract and celestial-mechanics discussion read](https://pmc.ncbi.nlm.nih.gov/articles/PMC13578349/). | Proves Turing completeness of two-dimensional billiards and discusses collision-chain analogies in celestial mechanics. | The analogies and singular limits are not a proof of global Newtonian three-body Sigma_2-completeness. This is a billiard result. |

## What would be new if the proof stands

1. An explicit reduction from arbitrary Sigma_2 predicates to boundedness of one
   fixed Newtonian three-body system, uniformly producing approximation programs
   for the launch data.
2. A matching Sigma_2 upper bound on the global-collision-free promise, and the
   complementary Pi_2 result for oscillation under repeated returns.
3. Uniform prescription of every return-maximum band, with geometric growth,
   global distance floors, and effective nested-interval selection.
4. An exact-polynomial-sign oracle strengthening. This is separate from the
   rational-input question and does not improve that case.

These are consequences of the hand argument under review, not certified theorems.
No script certifies an infinite-code orbit.

## Search limits and remaining novelty checks

Searches covered combinations of Newtonian/N-body/three-body with undecidable,
uncomputable, boundedness, escape, oscillation, Sigma_2, arithmetic hierarchy,
Turing completeness, and the names Moore, Smith, Tao, Parker, Vasiliev and
Pavlov. References in the primary fluid and review papers were followed. No
citation database or exhaustive forward-citation search was completed.

Before a publication claims priority, check citing papers of Moore 1990/1991 and
Smith 2006 in MathSciNet/zbMATH/Google Scholar, and search Russian-language work
following Sitnikov, Alekseev and Moser. Also compare against any newer work on
computable final motions. Nothing mathematical in note 27 rests on these sources;
they are used only for attribution and context.
