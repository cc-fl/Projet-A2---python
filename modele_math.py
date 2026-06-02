import math
from math import atan2

from numpy.ma.core import angle


class Speed_vector:

    def __init__(self, vx, vy):
        self.vx = vx
        self.vy = vy

    def set_vx (self, vx):
        self.vx = vx
    def set_vy (self, vy):
        self.vy =  vy

    def norme (self):
        return math.sqrt(self.vx**2 + self.vy**2)

    def limit_speed(self, max_speed):
        if self.norme() > max_speed :
            self.set_vx(self.vx*(max_speed/self.norme()))
            self.set_vy(self.vy*(max_speed/self.norme()))

    def angle_from_velocity(self):
        return atan2(self.vx, self.vy)

    def __str__(self):
        return f'({self.vx}, {self.vy})'

    def lerp_angle(self, v2: float, t: float) -> float:
        a = self.angle_from_velocity()
        b = v2.angle_from_velocity()
        deltab = b - a
        delta = ((deltab + math.pi) %2*math.pi) - math.pi
        return a + t * delta
