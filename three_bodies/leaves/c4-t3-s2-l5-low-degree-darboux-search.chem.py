"""Lemma c4-t3-s2-l5-low-degree-darboux-search: Darboux polynomials of degree <= 3, collinear lifted field.

Joined by reading (no program checks these; see the .md file, section 0):
- J-FORM: the setting. The collinear three-body flow in the gap variables (a, b) with conjugate
  momenta (pa, pb) and the lifted inverse distances ua = 1/a, ub = 1/b, uc = 1/(a+b). The program
  below codes this field (the gap Hamiltonian is derived in the .md, section 1) and checks that
  the energy H is conserved by the coded field exactly. Whether the code is the right field is
  read, not checked, beyond that.
- J-WEIGHT: the weight lemma. The field has weights (a, b; pa, pb; u) = (2, 2; -1, -1; -2) and L
  lowers weight by 3. Hence a cofactor k != 0 has weight -3 and g may be taken weighted-homogeneous.
- J-COFACTOR: the cofactor lemma. A Darboux g of A (with k != 0) has k = n1 va/a + n2 vb/b + n3 vc/c
  for integers n (the p-top component is x^n h with h a first integral of free flight).
- J-WINDOW: -D <= n_i <= 3 D for g of ambient degree <= D.
- J-A: "Darboux" is meant in the ring A = Q[a, b, pa, pb][1/a, 1/b, 1/(a+b)] (g divides L g in A).
  This is the lifted variety with the relations a ua = 1, b ub = 1, c uc = 1 divided out.

What is shown by program, in exact arithmetic: for D = 3 and four rational mass triples, for every
weight and every integer vector n in the window, the space of g (ambient degree <= D, in A) with
L g = k_n g is found. Every solution is checked exactly (as a polynomial identity) and is x^n H^j
with j in {0, 1}. No other Darboux polynomial of degree <= 3 exists for these masses.
Rigour of the search: a sample of exact rational points gives a necessary condition (a true solution
passes it), and every survivor is re-checked as an exact polynomial identity. A prime-field screen
is used first; it only skips n for which the exact condition would fail (the prime does not divide
any entry's denominator, which is asserted).
Steps not shown are named sorries at the end.
"""

import itertools
import random
import time
from fractions import Fraction as Q

from chemlean import *


class Poly:
    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}
    @staticmethod
    def const(c): return Poly({(0,0,0,0): Q(c)})
    @staticmethod
    def var(i):
        k=[0]*4; k[i]=1; return Poly({tuple(k): Q(1)})
    def __add__(s,o):
        o = o if isinstance(o,Poly) else Poly.const(o)
        r=dict(s.d)
        for k,v in o.d.items(): r[k]=r.get(k,0)+v
        return Poly(r)
    __radd__=__add__
    def __neg__(s): return Poly({k:-v for k,v in s.d.items()})
    def __sub__(s,o): return s+(-(o if isinstance(o,Poly) else Poly.const(o)))
    def __mul__(s,o):
        o = o if isinstance(o,Poly) else Poly.const(o)
        r={}
        for k1,v1 in s.d.items():
            for k2,v2 in o.d.items():
                k=tuple(x+y for x,y in zip(k1,k2)); r[k]=r.get(k,0)+v1*v2
        return Poly(r)
    __rmul__=__mul__
    def __pow__(s,n):
        r=Poly.const(1)
        for _ in range(n): r=r*s
        return r
    def diff(s,i):
        r={}
        for k,v in s.d.items():
            if k[i]:
                kk=list(k); kk[i]-=1; r[tuple(kk)]=v*k[i]
        return Poly(r)
    def is_zero(s): return not s.d


A_,B_,PA,PB = (Poly.var(i) for i in range(4))
C_ = A_+B_
DN = A_*B_*C_


