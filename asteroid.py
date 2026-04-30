import circleshape
import pygame
from constants import LINE_WIDTH, ASTEROID_KINDS, ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS, ASTEROID_SPAWN_RATE_SECONDS
import logger
import random


#class for asteroids
class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        old_radius = self.radius
        if old_radius <= ASTEROID_MIN_RADIUS:
            return
        logger.log_event("asteroid_split")
        random_angle = random.uniform(20, 50)
        rotated_vector1 = self.velocity.rotate(random_angle)
        rotated_vector2 = self.velocity.rotate(random_angle * -1)
        new_radius = old_radius - ASTEROID_MIN_RADIUS
        new_ast1 = Asteroid(self.position.x, self.position.y, new_radius)
        new_ast2 = Asteroid(self.position.x, self.position.y, new_radius)
        new_ast1.velocity = rotated_vector1 * 1.2
        new_ast2.velocity = rotated_vector2 * 1.2
        


        # new_shot = shot.Shot(self.position.x, self.position.y, self.radius)
          #  unit_vector = pygame.Vector2(0, 1)
          #  rotated_vector = unit_vector.rotate(self.rotation)
          #  rotated_with_speed_vector = rotated_vector * PLAYER_SHOOT_SPEED
          #  new_shot.velocity = rotated_with_speed_vector