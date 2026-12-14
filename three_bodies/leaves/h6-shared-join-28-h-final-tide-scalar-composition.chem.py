"""The exact scalar composition that turns the tide ingredients into |<Psi>| <= C_Psi p^6 xi^3.

Shared join **h6-shared-join-28-h-final-tide-scalar-composition**.  The consumer
h4-k4-cnew-mean-tide-bound (markdown sections 1 and 5, program
h4-k4-cnew-mean-tide-bound.chem.py) proves the ingredients and states the chain

    |Psi| = G m3 |S| <= G m3 (2 mu r^2/R^3) <= 3 G m3 mu r^2/R^3
          <= G m3 M r^2/R^3 <= G m3 M r_+^2 p^6 xi^3,

but never proves the chain itself as one theorem: its the_tidal_potential_bound starts at
3 mu, not at |S|.  What is missing is exactly this short assembly, and nothing else.  This
program supplies it, in four small theorems:

  (1) three_mu_is_at_most_the_total_mass_here
        composes the checked source theorem three_mu_is_at_most_the_total_mass (through
        `use`, with `where` on its generic unknowns) to give 3 mu <= M from the mass
        algebra m1 + m2 = M, mu M = m1 m2.  This is the "3 mu <= M" ingredient;

  (2) the_tidal_potential_bound_tail
        from 3 mu <= M, r <= r_+, and xi p^2 R = 1 (so 1/R^3 = p^6 xi^3) gives
        3 G m3 mu r^2/R^3 <= G m3 M r_+^2 p^6 xi^3.  This is verbatim the second claim
        that the consumer's the_tidal_potential_bound shows; here it is re-derived from
        its first claim (3 mu <= M) and the definitions, so it is not an extra assumption;

  (3) the_two_mu_tide_form_is_at_most_C_psi
        the one new scalar step, 2 mu <= 3 mu (mu >= 0), which carries the sharp
        two-sided tide bound to the 3 mu form that (2) bounds;

  (4) the_mean_tide_is_at_most_C_psi_p_six_xi_cubed
        the assembly: from the consumer's tide_high conclusion S <= 2 mu r^2/R^3 and
        tide_low conclusion -(mu r^2)/(2 R^3) <= S, and the chain through (1)-(3), it
        proves both  G m3 S <= C_Psi p^6 xi^3  and  -C_Psi p^6 xi^3 <= G m3 S, i.e.
        |G m3 S| <= C_Psi p^6 xi^3 with C_Psi = G m3 M r_+^2, free of the band width d.

The two tide conclusions are taken as the hypotheses of (4): they are the shown claims of
tide_high and tide_low, which rest on the consumer's geometry hypotheses (its G-geom join)
and are checked there.  This leaf assembles them; it does not re-open the geometry, and it
adds no join by reading.  Every inequality here is exact ordered-field algebra checked by
chemlean, for every value of the unknowns, with the exact sample named in each `example`.

There is no `sorry`, no float, no new read join, and no open reduction.  The single source
actually read for the statement is h4-k4-cnew-mean-tide-bound (markdown sections 1-5 and the
program); see the .md beside this file.
"""

from chemlean import *

# The checked source program, used only for its three_mu_is_at_most_the_total_mass.  Its
# generic unknowns tm1_, tm2_, tM_ are public, so `where` can put in the consumer's masses.
_source = use("h4-k4-cnew-mean-tide-bound")

# Generic unknowns shared across the chained theorems, so that each can be used with `.where`
# at the next theorem's concrete terms.  The leading-letter names keep the roles apart.

km1_, km2_, kM_, kmu_ = unknown("km1_"), unknown("km2_"), unknown("kM_"), unknown("kmu_")
tG_, tm3_, tmu_, tM_, tr_, trplus_, tR_, tp_, txi_ = (
    unknown("tG_"),
    unknown("tm3_"),
    unknown("tmu_"),
    unknown("tM_", above=0),
    unknown("tr_"),
    unknown("trplus_"),
    unknown("tR_", above=0),
    unknown("tp_"),
    unknown("txi_"),
)
cG_, cm3_, cmu_, cM_, cr_, crplus_, cR_, cp_, cxi_ = (
    unknown("cG_"),
    unknown("cm3_"),
    unknown("cmu_"),
    unknown("cM_", above=0),
    unknown("cr_"),
    unknown("crplus_"),
    unknown("cR_", above=0),
    unknown("cp_"),
    unknown("cxi_"),
)


