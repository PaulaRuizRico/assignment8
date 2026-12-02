import numpy as np
import matplotlib.pyplot as pp

v0, m, P = 4.0, 70.0, 400.0
t0, tf, dt = 0.0, 200.0, 0.1

n = int(round((tf-t0)/dt))
t = np.linspace(t0, tf, n+1)
v = np.zeros(n+1)
v[0] = v0
cd = 0.9
rho = 1.2
A = 0.33 
g = 9.81
h = 2.0
eta =2e-5

grade = 0.0
theta = np.arctan(grade)

for i in range(n):
    v[i+1] = v[i] + dt * (P / (m * v[i]) - 0.5 * cd * rho * A * v[i]**2 / m) - eta * A*v[i] / (h * m) - g * np.sin(theta)


pp.figure(figsize=(7, 4.5))
pp.plot(t, v)
pp.xlabel('t (s)')
pp.ylabel('v (m/s)')
pp.title('Cyclist motion with drag + Stockes')
#pp.legend()
pp.grid()
pp.savefig('bicycle_stokes.png', dpi=200)
