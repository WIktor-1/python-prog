#import full sympy module and only x from sympy.abc to avoid issues with variable naming
from sympy import *
from sympy.abc import x

#Define functions g(x) and h(x) which will be used to find their solutions.
g = sin(x**2 + 3)
h = E**x - 5*x**3 + 6*x**2 - 4

#Subtract functions from eachother to create f(x) = 0 to find solutions newton raphson method
f = g - h
#Define the differentiated function of f(x), being f'(x)
f_diff = diff(f, x)

#Define number of steps with variable "steps" and keep count of steps taken using "n"
steps, n = 100, 0
#Recurive function "iterate" takes arguments f(x), f'(x) and x_n
def iterate(f, f_diff, x_n):
    #global n to keep count outside of recurssion
    global n
    #Reset count n if n reaches the desired number of steps if not, increment by 1
    if n == steps: n = 0
    n += 1
    #Compute f(x_n)/f'(x_n) using part of newton raphson function and current x_n value
    newton_raphson_function = f.subs(x, x_n) / f_diff.subs(x, x_n)
    #Compute the new x_n value, named x_n1
    x_n1 = x_n - newton_raphson_function.evalf()
    #If number of steps is too low, call the function again but with new argument for x_n if not, print solution found
    if n < steps: iterate(f, f_diff, x_n1)
    else: pprint(f"The approximated solution after {steps} steps is\n\t: {x_n1}")

#Find all 3 solutions
iterate(f, f_diff, -1)
iterate(f, f_diff, 2)
iterate(f, f_diff, 1)
