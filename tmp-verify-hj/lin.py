import sympy as sp

a = sp.Rational(1)
m = [sp.Integer(1), sp.Integer(1), sp.Integer(1)]
x = [sp.Integer(-1), sp.Integer(0), sp.Integer(1)]
omega = sp.sqrt(sp.Rational(5,4))
# positions along x. distances |x_j-x_i|
def dist3(i,j):
    return abs(x[j]-x[i])**3

# Build 12x12 linearization: state (x1,y1,x2,y2,x3,y3, vx1,vy1,...)
# d(x_i)/dt = vx_i ; d(y_i)/dt = vy_i
# d(vx_i)/dt = 2 om vy_i + om^2 x_i + sum_j dF^x_i/dx_k * dx_k
# d(vy_i)/dt = -2 om vx_i + om^2 y_i + sum_j dF^y_i/dy_k * dy_k
# z decoupled: d(vz_i)/dt = sum_j dF^z_i/dz_k dz_k
# We'll build the full 18-dim? No: use 3 bodies*3 coords = 9 positions, 9 velocities = 18.
# Actually the claim is degree 12 => 6 positions + 6 velocities (planar). Let's do planar (x,y) 12-dim.
n=3
dim=2*n*2  # x,y and vx,vy per body
A=sp.zeros(12,12)
# ordering: [dx1,dy1,dx2,dy2,dx3,dy3, vx1,vy1,vx2,vy2,vx3,vy3]
def ip(i,comp):  # position index
    return 2*i+comp
def iv(i,comp):
    return 2*n+2*i+comp
for i in range(n):
    A[ip(i,0), iv(i,0)] = 1
    A[ip(i,1), iv(i,1)] = 1
# velocity eqs
for i in range(n):
    # x
    A[iv(i,0), iv(i,1)] += 2*omega
    A[iv(i,0), ip(i,0)] += omega**2
    # y
    A[iv(i,1), iv(i,0)] += -2*omega
    A[iv(i,1), ip(i,1)] += omega**2
    for k in range(n):
        if k==i:
            # dF^x_i/dx_i = sum_{j!=i} 2 m_j/|x_j-x_i|^3
            val=sum(2*m[j]/dist3(i,j) for j in range(n) if j!=i)
            A[iv(i,0), ip(i,0)] += val
        else:
            A[iv(i,0), ip(k,0)] += -2*m[k]/dist3(i,k)
    for k in range(n):
        if k==i:
            val=sum(-m[j]/dist3(i,j) for j in range(n) if j!=i)
            A[iv(i,1), ip(i,1)] += val
        else:
            A[iv(i,1), ip(k,1)] += m[k]/dist3(i,k)

lam=sp.symbols('lam')
cp=sp.factor(A.charpoly(lam).as_expr())
print("charpoly:", sp.factor(cp))
print("nroots/expand:", sp.expand(cp))
# compare to claim
claim = lam**2*(4*lam**2+5)**3*(16*lam**4-8*lam**2-203)/1024
print("claim:", sp.expand(claim))
print("difference:", sp.simplify(sp.expand(cp)-sp.expand(claim)))