@theorem
def three_mu_is_at_most_the_total_mass_here():
    """3 mu <= M from m1 + m2 = M, mu M = m1 m2, composed from the checked source theorem.

    The source's three_mu_is_at_most_the_total_mass shows 3 m1 m2/M <= M (it rests on the mass
    definitions and m1 m2 <= M^2/4, and on no sorry).  `where` puts the consumer's masses in
    for its tm1_, tm2_, tM_, and the mass relation mu M = m1 m2 turns 3 m1 m2/M into 3 mu.
    """
    with given(
        km1_ > 0,
        km2_ > 0,
        km1_ + km2_ == kM_,
        kmu_ * kM_ == km1_ * km2_,
        example=[km1_ == 1, km2_ == 1, kM_ == 2, kmu_ == exact("1/2")],
    ):
        return show(
            3 * kmu_ <= kM_,
            using=[
                _source.three_mu_is_at_most_the_total_mass.where(
                    [(_source.tm1_, km1_), (_source.tm2_, km2_), (_source.tM_, kM_)]
                )
            ],
        )


@theorem
def the_tidal_potential_bound_tail():
    """3 G m3 mu r^2/R^3 <= G m3 M r_+^2 p^6 xi^3, the second claim of the_tidal_potential_bound.

    From 3 mu <= M and G m3 r^2/R^3 >= 0, 3 G m3 mu r^2/R^3 <= G m3 M r^2/R^3; from
    0 <= r <= r_+, r^2 <= r_+^2, and M, G, m3 >= 0 give <= G m3 M r_+^2/R^3; finally
    xi p^2 R = 1 gives 1/R^3 = p^6 xi^3.  Every step is exact algebra.
    """
    with given(
        tG_ > 0,
        tm3_ > 0,
        tmu_ > 0,
        tM_ > 0,
        tr_ >= 0,
        trplus_ >= 0,
        tr_ <= trplus_,
        tR_ > 0,
        tp_ > 0,
        txi_ > 0,
        txi_ * tp_**2 * tR_ == 1,
        3 * tmu_ <= tM_,
        example=[
            tG_ == 1,
            tm3_ == 1,
            tmu_ == 1,
            tM_ == 3,
            tr_ == 0,
            trplus_ == 0,
            tR_ == 1,
            tp_ == 1,
            txi_ == 1,
        ],
    ):
        return show(
            3 * tG_ * tm3_ * tmu_ * tr_**2 / tR_**3
            <= tG_ * tm3_ * tM_ * trplus_**2 * tp_**6 * txi_**3
        )


@theorem
def the_two_mu_tide_form_is_at_most_C_psi():
    """2 G m3 mu r^2/R^3 <= G m3 M r_+^2 p^6 xi^3, the one new scalar step of the assembly.

    Since mu >= 0, 2 mu <= 3 mu, so 2 G m3 mu r^2/R^3 <= 3 G m3 mu r^2/R^3; then the tail
    gives the rest.  This is where the sharp two-sided tide bound (which has the 2 mu) meets
    the 3 mu form that the_tidal_potential_bound carries.
    """
    with given(
        cG_ > 0,
        cm3_ > 0,
        cmu_ > 0,
        cM_ > 0,
        cr_ >= 0,
        crplus_ >= 0,
        cr_ <= crplus_,
        cR_ > 0,
        cp_ > 0,
        cxi_ > 0,
        cxi_ * cp_**2 * cR_ == 1,
        3 * cmu_ <= cM_,
        example=[
            cG_ == 1,
            cm3_ == 1,
            cmu_ == 1,
            cM_ == 3,
            cr_ == 0,
            crplus_ == 0,
            cR_ == 1,
            cp_ == 1,
            cxi_ == 1,
        ],
    ):
        return show(
            2 * cG_ * cm3_ * cmu_ * cr_**2 / cR_**3
            <= cG_ * cm3_ * cM_ * crplus_**2 * cp_**6 * cxi_**3,
            using=[
                the_tidal_potential_bound_tail.where(
                    [
                        (tG_, cG_),
                        (tm3_, cm3_),
                        (tmu_, cmu_),
                        (tM_, cM_),
                        (tr_, cr_),
                        (trplus_, crplus_),
                        (tR_, cR_),
                        (tp_, cp_),
                        (txi_, cxi_),
                    ]
                )
            ],
        )


