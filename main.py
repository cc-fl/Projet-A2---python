import matplotlib.pyplot as plt
import math
import pygame
from physics import Speed_vector


x, y = 0.0, 0.0
vx, vy = 50.0, 0.0     # vitesse initiale
vecteur = Speed_vector(x,y,vx,vy)
angle_control = -3 * math.pi / 4  # déplacement dans cette direction

positions_x = []
positions_y = []
for _ in range(50): # calcul de 50 points
    x, y, vx, vy , ang_v = vecteur.update_physics(angle_control, go_up = True, dt = 0.02)

    positions_x.append(x)
    positions_y.append(y)

# ----------------------------
# VISUALISATION
# ----------------------------
plt.figure(figsize=(7, 5))
plt.plot(positions_x, positions_y, '-o', markersize=2)
plt.title("Simulation d'une trajectoire inertielle (sans pygame)")
plt.xlabel("x (pixels)")
plt.ylabel("y (pixels)")
plt.grid(True)
plt.axis("equal")
plt.show()
