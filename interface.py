import pygame
import math
from velocity_normal import reflect_velocity
from physics import *
import is_inside_R
from is_inside_C import is_inside_circle

def world_to_screen(x, y, PIXELS_PAR_METRE, HEIGHT):
    return x * PIXELS_PAR_METRE, HEIGHT - y * PIXELS_PAR_METRE


def draw_arrow(surface: pygame.Surface, x: float, y: float, angle: float) -> None:
    """
    Affiche une flèche triangulaire orientée selon l'angle donné.
    """
    L, W = 40, 20
    px = x + L * math.cos(angle); py = y + L * math.sin(angle)
    lx = x + W * math.cos(angle + 2.5); ly = y + W * math.sin(angle + 2.5)
    rx = x + W * math.cos(angle - 2.5); ry = y + W * math.sin(angle - 2.5)
    pygame.draw.polygon(surface, (255, 220, 0), [(px, py), (lx, ly), (rx, ry)])


def main():
    pygame.init()
    WIDTH, HEIGHT = 900, 600                             # Dimensions souhaitées de la fenêtre, en pixels
    screen = pygame.display.set_mode((WIDTH, HEIGHT))    # Initialisation de la fenêtre
    pygame.display.set_caption("Simulation inertielle")  # Titre de la page
    clock = pygame.time.Clock()   # Horloge du jeu : permet la mise à jour et l'utilisation de dt
    PIXELS_PAR_METRE = 100  # Échelle de conversion physique → pixels

    # --- ETAT INITIAL DE LA VOITURE
    x, y = WIDTH / 4, HEIGHT / 4   # Position initiale
    vx, vy = 150.0, 150.0    # Vitesse initiale
    vecteur = Speed_vector(x, y, vx, vy)
    angle_control = math.pi / 4    # Direction : à droite

    # Angles initiaux des deux rectangles tournants
    angle_1 = -10
    angle_cible_1 = -10
    touche_1 = False

    angle_2 = 10
    angle_cible_2 = 10
    touche_2 = False


    # Coordonnées, tailles, angles des rectangles
    xc_liste = [9, 0, 4, 4, 4.5]
    yc_liste = [3, 3, 0, 6, 3]
    w_liste = [0.5, 0.5, 14, 14, 4]
    h_liste = [7, 7, 0.5, 0.5, 2]
    theta_liste = [math.pi, math.pi, math.pi, math.pi, math.pi]

    # Coordonnées et rayons des cercles
    xf_liste = [2.5, 6.5]
    yf_liste = [3, 3]
    rayon_liste = [1, 1]

    # Met à jour la liste des angles pour la détection des collisions
    theta_liste_mod = theta_liste.copy()


    running = True               # Condition d'arrêt de la boucle événementielle
    while running:
        # delta‑temps réel entre deux frames (en secondes), basé sur un framerate max de 60 FPS
        dt_seconds = clock.tick(60) / 1000.0

        # --- RECUPERATION DES ÉVÉNEMENTS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # --- CONTRÔLE UTILISATEUR
        keys = pygame.key.get_pressed() # Récupération des touches utilisées
        if keys[pygame.K_LEFT]:         # L'utilisateur appuie sur <- : rotation à gauche
            angle_control -= TURN_SPEED * dt_seconds
        if keys[pygame.K_RIGHT]:        # L'utilisateur appuie sur -> : rotation à droite
            angle_control += TURN_SPEED * dt_seconds


        go_up = keys[pygame.K_UP]

        dt = dt_seconds

        # --- MODÈLE PHYSIQUE :
        x, y, vx, vy, angle_velocity = vecteur.update_physics(angle_control, go_up, dt)
                            
        x = vecteur.x
        y = vecteur.y
        vx = vecteur.vx
        vy = vecteur.vy

        

        # --- VUE : ANGLE AFFICHÉ
        angle_displayed = lerp_angle(angle_control,angle_velocity,ANGLE_BLEND)

        # --- RENDU
        screen.fill((30, 30, 30))                  # Affichage de la couleur de fond
        draw_arrow(screen, x, y, angle_displayed)  # Appel d'une fonction dédiée créée

        # Dessin des rectangles
        for i, (xc, yc, w, h, theta) in enumerate(zip(xc_liste, yc_liste, w_liste, h_liste, theta_liste_mod)):

            # COLLISION EN MONDE (IMPORTANT)
            if is_inside_R.is_inside_rotated_rectangle(
                x, y,
                xc, yc,
                w, h,
                -theta
            ):
                vx, vy = reflect_velocity(
                    x, y, vx, vy,
                    xc, yc,
                    w, h,
                    -theta,
                    forme="rectangle"
                )

            # DRAW (pixels uniquement ici)
            xc_px, yc_px = world_to_screen(xc, yc, PIXELS_PAR_METRE, HEIGHT)

            points = is_inside_R.get_rotated_rectangle_points(
                xc_px,
                yc_px,
                w * PIXELS_PAR_METRE,
                h * PIXELS_PAR_METRE,
                -theta
            )

            pygame.draw.polygon(screen, (255, 0, 255), points)



        # Dessin des cercles
        for xf, yf, r in zip(xf_liste, yf_liste, rayon_liste):
            x_cercle = int(xf * PIXELS_PAR_METRE)
            y_cercle = HEIGHT - int(yf * PIXELS_PAR_METRE)
            r_cercle = int(r * PIXELS_PAR_METRE)

            xf_px, yf_px = world_to_screen(xf, yf, PIXELS_PAR_METRE, HEIGHT)
            r_px = r * PIXELS_PAR_METRE

            if is_inside_circle(x, y, xf_px, yf_px, r_px):
                vx, vy = reflect_velocity(x, y, vx, vy, xf_px, yf_px, rayon = r_px, forme = "cercle")


            pygame.draw.circle(screen, (0, 0, 255), (x_cercle, y_cercle), r_cercle, 3)

        pygame.display.flip()                      # Mise à jour de l'affichage

    pygame.quit()


if __name__ == "__main__":
    main()