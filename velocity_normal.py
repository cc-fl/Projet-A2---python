import rotate_p
import math

def normal_cercle(x, y, xf, yf, rayon):
    vx = x - xf
    vy = y - yf
    return vx, vy

def normal_rectangle(x, y, x_c, y_c, w, h, theta):
    import rotate_p

    x_local, y_local = rotate_p.rotate_point(x, y, x_c, y_c, -theta)

    hw = w / 2
    hh = h / 2

    d_left = abs(x_local + hw)
    d_right = abs(x_local - hw)
    d_top = abs(y_local - hh)
    d_bottom = abs(y_local + hh)

    m = min(d_left, d_right, d_top, d_bottom)

    if m == d_left:
        nx, ny = -1, 0
    elif m == d_right:
        nx, ny = 1, 0
    elif m == d_top:
        nx, ny = 0, 1
    else:
        nx, ny = 0, -1

    # rotation retour monde (SAFE)
    c = math.cos(theta)
    s = math.sin(theta)

    nx_world = nx * c - ny * s
    ny_world = nx * s + ny * c

    return nx_world, ny_world


def reflect_velocity(x, y, vx, vy,
                     x_c, y_c,
                     w=None, h=None, theta=None,
                     rayon=None,
                     e=1.0,
                     forme=None):

    if forme == "rectangle":
        nx, ny = normal_rectangle(x, y, x_c, y_c, w, h, theta)
    elif forme == "cercle":
        nx, ny = normal_cercle(x, y, x_c, y_c, rayon)
    else:
        return vx, vy

    norm = math.hypot(nx, ny)
    if norm == 0:
        return -vx, -vy

    nx /= norm
    ny /= norm

    # produit scalaire
    s = vx * nx + vy * ny

    # IMPORTANT: sauvegarde avant modif
    vx_new = vx - 2 * s * nx
    vy_new = vy - 2 * s * ny

    return vx_new * e, vy_new * e

