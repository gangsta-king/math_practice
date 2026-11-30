
import numpy as np
import matplotlib.pyplot as plt

# Область комплексной плоскости
width = 800
height = 800

x = np.linspace(-2.2, 1.0, width)
y = np.linspace(-1.6, 1.6, height)
X, Y = np.meshgrid(x, y)

# Каждая точка — комплексное число
C = X + 1j * Y
Z = np.zeros_like(C)

# Количество итераций для каждой точки
iterations = np.zeros(C.shape, dtype=int)
max_iter = 100

for i in range(max_iter):
    active = np.abs(Z) <= 2
    Z[active] = Z[active] ** 2 + C[active]
    iterations[active] = i + 1

# Рисуем фрактал
plt.figure(figsize=(9, 9))
plt.imshow(
    iterations,
    extent=[x.min(), x.max(), y.min(), y.max()],
    origin="lower",
    cmap="magma"
)

plt.title("Mandelbrot Fractal")
plt.xlabel("Real axis")
plt.ylabel("Imaginary axis")
plt.colorbar(label="Iterations")
plt.show()

