import circleshape
import pygame
from constants import LINE_WIDTH, SHOT_RADIUS

#class for shots
class Shot(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.velocity = pygame.Vector2(0, 0)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, SHOT_RADIUS, LINE_WIDTH)
        
    def update(self, dt):
        self.position += (self.velocity * dt)
        