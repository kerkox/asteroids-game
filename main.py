import pygame
from asteroid import Asteroid
from shot import Shot
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    x = SCREEN_WIDTH // 2
    y = SCREEN_HEIGHT // 2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shoots = pygame.sprite.Group()
    Shot.containers = (updatable, drawable, shoots)  # type: ignore
    Player.containers = (updatable, drawable)  # type: ignore
    Asteroid.containers = (updatable, drawable, asteroids) # type: ignore
    AsteroidField.containers = (updatable)  # type: ignore
    player = Player(x, y)
    asteroid_field = AsteroidField()
    while True:
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.detect_collision(player):
                print("Game Over!")
                pygame.quit()
                return
            for shot in shoots:
                if asteroid.detect_collision(shot):
                    asteroid.split()
                    shot.kill()
                    break
        for thing in drawable:
            thing.draw(screen)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        pygame.display.flip()
        dt = clock.tick(60) / 1000  # seconds
    

if __name__ == "__main__":
    main()
