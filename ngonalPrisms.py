import numpy as np
import matplotlib.pyplot as plt
count = 0
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
n_gon = int(input("Enter an integer: "))

while n_gon <= 0:
    n_gon = int(input("Enter an integer: "))

vertices_x = []
vertices_y = []

for i in range(0, n_gon):
    vertices_x.append(np.cos(2 * np.pi * i / n_gon))
for i in range(0, n_gon):
    vertices_y.append(np.sin(2 * np.pi * i / n_gon))

vertices_x = np.array(vertices_x)
vertices_y = np.array(vertices_y)

z = np.linspace(0, 0,n_gon)
t = np.linspace(1, 1,n_gon)
s = np.linspace(0, 1,n_gon)

ax.scatter(vertices_x, vertices_y, z, color='red',label=f'{len(vertices_x)+len(vertices_y)} vertices') #2n vertices
ax.scatter(vertices_x, vertices_y, t, color='red')
for i in range(0, n_gon - 1):
    x1 = np.linspace(vertices_x[i], vertices_x[i + 1], 100)
    y1 = np.linspace(vertices_y[i], vertices_y[i + 1], 100)
    z1 = 0
    ax.fill_between(x1, y1, z1, x1, y1, 1, color='lightblue', alpha=0.5, edgecolor='k',)
    count += 1
count += 1

ax.plot_trisurf(vertices_x, vertices_y, z, color='lightblue',alpha=0.5)
count += 2 #n + 2 facets
ax.plot_trisurf(vertices_x, vertices_y, t, color='lightblue',alpha=0.5,label=f'{count} facets')

ax.set_title(f'{n_gon}-gonal prism')
ax.legend()
plt.show()