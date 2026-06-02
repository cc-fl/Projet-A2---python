import velocity_normal
import is_inside_R
import is_inside_C


def step_euler_rebond(state, dt, g,
                      xc_liste = None, yc_liste = None , w_liste = None, h_liste = None, theta_liste = None,
                      xf_liste = None , yf_liste = None, rayon_liste = None, e=1.0):


    x, y = state['x'], state['y']
    vx, vy = state['vx'], state['vy']
    t = state['t']

    # Mise à jour vitesse (gravité)
    vy -= g * dt

    # Mise à jour position
    x += vx * dt
    y += vy * dt
    t += dt

    rebond = False  # On démarre sans rebond

    # Collision rectangles
    for xc, yc, w, h, theta in zip(xc_liste, yc_liste, w_liste, h_liste, theta_liste):
        if is_inside_R.is_inside_rotated_rectangle(x, y, xc, yc, w, h, theta):
            vx, vy = velocity_normal.reflect_velocity(x, y, vx, vy,
                                                      xc, yc, w, h, theta,
                                                      rayon = None, e=e, forme="rectangle")
            rebond = True

    # Collision cercles
    for xf, yf, rayon in zip(xf_liste, yf_liste, rayon_liste):
        if is_inside_C.is_inside_circle(x, y, xf, yf, rayon):
            vx, vy = velocity_normal.reflect_velocity(x, y, vx, vy,
                                                      xf, yf, None, None, rayon,
                                                      e=e, forme="cercle")
            rebond = True

    # Mise à jour de l'état
    state.update({
        'x': x,
        'y': y,
        'vx': vx,
        'vy': vy,
        't': t
    })
    state['T'].append(t)
    state['X'].append(x)
    state['Y'].append(y)

    return rebond  # ← True s’il y a eu un rebond
