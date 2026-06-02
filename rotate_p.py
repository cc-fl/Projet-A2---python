import math

def rotate_point(x, y, xc, yc, theta):
    dx = x - xc
    dy = y - yc
    x_rot = dx * math.cos(theta) - dy * math.sin(theta)
    y_rot = dx * math.sin(theta) + dy * math.cos(theta)

    return x_rot + xc, y_rot + yc



def rotate_point2(px, py, theta):
    x_new = px * math.cos(theta) - py * math.sin(theta)
    y_new = px * math.sin(theta) + py * math.cos(theta)
    return x_new, y_new
