import numpy as np
import matplotlib.pyplot as plt

# Reference file: `parabola.md`

def y(x, p):
    return x**2 + p*x - 3

C = np.array([-1.0, -1.0])
P0 = np.array([0.0, y(0, 0)])
r = np.linalg.norm(P0 - C)

# Find all the intersection points
dx = np.sqrt(r**2 - 1)
x1, x2 = -1 - dx, -1 + dx

A = np.array([x1, 0.0])
B = np.array([x2, 0.0])
C_tri = P0

# Just to draw the parabola correctly
p = (3 - A[0]**2) / A[0]

area = 0.5 * abs(np.cross(B - A, C_tri - A))

# Plotting
x = np.linspace(-4, 2, 400)
t = np.linspace(0, 2*np.pi, 400)

plt.figure(figsize=(6, 6))
plt.plot(x, y(x, p), label="Parabola")
plt.plot(C[0] + r*np.cos(t), C[1] + r*np.sin(t), label="Circle")
plt.scatter(*np.vstack([A, B, C_tri]).T, color="red", zorder=3)

plt.axis("equal")
plt.grid(True)
plt.legend()
plt.title(f"Triangle area = {area:.2f}")
plt.show()
