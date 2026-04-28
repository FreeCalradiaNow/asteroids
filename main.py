import pygame
import constants
from logger import log_state
import player

def main():
    print(f"Starting Asteroids with pygame version: { pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}\nScreen height: {constants.SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    my_clock = pygame.time.Clock()
    dt = 0
    player_x_pos = constants.SCREEN_WIDTH / 2
    player_y_pos = constants.SCREEN_HEIGHT / 2
    my_player = player.Player(player_x_pos, player_y_pos)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        my_player.update(dt)
        my_player.draw(screen)    
        pygame.display.flip()
        dt = my_clock.tick(60)/1000

        


if __name__ == "__main__":

    main()
