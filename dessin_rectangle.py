import pygame
import math

def rotate_point(px, py, theta):
    x_new = px * math.cos(theta) - py * math.sin(theta) #On utilise les mêmes choses qu'avant
    y_new = px * math.sin(theta) + py * math.cos(theta)
    return x_new, y_new

def tourner_rect(x ,y ,x_c ,y_c ,theta): # On applique les formules données en 2.6
    x_new = (x_c + (x-x_c)*math.cos(theta))-((y-y_c)*math.sin(theta))
    y_new = (y_c + (x-x_c)*math.sin(theta))+((y-y_c)*math.cos(theta))
    return round(x_new,4), round(y_new,4)

def dessiner_rectangle(rectangles, screen, couleur): #Fonction écrite avec Célian Fossey
    for i in range(len(rectangles)): #On prend les composantes du rectangle
        xc, yc, w, h, theta = rectangles[i]
        dx = w / 2
        dy = h / 2
        coins = [(-dx, -dy), (dx, -dy), (dx, dy), (-dx, dy)]
        rotated_coins = []

        if couleur == "alpha":
            # Surface temporaire avec transparence
            temp_surface = pygame.Surface((w, h), pygame.SRCALPHA)
            temp_surface.fill((255, 0, 0, 0))  # Rouge transparent

            #On rajoute la surface transparente dessus pour obtenir un rectangle invisible
            screen.blit(temp_surface, (xc - w / 2, yc - h / 2))
        else:
            for px, py in coins:
                rx, ry = rotate_point(px, py, theta)
                rotated_coins.append((xc + rx, yc + ry))

            pygame.draw.polygon(screen, couleur, [(int(x), int(y)) for x, y in rotated_coins]) #On dessine le rectangle


def is_inside_rotated_rectangle(x,y,x_c,y_c,w,h,theta):
    x_new,y_new = tourner_rect(x,y,x_c,y_c,-theta) #On effectue une rotation d'angle - theta pour revenir à la position horizontale
    if abs(x_new - x_c) <= w/2 and abs(y_new - y_c) <= h/2 : #On regarde si les coordonnées du point sont à l'intérieur ou l'extérieur du rectangle
        return True
    else :
        return False
