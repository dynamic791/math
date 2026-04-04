import numpy as np
import matplotlib.pyplot as plt

n_gon = int(input("Enter an integer: "))

while n_gon <= 0:
    n_gon = int(input("Enter an integer: "))

vertices_x = []
vertices_y = []
for i in range(0, n_gon + 1):
    vertices_x.append(np.cos(2 * np.pi * i / n_gon))
for i in range(0, n_gon + 1):
    vertices_y.append(np.sin(2 * np.pi * i / n_gon))

plt.scatter(vertices_y, vertices_x, c='red',label=f'# Vertices = {n_gon}')
plt.plot(vertices_y, vertices_x,label=f'# Facets = {n_gon}')
plt.fill(vertices_y, vertices_x, color='lightblue', alpha=0.5)
plt.vlines(0, -1.5, 1.5, color='black')
plt.hlines(0, -1.5, 1.5, color='black')
plt.xlim(-1.5, 1.5)
plt.ylim(-1.5, 1.5)
plt.grid(True)
plt.legend(loc='upper right')
plt.title(f'{n_gon}-gon')
plt.show()

