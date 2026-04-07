import numpy as np
import matplotlib.pyplot as plt
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
def typeCheck(n):
    try:
        n = int(n)
        if n > 0:
            return True
    except ValueError:
        return False
    else:
        return False
n_gon = input("Enter an integer: ")
if typeCheck(n_gon):
    n_gon = int(n_gon)
else:
    check = False
    while not check:
        n_gon = input("Enter an integer: ")
        check = typeCheck(n_gon)
    n_gon = int(n_gon)

vertices_x = []
vertices_y = []

for i in range(0, n_gon + 1):
    vertices_x.append(np.cos(2 * np.pi * i / n_gon))
for i in range(0, n_gon + 1):
    vertices_y.append(np.sin(2 * np.pi * i / n_gon))

ax.scatter(vertices_y, vertices_x, c='red',label=f'# Vertices = {n_gon + 2}')
ax.plot(vertices_y, vertices_x,label=f'# Facets = {n_gon*2}')
z1 = np.linspace(0, 0, n_gon)

ax.plot_trisurf(vertices_y,vertices_x, z1, color='pink',alpha=0.5)
for i in range(0, n_gon):
    y1 = np.linspace(vertices_x[i], vertices_x[i + 1], 100)
    x1 = np.linspace(vertices_y[i], vertices_y[i + 1], 100)
    z1 = 0
    ax.fill_between(x1, y1, z1, 0, 0, 1, color='lightblue', alpha=0.5, edgecolor='k',)
for i in range(0, n_gon):
    y1 = np.linspace(vertices_x[i], vertices_x[i + 1], 100)
    x1 = np.linspace(vertices_y[i], vertices_y[i + 1], 100)
    z1 = 0
    ax.fill_between(x1, y1, z1, 0, 0, -1, color='purple', alpha=0.5, edgecolor='k',)

ax.scatter(0,0,1,c='red')
ax.scatter(0,0,-1,c='red')

ax.legend()
plt.title(f'{n_gon}-gon')
plt.show()