@theorem
def the_mean_tide_is_at_most_C_psi_p_six_xi_cubed():
    """Both sides of |G m3 S| <= C_Psi p^6 xi^3, C_Psi = G m3 M r_+^2, free of d.

    Hypotheses are the shown claims of the consumer's tide_high and tide_low:
      tide_high:  S <= 2 mu r^2/R^3;
      tide_low:   -(mu r^2)/(2 R^3) <= S.
    With G, m3 > 0, the upper side is
      G m3 S <= G m3 (2 mu r^2/R^3) <= C_Psi p^6 xi^3   (the_two_mu_tide_form_is_at_most_C_psi),
    and the lower side follows from tide_low and mu r^2/(2 R^3) <= 3 mu r^2/R^3 times G m3,
      -C_Psi p^6 xi^3 <= -G m3 (2 mu r^2/R^3) <= G m3 S.
    The mass relation mu M = m1 m2 with m1 + m2 = M feeds 3 mu <= M (theorem (1)) to the
    chain; the definitions r <= r_+ and xi p^2 R = 1 feed the tail.  No band width d
    appears: C_Psi = G m3 M r_+^2 is masses and r_+ only.
    """
    G, m3, S, mu, M, r, rplus, R, p, xi, m1, m2 = (
        unknown("G"),
        unknown("m3"),
        unknown("S"),
        unknown("mu"),
        unknown("M", above=0),
        unknown("r"),
        unknown("rplus"),
        unknown("R", above=0),
        unknown("p"),
        unknown("xi"),
        unknown("m1"),
        unknown("m2"),
    )
    with given(
        G > 0,
        m3 > 0,
        2 * mu * r * r / R**3 >= S,
        -(mu * r * r) / (2 * R**3) <= S,
        mu > 0,
        M > 0,
        r >= 0,
        rplus >= 0,
        r <= rplus,
        R > 0,
        p > 0,
        xi > 0,
        xi * p * p * R == 1,
        m1 > 0,
        m2 > 0,
        m1 + m2 == M,
        mu * M == m1 * m2,
        example=[
            G == 1,
            m3 == 1,
            S == 0,
            mu == exact("1/2"),
            M == 2,
            r == 0,
            rplus == 0,
            R == 1,
            p == 1,
            xi == 1,
            m1 == 1,
            m2 == 1,
        ],
    ):
        C = G * m3 * M * rplus**2 * p**6 * xi**3
        return show(
            G * m3 * S <= C,
            using=[
                three_mu_is_at_most_the_total_mass_here.where(
                    [(km1_, m1), (km2_, m2), (kM_, M), (kmu_, mu)]
                ),
                the_two_mu_tide_form_is_at_most_C_psi.where(
                    [
                        (cG_, G),
                        (cm3_, m3),
                        (cmu_, mu),
                        (cM_, M),
                        (cr_, r),
                        (crplus_, rplus),
                        (cR_, R),
                        (cp_, p),
                        (cxi_, xi),
                    ]
                ),
            ],
        ) and show(
            G * m3 * S >= -C,
            using=[
                three_mu_is_at_most_the_total_mass_here.where(
                    [(km1_, m1), (km2_, m2), (kM_, M), (kmu_, mu)]
                ),
                the_two_mu_tide_form_is_at_most_C_psi.where(
                    [
                        (cG_, G),
                        (cm3_, m3),
                        (cmu_, mu),
                        (cM_, M),
                        (cr_, r),
                        (crplus_, rplus),
                        (cR_, R),
                        (cp_, p),
                        (cxi_, xi),
                    ]
                ),
            ],
        )