class System:
    def __init__(self, m1,m2,m3):
        m1,m2,m3=Q(m1),Q(m2),Q(m3); self.m=(m1,m2,m3); M=m1+m2+m3
        # x1 = X - ((m2+m3)a + m3 b)/M, x2 = X + (m1 a - m3 b)/M, x3 = X + (m1 a + (m1+m2) b)/M
        c1=(-(m2+m3)/M, -m3/M); c2=(m1/M, -m3/M); c3=(m1/M,(m1+m2)/M)
        G=[[sum(mi*ci[r]*ci[s] for mi,ci in zip((m1,m2,m3),(c1,c2,c3))) for s in range(2)] for r in range(2)]
        det=G[0][0]*G[1][1]-G[0][1]**2
        self.Gi=[[G[1][1]/det,-G[0][1]/det],[-G[1][0]/det,G[0][0]/det]]
        self.va = self.Gi[0][0]*PA+self.Gi[0][1]*PB
        self.vb = self.Gi[1][0]*PA+self.Gi[1][1]*PB
        self.vc = self.va+self.vb
        # force numerators over DN^2:  Fa=-(m1m2/a^2+m1m3/c^2), Fb=-(m2m3/b^2+m1m3/c^2)
        self.FaN = -(m1*m2*(B_*C_)**2 + m1*m3*(A_*B_)**2)
        self.FbN = -(m2*m3*(A_*C_)**2 + m1*m3*(A_*B_)**2)
        self.H = (self.Gi[0][0]*PA*PA+2*self.Gi[0][1]*PA*PB+self.Gi[1][1]*PB*PB)*Q(1,2)
        self.Hn = self.H*DN - (m1*m2*B_*C_+m2*m3*A_*C_+m1*m3*A_*B_)  # H*DN
        self.LDN = self.va*B_*C_+A_*self.vb*C_+A_*B_*self.vc
    # element N/DN^E as (N,E)
    def Lel(self, el):
        N,E=el
        num = (DN*DN)*(N.diff(0)*self.va+N.diff(1)*self.vb) + N.diff(2)*self.FaN + N.diff(3)*self.FbN - E*N*self.LDN*DN
        return (num,E+2)
    def lift(self, el, E2):
        N,E=el; assert E2>=E
        return N*(DN**(E2-E)) , E2
    def sub(self, e1,e2):
        E=max(e1[1],e2[1]); a=self.lift(e1,E); b=self.lift(e2,E); return (a[0]-b[0],E)
    def kn(self, n):
        # cofactor n1 va/a + n2 vb/b + n3 vc/c = (n1 va bc + n2 vb ac + n3 vc ab)/DN
        return (n[0]*self.va*B_*C_ + n[1]*self.vb*A_*C_ + n[2]*self.vc*A_*B_, 1)
    def mulel(self,e1,e2): return (e1[0]*e2[0], e1[1]+e2[1])
    def mono(self, ex):
        # ambient monomial a^al b^be pa^ma pb^mb ua^ga ub^de uc^ep -> element
        al,be,ma,mb,ga,de,ep = ex
        D=max(ga,de,ep)
        # a^(al-ga) b^(be-de) c^(-ep) = a^(al-ga+D) b^(be-de+D) c^(D-ep) / DN^D
        N = (A_**(al-ga+D))*(B_**(be-de+D))*(C_**(D-ep))*(PA**ma)*(PB**mb)
        return (N,D)
    def logder_at(self, pt):
        a,b,pa,pb=pt; c=a+b
        va=self.Gi[0][0]*pa+self.Gi[0][1]*pb; vb=self.Gi[1][0]*pa+self.Gi[1][1]*pb
        m1,m2,m3=self.m
        Fa=-(m1*m2/a**2+m1*m3/c**2); Fb=-(m2*m3/b**2+m1*m3/c**2)
        # L f / f for a,b,pa,pb,ua,ub,uc
        return [va/a, vb/b, Fa/pa, Fb/pb, -va/a, -vb/b, -(va+vb)/c], (va/a, vb/b, (va+vb)/c)




def monos(D):
    out=[]
    for ex in itertools.product(range(D+1),repeat=7):
        if sum(ex)<=D: out.append(ex)
    return out
def weight(ex): al,be,ma,mb,ga,de,ep=ex; return 2*al+2*be-ma-mb-2*ga-2*de-2*ep
def evalmono(sy, ex, pt, ld):
    a,b,pa,pb=pt; c=a+b
    vals=[a,b,pa,pb,1/a,1/b,1/c]
    v=Q(1)
    for x,e in zip(vals,ex): v*=x**e
    s=sum(e*l for e,l in zip(ex,ld[0]))
    return v, v*s
def indep_basis(sy, exs, E):
    """exact: choose a maximal independent subset of the elements (as numerators at DN^E)."""
    rows=[]  # echelon: list of (pivotkey, dict)
    chosen=[]
    for ex in exs:
        N,_=sy.lift(sy.mono(ex),E); v=dict(N.d)
        for pk,r in rows:
            if pk in v:
                f=v[pk]/r[pk]
                for k,x in r.items():
                    v[k]=v.get(k,0)-f*x
                    if v[k]==0: del v[k]
        if v:
            pk=min(v); rows.append((pk,v)); chosen.append(ex)
    return chosen

def kernel(mat, ncols):
    """exact nullspace of rows x ncols matrix of Fractions; returns list of vectors."""
    m=[r[:] for r in mat]; piv=[]; r=0
    for c in range(ncols):
        p=None
        for i in range(r,len(m)):
            if m[i][c]!=0: p=i;break
        if p is None: continue
        m[r],m[p]=m[p],m[r]
        inv=1/m[r][c]; m[r]=[x*inv for x in m[r]]
        for i in range(len(m)):
            if i!=r and m[i][c]!=0:
                f=m[i][c]; m[i]=[x-f*y for x,y in zip(m[i],m[r])]
        piv.append(c); r+=1
    free=[c for c in range(ncols) if c not in piv]
    out=[]
    for f in free:
        v=[Q(0)]*ncols; v[f]=Q(1)
        for i,c in enumerate(piv): v[c]=-m[i][f]
        out.append(v)
    return out





