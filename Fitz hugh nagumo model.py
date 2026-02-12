import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
mu = 0.5
def fhn(t, z):
    v, w = z
    a = 0.7
    b = 0.8
    eps = 0.08
    I = 0.5
    
    dvdt = v - v**3/3 - w + I
    dwdt = eps*(v + a - b*w)
    
    return [dvdt, dwdt]
t_span = (0, 50)
t_eval = np.linspace(0, 50, 5000)
z0 = [2, 0]
sol = solve_ivp(fhn, t_span, z0, t_eval=t_eval)
plt.figure()
plt.plot(sol.t, sol.y[0])
plt.title("Time series")
plt.xlabel("t")
plt.ylabel("x(t)")
plt.show()

plt.figure()
plt.plot(sol.y[0], sol.y[1])
plt.title("Phase portrait")
plt.xlabel("x")
plt.ylabel("y")
plt.show()
