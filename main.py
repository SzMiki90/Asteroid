import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
import sys
from shot import Shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Containers

    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, drawable, updatable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    Player.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0
    
    # Game Loop

    while True:
        log_state()
        dt = clock.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for ast_obj in asteroids:
            if ast_obj.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for ast_obj in asteroids:
                for shot_obj in shots:
                    if shot_obj.collides_with(ast_obj):
                        log_event("asteroid_shot")
                        ast_obj.split()
                        shot_obj.kill()
        screen.fill('black')
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
        


if __name__ == "__main__":
    main()
