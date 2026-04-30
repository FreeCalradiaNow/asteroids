import pygame
import constants
from logger import log_state, log_event
import player
import asteroid
import asteroidfield
import circleshape
import shot
import sys

def main():
    print(f"Starting Asteroids with pygame version: { pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}\nScreen height: {constants.SCREEN_HEIGHT}")

    pygame.init()

    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    my_clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable,)
    shot.Shot.containers = (shots, updatable, drawable)

    my_player = player.Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    asteroid_field_object = asteroidfield.AsteroidField()

    #gameloop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for ast in asteroids:
            if circleshape.CircleShape.collides_with(my_player, ast):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for sht in shots:
                if circleshape.CircleShape.collides_with(ast, sht):
                    log_event("asteroid_shot")
                    ast.split()
                    sht.kill()
        for able_to_draw in drawable:
            able_to_draw.draw(screen)    
        pygame.display.flip()
        dt = my_clock.tick(60)/1000

        


if __name__ == "__main__":

    main()
