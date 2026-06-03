import pygame
from pygame.locals import *
from datetime import timedelta, datetime, date, time


class Chrono:
    def __init__(self, position, font, color=(255, 255, 255)):
        self.chrono = datetime.combine(date.today(), time(0, 0))
        self.font = font
        self.color = color
        self.label = self._make_chrono_label()
        self.rect = self.label.get_rect(topleft=position)

    def _make_chrono_label(self):
        return self.font.render(self.chrono.strftime("%M : %S"),
                                True, self.color)

    def update(self, dt):
        old_chrono = self.chrono
        self.chrono += timedelta(milliseconds=dt)
        if old_chrono.second != self.chrono.second:
            self.label = self._make_chrono_label()

    def reset(self):
        self.chrono = datetime.combine(date.today(), time(0, 0))
        self.label = self._make_chrono_label()

    def draw(self, surface):
        surface.blit(self.label, self.rect)


if __name__ == "__main__":
    pygame.init()

    fen = pygame.display.set_mode((600, 400))
    pygame.display.set_caption("Chrono")

    font = pygame.font.Font(None, 64)
    fps_clock = pygame.time.Clock()

    chrono = Chrono(position=(100, 70), font=font)

    running = True
    while running:
        for evenement in pygame.event.get():
            if evenement.type == QUIT:
                running = False

            if evenement.type == KEYDOWN:
                if evenement.key == K_r:   # touche R pour reset
                    chrono.reset()

        dt = fps_clock.tick(60)
        chrono.update(dt)

        fen.fill(0)
        chrono.draw(fen)
        pygame.display.update()

    pygame.quit()
