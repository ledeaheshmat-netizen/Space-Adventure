import pygame
import random

WIDTH, HEIGHT = 600, 700

class Player:
    def __init__(self):
        self.rect = pygame.Rect(278, 620, 44, 44)

    def update(self, keys):
        self.rect.x += 6 * (int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT]))
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

    def draw(self, screen):
        x, y = self.rect.center
        pygame.draw.polygon(screen, (70, 190, 255), [(x,y-22),(x-22,y+22),(x,y+12),(x+22,y+22)])

class FallingObject:
    def __init__(self, kind):
        self.kind = kind
        self.rect = pygame.Rect(random.randint(20, WIDTH-50), -35, 30, 30)
        self.speed = random.randint(3, 5)

    def update(self):
        self.rect.y += self.speed

    def draw(self, screen):
        x, y = self.rect.center
        if self.kind == 'star':
            pygame.draw.polygon(screen, (255, 215, 50), [(x,y-15),(x+5,y-5),(x+15,y),(x+5,y+5),(x,y+15),(x-5,y+5),(x-15,y),(x-5,y-5)])
        else:
            pygame.draw.circle(screen, (180, 110, 90), (x,y), 15)
