import numpy as np
from sympy import *
from sympy.abc import x

try: Matrix_input = np.genfromtxt("input.csv", delimiter=",", dtype=int)
except FileNotFoundError: print(f"Could not find file")

a = Matrix_input[:,0]
f = a[0]*cos(a[1]*x + a[2]) + a[3]*E**(-a[4]*x)

pprint(f"f(7) = {f.subs(x, 7)}")
pprint(f"second derivative of f(x) = {diff(f, x, 2)}")
pprint(f"Integral of f(x) from (π, 2sqrt(10)) = {integrate(f, (x, pi, 2 * sqrt(10))).evalf()}")

Matrix_A = np.array([Matrix_input[:,i] for i in range(1, 6)]).T
pprint(f"A**4:\n{Matrix_A**4}\n\n")
pprint(f"det(A):\n{np.linalg.det(Matrix_A)}\n\n")
pprint(f"Inverse of A:\n{np.linalg.inv(Matrix_A)}\n\n")
eigenvalues, eigenvectors = np.linalg.eig(Matrix_A)
pprint(f"Eigenvalues of A:\n{eigenvalues}\n\n")
pprint(f"Eigenvectors of A:\n{eigenvectors}")
