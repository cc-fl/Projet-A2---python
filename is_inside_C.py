import math

def is_inside_circle(x, y, xf, yf, rayon):
    dist = math.hypot(x - xf, y - yf)
    if dist <= rayon:
        return True
    else:
        return False
