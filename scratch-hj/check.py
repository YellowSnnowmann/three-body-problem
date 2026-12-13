import numpy as np
from scipy import integrate, special

# sanity check of the claim: s = fixed-limit E-integral is O(1) with O(1) e-derivative,
# even though the pointwise integrand derivative is O(1/d).

def R_m(e, m):
    # integral_0^{2pi} dE/(1-e cosE)^m = 2pi R_m(e)/(1-e^2)^{m-1/2}; R polynomial
    # compute R_m(e) = (1-e^2)^{m-1/2} * (1/2pi) * integral
    f = lambda E: 1.0/(1-e*np.cos(E))**m
    I = integrate.quad(f, 0, 2*np.pi)[0]
    return I*(1-e**2)**(m-0.5)/(2*np.pi)

for m in [2,3,4,5]:
    for e in [0.5,0.9,0.99]:
        print("R_%d(%.2f)=%.6f"%(m,e,R_m(e,m)))
# R_m(1) growth
print("R_m(1) est (e=1-1e-6):")
for m in [2,3,4,5,6,8,10]:
    print(m, R_m(1-1e-6,m), " 2^m/sqrt(m)*sqrt(pi)=", 2**m/np.sqrt(m)*np.sqrt(np.pi))

# compare s via E-integral and via the series, and their e-derivatives
def s_E(e, q0, uk, K=1.0):
    # u(xi) = sum uk[k] xi^k ; xi = (1-e^2)/(q0 (1-e cosE))
    def g(E):
        cE=np.cos(E)
        xi=(1-e**2)/(q0*(1-e*cE))
        u=sum(uk[k]*xi**k for k in range(len(uk)))
        return (1-e**2)**1.5 * u /(np.sqrt(K)*q0**3*(1-e*cE)**2)
    return -integrate.quad(g,0,2*np.pi,limit=400)[0]

def s_series(e,q0,uk,K=1.0):
    tot=0.0
    for k in range(len(uk)):
        tot+=uk[k]*R_m(e,2+k)/q0**k
    return -(2*np.pi/(np.sqrt(K)*q0**3))*tot

uk=[1.0, 0.5, 0.25, 0.1, 0.05]
for d in [1e-1,1e-2,1e-3,1e-4]:
    e=1-d
    for q0 in [1.0]:
        a=s_E(e,q0,uk); b=s_series(e,q0,uk)
        # numerical e-derivative
        h=1e-4*d
        de=(s_E(e+h,q0,uk)-s_E(e-h,q0,uk))/(2*h)
        print("d=%.0e e=%.6f  s_E=%.6f s_ser=%.6f  ds_E/de=%.4f  ds/dt_scale(ds*?)"% (d,e,a,b,de))