P=(1<<61)-1
def modq(x):
    assert x.denominator%P!=0
    return x.numerator*pow(x.denominator,-1,P)%P
def rank_deficient(mat,ncols):
    m=[r[:] for r in mat]; r=0
    for c in range(ncols):
        p=None
        for i in range(r,len(m)):
            if m[i][c]: p=i;break
        if p is None: return True   # a free column: kernel
        m[r],m[p]=m[p],m[r]
        inv=pow(m[r][c],-1,P); m[r]=[x*inv%P for x in m[r]]
        for i in range(r+1,len(m)):
            if m[i][c]:
                f=m[i][c]; m[i]=[(x-f*y)%P for x,y in zip(m[i],m[r])]
        r+=1
    return False
def search_fast(sy,D,lo,hi,seed=1,verbose=False):
    rnd=random.Random(seed); res=[]; stats={}
    ms=monos(D); byw={}
    for ex in ms: byw.setdefault(weight(ex),[]).append(ex)
    for w,exs in sorted(byw.items()):
        B=indep_basis(sy,exs,D); r=len(B); stats[w]=r
        pts=[]
        while len(pts)<r+12:
            pt=tuple(Q(rnd.randint(1,40),rnd.randint(1,9))*rnd.choice([1,-1]) for _ in range(4))
            if pt[0]+pt[1]==0: continue
            pts.append(pt)
        data=[]; dataQ=[]
        for pt in pts:
            ld=sy.logder_at(pt)
            vs=[evalmono(sy,ex,pt,ld) for ex in B]
            data.append(([ (modq(v),modq(L)) for v,L in vs],[modq(x) for x in ld[1]]))
            dataQ.append((vs,ld[1]))
        for n in itertools.product(range(lo,hi+1),repeat=3):
            mat=[]
            for vs,q in data:
                k=(n[0]*q[0]+n[1]*q[1]+n[2]*q[2])%P
                mat.append([(L-k*v)%P for v,L in vs])
            if not rank_deficient(mat,r): continue
            mat=[]
            for vs,q in dataQ:
                k=n[0]*q[0]+n[1]*q[1]+n[2]*q[2]
                mat.append([L-k*v for v,L in vs])
            ker=kernel(mat,r)
            if not ker: res.append((w,n,r,0,[],[])); continue   # false positive mod P (should not happen)
            good=[];kers=[]
            for kv in ker:
                N=Poly()
                for cf,ex in zip(kv,B):
                    l=sy.lift(sy.mono(ex),D); N=N+l[0]*cf
                g=(N,D); res_=sy.sub(sy.Lel(g), sy.mulel(sy.kn(n),g))
                good.append(res_[0].is_zero()); kers.append(g)
            res.append((w,n,r,len(ker),good,kers))
    return res,stats




def proportional(sy,g1,g2):
    E=max(g1[1],g2[1]); a=sy.lift(g1,E)[0]; b=sy.lift(g2,E)[0]
    if a.is_zero() or b.is_zero(): return a.is_zero() and b.is_zero()
    k=next(iter(a.d)); 
    if k not in b.d: return False
    f=a.d[k]/b.d[k]
    return (a-b*f).is_zero()
def run(masses,D,lo=None,hi=None):
    sy=System(*masses); lo=-D if lo is None else lo; hi=3*D if hi is None else hi
    t=time.time(); res,stats=search_fast(sy,D,lo,hi)
    summary={"units":0,"unit_dim":0,"H":[], "other":[]}
    for w,n,r,dim,good,kers in res:
        assert dim>0 and all(good),(w,n)
        j2=2*sum(n)-w
        ok=False
        if dim==1 and j2>=0 and j2%2==0:
            j=j2//2
            ref=sy.mulel(xn_el(sy,n),Hpow(sy,j))
            ok=proportional(sy,kers[0],ref)
        if ok:
            if j==0: summary["units"]+=1
            else: summary["H"].append((w,n,j))
        else: summary["other"].append((w,n,dim))
    return summary,time.time()-t,stats
def xn_el(sy,n):
    M=max(0,-min(n)); return ((A_**(n[0]+M))*(B_**(n[1]+M))*(C_**(n[2]+M)), M)
def Hpow(sy,j):
    e=(Poly.const(1),0)
    for _ in range(j): e=sy.mulel(e,(sy.Hn,1))
    return e


