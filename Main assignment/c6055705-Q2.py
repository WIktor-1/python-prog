from sympy import *
from sympy.abc import *
import math as x

g = sin(x**2 + 3)
h = E**x - 5*x**3 + 6*x**2 - 4

f = g - h
f_diff = diff(f, x)

steps, n = 100, 0
def iterate(f, f_diff, x_n):
    global n
    if n == steps: n = 0
    n += 1
    newton_raphson_function = f.subs(x, x_n) / f_diff.subs(x, x_n)
    x_n1 = x_n - newton_raphson_function.evalf()
    if n < steps: iterate(f, f_diff, x_n1)
    else: pprint(f"The approximated solution after {steps} steps is\n\t: {x_n1}")

iterate(f, f_diff, -1)
iterate(f, f_diff, 2)
iterate(f, f_diff, 1)
