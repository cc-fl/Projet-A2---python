from math import *
from constantes import *

class Vector: #Création de la classe vecteur pour situer les vecteurs vitesse dans le plan
    def __init__(self, x=0.0, y=0.0):
        self.x = x
        self.y = y

    def set_x(self, x):
        self.x = x

    def set_y(self, y):
        self.y = y


class Speed_vector(Vector):

    def __init__(self,x, y, vx, vy): #On crée une classe pour les vecteurs avec leurs coordonnées
        Vector.__init__(self,x, y)
        self.vx = vx
        self.vy = vy

    def set_vx(self, vx): #ON met en place plusieurs setters
        self.vx = vx

    def set_vy(self, vy):
        self.vy = vy


    def norme(self): #On calcule la norme euclidienne
        return sqrt(self.vx**2 + self.vy**2)


    def limit_speed(self, max_speed):
        if self.norme() > max_speed:
            self.set_vx(self.vx * (max_speed / self.norme()))
            self.set_vy(self.vy * (max_speed / self.norme()))

    def angle_from_velocity(self): #Application de la formule pour calculer l'angle
        return atan2(self.vy, self.vx)

    def __str__(self):
        return f'({self.vx},{self.vy})'

    def update_physics(self, angle_control, go_up, dt, accel):
        if go_up == True:
            self.set_vx(self.vx + (accel*cos(angle_control) * dt))
            self.set_vy(self.vy + (accel*sin(angle_control) * dt))

        self.limit_speed(MAX_SPEED)

        self.set_x(self.x + self.vx * dt)
        self.set_y(self.y + self.vy * dt)

        self.set_vx(self.vx*FRICTION)
        self.set_vy(self.vy*FRICTION)

        angle_velocity  = self.angle_from_velocity()

        return self.x, self.y, self.vx, self.vy, angle_velocity


def lerp_angle(a, b, t : float): #Application de l'algorithme dans la classe
    delta_brut = b - a
    delta = ((delta_brut + pi) % (2*pi) )-pi
    return a + t * delta