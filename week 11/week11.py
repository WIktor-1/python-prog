from matplotlib import pyplot as plt
from math import e
def f(x, y): return 2*x**2*y
def y(x): return e ** (2/3 * (x**3))

n, xplot, yplot = 0, [], []
def euler(f, x, y, h):
    global n, xplot, yplot, steps
    y1, x1 = y + h * f(x, y), x+h
    n += 1
    xplot.append(x1)
    yplot.append(y1)
    if n < steps: euler(f, x1, y1, h)

steps = 20
euler(f, 0, 1, 1/steps)
exact_yplot = list(map(y, xplot))
plt.scatter(xplot, yplot)
plt.scatter(xplot, exact_yplot)
plt.xlabel('x + h')
plt.ylabel('euler y')
plt.title('euler approximation vs exact graph')

estimated_y, exact_y = yplot[-1], exact_yplot[-1]
print(f"percentage error is: {100 * (estimated_y - exact_y)/exact_y}")
plt.show()