# --- the checks ---------------------------------------------------------------------------------
D_MAX = 3
MASS_TRIPLES = [(1, 1, 1), (1, 2, 3), (2, 3, 5), (1, 1, 2)]
# Every kernel element found is x^n H^j with j in {0, 1} (j = 1 only when it fits in degree 3).
EXPECTED_H_TERMS = [
    (-4, (-1, -1, 1), 1),
    (-4, (-1, 0, 0), 1),
    (-4, (-1, 1, -1), 1),
    (-4, (0, -1, 0), 1),
    (-4, (0, 0, -1), 1),
    (-4, (1, -1, -1), 1),
    (-2, (0, 0, 0), 1),
    (0, (0, 0, 1), 1),
    (0, (0, 1, 0), 1),
    (0, (1, 0, 0), 1),
]
EXPECTED_UNITS = 105


@theorem
def the_coded_field_conserves_the_energy_exactly_and_a_wrong_force_does_not():
    """L H = 0 as an exact identity in A, for several masses; flipping one force sign breaks it."""
    ok = all(System(*m).Lel((System(*m).Hn, 1))[0].is_zero() for m in MASS_TRIPLES)
    bad = System(1, 2, 3)
    bad.FaN = -bad.FaN
    return ok and not bad.Lel((bad.Hn, 1))[0].is_zero()


@theorem
def the_degree_3_space_has_120_monomials_and_the_weight_slices_have_these_ranks():
    """Ambient monomials of degree <= 3 in 7 variables: 120. Their images in A span 90 dimensions, split over 12 weight slices."""
    ms = monos(3)
    byw = {}
    for ex in ms:
        byw.setdefault(weight(ex), []).append(ex)
    sy = System(1, 2, 3)
    ranks = {w: len(indep_basis(sy, exs, 3)) for w, exs in sorted(byw.items())}
    expect = {-6: 7, -5: 10, -4: 14, -3: 10, -2: 9, -1: 8, 0: 10, 1: 4, 2: 5, 3: 6, 4: 3, 6: 4}
    return len(ms) == 120 and ranks == expect


def _low_degree_result(masses):
    summary, _secs, _stats = run(masses, D_MAX)
    return (
        summary["other"] == []
        and summary["units"] == EXPECTED_UNITS
        and sorted(summary["H"]) == sorted(EXPECTED_H_TERMS)
    )


@theorem
def degree_3_darboux_polynomials_are_units_times_H_or_H_minus_e_for_masses_1_1_1():
    """Every g of degree <= 3 with g | L g in A is x^n (c0 + c1 H). Masses (1, 1, 1)."""
    return _low_degree_result((1, 1, 1))


@theorem
def degree_3_darboux_polynomials_are_units_times_H_or_H_minus_e_for_masses_1_2_3():
    """Same, masses (1, 2, 3): all three masses different."""
    return _low_degree_result((1, 2, 3))


@theorem
def degree_3_darboux_polynomials_are_units_times_H_or_H_minus_e_for_masses_2_3_5():
    """Same, masses (2, 3, 5)."""
    return _low_degree_result((2, 3, 5))


@theorem
def degree_3_darboux_polynomials_are_units_times_H_or_H_minus_e_for_masses_1_1_2():
    """Same, masses (1, 1, 2): two equal masses, the symmetric case."""
    return _low_degree_result((1, 1, 2))


# --- the steps that are not shown ---------------------------------------------------------------
@theorem
def the_weight_cofactor_and_window_lemmas_hold():
    """J-WEIGHT, J-COFACTOR, J-WINDOW: proved by hand in the .md (sections 3 to 5), not by this program."""
    return sorry("hand proofs of the weight lemma, the cofactor lemma k = sum n_i v_i / x_i, and the window -D <= n_i <= 3D")


@theorem
def the_statement_holds_for_every_rational_mass_triple():
    """Four triples are checked. The set of masses where an extra Darboux polynomial could appear is a
    proper algebraic subset of the mass space (a determinant in the masses); not computed here."""
    return sorry("symbolic masses: the kernel dimension as a function of (m1, m2, m3), by fraction-free elimination")


@theorem
def the_statement_holds_in_the_planar_and_spatial_level_not_only_the_collinear_one():
    """Not computed. The planar field has force terms u^3 q (degree 4) and 11 lifted variables."""
    return sorry("planar and spatial lifted field: the same search with the cofactor lemma redone (two momenta per body)")


@theorem
def darboux_polynomials_of_the_restriction_to_a_level_come_from_the_lifted_field():
    """A g with L g - k g in the ideal (H - c) need not lift to a Darboux polynomial of A. Not searched."""
    return sorry("level-wise Darboux polynomials modulo H - c; for c != 0 the weight grading is broken")


@theorem
def the_statement_holds_for_degree_4_and_higher():
    """Degree 4 was run once outside this file for one mass triple; not part of the checked claims."""
    return sorry("degree >= 4: a bigger finite computation, and no bound on the degree of a Darboux polynomial is known here")
