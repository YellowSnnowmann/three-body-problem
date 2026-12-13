"""H64 no-crossing exclusion: the contradiction step made into explicit thresholds
(leaf r2-g6c-h64-no-crossing-exclusion).

Joins by reading, which no program here checks (listed again in the markdown):
  J1 the localisation chain of note 185 section 5 and note 184 section 2 (energy, alignment,
     c = O(p), v -> 0) is read, not rederived; its O(.) constants are taken as named symbols;
  J2 the alignment lemma of leaf h321 (S^2 >= kappa(T) d^2) and the v-lemma of leaf h331 are used
     as stated there (their own joins J1 to J3 are inherited);
  J3 the exclusion given localisation (note 184 section 5, note 185 section 5, leaves h5-*) is a
     hypothesis, as a sorry;
  J4 the per-circuit drift of j = t/d is s <= C p^-5 exp(-(b0-a)/p^3) (note 185 section 3, eq (6) region);
  J5 exp(y) >= y^4/24 for y >= 0 is the textbook series, stated as a hypothesis.
Each scalar theorem is exact arithmetic. No float.
"""

from chemlean import *


@theorem
def alignment_modulus_with_error_budget():
    """h321: r^2 d^2 <= S^2 (r^2 = kappa). If S <= mu + cep with mu, cep <= delta r / 2 then d <= delta.
    Here mu bounds the scaled binding b/p^2 and cep the O(p) rate errors."""
    d, S, mu, cep, r, delta = (unknown(n) for n in ("d", "S", "mu", "cep", "r", "delta"))
    with given(
        r > 0, d >= 0, S >= 0, mu >= 0, cep >= 0, delta > 0,
        r**2 * d**2 <= S**2, S <= mu + cep,
        mu <= delta * r / 2, cep <= delta * r / 2,
        example=[r == 1, d == 1, S == 1, mu == 1, cep == 0, delta == 2],
    ):
        return (
            show(S <= delta * r)
            and show(S**2 <= (delta * r) ** 2, using=[(delta * r - S) * (delta * r + S)])
            and show(d**2 <= delta**2, using=[(delta**2 * r**2 - r**2 * d**2) * 1])
            and show(d <= delta, using=[(delta - d) * (delta + d)])
        )


@theorem
def buffer_threshold_from_the_exponential():
    """With q = 1/p and Ex = exp(beta q^3) >= beta^4 q^12/24: if beta^4 q >= 48 Cs Cw then
    Ex >= 2 Cs Cw q^11. (Window cost Cw q^6 circuits, drift Cs q^5 / Ex per circuit.)"""
    q, beta, Cs, Cw, Ex = (unknown(n) for n in ("q", "beta", "Cs", "Cw", "Ex"))
    with given(
        q > 0, beta > 0, Cs > 0, Cw > 0,
        Ex >= beta**4 * q**12 / 24,
        beta**4 * q >= 48 * Cs * Cw,
        example=[q == 1, beta == 4, Cs == 1, Cw == 1, Ex == 100],
    ):
        return show(Ex >= 2 * Cs * Cw * q**11, using=[q**11 * (beta**4 * q - 48 * Cs * Cw) / 24])


@theorem
def window_stays_inside_the_buffer():
    """W = Cw q^6, s Ex = Cs q^5, Ex >= 2 Cs Cw q^11: then W s <= 1/2 (the window moves j by at most 1/2)."""
    q, Cs, Cw, Ex, W, s = (unknown(n) for n in ("q", "Cs", "Cw", "Ex", "W", "s"))
    with given(
        q > 0, Cs > 0, Cw > 0, Ex > 0, s > 0,
        W == Cw * q**6, s * Ex == Cs * q**5, Ex >= 2 * Cs * Cw * q**11,
        example=[q == 1, Cs == 1, Cw == 1, Ex == 2, W == 1, s == exact("1/2")],
    ):
        # W s Ex = Cw Cs q^11 <= Ex/2, divide by Ex > 0
        return (
            show(W * s * Ex == Cw * Cs * q**11)
            and show(W * s * Ex <= Ex / 2)
            and show(W * s <= 1 / 2, using=[Ex * (1 / 2 - W * s)])
        )


@theorem
def binding_scale_uses_eta_and_d():
    """I = Iinf + p^2 t, Iinf = 1 + p^2 iota with |iota| <= eta', 0 <= t <= 6d, d <= d0.
    Then |I - 1| / p^2 <= eta' + 6 d0. So b/p^2 <= C(eta' + 6 d0): it need not be <= C d (note 184 s1)."""
    iota, t, eta, d, d0 = (unknown(n) for n in ("iota", "t", "eta", "d", "d0"))
    with given(eta >= 0, d >= 0, d0 >= d, t >= 0, t <= 6 * d, iota <= eta, iota >= -eta):
        return show(iota + t <= eta + 6 * d0) and show(iota + t >= -eta)


@theorem
def hypotheses_are_monotone_so_thresholds_may_be_shrunk():
    """If the claim holds for (eta1, d1, p1) and eta2 <= eta1, d2 <= d1, p2 <= p1, every hypothesis
    eta' <= eta2, d' <= d2, p' < p2 implies the hypothesis for (eta1, d1, p1)."""
    e, e1, e2, d, d1, d2, p, p1, p2 = (unknown(n) for n in ("e", "e1", "e2", "d", "d1", "d2", "p", "p1", "p2"))
    with given(e <= e2, e2 <= e1, d <= d2, d2 <= d1, p < p2, p2 <= p1):
        return show(e <= e1) and show(d <= d1) and show(p < p1)


@theorem
def inputs_from_outside_this_leaf():
    """Named, not shown here."""
    sorry("LOC-orbit: alignment, c = O(p), v -> 0 hold on the central portion with explicit O() constants (notes 100, 183, 184, 185 sec 5)")
    sorry("EXCL: orbit in the delta0 tube around z_*(t) with graph constants uniform for exp(-a/p^3) <= d <= d0 cannot cross j = 7/2 (leaves h5-*, r2-g2-*)")
    sorry("exp(y) >= y^4/24 for y >= 0 (textbook series)")
    return True
