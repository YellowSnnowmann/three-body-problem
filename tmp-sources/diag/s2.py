from fractions import Fraction as F
# solve y(t)=y/(1-y t) periodic: y t = 0 -> y=0. tau = -1/y + g(z), L tau = 1 + i w z g'(z) =1 -> g'=0.
# so tau1=-1/y works globally. second solution tau2 = -1/y + (ln z)/(i w) not rational.
# so up to addition of a first integral h with Lh=0: h=f(y) constant on flow? L f(y)= y^2 f'(y)=0 -> f const.
# but h could depend on z: i w z h_z =0 -> h const. so h const. So tau=-1/y unique (up to const).
print("residual case example: tau = -1/y, pole y=0 = the periodic orbit gamma")
print("Ltau = y^2 d/dy(-1/y) = y^2*(1/y^2) = 1 exactly")
print("So a rational tau with Ltau=1 whose pole locus CONTAINS a periodic orbit EXISTS.")
