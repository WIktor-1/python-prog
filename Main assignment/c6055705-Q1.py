#import modules numpy as np and everything from sympy but only x from sympy.abc
import numpy as np
from sympy import *
from sympy.abc import x

#Attempt to read input.csv file and form a matrix from its numbers, if failed to find file, report back to user.
try: Matrix_input = np.genfromtxt("input.csv", delimiter=",", dtype=int)
except FileNotFoundError: print(f"Could not find file")

#Generate list of a1, a2 ... a5 values.
a = Matrix_input[:,0]
#Define function using said a1, a2 ... a5 values.
f = a[0]*cos(a[1]*x + a[2]) + a[3]*E**(-a[4]*x)

#print f(7) from function above
pprint(f"f(7) = {f.subs(x, 7)}")
#print the second order derivative of f(x)
pprint(f"second derivative of f(x) = {diff(f, x, 2)}")
#print value of the integral of f(x) from x = π to x = 2*sqrt(10)
pprint(f"Integral of f(x) from (π, 2sqrt(10)) = {integrate(f, (x, pi, 2 * sqrt(10))).evalf()}")

#Define a new matrix, Matrix A, which are specific columns from the original matrix above
Matrix_A = np.array([Matrix_input[:,i] for i in range(1, 6)]).T
#print value of Matrix A raised to the forth power
pprint(f"A**4:\n{Matrix_A**4}\n\n")
#print value of the determinant of matrix A
pprint(f"det(A):\n{np.linalg.det(Matrix_A)}\n\n")
#print the inverse matrix of Matrix A
pprint(f"Inverse of A:\n{np.linalg.inv(Matrix_A)}\n\n")
#Find eigenvalues and eigenvectors of Matrix A and print them
eigenvalues, eigenvectors = np.linalg.eig(Matrix_A)
pprint(f"Eigenvalues of A:\n{eigenvalues}\n\n")
pprint(f"Eigenvectors of A:\n{eigenvectors}")
