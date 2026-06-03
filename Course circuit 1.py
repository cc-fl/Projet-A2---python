import pygame
import math
from physics import *
from Lien_telephone import *
import Recup_tableau_micro
from Gestion_checkpoints import *
from dessin_rectangle import dessiner_rectangle, is_inside_rotated_rectangle

checkpoint = Checkpoints(400, 700, 80,0)
rectangle_checkpoint = [[checkpoint.x,checkpoint.y,5,checkpoint.length,checkpoint.teta]]
def draw_arrow(surface: pygame.Surface, x: float, y: float, angle: float) -> None:

    #Affiche une flèche triangulaire orientée selon l'angle donné.
    L, W = 40, 20
    px = x + L * math.cos(angle); py = y + L * math.sin(angle)
    lx = x + W * math.cos(angle + 2.5); ly = y + W * math.sin(angle + 2.5)
    rx = x + W * math.cos(angle - 2.5); ry = y + W * math.sin(angle - 2.5)
    pygame.draw.polygon(surface, (255, 220, 0), [(px, py), (lx, ly), (rx, ry)])


def main():
    pygame.init()

    WIDTH, HEIGHT = 1400, 800                             # Dimensions souhaitées de la fenêtre, en pixels
    screen = pygame.display.set_mode((WIDTH, HEIGHT))    # Initialisation de la fenêtre
    pygame.display.set_caption("Simulation inertielle")  # Titre de la page
    clock = pygame.time.Clock()                          # Horloge du jeu : permet la mise à jour et l'utilisation de dt

    flux = Recup_tableau_micro.start_audio()

    background_image = pygame.image.load("circuit.png").convert()
    background_image = pygame.transform.scale(background_image, (WIDTH, HEIGHT))


    # --- ETAT INITIAL
    x, y = WIDTH / 4, HEIGHT / 4   # Position initiale
    vx, vy = 150.0, 150.0    # Vitesse initiale
    vecteur = Speed_vector(x, y, vx, vy)
    angle_control = math.pi / 4    # Direction : à droite

    running = True
    # Condition d'arrêt de la boucle événementielle

    while running:
        screen.fill((30, 30, 30))  # Affichage de la couleur de fond
        screen.blit(background_image, (0, 0))
        accel = 8 * Recup_tableau_micro.volume #Création de la variable accélération en fonction du volume
        data, addr = sock.recvfrom(1024)

        # Décodage des données reçues (souvent du texte/CSV ou JSON)
        message = data.decode('utf-8').strip()
        tableau_giroscoope.append(message.split(',')) #Tranformation en tableau de données

        position = tableau_giroscoope.pop()
        for i in range(len(position)): #Conversion du tableau en nombre et non en chaîne de caractère
            position[i] = float(position[i])

        # delta‑temps réel entre deux frames (en secondes), basé sur un framerate max de 60 FPS
        dt_seconds = clock.tick(60) / 1000.0

        # --- RECUPERATION DES ÉVÉNEMENTS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


        # --- CONTRÔLE UTILISATEUR
        keys = pygame.key.get_pressed() # Récupération des touches utilisées
        if keys[pygame.K_LEFT] or position[0] > 0.5:         # L'utilisateur appuie sur <- : rotation à gauche
            angle_control -= TURN_SPEED * dt_seconds
        if keys[pygame.K_RIGHT] or position[0] < -0.5:        # L'utilisateur appuie sur -> : rotation à droite
            angle_control += TURN_SPEED * dt_seconds

        # --- MODÈLE PHYSIQUE :
        x, y, vx, vy, angle_velocity = vecteur.update_physics(angle_control, True, dt_seconds, accel
        )

        # --- VUE : ANGLE AFFICHÉ
        angle_displayed = angle_control #Evite au curseur de clip

        # --- RENDU
        draw_arrow(screen, x, y, angle_displayed)   # Appel d'une fonction dédiée créée
        dessiner_rectangle(rectangle_checkpoint, screen, 'red')
        if is_inside_rotated_rectangle(x,y,checkpoint.x,checkpoint.y,5,checkpoint.length,checkpoint.teta ):
            pygame.quit()
        pygame.display.flip()                      # Mise à jour de l'affichage

    flux.stop()
    flux.close()
    pygame.quit()


if __name__ == "__main__":
    main()