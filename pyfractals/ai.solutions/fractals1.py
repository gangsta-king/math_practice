import numpy as np
import matplotlib.pyplot as plt

def mandelbrot(c, max_iter):
    z = 0
    for n in range(max_iter):
        if abs(z) > 2:
            return n  # Возвращаем номер итерации, на которой точка "улетела"
        z = z*z + c
    return max_iter  # Точка осталась стабильной

def draw_mandelbrot(xmin, xmax, ymin, ymax, width, height, max_iter):
    # Создаем сетку комплексных чисел c
    r1 = np.linspace(xmin, xmax, width)
    r2 = np.linspace(ymin, ymax, height)
    c_matrix = r1 + r2[:, None] * 1j
    
    # Векторизованная функция для ускорения расчетов
    mandelbrot_vec = np.frompyfunc(lambda c: mandelbrot(c, max_iter), 1, 1)
    
    # Вычисляем матрицу итераций
    img = mandelbrot_vec(c_matrix).astype(np.float64)
    return img

# Настройки области отрисовки и разрешения
# (Фрактал лучше всего виден в этих границах)
xmin, xmax, ymin, ymax = -2.0, 0.5, -1.25, 1.25
width, height = 1000, 1000
max_iter = 100  # Чем больше итераций, тем детальнее картинка, но дольше расчет

# Генерируем фрактал
mandelbrot_image = draw_mandelbrot(xmin, xmax, ymin, ymax, width, height, max_iter)

# Отображаем результат
plt.figure(figsize=(10, 10))
# Цветовая карта 'twilight_shifted' или 'magma' дают очень красивый эффект
plt.imshow(mandelbrot_image, extent=[xmin, xmax, ymin, ymax], cmap='twilight_shifted')
plt.colorbar(label='Количество итераций до выхода')
plt.title("Множество Мандельброта")
plt.xlabel("Реальная часть (Re)")
plt.ylabel("Мнимая часть (Im)")
plt.show()