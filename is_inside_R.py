import math

def get_rotated_rectangle_points(xc, yc, w, h, theta):
    hw, hh = w / 2, h / 2
    corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
    points = []
    cos_t, sin_t = math.cos(theta), math.sin(theta)
    for x, y in corners:
        xr = xc + x * cos_t - y * sin_t
        yr = yc + x * sin_t + y * cos_t
        points.append((xr, yr))
    return points

def point_in_polygon(x, y, poly):
    n = len(poly)
    inside = False
    p1x, p1y = poly[0]
    for i in range(n + 1):
        p2x, p2y = poly[i % n]
        if y > min(p1y, p2y):
            if y <= max(p1y, p2y):
                if x <= max(p1x, p2x):
                    if p1y != p2y:
                        xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                    if p1x == p2x or x <= xinters:
                        inside = not inside
        p1x, p1y = p2x, p2y
    return inside


def is_inside_rotated_rectangle(x, y, xc, yc, w, h, theta):
    points = get_rotated_rectangle_points(xc, yc, w, h, theta)
    return point_in_polygon(x, y, points)




